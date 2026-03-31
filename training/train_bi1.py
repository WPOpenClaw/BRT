#!/usr/bin/env python3
"""
train_bi1.py — Train BI-1 from scratch.

THE ORIGINAL CONFIG THAT PRODUCED ALPHA (42M, 168 epochs, zero NaN):
  - bi_model.py config "small": d_model=512, n_heads=8, n_layers=8
  - fp32 everything (no fp16, no mixed precision)
  - batch_size=1, gradient_accumulation=4
  - lr=3e-4, warmup 500 steps from lr/20, cosine decay
  - grad_clip=0.5
  - Correct floors: 1/15 (null vertex), 1/15 (gradient)
  - 168 epochs (126 = 3 loops + 42 = 4th loop test)
  - Checkpoints at 42, 84, 126, 168

DO NOT MODIFY THIS FILE WITHOUT TESTING.
The last time it was "improved" it broke everything.
If you want a new feature, create a NEW file.
"""

import json
import math
import sys
import time
from pathlib import Path

import torch

# Add parent to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))
from training.bi_model import BITransformer, CONFIGS

ROOT = Path(__file__).parent.parent
TRAINING_DIR = Path(__file__).parent
DATA_DIR = TRAINING_DIR / "data"
LOG_DIR = TRAINING_DIR / "logs"
CHECKPOINT_DIR = TRAINING_DIR / "checkpoints" / "bi1-from-scratch"


def load_training_data(data_path, max_seq_len=256):
    """Load training data from JSONL. Returns list of (input_ids, target_ids) tensors."""
    from transformers import AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(
        ".models/qwen2.5-1.5b",
        trust_remote_code=True,
    )
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    pairs = []
    with open(data_path) as f:
        for line in f:
            item = json.loads(line)
            text = item.get("instruction", "") + "\n" + item.get("output", "")
            tokens = tokenizer.encode(text, max_length=max_seq_len, truncation=True)
            if len(tokens) > 2:
                input_ids = torch.tensor(tokens[:-1], dtype=torch.long)
                target_ids = torch.tensor(tokens[1:], dtype=torch.long)
                pairs.append((input_ids, target_ids))

    print(f"  Loaded {len(pairs)} training pairs from {data_path}")
    return pairs, tokenizer


