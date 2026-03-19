# Bounded Softmax: Patching the Null Bit

## The Problem

Standard softmax uses an unbounded kernel:

```
P(i) = exp(z_i) / Σ_j exp(z_j)
```

`exp(z)` is unbounded above. A single large logit dominates the entire
distribution, creating pathological certainty on wrong tokens — hallucination.
The denominator normalizes over ALL states including structurally impossible
ones. There is no null exclusion.

## The Patch

Replace the exp kernel with bounded composition:

```
P(i) = (1 + tanh(z_i)) / Σ_j (1 + tanh(z_j))
```

With temperature:

```
P(i) = (1 + tanh(z_i / T)) / Σ_j (1 + tanh(z_j / T))
```

## Why It Works

| Property | exp (standard) | 1 + tanh (patched) |
|----------|---------------|---------------------|
| Range | (0, ∞) | (0, 2) |
| z → +∞ | explodes | saturates at 2 |
| z → −∞ | → 0+ (never zero) | → 0 (exactly) |
| Gradient | exp(z) (unbounded) | sech²(z) (bounded) |
| Max dominance | unbounded | bounded by 2/Σ |

**Key properties:**

1. **Bounded confidence.** No token can achieve arbitrary dominance.
   With exp, logit z=50 gets weight ~5×10²¹. With 1+tanh, it gets weight ~2.

2. **Structural null exclusion.** Impossible tokens (z → −∞) contribute
   exactly 0 to the denominator. No manual masking needed — the geometry
   zeros them out.

3. **Valid probability distribution.** Outputs are non-negative and sum to 1.
   All standard sampling methods (top-k, top-p, beam search) apply unchanged.

## Implementation

Single-line replacement at the logit layer:

```python
# Standard
probs = torch.softmax(logits, dim=-1)

# Bounded
def bounded_softmax(logits, T=1.0):
    w = 1.0 + torch.tanh(logits / T)
    return w / w.sum(dim=-1, keepdim=True)

probs = bounded_softmax(logits)
```

## Connection to BRT

`tanh` is the unique bounded composition law (gap37, proven).
`|ΔS| < 1` is the core identity of Bounded Resonance Theory.

Standard softmax violates boundedness at the input. The exp kernel
allows confidence singularities — the attention analogue of
spacetime singularities that BRT eliminates via the same function.

The null vertex exclusion (2^d − 1)/2^d = 15/16 in BRT prevents
the vacuum from being occupied. Bounded softmax does the same:
structurally impossible tokens get weight exactly zero, not ε > 0.

## Test Protocol

1. **Inference-only patch** (no retraining): swap softmax at output layer,
   measure hallucination rate and calibration (ECE) on TruthfulQA / HaluEval.
2. **Training from scratch** on small model (125M params): compare loss
   curves, final perplexity, and calibration vs standard softmax baseline.
3. **Prediction:** hallucination rate drops, calibration improves,
   model abstains more often on unknown inputs.
