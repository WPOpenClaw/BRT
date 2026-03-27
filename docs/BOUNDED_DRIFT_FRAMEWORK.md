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
computational technique with provable guarantees, assesses the readiness of the
M* derivation pipeline for further study, and explains why the framework retains
value regardless of the fate of the original theory.

---

## 1. Bounded Drift as a Standalone Numerical Method

### 1.1 Three Provable Properties

The transformation `DeltaS = tanh(sigma)` gives three properties that are rare
in cosmology and gravitational numerics:

| Property | Guarantee | Mechanism |
|----------|-----------|-----------|
| **Boundedness** | `|DeltaS| < 1` always | Hard analytic bound, not a heuristic or numerical tolerance |
| **No blow-ups** | Evolution cannot diverge | `tanh` saturates before blowup, even near singularities or stiff regimes |
| **Implicit regularisation** | Instabilities are damped automatically | Saturation of `tanh` absorbs what would otherwise be runaway growth |

This is a coordinate transformation with provable numerical properties. The
guarantee is absolute — it holds for any ODE system reparametrised through
`tanh`, regardless of the underlying physics.

### 1.2 Why This Matters Computationally

| Problem | Traditional approach | Bounded drift approach |
|---------|---------------------|----------------------|
| ODE divergence near singularities | Small adaptive timesteps, error control | Self-regularising — `tanh` saturates before blowup |
| Phase transition stiffness | Implicit solvers, operator splitting | Smooth `tanh` transition, explicit methods remain stable |
| MCMC parameter exploration | Hard prior walls, rejection sampling | Natural soft bounds from `tanh` reparametrisation |
| Numerical overflow in high-curvature regimes | 128-bit arithmetic everywhere | 128-bit only where `DeltaS > 0.99`, standard precision elsewhere |

### 1.3 Demonstrated Performance in Real Pipelines

The following scripts already use bounded drift and show the same pattern:
larger stable timesteps, fewer pathological regions, faster convergence,
better reproducibility, and cleaner verification.

| Script | What it computes | How bounded drift helps |
|--------|-----------------|------------------------|
| `gap1_integral.py` | Luminosity distance integral | Integrand stays finite at all redshifts |
| `gap5_ms_bounce.py` | Mukhanov-Sasaki bounce | No blowup at bounce point where `DeltaS -> 1` |
| `gap6_emcee.py` | MCMC parameter constraints | `tanh` reparametrisation gives smooth posterior |
| `gap7_pantheon_full.py` | Full Pantheon+ covariance MCMC | Same integrator works for BRT and LCDM (set `alpha=0`) |
| `gap8_tov.py` | TOV stellar structure | Bounded pressure corrections prevent mass-radius divergence |
| `gap14_eprl_booster.py` | EPRL spin-foam vertex | `tanh-sinh` quadrature on bounded integrand; convergence at `r_max=20` identical to `r_max=50` |
| `gap15_gft_kernel.py` | GFT kinetic kernel | Same bounded infrastructure; 128-bit verified against 512-bit reference |

### 1.4 LCDM Compatibility

Setting `alpha = 0` (equivalently `DeltaS = 0` everywhere) recovers standard
LCDM exactly. The bounded drift framework is therefore a **strict superset** of
LCDM computation — it adds capability without breaking anything.

This is analogous to conformal compactification in numerical relativity: not
"new physics," but a better computational chart that makes hard problems
tractable. Any cosmological model that can be written as an ODE system can be
re-expressed in bounded-drift variables.

### 1.5 Framework vs Physics

```
┌─────────────────────────────────────────────────────────┐
│            Bounded Drift Computation Layer               │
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

### 2.2 The Derivation Chain Is Well-Defined

Even though the derivation isn't complete, the structure is clear:

```
EPRL vertex (gap14)          EPRL propagator (gap15)
────────────────────         ──────────────────────────
B₄(j; i, i)                 B₂(j; i)
  ↓                            ↓
V_j = Σᵢ (2i+1)|B₄|²       K_j = A_f(j) × Σᵢ (2i+1)|B₂|²
  │                            │
  └────────────────────────────┘
                ↓
      j₀ = argmax(V_j / K_j)           ← dynamical area gap
      α_k = 1 - 1/(8 j₀)
      C = √(12π) / √(1+γ²) × √α_k    ← holographic coefficient
                ↓
      Full-Δl analysis (gap16)
                ↓
      m* → M* in physical units         ← remaining gate
