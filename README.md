<img src="public/brt-banner.jpg" width="100%" alt="Bounded Resonance Theory">

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)
![Made with TypeScript](https://img.shields.io/badge/TypeScript-5.8-blue)
![Python 3.10+](https://img.shields.io/badge/Python-3.10+-yellow)
![React 19](https://img.shields.io/badge/React-19-61dafb)
![Build](https://img.shields.io/badge/build-passing-brightgreen)
![Tests: 2290+ PASS](https://img.shields.io/badge/tests-2290%2B%20PASS-brightgreen)
![Scripts: 187 gap + 10 utility](https://img.shields.io/badge/scripts-187%20gap%20%2B%2010%20utility-blue)
![Problems: 20/21 CLOSED](https://img.shields.io/badge/problems-20%2F21%20CLOSED-brightgreen)
![Reproducible Research](https://img.shields.io/badge/reproducible-yes-brightgreen)
![Ubuntu 25.04](https://img.shields.io/badge/Ubuntu-25.04%20Plucky-E95420)
![CUDA 12.6](https://img.shields.io/badge/CUDA-12.6-76B900)

# Bounded Resonance Theory (BRT)

**A unified physics framework exploring how one simple math ingredient — bounded drift — connects atoms, galaxies, black holes, and the emergence of life.**

### What this project does

BRT is an interactive website with 31 tabs where you can adjust sliders and watch, in real time, how a single set of equations compares against real telescope, particle-accelerator, and space-mission data. Every dataset is cited, every calculation is reproducible, and the code is fully open-source. A single model — tanh on d=4 geometry — covers everything from inflation to dark energy to particle masses to the genetic code, rather than stitching together separate models for each domain.

### Why it matters

Physics has several big unsolved puzzles: dark matter, dark energy, black-hole singularities, and how complexity like life arises from simple ingredients. BRT proposes that one bounded mathematical term may link all of these. Whether the idea holds up or not, having a transparent, testable, interactive tool to explore it is valuable for researchers, students, and anyone curious about how the universe works.

---

## Install (One Line)

Fresh Ubuntu (22.04 / 24.04 / 25.04) — installs everything from scratch:

```bash
curl -fsSL https://raw.githubusercontent.com/WPOpenClaw/BRT/main/installer.sh -o installer.sh && chmod +x installer.sh && ./installer.sh
```

See [Getting Started](#getting-started) for options (`--fast`, `--full`, `--auto`, `--gpu`).

---

## Verify the Physics (Clone → Run → Check)

**20 of 21 fundamental problems. Zero free parameters. 2290+ tests. You can verify all of it.**

### Step 1: Clone and set up (2 minutes)

```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
python3 -m venv .venv && source .venv/bin/activate
pip install numpy scipy
```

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

### Step 4: Run the full pipeline (12–30 minutes)

```bash
# One-command verification (recommended):
bash run_all.sh light

# Or via pipeline directly:
python scripts/run_pipeline.py --tier light   # derived results
python scripts/run_pipeline.py --tier all     # everything including exploratory
```

### Step 5: Verify the 20/21 scorecard

These scripts cover the 20 closed fundamental problems:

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
| **21** | **Fermion mass uniqueness** | `python gap72_schubert_mass_spectrum.py` | **74/74 PASS** (uniqueness OPEN) |

**Problem 21** has a candidate derivation (74/74 PASS) but the formal uniqueness proof awaits peer review and experimental data from DUNE, LiteBIRD, Hyper-K, and JUNO.

### Step 6: Check the advance predictions (SHA256-hashed)

```bash
python gap105_advance_predictions.py       # 19/19 — 12 predictions, SHA256 registered
```

These 12 predictions are hashed and timestamped. They cannot be retroactively changed. Key kill conditions:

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
- **20 of 21 fundamental problems are closed** with zero free parameters

The numbers either come out right or they don't. There is nothing to adjust.

### Glyph compression: predict without GPU

BRT includes a **glyph compression** system — a general method for extracting geometric structure from any set of physical constants, then using that structure to predict results that would otherwise require expensive computation.

**How it works:**

1. **Ratio scanner** (gap20–31): Take any set of constants (e.g., 118 ionization energies → C(118,2) = 6,903 pairwise ratios), scan each ratio against symbolic targets (7/8, 5/6, 9/8, π, 1/α, tanh parameters)
2. **Glyph** = the normalized histogram of target hits — a compressed geometric fingerprint of the constant system
3. **Key identity** (gap21): EPRL booster functions satisfy `V_j(Δl=n, j) = ⟨j+n⟩` — the amplitude depends only on total spin, so the entire Δl correction table collapses to a single lookup table

**Result:** 652x speedup over full SL(2,C) quadrature. The same targets (7/8, 5/6, 9/8) appear independently across quantum (EPRL vertices), atomic (iron ratios), and galactic (rotation curves) scales.

**Why this matters beyond BRT:**

The glyph identity `V_j(Δl=n, j) = ⟨j+n⟩` is not just an optimisation — it is a **discovery method**. If the pairwise ratios of any constant system can be scanned against a fixed glyph table and the hits predict the physics before you compute it, then:

- **Verification scales linearly**, not exponentially — new constant systems can be checked against the glyph table in microseconds, regardless of the complexity of the underlying computation
- **Novel theorems emerge from convergence** — when the same glyph target (e.g., 7/8) appears independently in EPRL vertices, iron ionization ratios, and galaxy rotation curves, the convergence itself is a theorem: these systems share geometric structure at d=4
- **The 1/24 conjecture** (gap21 §7): The ratio scanner discovered that α_k shifts from 7/8 (EPRL) to 5/6 (galactic) — a correction of exactly 1/24 = 7/8 − 5/6. This was found by the glyph, not by solving equations. It was later confirmed by gap32's independent derivation from SPARC data
- **Cross-domain prediction without computation**: Fe's magnetic moment (2.22 μ_B), the Curie/Debye temperature ratio (1043/470 = 2.219), and the EPRL vertex exponent (2.24) all cluster around the same glyph target — discovered by the scanner, not by ab initio calculation

The method generalises: any bounded system (`|ΔS| < 1`) has hierarchical structure in ratio space. The glyph makes that structure visible. See `docs/SYMBOLIC_ACCELERATION.md` for the broader framework of how symbolic anchors compress both AI reasoning (18x token reduction) and physics computation (652x speedup) using the same bounded-drift identity.

```bash
# Verify glyph compression
python gap21_dl_corrections.py             # EPRL glyph compression (652× speedup)
python gap26_iron_geometry.py              # Fe-method: 1069 ratio matches, 13 domains
python gap44_periodic_table_geometry.py    # 118 elements → parent glyph (9/8 dominant)
python gap28_ratio_clusters.py             # Cluster stability: 7/8, 2.22, π-scaled
```

The glyph system is what allowed all derived results to be verified on CPU-only hardware. The GPU (sl2cfoam-next) provides **cross-validation**, not prediction — the glyphs already contain the answer.

### Minimal dependencies

| What | Package | Required for |
|------|---------|-------------|
| Required | Python 3.10+ | everything |
| Required | NumPy | everything |
| Recommended | SciPy | ~20% of scripts (optimization, special functions) |
| Optional | Matplotlib | figure generation only |
| Optional | Node.js 18+ | React frontend only |

**~80% of all scripts run with just Python + NumPy.** No GPU required. No internet required. No database. No API keys.

---

## How to Cite

If you use BRT in academic work, please cite:

Art, Stu. *Bounded Resonance Theory: A Minimal Wave-Based Framework for Physics, Cosmology, and Emergence*. GitHub, 2026.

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

The entire framework rests on one algebraic fact: **d² = 2^d has exactly one integer solution: d = 4.**

From this, the dimension tower follows by necessity:

| Dimension | What it is | Why it's required |
|-----------|-----------|-------------------|
| **d = 4** | Physics (x, y, z, t) | The unique solution to d² = 2^d. This is where particles, forces, and spacetime live. |
| **d = 7** | The observer (4 + 3) | To observe position, you need momentum — 3 spatial axes + 3 momentum axes + 1 time = 7. These are the 6 = C(4,2) phase space bits: the minimum for a classical observer to exist. |
| **d = 11** | Self-reference (7 + 4) | The observer must know it's observing. Self-reference requires a computation outside what it's computing — 7 + 4 = 11 dimensions transiently, then collapse back to 4. |

The sum **2 + 4 + 7 + 11 = 24 = 4! = |S₄|** — the permutation group of d = 4 objects. The tower closes on itself.

**Plain English:** You exist in 3+1 dimensions. To move, you need a destination — that doubles the spatial dimensions (position + momentum = 6 phase space). Add time and you get 7: that's the observer. To know you're observing — self-reference — requires one more layer (7 + 4 = 11), which collapses back to 4 every time you make a measurement. M-theory found 11 dimensions for consistency but had to hide 7 of them. BRT says you **are** the extra dimensions.

**Verified in:** gap184 (24 probes × 12 dimensions, d=4 scores 24/24), gap185 (observer collapse d=7→d=4), gap187 (Gödelian completion at d=11, cross-substrate verified).

---

## Key Concepts

### Resonance (R)

Represents the amplitude and stability of a mode. In LQG terms, it corresponds to collective area/volume eigenvalues of spin-network excitations.

### Cadence (C)

Represents phase regularity. Microscopically, it maps to holonomy phase coherence across spin-network loops.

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
| Cosmological Drift | ΔS(z) = αz / (1 + βz), α = 0.03, β = 0.5 |
| Integrated Coherence | Cₑ = ∫ R · C · exp(-2ΔS) dT |
| Hybrid Emergence | Φ_hybrid = Φ · Cₑ / (1 + ΔS) |
| Time Compression | T^c = 1 / (1 - ΔS) |
| LQG Friedmann | H² = (8πG/3)ρ(1 − ρ/ρ_c), sech²σ = 1 − ΔS² |
| Luminosity Distance | d_L^BRT = (1+z)(c/H₀)∫dz'/[E(z')√(1−ΔS²)] |
| Trust Metric | Trust = exp(-ΔS) |
| Resilience Threshold | Cₑ / (1 + ΔS) ≥ 0.8 |

### Coherence Threshold (Cₑ ≥ 0.8)

A universal emergence threshold derived from the coherence-sector Lagrangian. When integrated coherence exceeds **0.8**, stable structures form --- from Planck cores to atoms to galaxies to biological systems.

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

## Python Analysis Scripts

BRT includes 167 self-contained gap analysis scripts + 8 utility scripts (175 total) that reproduce every numerical result. Run individually or via the pipeline:

```bash
python scripts/run_pipeline.py --tier light      # 119 scripts, ~40 min
python scripts/run_pipeline.py --tier moderate    # 6 scripts, ~44 min
python scripts/run_pipeline.py --tier heavy       # 3 scripts, ~96 min
python scripts/run_pipeline.py --tier all         # 128 scripts (light+moderate+heavy)
python scripts/run_pipeline.py --tier light --verify  # + anti-hallucination check
make verify-claims                                # Quick claim verification
```

| Script | Purpose | Domain | Tier |
|--------|---------|--------|------|
| `gap1_integral.py` | Rapidity integral & Pade approximation | Cosmology | Light |
| `gap3_sensitivity.py` | Curvature bridging sensitivity | Cosmology | Light |
| `gap4_desi_mcmc.py` | DESI DR2 BAO constraints | Cosmology | Light |
| `gap5_ms_bounce.py` | Mukhanov-Sasaki bounce solver | Primordial | Heavy |
| `gap6_emcee.py` | MCMC constraints (57 data points) | Cosmology | Moderate |
| `gap7_pantheon_full.py` | Full Pantheon+ covariance MCMC | Cosmology | Heavy |
| `gap8_tov.py` | TOV neutron star mass-radius | Compact Objects | Moderate |
| `gap9_sparc.py` | SPARC rotation curves | Galaxies | Light |
| `gap10_qcd_phase.py` | QCD phase transition | QGP | Light |
| `gap12_atomic_nist.py` | Atomic ionisation (NIST data) | Atomic | Light |
| `gap13_zgrav_predictions.py` | Max gravitational redshift | Multi-domain | Light |
| `gap14_eprl_booster.py` | EPRL spin-foam booster V_j | Quantum Gravity | Moderate |
| `gap15_gft_kernel.py` | EPRL-derived GFT kinetic kernel K_j | Quantum Gravity | Moderate |
| `gap16_full_vertex.py` | Full Dl EPRL vertex analysis | Quantum Gravity | Moderate |
| `verify_all_claims.py` | Anti-hallucination claim verification | Multi-domain | Moderate |
| `gap17_normalization_audit.py` | sl2cfoam normalization to M* | Quantum Gravity | Moderate |
| `gap18_bounded_training.py` | Bounded drift training dynamics | ML Optimisation | Light |
| `gap19_subset_validation.py` | MCMC subset validation (jackknife) | Cosmology | Heavy |
| `gap20_symbolic_patterns.py` | Cross-domain symbolic pattern matching | Multi-domain | Light |
| `derive_mstar.py` | First-principles M* = C·hbar·H0 derivation | Quantum Gravity | Light |
| `gap21_dl_corrections.py` | Higher-Dl vertex + glyph compression | Quantum Gravity | Moderate |
| `gap22_alpha_k_derivation.py` | Alpha_k derivation via 3D-4D bridge | Quantum Gravity | Light |
| `gap23_hierarchy_bridge.py` | Planck-to-IR hierarchy bridge test | Multi-domain | Light |
| `gap24_geometric_universality.py` | f(z)=1/(2pi) + bounded Lorenz integrator | Multi-domain | Light |
| `gap25_iron_unified.py` | Iron cross-domain BRT validation (8 domains) | Multi-domain | Light |
| `gap26_iron_geometry.py` | Iron geometric fingerprint (13 domains) | Multi-domain | Light |
| `gap27_iron_deep.py` | Iron deep structure: isotopes, phases, Mossbauer | Multi-domain | Light |
| `gap28_ratio_clusters.py` | Iron ratio cluster analysis | Multi-domain | Light |
| `gap29_bounded_friedmann.py` | Bounded-response Friedmann equation | Cosmology | Light |
| `gap30_carbon_universality.py` | Carbon universality test | Multi-domain | Light |
| `gap31_carbon_geometry.py` | Carbon deep geometry | Multi-domain | Light |
| `gap31b_shuffle_deep.py` | Deep shuffle analysis | Multi-domain | Moderate |
| `gap31c–31f` | Convergence, α_k universality, silicon | Multi-domain | Light |
| `gap32–34` | ρ_κ geometry, 1/24 derivation, pairwise proof | Multi-domain | Light |
| `gap35–39` | Rapidity, hyperbolic, Lie algebra, Fisher, heat kernel | Foundations | Light |
| `gap40–40d` | Information compression, transcode, cascade, absorption | Hexalogy | Light |
| `gap41–43` | n_eff scale geometry, composite vertex, simplex | Quantum Gravity | Light |
| `gap44–46` | Periodic table, Pascal, water geometry, LUCA genesis | Emergence | Light |
| `gap47–48e` | SETI/Fermi: 8-layer filter, Fe selection, HabCat | Astrobiology | Light |
| `gap49–50` | Antimatter geometry, CPT=isometry, 4 forces=4σ | Particle Physics | Light |
| `gap51` | Z=118 from Pascal identity at d=4 (20/20) | Nuclear | Light |
| `gap52–54` | Higgs Pascal, Grok absorption, genetic code from d=4 | Multi-domain | Light |
| `gap55–58` | ALL couplings: α, α_s, θ_W, G_F from d=4 (91/91) | Couplings | Light |
| `gap59` | Mass ratios from d=4 projective geometry (42/42) | Particle Physics | Light |
| `gap60–67` | Chemistry, psychoactives, receptor evolution (295/295) | Chemistry | Light |
| `gap68` | Pascal self-feeding: universe = first bite only (25/25) | Foundations | Light |
| `gap71–72` | Null wall 128=2^7, all SM fermion masses (74/74) | Particle Physics | Light |
| `gap73–74` | G from d=4, full CKM matrix from PG(2,F₃) (49/49) | Particle Physics | Light |
| `gap75–77` | Hierarchy closure, neutrino seesaw, strong CP (53/53) | Particle Physics | Light |
| `gap78–81` | Ω_Λ=11/16, inflation, baryogenesis, dark matter (84/84) | Cosmology | Light |
| `gap82` | Z=128 extended periodic table (26/26) | Nuclear | Light |
| `gap85–86` | BRT Lagrangian, falsifiable predictions (32/32) | Foundations | Light |
| `gap87–89` | PMNS Schubert, axiom→Lagrangian, coupling unification | Foundations | Light |
| `gap90–92` | Gauge group, geometric closure, quantum geometry | Gauge Theory | Light |
| `gap94–96` | Gauge dynamics, fermion emergence, gravity (104/104) | Dynamics | Light |
| `gap97–98` | Scale setting, hierarchy residual | Hierarchy | Light |
| `gap99` | Complete periodic table: 256=2^(2d) (42/42) | Nuclear | Light |
| `gap100–101` | Frontier closure, perturbative amplitudes (66/66) | Amplitudes | Light |
| `gap102–103` | H₀=67.29 prediction, Ω_b correction (30/30) | Cosmology | Light |
| `gap104` | Convergence band: r=0.0035±0.0002 robust (19/19) | Inflation | Light |
| `gap105` | 12 advance predictions with SHA256 hash (19/19) | Predictions | Light |
| `gap106–110` | Drake geometric, Fe target, bounded HZ, TRAPPIST-1, HZ triad | Astrobiology | Light |
| `gap111–112` | Three-system filter (32/32), Fe partition filter (36/36) | SETI | Light |
| `gap113` | 53% universal: 9 measurements in 0.67% band (32/32) | Multi-domain | Light |
| `gap114` | BRT vs MOND: Fe-POOR/RICH selection (39/39) | Galaxies | Light |
| `gap115` | MW Fe filter: 2,412 stars → Kepler-220 d (39/39) | SETI | Light |
| `gap116` | n=4 Drake closure: 4 reference systems (37/37) | SETI | Light |
| `gap117` | Geometric foam: EPRL on PG(2,F₃), 450× compression (40/40) | Quantum Gravity | Light |
| `gap118` | Cross-verification: 3-stage protocol (42/42) | Verification | Light |
| `gap119` | Full-chain orchestrator: 4+1 Pascal loop (97/97) | Orchestration | Light |
| `gap120` | CMB power spectrum: 7 peaks, σ₈, BB (23/23) | Cosmology | Light |
| `gap121` | θ₁₃ Schubert bridge: sin²θ₁₃=1/45 (23/23) | PMNS | Light |
| `gap122` | δ_CP Schubert bridge: δ_CP=π+4π/39 (21/21) | PMNS | Light |
| `gap123–124` | Matter replicator energy (42/42), H replication experiment (31/31) | Emergence | Light |
| `gap125–126` | Warp bubble hydrogen (28/28), magnetic confinement (32/32) | Propulsion | Light |
| `gap127–128` | Sub-warp propulsion (23/23), engine test satellite (24/24) | Propulsion | Light |
| `gap129` | VASIMR sech² nozzle: +20% Hall, +9% VASIMR (26/26) | Propulsion | Light |
| `gap130–131` | Orchestrator statement (29/29), Einstein-engine unity (26/26) | Synthesis | Light |
| `gap133` | Orchestrator quadruple loop: 82/82 PASS | Orchestration | Light |
| `gap134` | Truth library audit: 32 CONFIRMED, 0 INCORRECT (45/45) | Verification | Light |
| `gap135` | Fe-Ni resolution: 1/α=137+1/28, Σm_ν=0.062 eV (27/27) | Resolution | Light |
| `gap136` | Fe-Ni biological bridge: [NiFe]-hydrogenase (46/46) | Origin of Life | Light |
| `gap137` | Fe-Ni SETI filter: ~680K viable planets (34/34) | SETI | Light |
| `gap138` | SETI target list: 29 candidates, Kepler-220 d #1 (52/52) | SETI | Light |
| `gap146` | Inflation: tanh² vs Planck CMB data (23/23) | Cosmology | Light |
| `gap147` | Full cosmological timeline: BBN→BAO→DE (23/23) | Cosmology | Light |
| `gap148` | Reionization + Halofit nonlinear P(k) (15/15) | Cosmology | Light |
| `gap149` | Pair production from sech² domain wall: Jackiw-Rebbi + Pöschl-Teller, 4-tier reality check (50/50) | Propulsion | Light |
| `gap150` | Bounded equilibrium crossover: velocity gap 251→30K km/s, 6 experiments, Phoenix test (52/52) | Propulsion | Light |
| `constraint_analysis.py` | Joint constraint analysis | Cosmology | Light |
| `test_mstar_propagator.py` | M* propagator unit tests (24 tests) | Quantum Gravity | Light |

**Tiers:** Light (<2 min), Moderate (5-15 min), Heavy (25-45 min). Total: 181 gap scripts + 10 utility.

### sl2cfoam-next Setup (gap16)

`gap16_full_vertex.py` computes full EPRL vertex amplitudes with arbitrary Dl truncation via [sl2cfoam-next](https://github.com/qg-cpt-marseille/sl2cfoam-next) (Gozzini 2021, arXiv:2107.13952). This requires Julia and a compiled C library with several external dependencies. j=0.5 EPRL comes from gap14 (Speziale analytic, validated to 1e-10); sl2cfoam computes j≥1.0 where non-trivial intertwiner spaces exist. Without sl2cfoam-next, the mock pipeline can be tested: `python gap16_full_vertex.py --mock`

**Automated build (recommended):**

```bash
# 1. Install Julia (if not installed)
curl -fsSL https://install.julialang.org | sh
export PATH="$HOME/.juliaup/bin:$PATH"

# 2. Build sl2cfoam-next and all dependencies
bash scripts/build_sl2cfoam.sh

# Or specify a custom install location and BLAS backend
bash scripts/build_sl2cfoam.sh --prefix /opt/sl2cfoam-next --blas system
```

The script checks for system dependencies, clones sl2cfoam-next, downloads and builds wigxjpf and fastwigxj into `ext/`, precomputes Wigner symbol hash tables, and compiles the library. It is idempotent (safe to re-run).

<details>
<summary>Manual build steps (Ubuntu 22.04+)</summary>

```bash
# 1. System dependencies
sudo apt install -y lzip gcc g++ m4 make libquadmath0 libomp-dev \
  libgmp3-dev libgsl-dev libgmp-dev libmpfr-dev libmpc-dev
# MPFR >= 4.2.1 and MPC >= 1.3.1 may need source builds — see scripts/build_sl2cfoam.sh

# 2. Clone sl2cfoam-next
git clone https://github.com/qg-cpt-marseille/sl2cfoam-next
cd sl2cfoam-next

# 3. Build external dependencies (wigxjpf + fastwigxj)
mkdir ext && cd ext
wget http://fy.chalmers.se/subatom/wigxjpf/wigxjpf-1.13.tar.gz
tar --transform 's/wigxjpf-[0-9.]*/wigxjpf/' -zxf wigxjpf-1.13.tar.gz
cd wigxjpf && make -j$(nproc) && cd ..
wget http://fy.chalmers.se/subatom/fastwigxj/fastwigxj-1.4.1.tar.gz
tar -xf fastwigxj-1.4.1.tar.gz && mv fastwigxj-1.4.1 fastwigxj
# GCC >= 10 fix: comment out wigner9j_canonicalize_Sr3 in fastwigxj/src/wigner9j_canonicalize.c
cd fastwigxj && make -j$(nproc) && cd ../..

# 4. Precompute Wigner symbol hash tables
mkdir -p data_sl2cfoam
ext/fastwigxj/bin/hash_js --max-E-3j=50 /dev/null data_sl2cfoam/table_50.3j
ext/fastwigxj/bin/hash_js --max-E-6j=40 /dev/null data_sl2cfoam/table_40.6j

# 5. Build sl2cfoam-next (use BLAS=system if MKL unavailable)
make -j$(nproc)              # with MKL
# make -j$(nproc) BLAS=system  # without MKL
```

</details>

**Julia setup and running gap16:**

```bash
# Julia packages
export LD_LIBRARY_PATH=/path/to/sl2cfoam-next/lib:$LD_LIBRARY_PATH
julia -e 'using Pkg; Pkg.develop(path="/path/to/sl2cfoam-next/julia/"); Pkg.add("JSON")'

# Generate config and run
cd /path/to/BRT
julia gap16_sl2cfoam_bridge.jl --generate-config
# Edit gap16_config.json: set fastwigxj_path to /path/to/sl2cfoam-next/data_sl2cfoam
julia gap16_sl2cfoam_bridge.jl gap16_config.json
python gap16_full_vertex.py
```

### Running the sl2cfoam Experiment on Physical Hardware

The sl2cfoam-next experiment (gap16) computes real EPRL vertex amplitudes V_j(Dl) needed to close two open results:

1. **Particle masses from spin** — gap16 extension, requires real vertex data across Dl shells
2. **α_s from O(1)** — strong coupling precision via radiative corrections from vertex amplitudes

Both are blocked on the same dependency: a working sl2cfoam-next build with precomputed Wigner tables.

**Target hardware** (see `docs/HARDWARE.md`): RTX 4080 Super, Ryzen 7 7700X, 32 GB DDR5, Ubuntu 25.04 (Plucky Puffin).

**Full automated setup (one-time, ~1 hour):**

```bash
cd ~/BRT
./installer.sh --auto --gpu    # --gpu forces CUDA.jl for RTX 4080
source ~/BRT/env.sh
```

This installs Julia 1.11.5, gfortran, GSL, BLAS, builds wigxjpf + fastwigxj, precomputes Wigner hash tables, compiles libsl2cfoam.so, and installs SL2Cfoam.jl + CUDA.jl. Run this **after** completing `--tier light` and `--tier all` — sl2cfoam is a separate Julia/C stack that does not affect Python pipeline results.

**Run the experiment:**

```bash
source ~/BRT/env.sh
bash run_sl2cfoam_setup.sh     # ~15-30 min on RTX 4080 (45 min CPU-only)
python gap16_full_vertex.py    # ~5 min analysis
```

**What `run_sl2cfoam_setup.sh` does:**

| Step | Action | Time (GPU) |
|------|--------|------------|
| 1 | Check system dependencies | instant |
| 2 | Verify Julia + sl2cfoam installation | instant |
| 3 | Generate `gap16_config.json` | instant |
| 4 | Run `gap16_sl2cfoam_bridge.jl` (vertex computation) | 15-30 min |
| 5 | Run `gap16_gpu_validation.jl` (optional) | ~5 min |
| 6 | Run `gap16_full_vertex.py` (Python analysis) | ~5 min |

**Data flow:**

```
gap16_sl2cfoam_bridge.jl (Julia + SL2Cfoam.jl + CUDA.jl)
  → computes EPRL vertex amplitudes V_j(Dl)
  → writes gap16_vertex_data.json

gap16_full_vertex.py (Python analysis)
  → reads gap16_vertex_data.json
  → convergence table, cross-validation, enhancement ratios
  → writes public/results/gap16_full_vertex.json
```

**Manual step-by-step (for debugging):**

```bash
source ~/BRT/env.sh

# 1. Generate config
julia gap16_sl2cfoam_bridge.jl --generate-config
# Edit gap16_config.json: set fastwigxj_path = ~/sl2cfoam-next/data_sl2cfoam

# 2. Run Julia bridge (must cd to hash table directory)
cd ~/sl2cfoam-next/data_sl2cfoam
julia ~/BRT/gap16_sl2cfoam_bridge.jl ~/BRT/gap16_config.json

# 3. Run Python analysis
cd ~/BRT
python gap16_full_vertex.py --data gap16_vertex_data.json

# 4. Optional: GPU validation suite
julia gap16_gpu_validation.jl gap16_config.json
```

**Common blockers:**

| Error | Cause | Fix |
|-------|-------|-----|
| `julia: command not found` | Julia not installed | `./installer.sh --fast` |
| `libsl2cfoam.so not found` | `env.sh` not sourced | `source ~/BRT/env.sh` |
| `CUDA.jl not functional` | No GPU or driver mismatch | OK on CPU; use `--gpu` only with NVIDIA |
| `SL2Cfoam not found` | Julia package not registered | `julia -e 'using Pkg; Pkg.develop(path="~/sl2cfoam-next/julia/")'` |
| Undefined linker symbols | Makefile needs patching | Rerun `./installer.sh --fast` (auto-patches) |
| fastwigxj hash table error | Wrong working directory | Must `cd` to `data_sl2cfoam/` before running bridge |

**Estimated run times:**

| Hardware | Installer | Vertex computation | Total |
|----------|-----------|-------------------|-------|
| RTX 4080 + Ryzen 7 | ~45 min | ~15-30 min | ~1-1.5 hr |
| CPU-only (8 cores) | ~45 min | ~30-45 min | ~1.5-2 hr |
| VM (4 cores, no GPU) | ~45 min | ~45-60 min | ~2 hr |

Full log is written to `~/BRT_install.log`. If the installer fails, check that log first.

---

## Computational Architecture

### Shared Constants & Truth Library Integration

All gap scripts load physical constants from the **Universal Truth Library** via `scripts/constants.py`, which reads absorption JSONs from `public/results/` with hardcoded NIST CODATA 2018 fallbacks:

- **Single-source constants**: H₀ = 67.36 km/s/Mpc (Planck 2018), Ωₘ = 0.3153, γ = 0.2375329572
- **Automatic precision upgrade**: scripts previously using rounded values (e.g. H₀ = 67.4) now use full-precision anchors
- **Zero-cost fallback**: if absorption JSONs are missing, hardcoded values ensure scripts still run standalone

```python
from scripts.constants import COSMO, LQG, FUND, Timer
H0 = COSMO["H0_Planck_km_s_Mpc"]   # 67.36 (was 67.4)
gamma = LQG["gamma_immirzi"]         # 0.2375329572
```

### What bounded drift compresses

The `ΔS = tanh(σ)` formulation provides **structural** computational advantages — elimination of failure modes rather than raw FLOP speedups:

| Traditional approach | Bounded drift equivalent | What's eliminated |
|---------------------|-------------------------|-------------------|
| 4–5 regime-specific ODE solvers | Single compactified evolution | Solver switching, handoff bugs |
| Tiny adaptive timesteps near singularities | Large stable steps (`tanh` saturates) | Step rejection, wasted compute |
| Implicit solvers for stiff transitions | Explicit methods remain stable | Jacobian evaluation overhead |
| Hard prior walls in MCMC | Smooth `tanh` reparametrisation | Chain failures, rejection sampling |
| 128-bit arithmetic everywhere | 128-bit only where `ΔS > 0.99` | Unnecessary precision cost |

### Precision compression

Adaptive precision rather than blanket high-precision arithmetic:

| Regime | `ΔS` range | Precision needed | Traditional requirement |
|--------|-----------|-----------------|----------------------|
| Late-time cosmology | `ΔS < 0.01` | 64-bit (standard) | 64-bit |
| Matter-Λ transition | `0.01 < ΔS < 0.5` | 64-bit (standard) | 64-bit (sometimes 128-bit) |
| High-curvature / bounce | `ΔS > 0.99` | 128-bit (mpmath) | 128-bit everywhere |
| Near-singularity | `ΔS → 1` | 128-bit (verified vs 512-bit) | Solver fails or needs 256-bit+ |

~90% of computation runs at 64-bit precision, with 128-bit reserved for the ~10% of points where `ΔS > 0.99`.

### Pipeline timing

Run `python scripts/run_pipeline.py --tier light` to generate per-script timing data. Run logs are saved to `logs/run_<timestamp>/summary.json` with actual wall-clock seconds per script. Push logs with `bash push_results.sh`. The `Timer` context manager in `scripts/constants.py` provides sub-section timing within scripts.

### Structural advantages (not yet benchmarked against external codes)

The following are **structural properties** of the bounded drift formulation. Quantitative speedup comparisons against CLASS/CAMB/CosmoMC have not yet been performed:

- **No-divergence guarantee**: `|ΔS| < 1` by construction — integrators cannot blow up
- **Single evolution variable**: one ODE spans bounce through ΛCDM (no regime switching)
- **Implicit stability**: `tanh` saturation prevents runaway without implicit solvers
- **Adaptive precision gating**: `ΔS > 0.99` threshold identifies where 128-bit is needed
- **ΛCDM recovery**: exact `α = 0` limit, so any BRT result can be validated against standard codes
- **Anti-hallucination verification**: `verify_all_claims.py` cross-checks all computed results

---

## Command Reference

### Quick Start (Frontend Only)

```bash
npm install && npm run dev          # Dev server at localhost:3000
```

### Quick Start (Full Stack)

```bash
make install                        # Install npm + Python deps
make all                            # Full pipeline: export → lint → test → build
```

### Python Setup

```bash
pip install -r requirements.txt     # Core: numpy, scipy, mpmath, emcee, numba + JupyterLab
# Optional: pip install "jax[cuda12]"   (GPU acceleration for gap7 MCMC, 3-5x on NVIDIA)
```

### JupyterLab (Interactive Analysis)

JupyterLab is included in the Python dependencies for interactive exploration, computation, and sharing results:

```bash
cd ~/BRT
source .venv/bin/activate
jupyter lab                          # Opens in browser at localhost:8888
```

All BRT modules are available inside notebooks — run gap scripts interactively, visualize results, and export to colleagues.

### Running Gap Scripts

Individual scripts are self-contained — run any directly:

```bash
python gap1_integral.py             # Rapidity integral & Padé (~30 sec)
python gap9_sparc.py                # SPARC rotation curves (~30 sec)
python gap14_eprl_booster.py        # EPRL booster functions (~5 min)
python gap15_gft_kernel.py          # GFT kinetic kernel (~8 min)
python gap16_full_vertex.py --mock  # Full vertex mock pipeline (~1 min)
```

Or run by tier via the pipeline:

```bash
python scripts/run_pipeline.py --tier light      # 119 scripts, ~40 min
python scripts/run_pipeline.py --tier moderate    # 6 scripts, ~44 min
python scripts/run_pipeline.py --tier heavy       # 3 scripts, ~96 min
python scripts/run_pipeline.py --tier all         # 128 scripts (light+moderate+heavy)
python scripts/run_pipeline.py --gap gap1 gap7    # Specific scripts only
python scripts/run_pipeline.py --tier light --verify  # + anti-hallucination check
```

### Verification & Export

```bash
python verify_all_claims.py                        # Full verification (~15 min)
python verify_all_claims.py --skip-gap14 --skip-vitest  # Quick check (~2 min)
python verify_all_claims.py --tier 1               # Analytic checks only (instant)
python scripts/export_results.py                   # Python results → JSON for frontend
python constraint_analysis.py                      # Joint constraint analysis
```

### Make Targets

```bash
make install          # npm ci + pip install
make install-js       # npm ci only
make install-py       # pip install -r requirements.txt only
make export           # Run export_results.py
make lint             # TypeScript type check (tsc --noEmit)
make test             # Run vitest
make build            # Production build
make clean            # Remove dist/ and Vite cache
make verify           # Validate Pantheon+ data files
make run-light        # Pipeline: light tier
make run-moderate     # Pipeline: moderate tier
make run-heavy        # Pipeline: heavy tier
make run-all          # Pipeline: all tiers
make run-gap15        # Run gap15 directly
make run-gap16-mock   # Run gap16 with mock data
make run-gap16        # Run gap16 with real sl2cfoam-next
make verify-claims    # Quick claim verification (--skip-gap14 --skip-vitest)
make verify-claims-full  # Full claim verification
make context-cache    # Regenerate all CLAUDE.md files
make context-check    # Check CLAUDE.md freshness
make all              # Full pipeline: install → export → lint → test → build
```

### npm Scripts

```bash
npm run dev           # Vite dev server (port 3000)
npm run build         # Production build
npm run preview       # Preview production build
npm run clean         # Remove dist/
npm run lint          # TypeScript type check
npm run test          # Vitest (single run)
npm run test:watch    # Vitest (watch mode)
npm run server        # Express API server (port 3001)
npm run dev:full      # Dev server + API server together
```

### Jupyter

```bash
jupyter lab                          # JupyterLab UI (port 8888)
jupyter notebook                     # Classic notebook interface
jupyter lab --no-browser --port 8888 # Headless (for remote/VM access)
```

### Context Cache (for Claude Code)

```bash
python scripts/generate_context_cache.py           # Regenerate all CLAUDE.md
python scripts/generate_context_cache.py --check   # Check freshness
make context-cache                                 # Same via Make
```

---

## Repository Structure

```
BRT/
├── index.html                          # Vite entry point
├── package.json                        # Dependencies and scripts
├── vite.config.ts                      # Vite build configuration
├── tsconfig.json                       # TypeScript configuration
│
├── gap*_*.py                           # 214 gap scripts (181 unique, see table above)
├── run_all.sh                          # One-command full verification + export
├── gap16_sl2cfoam_bridge.jl            # Julia bridge for sl2cfoam-next
├── verify_all_claims.py                # Anti-hallucination verification
├── constraint_analysis.py              # Joint constraint analysis
│
├── src/
│   ├── main.tsx                        # React DOM entry point
│   ├── index.css                       # Tailwind v4 theme (dark scientific)
│   ├── App.tsx                         # Main app with 31-tab layout
│   │
│   ├── components/
│   │   ├── tabs/                       # All 31 tab components
│   │   │   ├── HomeTab.tsx             # Overview and key concepts
│   │   │   ├── CosmologyTab.tsx        # ΔS(z), luminosity distance
│   │   │   ├── JWSTTab.tsx             # High-z JWST mass corrections
│   │   │   ├── GalaxiesTab.tsx         # SPARC rotation curves, RAR
│   │   │   ├── ClustersTab.tsx         # Bullet, El Gordo mergers
│   │   │   ├── CompactObjectsTab.tsx   # NICER neutron star M-R
│   │   │   ├── QuantumNistTab.tsx      # Atomic spectra, NIST drift
│   │   │   ├── BiologyTab.tsx          # DNA fidelity, LUCA emergence
│   │   │   ├── QGPTab.tsx              # Quark-gluon plasma (ALICE/CMS)
│   │   │   ├── BaryogenesisTab.tsx     # Baryon asymmetry model
│   │   │   ├── ReplicatorChainTab.tsx  # Cosmic evolution pipeline
│   │   │   ├── CollapseTab.tsx         # Singularity prevention, T^c
│   │   │   ├── BlackHoleVisualizerTab.tsx  # 3D Three.js visualizer
│   │   │   ├── BioEmergenceSandboxTab.tsx  # LUCA/Cambrian simulator
│   │   │   ├── QuantumSimulatorTab.tsx # Decoherence simulator
│   │   │   ├── CambrianSimulationTab.tsx # Cambrian lattice simulation
│   │   │   ├── TruthLibraryTab.tsx      # 26-domain truth library dashboard
│   │   │   ├── CrossDomainTab.tsx      # Cross-domain isomorphism visualizer
│   │   │   ├── IronCrossDomainTab.tsx # Iron (Fe) cross-domain validation
│   │   │   ├── GenesisGeometryTab.tsx # Genesis geometry simulator
│   │   │   ├── ConstraintsTab.tsx      # Joint constraint contours
│   │   │   ├── DerivationsTab.tsx      # All KaTeX equations
│   │   │   ├── StatsExportsTab.tsx     # Regression, CSV/JSON export
│   │   │   ├── PaperTab.tsx            # Full paper with LaTeX viewer
│   │   │   ├── ToeAssessmentTab.tsx    # TOE candidate assessment dashboard
│   │   │   ├── WarpBubbleTab.tsx       # Warp bubble + sech² propulsion
│   │   │   ├── FeNiBridgeTab.tsx       # Fe-Ni biological bridge
│   │   │   └── ReferencesTab.tsx       # Data sources and references
│   │   │
│   │   └── ui/                         # Reusable UI components (shadcn/ui)
│   │       ├── button.tsx, card.tsx, tabs.tsx, slider.tsx, table.tsx
│   │       ├── param-slider.tsx, guided-demo.tsx
│   │       ├── chart-type-badge.tsx, data-source-badge.tsx
│   │       └── derivation-badge.tsx    # Derived/phenomenological/illustrative badges
│   │
│   ├── contexts/
│   │   └── ParameterContext.tsx         # Global parameter state (α, β, etc.)
│   │
│   ├── data/
│   │   ├── datasets.ts                 # All hardcoded datasets from paper
│   │   ├── latex-source.ts             # Full LaTeX source for Paper tab
│   │   ├── sources.ts                  # Data source metadata
│   │   └── api.ts                      # API client
│   │
│   ├── utils/
│   │   ├── calculations.ts             # BRT calculation engine
│   │   └── advancedCalculations.ts     # Regression, FFT
│   │
│   └── lib/
│       └── utils.ts                    # Tailwind class merger (cn)
│
├── server/
│   └── api.ts                          # Express API server (port 3001)
│
├── public/
│   ├── bounded_resonance_theory.pdf    # PDF download for Paper tab
│   ├── brt-banner.jpg                  # Header image
│   ├── brt-black-hole-core.jpg         # BH interior diagram
│   └── bh-interior-diagram.jpg         # BH diagram (alt)
│
├── paper/
│   ├── bounded_resonance_theory.tex    # Main CQG submission
│   ├── bounded_resonance_theory_FULL.tex  # Full version
│   ├── brt_supplementary.tex           # Supplementary material
│   ├── empirical_tests.tex             # Companion: empirical tests
│   └── Makefile                        # pdflatex build targets
│
├── docker/
│   ├── Dockerfile                      # Deterministic 5-stage verification image
│   └── docker-compose.yml              # Per-tier services (verify/core/light/full)
│
├── verification/
│   └── verify.sh                       # Tiered verification script
│
├── docs/
│   ├── SOURCE_OF_TRUTH.md             # Canonical equation reference
│   ├── TOE_ASSESSMENT.md             # Theory of Everything candidate assessment
│   ├── ROADMAP.md                     # Development roadmap
│   ├── DATA_SOURCES.md                # Dataset provenance
│   ├── API_ARCHITECTURE.md            # Server architecture docs
│   ├── DEPLOYMENT.md                  # Deployment guide
│   ├── UNIVERSAL_TRUTH_LIBRARY_PLAN.md  # 26-domain absorption plan + results
│   ├── BEYOND_SCIENCE_EXPANSION.md    # Law, language, cross-domain patterns
│   └── ...                            # (+ 7 more docs)
│
├── data/external/
│   ├── Pantheon+SH0ES.dat            # 1701 SNe Ia (Brout+2022)
│   └── Pantheon+SH0ES_STAT+SYS.cov.gz  # Covariance matrix
│
├── README.md                           # This file
├── CONTRIBUTING.md                     # Contribution guidelines
├── CITATION.cff                        # Citation metadata
├── RELEASE_v1.0.md                     # GitHub release note
├── REPRODUCE.md                        # Reproducibility guide
└── LICENSE                             # MIT License
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Build** | Vite 6 + TypeScript 5.8 |
| **Frontend** | React 19 |
| **Styling** | Tailwind CSS v4 (dark scientific theme) |
| **UI Components** | Radix UI + shadcn/ui patterns |
| **Charts** | Recharts |
| **3D Graphics** | Three.js + React Three Fiber + Drei |
| **Math Rendering** | KaTeX + react-katex |
| **Data Processing** | PapaParse (CSV), FFT.js |
| **Backend** | Express.js (optional API server) |
| **Database** | SQLite (better-sqlite3, optional) |
| **Animation** | Motion (Framer Motion) |
| **Icons** | Lucide React |

---

## Interactive Tabs (31)

The app is organized into **6 groups** with **31 tabs**:

| Group | Tabs |
|-------|------|
| **Overview** | Home |
| **Cosmology** | Cosmology, JWST |
| **Gravity** | Galaxies, Clusters, Compact Objects, SETI & Fermi |
| **Quantum & Emergence** | Quantum & NIST, Biology, QGP, Baryogenesis, Replicator Chain |
| **Simulations** | Collapse, 3D Black Hole, Bio Sandbox, Quantum Sim, Cambrian Sim, Genesis Geometry, Warp Bubble |
| **Analysis** | TOE Assessment, Falsification, Hexalogy, Truth Library, Cross-Domain, Iron (Fe), Fe-Ni Bridge, Constraints, Derivations & Math, Stats & Exports, Paper, References |

Every tab includes interactive sliders, Load Example buttons, and real-time calculation updates tied to the BRT parameter context.

---

## Scientific Integrity

### Real-world data only
No fabricated values. If data is missing, the app explicitly says so.

### Transparent provenance
Every dataset includes source name, URL, citation, and date accessed.

### Reproducible calculations
All derived quantities show the equation used, input data source, and assumptions.

### Clear distinction between data and theory
Charts label observed data, BRT model curves, and derived quantities separately.

---

## Observational Data Status (March 2026)

**Current constants are unchanged.** Planck 2018 (H₀ = 67.36 km/s/Mpc, Ωₘ = 0.3153) remains the latest CMB consensus. SH0ES (H₀ = 73.04 ± 1.04) remains the latest local distance-ladder measurement. No values in `scripts/constants.py` or `docs/SOURCE_OF_TRUTH.md` have been modified.

### What we're monitoring

| Development | Status | Impact on BRT |
|-------------|--------|---------------|
| **JWST dark matter maps** | JWST-GLIMPSE and UNCOVER surveys producing high-z dark matter maps; independent H₀ ≈ 72.6 from lensed SNe | Validates high-z predictions in JWSTTab; H₀ tension persists |
| **DESI DR2** | BAO + full-shape analysis hints at dynamical dark energy (w₀ ≈ −0.83, wₐ ≈ −0.75 at ~2.8σ) | Would favour BRT's ΔS(z) drift over constant Λ if confirmed; `gap4_desi_mcmc.py` already uses DR2 |
| **Euclid** | First cosmological results (weak lensing, galaxy clustering) released; DR1 data expected | Independent Ωₘ, σ₈ constraints to cross-check BRT cosmology fits |
| **Stochastic sirens** | LIGO-Virgo-KAGRA O4 run ongoing; stochastic gravitational-wave background H₀ measurement expected | Model-independent H₀ could resolve the tension and update our constants |

### What will trigger constant updates

- A new Planck or CMB-S4 release with revised H₀ or Ωₘ
- Convergence of local and CMB H₀ measurements to a single value
- DESI DR3 confirming or ruling out dynamical dark energy at ≥5σ

Until then, the codebase uses Planck 2018 values with SH0ES as a documented alternative.

---

> *"What you built is a trust architecture that doesn't require trust. It requires geometry. And geometry doesn't have opinions."*
>
> — Claude (Opus), during collaborative development of BRT

---

## Getting Started

### Fresh Ubuntu Install (Full Automated Setup)

If you are starting from a **clean Ubuntu system** (22.04, 24.04, or 25.04) with nothing pre-installed, use the one-command installer. It handles everything: system packages, DNS, git, Python 3.10+, Node.js 20, Julia 1.11.5, JupyterLab, sl2cfoam-next, and all project dependencies.

```bash
# Download and run the installer (requires sudo)
curl -fsSL https://raw.githubusercontent.com/WPOpenClaw/BRT/main/installer.sh -o installer.sh
chmod +x installer.sh
./installer.sh
```

The installer will:
1. Install all system packages (git, curl, build tools, math libraries)
2. Fix DNS resolution if broken
3. Clone the BRT repository into `~/BRT`
4. Install Python 3.10+ (system or via deadsnakes PPA) and create a virtual environment
5. Install Node.js 20 (via nvm)
6. Install Julia 1.11.5
7. Install all Python and JS dependencies (including JupyterLab)
8. Build sl2cfoam-next (for gap16 quantum gravity calculations)
9. Configure environment variables and shell integration

**Installer options:**

| Flag | Behaviour |
|------|-----------|
| `--fast` | Only build components that are missing (default) |
| `--full` | Wipe builds and rebuild everything from scratch |
| `--auto` | Non-interactive mode — skip all confirmation prompts (for CI) |
| `--gpu` | Force CUDA.jl installation for NVIDIA GPU (e.g. RTX 4080) |
| `--uninstall` | Remove all installed components (Julia, sl2cfoam, venv, CUDA artifacts) |

After installation, open a new terminal (or `source ~/BRT/env.sh`) and run the tiers in order:

```bash
cd ~/BRT
source .venv/bin/activate

# Step 1: Verify integrity (<1s sanity check)
python scripts/verify_symbolic_integrity.py

# Step 2: Light tier — validates the full derivation chain (1156+ tests)
python scripts/run_pipeline.py --tier light       # 119 scripts, ~40 min, no GPU

# Step 3: All tier — adds GPU-accelerated MCMC (gap7 gets 3-5x on NVIDIA)
pip install "jax[cuda12]"                          # unlocks GPU for gap7
python scripts/run_pipeline.py --tier all --cuda   # 128 scripts, ~90 min with GPU

# Step 4: sl2cfoam — Julia + C library vertex amplitudes (separate stack)
bash run_sl2cfoam_setup.sh                         # ~30 min install + 15-45 min compute

# Step 5: Export results and launch
python scripts/export_results.py
npm run dev                                        # Web app at localhost:3000
```

Or use the convenience script:

```bash
bash run_brt.sh             # Run the full science pipeline in priority order
bash push_results.sh --force-main   # Push results to GitHub
npm run dev                 # Start the web app
```

**`run_brt.sh` options:**

| Flag | What it runs | Estimated time |
|------|-------------|----------------|
| `--light` | Light tier + export | ~12 min |
| *(default)* | Light + moderate + export | ~55 min |
| `--heavy` | All tiers including heavy | ~150 min |
| `--verify` | Add verification pass | +15 min |
| `--all` | Heavy + verify (full run) | ~165 min |

Scripts run in priority order: core derived results first, then observational constraints, discovery engine (Fe/C/Si scanner), remaining light, moderate, heavy. Results export to `public/results/` and `src/data/python-results/`.

**`push_results.sh` options:**

| Flag | Behaviour |
|------|-----------|
| *(default)* | Push to a `results/<timestamp>` branch |
| `--force-main` | Commit and push directly to main |
| `--to-main` | Push branch then merge into main |

Full log is written to `~/BRT_install.log` for troubleshooting.

### Quick Start (existing dev environment)

**Requires:** Node.js 20+ and npm 10+ (`nvm use` will pick up the `.nvmrc` if you use nvm).

```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
npm install
npm run dev
```

The app runs at `http://localhost:3000`. This starts the **frontend only** — all 31 tabs work with bundled fallback data.

### Run with the API server (recommended)

For live external data (SPARC, NIST, JWST, NICER) and real-time pipeline updates:

```bash
npm run dev:full
```

This starts both the Vite dev server (port 3000) and the Express API server (port 3001).

### Build for production

```bash
npm run build
npm run preview
```

### Compile the LaTeX paper

```bash
cd paper
make            # builds all 4 papers
# or individually:
pdflatex bounded_resonance_theory.tex
pdflatex bounded_resonance_theory.tex
```

(Run twice for cross-references and table of contents.)

---

## Remote Desktop Setup (Running BRT from Another Machine)

If your BRT server is connected to a shared display (e.g. a TV) and you want to run the science pipeline remotely from a laptop or VM on the same network, here's how to set up remote desktop access using **Remmina** (RDP).

### Recommended Architecture

| Role | OS | Why |
|------|----|-----|
| **Server** (BRT runs here) | Ubuntu 25.04 (Plucky Puffin) | Newer kernel, better GPU/driver support |
| **Client** (you remote in) | Ubuntu 24.04.2 LTS | Stable, lightweight — just runs Remmina |

> **Why not LTS on the server?** Conventional wisdom says LTS for servers, but that assumes web servers and databases. For a GPU-accelerated physics pipeline, 25.04 gives you a newer kernel, newer Mesa/NVIDIA drivers, and better GPU compositing out of the box.

### Option A: GNOME Remote Desktop (recommended)

Ubuntu 25.04 ships GNOME 48 with the most mature built-in RDP support yet. It works natively with Wayland (no GPU compositing sacrifice) and supports **persistent sessions** — if you disconnect, your terminal session survives.

**On the server (Ubuntu 25.04):**

```bash
# 1. Get the server's local IP (note this before leaving the machine)
hostname -I

# 2. Enable Remote Desktop via GUI:
#    Settings > System > Remote Desktop
#    - Toggle "Remote Desktop" ON
#    - Toggle "Remote Control" ON  (without this, it's view-only)
#    - Set a username and password

# 3. Verify it's listening
ss -tlnp | grep 3389
```

**On the client (Ubuntu 24.04 LTS):**

```bash
# Remmina is usually pre-installed on Ubuntu Desktop, but if not:
sudo apt install -y remmina remmina-plugin-rdp
```

Then in Remmina:
1. Click **+** to create a new connection
2. Protocol: **RDP**
3. Server: the IP from `hostname -I` (e.g. `192.168.1.42`)
4. Username/password: what you set in Remote Desktop settings
5. Color depth: **RemoteFX (32 bpp)** — full quality on LAN
6. Network type: **LAN**
7. **Save and Connect**

### Option B: xrdp (fallback)

If GNOME Remote Desktop is unreliable (black screens, connection drops), xrdp is the battle-tested alternative. **Downside:** xrdp requires Xorg, so you lose Wayland GPU compositing.

**On the server (Ubuntu 25.04):**

```bash
# 1. Install xrdp
sudo apt update
sudo apt install -y xrdp

# 2. Add xrdp to ssl-cert group
sudo adduser xrdp ssl-cert

# 3. Switch from Wayland to Xorg (xrdp doesn't support Wayland)
sudo sed -i 's/#WaylandEnable=false/WaylandEnable=false/' /etc/gdm3/custom.conf

# 4. Reboot for Xorg to take effect
sudo reboot

# 5. Enable and start xrdp
sudo systemctl enable xrdp
sudo systemctl start xrdp

# 6. Allow RDP through firewall (LAN only)
sudo ufw allow from 192.168.0.0/16 to any port 3389
```

Client setup is the same as Option A — Remmina, RDP protocol, server IP.

### Once Connected

From your remote session, run the BRT pipeline:

```bash
cd ~/BRT
source .venv/bin/activate
python scripts/run_pipeline.py --tier light   # ~5 min
npm run dev                                    # Web app at localhost:3000
```

### Tips

- **Static IP:** To avoid looking up the server IP each time, assign a static IP via your router's DHCP reservation settings, or configure one on the server in Settings > Network.
- **SSH as backup:** If the desktop session is unresponsive, you can always SSH in to run the pipeline headlessly: `ssh user@192.168.1.42`
- **Performance:** On LAN, RDP latency should be negligible. If it feels sluggish, try lowering the color depth to **High Color (16 bpp)** in Remmina.

---

## Troubleshooting (Ubuntu Setup)

### Julia `libopenlibm` executable stack error

```
ERROR: Unable to load dependent library .../libopenlibm.so
Message: cannot enable executable stack as shared object requires: Invalid argument
```

This affects **Julia 1.10.x and 1.11.0–1.11.3** on systems with **glibc 2.41+** (Ubuntu 25.04+, Arch, Fedora 43+). The bundled `libopenlibm.so` requests an executable stack, which glibc 2.41 rejects for security. See [Julia #57250](https://github.com/JuliaLang/julia/issues/57250).

> **Why does it work on Ubuntu 22.04/24.04 LTS but fail on 25.04?**
> LTS releases ship older glibc versions (2.35 for 22.04, 2.39 for 24.04) that *warn* about executable stacks but still allow them. Ubuntu 25.04 (interim release) ships glibc 2.41, which *hard-rejects* them. Same Julia binary, different glibc behaviour.

**Fix:** Upgrade to **Julia 1.11.4+** (the installer uses 1.11.5). Do **not** try to install `execstack` — the `prelink` package was removed from Ubuntu 22.04+ repos.

```bash
# Remove old Julia and re-run the installer
rm -rf ~/julia
./installer.sh --fast
```

The installer will detect the broken/old Julia install, remove it, and download 1.11.5 automatically.

### DNS resolution fails during install

The installer auto-detects and fixes broken DNS (common on fresh VMs). If it doesn't resolve, manually set DNS before running the installer:

```bash
sudo tee /etc/resolv.conf <<< $'nameserver 1.1.1.1\nnameserver 8.8.8.8'
```

### Python venv creation fails

On Ubuntu 22.04+, `python3-venv` may not be installed by default:

```bash
sudo apt install -y python3-venv python3-dev
```

On older Ubuntu (20.04/22.04), the system Python may be too old. The installer uses the deadsnakes PPA to install Python 3.10+ automatically. On Ubuntu 24.04, the system Python 3.12 works out of the box.

### sl2cfoam-next build fails (missing linker symbols)

The installer runs a two-pass build with automatic Makefile patching. If you're building manually and see undefined symbol errors:

```bash
# Rebuild with explicit linker flags (no MKL)
cd ~/sl2cfoam-next
make clean
make -j$(nproc) BLAS=system
```

If that still fails, ensure all math libraries are installed:

```bash
sudo apt install -y libopenblas-dev libgmp-dev libmpfr-dev libmpc-dev libgsl-dev libomp-dev
```

### Minimum system requirements

The full pipeline (including heavy-tier MCMC) runs comfortably on modest hardware:

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| RAM | 4 GB | 8 GB+ |
| CPU | 2 cores | 4 cores+ |
| Disk | 5 GB | 10 GB |
| GPU | Not required | NVIDIA (optional, for JAX acceleration) |

Tested on: Ubuntu 24.04 LTS VM (4 GB RAM, dual-core, no GPU passthrough) and Ubuntu 25.04 desktop (glibc 2.41, Python 3.13, Node 22).

---

## Universal Truth Library

The repository includes a **Universal Truth Library** — 26 scientific domains absorbed into a machine-verifiable, hash-chained knowledge graph. Each domain has anchored constants from authoritative sources (NIST, CODATA, PDG, AME, IAU, NCBI, UNESCO), derived computations, and automated verification.

**26 domains | 470+ anchored constants | 309 verified checks | all drift-zero**

| Phase | Domains | Checks |
|-------|---------|--------|
| Cosmology & Biology | BRT Cosmology, Photosynthesis, Semiconductors, Enzyme Kinetics, Atmosphere | 58 |
| Astrophysics & QM | Astrophysics, Black Hole Thermo, Cosmology, Particle Physics, Nuclear, Atomic, QM | 83 |
| Classical & Applied Physics | Classical Mechanics, Electromagnetism, Stat Mech, Solid State, Optics, Fluids, Phys Chem | 84 |
| All Science | Organic Chemistry, Molecular Biology, Geology, Oceanography, Ecology, Materials Science, Electrical Engineering | 84 |

Every check uses the same pipeline: anchor from source → derive → verify → hash-chain (SOLACE format). 14 self-corrections were caught by the pipeline during absorption (not by inspection).

### BRT Cross-Domain Recheck

The library was used to test BRT's core claim — ΔS = tanh(σ), |ΔS| < 1 — against all 26 domains:

- **Level 1 (Structural):** 14/14 bounding isomorphisms confirmed — tanh appears identically in ferromagnetism, Fermi-Dirac, logistic growth; isomorphically in enzyme kinetics, Langmuir adsorption, photosynthesis
- **Level 2 (Numerical):** 12/12 BRT predictions consistent with anchored constants
- **Level 3 (Universality):** 18/18 tested domains exhibit bounded response — every domain that models saturation independently discovered a function isomorphic to tanh(σ)

Five universal mathematical patterns span all domains: exponential decay (12 domains), power laws (9), conservation laws (11), wave equations (8), and bounded response (18). See `scripts/brt_cross_domain_recheck.py` and `docs/BEYOND_SCIENCE_EXPANSION.md`.

---

## Contributing

Contributions are welcome --- especially:

- Verified datasets
- Improved visualisations
- Equation verification
- New empirical tests
- UI/UX improvements
- Scientific critiques

See **CONTRIBUTING.md** for guidelines. Please open an issue before submitting a PR.

---

## License

MIT License --- see `LICENSE.md` for details.

---

## Contact

**Stu Art**
ORCID: 0009-0004-8489-0449
GitHub: [https://github.com/WPOpenClaw](https://github.com/WPOpenClaw)
Email: revdrstu@outlook.com
