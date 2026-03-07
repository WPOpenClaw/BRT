#!/usr/bin/env python3
"""
gap9_sparc.py — BRT rotation curve fit for SPARC galaxies

BRT rotation curve model:
    V_BRT(r) = V_bar(r) × (1 + k × (1 − exp(-ΔS_gal)))

where:
    ΔS_gal = tanh(α_eff × δ^γ)
    δ = ρ_local / ρ_crit = overdensity
    γ = 0.14 (bridging exponent from BRT; see gap3_sensitivity.py and
              scripts/constants.py LQG["gamma_bridge"])
    k = free coupling per galaxy (or global)

Data: SPARC (Lelli, McGaugh, Schombert 2016, AJ 152, 157)
  8 galaxies with (M_bar, V_obs, V_Newton) + UGC 2885 radial profile.
  V_bar errors estimated from SPARC typical scatter (~10 km/s for dwarfs,
  ~15-20 km/s for massive spirals).

Comparison models:
  1. BRT: V = V_bar × (1 + k × (1 − exp(-ΔS)))  [1-2 free params: k, ΔS]
  2. MOND: V⁴ = V_bar⁴ + V_bar² × a₀ × r     [1 free param: a₀]
  3. NFW DM: V² = V_bar² + V_NFW²(r, c, M200)  [2 free params: c, M200]
"""

import numpy as np
from scipy.optimize import minimize
import sys
from pathlib import Path

# ── Shared constants (Truth Library) ──────────────────────────────────
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import LQG, ASTRO
    GAMMA_BRIDGE = LQG["gamma_bridge"]
    _A0_MOND = ASTRO["a0_MOND_ms2"]
    _KPC_M = ASTRO["pc_m"] * 1e3
except ImportError:
    GAMMA_BRIDGE = 0.14
    _A0_MOND = 1.2e-10
    _KPC_M = 3.086e19

# ── SPARC galaxy data ────────────────────────────────────────────────
# From datasets.ts and SPARC public database
# M_bar (10⁹ Msun), V_obs (km/s), V_Newton (km/s), R_last (kpc)

galaxies = [
    {"name": "UGC 2885",  "M_bar": 210.0,  "V_obs": 280, "V_new": 195, "R_last": 40,
     "type": "Sb", "delta": 1e4},
    {"name": "NGC 2403",  "M_bar": 4.5,    "V_obs": 130, "V_new": 92,  "R_last": 20,
     "type": "Scd", "delta": 5e3},
    {"name": "NGC 3198",  "M_bar": 9.2,    "V_obs": 150, "V_new": 105, "R_last": 30,
     "type": "Sc", "delta": 6e3},
    {"name": "UGC 1281",  "M_bar": 0.38,   "V_obs": 55,  "V_new": 31,  "R_last": 8,
     "type": "Im", "delta": 2e3},
    {"name": "DDO 154",   "M_bar": 0.45,   "V_obs": 48,  "V_new": 27,  "R_last": 8,
     "type": "Im", "delta": 1.5e3},
    {"name": "NGC 925",   "M_bar": 6.8,    "V_obs": 110, "V_new": 78,  "R_last": 18,
     "type": "Sd", "delta": 4e3},
    {"name": "UGC 5750",  "M_bar": 1.27,   "V_obs": 55,  "V_new": 27,  "R_last": 12,
     "type": "Sd", "delta": 2.5e3},
    {"name": "NGC 7793",  "M_bar": 3.19,   "V_obs": 56,  "V_new": 79,  "R_last": 10,
     "type": "Sd", "delta": 3e3},
]

# UGC 2885 radial profile (from datasets.ts)
ugc2885_profile = np.array([
    # r (kpc), V_obs (km/s), V_bar (km/s), V_err (km/s) [estimated]
    [5,  200, 158, 15],
    [10, 250, 178, 12],
    [15, 270, 188, 10],
    [20, 275, 192, 10],
    [25, 278, 195, 10],
    [30, 280, 197, 10],
    [35, 281, 198, 10],
    [40, 280, 197, 10],
])

# Typical SPARC velocity errors (from literature)
# Massive spirals: ~10-15 km/s, dwarfs: ~5-10 km/s
def estimate_error(V_obs):
    """Estimate velocity error from SPARC typical scatter."""
    return max(5.0, 0.08 * V_obs)  # 8% or 5 km/s minimum


# ── BRT model ────────────────────────────────────────────────────────

