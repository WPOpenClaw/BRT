#!/usr/bin/env python3
"""
gap12_atomic_nist.py  –  BRT Atomic Sector: Ionization Energy Test
======================================================================
Status: EXPLORATORY — The BRT model IE(Z) = IE₀(1 - c₁·tanh(α'Z+σ₀)) has
4 free parameters fitted to NIST data. The tanh functional form appearing in BRT
does not make atomic ionization a BRT prediction. This script honestly tests
whether BRT adds anything beyond generic curve fitting (spoiler: it does not).

Question: Does BRT's ΔS = tanh(σ) add anything beyond generic curve fitting
          when applied to first ionization energies across the periodic table?

Method:
  1. NIST first ionization energies for Z = 1–118 (eV)
  2. Fit BRT model:  IE(Z) = IE₀ × (1 - c₁·ΔS(Z))  where ΔS = tanh(α'Z + σ₀)
  3. Fit null models with SAME or FEWER free parameters:
       - Polynomial in Z  (degree 2 = 3 params, degree 3 = 4 params)
       - Rational Padé  a/(1 + bZ + cZ²)  (3 params)
       - Fourier + trend  (captures periodicity)
  4. Compare χ²/dof, AIC, BIC
  5. Verdict: BRT PASS only if it beats null models of equal complexity

Key insight: IE(Z) has STRONG periodic structure (noble gas peaks, alkali troughs).
Any smooth monotonic function of Z will miss this. The honest test is whether
BRT's tanh form captures anything the periodicity doesn't.
"""

import json

import numpy as np
from scipy.optimize import differential_evolution
import sys
from pathlib import Path
import warnings
warnings.filterwarnings("ignore")

# ── Shared constants (Truth Library) ──────────────────────────────────
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import FUND  # noqa: F401 — available for future use
except ImportError:
    pass

# ============================================================
# NIST First Ionization Energies (eV), Z = 1–118
# Source: NIST Atomic Spectra Database (ASD), ground-state IE
# For Z=117,118: theoretical values (Borschevsky et al.)
# ============================================================
NIST_IE = {
    1: 13.5984,   2: 24.5874,   3: 5.3917,    4: 9.3227,    5: 8.2980,
    6: 11.2603,   7: 14.5341,   8: 13.6181,   9: 17.4228,  10: 21.5645,
   11: 5.1391,   12: 7.6462,   13: 5.9858,   14: 8.1517,   15: 10.4867,
   16: 10.3600,  17: 12.9676,  18: 15.7596,  19: 4.3407,   20: 6.1132,
   21: 6.5615,   22: 6.8281,   23: 6.7462,   24: 6.7665,   25: 7.4340,
   26: 7.9024,   27: 7.8810,   28: 7.6399,   29: 7.7264,   30: 9.3942,
   31: 5.9993,   32: 7.8994,   33: 9.7886,   34: 9.7524,   35: 11.8138,
   36: 13.9996,  37: 4.1771,   38: 5.6949,   39: 6.2173,   40: 6.6339,
   41: 6.7589,   42: 7.0924,   43: 7.28,     44: 7.3605,   45: 7.4589,
   46: 8.3369,   47: 7.5762,   48: 8.9938,   49: 5.7864,   50: 7.3439,
   51: 8.6084,   52: 9.0096,   53: 10.4513,  54: 12.1298,  55: 3.8939,
   56: 5.2117,   57: 5.5769,   58: 5.5387,   59: 5.473,    60: 5.5250,
   61: 5.582,    62: 5.6437,   63: 5.6704,   64: 6.1498,   65: 5.8638,
   66: 5.9389,   67: 6.0215,   68: 6.1077,   69: 6.1843,   70: 6.2542,
   71: 5.4259,   72: 6.8251,   73: 7.5496,   74: 7.8640,   75: 7.8335,
   76: 8.4382,   77: 8.9670,   78: 8.9587,   79: 9.2255,   80: 10.4375,
   81: 6.1082,   82: 7.4167,   83: 7.2855,   84: 8.417,    85: 9.318,
   86: 10.7485,  87: 4.0727,   88: 5.2784,   89: 5.17,     90: 6.3067,
   91: 5.89,     92: 6.1941,   93: 6.2657,   94: 6.0260,   95: 5.9738,
   96: 5.9914,   97: 6.1979,   98: 6.2817,   99: 6.42,    100: 6.50,
  101: 6.58,    102: 6.65,    103: 4.96,    104: 6.01,    105: 6.89,
  106: 7.09,    107: 7.7,     108: 7.6,     109: 9.2,     110: 9.6,
  111: 10.6,    112: 11.4,    113: 7.306,   114: 8.539,   115: 5.579,
  116: 7.009,   117: 7.7,     118: 8.914,
}