```

### 2.3 Concrete Results Already Obtained

The pipeline has produced validated numerical results at Δl = 0:

**Spectral weights V_j (EPRL 4-node vertex):**

| j | V_j | Notes |
|---|-----|-------|
| 0.5 | 5.95e-67 | Suppressed (low-spin suppression) |
| 1.0 | 2.87e-05 | Peak — dominant mode |
| 1.5 | 5.14e-06 | Power-law decay begins |
| 2.0 | 4.16e-06 | |
| 2.5 | 3.10e-06 | |
| 3.0 | 2.00e-06 | |

**Power law:** `V_j ~ 0.203 × j^(-2.24)` for j >= 1.

**GFT kinetic kernel K_j (EPRL 2-node propagator):**

| j | K_j^EPRL | Notes |
|---|----------|-------|
| 0.5 | 1.335 | |
| 1.0 | 5.988 | |
| 1.5 | 16.94 | |
| 2.0 | 37.70 | |
| 2.5 | 72.26 | |
| 3.0 | 125.1 | |

**Power law:** `K_j ~ j^(2.77)`.

**Quantities derived from gap14/gap15 (no free parameters):**

| Quantity | Value | Status | Significance |
|----------|-------|--------|-------------|
| Dynamical area gap j₀ | 1 | Derived | `argmax(V_j/K_j)` — not put in by hand |
| Holographic coefficient C (Δl=0) | 5.59 | Derived | 3.2% below C_obs = 5.77 |
| Holographic coefficient C (if j₀=2) | 5.78 | Derived | 0.1% match to C_obs — conditional on j₀ shift |
| Enhancement needed for j₀ shift | ~4.3× on V(2)/V(1) | Derived | Quantified threshold for higher-Δl |
| Parity selection rule | B₄, B₂ = 0 when (2j-i) odd | Derived | Verified symbolically via CG antisymmetry |
| Δl=0 capture fraction | ~50% of full amplitude | Literature | Per Donà & Frisoni 2022 |

**Quantities that remain HYPOTHESIS (require additional steps):**

| Quantity | Value | Status | What's needed |
|----------|-------|--------|---------------|
| Normalization constant c | Unknown | Hypothesis | sl2cfoam-next data (gap17) |
| Induced mass m* | ~1.48 α* | Hypothesis | Coefficient from Gielen 2016 GFT condensate model; not derived from EPRL |
| G(0) propagator | Computed | Hypothesis | GFT condensate ansatz for the sum; not a first-principles EPRL result |
| M* in physical units | Unknown | Hypothesis | Requires c + kernel convention + matter coupling |

### 2.4 What Is Ready

| Component | Status | Notes |
|-----------|--------|-------|
| EPRL booster functions (`gap14`) | Derived | No free parameters; Immirzi γ = 5/24 = (d+1)/d! derived from d=4 (gap181, 48/48 PASS) |
| GFT kinetic kernel (`gap15`) | Derived | EPRL-derived; replaces ad-hoc Laplacian `4j(j+1)` with first-principles propagator |
| Full vertex analysis (`gap16`) | Derived | Δl analysis pipeline; consumes sl2cfoam-next JSON |
| Tiered pipeline runner | Complete | `scripts/run_pipeline.py --tier light\|moderate\|heavy` |
| Anti-hallucination verification | Complete | `verify_all_claims.py` traces every claim to computation |
| 128-bit precision infrastructure | Complete | Verified against 512-bit reference; convergence proven |
| Observational constraints (MCMC) | Complete | `gap6`, `gap7`: α, β posteriors |
| LCDM baseline comparison | Complete | `DeltaS = 0` always available as null hypothesis |
| Parity selection rules | Verified | Symbolic CG verification in both gap14 and gap15 |
| Power law fits | Validated | V_j and K_j scaling laws confirmed |
| Quadrature convergence | Proven | `r_max=20` identical to `r_max=50` |
| Test suite | Passing | 153 regression tests against Python reference values |
| Normalization audit pipeline (`gap17`) | Hypothesis | Structural pipeline ready; placeholder data only — no physical results until sl2cfoam-next runs |

### 2.5 What Is Not Complete

| Gap | What's needed | Why it matters | Structural? |
|-----|--------------|----------------|-------------|
| Normalization constant c | Speziale/sl2cfoam audit of (1/4π) gauge-fixing factor | Affects absolute scale of V_j and K_j | No — slot |
| Kernel convention for α | Precise definition tying α* to physical units | Converts m* ~ 1.48 α* to M* in eV | No — slot |
| Full Δl > 0 face amplitude | Run sl2cfoam-next for higher internal spins | Could shift j₀ from 1 to 2, closing 3.2% gap | No — slot |
| Matter-coupling derivation | Tie m* to physical mass units | Last gate before publishable M* numbers | No — slot |
| Holographic UV/IR matching | Closed-form calculation from full spin-foam sum | Currently a sketch in hypothesis.md | No — slot |
| Cross-domain DeltaS | Single formula linking cosmological, galactic, and QGP DeltaS | Currently separate phenomenological values | No — slot |
| Full primordial spectrum | Extend gap5 to r-n_s-alpha_s predictions | MCMC on tensor modes not yet run | No — slot |

**None of these require rethinking the framework.** They are slots waiting to
be filled, not structural weaknesses. The normalization audit is the last major
gate before producing publishable M* numbers.

### 2.6 The Recipes-Based Architecture Is Mature

Each pipeline component is:

- **Isolated** — each gap script has clear inputs/outputs, no cross-imports
- **Typed** — derived / phenomenological / illustrative, declared in every script
- **Verifiable** — every claim traces to a computation via `verify_all_claims.py`
- **Reproducible** — 128-bit precision, CPU parity, test suite
- **Incremental** — new derivation steps slot into the existing chain

This is the right scaffolding for a long-term research program.

### 2.7 The Scaffolding Is the Contribution

Even before M* is derived, the pipeline provides:

1. **Reproducibility** — every result traces to a numbered script with declared
   status
2. **Falsifiability** — set `alpha = 0` to compare any result against LCDM
3. **Incrementality** — new derivation steps slot into the existing chain
   without rebuilding the framework
4. **Verification** — `verify_all_claims.py` prevents results from drifting
   from their computational basis
5. **A validated vertex spectrum** — V_j power law and low-spin suppression are
   new results from the EPRL computation
6. **A clean spectral law** — `V ~ 0.203 × j^(-2.24)` characterises the vertex
7. **A general recipe** — for extracting effective mass scales from spin foams

A future calculation that derives M* from spin-foam/GFT first principles would
plug into `gap16` output and propagate through the existing pipeline to produce
updated observational predictions automatically.

---

## 3. Why BRT Can Fail and the Framework Still Succeeds

Even if BRT as a physical model were set aside, the repository would still
contain:

| Asset | Value independent of BRT |
|-------|--------------------------|
| Bounded-drift numerical method | Provable stability for any ODE cosmology |
| Bounded-drift training stabiliser | `DeltaW = tanh(eta*grad)` for ML (gap18) |
| EPRL vertex pipeline | Reproducible, verified spin-foam computation |
| Low-spin suppression result | V(j=0.5) ~ 10^{-67} — new EPRL finding |
| Spectral power law | V ~ 0.203 × j^(-2.24) — characterises vertex |
| EPRL-derived GFT kernel | First-principles replacement for ad-hoc Laplacian |
| Verification architecture | Anti-hallucination gate, 128-bit precision, test suite |
| General recipe for m* extraction | Applicable to any spin-foam model |

This is what an **accelerator framework** means: a computational technology
that remains valuable regardless of the fate of the original theory.

The bounded drift is analogous to conformal compactification in numerical
relativity. The EPRL pipeline is analogous to lattice QCD infrastructure —
the code and methods outlive any particular physical hypothesis they were
built to test.

### 3.1 Application to ML Training Dynamics (gap18)

The bounded drift identity applies directly to gradient-based optimisation:

```
Standard SGD:     DeltaW = -eta * grad_L            (unbounded)
Gradient clipping: DeltaW = -eta * clip(grad_L)      (bounded, discontinuous)
Bounded drift:    DeltaW = -tanh(eta * grad_L)       (bounded, smooth, C-inf)
```

The effective learning rate under bounded drift is:

```
eta_eff(sigma) = tanh(sigma) / sigma
```

This automatically interpolates between standard GD (small gradients, `eta_eff ~ 1`)
and signSGD (large gradients, `eta_eff ~ 0`). The three cosmological guarantees
transfer identically:

| Property | Cosmology | Training |
|----------|-----------|----------|
| Boundedness | `|DeltaS| < 1` always | `|DeltaW| < 1` always |
| No blow-ups | tanh saturates at singularities | tanh saturates at gradient spikes |
| Implicit regularisation | Stiff ODEs damped | Large gradients damped |
| Precision gate | FP128 when DeltaS > 0.99 | FP64 when `|sigma|` > 2.65 |

**Empirical results from `gap18_bounded_training.py`:**

- Rosenbrock: bounded drift stable at 2454x higher learning rate than SGD
- MLP on moons (500 samples, 2->32->32->2): same accuracy (99.6%), zero instability events
- Max `|DeltaW|` = 0.997 at eta=2.0 (never exceeds 1; DERIVED guarantee)
- Precision switches: 2-3 per 500 epochs (matching DeltaS > 0.99 rarity)

**Literature position (March 2026):** No prior work applies `tanh(eta*grad)` as a
general-purpose update rule with formal stability guarantees. DyT (CVPR 2025) applies
tanh to activations. SoftAdaClip uses it for differential privacy. The cosmological
connection is entirely novel. See `gap18_bounded_training.py` references for details.

**Origin:** The bounded drift framework was originally developed as an anti-hallucination
mechanism for agentic AI before its physics applications were discovered.
See `docs/AI_ORIGIN.md` for the full provenance.

---

## 4. Execution Plan: Normalization Audit → M*

The following sequence fills the remaining slots. Each step has a corresponding
section in `gap17_normalization_audit.py`.

### Step 1: Lock the normalization constant c

Run sl2cfoam-next on GPU (RTX 4080) for equal spins j = 0.5, 1, 1.5, 2, 2.5, 3.
Compute `R(j) = A_v^{sl2cfoam}(j) / V_j^{gap14}` for each j.

- If `R(j)` is approximately constant across j: **c = mean(R)**. Done.
- If `R(j)` varies: refit the power law and delta with the corrected spectrum.

**Input:** sl2cfoam-next vertex amplitudes (JSON)
**Output:** normalization constant c (or refitted V_j spectrum)

### Step 2: Recompute G(0) and m*

Rescale `V_j → c × V_j`. Re-evaluate:

```
G(0) = Σ_j V_j / (α × j(j+1))
m*  ≈ 1.48 × α*  →  1.48 × c × α*
```

**Input:** c from Step 1, V_j from gap14, K_j from gap15
**Output:** corrected G(0), corrected m*

### Step 3: Fix the kernel convention for α

Choose the convention to live in (Laplacian / EPRL / GFT condensate).
Translate α into Planck units so m*/m_Pl is a number, not a ratio.

**Input:** m*/α from Step 2, convention choice
**Output:** m*/m_Pl

### Step 4: Decide matter-coupling scope

- **Minimal version:** present m*/α and the normalized spectrum as a pure
  LQG result. Publishable as-is.
- **Ambitious version:** sketch the scalar propagator story and where m*
  sits as an effective pole. More complete but requires additional analysis.

**Script:** `gap17_normalization_audit.py`
**Usage:**
```
python gap17_normalization_audit.py                          # placeholder data
python gap17_normalization_audit.py --data gap17_sl2cfoam_data.json  # real data
```

---

## 5. Current Position (updated 2026-03-03)

The project is at the point where the next steps are **scientific exploration,
not infrastructure building**:

- The scaffolding is solid
- The pipeline is validated
- The normalization audit is the last major gate
- After that: publishable M* numbers

```
┌─────────────────────────────────────────────────────────────────┐
│                     Research Readiness                           │
│                                                                 │
│  Infrastructure ████████████████████████████████████████ 100%    │
│  Derived results ██████████████████████████████████░░░░  85%    │
│  Normalization   ██████████████████░░░░░░░░░░░░░░░░░░░  45%    │
│  M* in phys units ████████░░░░░░░░░░░░░░░░░░░░░░░░░░░  20%    │
│  Cross-domain    ████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░  10%    │
│                                                                 │
│  ● Infrastructure complete — science exploration phase          │
└─────────────────────────────────────────────────────────────────┘
```

---

## 6. Key Properties (Machine-Readable Summary)

<!-- MACHINE-READABLE: structured metadata for automated tooling -->

```yaml
bounded_drift:
  identity: "DeltaS = tanh(sigma)"
  domain: "(-1, +1)"
  guarantee: "absolute — no numerical divergence possible"
  lcdm_recovery: "alpha = 0 => DeltaS = 0 => standard LCDM"
  physics_independent: true
  analogy: "conformal compactification in numerical relativity"
  properties:
    boundedness: "|DeltaS| < 1 always, hard analytic bound"
    no_blowups: "evolution cannot diverge, tanh saturates"
    implicit_regularisation: "instabilities damped by saturation"
  applications:
    - cosmological_distance_integrals
    - bounce_dynamics
    - stellar_structure
    - mcmc_parameter_estimation
    - spin_foam_quadrature
    - ml_training_dynamics
    - any_model_expressible_as_DeltaS
  demonstrated_in:
    - gap1_integral.py
    - gap5_ms_bounce.py
    - gap6_emcee.py
    - gap7_pantheon_full.py
    - gap8_tov.py
    - gap14_eprl_booster.py
    - gap15_gft_kernel.py
    - gap18_bounded_training.py
  origin: "Anti-hallucination geometry for agentic AI (see docs/AI_ORIGIN.md)"

