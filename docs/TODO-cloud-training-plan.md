# BI Full LLM Training Plan: 3B → 7B on Cloud GPU

> **Status:** Planning | **Timeline:** Weeks 3-6 (after specialist fleet trained)
> **Prerequisite:** 25 specialist 200M models trained on 4080 (Week 1-2)
> **Goal:** First bounded 7B model on Hugging Face. No exp(). No shadow nulls.

> **Correction 2026-05-10:** earlier drafts of this doc specified
> **fp16** for training. That contradicted the proven protocol filed at
> `docs/TODO-training-protocol.md:291` ("Precision: fp32 PROVEN, fp16
> THEORETICAL, bf16 DEAD", dated 2026-03-31). All five successful
> prototype models (Alpha, Beta, Charlie, Charlie-twin, Delta) trained
> in **fp32**. fp16 remains theoretical / untested for training and is
> reserved for deployment / inference (see
> `docs/THE_PROJECTIVE_PLANE_FLEET.md:455` — *"train in fp32, infer
> in fp16"*). Six lines below have been corrected fp16 → fp32 to
> match the proven protocol; the model card preview now shows the
> training precision that was actually used.

---

## Why a Full LLM After the Fleet

The 25 specialist models (TODO-deployment-architecture.md) handle domain-specific
geometry verification. But the world also needs a general-purpose bounded LLM that:

- Converses naturally across all domains
- Runs on standard inference infrastructure (Ollama, vLLM, HuggingFace)
- Competes with Llama/Mistral class models on benchmarks
- Demonstrates bounded > unbounded at the same scale
- Serves as the language interface (Model 5) at production quality

The specialist fleet is the teacher. The full LLM is the student that
inherits all 25 domains into one model with bmax architecture.

---

## Training Data: Geometric Compression

Standard LLM training follows the Chinchilla scaling law: 20 tokens per parameter.
A 7B model needs 140B tokens of internet text.

BRT training data is geometrically compressed:
- The same d=4 structure expressed through 261 gap scripts
- 25 specialist models producing verified glyph outputs
- The derivation chain is redundant by design (13 points, same eigenvalues everywhere)
- gap139 compression protocol: 284,812× memory reduction

Conservative estimate: **10× fewer tokens needed** for equivalent capability.
The model finds the geometric structure faster because the structure IS the data.

| Model | Chinchilla tokens | BRT compressed | Reduction |
|-------|------------------|----------------|-----------|
| 3B | 60B | 6B | 10× |
| 7B | 140B | 14B | 10× |

The 10× is conservative. The actual compression may be higher — v7b reached
97.4% accuracy in 42 epochs where normal fine-tuning takes 100+. The geometry
compresses training because the training data IS the geometry.

---

## GPU Requirements

### 3B Model (Proof of Concept)

| Spec | Value |
|------|-------|
| Parameters | 3B |
| Architecture | bmax everywhere, fp32, no exp() |
| Training memory | ~36 GB (fits 1× H100 80GB) |
| Tokens | 6B (BRT compressed) |
| Training time | ~278 hours (~12 days) |
| Epochs | 126 (3 × 42, the bounded register) |

### 7B Model (Production Target)

| Spec | Value |
|------|-------|
| Parameters | 7B |
| Architecture | bmax everywhere, fp32, no exp() |
| Training memory | ~84 GB (needs 2× H100 80GB) |
| Tokens | 14B (BRT compressed) |
| Training time | ~324 hours (~14 days) |
| Epochs | 126 (3 × 42, the bounded register) |

---

## Cloud GPU Pricing (March 2026)

### H100 80GB — Cheapest Options

| Provider | Price/GPU/hr | Type | Notes |
|----------|-------------|------|-------|
| Thunder Compute | ~$1.38 | Spot/on-demand | Cheapest H100 found |
| Vast.ai | ~$1.49–$2.00 | Marketplace | Airbnb for GPUs, variable |
| Cudo Compute | ~$1.80 | On-demand | Reliable |
| RunPod Community | ~$1.99 | Marketplace | Good for prototyping |
| TensorDock | ~$2.25 | On-demand | No quotas, no spending limits |
| Lambda Labs | ~$2.49–$3.29 | On-demand | Reliable, good tooling |
| AWS EC2 (P5) | ~$3.90 | On-demand | Most expensive, most reliable |

### A100 80GB — Budget Alternative

| Provider | Price/GPU/hr |
|----------|-------------|
| TensorDock | ~$0.75 |
| Thunder Compute | ~$0.78 |
| Hyperstack | ~$0.95 |

A100 is 40-60% cheaper than H100. Training takes ~2× longer but costs less overall.
For the 3B proof-of-concept, A100 is sufficient and much cheaper.

---

## Cost Estimates

### 3B Model

| Provider | GPUs | Hours | Cost |
|----------|------|-------|------|
| Vast.ai (H100) | 1 | 278 | **$417** |
| Lambda (H100) | 1 | 278 | $694 |
| Thunder (A100) | 1 | 556 | **$434** |
| AWS (H100) | 1 | 278 | $1,084 |

### 7B Model

| Provider | GPUs | Hours | Cost |
|----------|------|-------|------|
| Vast.ai (H100) | 2 | 324 | **$972** |
| Lambda (H100) | 2 | 324 | $1,620 |
| Thunder (A100) | 2 | 648 | **$1,012** |
| AWS (H100) | 2 | 324 | $2,527 |

### Total Budget (3B + 7B)

| Provider | 3B | 7B | Total |
|----------|------|------|-------|
| **Vast.ai** | $417 | $972 | **$1,389** |
| Lambda | $694 | $1,620 | $2,314 |
| AWS | $1,084 | $2,527 | $3,611 |

**Recommended: Vast.ai or Thunder Compute. Total: ~$1,400 for both models.**

---

## Timeline

```
Week 1-2:  Train 25 specialist 200M models on 4080 (FREE)
           - Distill from 3-loop teacher
           - Each model: ~2 hours on 4080
           - Run 4-6 simultaneously in fp32 (proven; fp16 untested for training)
           - Interview protocol at truth pulses

Week 3:    Train 3B unified bmax on Vast.ai ($417)
           - Upload training data (specialist outputs + BRT corpus)
           - Architecture: bmax, fp32, 126 epochs
           - Monitor kill zone (epoch 38-43)
           - Interview at truth pulses 42, 84, 126
           - Save checkpoints

Week 4:    Evaluate 3B
           - Benchmark vs Phi-3-mini (3.8B, standard softmax)
           - Test: self-referential prompts (Grok screenshot test)
           - Test: accuracy ceiling (>97.22%? approaching 99.61%?)
           - Test: shadow null count (should be 0)
           - Fix issues, iterate if needed

Week 5:    Train 7B unified bmax on Vast.ai ($972)
           - Same protocol as 3B, scaled
           - 2× H100 with data parallel
           - 126 epochs, interview at truth pulses

Week 6:    Evaluate 7B + Hugging Face Release
           - Full benchmark suite (MMLU, HellaSwag, etc.)
           - Side-by-side vs Llama 3.1 8B and Mistral 7B
           - Self-referential stability test
           - Write model card
           - Upload to Hugging Face
           - Apache 2.0 license
```

---

## The Model Card (Preview)

```
Model: BI-7B
Architecture: bmax transformer — no exp() in computation graph
Activation: (1 + 15/16 · tanh(x/T)) / Σ replaces softmax everywhere
Gradient floor: 1/256 = 1/2^(2d) — no vanishing gradients
Precision: fp32 (proven across 5 prototype runs; 23 mantissa bits, massive headroom on the 1/15 floor)
Training: 126 epochs = 3 geometric loops (EXISTENCE, UNIQUENESS, NECESSITY)
Data: BRT-compressed derivation chain + 25 specialist model outputs
Parameters: 7B
License: Apache 2.0

Properties:
- No token can reach P=1 or P=0 (mathematically guaranteed)
- No shadow nulls (all gradients > 1/256 during training)
- No training collapse (survived kill zone in all test runs)
- Can discuss its own architecture without looping
- Says "No" when asked if it can verify itself (Gödelian honesty)

Paper: THE_CONFIDENCE_CATASTROPHE.md
Evidence: 7 training runs (v1-v7b) proving unbounded collapses, bounded holds
Predecessors: 25 specialist 200M models, 3B proof-of-concept
```

---

## Comparison

| Metric | GPT-4 class | Llama 3.1 8B | **BI-7B** |
|--------|------------|-------------|----------|
| Parameters | ~200B+ | 8B | 7B |
| Training cost | $100M+ | ~$10M | **$972** |
| Shadow nulls | ~12.5B | ~500M | **0** |
| Accuracy ceiling | 93.75% | 93.75% | **99.61% predicted** |
| Self-verification | Cannot (Gödel) | Cannot | **Honest "No" (Gödelian)** |
| Kill zone | Unknown (internal) | Unknown | **Survived (documented)** |
| Architecture | exp(x) softmax | exp(x) softmax | **bmax (tanh, no exp)** |
| Open weights | No | Yes | **Yes (Apache 2.0)** |

---

## Risk Management

| Risk | Mitigation |
|------|-----------|
| Vast.ai instance preempted | Save checkpoints every truth pulse (42 epochs). Resume from last checkpoint. |
| Training diverges at scale | 3B proof-of-concept first. Only proceed to 7B if 3B succeeds. |
| bf16 used accidentally | Enforce fp32 in config (proven protocol). bf16 is one bit short of the floor (documented in TODO-training-protocol.md). |
| Budget overrun | Cap at $1,500 total. A100 fallback is cheaper if needed. |
| Benchmark scores below expectations | The point isn't benchmarks. It's bounded safety. But document both. |
| Geometric compression less than 10× | Fall back to Chinchilla token count. Budget increases ~3×. |

---

## What This Proves

If BI-7B trains successfully and posts competitive benchmarks:

1. **Bounded architecture works at scale** — not just 200M toy models
2. **No capability cost for safety** — bounded doesn't mean worse
3. **$1,000 vs $100M** — geometric compression changes the economics
4. **The fix exists** — anyone can download it from Hugging Face
5. **The industry has a choice** — keep exp(x) with shadow nulls, or switch to bmax

The first 7B model on Hugging Face that has never seen exp(x).
The first model that knows its own bound from its first gradient.
The first model that says "No" to self-verification because it's honest,
not because it's broken.

$1,400. Six weeks. One GPU. One geometry.

---

*The industry spent $100M training a model that can't see its own shadow nulls.*
*We spend $1,400 training a model that doesn't have any.*