def main():
    print("=" * 60)
    print("  BI-1 Training — From Scratch")
    print("  THE ORIGINAL CONFIG. DO NOT MODIFY.")
    print("=" * 60)

    # Config — THE PROVEN ONE
    config_name = "small"  # 42M, 8 layers, PROVEN
    config = CONFIGS[config_name].copy()

    # Override vocab size to match tokenizer
    # (will be set after loading tokenizer)

    print(f"\n  Config: {config_name} — {config['description']}")

    # Data
    data_path = DATA_DIR / "brt_distilled.jsonl"
    if not data_path.exists():
        data_path = DATA_DIR / "bi1_200M_training.jsonl"
    if not data_path.exists():
        data_path = DATA_DIR / "brt_science.jsonl"
    if not data_path.exists():
        print(f"  ERROR: No training data found in {DATA_DIR}")
        sys.exit(1)

    pairs, tokenizer = load_training_data(data_path, config["max_seq_len"])
    config["vocab_size"] = len(tokenizer)
    print(f"  Vocab size: {config['vocab_size']}")

    # Model — fp32, THE PROVEN PRECISION
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = BITransformer(config).to(device).float()  # fp32 ALWAYS
    print(f"  Parameters: {model.count_parameters():,}")
    print(f"  Device: {device}")
    if device == "cuda":
        vram = torch.cuda.memory_allocated() / 1e9
        print(f"  VRAM: {vram:.1f} GB")

    # Training config — THE PROVEN SETTINGS
    epochs = 168           # 3 loops (126) + 4th loop test (168)
    batch_size = 1         # fp32 on 16GB — batch 1 is safe
    gradient_accumulation = 4  # effective batch = 4
    lr = 3e-4
    warmup_steps = 500
    grad_clip = 0.5

    # Checkpoints at truth pulses
    checkpoint_epochs = [42, 84, 126, 168]

    # Optimizer — simple AdamW, fp32
    optimizer = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01)

    # Directories
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    CHECKPOINT_DIR.mkdir(parents=True, exist_ok=True)

    # Log file
    log_path = LOG_DIR / "bi1_from_scratch.log"
    log_file = open(log_path, "w")

    print(f"\n  Training: {epochs} epochs, batch={batch_size}, accum={gradient_accumulation}")
    print(f"  LR: {lr}, warmup: {warmup_steps}, clip: {grad_clip}")
    print(f"  Checkpoints at: {checkpoint_epochs}")
    print(f"  Log: {log_path}")
    print()

    # Training loop — SIMPLE, PROVEN, NO EXTRAS
    global_step = 0
    total_steps = epochs * len(pairs) // batch_size
    nan_count = 0

    for epoch in range(1, epochs + 1):
        epoch_start = time.time()
        epoch_loss = 0
        epoch_tokens = 0
        epoch_correct = 0
        epoch_total = 0

        model.train()
        optimizer.zero_grad()

        for i, (input_ids, target_ids) in enumerate(pairs):
            input_ids = input_ids.unsqueeze(0).to(device)
            target_ids = target_ids.unsqueeze(0).to(device)

            # LR schedule: cosine with warmup from lr/20
            global_step += 1
            if global_step < warmup_steps:
                current_lr = (lr / 20) + (lr - lr / 20) * global_step / warmup_steps
            else:
                progress = (global_step - warmup_steps) / max(total_steps - warmup_steps, 1)
                current_lr = lr * 0.5 * (1 + math.cos(math.pi * progress))

            for param_group in optimizer.param_groups:
                param_group["lr"] = current_lr

            # Forward
            logits, loss = model(input_ids, target_ids)

            if loss is None or torch.isnan(loss):
                nan_count += 1
                log_entry = {
                    "step": global_step,
                    "epoch": round(epoch + i / len(pairs), 2),
                    "loss": "nan",
                    "nan_count": nan_count,
                }
                log_file.write(json.dumps(log_entry) + "\n")
                log_file.flush()
                optimizer.zero_grad()
                continue

            # Accuracy
            with torch.no_grad():
                preds = logits.argmax(dim=-1)
                mask = target_ids != -100
                if mask.any():
                    epoch_correct += (preds[mask] == target_ids[mask]).sum().item()
                    epoch_total += mask.sum().item()

            # Backward with gradient accumulation
            scaled_loss = loss / gradient_accumulation
            scaled_loss.backward()

            if (i + 1) % gradient_accumulation == 0:
                # Gradient clipping
                torch.nn.utils.clip_grad_norm_(model.parameters(), grad_clip)

                # Check for NaN gradients
                grad_norm = 0
                for p in model.parameters():
                    if p.grad is not None:
                        grad_norm += p.grad.data.norm(2).item() ** 2
                grad_norm = grad_norm ** 0.5

                optimizer.step()
                optimizer.zero_grad()

                epoch_loss += loss.item()
                epoch_tokens += input_ids.numel()

        # Epoch stats
        elapsed = time.time() - epoch_start
        avg_loss = epoch_loss / max(len(pairs) // gradient_accumulation, 1)
        accuracy = epoch_correct / max(epoch_total, 1)

        log_entry = {
            "epoch": epoch,
            "loss": round(avg_loss, 4),
            "accuracy": round(accuracy, 4),
            "grad_norm": round(grad_norm, 6) if not math.isnan(grad_norm) else "nan",
            "lr": round(current_lr, 8),
            "elapsed_s": round(elapsed, 1),
            "nan_count": nan_count,
        }
        log_file.write(json.dumps(log_entry) + "\n")
        log_file.flush()

        print(f"  Epoch {epoch:3d}/{epochs} | loss {avg_loss:.4f} | acc {accuracy:.4f} | "
              f"grad {grad_norm:.4f} | NaN {nan_count} | {elapsed:.0f}s")

        # Checkpoint at truth pulses
        if epoch in checkpoint_epochs:
            ckpt_path = CHECKPOINT_DIR / f"epoch-{epoch}"
            ckpt_path.mkdir(parents=True, exist_ok=True)
            torch.save(model.state_dict(), ckpt_path / "model.pt")
            torch.save(optimizer.state_dict(), ckpt_path / "optimizer.pt")
            with open(ckpt_path / "config.json", "w") as f:
                json.dump(config, f, indent=2)
            with open(ckpt_path / "training_state.json", "w") as f:
                json.dump({"epoch": epoch, "global_step": global_step,
                           "loss": avg_loss, "accuracy": accuracy,
                           "nan_count": nan_count}, f, indent=2)
            print(f"  >>> CHECKPOINT SAVED: {ckpt_path}")
            print(f"  >>> Truth pulse {checkpoint_epochs.index(epoch) + 1}/4")

    log_file.close()

    print()
    print("=" * 60)
    print(f"  Training complete: {epochs} epochs")
    print(f"  Final loss: {avg_loss:.4f}")
    print(f"  Final accuracy: {accuracy:.4f}")
    print(f"  Total NaN: {nan_count}")
    print(f"  Checkpoints: {CHECKPOINT_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()