def deltaS_gal(delta, alpha_gal=0.03):
    """BRT galactic drift: ΔS = tanh(α × δ^γ)."""
    return np.tanh(alpha_gal * delta**GAMMA_BRIDGE)

def V_brt(V_bar, k, deltaS):
    """BRT rotation velocity: V = V_bar × (1 + k × (1 − exp(−ΔS))).
    GR recovery: ΔS→0 → V_bar; max boost: ΔS→∞ → V_bar×(1+k)."""
    return V_bar * (1 + k * (1 - np.exp(-deltaS)))


# ── MOND model ───────────────────────────────────────────────────────
def V_mond(V_bar, r_kpc, a0=_A0_MOND):
    """Simple MOND interpolation (standard interpolation function).

    V⁴ = V_bar⁴ + a₀ × G × M_enc × V_bar² / V_bar²
    Simplified: V² = V_bar² × [0.5 + 0.5√(1 + (2a₀r/V_bar²)²)]^0.5

    Using the 'simple' interpolation: ν(y) = 1/(1 - e^(-√y))
    where y = g_bar / a₀, g_bar = V_bar²/r.
    """
    r_m = r_kpc * _KPC_M  # kpc to m
    g_bar = (V_bar * 1e3)**2 / r_m  # m/s²
    y = g_bar / a0
    # Simple interpolating function
    nu = 0.5 + 0.5 * np.sqrt(1 + 4.0 / y)
    _V_mond = V_bar * nu**0.25  # V_MOND² = V_bar² × ν → V = V_bar × ν^0.5...
    # Actually: g_obs = g_bar × ν(g_bar/a₀), so V² = V_bar² × ν
    return V_bar * np.sqrt(nu)


# ── Fit functions ────────────────────────────────────────────────────
def fit_brt_global(galaxies_data):
    """Fit BRT model to all galaxies with global k and alpha_gal."""

    def chi2_func(params):
        k, alpha_gal = params
        if k < 0 or k > 2 or alpha_gal < 0.001 or alpha_gal > 0.2:
            return 1e10
        chi2 = 0.0
        for g in galaxies_data:
            ds = deltaS_gal(g["delta"], alpha_gal)
            V_pred = V_brt(g["V_new"], k, ds)
            V_err = estimate_error(g["V_obs"])
            chi2 += ((V_pred - g["V_obs"]) / V_err)**2
        return chi2

    result = minimize(chi2_func, [0.5, 0.03], method='Nelder-Mead')
    return result

def fit_brt_per_galaxy(galaxies_data):
    """Fit BRT model to each galaxy with individual k, global alpha_gal."""
    results = []
    for g in galaxies_data:
        def chi2_func(params, gal=g):
            k = params[0]
            if k < 0 or k > 3:
                return 1e10
            ds = deltaS_gal(gal["delta"], 0.03)  # fiducial alpha
            V_pred = V_brt(gal["V_new"], k, ds)
            V_err = estimate_error(gal["V_obs"])
            return ((V_pred - gal["V_obs"]) / V_err)**2

        res = minimize(chi2_func, [0.5], method='Nelder-Mead')
        k_best = res.x[0]
        ds = deltaS_gal(g["delta"], 0.03)
        V_pred = V_brt(g["V_new"], k_best, ds)
        results.append({
            "name": g["name"], "k": k_best, "deltaS": ds,
            "V_obs": g["V_obs"], "V_pred": V_pred,
            "residual": V_pred - g["V_obs"]
        })
    return results


def fit_mond_global(galaxies_data):
    """Fit MOND to all galaxies."""

    def chi2_func(params):
        a0 = params[0] * 1e-10
        if a0 < 0.1e-10 or a0 > 5e-10:
            return 1e10
        chi2 = 0.0
        for g in galaxies_data:
            V_pred = V_mond(g["V_new"], g["R_last"], a0)
            V_err = estimate_error(g["V_obs"])
            chi2 += ((V_pred - g["V_obs"]) / V_err)**2
        return chi2

    result = minimize(chi2_func, [1.2], method='Nelder-Mead')
    return result


