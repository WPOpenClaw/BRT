# BRT Reproducibility Guide

> Everything needed to verify every claim from scratch.

---

## Quick Start (< 2 minutes)

```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
python -m venv .venv && source .venv/bin/activate
pip install numpy
python scripts/verify_symbolic_integrity.py   # < 1 sec
```

If that prints `ALL CHECKS PASSED`, the codebase is intact.

---

## Run Any Single Script

Every gap script is self-contained. No cross-imports. No database.

```bash
python gap37_lie_algebra.py              # tanh uniqueness (16/16)
python gap51_z118_pascal_identity.py              # d=4, Z=118 (20/20)
python gap90_gauge_geometry.py           # gauge group (28/28)
python gap94_gauge_dynamics.py           # Yang-Mills from holonomy (32/32)
python gap95_fermion_emergence.py        # fermions at 0.800 (41/41)
python gap96_gravity_from_geometry.py    # gravity from curvature (31/31)
python gap101_perturbative_amplitudes.py # Feynman rules from PG(2,F₃) (39/39)
python gap102_g_h0_single_anchor.py      # H₀ = 67.29 from G (10/10)
python gap103_omega_b_correction.py      # Ω_b tension = r (20/20)
python gap104_convergence_band.py        # r robustness across band (19/19)
python gap105_advance_predictions.py     # 12 advance predictions (19/19)
python gap121_theta13_schubert_bridge.py # θ₁₃ Schubert bridge (23/23)
python gap122_delta_cp_bridge.py         # δ_CP Schubert bridge (21/21)
python gap170_exotic_magic.py            # exotic magic numbers (29/29)
python gap171_tau_mu_ratio.py            # τ/μ = 185/11 (17/17)
python gap172_alpha_second_order.py      # 1/α = 137.036 (18/18)
python gap173_alpha_s_running.py         # α_s(M_Z) = 0.1179 (24/24)
python gap174_baryon_dm_precision.py     # Ω_b + DM/baryon (30/30)

# Chemistry and biology bridge
python gap60_chemistry_d4.py            # molecular geometry from d=4 (42/42)
python gap136_fe_ni_biological_bridge.py # Fe-Ni → life chain (46/46)
python gap197_pharmacology_qubit_measurement.py # receptor = d=4 register (42/42)
```

Each script:
- Prints numbered PASS/FAIL for every test
- Exports results to `public/results/<name>.json`
- Returns exit code 0 on all-pass, 1 on any failure

---

## Run the Full Pipeline

```bash
# Light tier: 117 scripts, ~12 min
python scripts/run_pipeline.py --tier light

# Export all results to JSON
python scripts/export_results.py
```

---

## Dependencies

### Minimal (runs ~80% of scripts)
- Python 3.10+
- NumPy

### Full (runs all scripts)
- Python 3.10+
- NumPy
- SciPy (for gap9, gap93, and a few optimization scripts)
- Matplotlib (for figure generation only)

### Optional
- Node.js 18+ (for the React frontend: `npm install && npm run build`)
- Julia 1.9+ (for sl2cfoam bridge scripts)

---

## One-Line Reproduce Commands

```bash
# Integrity only (< 1 s):
python scripts/verify_symbolic_integrity.py

# Core verification (~2 min):
bash verification/verify.sh core

# Full pipeline (~15 min):
bash run_all.sh light

# Docker single command:
docker build -f docker/Dockerfile -t brt-verify . && docker run brt-verify

# Docker Compose (choose a tier):
docker compose -f docker/docker-compose.yml run verify   # integrity
docker compose -f docker/docker-compose.yml run core     # core
docker compose -f docker/docker-compose.yml run light    # light pipeline
docker compose -f docker/docker-compose.yml run full     # everything
```

## Docker

The Dockerfile and docker-compose.yml live in `docker/`.
The image runs all derived scripts during build (stages 1-5) and defaults
to the light pipeline on `docker run`.

```bash
docker build -f docker/Dockerfile -t brt-verify .
docker run brt-verify
```

---

## What Each Tier Verifies

| Tier | Scripts | Time | What it checks |
|------|---------|------|----------------|
| `integrity` | 1 | < 1s | SHA256 chain, symbolic anchors |
| `core` | 11 | < 30s | Uniqueness theorems + key derivations + closures |
| `light` | 117 | ~12 min | All derived + phenomenological scripts |
| `full` | 134 | ~30 min | Everything including exploratory |

---

## File Layout

```
BRT/
├── gap*.py                      # 214 gap scripts (181 unique, the science)
├── run_all.sh                   # One-command full verification + export
├── scripts/
│   ├── run_pipeline.py          # Pipeline runner
│   ├── verify_symbolic_integrity.py  # Integrity checker
│   ├── export_results.py        # JSON export
│   └── generate_figures.py      # Publication figures
├── verification/
│   └── verify.sh                # Tiered verification (integrity/core/light/full)
├── docker/
│   ├── Dockerfile               # Deterministic verification image
│   └── docker-compose.yml       # Compose services per tier
├── paper/                       # LaTeX sources and compiled PDFs
├── docs/
│   ├── BRT_CORE_STRUCTURE.md    # 7 pillars (external review)
│   ├── TOE_ASSESSMENT.md        # Scoring + arXiv metadata
│   ├── SOURCE_OF_TRUTH.md       # Canonical reference
│   ├── UNIVERSAL_TRUTH_TABLE.md # All derived constants (15 tiers)
│   ├── VERIFICATION_REPORT.md   # Audit results
│   └── figures/                 # Publication figures
├── public/results/              # JSON output from every script
├── LICENSE                      # MIT
├── CONTRIBUTING.md              # How to contribute
├── RELEASE_v1.0.md              # GitHub release note
├── REPRODUCE.md                 # This file
└── CLAUDE.md                    # Project instructions
```

---

## Verification Philosophy

1. **Zero free parameters** in derived chains. The computation IS
   the verification — if the algebra is wrong, the test fails.

2. **Every claim has a script.** No claim exists only in prose.

3. **470+ anchored constants** from NIST, CODATA, AME 2020,
   Planck 2018, PDG 2024. SHA256-chained via .solace files.

4. **Binary pass/fail.** No partial credit. No "close enough."
   Each test has an explicit tolerance and a PASS/FAIL verdict.

5. **Self-contained scripts.** No script imports from another
   gap script. Every file can be read and verified independently.

---

## Contact

Repository: https://github.com/WPOpenClaw/BRT
Issues: https://github.com/WPOpenClaw/BRT/issues