Z_arr = np.array(sorted(NIST_IE.keys()), dtype=float)
IE_arr = np.array([NIST_IE[int(z)] for z in Z_arr])
N_data = len(Z_arr)

# Measurement uncertainties: most NIST values known to < 0.01 eV,
# but for Z > 100 uncertainties are 0.1-0.5 eV (theoretical).
# We use uniform σ = 0.5 eV as a CONSERVATIVE choice that doesn't
# penalize the smooth models unfairly for missing periodic structure.
# We also test with σ = IE scatter to be maximally fair.
sigma_conservative = 0.5  # eV

print("=" * 70)
print("gap12_atomic_nist.py — BRT Atomic Sector Validation")
print("=" * 70)
print(f"Data: NIST first ionization energies, Z = 1–{int(Z_arr[-1])}")
print(f"N = {N_data} elements")
print(f"IE range: {IE_arr.min():.2f} – {IE_arr.max():.2f} eV")
print(f"IE mean:  {IE_arr.mean():.2f} ± {IE_arr.std():.2f} eV")
print()

# ============================================================
# MODEL DEFINITIONS
# ============================================================

# --- BRT Model A: IE = IE₀ × (1 - c₁·tanh(α'Z + σ₀))  [3 free params]
def brt_model_A(Z, IE0, c1, alpha, sigma0):
    dS = np.tanh(alpha * Z + sigma0)
    return IE0 * (1.0 - c1 * dS)

# --- BRT Model B (supplementary claim): IE = k / (1 + mZ + nZ²)  [3 free params]
def brt_model_B(Z, k, m, n):
    return k / (1.0 + m * Z + n * Z**2)

# --- BRT Model C: IE = a + b·tanh(α'Z + σ₀)  [4 free params]
def brt_model_C(Z, a, b, alpha, sigma0):
    return a + b * np.tanh(alpha * Z + sigma0)

# --- Null Model 1: Polynomial degree 2  [3 params]
def null_poly2(Z, a, b, c):
    return a + b * Z + c * Z**2

# --- Null Model 2: Polynomial degree 3  [4 params]
def null_poly3(Z, a, b, c, d):
    return a + b * Z + c * Z**2 + d * Z**3

# --- Null Model 3: Rational Padé  a/(1 + bZ + cZ²)  [3 params] — same form as BRT-B!
def null_pade(Z, a, b, c):
    return a / (1.0 + b * Z + c * Z**2)

# --- Null Model 4: Power law  a × Z^b + c  [3 params]
def null_power(Z, a, b, c):
    return a * Z**b + c

# --- Physics-informed null: smooth + periodic  [6 params]
# This is the REAL competitor: a smooth trend + period-8 oscillation
# IE ≈ (a + b/Z) + c·sin(2π·Z/P + φ) + d·cos(2π·Z/P + ψ)
# with P capturing the ~8-element periodicity of the periodic table
def null_periodic(Z, a, b, c, d, P, phi):
    trend = a + b / (Z + 1)
    osc = c * np.sin(2 * np.pi * Z / P + phi) + d * np.cos(2 * np.pi * Z / P)
    return trend + osc


# ============================================================
# FITTING ENGINE
# ============================================================

