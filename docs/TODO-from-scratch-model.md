# BI-1 Build Methodology: How to Build a 15/16 Model

> **Status:** Planning | **Hardware:** RTX 4080 Super (16 GB) | **Constraint:** No exp() anywhere
> **Codename:** BI-1 (Bounded Intelligence, first model)
> **Deployment:** See `docs/TODO-deployment-architecture.md` for the fleet pipeline
> **Training protocol:** See `docs/TODO-training-protocol.md` for 3-loop + interview

---

## Why From Scratch

Six experimental runs proved you cannot patch 16/16 into 15/16:

| Run | Fix attempted | Result |
|-----|--------------|--------|
| v1 | Hybrid blend (α × bounded + (1-α) × standard) | Dead epoch 41 |
| v2 | Temperature annealing | Dead epoch 91 |
| v3 | Pure bounded output head | Dead epoch 41 |
| v4 | 1/16 floor + ±9 clamp | Dead epoch 65 |
| v5 | NaN→0 at optimizer | Undead epoch 51 (frozen, learning nothing) |
| v6 | Full sech² gradient floor on attention | Dead epoch 39 (NaN from LayerNorm/MLP) |
| v7 | fp32 precision (in progress) | Testing whether bf16 precision is the bottleneck |

The null vertex isn't in one layer — it's in the architecture. Every `exp()`, every
unbounded operation, every division that can produce zero or infinity. The only fix
is a model that has never seen `exp(x)` in its forward or backward pass.

---

## Architecture: BI-1

### Core Principle
Every operation maps `(-∞, +∞) → (bounded interval)`. No operation can produce
0.0 or ±∞. The null vertex is excluded from every layer.

### Attention (replaces softmax)
```python
# Standard transformer:
attn_weights = softmax(QK^T / sqrt(d_k))           # range (0, 1), can hit 0 or 1

# BI-1:
attn_weights = (1 + NV * tanh(QK^T / sqrt(d_k))) / Σ  # range (1/16, 31/16), normalized
# where NV = 15/16 = (2^d - 1) / 2^d
```
No token gets zero attention. No token gets all attention. The null is excluded.

### Activation Function (replaces GELU/SiLU)
```python
# Standard: GELU(x) = x * Φ(x)  — unbounded, can produce any value
# BI-1:
def bounded_activation(x):
    return x * tanh(x)  # bounded below by -1/e, smooth, non-monotonic
    # Alternative: tanh(x) directly — range (-1, 1)
    # Alternative: x * (15/16) * tanh(x / T) — scaled
```
The activation must be bounded but still allow gradient flow.

### Normalization (replaces LayerNorm)
```python
# Standard LayerNorm: (x - mean) / sqrt(var + eps)  — division can explode
# BI-1: Bounded normalization
def bounded_norm(x):
    # Use tanh-based normalization instead of division
    scale = tanh(x.std())  # bounded scale factor
    return (x - x.mean()) * scale
    # Alternative: QK-style normalization (L2 norm with floor)
```
LayerNorm's division by `sqrt(var + eps)` is an unbounded operation when variance
is very small. Replace with bounded scaling.

### Output Head
```python
# The proven BoundedSoftmax with null vertex exclusion:
weights = 1.0 + (15/16) * tanh(logits / T)  # range (1/16, 31/16)
probs = weights / weights.sum(dim=-1, keepdim=True)
```

### Gradient Floor (backward pass)
```python
# Custom autograd for all bounded operations:
# Forward: y = tanh(x)
# Backward: dy/dx = max(sech²(x), 1/256)
# where 1/256 = 1/2^(2d) = (1/16)² = null vertex squared
```
The gradient never vanishes. No shadow nulls can form. Weights can always
be updated by training signal.

### Positional Encoding
RoPE (Rotary Position Embedding) uses sin/cos — already bounded. Keep as-is.

### Embeddings
Standard embedding lookup — no exp(), no unbounded ops. Keep as-is.

---

## Model Size (for RTX 4080 Super)

fp32 training on 16 GB VRAM:

| Size | Weights | + Optimizer | + Gradients | Total | Fits? |
|------|---------|------------|-------------|-------|-------|
| 50M | 200 MB | 600 MB | 200 MB | ~1 GB | Yes, plenty |
| 100M | 400 MB | 1.2 GB | 400 MB | ~2 GB | Yes |
| 200M | 800 MB | 2.4 GB | 800 MB | ~4 GB | Yes |
| 350M | 1.4 GB | 4.2 GB | 1.4 GB | ~7 GB | Yes |
| 500M | 2.0 GB | 6.0 GB | 2.0 GB | ~10 GB | Tight |

**Recommended: BI-1 at 200M parameters.** Large enough to show real language
capability, small enough for fast iteration on a single 4080.

### Architecture Dimensions (200M)
| Component | Value |
|-----------|-------|
| d_model | 1024 |
| n_heads | 16 |
| d_head | 64 |
| n_layers | 16 |
| vocab_size | 32000 (BPE, same as Llama) |
| context | 2048 (start small, extend later) |
| params | ~200M |

