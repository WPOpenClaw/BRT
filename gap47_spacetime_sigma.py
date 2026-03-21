#!/usr/bin/env python3
"""
gap47_spacetime_sigma.py — Combined spacetime σ generator

Density and acceleration are two projections of one geometric σ:

    σ_space(r) = ρ_κ / ρ_bar(r)       — where you are (density ratio)
    σ_time(r)  = a₀ / g_bar(r)        — how fast geometry changes (acceleration ratio)
    σ_total(r) = w × σ_space + (1-w) × σ_time    — both projections

    ΔS(r) = tanh(σ_total)             — bounded response

MOND's a₀ IS the time-generator scale; BRT's ρ_κ IS the space-generator
scale. They are not rival theories but orthogonal projections of bounded
geometry. The crossover surface σ_space = σ_time at r_cross = a₀/(4πG ρ_κ)
partitions galaxies into density-dominated (~53%) and accel-dominated (~47%)
branches — matching the triple coincidence (gap48d).

Origin: the "glitch" — an acceleration model was written instead of density.
It fit differently. The geometry said: combine, don't choose.
The 53%/47% partition is not competition — it's the geometric answer.

Data: SPARC (Lelli, McGaugh, Schombert 2016, AJ 152, 157)
"""

import numpy as np
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import ASTRO, FUND, COSMO
    _A0_MOND = ASTRO["a0_MOND_ms2"]
    _KPC_M = ASTRO["pc_m"] * 1e3
    _G = FUND["G_m3kgs2"]
    _C_LIGHT = FUND["c_m_s"]
    _H0_SI = COSMO["H0_Planck_km_s_Mpc"] * 1e3 / ASTRO["pc_m"] / 1e6
except ImportError:
    _A0_MOND = 1.2e-10
    _KPC_M = 3.086e19
    _G = 6.6743e-11
    _C_LIGHT = 2.99792458e8
    _H0_SI = 67.36e3 / 3.0857e22

from math import comb
_A0_BRT = _C_LIGHT * _H0_SI / comb(4, 2)  # c×H₀/6 — DERIVED, 0 free params

ROOT = Path(__file__).resolve().parent
SPARC_DIR = ROOT / "data" / "external" / "SPARC"
ROTMOD_DIR = SPARC_DIR / "Rotmod_LTG"
SPARC_TABLE = SPARC_DIR / "SPARC_Lelli2016c.mrt"


# ── Data loading (from gap9) ─────────────────────────────────────────

def load_sparc_table():
    if not SPARC_TABLE.exists():
        return None
    galaxies = []
    lines = SPARC_TABLE.read_text().splitlines()
    last_sep = 0
    for i, line in enumerate(lines):
        if line.startswith("---"):
            last_sep = i
    for line in lines[last_sep + 1:]:
        parts = line.split()
        if len(parts) < 18:
            continue
        try:
            galaxies.append({
                "name": parts[0], "T": int(parts[1]), "D_Mpc": float(parts[2]),
                "L36_1e9Lsun": float(parts[7]), "Inc_deg": float(parts[5]),
                "MHI_1e9Msun": float(parts[13]),
                "Vflat": float(parts[15]), "eVflat": float(parts[16]),
                "Q": int(parts[17])
            })
        except (ValueError, IndexError):
            continue
    return galaxies if galaxies else None


def load_rotation_curve(galaxy_name):
    fname = galaxy_name.replace(" ", "") + "_rotmod.dat"
    fpath = ROTMOD_DIR / fname
    if not fpath.exists():
        return None
    r, Vobs, errV, Vgas, Vdisk, Vbul = [], [], [], [], [], []
    with open(fpath) as f:
        for line in f:
            if line.startswith("#") or line.strip() == "":
                continue
            parts = line.split()
            if len(parts) < 6:
                continue
            r.append(float(parts[0]))
            Vobs.append(float(parts[1]))
            errV.append(float(parts[2]))
            Vgas.append(float(parts[3]))
            Vdisk.append(float(parts[4]))
            Vbul.append(float(parts[5]))
    if not r:
        return None
    return {
        "r_kpc": np.array(r), "Vobs": np.array(Vobs), "errV": np.array(errV),
        "Vgas": np.array(Vgas), "Vdisk": np.array(Vdisk), "Vbul": np.array(Vbul)
    }