def fit_model(model_func, bounds, n_params, name, Z=Z_arr, IE=IE_arr, sigma=sigma_conservative):
    """Fit a model using differential_evolution + polish."""
    def chi2(params):
        pred = model_func(Z, *params)
        if np.any(np.isnan(pred)) or np.any(np.isinf(pred)):
            return 1e12
        return np.sum(((IE - pred) / sigma)**2)

    result = differential_evolution(chi2, bounds, seed=42, maxiter=5000,
                                    tol=1e-12, polish=True)
    pred = model_func(Z, *result.x)
    resid = IE - pred
    rmse = np.sqrt(np.mean(resid**2))
    chi2_val = np.sum((resid / sigma)**2)
    dof = N_data - n_params
    chi2_dof = chi2_val / dof
    aic = chi2_val + 2 * n_params
    bic = chi2_val + n_params * np.log(N_data)

    return {
        "name": name,
        "params": result.x,
        "n_params": n_params,
        "rmse": rmse,
        "chi2": chi2_val,
        "dof": dof,
        "chi2_dof": chi2_dof,
        "aic": aic,
        "bic": bic,
        "resid": resid,
        "pred": pred,
    }


def print_result(r):
    print(f"  {r['name']:40s}  k={r['n_params']}  "
          f"RMSE={r['rmse']:6.3f} eV  χ²/dof={r['chi2_dof']:7.3f}  "
          f"AIC={r['aic']:8.1f}  BIC={r['bic']:8.1f}")


# ============================================================
# FIT ALL MODELS
# ============================================================
print("Fitting models (σ = 0.5 eV conservative)...")
print("-" * 70)

results = []

# BRT Model A: IE = IE₀(1 - c₁·tanh(α'Z + σ₀))  [4 params]
r = fit_model(brt_model_A,
              bounds=[(5, 30), (-1, 1), (0.001, 0.1), (-5, 5)],
              n_params=4, name="BRT-A: IE₀(1 - c₁·tanh(α'Z+σ₀))")
results.append(r)
print_result(r)

# BRT Model B (supplementary): k/(1 + mZ + nZ²)  [3 params]
r = fit_model(brt_model_B,
              bounds=[(5, 50), (-0.1, 0.5), (-1e-3, 1e-2)],
              n_params=3, name="BRT-B: k/(1+mZ+nZ²) [supp claim]")
results.append(r)
print_result(r)

# BRT Model C: a + b·tanh(α'Z + σ₀)  [4 params]
r = fit_model(brt_model_C,
              bounds=[(-10, 30), (-30, 30), (0.001, 1.0), (-10, 10)],
              n_params=4, name="BRT-C: a + b·tanh(α'Z+σ₀)")
results.append(r)
print_result(r)

# Null poly2  [3 params]
r = fit_model(null_poly2,
              bounds=[(-10, 30), (-0.5, 0.5), (-0.01, 0.01)],
              n_params=3, name="Null-1: Poly(2) a+bZ+cZ²")
results.append(r)
print_result(r)

# Null poly3  [4 params]
r = fit_model(null_poly3,
              bounds=[(-10, 30), (-0.5, 0.5), (-0.01, 0.01), (-1e-4, 1e-4)],
              n_params=4, name="Null-2: Poly(3) a+bZ+cZ²+dZ³")
results.append(r)
print_result(r)

# Null Padé  [3 params] — note: this IS the BRT-B form
r = fit_model(null_pade,
              bounds=[(5, 50), (-0.1, 0.5), (-1e-3, 1e-2)],
              n_params=3, name="Null-3: Padé a/(1+bZ+cZ²)")
results.append(r)
print_result(r)

# Null power law  [3 params]
r = fit_model(null_power,
              bounds=[(0.1, 50), (-2, 0), (-10, 20)],
              n_params=3, name="Null-4: Power a·Z^b + c")
results.append(r)
print_result(r)

# Physics-informed periodic  [6 params]
r = fit_model(null_periodic,
              bounds=[(3, 15), (-5, 50), (-8, 8), (-8, 8), (2, 40), (-np.pi, np.pi)],
              n_params=6, name="Periodic: trend + sin(2πZ/P)")
results.append(r)
print_result(r)

# ============================================================
# ENHANCED PERIODIC MODEL (multiple harmonics)
# ============================================================
# The periodic table has TWO main periods: ~8 (rows 2-3) and ~18 (rows 4-5)
# A physically motivated model should capture both

