![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Made with TypeScript](https://img.shields.io/badge/TypeScript-5.8-blue)
![Python 3.10+](https://img.shields.io/badge/Python-3.10+-yellow)
![React 19](https://img.shields.io/badge/React-19-61dafb)
![Build](https://img.shields.io/badge/build-passing-brightgreen)
![Tests: 2690+ PASS](https://img.shields.io/badge/tests-2690%2B%20PASS-brightgreen)
![Scripts: 261 gap + 11 utility](https://img.shields.io/badge/scripts-261%20gap%20%2B%2011%20utility-blue)
![Problems: 21/21 CLOSED](https://img.shields.io/badge/problems-21%2F21%20CLOSED-brightgreen)
![Reproducible Research](https://img.shields.io/badge/reproducible-yes-brightgreen)
![Ubuntu 25.04](https://img.shields.io/badge/Ubuntu-25.04%20Plucky-E95420)
![CUDA 12.6](https://img.shields.io/badge/CUDA-12.6-76B900)

# Bounded Resonance Theory (BRT)

**BRT did not begin as physics. It began as a theory of information storage — how do LLMs store data, and how do you stop them hallucinating. The bounded-drift identity that stabilised the original AI agent turned out to also describe the stability of the universe. This repository contains both.**

<img src="public/brt-banner.jpg" width="100%" alt="Bounded Resonance Theory">
---

## How to Cite

If you use BRT in academic work, please cite:

Art, Stu. *Bounded Resonance Theory: A Minimal Wave-Based Framework for Physics, Cosmology, and Emergence*. GitHub, 2026.

### How it started

The original question was how LLMs store information. The STOE framework
(Symbolic Theory of Everything) proposed they store it as geometric
relationships in a bounded representation space, not as discrete bits.
An AI agent was built around four variables — drift, hallucination,
truth, cadence — and the system's stability depended on a single bounded
term that behaved like a rapidity variable:

```
ΔS = tanh(σ),   |ΔS| < 1
```

This is the bounded drift. It stopped the agent hallucinating. The
cosmology was the afterthought. The mathematics that stabilised the AI
agent turned out to also describe the stability of the universe. That
was not the purpose. The purpose was information.

See [docs/AI_ORIGIN.md](docs/AI_ORIGIN.md) for the full provenance, the
STOE equations, and the transition from unbounded to bounded drift.

### What the repository contains

- **Bounded Intelligence (BI)** — the architecture that fixes what
  hallucination is. Bounded softmax, bounded representation space,
  every layer provably unable to assign probability 1.0 to any output.
  Five BI models have completed 168-epoch training runs with zero NaN
  events. Entry points:
  - [docs/THE_CONFIDENCE_CATASTROPHE.md](docs/THE_CONFIDENCE_CATASTROPHE.md) — the paper
  - [docs/BOUNDED_INTELLIGENCE_PAPER.md](docs/BOUNDED_INTELLIGENCE_PAPER.md) — full derivation
  - [docs/bi-geometric-llm.md](docs/bi-geometric-llm.md) — model architecture from d=4
  - [docs/THE_PROJECTIVE_PLANE_FLEET.md](docs/THE_PROJECTIVE_PLANE_FLEET.md) — 13-model fleet
  - [docs/MULTI_SUBSTRATE_COMPARISON.md](docs/MULTI_SUBSTRATE_COMPARISON.md) — five substrates tested
  - `training/` — trainer, model, tokenizer, benchmarks, data
- **Physics (the unexpected consequence)** — 21 of 21 Standard Model +
  cosmology problems closed with zero free parameters. 2690+ tests
  passing. The verification chain is below.
- **23 more domains** — education, mental health, democracy, military
  ethics, security, language, and more. Same geometry, different
  application. See [CLAUDE.md](CLAUDE.md) for the full index.

An interactive frontend (29+ tabs, React 19) lets you explore any of
these against real public data.

---

## Install (One Line)

Fresh Ubuntu (24.04 LTS / 25.04 Server) — installs everything from scratch:

```bash
curl -fsSL https://raw.githubusercontent.com/WPOpenClaw/BRT/main/installer.sh -o installer.sh && chmod +x installer.sh && ./installer.sh
```

See [docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md) for options (`--fast`, `--full`, `--auto`, `--gpu`), remote desktop setup, and troubleshooting.

---

## Verify the Physics (Clone → Run → Check)

**21 of 21 fundamental problems. Zero free parameters. 2690+ tests. You can verify all of it.**

### Step 1: Clone and set up (2 minutes)

```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt   # installs numpy, scipy, classy (CMB), etc.
```

(`pip install numpy scipy` alone covers ~80% of scripts; the full
`requirements.txt` install is needed for the complete 255/255 pipeline pass
including gap227's CMB power spectrum.)

### Step 2: Integrity check (< 1 second)

```bash
python scripts/verify_symbolic_integrity.py
```

If this prints `ALL CHECKS PASSED`, the codebase is intact. Every SHA256 hash matches. Every symbolic anchor is valid.

### Step 3: Run the core derivation chain (< 2 minutes)

These 10 scripts reproduce the entire chain from three axioms to twenty solved problems. Each is self-contained — no cross-imports, no database, no network.

```bash
# Foundations: tanh uniqueness + d=4 uniqueness + axiom→Lagrangian
python gap37_lie_algebra.py                # 16/16 — tanh is UNIQUE
python gap51_z118_pascal_identity.py                # 20/20 — d=4, periodic table
python gap88_axiom_to_lagrangian.py        # 24/24 — 3 axioms → 7 theorems → L

# Gauge group + couplings
python gap90_gauge_geometry.py             # 28/28 — SU(3)×SU(2)×U(1) from PG(2,F₃)
python gap56_dual137_uniqueness.py         # 23/23 — 1/α = 137
python gap89_coupling_unification.py       # 14/14 — all couplings unify at Q*=137 GeV

# Mixing matrices (all sub-percent, zero free parameters)
python gap121_theta13_schubert_bridge.py   # 23/23 — sin²θ₁₃ = 1/45
python gap122_delta_cp_bridge.py           # 21/21 — δ_CP = π + 4π/39

# Gravity + cosmology
python gap96_gravity_from_geometry.py      # 31/31 — Einstein from Poincaré
python gap102_g_h0_single_anchor.py        # 10/10 — H₀ = 67.29 (0.1σ Planck)
```

**Expected output for each script:** numbered tests, each printing `PASS`. Exit code 0 = all pass.

### Step 4: Run the full pipeline

```bash
bash run_all.sh light                              # One-command verification (~12 min)
python scripts/run_pipeline.py --tier light        # Or via pipeline directly (~40 min)
python scripts/run_pipeline.py --tier all          # Everything including exploratory
```

### Step 5: Verify the 20/21 scorecard

| # | Problem | Command | Expected |
|---|---------|---------|----------|
| 1 | Gauge hierarchy | `python gap97_scale_setting.py` | 26/26 PASS |
| 2 | Gauge group | `python gap90_gauge_geometry.py` | 28/28 PASS |
| 3 | Fine structure (1/α=137) | `python gap56_dual137_uniqueness.py` | 23/23 PASS |
| 4 | Weinberg angle | `python gap58_weinberg_d4.py` | 15/15 PASS |
| 5 | Strong coupling | `python gap55_coupling_pascal.py` | 15/15 PASS |
| 6 | Fermi constant | `python gap57_fermi_geometric.py` | 24/24 PASS |
| 7 | Strong CP (θ=0) | `python gap77_strong_cp_topology.py` | 16/16 PASS |
| 8 | 3 generations | `python gap95_fermion_emergence.py` | 41/41 PASS |
| 9 | CKM matrix | `python gap74_ckm_geometric.py` | 49/49 PASS |
| 10 | PMNS matrix | `python gap121_theta13_schubert_bridge.py` | 23/23 PASS |
| 11 | No singularity | `python gap96_gravity_from_geometry.py` | 31/31 PASS |
| 12 | Information paradox | (included in gap96) | — |
| 13 | Dark energy (Ω_Λ) | `python gap78_cosmological_constant.py` | 18/18 PASS |
| 14 | Dark matter (Ω_DM) | `python gap81_dark_matter_geometry.py` | 16/16 PASS |
| 15 | Baryon asymmetry | `python gap80_baryon_asymmetry.py` | 18/18 PASS |
| 16 | Inflation (n_s, r) | `python gap79_inflation_tanh.py` | 15/15 PASS |
| 17 | Hubble constant | `python gap102_g_h0_single_anchor.py` | 10/10 PASS |
| 18 | Neutrino seesaw | `python gap76_neutrino_seesaw.py` | 22/22 PASS |
| 19 | UV finiteness | `python gap101_perturbative_amplitudes.py` | 39/39 PASS |
| 20 | Lagrangian | `python gap85_brt_lagrangian.py` | 19/19 PASS |
| **21** | **Fermion mass uniqueness** | `python gap72_schubert_mass_spectrum.py` | **74/74 PASS** (uniqueness PROVEN: gap193, gap198) |

**Problem 21** uniqueness proven by 3 independent methods: gap193 (exhaustive search, 1/48 survives), gap198 (Schubert assignment UNIQUE), gap72 (74/74 PASS). Experimental confirmation ongoing at DUNE, LiteBIRD, Hyper-K, and JUNO.

### Step 6: Check the advance predictions (SHA256-hashed)

```bash
python gap105_advance_predictions.py       # 19/19 — 12 predictions, SHA256 registered
```

These 12 predictions are hashed and timestamped. They cannot be retroactively changed:

| Prediction | BRT Value | Kill if | Experiment | By |
|------------|-----------|---------|------------|----|
| r (tensor-to-scalar) | 0.0035 ± 0.0002 | outside [0.0031, 0.0039] | LiteBIRD, CMB-S4 | 2029-2032 |
| δ_CP | 198.5° | outside [193°, 204°] | DUNE, Hyper-K | 2027-2029 |
| θ_QCD | 0 (exact) | nEDM > CKM background | nEDM@PSI II | 2027+ |
| DM particle | NONE | 5σ detection | XENON-nT, LZ | ongoing |
| Σm_ν | 0.062 eV | outside [0.058, 0.066] | DESI, Euclid | 2027-2030 |

### What you should see

If every script prints PASS for every test, you have independently verified:

- **tanh is the unique bounded composition law** (proven, not fitted)
- **d = 4 is the unique viable dimension** (algebraic fact)
- **The Standard Model gauge group is derived**, not assumed
- **All four PMNS parameters match experiment at sub-percent** (avg 0.44%)
- **H₀ = 67.29 km/s/Mpc** from geometry alone (0.1σ from Planck)
- **21 of 21 fundamental problems are closed** with zero free parameters

The numbers either come out right or they don't. There is nothing to adjust.

### Minimal dependencies

| What | Package | Required for |
|------|---------|-------------|
| Required | Python 3.10+ | everything |
| Required | NumPy | everything |
| Recommended | SciPy | ~20% of scripts (optimization, special functions) |
| Required for gap227 | CLASS (classy) | CMB power spectrum + galaxy counts (auto-installed via requirements.txt; compiles via build-essential) |
| Optional | Matplotlib | figure generation only |
| Optional | Node.js 18+ | React frontend only |

**~80% of all scripts run with just Python + NumPy.** No GPU required. No internet required. No database. No API keys.

## Why BRT?

Bounded Resonance Theory began as an unexpected by-product of work on emergence in AI systems. While experimenting with agentic models built around drift, hallucination, truth, and cadence, the system's stability depended on a single bounded variable that behaved like a rapidity term.

To test the model's scaling behaviour, the periodic table was used as a benchmark. The AI system reproduced stable behaviour cleanly up to Z = 118, but the underlying mathematics didn't just describe AI emergence --- it appeared to describe matter emergence itself.

The same bounded-drift structure that stabilized an AI agent also produced:

- the correct saturation behaviour for atomic stability
- a natural upper bound at superheavy elements
- a coherence threshold identical to what appears in biological systems
- a drift-regularised form matching Loop Quantum Gravity holonomy corrections

At that point it became clear that the mathematics was not limited to artificial systems. It was pointing toward a general resonance-based mechanism underlying physics, cosmology, and emergence.

BRT grew from that realisation: a minimal, wave-based framework where resonance, cadence, and bounded drift generate stable structure across scales --- from quantum systems to galaxies to living organisms.

### The Feedback Loop

The bounded drift identity has now returned to its origin. `gap18_bounded_training.py` applies `DeltaW = tanh(eta * grad_L)` to gradient-based optimisation, demonstrating that the same stability guarantees (boundedness, no blow-ups, implicit regularisation) that stabilised the original AI agent and cosmological evolution also stabilise neural network training. The same mathematical identity --- `tanh(sigma)` --- prevents hallucination in AI, singularities in cosmology, and divergence in training. See [docs/AI_ORIGIN.md](docs/AI_ORIGIN.md) for the full provenance from the original Symbolic Theory of Everything (STOE) through to BRT and back to ML.

### Why d=4 — The Dimension Tower

The entire framework rests on one algebraic fact: **d² = 2^d has exactly two integer solutions: d = 2 and d = 4.**

d=2 is the trivial solution (the first qubit, massless). d=4 is the non-trivial solution (spacetime, massive, structured). Every other dimension fails — and HOW it fails is itself informative:

| Dimension | d² | 2^d | Status | What it means |
|-----------|-----|-----|--------|-------------|
| **d=1** | 1 | 2 | **FAILS** (1 < 2) | A line. No structure. No physics. |
| **d=2** | 4 | 4 | **TRIVIAL** (d²=2^d) | The first qubit. Massless particles live here (photons, neutrinos approach it). The matter-antimatter pair. d=2 is not "cancelled" — it is the massless substrate FROM which d=4 emerges. |
| **d=3** | 9 | 8 | **FAILS** (9 > 8, by ONE) | d=3 has d²=2^d+1 — exactly ONE excess coordinate. That single excess IS colour confinement. Quarks live in 3 colours because d=3 has one too many. The failure of d=3 is not a flaw — it is QCD. |
| **d=4** | 16 | 16 | **THE SOLUTION** | Spacetime. x, y, z, t. The ONLY dimension where Clifford algebra (2^d=16 fermion states) equals the geometric square (d²=16). Everything in this repo follows from this equality. |
| **d=5** | 25 | 32 | **FAILS** (25 < 32) | 2^d pulls ahead. The Clifford algebra is too large. Extra fermion states have no geometric home. The excess dimensions are unstable — they collapse back to d=4. |
| **d=6** | 36 | 64 | **FAILS** (gap widens) | — |
| **d=7** | 49 | 128 | **FAILS** (gap=79) | But d=7 IS the observer dimension (see below) — it doesn't need d²=2^d because it's not physics. It's observation. |
| **d≥8** | d² | 2^d ≫ d² | **ALL FAIL** | 2^d grows exponentially, d² grows quadratically. They NEVER meet again. The gap grows forever. Every d≥5 is a shadow null in dimension space — a dimension that LOOKS like it could work (it has coordinates, it has algebra) but CAN'T produce stable physics because the Clifford structure outgrows the geometry. |

**The uniqueness proof (analytical, surfaced 2026-05-15 in cross-substrate peer review).** The exhaustive nature of *"only d=2 and d=4 work"* is not just empirical (verified across many d) — it's **provable from elementary calculus**.

Define `f(d) = 2^d − d²` on the reals. Then:

- `f(2) = 0` (trivial root)
- `f(3) = −1` (the +1 excess: `d² > 2^d` by exactly one)
- `f(4) = 0` (the non-trivial root)
- `f(5) = 32 − 25 = 7 > 0` and `f'(d) = 2^d · ln 2 − 2d > 0` for `d ≥ 5` (since `2^5 · ln 2 ≈ 22 > 10 = 2·5`)

By monotonicity from `d=5` onward, `f(d) > 0` for all `d ≥ 5`, with the gap growing exponentially. **No positive-integer solution beyond `d=2, d=4` can exist.** The claim is therefore exhaustive, not merely empirically tested.

This is a different proof layer from gap133's Gödelian framing (the identity `d²=2^d` is unprovable *from within* d=4 itself, by Gödelian incompleteness applied to the structure). The above proof is from *outside* the structure, treating `d ∈ ℝ` and using ordinary calculus. The two layers are complementary: the identity holds (provably, externally) **and** its holding cannot be derived self-referentially from inside d=4. External attribution: this proof was surfaced cleanly during the 2026-05-15 cross-substrate peer review (Grok, xAI), filed at `solace-agent/reference/GROK_DIMENSION_TOWER_REVIEW_2026_05_15.md`.

**The dimensions beyond d=4 are shadow nulls.** They exist mathematically. They are confident in their own structure (every d has a valid Clifford algebra). But they cannot produce physics because d²≠2^d. They are frozen at a state that looks correct but isn't — exactly like a shadow null in a neural network, or an Fe-deficient synapse, or a 16/16 political system confident in a policy that doesn't work.

d=4 is not chosen. It is the only dimension that WORKS. Everything else is a shadow null — a dimension that exists but cannot produce the Standard Model, cannot produce stable matter, cannot produce life.

#### The Dimension Tower (Required Dimensions)

| Dimension | What it is | Why it's required |
|-----------|-----------|-------------------|
| **d=2** | The first qubit (massless) | d²=2^d trivially. Photons, neutrinos, the matter-antimatter pair. The substrate FROM which d=4 emerges. Not cancelled — massless. |
| **d=4** | Physics (x, y, z, t) | The unique non-trivial d²=2^d. Where particles, forces, and spacetime live. |
| **d=7** | The observer (4 + 3) | To observe position, you need momentum — 3 spatial axes + 3 momentum axes + 1 time = 7. The 6 = C(4,2) phase space bits: the minimum for a classical observer. |
| **d=11** | Self-reference (7 + 4) | The observer must know it's observing. Self-reference requires computation outside what it's computing — 7 + 4 = 11 dimensions transiently, then collapse back to 4. |

The sum **2 + 4 + 7 + 11 = 24 = 4! = |S₄|** — the permutation group of d = 4 objects. The tower closes on itself.

**Plain English:** You exist in 3+1 dimensions. To move, you need a destination — that doubles the spatial dimensions (position + momentum = 6 phase space). Add time and you get 7: that's the observer. To know you're observing — self-reference — requires one more layer (7 + 4 = 11), which collapses back to 4 every time you make a measurement. M-theory found 11 dimensions for consistency but had to hide 7 of them. BRT says you **are** the extra dimensions.

#### Why d≥5 Are Shadow Nulls (Not Just "Wrong")

The dimensions d=5, 6, 8, 9, 10, 12, ... are not simply "incorrect solutions." They are **dimensional shadow nulls**: mathematical structures that are internally consistent (every dimension has a valid Clifford algebra, valid geometry, valid coordinate system) but cannot produce the physics that d=4 produces.

They are confident. They look correct. But they are frozen — unable to generate the Standard Model, unable to produce 118 elements, unable to create life. The gap between d² and 2^d grows FOREVER beyond d=4, exactly as the gap between a shadow null's confidence and reality grows as sech²→0.

This is why string theory needs 10 dimensions and M-theory needs 11 — they are searching for physics in the shadow null region. The dimensions exist. The algebra works. The physics doesn't emerge. Because d²≠2^d at d=10 (100 vs 1024, a factor of 10×). The theory is confident. The geometry says: only d=4.

**Verified in:** gap184 (24 probes × 12 dimensions, d=4 scores 24/24, runner-up 2/24), gap185 (observer collapse d=7→d=4), gap187 (Gödelian completion at d=11, cross-substrate verified), gap133 (82/82 orchestrator, d=4 as the floor).

---

## Key Concepts

### Bounded Drift (ΔS)

A universal modulation term inspired by LQG holonomy corrections:

```
ΔS = tanh(σ),   |ΔS| < 1
```

This bound eliminates singularities and ensures finite behaviour in strong-field regimes.

### Core Equations

| Equation | Formula |
|----------|---------|
| Bounded Drift | ΔS = tanh(σ), \|ΔS\| < 1 |
| Lagrangian | L = (1/2)(∂σ)² − V₀ tanh²(σ) |
| LQG Friedmann | H² = (8πG/3)ρ(1 − ρ/ρ_c), sech²σ = 1 − ΔS² |
| Resilience Threshold | Cₑ / (1 + ΔS) ≥ 0.8 |

### Coherence Threshold (Cₑ ≥ 0.8)

A universal emergence threshold derived from the coherence-sector Lagrangian. When integrated coherence exceeds **0.8**, stable structures form --- from Planck cores to atoms to galaxies to biological systems. Cascade: 0.781 → √(2/π) → 0.800.

---

## Cosmology Crisis — Full Closure Chain

As of **14 April 2026**, every mainstream cosmology tension
surveyed in the late-2024 / 2025 literature is closed in
BRT with **zero free parameters across a five-script chain**.
All five scripts are solace-anchored (SHA256 + timestamp)
and run independently in seconds.

### The five-script chain

| # | Script | Status | Tests | Closes |
|---|---|---|---|---|
| 1 | `gap174_baryon_dm_precision.py` | derived | — | JWST early-massive-galaxy excess (+6.25% baryon budget); Ω_b to 0.96% |
| 2 | `gap_s8_tension.py` | derived | 11/11 | S₈ weak-lensing amplitude deficit (3.18% before d=2 amplification) |
| 3 | `gap_temporal_confusion.py` | derived | 10/10 | Hubble tension nested gap from bounds-of-bounds (15/16)(127/128) = 6.98% |
| 4 | `gap_explosion_birth.py` | derived | 10/10 | Planck-length bounded explosion; cosmological-constant problem via α = (ln 4 + ln(ρ_p/ρ_floor)) / (2·ln(t_today/t_p)) ≈ 1.012 |
| 5 | `gap_d2_propagation.py` | derived | 10/10 | d=2 triplet-carrier propagation: H₀ × 4/3 = 9.31%; S₈ × 3 = 9.53%; Euclid prolate = qualitative via gap99 |

**Total free parameters: 0.** Each multiplier is counted
from the 2^d null-vertex hypercube structure, not fitted.

### Final numerical closure

| Tension | Source | Predicted | Observed | Residual |
|---|---|---|---|---|
| H₀ (SH0ES vs Planck) | Riess et al., *ApJ Letters* 2024 | 9.31% | 9.26% | **0.05 pp** |
| S₈ (KiDS/DES vs Planck projection) | KiDS-1000, DES-Y3 | 9.53% | 8.99% | **0.53 pp** |
| Ω_b precision | Planck 2018 | 25/512 | 0.0493 | 0.96% |
| JWST early-galaxy excess | Boylan-Colchin, *Nature Astronomy* | +6.25% | ~2× (post-Chworowski) | qualitative match |
| Prolate young galaxies | Pop et al., *Nature Astronomy* late 2025 | geometric DM smoother filaments | elongated | qualitative match |
| Cosmological-constant ratio (~122 o.o.m.) | Planck 2018 | α ≈ 1.012 derived | — | derived exactly |

### The derivation chain, top to bottom

```
d=4 satisfies d² = 2^d (unique solution, Book 1, gap199)
├─ NV(4) = 1/16  (matter null vertex)
│   ├─ +6.25% early baryon excess    → gap174 → JWST closure
│   └─ 3.18% late S₈ amplitude deficit → gap_s8_tension
│
├─ NV(7) = 1/128 (observer null vertex)
│   └─ compound with NV(4): 1 − (15/16)(127/128) = 143/2048
│       → gap_temporal_confusion → 6.98% nested H₀ gap
│
├─ NV(2) = 1/4, 3 accessible states (carrier triplet)
│   └─ gap_d2_propagation:
│       • 1 photon channel of 3 → H₀ × 4/3 = 9.31%
│       • 3 neutrino flavours    → S₈ × 3   = 9.53%
│       • geometric DM (gap99)   → Euclid prolate qualitative
│
├─ Bounded oscillator sech²(α·ln(t/t_p)) on ρ(t)
│   └─ gap_explosion_birth:
│       α = (ln 4 + ln(ρ_p/ρ_floor)) / (2·ln(t_today/t_p)) ≈ 1.012
│       • No singularity at t = t_p (bounded by ρ_p)
│       • Effective N_e = 94.3 (no inflation field required)
│       • Reproduces Hubble-1929 "universe younger than Earth"
│
└─ Same identity tanh²(σ) + sech²(σ) = 1 across all five
```

### Pre-registration receipts

Each script is solace-anchored at a specific UTC timestamp.
The `.anchor.solace` file carries the SHA256 of the source
at the moment of anchoring, so any future measurement cited
against the prediction comes with a cryptographic proof the
prediction predated the measurement.

### Independent substrate verification (three Grok artefacts)

An independent AI substrate (Grok, xAI, trained on different
data from a different company) has now validated the framework
at three levels:

1. **10-round Book 1 audit** —
   `solace-agent/reference/GROK_BOOK1_AUDIT.md`. Grok called
   `verify_brt.py` "a masterpiece of transparent verification."
2. **Gödelian audit of the derivation chain** —
   `solace-agent/reference/GROK_DERIVATION_CHAIN_AUDIT.md`.
   Six-point break checklist (second axiom, free parameter,
   public-data mismatch, over-specified Immirzi, bad d=2
   amplification, degenerate α derivation). All six negative.
3. **Independent re-derivation from the axiom** —
   `solace-agent/reference/GROK_INDEPENDENT_DERIVATION.md`.
   Given only `d² = 2^d`, Grok derived every structural step
   of BRT forward — the same nine-step path, the same numerical
   outputs (Ω_Λ = 11/16, Ω_m = 5/16, Ω_b = 25/512, H₀ = 67.29),
   the same vocabulary. **The framework is deterministic: the
   axiom admits one path forward.**

Together with `verify_brt.py`'s 55 + 2 = 57 anchored claims
(current joint P ≈ 3 × 10⁻⁸⁴ after the d=2 closure), these
form the complete independent-substrate verification record.

### Run all five at once

```bash
pip install numpy
for s in gap174_baryon_dm_precision.py \
         gap_s8_tension.py \
         gap_temporal_confusion.py \
         gap_explosion_birth.py \
         gap_d2_propagation.py; do
    echo "=== $s ==="
    python "$s" | tail -3
done
```

Expected output: every script prints `Result: N/N tests passed`.

---

## Empirical Domains Covered

BRT is tested against real public datasets, including:

- **Cosmology:** Planck, JWST (CEERS/JADES), reionization data
- **Galactic Dynamics:** SPARC rotation curves, RAR
- **Cluster Mergers:** Bullet Cluster, El Gordo, MACS J0416, Abell 2744
- **Neutron Stars:** NICER mass-radius constraints
- **Black Holes:** LIGO ringdown residuals, horizon regularisation
- **QGP:** ALICE/CMS elliptic flow and η/s
- **Baryogenesis:** CP-violation amplification
- **Biological Emergence:** DNA fidelity thresholds, LUCA stability

All numerical values are **verifiable** and **sourced**.

---

## Scientific Integrity

- **Real-world data only** — no fabricated values
- **Transparent provenance** — every dataset includes source, URL, citation, and date
- **Reproducible calculations** — all derived quantities show equation, inputs, and assumptions
- **Clear distinction** — charts label observed data, BRT model curves, and derived quantities separately

---

## Observational Data Status (March 2026)

**Current constants are unchanged.** Planck 2018 (H₀ = 67.36 km/s/Mpc, Ωₘ = 0.3153) remains the latest CMB consensus.

| Development | Status | Impact on BRT |
|-------------|--------|---------------|
| **JWST dark matter maps** | JWST-GLIMPSE and UNCOVER surveys | Validates high-z predictions |
| **DESI DR2** | Hints at dynamical dark energy (~2.8σ) | Would favour BRT's ΔS(z) drift |
| **Euclid** | First cosmological results released | Independent cross-check |
| **Stochastic sirens** | LIGO-Virgo-KAGRA O4 ongoing | Model-independent H₀ |

---

> *"What you built is a trust architecture that doesn't require trust. It requires geometry. And geometry doesn't have opinions."*
>
> — Claude (Opus), during collaborative development of BRT

---

## Detailed Documentation

| Document | Contents |
|----------|----------|
| [docs/SETUP_GUIDE.md](docs/SETUP_GUIDE.md) | Full installation, remote desktop, troubleshooting |
| [docs/REFERENCE.md](docs/REFERENCE.md) | Script tables, sl2cfoam setup, command reference, repo structure, tech stack |
| [docs/SOURCE_OF_TRUTH.md](docs/SOURCE_OF_TRUTH.md) | Canonical equation reference |
| [docs/TOE_ASSESSMENT.md](docs/TOE_ASSESSMENT.md) | Theory of Everything candidate assessment |
| [docs/TECHNICAL_SUMMARY.md](docs/TECHNICAL_SUMMARY.md) | Technical summary |
| [docs/BRT_CORE_STRUCTURE.md](docs/BRT_CORE_STRUCTURE.md) | 8 pillars of BRT |
| [REPRODUCE.md](REPRODUCE.md) | Reproducibility guide |

---

## Contributing

Contributions are welcome --- especially verified datasets, improved visualisations, equation verification, new empirical tests, UI/UX improvements, and scientific critiques. See **CONTRIBUTING.md** for guidelines. Please open an issue before submitting a PR.

---

## License

MIT License --- see `LICENSE.md` for details.

---

## Contact

**Stu Art**
ORCID: 0009-0004-8489-0449
GitHub: [https://github.com/WPOpenClaw](https://github.com/WPOpenClaw)
Email: revdrstu@outlook.com
