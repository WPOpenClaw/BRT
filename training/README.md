# BRT Science Model Training

Fine-tune a small LLM on BRT's verified truth library with bounded softmax.

## Quick Start

```bash
# 1. Install dependencies
pip install torch transformers peft trl bitsandbytes datasets accelerate

# 2. Prepare training data from truth library
python training/prepare_data.py

# 3. Fine-tune (A/B/C comparison: standard vs bounded vs hybrid)
python training/finetune.py --model Qwen/Qwen2.5-1.5B-Instruct --mode all

# 4. Benchmark
python training/benchmark.py --compare
```

## Hardware Requirements

| Model | VRAM (4-bit) | Training Time | Quality |
|-------|-------------|---------------|---------|
| Qwen2.5-1.5B | ~3 GB | ~30 min | Good proof-of-concept |
| Qwen2.5-3B | ~4 GB | ~1 hr | Recommended |
| Phi-3-mini-4k (3.8B) | ~4 GB | ~1 hr | Alternative |
| Llama-3.2-3B | ~4 GB | ~1 hr | Alternative |

All fit on RTX 4080 Super (16 GB) with room to spare.

## What This Tests

Three fine-tuning modes on identical data:

| Mode | Softmax | Purpose |
|------|---------|---------|
| `standard` | Normal exp-based | Baseline |
| `bounded` | tanh-based (α=1.0) | Full bounded softmax |
| `hybrid` | α schedule 0→1 | Gradual transition (recommended) |

## Benchmark Suite

20 BRT constant predictions + 4 null predictions + calibration metrics:

- **Constant accuracy:** Can the model predict 1/α, sin²θ_W, Ω_Λ, H₀, etc.?
- **Null accuracy:** Does the model correctly predict what does NOT exist?
- **ECE (Expected Calibration Error):** Confidence vs correctness alignment
- **Max token probability:** Does bounded softmax cap overconfidence?
- **Attention entropy:** Information distribution across tokens

## Files

| File | Purpose |
|------|---------|
| `prepare_data.py` | Truth library → instruction-tuning JSONL |
| `finetune.py` | QLoRA fine-tuning with bounded softmax patch |
| `benchmark.py` | Evaluation suite (accuracy + calibration + properties) |
| `data/` | Generated training/eval datasets |
| `checkpoints/` | Saved model checkpoints |
| `results/` | Benchmark results JSON |

## The Experiment

This is a **proof of concept** for the Solace OS attention layer (L3).

If bounded softmax improves calibration on a narrow science model,
it validates the geometric kernel hypothesis: sech² + tanh² = 1 works
in neural attention the same way it works in physics.

The model will be narrow (science only) but deep (470+ verified constants,
20+ derivation chains, null predictions). It should know ALL of BRT's
verified science with high accuracy and well-calibrated confidence.

See `docs/BOUNDED_SOFTMAX_LLM_METHODOLOGY.md` for the full-scale A100 protocol.
See `docs/SOLACE_OS_KERNEL.md` for the kernel architecture this tests.