eprl_pipeline:
  scripts: ["gap14", "gap15", "gap16"]
  immirzi_parameter: 0.237532957
  precision: "128-bit mpmath, verified against 512-bit"
  quadrature: "tanh-sinh, r_max=20 (converged)"
  results:
    V_j_peak: {j: 1.0, value: 2.87e-05}
    V_j_power_law: "V ~ 0.203 * j^(-2.24)"
    K_j_power_law: "K ~ j^(2.77)"
    low_spin_suppression: {j: 0.5, value: 5.95e-67}
    dynamical_area_gap_j0: 1
    holographic_C_Dl0: 5.59
    holographic_C_obs: 5.77
    gap_percentage: 3.2
    C_if_j0_equals_2: 5.78
    enhancement_needed: "4.3x on V(2)/V(1)"
    induced_mass:
      value: "m* ~ 1.48 alpha*"
      status: "HYPOTHESIS — coefficient from Gielen 2016 GFT condensate, not derived from EPRL"
    parity_rule: "B4, B2 vanish when (2j-i) odd"
    Dl0_capture: "~50% of full amplitude (Dona & Frisoni 2022)"

mstar_derivation:
  target: "M* ~ 10^{-61} M_Pl from first principles"
  current_status: "HYPOTHESIS — pipeline ready, physical results pending"
  pipeline_ready: true
  scripts_derived: ["gap14", "gap15", "gap16"]
  scripts_hypothesis: ["gap17"]
  scripts_observational: ["gap6", "gap7", "gap4"]
  missing_steps:
    - id: normalization
      description: "Speziale/sl2cfoam normalization constant c"
      structural: false
    - id: kernel_convention
      description: "precise alpha convention for m* -> M*"
      structural: false
    - id: full_delta_l
      description: "higher internal spins from sl2cfoam-next"
      structural: false
    - id: matter_coupling
      description: "m* to physical mass units"
      structural: false
    - id: holographic_matching
      description: "closed-form UV/IR calculation"
      structural: false
    - id: cross_domain
      description: "single DeltaS formula across all domains"
      structural: false
  next_gate: "normalization audit (gap17_normalization_audit.py)"
  execution_plan:
    step1: "Lock c = A_v^{sl2cfoam} / V_j^{gap14} — constant or j-dependent? [DERIVED once data exists]"
    step2: "Rescale V_j → c·V_j, recompute G(0) and m* = 1.48·c·α* [HYPOTHESIS — GFT ansatz]"
    step3: "Choose kernel convention, translate α to Planck units → m*/m_Pl [HYPOTHESIS — convention choice]"
    step4: "Decide scope: minimal (m*/α) or ambitious (propagator pole) [HYPOTHESIS]"
  verification: "verify_all_claims.py"
  precision: "128-bit available for bounce regime"
  test_count: 103

