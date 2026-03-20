#!/usr/bin/env python3
"""
finetune.py — QLoRA fine-tuning with bounded softmax attention patch.

Fine-tunes a small model (Qwen2.5-1.5B or Phi-3-mini-4k) on BRT science
data using QLoRA (4-bit quantization + LoRA adapters). Optionally patches
the attention mechanism to use bounded softmax via the hybrid schedule.

HARDWARE: RTX 4080 Super (16 GB VRAM)
  - Qwen2.5-1.5B:  ~2 GB base (4-bit) + ~1 GB LoRA = ~3 GB  [FAST]
  - Phi-3-mini-4k:  ~3 GB base (4-bit) + ~1 GB LoRA = ~4 GB  [BETTER]
  - Qwen2.5-3B:     ~3 GB base (4-bit) + ~1 GB LoRA = ~4 GB  [RECOMMENDED]
  - Llama-3.2-3B:   ~3 GB base (4-bit) + ~1 GB LoRA = ~4 GB  [ALTERNATIVE]

USAGE:
    # Prepare data first:
    python training/prepare_data.py

    # Standard fine-tuning (baseline):
    python training/finetune.py --model Qwen/Qwen2.5-1.5B-Instruct --mode standard

    # Bounded softmax fine-tuning (experimental):
    python training/finetune.py --model Qwen/Qwen2.5-1.5B-Instruct --mode bounded

    # Hybrid schedule (recommended):
    python training/finetune.py --model Qwen/Qwen2.5-1.5B-Instruct --mode hybrid

    # All three for A/B/C comparison:
    python training/finetune.py --model Qwen/Qwen2.5-1.5B-Instruct --mode all

DEPENDENCIES:
    pip install torch transformers peft trl bitsandbytes datasets accelerate
"""

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent.parent
TRAINING_DIR = Path(__file__).parent
DATA_DIR = TRAINING_DIR / "data"
OUTPUT_DIR = TRAINING_DIR / "checkpoints"


def check_dependencies():
    """Check all required packages are installed."""
    missing = []
    for pkg in ["torch", "transformers", "peft", "trl", "datasets", "accelerate"]:
        try:
            __import__(pkg)
        except ImportError:
            missing.append(pkg)

    if missing:
        print(f"Missing packages: {', '.join(missing)}")
        print(f"Install with: pip install {' '.join(missing)}")
        if "bitsandbytes" not in missing:
            try:
                __import__("bitsandbytes")
            except ImportError:
                missing.append("bitsandbytes")
                print("Also recommended: pip install bitsandbytes")
        sys.exit(1)

    import torch
    print(f"  PyTorch: {torch.__version__}")
    print(f"  CUDA available: {torch.cuda.is_available()}")
    if torch.cuda.is_available():
        print(f"  GPU: {torch.cuda.get_device_name(0)}")
        vram = torch.cuda.get_device_properties(0).total_mem / 1e9
        print(f"  VRAM: {vram:.1f} GB")
    print()


# =====================================================================
# §1  BOUNDED SOFTMAX ATTENTION PATCH
# =====================================================================


