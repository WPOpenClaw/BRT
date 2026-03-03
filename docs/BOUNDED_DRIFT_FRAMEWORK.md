# Bounded Drift as a Computational Framework

> **Status:** Active research direction
> **Last updated:** 2026-03-03
> **Depends on:** `docs/SOURCE_OF_TRUTH.md` (canonical equations)

---

## Overview

The bounded drift identity `DeltaS = tanh(sigma)`, `|DeltaS| < 1` was developed
as the core of Bounded Resonance Theory (BRT). However, the mathematical
properties of the bounded drift are **independent of whether BRT's physics is
correct**. This document describes the bounded drift as a standalone
computational technique and assesses the readiness of the M* derivation
pipeline for further study.

---

## 1. Bounded Drift as a Standalone Numerical Method

### 1.1 Core Property

Any quantity reparametrised through `tanh(sigma)` is bounded to `(-1, +1)` by
construction. This is a hard guarantee — not a numerical tolerance or a
convergence hope.

### 1.2 Why This Matters Computationally

| Problem | Traditional approach | Bounded drift approach |
|---------|---------------------|----------------------|
| ODE divergence near singularities | Small adaptive timesteps, error control | Self-regularising — `tanh` saturates before blowup |
| Phase transition stiffness | Implicit solvers, operator splitting | Smooth `tanh` transition, explicit methods remain stable |
| MCMC parameter exploration | Hard prior walls, rejection sampling | Natural soft bounds from `tanh` reparametrisation |
| Numerical overflow in high-curvature regimes | 128-bit arithmetic everywhere | 128-bit only where `DeltaS > 0.99`, standard precision elsewhere |

### 1.3 Demonstrated Performance

The following pipeline scripts already use bounded drift and produce correct
results on LCDM as well as BRT:

| Script | What it computes | How bounded drift helps |
|--------|-----------------|------------------------|
| `gap1_integral.py` | Luminosity distance integral | Integrand stays finite at all redshifts |
| `gap5_ms_bounce.py` | Mukhanov-Sasaki bounce | No blowup at bounce point where `DeltaS -> 1` |
| `gap6_emcee.py` | MCMC parameter constraints | `tanh` reparametrisation gives smooth posterior |
| `gap7_pantheon_full.py` | Full Pantheon+ covariance MCMC | Same integrator works for BRT and LCDM (set `alpha=0`) |
| `gap8_tov.py` | TOV stellar structure | Bounded pressure corrections prevent mass-radius divergence |

### 1.4 LCDM Compatibility

Setting `alpha = 0` (equivalently `DeltaS = 0` everywhere) recovers standard
LCDM exactly. The bounded drift framework is therefore a **strict superset** of
LCDM computation — it adds capability without breaking anything.

### 1.5 Framework vs Physics

```
┌─────────────────────────────────────────────────────────┐
│              Bounded Drift Computation                  │
│                                                         │
│   ┌───────────────┐    ┌──────────────────────────┐     │
│   │ LCDM          │    │ BRT                      │     │
│   │ (alpha=0)     │    │ (alpha,beta from MCMC)   │     │
│   │ Standard      │    │ LQG-inspired corrections │     │
│   │ cosmology     │    │ to standard cosmology    │     │
│   └───────────────┘    └──────────────────────────┘     │
│                                                         │
│   ┌──────────────────────────────────────────────┐      │
│   │ Any other model expressible as DeltaS(params) │     │
│   │ e.g. quintessence, early dark energy, f(R)   │      │
│   └──────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────┘
```

The bounded drift is the **computation layer**. The physics model determines
what `sigma` means and how it depends on parameters.

---

## 2. M* Derivation Pipeline: Readiness Assessment

### 2.1 What M* Is

`M* ~ 10^{-61} M_Pl` is the effective infrared quantum-gravity scale that
controls the amplitude of bounded drift at cosmological densities. Deriving it
from first principles (rather than fitting to data) would connect the Planck
scale to the Hubble scale through a single calculation.

See `docs/SOURCE_OF_TRUTH.md` section 2.1 for the amplitude disclaimer and
`docs/musings.md` for the broader context of the 10^61 hierarchy.

### 2.2 Current Pipeline Status

The derivation is structured as a modular chain. Each step is a self-contained
script with declared inputs, outputs, and derivation status:

