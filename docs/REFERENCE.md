# BRT Reference Guide

Detailed reference material for the BRT project. See [README](../README.md) for overview and quick start.

---

## Command Reference

### Pipeline

```bash
python scripts/run_pipeline.py --tier quick       # ~6s fast verification
python scripts/run_pipeline.py --tier light        # 119 scripts, ~40 min
python scripts/run_pipeline.py --tier moderate     # 6 scripts, ~44 min
python scripts/run_pipeline.py --tier heavy        # 3 scripts, ~96 min
python scripts/run_pipeline.py --tier all          # everything
python scripts/run_pipeline.py --tier light --chunk 20 --resume  # chunked + auto-resume
python scripts/run_pipeline.py --gap gap1 gap7     # specific scripts
```

### Verification

```bash
python scripts/verify_symbolic_integrity.py        # <1s integrity check
python verify_all_claims.py                        # full verification (~15 min)
python verify_all_claims.py --skip-gap14 --skip-vitest  # quick (~2 min)
python scripts/export_results.py                   # Python → JSON for frontend
```

### Frontend

```bash
npm run dev           # Vite dev server (port 3000)
npm run build         # Production build
npm run preview       # Preview production build
npm run test          # Vitest (single run)
npm run server        # Express API server (port 3001)
npm run dev:full      # Dev server + API server together
```

### Make Targets

```bash
make install          # npm ci + pip install
make all              # Full pipeline: install → export → lint → test → build
make run-light        # Pipeline: light tier
make run-all          # Pipeline: all tiers
make verify-claims    # Quick claim verification
make context-cache    # Regenerate all CLAUDE.md files
```

### Convenience Scripts

```bash
bash run_all.sh light          # One-command verification + export
bash run_brt.sh                # Full science pipeline in priority order
bash run_brt.sh --light        # Light tier + export (~12 min)
bash run_brt.sh --all          # Heavy + verify (~165 min)
bash push_results.sh --force-main  # Push results to GitHub
```

---

## Python Analysis Scripts

190 gap scripts + 10 utility. Run individually or via pipeline. **Tiers:** Light (<2 min), Moderate (5-15 min), Heavy (25-45 min).

| Series | Scripts | Tests | Key Result |
|--------|---------|-------|------------|
| Foundations | gap35-39 | 37/37 | tanh UNIQUE, Poincare UNIQUE |
| Pascal | gap44-46 | 139/139 | Periodic table = Pascal at d=4 |
| Z=118 | gap51 | 20/20 | d=4 unique via Pascal identity |
| Couplings | gap55-58 | 91/91 | ALL couplings from d=4 |
| Chemistry | gap60-67 | 295/295 | Molecular geometry from d=4 |
| Null + masses | gap71-72 | 74/74 | All SM fermion masses |
| Gravity + CKM | gap73-74 | 49/49 | G from d=4, full CKM |
| Cosmology | gap78-81 | 84/84 | Omega_Lambda, inflation, DM, baryogenesis |
| Lagrangian | gap85-88 | 63/63 | L from 3 axioms, zero free params |
| Gauge | gap89-92 | 101/101 | SU(3)xSU(2)xU(1) derived |
| Dynamics | gap94-96 | 104/104 | Gauge, fermion, gravity emergence |
| Frontier | gap99-105 | 176/176 | Periodic table, amplitudes, H0, predictions |
| PMNS bridge | gap121-122 | 44/44 | All 4 PMNS sub-percent |
| SETI | gap115-116, 137-138 | 162/162 | Kepler-220 d priority target |
| Propulsion | gap125-131 | 159/159 | Warp bubble, sech2 nozzle |
| Orchestrator | gap119, 133 | 179/179 | Quadruple loop, truth cycle |
| Precision | gap170-174 | 118/118 | tau/mu, 1/alpha, alpha_s, baryon+DM |
| Observer | gap184-187 | 122/122 | Dimension tower d=4/7/11 |
| Scattering | gap192 | 28/28 | 2->2 amplitudes, UV finite |