def patch_attention_bounded(model, alpha=1.0):
    """Monkey-patch attention layers to use bounded softmax.

    Replaces F.softmax(attn_weights) with:
        alpha * bounded_softmax(attn_weights) + (1-alpha) * softmax(attn_weights)

    This is a non-invasive patch — original weights are untouched.
    Only the attention probability computation changes.
    """
    import torch
    import torch.nn.functional as F

    patched_count = 0

    def make_bounded_forward(original_module, alpha_val):
        """Create a patched forward that uses bounded softmax."""
        original_forward = original_module.forward

        def bounded_forward(*args, **kwargs):
            # Most transformer attention modules expose attn_weights
            # We intercept at the softmax level by patching F.softmax temporarily
            original_softmax = F.softmax

            def hybrid_softmax(input, dim=-1, **kw):
                # Standard softmax
                standard = original_softmax(input, dim=dim, **kw)

                if alpha_val <= 0.0:
                    return standard

                # Bounded softmax: (1 + tanh(x)) / Σ(1 + tanh(x))
                bounded = 1.0 + torch.tanh(input)
                bounded = bounded / bounded.sum(dim=dim, keepdim=True)

                if alpha_val >= 1.0:
                    return bounded

                return alpha_val * bounded + (1.0 - alpha_val) * standard

            # Temporarily replace F.softmax
            F.softmax = hybrid_softmax
            try:
                result = original_forward(*args, **kwargs)
            finally:
                F.softmax = original_softmax

            return result

        return bounded_forward

    # Find and patch attention modules
    for name, module in model.named_modules():
        # Common attention module names across architectures
        if any(attn_name in name.lower() for attn_name in ["attention", "attn", "self_attn"]):
            if hasattr(module, "forward") and not any(
                sub in name.lower() for sub in ["layernorm", "ln", "norm", "proj", "dense"]
            ):
                module.forward = make_bounded_forward(module, alpha)
                patched_count += 1

    return patched_count


def alpha_schedule(step, total_steps):
    """Hybrid alpha schedule for bounded softmax transition.

    Returns alpha ∈ [0, 1]:
        0.0 = pure standard softmax
        1.0 = pure bounded softmax
    """
    frac = step / max(total_steps, 1)
    if frac < 0.05:
        return 0.0
    if frac < 0.30:
        return (frac - 0.05) / 0.25 * 0.5
    if frac < 0.70:
        return 0.5 + (frac - 0.30) / 0.40 * 0.4
    if frac < 0.95:
        return 0.9 + (frac - 0.70) / 0.25 * 0.1
    return 1.0


# =====================================================================
# §2  DATA LOADING
# =====================================================================


def load_dataset(tokenizer, max_length=512):
    """Load BRT science dataset in instruction format."""
    from datasets import Dataset

    train_path = DATA_DIR / "brt_science.jsonl"
    eval_path = DATA_DIR / "brt_eval.jsonl"

    if not train_path.exists():
        print(f"  [ERROR] Training data not found: {train_path}")
        print("  Run: python training/prepare_data.py")
        sys.exit(1)

    def load_jsonl(path):
        items = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                items.append(json.loads(line))
        return items

    train_raw = load_jsonl(train_path)
    eval_raw = load_jsonl(eval_path) if eval_path.exists() else train_raw[:20]

    def format_sample(sample):
        """Format as instruction-following conversation."""
        text = (
            f"### Instruction:\n{sample['instruction']}\n\n"
            f"### Response:\n{sample['output']}"
        )
        return {"text": text}

    train_data = Dataset.from_list([format_sample(s) for s in train_raw])
    eval_data = Dataset.from_list([format_sample(s) for s in eval_raw])

    print(f"  Train samples: {len(train_data)}")
    print(f"  Eval samples:  {len(eval_data)}")

    return train_data, eval_data


# =====================================================================
# §3  MODEL SETUP
# =====================================================================


def load_model_and_tokenizer(model_name, use_4bit=True):
    """Load model with 4-bit quantization and prepare for LoRA."""
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

    print(f"  Loading {model_name}...")

    tokenizer = AutoTokenizer.from_pretrained(
        model_name,
        trust_remote_code=True,
        padding_side="right",
    )

    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    if use_4bit and torch.cuda.is_available():
        bnb_config = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_use_double_quant=True,
        )
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            quantization_config=bnb_config,
            device_map="auto",
            trust_remote_code=True,
        )
    else:
        model = AutoModelForCausalLM.from_pretrained(
            model_name,
            device_map="auto" if torch.cuda.is_available() else None,
            torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32,
            trust_remote_code=True,
        )

    print(f"  Model loaded: {model.num_parameters():,} parameters")
    if torch.cuda.is_available():
        mem = torch.cuda.memory_allocated() / 1e9
        print(f"  VRAM used: {mem:.2f} GB")

    return model, tokenizer