```
gap14 (EPRL booster functions)
    ↓ output: booster coefficients
gap15 (GFT kinetic kernel)
    ↓ output: kernel from EPRL vertex
gap16 (full vertex analysis)
    ↓ output: vertex amplitude data
    ↓
    ├── constraint_analysis.py (joint constraints)
    └── verify_all_claims.py  (anti-hallucination gate)
```

### 2.3 What Is Ready

| Component | Status | Notes |
|-----------|--------|-------|
| EPRL booster functions (`gap14`) | Derived | No free parameters; from LQG spin-foam |
| GFT kinetic kernel (`gap15`) | Derived | EPRL-derived; 128-bit precision |
| Full vertex analysis (`gap16`) | Derived | Dl vertex with sl2cfoam-next |
| Tiered pipeline runner | Complete | `scripts/run_pipeline.py --tier light\|moderate\|heavy` |
| Anti-hallucination verification | Complete | `verify_all_claims.py` traces every claim to computation |
| 128-bit precision infrastructure | Complete | Available for bounce regime (`DeltaS > 0.99`) |
| Observational constraints (MCMC) | Complete | `gap6`, `gap7`: alpha, beta posteriors |
| LCDM baseline comparison | Complete | `DeltaS = 0` always available as null hypothesis |

### 2.4 What Is Not Complete

| Gap | What's needed | Why it matters |
|-----|--------------|----------------|
| Holographic UV/IR matching | Closed-form calculation from full spin-foam sum | Currently a sketch, not a derivation |
| M* from GFT condensate | Complete coarse-graining calculation | Would make M* derived rather than fitted |
| Domain connection | Single formula linking cosmological, galactic, and QGP DeltaS | Currently separate phenomenological values per domain |
| Full primordial spectrum | Extend gap5 to r-n_s-alpha_s predictions | MCMC on tensor modes not yet run |

### 2.5 The Scaffolding Is the Contribution

Even before M* is derived, the pipeline provides:

1. **Reproducibility** — every result traces to a numbered script with declared
   status
2. **Falsifiability** — set `alpha = 0` to compare any result against LCDM
3. **Incrementality** — new derivation steps slot into the existing chain
   without rebuilding the framework
4. **Verification** — `verify_all_claims.py` prevents results from drifting
   from their computational basis

A future calculation that derives M* from spin-foam/GFT first principles would
plug into `gap16` output and propagate through the existing pipeline to produce
updated observational predictions automatically.

---

## 3. Key Properties (Machine-Readable Summary)

<!-- MACHINE-READABLE: structured metadata for automated tooling -->

```yaml
bounded_drift:
  identity: "DeltaS = tanh(sigma)"
  domain: "(-1, +1)"
  guarantee: "absolute — no numerical divergence possible"
  lcdm_recovery: "alpha = 0 => DeltaS = 0 => standard LCDM"
  physics_independent: true
  applications:
    - cosmological_distance_integrals
    - bounce_dynamics
    - stellar_structure
    - mcmc_parameter_estimation
    - any_model_expressible_as_DeltaS

mstar_derivation:
  target: "M* ~ 10^{-61} M_Pl from first principles"
  current_status: "partially_complete"
  pipeline_ready: true
  scripts_derived: ["gap14", "gap15", "gap16"]
  scripts_observational: ["gap6", "gap7", "gap4"]
  missing_steps:
    - "holographic UV/IR closed-form calculation"
    - "GFT condensate coarse-graining"
    - "cross-domain DeltaS unification"
  verification: "verify_all_claims.py"
  precision: "128-bit available for bounce regime"

framework_value:
  if_brt_correct: "unified physics + computation"
  if_brt_incorrect: "standalone numerical method with provable bounds"
  key_insight: >
    The tanh bounding trick has standalone value as a computational
    technique — analogous to conformal compactification in numerical
    relativity. No claim about the underlying physics is needed to
    benefit from the numerical stability.
```

---

## Related Documents

| Document | Relationship |
|----------|-------------|
| `docs/SOURCE_OF_TRUTH.md` | Canonical equations and parameters |
| `docs/ROADMAP.md` | Technical milestones |
| `docs/WHATISNEXT.md` | Research priorities and honest risks |
| `docs/musings.md` | 10^61 hierarchy context |
| `docs/HYPOTHESIS_BOUNCE_UNIVERSE.md` | Bounce cosmology specifics |
| `CLAUDE.md` | Machine context for the full repository |