Full script-by-script listing in [CLAUDE.md](../CLAUDE.md) Script Series table.

---

## Repository Structure

```
BRT/
├── gap*_*.py                    # 190 gap scripts (self-contained)
├── run_all.sh                   # One-command verification
├── verify_all_claims.py         # Anti-hallucination verification
│
├── src/                         # React 19 frontend (31 tabs, 6 groups)
│   ├── components/tabs/         # All tab components
│   ├── utils/                   # Calculation engine (matches Python)
│   ├── data/                    # Datasets, LaTeX source
│   └── contexts/                # Global parameter state
│
├── scripts/                     # Pipeline, export, verification
├── server/                      # Express API (:3001) + Ollama bridge
├── docs/                        # SOURCE_OF_TRUTH, technical docs
├── paper/                       # LaTeX papers for CQG submission
├── bridge/                      # BRT <-> OpenClaw <-> WPOpenClaw
├── public/                      # Static assets + results JSON
├── data/external/               # Pantheon+SH0ES (1701 SNe Ia)
└── docker/                      # Deterministic verification image
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Build | Vite 6 + TypeScript 5.8 |
| Frontend | React 19 |
| Styling | Tailwind CSS v4 (dark scientific theme) |
| UI | Radix UI + shadcn/ui |
| Charts | Recharts |
| 3D | Three.js + React Three Fiber + Drei |
| Math | KaTeX + react-katex |
| Backend | Express.js (optional) |
| Animation | Motion (Framer Motion) |
| Icons | Lucide React |

---

## Interactive Tabs (31)

| Group | Tabs |
|-------|------|
| **Overview** | Home |
| **Cosmology** | Cosmology, JWST |
| **Gravity** | Galaxies, Clusters, Compact Objects, SETI & Fermi |
| **Quantum & Emergence** | Quantum & NIST, Biology, QGP, Baryogenesis, Replicator Chain |
| **Simulations** | Collapse, 3D Black Hole, Bio Sandbox, Quantum Sim, Cambrian Sim, Genesis Geometry, Warp Bubble |
| **Analysis** | TOE Assessment, Falsification, Hexalogy, Truth Library, Cross-Domain, Iron (Fe), Fe-Ni Bridge, Constraints, Derivations & Math, Stats & Exports, Paper, References |

---

## Glyph Compression

BRT includes a glyph compression system — extracting geometric structure from physical constants to predict results without expensive computation.

1. **Ratio scanner** (gap20-31): Scan pairwise ratios of constants against symbolic targets (7/8, 5/6, 9/8, pi, 1/alpha)
2. **Glyph** = normalized histogram of target hits — a geometric fingerprint
3. **Key identity** (gap21): `V_j(Dl=n, j) = <j+n>` — amplitude depends only on total spin

**Result:** 652x speedup over full SL(2,C) quadrature. Same targets appear independently across quantum (EPRL), atomic (iron), and galactic (rotation curves) scales.

```bash
python gap21_dl_corrections.py     # EPRL glyph compression
python gap26_iron_geometry.py      # Fe-method: 1069 ratio matches
python gap44_periodic_table_geometry.py  # 118 elements -> parent glyph
```

---

## Universal Truth Library

26 scientific domains absorbed into a machine-verifiable, hash-chained knowledge graph.

**26 domains | 470+ anchored constants | 309 verified checks | all drift-zero**

| Phase | Domains | Checks |
|-------|---------|--------|
| Cosmology & Biology | BRT Cosmology, Photosynthesis, Semiconductors, Enzyme Kinetics, Atmosphere | 58 |
| Astrophysics & QM | Astrophysics, Black Hole Thermo, Cosmology, Particle Physics, Nuclear, Atomic, QM | 83 |
| Classical & Applied | Classical Mechanics, EM, Stat Mech, Solid State, Optics, Fluids, Phys Chem | 84 |
| All Science | Organic Chem, Molecular Biology, Geology, Oceanography, Ecology, Materials, EE | 84 |

Pipeline: anchor from source -> derive -> verify -> hash-chain (SOLACE format). 14 self-corrections caught during absorption.