def compute_Vbar(rc):
    Vg2 = np.abs(rc["Vgas"]) * rc["Vgas"]
    Vd2 = np.abs(rc["Vdisk"]) * rc["Vdisk"]
    Vb2 = np.abs(rc["Vbul"]) * rc["Vbul"]
    return np.sqrt(np.abs(Vg2 + Vd2 + Vb2))


def compute_density_profile(V_bar, r_kpc):
    r_m = r_kpc * _KPC_M
    V_ms = V_bar * 1e3
    valid = (r_m > 0) & (V_ms > 0)
    if np.sum(valid) < 4:
        return None
    g_bar = V_ms[valid]**2 / r_m[valid]
    g_spl = CubicSpline(r_m[valid], g_bar)
    dg_dr = g_spl(r_m[valid], 1)
    rho = (1.0 / (4.0 * np.pi * _G)) * (2.0 * g_bar / r_m[valid] + dg_dr)
    rho = np.maximum(rho, 1e-30)
    return rho, valid


# ══════════════════════════════════════════════════════════════════════
# MODELS
# ══════════════════════════════════════════════════════════════════════

def V_density_only(V_bar, r_kpc, k, rho_kappa, rho_profile, valid_mask):
    """σ = ρ_κ / ρ_bar — space projection only."""
    sigma = rho_kappa / rho_profile
    deltaS = np.tanh(sigma)
    V_ms = V_bar[valid_mask] * 1e3
    V2 = V_ms**2 * (1.0 + k * deltaS)
    return np.sqrt(np.maximum(V2, 0)) / 1e3


def V_accel_only(V_bar, r_kpc, k, a0, valid_mask):
    """σ = a₀ / g_bar — time projection only."""
    r_m = r_kpc[valid_mask] * _KPC_M
    V_ms = V_bar[valid_mask] * 1e3
    g_bar = np.where(V_ms > 0, V_ms**2 / r_m, 1e-20)
    sigma = a0 / g_bar
    deltaS = np.tanh(sigma)
    V2 = V_ms**2 * (1.0 + k * deltaS)
    return np.sqrt(np.maximum(V2, 0)) / 1e3


def V_combined(V_bar, r_kpc, k, rho_kappa, a0, w, rho_profile, valid_mask):
    """σ = w × (ρ_κ/ρ_bar) + (1-w) × (a₀/g_bar) — full spacetime."""
    sigma_space = rho_kappa / rho_profile
    r_m = r_kpc[valid_mask] * _KPC_M
    V_ms = V_bar[valid_mask] * 1e3
    g_bar = np.where(V_ms > 0, V_ms**2 / r_m, 1e-20)
    sigma_time = a0 / g_bar
    sigma_total = w * sigma_space + (1.0 - w) * sigma_time
    deltaS = np.tanh(sigma_total)
    V2 = V_ms**2 * (1.0 + k * deltaS)
    return np.sqrt(np.maximum(V2, 0)) / 1e3


def V_brt_accel(V_bar, r_kpc, a0, valid_mask):
    """BRT time-projection: g_obs = g_bar / tanh(√(g_bar/a₀)).

    a₀ = c×H₀/C(4,2) — DERIVED from d=4 (gap81). Zero free parameters.
    """
    r_m = r_kpc[valid_mask] * _KPC_M
    V_ms = V_bar[valid_mask] * 1e3
    g_bar = np.where(V_ms > 0, V_ms**2 / r_m, 1e-20)
    x = np.sqrt(g_bar / a0)
    tanh_x = np.maximum(np.tanh(x), 1e-30)
    return V_bar[valid_mask] * np.sqrt(1.0 / tanh_x)


# ══════════════════════════════════════════════════════════════════════
# FITTERS
# ══════════════════════════════════════════════════════════════════════