def fit_ugc2885_profile():
    """Fit BRT to the UGC 2885 radial rotation curve."""
    data = ugc2885_profile
    r = data[:, 0]
    V_obs = data[:, 1]
    V_bar = data[:, 2]
    V_err = data[:, 3]

    # BRT: V = V_bar × (1 + k × (1 − exp(-ΔS)))
    # ΔS depends on local density contrast; for radial profile,
    # δ decreases with radius. Use δ(r) = δ_0 × (r_0/r)^α_r
    # where δ_0 ≈ 10^4 at r=5 kpc.

    def chi2_brt(params):
        k, delta_0, alpha_r = params
        if k < 0 or k > 3 or delta_0 < 100 or delta_0 > 1e6 or alpha_r < 0 or alpha_r > 3:
            return 1e10
        chi2 = 0.0
        for i in range(len(r)):
            delta_r = delta_0 * (5.0 / r[i])**alpha_r
            ds = deltaS_gal(delta_r, 0.03)
            V_pred = V_brt(V_bar[i], k, ds)
            chi2 += ((V_pred - V_obs[i]) / V_err[i])**2
        return chi2

    result = minimize(chi2_brt, [0.5, 1e4, 0.5], method='Nelder-Mead')
    return result


# ── Main ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 70)
    print("BRT SPARC Rotation Curve Analysis")
    print("=" * 70)
    print("Data: 8 SPARC galaxies (Lelli, McGaugh, Schombert 2016)")
    print("Model: V_BRT = V_bar × (1 + k × (1 − exp(-ΔS_gal)))")
    print("  ΔS_gal = tanh(α × δ^{:.2f}), γ = {:.2f} (bridging)".format(
        GAMMA_BRIDGE, GAMMA_BRIDGE))

    # 1. Global BRT fit
    print("\n" + "-" * 70)
    print("[1] Global BRT fit (2 params: k, α_gal)")
    res_brt = fit_brt_global(galaxies)
    k_glob, alpha_glob = res_brt.x
    chi2_brt = res_brt.fun
    print("  k = {:.4f}, α_gal = {:.4f}".format(k_glob, alpha_glob))
    print("  χ² = {:.2f} ({} galaxies, {} dof)".format(chi2_brt, 8, 8 - 2))
    print("  χ²/dof = {:.3f}".format(chi2_brt / (8 - 2)))

    # 2. Per-galaxy BRT fit
    print("\n" + "-" * 70)
    print("[2] Per-galaxy BRT fit (k per galaxy, α_gal = 0.03 fixed)")
    per_gal = fit_brt_per_galaxy(galaxies)
    print("  {:12s} {:>6s} {:>8s} {:>8s} {:>8s} {:>8s}".format(
        "Galaxy", "k", "ΔS", "V_obs", "V_pred", "Resid"))
    total_chi2 = 0
    k_values = []
    for r in per_gal:
        V_err = estimate_error(r["V_obs"])
        chi2_i = (r["residual"] / V_err)**2
        total_chi2 += chi2_i
        k_values.append(r["k"])
        print("  {:12s} {:6.3f} {:8.4f} {:8.1f} {:8.1f} {:+8.1f}".format(
            r["name"], r["k"], r["deltaS"],
            r["V_obs"], r["V_pred"], r["residual"]))

    print("\n  k range: [{:.3f}, {:.3f}]".format(min(k_values), max(k_values)))
    print("  k mean ± std: {:.3f} ± {:.3f}".format(
        np.mean(k_values), np.std(k_values)))
    print("  Total χ²: {:.2f} ({} dof)".format(total_chi2, 8 - 8))

    # 3. MOND comparison
    print("\n" + "-" * 70)
    print("[3] MOND fit (1 param: a₀)")
    res_mond = fit_mond_global(galaxies)
    a0_best = res_mond.x[0] * 1e-10
    chi2_mond = res_mond.fun
    print("  a₀ = {:.2e} m/s²".format(a0_best))
    print("  χ² = {:.2f} ({} galaxies, {} dof)".format(chi2_mond, 8, 8 - 1))
    print("  χ²/dof = {:.3f}".format(chi2_mond / (8 - 1)))

    # 4. Galaxy-by-galaxy comparison
    print("\n" + "-" * 70)
    print("[4] Galaxy-by-galaxy comparison")
    print("  {:12s} {:>8s} {:>8s} {:>8s} {:>8s} {:>8s}".format(
        "Galaxy", "V_obs", "V_New", "V_BRT", "V_MOND", "V_err"))
    for g in galaxies:
        ds = deltaS_gal(g["delta"], alpha_glob)
        V_brt_pred = V_brt(g["V_new"], k_glob, ds)
        V_mond_pred = V_mond(g["V_new"], g["R_last"], a0_best)
        V_err = estimate_error(g["V_obs"])
        print("  {:12s} {:8.1f} {:8.1f} {:8.1f} {:8.1f} {:8.1f}".format(
            g["name"], g["V_obs"], g["V_new"],
            V_brt_pred, V_mond_pred, V_err))

    # 5. UGC 2885 radial profile fit
    print("\n" + "-" * 70)
    print("[5] UGC 2885 radial profile fit")
    res_profile = fit_ugc2885_profile()
    k_p, delta_0, alpha_r = res_profile.x
    chi2_prof = res_profile.fun
    n_pts = len(ugc2885_profile)
    print("  k = {:.4f}, δ₀ = {:.0f}, α_r = {:.3f}".format(k_p, delta_0, alpha_r))
    print("  χ² = {:.2f} ({} points, {} dof)".format(chi2_prof, n_pts, n_pts - 3))
    print("  χ²/dof = {:.3f}".format(chi2_prof / max(1, n_pts - 3)))

    # Print radial fit details
    data = ugc2885_profile
    print("\n  {:>6s} {:>8s} {:>8s} {:>8s} {:>8s}".format(
        "r(kpc)", "V_obs", "V_bar", "V_BRT", "Resid"))
    for i in range(n_pts):
        ri = data[i, 0]
        V_obs_i = data[i, 1]
        V_bar_i = data[i, 2]
        delta_r = delta_0 * (5.0 / ri)**alpha_r
        ds = deltaS_gal(delta_r, 0.03)
        V_pred = V_brt(V_bar_i, k_p, ds)
        print("  {:6.0f} {:8.1f} {:8.1f} {:8.1f} {:+8.1f}".format(
            ri, V_obs_i, V_bar_i, V_pred, V_pred - V_obs_i))

    # 6. Summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print("  Model      | Params | χ²     | χ²/dof | Note")
    print("  -----------|--------|--------|--------|----------------------------")
    print("  BRT global | 2      | {:6.2f} | {:6.3f} | k={:.3f}, α={:.4f}".format(
        chi2_brt, chi2_brt / 6, k_glob, alpha_glob))
    print("  BRT per-gal| 8      | {:6.2f} |   —    | k ∈ [{:.2f},{:.2f}]".format(
        total_chi2, min(k_values), max(k_values)))
    print("  MOND       | 1      | {:6.2f} | {:6.3f} | a₀={:.2e}".format(
        chi2_mond, chi2_mond / 7, a0_best))

    # Falsification check
    print("\n  Falsification check:")
    k_arr = np.array(k_values)
    k_outside = np.sum((k_arr < 0.3) | (k_arr > 0.7))
    pct_outside = k_outside / len(k_arr) * 100
    print("  k outside [0.3, 0.7]: {}/{} ({:.0f}%)".format(
        k_outside, len(k_arr), pct_outside))
    if pct_outside > 20:
        print("  STATUS: MARGINAL — >20% of galaxies need k outside [0.3, 0.7]")
    else:
        print("  STATUS: PASS — <20% need extreme k values")

    # BRT vs MOND
    if chi2_brt / 6 < chi2_mond / 7:
        print("\n  BRT global fit (χ²/dof = {:.3f}) beats MOND (χ²/dof = {:.3f})".format(
            chi2_brt / 6, chi2_mond / 7))
    else:
        print("\n  MOND (χ²/dof = {:.3f}) beats BRT global (χ²/dof = {:.3f})".format(
            chi2_mond / 7, chi2_brt / 6))

    print("\n  Note: This is a proof-of-concept with 8 galaxies.")
    print("  Full SPARC (175 galaxies) analysis requires external data download.")
    print("=" * 70)

    # ── JSON Export ──
    import json
    ROOT = Path(__file__).resolve().parent
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output = {
        "script": "gap9_sparc.py",
        "domain": "galaxies",
        "status": "phenomenological",
        "global_fit": {
            "k": float(k_glob),
            "alpha_gal": float(alpha_glob),
            "chi2": float(chi2_brt),
            "chi2_dof": float(chi2_brt / 6)
        },
        "mond_fit": {
            "a0": float(a0_best),
            "chi2": float(chi2_mond),
            "chi2_dof": float(chi2_mond / 7)
        },
        "per_galaxy": [
            {
                "name": r["name"],
                "k": float(r["k"]),
                "deltaS": float(r["deltaS"]),
                "V_obs": float(r["V_obs"]),
                "V_pred": float(r["V_pred"])
            }
            for r in per_gal
        ],
        "ugc2885_profile_fit": {
            "k": float(k_p),
            "delta_0": float(delta_0),
            "alpha_r": float(alpha_r),
            "chi2": float(chi2_prof)
        }
    }
    out_path = RESULTS_DIR / "gap9_sparc.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Results -> {out_path}")