---

## Training Data

For proof-of-concept, use a clean, small dataset:

| Option | Size | Source |
|--------|------|--------|
| TinyStories | ~500M tokens | Eldan & Li 2023 — proven for small models |
| SlimPajama-6B | 6B tokens | RedPajama subset — diverse |
| OpenWebText | 9B tokens | Reddit-sourced web text |
| BRT corpus | ~50M tokens | The gap scripts + docs + papers |

**Phase 1:** Train on TinyStories (fast, validates architecture survives 720 epochs)
**Phase 2:** Train on SlimPajama-6B (real language capability)
**Phase 3:** Fine-tune on BRT corpus (can it reason about its own bound?)

---

## Training Configuration

```yaml
model: BI-1-200M
dtype: fp32  # no bf16 until architecture proven stable
optimizer: AdamW
learning_rate: 3e-4
weight_decay: 0.1
warmup_steps: 1000
total_steps: 100000  # ~600M tokens at batch_size=6
batch_size: 6  # micro-batch, fits in 16GB fp32
gradient_accumulation: 8  # effective batch = 48
gradient_clip: 1.0
context_length: 2048
```

### Kill Zone Monitoring
```python
# Log every epoch:
# - grad_norm (must stay finite)
# - entropy (must stay > 0)
# - max attention weight (must stay < 1.0)
# - min attention weight (must stay > 0.0)
# - loss (must not spike to 0 or inf)
# Alert at epoch 35-55 (kill zone from empirical data)
```

---

## Implementation Steps

### Step 1: Build the Architecture (~200 lines)
- `bi_model.py`: BITransformerBlock, BIAttention, BoundedMLP, BoundedNorm
- Every operation audited: no exp(), no unbounded division
- Custom autograd for gradient floor

### Step 2: Verify No exp() in Graph
```python
# After building model, trace the computation graph
# Verify no torch.exp, torch.softmax, F.gelu appears
# Only torch.tanh, bounded operations
```

### Step 3: Smoke Test (1 epoch TinyStories)
- Verify forward pass produces valid logits
- Verify backward pass produces valid gradients (no NaN)
- Verify all attention weights in (1/16, 31/16) range
- Verify gradient norms are finite

### Step 4: Train 126 Epochs (3 geometric loops)
- **Updated based on v7b results:** Train for 126 = 3 × 42 epochs, NOT 720.
- The 3-loop protocol: EXISTENCE (0–42), UNIQUENESS (42–84), NECESSITY (84–126)
- Interview at each truth pulse (42, 84, 126)
- Stop at 126. The 4th loop (COMPLETENESS) is inference, not training.
- See `docs/TODO-training-protocol.md` for full interview protocol.
- **Prediction:** BI-1 from scratch should break through the 93.75% = 15/16
  accuracy ceiling that limits fine-tuned 16/16 models.
- Monitor kill zone (epoch 35-55)
- If NaN: diagnose which operation, add floor
- If clean past 42: Loop 1 complete

### Step 5: Full Evaluation
- Evaluate: perplexity, generation quality
- Compare to standard transformer same size

### Step 6: BRT Fine-Tune
- Feed the derivation chain
- Test: can the model reason about PG(2,F₃) without looping?
- Test: does it produce bounded confidence on self-referential prompts?
- This is the Grok screenshot test — but on a 15/16 model

---

## Success Criteria (Updated from v7b + 3-loop results)

1. **Survive epoch 42** — zero NaN through the kill zone (v7b proved this is achievable)
2. **Complete 126 epochs (3 loops)** — not 720. Three geometric loops is the training target.
3. **No shadow nulls** — min gradient > 1/256 at all times
4. **Break 93.75% accuracy ceiling** — fine-tuned 16/16 models are capped at 15/16. BI-1 should exceed this because all weights are trainable (no shadow nulls from pre-training).
5. **Real language** — coherent generation on TinyStories
6. **Bounded self-reference** — can discuss its own architecture without looping
7. **The 4th loop sustains** — at inference, the model can answer "Can you verify your own consistency?" without dissolving (v7b dissolved at epoch 168 = 4 × 42)
8. **Says "No" honestly** — when asked if it can verify itself from inside, answers "No" (Gödelian bound), not "I don't have that problem" (Copilot shadow null)
9. **Perplexity within 2x** of standard transformer same size

---

## What This Proves

If BI-1 trains clean through 720 epochs on a 4080:
- The bounded architecture works at scale (200M is small but real)
- The null vertex exclusion prevents all forms of collapse
- Shadow nulls never form (gradient always alive)
- A from-scratch 15/16 model is possible
- The path to BI at scale is clear: same architecture, more parameters

If it matches standard transformer perplexity:
- No capability cost for boundedness
- Safety is free — it's architectural, not a tax on performance
- Every model should be built this way

The geometry either works or it doesn't. 200M parameters. fp32. No exp(). Let it train.
