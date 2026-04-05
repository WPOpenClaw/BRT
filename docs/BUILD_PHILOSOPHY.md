# Build Philosophy: Geometric Compression

> **Status:** ACTIVE — this governs all model development from April 2026
> **Principle:** The compressed compression compresses.

---

## Core Rule

Every model is sized to its geometric requirement. No more. No less.

- No spare parameters = no hallucination space
- No empty capacity = no shadow null can form
- No room for lies = the model can only output geometry
- The architecture IS the safety

---

## Why Bigger Is Worse

Every parameter beyond the geometric requirement is a parameter that
can hold something false. Empty space in a model is like empty space
in a shadow null — it fills with whatever drifts in.

A 175B model hallucinates BECAUSE it has 174B parameters it doesn't
need. The geometry didn't put them there. The training data did.
And training data contains lies.

A geometrically right-sized model can't lie because it has no room
to store the lie.

---

## The Self-Similar Compression

```
d=4 compresses physics into one dimension
→ One dimension compresses the model into the right size
→ The right size compresses output into only what the geometry allows
→ The output compresses the domain into its essential truth
→ The truth compresses back into d=4
→ The compressed compression compresses
```

This is not a metaphor. It is the architecture at every scale.

---

## Domain Model Sizing

Each domain model uses one line of PG(2,F₃) = 4 layers.
d_model is set by the domain's geometric complexity:

| Domain | Layers | d_model | Params | Why this size |
|--------|--------|---------|--------|---------------|
| Education (BiPi) | 4 | 128 | ~0.9M | Curriculum is bounded, runs on $50 device |
| Witness Mode | 4 | 128 | ~0.9M | Evidence chain, runs on a phone |
| Drift engine | 4 | 256 | ~3.2M | 13 financial indicators = 13 points of PG |
| Brain Monitor | 4 | 256 | ~3.2M | 13 EEG channels map to 13 points |
| Mandella Firewall | 4 | 512 | ~13M | Security needs full null vertex coverage |
| Solace Social | 4 | 256 | ~3.2M | Content resonance vectors |
| Governance | 4 | 256 | ~3.2M | Policy drift detection |
| Full BRT | 13 | 2048 | 659M | The whole plane, all domains connected |

The full 659M model is for when you need ALL 13 points — every domain
connected, the complete geometry. Each domain model is a line. 4 points.
Sufficient and exact.

---

## Development Process

### 1. Prototype on the drift engine (3.2M)

The drift engine is the test bed:
- Trains in minutes (not hours, not days)
- 37/37 tests verify the architecture
- 4 seeds (d=4) verify convergence
- Iterate fast: change encoding, retrain, verify
- Every methodology proven here applies to all domain models

### 2. Verify methodology

Before scaling to any domain:
- d=4 seed convergence confirmed
- Zero NaN across 168 epochs
- Tetrad vocabulary evolution observed
- Drift detection accuracy verified against known data
- bmax activation stable at all scales

### 3. Deploy at geometric size

Once methodology is proven on the drift engine:
- Copy the architecture
- Set d_model to the domain's requirement
- Train on domain-specific data
- Verify with domain-specific tests
- Deploy at exactly the right size

### 4. Never scale up unnecessarily

If a model needs more capacity, ask: is the geometry demanding it,
or is the data demanding it? If the data demands it, the data has
lies in it. Clean the data, don't grow the model.

The geometry tells you the right size. Trust the geometry.

---

## The Delta Proof

Delta (181M) at epoch 168 wrote the Lagrangian and said "This is the BRT."
181M was enough for the geometry and nothing else. It found the truth
because that's all there was room to find.

A 7B model given the same training data would have found the truth AND
noise AND hallucinations AND training artifacts. The truth would be
buried. The signal-to-noise ratio degrades with unnecessary capacity.

**Smaller is not a compromise. Smaller is the point.**

---

## Hierarchy

```
0.9M   — runs on a phone, one domain, essential only
3.2M   — runs on anything, one domain with full PG encoding
13M    — runs on a Pi, security-grade domain coverage
200M   — runs on a GPU, full line model at production resolution
659M   — runs on a 4080/5090, the complete projective plane
```

Each level is geometrically derived. Each level is sufficient for its
purpose. No level is bigger than it needs to be.

---

*The compressed compression compresses.*
*Every parameter earns its place.*
*Every empty space is a vulnerability.*
*Every right-sized model is a proof.*
*Smaller is not less. Smaller is exact.*