def null_periodic_2(Z, a, b, c1, c2, d1, d2, phi1, phi2):
    """Smooth trend + period-8 + period-18 oscillations [8 params]."""
    trend = a + b / (Z + 1)
    p8  = c1 * np.sin(2 * np.pi * Z / 8.0 + phi1)
    p18 = c2 * np.sin(2 * np.pi * Z / 18.0 + phi2) + d1 * np.cos(2 * np.pi * Z / 18.0)
    shell = d2 / (Z + 1)**0.5  # shell-filling correction
    return trend + p8 + p18 + shell

r = fit_model(null_periodic_2,
              bounds=[(3, 15), (-5, 80), (-8, 8), (-8, 8),
                      (-8, 8), (-30, 30), (-np.pi, np.pi), (-np.pi, np.pi)],
              n_params=8, name="Periodic-2: trend + P8 + P18")
results.append(r)
print_result(r)

# ============================================================
# MEAN BASELINE (0 params — just the mean)
# ============================================================
mean_ie = IE_arr.mean()
resid_mean = IE_arr - mean_ie
rmse_mean = np.sqrt(np.mean(resid_mean**2))
chi2_mean = np.sum((resid_mean / sigma_conservative)**2)
print(f"\n  {'Baseline: mean IE':40s}  k=0  "
      f"RMSE={rmse_mean:6.3f} eV  χ²/dof={chi2_mean/N_data:7.3f}")

# ============================================================
# RANKING
# ============================================================
print("\n" + "=" * 70)
print("RANKING BY AIC (lower = better)")
print("=" * 70)
results_sorted = sorted(results, key=lambda x: x["aic"])
best_aic = results_sorted[0]["aic"]
for i, r in enumerate(results_sorted):
    delta_aic = r["aic"] - best_aic
    tag = " ← BEST" if i == 0 else ""
    brt_tag = " [BRT]" if "BRT" in r["name"] else ""
    print(f"  {i+1}. {r['name']:40s}  k={r['n_params']}  "
          f"AIC={r['aic']:8.1f}  ΔAIC={delta_aic:+7.1f}{brt_tag}{tag}")

print("\n" + "=" * 70)
print("RANKING BY BIC (lower = better, penalizes complexity more)")
print("=" * 70)
results_sorted_bic = sorted(results, key=lambda x: x["bic"])
best_bic = results_sorted_bic[0]["bic"]
for i, r in enumerate(results_sorted_bic):
    delta_bic = r["bic"] - best_bic
    tag = " ← BEST" if i == 0 else ""
    brt_tag = " [BRT]" if "BRT" in r["name"] else ""
    print(f"  {i+1}. {r['name']:40s}  k={r['n_params']}  "
          f"BIC={r['bic']:8.1f}  ΔBIC={delta_bic:+7.1f}{brt_tag}{tag}")

# ============================================================
# HEAD-TO-HEAD: BRT vs same-complexity null
# ============================================================
print("\n" + "=" * 70)
print("HEAD-TO-HEAD COMPARISONS (same parameter count)")
print("=" * 70)

# 3-param comparison
brt3 = [r for r in results if "BRT-B" in r["name"]][0]
null3 = sorted([r for r in results if r["n_params"] == 3 and "BRT" not in r["name"]],
               key=lambda x: x["rmse"])
print("\n  3-parameter models:")
print(f"    BRT-B:   RMSE = {brt3['rmse']:.3f} eV  χ²/dof = {brt3['chi2_dof']:.3f}")
for n in null3:
    delta = brt3["rmse"] - n["rmse"]
    better = "BRT worse" if delta > 0 else "BRT better"
    print(f"    {n['name'][:30]:30s}  RMSE = {n['rmse']:.3f} eV  "
          f"χ²/dof = {n['chi2_dof']:.3f}  (Δ = {delta:+.3f}, {better})")

# 4-param comparison
brt4 = sorted([r for r in results if "BRT" in r["name"] and r["n_params"] == 4],
              key=lambda x: x["rmse"])
null4 = sorted([r for r in results if r["n_params"] == 4 and "BRT" not in r["name"]],
               key=lambda x: x["rmse"])
if brt4 and null4:
    print("\n  4-parameter models:")
    for b in brt4:
        print(f"    {b['name'][:40]:40s}  RMSE = {b['rmse']:.3f} eV")
    for n in null4:
        print(f"    {n['name'][:40]:40s}  RMSE = {n['rmse']:.3f} eV")