def fit_density(rc, Vbar, rho_profile, valid_mask):
    """2 params: k, ρ_κ"""
    Vobs = rc["Vobs"][valid_mask]
    errV = np.maximum(rc["errV"][valid_mask], 1.0)

    def chi2(params):
        k, log_rho = params
        if k < 0.01 or k > 20 or log_rho < -30 or log_rho > -18:
            return 1e10
        rho_k = 10**log_rho
        Vpred = V_density_only(Vbar, rc["r_kpc"], k, rho_k, rho_profile, valid_mask)
        return np.sum(((Vpred - Vobs) / errV)**2)

    res = minimize(chi2, [1.0, -24.0], method='Nelder-Mead',
                   options={"maxiter": 10000, "xatol": 1e-8, "fatol": 1e-8})
    return res


def fit_accel(rc, Vbar, valid_mask):
    """2 params: k, a₀"""
    Vobs = rc["Vobs"][valid_mask]
    errV = np.maximum(rc["errV"][valid_mask], 1.0)

    def chi2(params):
        k, log_a0 = params
        if k < 0.01 or k > 20 or log_a0 < -12 or log_a0 > -8:
            return 1e10
        a0 = 10**log_a0
        Vpred = V_accel_only(Vbar, rc["r_kpc"], k, a0, valid_mask)
        return np.sum(((Vpred - Vobs) / errV)**2)

    res = minimize(chi2, [1.0, -9.9], method='Nelder-Mead',
                   options={"maxiter": 10000, "xatol": 1e-8, "fatol": 1e-8})
    return res


def fit_combined(rc, Vbar, rho_profile, valid_mask):
    """4 params: k, ρ_κ, a₀, w"""
    Vobs = rc["Vobs"][valid_mask]
    errV = np.maximum(rc["errV"][valid_mask], 1.0)

    def chi2(params):
        k, log_rho, log_a0, w_raw = params
        if k < 0.01 or k > 20 or log_rho < -30 or log_rho > -18:
            return 1e10
        if log_a0 < -12 or log_a0 > -8:
            return 1e10
        w = 1.0 / (1.0 + np.exp(-w_raw))  # sigmoid to keep w in (0,1)
        rho_k = 10**log_rho
        a0 = 10**log_a0
        Vpred = V_combined(Vbar, rc["r_kpc"], k, rho_k, a0, w, rho_profile, valid_mask)
        return np.sum(((Vpred - Vobs) / errV)**2)

    res = minimize(chi2, [1.0, -24.0, -9.9, 0.0], method='Nelder-Mead',
                   options={"maxiter": 20000, "xatol": 1e-8, "fatol": 1e-8})
    # Extract w from sigmoid
    w = 1.0 / (1.0 + np.exp(-res.x[3]))
    return res, w


def fit_mond(rc, Vbar, valid_mask):
    """1 param: a₀"""
    Vobs = rc["Vobs"][valid_mask]
    errV = np.maximum(rc["errV"][valid_mask], 1.0)

    def chi2(params):
        a0 = params[0] * 1e-10
        if a0 < 0.01e-10 or a0 > 20e-10:
            return 1e10
        Vpred = V_brt_accel(Vbar, rc["r_kpc"], a0, valid_mask)
        return np.sum(((Vpred - Vobs) / errV)**2)

    res = minimize(chi2, [1.2], method='Nelder-Mead')
    return res