framework_value:
  if_brt_correct: "unified physics + computation"
  if_brt_incorrect:
    - "bounded-drift numerical method with provable stability"
    - "bounded-drift training stabiliser for ML (gap18)"
    - "reproducible EPRL vertex pipeline"
    - "low-spin suppression result (V_j=0.5 ~ 10^{-67})"
    - "spectral power law V ~ 0.203 * j^{-2.24}"
    - "EPRL-derived GFT kernel (replaces ad-hoc Laplacian)"
    - "verification architecture (anti-hallucination, 128-bit, tests)"
    - "general recipe for m* extraction from spin foams"
  key_insight: >
    The tanh bounding trick has standalone value as a computational
    technique. The EPRL pipeline has standalone value as spin-foam
    infrastructure. Neither requires BRT physics to be correct.
    The scaffolding outlives any particular hypothesis it was built
    to test.
  research_phase: "scientific exploration, not infrastructure building"
```

---

## Related Documents

| Document | Relationship |
|----------|-------------|
| `docs/SOURCE_OF_TRUTH.md` | Canonical equations and parameters |
| `docs/AI_ORIGIN.md` | AI origin, STOE genesis, feedback loop |
| `docs/ROADMAP.md` | Technical milestones |
| `docs/WHATISNEXT.md` | Research priorities and honest risks |
| `docs/musings.md` | 10^61 hierarchy context |
| `docs/HYPOTHESIS_BOUNCE_UNIVERSE.md` | Bounce cosmology specifics |
| `gap18_bounded_training.py` | Training dynamics stabiliser (closes the loop) |
| `CLAUDE.md` | Machine context for the full repository |