# ============================================================
# PERIODIC STRUCTURE ANALYSIS
# ============================================================
print("\n" + "=" * 70)
print("PERIODIC STRUCTURE ANALYSIS")
print("=" * 70)

# Noble gases: Z = 2, 10, 18, 36, 54, 86
noble = [2, 10, 18, 36, 54, 86]
alkali = [3, 11, 19, 37, 55, 87]
noble_ie = [NIST_IE[z] for z in noble]
alkali_ie = [NIST_IE[z] for z in alkali]

print(f"  Noble gas IE:  {[f'{ie:.1f}' for ie in noble_ie]}")
print(f"  Alkali IE:     {[f'{ie:.1f}' for ie in alkali_ie]}")
print(f"  Peak-to-trough ratio: {max(noble_ie)/min(alkali_ie):.1f}×")
print(f"  This periodic structure spans {max(noble_ie) - min(alkali_ie):.1f} eV")
print("  → ANY smooth monotonic model CANNOT capture this by construction")

# How much variance is periodic vs trend?
# Simple test: fit linear trend, compute residual variance, then
# check if residuals are periodic
from numpy.fft import fft  # noqa: E402
trend_fit = np.polyfit(Z_arr, IE_arr, 1)
detrended = IE_arr - np.polyval(trend_fit, Z_arr)
freqs = np.fft.fftfreq(N_data, d=1.0)
power = np.abs(fft(detrended))**2
# Find dominant period
pos_mask = freqs > 0
dominant_freq = freqs[pos_mask][np.argmax(power[pos_mask])]
dominant_period = 1.0 / dominant_freq if dominant_freq > 0 else np.inf
print(f"\n  FFT dominant period in detrended IE: {dominant_period:.1f} elements")
print("  (Expected: ~8 for rows 2-3, ~18 for rows 4-5)")

# Fraction of variance in periodic vs smooth
total_var = np.var(IE_arr)
# Best smooth model residual variance
best_smooth = min(r["rmse"]**2 for r in results if r["n_params"] <= 4)
best_periodic = min(r["rmse"]**2 for r in results if "Periodic" in r["name"])
print(f"\n  Total IE variance:              {total_var:.2f} eV²")
print(f"  Best smooth model residual var: {best_smooth:.2f} eV²  "
      f"({best_smooth/total_var*100:.1f}% unexplained)")
print(f"  Best periodic model resid var:  {best_periodic:.2f} eV²  "
      f"({best_periodic/total_var*100:.1f}% unexplained)")
print(f"  → Periodic structure accounts for "
      f"{(best_smooth - best_periodic)/total_var*100:.1f}% of total variance")

# ============================================================
# VERDICT
# ============================================================
print("\n" + "=" * 70)
print("VERDICT")
print("=" * 70)

# Find best BRT and best null of same or fewer params
best_brt = min([r for r in results if "BRT" in r["name"]], key=lambda x: x["aic"])
best_null_same_k = min([r for r in results if "BRT" not in r["name"]
                        and r["n_params"] <= best_brt["n_params"]],
                       key=lambda x: x["aic"])
best_null_any = min([r for r in results if "BRT" not in r["name"]],
                    key=lambda x: x["aic"])

print(f"\n  Best BRT model: {best_brt['name']}")
print(f"    RMSE = {best_brt['rmse']:.3f} eV, χ²/dof = {best_brt['chi2_dof']:.3f}, "
      f"AIC = {best_brt['aic']:.1f}")
print(f"\n  Best null (≤{best_brt['n_params']} params): {best_null_same_k['name']}")
print(f"    RMSE = {best_null_same_k['rmse']:.3f} eV, χ²/dof = {best_null_same_k['chi2_dof']:.3f}, "
      f"AIC = {best_null_same_k['aic']:.1f}")
print(f"\n  Best null (any): {best_null_any['name']}")
print(f"    RMSE = {best_null_any['rmse']:.3f} eV, χ²/dof = {best_null_any['chi2_dof']:.3f}, "
      f"AIC = {best_null_any['aic']:.1f}")

delta_aic_same = best_brt["aic"] - best_null_same_k["aic"]
delta_bic_same = best_brt["bic"] - best_null_same_k["bic"]