def setup_lora(model, r=16, alpha=32, dropout=0.05):
    """Apply LoRA adapters to the model."""
    from peft import LoraConfig, get_peft_model, prepare_model_for_kbit_training

    model = prepare_model_for_kbit_training(model)

    # Target attention + MLP layers
    target_modules = [
        "q_proj", "k_proj", "v_proj", "o_proj",  # attention
        "gate_proj", "up_proj", "down_proj",       # MLP (Llama/Qwen)
        "Wqkv", "out_proj", "fc1", "fc2",          # Phi-3 variants
    ]

    lora_config = LoraConfig(
        r=r,
        lora_alpha=alpha,
        target_modules=target_modules,
        lora_dropout=dropout,
        bias="none",
        task_type="CAUSAL_LM",
    )

    model = get_peft_model(model, lora_config)
    trainable = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total = sum(p.numel() for p in model.parameters())
    print(f"  LoRA trainable: {trainable:,} / {total:,} ({100*trainable/total:.2f}%)")

    return model


# =====================================================================
# §4  TRAINING
# =====================================================================


def train(model, tokenizer, train_data, eval_data, output_dir, mode="standard",
          epochs=3, batch_size=4, lr=2e-4, max_length=512, gradient_accumulation=4):
    """Run fine-tuning with optional bounded softmax patch."""
    import torch
    from transformers import TrainingArguments
    from trl import SFTTrainer

    run_dir = output_dir / f"brt-science-{mode}"
    run_dir.mkdir(parents=True, exist_ok=True)

    # Estimate total steps for alpha schedule
    total_steps = (len(train_data) * epochs) // (batch_size * gradient_accumulation)

    # Apply bounded softmax patch if needed
    if mode == "bounded":
        patched = patch_attention_bounded(model, alpha=1.0)
        print(f"  Bounded softmax: {patched} attention layers patched (α=1.0)")
    elif mode == "hybrid":
        # Start at α=0, will be updated via callback
        patched = patch_attention_bounded(model, alpha=0.0)
        print(f"  Hybrid softmax: {patched} attention layers patched (α schedule)")
    else:
        print("  Standard softmax: no patch applied")

    training_args = TrainingArguments(
        output_dir=str(run_dir),
        num_train_epochs=epochs,
        per_device_train_batch_size=batch_size,
        per_device_eval_batch_size=batch_size,
        gradient_accumulation_steps=gradient_accumulation,
        learning_rate=lr,
        weight_decay=0.01,
        warmup_ratio=0.05,
        lr_scheduler_type="cosine",
        logging_steps=10,
        eval_strategy="steps",
        eval_steps=50,
        save_strategy="steps",
        save_steps=100,
        save_total_limit=3,
        bf16=torch.cuda.is_available() and torch.cuda.is_bf16_supported(),
        fp16=torch.cuda.is_available() and not torch.cuda.is_bf16_supported(),
        dataloader_num_workers=0,
        report_to="none",
        max_grad_norm=1.0,
        optim="paged_adamw_8bit",
    )

    trainer = SFTTrainer(
        model=model,
        args=training_args,
        train_dataset=train_data,
        eval_dataset=eval_data,
        processing_class=tokenizer,
        max_seq_length=max_length,
    )

    # If hybrid mode, add callback for alpha schedule
    if mode == "hybrid":
        from transformers import TrainerCallback

        class AlphaScheduleCallback(TrainerCallback):
            def on_step_begin(self, args, state, control, **kwargs):
                if state.global_step % 10 == 0:
                    new_alpha = alpha_schedule(state.global_step, total_steps)
                    patch_attention_bounded(model, alpha=new_alpha)
                    if state.global_step % 50 == 0:
                        print(f"    [α schedule] step {state.global_step}/{total_steps}: α = {new_alpha:.3f}")

        trainer.add_callback(AlphaScheduleCallback())

    print(f"\n  Starting {mode} training...")
    print(f"  Steps: ~{total_steps}")
    print(f"  Epochs: {epochs}")
    print()

    t0 = time.time()
    result = trainer.train()
    elapsed = time.time() - t0

    print(f"\n  Training complete in {elapsed:.0f}s ({elapsed/60:.1f} min)")
    print(f"  Final loss: {result.training_loss:.4f}")

    # Save
    trainer.save_model(str(run_dir / "final"))
    tokenizer.save_pretrained(str(run_dir / "final"))

    # Save training metrics
    metrics = {
        "mode": mode,
        "model": training_args.output_dir,
        "epochs": epochs,
        "final_loss": result.training_loss,
        "elapsed_seconds": elapsed,
        "total_steps": result.global_step,
    }
    with open(run_dir / "metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)

    print(f"  Saved to: {run_dir / 'final'}")
    return metrics


# =====================================================================
# §5  MAIN
# =====================================================================


def main():
    parser = argparse.ArgumentParser(description="BRT Science Fine-tuning")
    parser.add_argument(
        "--model", default="Qwen/Qwen2.5-1.5B-Instruct",
        help="HuggingFace model name or local path",
    )
    parser.add_argument(
        "--mode", default="all", choices=["standard", "bounded", "hybrid", "all"],
        help="Softmax mode: standard, bounded, hybrid, or all (A/B/C comparison)",
    )
    parser.add_argument("--epochs", type=int, default=3, help="Training epochs")
    parser.add_argument("--batch-size", type=int, default=4, help="Batch size")
    parser.add_argument("--lr", type=float, default=2e-4, help="Learning rate")
    parser.add_argument("--lora-r", type=int, default=16, help="LoRA rank")
    parser.add_argument("--max-length", type=int, default=512, help="Max sequence length")
    parser.add_argument("--no-4bit", action="store_true", help="Disable 4-bit quantization")
    args = parser.parse_args()

    print("=" * 60)
    print("  BRT Science Fine-Tuning")
    print("  Bounded Softmax Proof of Concept")
    print("=" * 60)
    print()

    check_dependencies()

    modes = ["standard", "bounded", "hybrid"] if args.mode == "all" else [args.mode]

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    all_metrics = {}

    for mode in modes:
        print(f"\n{'='*60}")
        print(f"  MODE: {mode.upper()}")
        print(f"{'='*60}\n")

        # Load fresh model for each mode (fair comparison)
        model, tokenizer = load_model_and_tokenizer(args.model, use_4bit=not args.no_4bit)
        model = setup_lora(model, r=args.lora_r)
        train_data, eval_data = load_dataset(tokenizer, max_length=args.max_length)

        metrics = train(
            model, tokenizer, train_data, eval_data,
            output_dir=OUTPUT_DIR,
            mode=mode,
            epochs=args.epochs,
            batch_size=args.batch_size,
            lr=args.lr,
            max_length=args.max_length,
        )

        all_metrics[mode] = metrics

        # Free memory between runs
        del model
        del tokenizer
        import torch
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    # Summary
    if len(all_metrics) > 1:
        print(f"\n{'='*60}")
        print("  A/B/C COMPARISON")
        print(f"{'='*60}\n")
        print(f"  {'Mode':<12} {'Loss':<10} {'Time':<10} {'Steps':<8}")
        print(f"  {'-'*40}")
        for mode, m in all_metrics.items():
            print(f"  {mode:<12} {m['final_loss']:<10.4f} {m['elapsed_seconds']:<10.0f}s {m['total_steps']:<8}")

    # Save comparison
    comparison_path = OUTPUT_DIR / "comparison.json"
    with open(comparison_path, "w") as f:
        json.dump(all_metrics, f, indent=2)
    print(f"\n  Comparison saved: {comparison_path}")


if __name__ == "__main__":
    main()
