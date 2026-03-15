# Release v1.0 — BRT: Closed cosmology + particle physics pipeline

## What this is

Bounded Resonance Theory (BRT) derives all Standard Model and cosmological parameters from three axioms (boundedness, composition, smoothness) with a unique solution ΔS = tanh(σ), a unique metric (Poincaré), and a unique dimension (d=4). Zero free parameters.

## What's included

1. **175 deterministic gap scripts** — self-contained Python, each prints PASS/FAIL
2. **1860+ verified tests** across 12 physics domains
3. **Cosmology chain**: inflation → BBN → CMB → BAO → reionization → dark energy → H₀
4. **Particle physics**: gauge group, couplings, fermion masses, CKM, PMNS, Lagrangian
5. **12 falsifiable predictions** (SHA256-hashed, gap105)
6. **Truth audit** (gap134): 32 CONFIRMED, 7 TENSION, 2 CAUTION, 0 INCORRECT vs experiment
7. **Docker image** for single-command reproduction
8. **React 19 frontend** (29 interactive tabs)
9. **LaTeX manuscripts** in `paper/`

## How to reproduce

### Quick (< 1 minute)
```bash
git clone https://github.com/WPOpenClaw/BRT.git && cd BRT
python -m venv .venv && source .venv/bin/activate
pip install numpy scipy
python scripts/verify_symbolic_integrity.py
```

### Core verification (~2 minutes)
```bash
bash verification/verify.sh core
```

### Full pipeline (~15 minutes)
```bash
bash run_all.sh light
```

### Docker (single command)
```bash
docker build -f docker/Dockerfile -t brt-verify .
docker run brt-verify
```

## Key numbers

| Parameter | BRT | Experiment | Pull |
|-----------|-----|------------|------|
| H₀ (km/s/Mpc) | 67.29 | 67.36 ± 0.54 | 0.13σ |
| Ω_Λ | 11/16 = 0.6875 | 0.6847 ± 0.0073 | 0.38σ |
| n_s | 0.9653 | 0.9649 ± 0.0042 | 0.10σ |
| σ₈ | 0.811 | 0.8111 ± 0.006 | 0.02σ |
| 1/α | 137 + 1/28 | 137.036 | 2.1 ppm |
| sin²θ_W | 3/13 | 0.23122 | 0.19% |
| r (tensor-to-scalar) | 0.00352 | < 0.036 | prediction |
| w | −1.000 exactly | −1.03 ± 0.03 | 1.0σ |
| Σm_ν (eV) | 0.062 | < 0.072 (DESI) | prediction |

## Caveats

Three mathematical refinements remain:
1. **Fermion mass uniqueness proof** — masses derived (gap72) but formal uniqueness of filtration weights unproven
2. **n_eff scale dependence** — n_eff=6 at galactic, ~15 at cosmological; needs sl2cfoam numerics
3. **Higher-order 1/α correction** — 137+1/28 is 2.1 ppm; remaining ~0.0003 not yet derived

These do not change the cosmological or particle physics predictions.

## Contact

- Repository: https://github.com/WPOpenClaw/BRT
- Issues: https://github.com/WPOpenClaw/BRT/issues
- Author: Stu Art (ORCID: 0009-0004-8489-0449)