print(f"\n  ΔAIC(BRT − null, same k) = {delta_aic_same:+.1f}")
print(f"  ΔBIC(BRT − null, same k) = {delta_bic_same:+.1f}")

if delta_aic_same < -10:
    aic_verdict = "BRT strongly preferred"
elif delta_aic_same < -2:
    aic_verdict = "BRT moderately preferred"
elif delta_aic_same < 2:
    aic_verdict = "No significant difference"
elif delta_aic_same < 10:
    aic_verdict = "Null moderately preferred"
else:
    aic_verdict = "Null strongly preferred (BRT adds nothing)"

print(f"  AIC interpretation: {aic_verdict}")

# Check if BRT-B is literally identical to Padé null
brt_b = [r for r in results if "BRT-B" in r["name"]][0]
pade_null = [r for r in results if "Padé" in r["name"]][0]
if abs(brt_b["rmse"] - pade_null["rmse"]) < 0.001:
    print("\n  NOTE: BRT-B k/(1+mZ+nZ²) IS the Padé null model — same formula.")
    print("  The 'BRT' label adds no physics; it's just a rational function.")

# Overall
print("\n  " + "-" * 60)
all_smooth_rmse = [r["rmse"] for r in results if r["n_params"] <= 4]
min_smooth_rmse = min(all_smooth_rmse)

if min_smooth_rmse > 3.5:
    # All smooth models terrible
    overall = "FAIL"
    reason = ("All smooth models (BRT included) give RMSE > 3.5 eV. "
              "Ionization energies are dominated by periodic shell structure "
              "that no monotonic ΔS(Z) can capture.")
elif abs(delta_aic_same) < 2:
    overall = "FAIL"
    reason = ("BRT model is statistically indistinguishable from a generic "
              "null model of equal complexity. ΔS = tanh(σ) adds no "
              "explanatory power beyond generic curve fitting.")
elif delta_aic_same > 2:
    overall = "FAIL"
    reason = (f"BRT model is WORSE than null model by ΔAIC = {delta_aic_same:+.1f}. "
              f"The tanh form is not even the best smooth fit.")
elif delta_aic_same < -10 and best_brt["chi2_dof"] < 2.0:
    overall = "PASS"
    reason = "BRT model significantly outperforms null models of equal complexity."
else:
    overall = "MARGINAL"
    reason = (f"BRT has a slight edge (ΔAIC = {delta_aic_same:+.1f}) but the "
              f"effect is small and the periodic structure dominates.")

print(f"\n  OVERALL VERDICT: {overall}")
print(f"  Reason: {reason}")

if overall in ("FAIL", "MARGINAL"):
    print("\n  Recommendation: The atomic sector should be labeled as")
    print("  'illustrative analogy' not 'empirical test'. The BRT tanh")
    print("  bound has no special role here — any smooth function of Z")
    print("  fits equally well (or better). The periodic table's structure")
    print("  comes from quantum shell filling, not from any drift variable.")

print("\n" + "=" * 70)
print("Done.")

# ── JSON Export ──
ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

output = {
    "script": "gap12_atomic_nist.py",
    "domain": "atomic",
    "status": "exploratory",
    "model_comparison": [
        {
            "name": r["name"],
            "n_params": int(r["n_params"]),
            "rmse": float(r["rmse"]),
            "chi2_dof": float(r["chi2_dof"]),
            "aic": float(r["aic"]),
            "bic": float(r["bic"])
        }
        for r in results
    ],
    "best_brt": {
        "name": best_brt["name"],
        "rmse": float(best_brt["rmse"]),
        "aic": float(best_brt["aic"])
    },
    "best_null": {
        "name": best_null_same_k["name"],
        "rmse": float(best_null_same_k["rmse"]),
        "aic": float(best_null_same_k["aic"])
    },
    "delta_aic": float(delta_aic_same),
    "verdict": overall,
    "periodic_analysis": {
        "dominant_period": float(dominant_period),
        "total_variance": float(total_var),
        "periodic_variance_fraction": float((best_smooth - best_periodic) / total_var)
    }
}
out_path = RESULTS_DIR / "gap12_atomic_nist.json"
with open(out_path, "w") as f:
    json.dump(output, f, indent=2, default=str)
print(f"\n  Results -> {out_path}")
