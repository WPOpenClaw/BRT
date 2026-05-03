# JADES DR5 Catalogs — Download Instructions

## What to download

From MAST (https://archive.stsci.edu), search for **HLSP_JADES**:

1. **GOODS-S photometric catalog** → save as `jades_goods_s.csv`
2. **GOODS-N photometric catalog** → save as `jades_goods_n.csv`

Alternatively, download ECSV or FITS format — the analysis script
(`gap239_jades_cold_spot_lrd_count.py`) will auto-detect the format.

## Required columns

| Column | Description | Used for |
|--------|-------------|----------|
| RA | Right ascension (J2000, degrees) | Sky position |
| DEC | Declination (J2000, degrees) | Sky position |
| z_phot | Photometric redshift | LRD selection (z > 3) |
| re | Effective radius (arcsec) | Compactness cut |
| n | Sérsic index | Morphology |
| F200W, F277W, F356W, F444W | NIRCam fluxes/magnitudes | Color selection |

## Key references

- Hainline et al. 2024, ApJ (arXiv:2403.05150) — z > 8 candidates
- Eisenstein et al. 2023, ApJL 957:L15 — survey overview
- JADES DR5 documentation on MAST

## Purpose

gap239 compares LRD number density in GOODS-S (9.4° from CMB Cold
Spot centre) vs GOODS-N (far from Cold Spot) to test BRT's prediction
(gap236): the Cold Spot direction should show MORE early galaxies at
z > 3, not fewer. BRT and ΛCDM make opposite predictions.

## Size

Expect ~50-200 MB per catalog (FITS) or ~20-80 MB (CSV).