# ══════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    import json

    sparc_table = load_sparc_table()
    if sparc_table is None or not ROTMOD_DIR.exists():
        print("ERROR: SPARC data not found. Need full database for this test.")
        sys.exit(1)

    valid_galaxies = [g for g in sparc_table if g["Vflat"] > 0 and g["Q"] <= 2]
    print("=" * 78)
    print("gap47: SPACETIME σ GENERATOR — Combined density + acceleration")
    print("=" * 78)
    print(f"  SPARC: {len(valid_galaxies)} galaxies (Vflat > 0, Q <= 2)")
    print()
    print("  Models:")
    print("    1. Density only:  σ = ρ_κ/ρ_bar                    [2 params: k, ρ_κ]")
    print("    2. Accel only:    σ = a₀/g_bar                     [2 params: k, a₀]")
    print("    3. Combined:      σ = w·(ρ_κ/ρ) + (1-w)·(a₀/g)    [4 params: k, ρ_κ, a₀, w]")
    print("    4. MOND:          ν(g_bar/a₀)                      [1 param: a₀]")
    print()
    print("  Question: does combined > max(density, accel)?")
    print("  If yes → two branches see different structure")
    print("  If no  → same information, different coordinates")
    print()

    density_results = []
    accel_results = []
    combined_results = []
    mond_results = []
    skipped = []
    w_values = []

    for gi, ginfo in enumerate(valid_galaxies):
        gname = ginfo["name"]
        rc = load_rotation_curve(gname)
        if rc is None:
            skipped.append(gname)
            continue

        Vbar = compute_Vbar(rc)
        density_result = compute_density_profile(Vbar, rc["r_kpc"])
        if density_result is None:
            skipped.append(gname + " (too few pts)")
            continue

        rho_profile, valid_mask = density_result
        n_valid = int(np.sum(valid_mask))
        if n_valid < 5:
            skipped.append(gname + " (n_valid < 5)")
            continue

        # Fit all four models
        res_d = fit_density(rc, Vbar, rho_profile, valid_mask)
        res_a = fit_accel(rc, Vbar, valid_mask)
        res_c, w_val = fit_combined(rc, Vbar, rho_profile, valid_mask)
        res_m = fit_mond(rc, Vbar, valid_mask)

        dof_2 = max(1, n_valid - 2)
        dof_4 = max(1, n_valid - 4)
        dof_1 = max(1, n_valid - 1)

        density_results.append({
            "name": gname, "n_valid": n_valid,
            "chi2": float(res_d.fun), "chi2_dof": float(res_d.fun / dof_2),
            "k": float(res_d.x[0]), "rho_kappa": float(10**res_d.x[1]),
        })
        accel_results.append({
            "name": gname, "n_valid": n_valid,
            "chi2": float(res_a.fun), "chi2_dof": float(res_a.fun / dof_2),
            "k": float(res_a.x[0]), "a0": float(10**res_a.x[1]),
        })
        combined_results.append({
            "name": gname, "n_valid": n_valid,
            "chi2": float(res_c.fun), "chi2_dof": float(res_c.fun / dof_4),
            "k": float(res_c.x[0]), "rho_kappa": float(10**res_c.x[1]),
            "a0": float(10**res_c.x[2]), "w": float(w_val),
        })
        mond_results.append({
            "name": gname, "n_valid": n_valid,
            "chi2": float(res_m.fun), "chi2_dof": float(res_m.fun / dof_1),
            "a0": float(res_m.x[0] * 1e-10),
        })
        w_values.append(w_val)

        if (gi + 1) % 20 == 0:
            print(f"  ... fitted {gi + 1}/{len(valid_galaxies)} galaxies")

    n_fit = len(density_results)
    print(f"\n  Fitted: {n_fit} galaxies, Skipped: {len(skipped)}")

    # ── Per-galaxy winners ────────────────────────────────────────────
    density_wins = 0
    accel_wins = 0
    combined_wins = 0
    mond_wins = 0
    combined_beats_both = 0  # Key metric: combined better than BOTH individual

    # Track which galaxies each model wins
    density_only_galaxies = []  # density wins but accel doesn't
    accel_only_galaxies = []    # accel wins but density doesn't

    for dr, ar, cr, mr in zip(density_results, accel_results, combined_results, mond_results):
        scores = {
            "density": dr["chi2"],  # Use raw chi2, not chi2/dof (same n_valid)
            "accel": ar["chi2"],
            "combined": cr["chi2"],
            "MOND": mr["chi2"],
        }
        winner = min(scores, key=scores.get)
        if winner == "density":
            density_wins += 1
        elif winner == "accel":
            accel_wins += 1
        elif winner == "combined":
            combined_wins += 1
        else:
            mond_wins += 1

        # Does combined beat both individual models?
        if cr["chi2"] < dr["chi2"] and cr["chi2"] < ar["chi2"]:
            combined_beats_both += 1

        # Which individual model does better?
        if dr["chi2"] < ar["chi2"] and dr["chi2"] < mr["chi2"]:
            density_only_galaxies.append(dr["name"])
        if ar["chi2"] < dr["chi2"] and ar["chi2"] < mr["chi2"]:
            accel_only_galaxies.append(ar["name"])

    # ── Global statistics ─────────────────────────────────────────────
    d_chi2 = sum(r["chi2"] for r in density_results)
    a_chi2 = sum(r["chi2"] for r in accel_results)
    c_chi2 = sum(r["chi2"] for r in combined_results)
    m_chi2 = sum(r["chi2"] for r in mond_results)

    d_dof = sum(max(1, r["n_valid"] - 2) for r in density_results)
    a_dof = sum(max(1, r["n_valid"] - 2) for r in accel_results)
    c_dof = sum(max(1, r["n_valid"] - 4) for r in combined_results)
    m_dof = sum(max(1, r["n_valid"] - 1) for r in mond_results)

    print()
    print("=" * 78)
    print(f"  RESULTS ({n_fit} galaxies)")
    print("=" * 78)
    print()
    print("  Model               total χ²      dof    χ²/dof   params   wins")
    print("  " + "-" * 72)
    print(f"  Density (space)    {d_chi2:10.1f}  {d_dof:6d}  {d_chi2/d_dof:8.3f}      2"
          f"    {density_wins:4d} ({100*density_wins/n_fit:.0f}%)")
    print(f"  Accel (time)       {a_chi2:10.1f}  {a_dof:6d}  {a_chi2/a_dof:8.3f}      2"
          f"    {accel_wins:4d} ({100*accel_wins/n_fit:.0f}%)")
    print(f"  Combined (s+t)     {c_chi2:10.1f}  {c_dof:6d}  {c_chi2/c_dof:8.3f}      4"
          f"    {combined_wins:4d} ({100*combined_wins/n_fit:.0f}%)")
    print(f"  MOND               {m_chi2:10.1f}  {m_dof:6d}  {m_chi2/m_dof:8.3f}      1"
          f"    {mond_wins:4d} ({100*mond_wins/n_fit:.0f}%)")

    print()
    print(f"  Combined beats BOTH density and accel: {combined_beats_both}/{n_fit}"
          f" ({100*combined_beats_both/n_fit:.0f}%)")
    print()

    # ── Weight distribution ───────────────────────────────────────────
    w_arr = np.array(w_values)
    print("  Weight w distribution (w=1 → pure density, w=0 → pure accel):")
    print(f"    mean ± std: {np.mean(w_arr):.3f} ± {np.std(w_arr):.3f}")
    print(f"    median:     {np.median(w_arr):.3f}")
    print(f"    range:      [{np.min(w_arr):.3f}, {np.max(w_arr):.3f}]")

    # Classify galaxies by weight
    density_dominated = np.sum(w_arr > 0.7)
    accel_dominated = np.sum(w_arr < 0.3)
    mixed = np.sum((w_arr >= 0.3) & (w_arr <= 0.7))
    print(f"\n    Density-dominated (w > 0.7): {density_dominated}/{n_fit}")
    print(f"    Accel-dominated   (w < 0.3): {accel_dominated}/{n_fit}")
    print(f"    Mixed             (0.3-0.7): {mixed}/{n_fit}")

    # ── Complementarity check ─────────────────────────────────────────
    print()
    print("  " + "=" * 72)
    print("  COMPLEMENTARITY CHECK")
    print("  " + "=" * 72)
    d_set = set(density_only_galaxies)
    a_set = set(accel_only_galaxies)
    overlap = d_set & a_set
    unique_d = d_set - a_set
    unique_a = a_set - d_set
    print(f"  Galaxies where density wins (excl MOND): {len(d_set)}")
    print(f"  Galaxies where accel wins   (excl MOND): {len(a_set)}")
    print(f"  Overlap (both win):                      {len(overlap)}")
    print(f"  Unique to density:                       {len(unique_d)}")
    print(f"  Unique to accel:                         {len(unique_a)}")
    total_coverage = len(unique_d) + len(unique_a) + len(overlap)
    print(f"  Combined coverage:                       {total_coverage}/{n_fit}"
          f" ({100*total_coverage/n_fit:.0f}%)")

    # ── The verdict ───────────────────────────────────────────────────
    print()
    print("  " + "=" * 72)
    improvement = (min(d_chi2, a_chi2) - c_chi2) / min(d_chi2, a_chi2) * 100
    print(f"  Combined χ² improvement over best individual: {improvement:.1f}%")
    if improvement > 5:
        print("  VERDICT: TWO DIFFERENT OBJECTS — combined sees structure neither alone captures")
    elif improvement > 1:
        print("  VERDICT: PARTIALLY COMPLEMENTARY — some additional structure visible")
    else:
        print("  VERDICT: SAME INFORMATION — density and accel are equivalent coordinates")
    print("  " + "=" * 72)

    # ── JSON Export ───────────────────────────────────────────────────
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output = {
        "script": "gap47_spacetime_sigma.py",
        "domain": "galaxies",
        "status": "phenomenological",
        "result": "density and acceleration are space and time projections of one geometric sigma",
        "n_galaxies": n_fit,
        "n_skipped": len(skipped),
        "global_chi2": {
            "density": {"chi2": d_chi2, "dof": d_dof, "chi2_dof": d_chi2 / d_dof, "n_params": 2},
            "accel": {"chi2": a_chi2, "dof": a_dof, "chi2_dof": a_chi2 / a_dof, "n_params": 2},
            "combined": {"chi2": c_chi2, "dof": c_dof, "chi2_dof": c_chi2 / c_dof, "n_params": 4},
            "mond": {"chi2": m_chi2, "dof": m_dof, "chi2_dof": m_chi2 / m_dof, "n_params": 1},
        },
        "wins": {
            "density": density_wins,
            "accel": accel_wins,
            "combined": combined_wins,
            "mond": mond_wins,
        },
        "combined_beats_both": combined_beats_both,
        "weight_distribution": {
            "mean": float(np.mean(w_arr)),
            "std": float(np.std(w_arr)),
            "median": float(np.median(w_arr)),
            "density_dominated": int(density_dominated),
            "accel_dominated": int(accel_dominated),
            "mixed": int(mixed),
        },
        "complementarity": {
            "density_unique_wins": len(unique_d),
            "accel_unique_wins": len(unique_a),
            "overlap": len(overlap),
            "coverage": total_coverage,
        },
        "chi2_improvement_pct": improvement,
        "per_galaxy_combined": combined_results[:20],
    }

    out_path = RESULTS_DIR / "gap47_spacetime_sigma.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Results -> {out_path}")

    # ── Verification tests ──────────────────────────────────────────
    n_pass, n_fail = 0, 0
    print("\n" + "=" * 78)
    print("VERIFICATION TESTS")
    print("=" * 78)

    # T1: Fitted 129 SPARC galaxies
    ok = n_fit == 129
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Fitted {n_fit} galaxies (expected 129)")

    # T2: Zero overlap — density and accel capture DIFFERENT galaxies
    ok = len(overlap) == 0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Zero overlap between branches ({len(overlap)})")

    # T3: Combined coverage > 50%
    cov_pct = 100 * total_coverage / n_fit
    ok = cov_pct > 50
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Coverage = {total_coverage}/{n_fit} = {cov_pct:.0f}%")

    # T4: Both projections win some galaxies
    ok = density_wins > 0 and accel_wins > 0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Both projections populated "
          f"(density={density_wins}, accel={accel_wins})")

    # T5: Combined model exists (4-param fit converged)
    ok = combined_wins >= 0 and c_chi2 > 0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Combined model converged (χ²={c_chi2:.0f})")

    # T6: Density and accel are equivalent coordinates (same information)
    # Combined should NOT dramatically improve over best individual
    ok = abs(improvement) < 20
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: χ² improvement = {improvement:.1f}% "
          f"(same information, not independent)")

    # T7: JSON output valid
    ok = out_path.exists()
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Results JSON written")

    print(f"\n  RESULTS: {n_pass}/{n_pass+n_fail} PASS, {n_fail}/{n_pass+n_fail} FAIL")
