#!/usr/bin/env python3
"""
gap47c_branch_ratio_scan.py — Fe-method ratio scan of the branch boundary

gap47b found: Hubble type T separates density (T~7) from accel (T~4) branches.
V_flat ~120 km/s is the crossover. 70% accuracy from morphology alone.

This script applies the Fe-method ratio scanner (gap25-28) to the
galaxy properties AT the branch boundary. Question: do the same three
clusters (7/8, 2.22, π-scaled) appear in the galaxy partition?

If yes: the same bounded geometry organizes both nuclear structure and
galactic morphology. The Fe-method found iron's geometry. Now we ask
whether it finds the same geometry in the galaxies that MAKE iron.

Method:
  1. Collect all SPARC galaxy properties for both branches
  2. Compute medians, means, crossover values
  3. Build a constants dictionary from these galaxy-scale numbers
  4. Run the Fe-method ratio scanner
  5. Check target histogram — does 7/8 dominate?

Domain: galaxies + multi-domain
Status: exploratory
"""

import json
import math
import sys
import numpy as np
from pathlib import Path
from collections import defaultdict
from scipy.optimize import minimize
from scipy.interpolate import CubicSpline

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import ASTRO, FUND
    _A0_MOND = ASTRO["a0_MOND_ms2"]
    _KPC_M = ASTRO["pc_m"] * 1e3
    _G = FUND["G_m3kgs2"]
except ImportError:
    _A0_MOND = 1.2e-10
    _KPC_M = 3.086e19
    _G = 6.6743e-11

ROOT = Path(__file__).resolve().parent
SPARC_DIR = ROOT / "data" / "external" / "SPARC"
ROTMOD_DIR = SPARC_DIR / "Rotmod_LTG"
SPARC_TABLE = SPARC_DIR / "SPARC_Lelli2016c.mrt"


# ── Data loading (from gap47b) ───────────────────────────────────────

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
                "Reff_kpc": float(parts[4]),
                "Inc_deg": float(parts[5]),
                "L36_1e9Lsun": float(parts[7]),
                "SBeff": float(parts[9]),
                "SBdisk": float(parts[11]),
                "Rdisk_kpc": float(parts[10]),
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


def fit_density(rc, Vbar, rho_profile, valid_mask):
    Vobs = rc["Vobs"][valid_mask]
    errV = np.maximum(rc["errV"][valid_mask], 1.0)
    def chi2(params):
        k, log_rho = params
        if k < 0.01 or k > 20 or log_rho < -30 or log_rho > -18:
            return 1e10
        rho_k = 10**log_rho
        sigma = rho_k / rho_profile
        deltaS = np.tanh(sigma)
        V_ms = Vbar[valid_mask] * 1e3
        V2 = V_ms**2 * (1.0 + k * deltaS)
        Vpred = np.sqrt(np.maximum(V2, 0)) / 1e3
        return np.sum(((Vpred - Vobs) / errV)**2)
    return minimize(chi2, [1.0, -24.0], method='Nelder-Mead',
                    options={"maxiter": 10000, "xatol": 1e-8, "fatol": 1e-8})


def fit_accel(rc, Vbar, valid_mask):
    Vobs = rc["Vobs"][valid_mask]
    errV = np.maximum(rc["errV"][valid_mask], 1.0)
    def chi2(params):
        k, log_a0 = params
        if k < 0.01 or k > 20 or log_a0 < -12 or log_a0 > -8:
            return 1e10
        a0 = 10**log_a0
        r_m = rc["r_kpc"][valid_mask] * _KPC_M
        V_ms = Vbar[valid_mask] * 1e3
        g_bar = np.where(V_ms > 0, V_ms**2 / r_m, 1e-20)
        sigma = a0 / g_bar
        deltaS = np.tanh(sigma)
        V2 = V_ms**2 * (1.0 + k * deltaS)
        Vpred = np.sqrt(np.maximum(V2, 0)) / 1e3
        return np.sum(((Vpred - Vobs) / errV)**2)
    return minimize(chi2, [1.0, -9.9], method='Nelder-Mead',
                    options={"maxiter": 10000, "xatol": 1e-8, "fatol": 1e-8})


# ══════════════════════════════════════════════════════════════════════
# FE-METHOD RATIO SCANNER (from gap28)
# ══════════════════════════════════════════════════════════════════════

PHI = (1 + math.sqrt(5)) / 2
alpha_em = 7.2973525693e-3
gamma_I = 0.237532957

TARGETS = {
    "pi": math.pi, "2pi": 2*math.pi, "1/(2pi)": 1/(2*math.pi), "4pi": 4*math.pi,
    "pi^2": math.pi**2, "sqrt(pi)": math.sqrt(math.pi), "1/pi": 1/math.pi,
    "e": math.e, "e^2": math.e**2, "1/e": 1/math.e,
    "ln2": math.log(2), "ln10": math.log(10),
    "phi": PHI, "1/phi": 1/PHI, "sqrt2": math.sqrt(2), "sqrt3": math.sqrt(3),
    "1/2": 0.5, "1/3": 1/3, "2/3": 2/3, "3/2": 1.5,
    "1/4": 0.25, "3/4": 0.75, "4/3": 4/3,
    "1/5": 0.2, "2/5": 0.4, "3/5": 0.6,
    "1/6": 1/6, "5/6": 5/6, "1/7": 1/7, "1/8": 0.125, "7/8": 0.875,
    "9/4": 2.25, "9/8": 1.125,
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "10": 10,
    "12": 12, "26": 26, "56": 56,
    "1/alpha": 137.036, "alpha_em": alpha_em,
    "gamma_I": gamma_I, "C_coeff": 5.77, "alpha_k": 0.875,
    "EPRL_Vj_exp": 2.24, "GFT_Kj_exp": 2.77,
}
TARGET_LOG10 = {n: math.log10(v) for n, v in TARGETS.items() if v > 0}


def nearest_target(value):
    if value <= 0:
        return {"name": "N/A", "rel_error": 1.0, "log_dist": 1.0}
    log_v = math.log10(value)
    frac_v = log_v - math.floor(log_v)
    best_name, best_dist = "none", 1.0
    for tname, tlog in TARGET_LOG10.items():
        tfrac = tlog - math.floor(tlog)
        d = min(abs(frac_v - tfrac), abs(frac_v - tfrac + 1), abs(frac_v - tfrac - 1))
        if d < best_dist:
            best_dist = d
            best_name = tname
    tval = TARGETS[best_name]
    log_t = math.log10(tval)
    n = round(log_v - log_t)
    actual = tval * 10 ** n
    rel = abs(value - actual) / abs(actual) if actual != 0 else 1.0
    return {"name": best_name, "value": round(actual, 8), "rel_error": rel,
            "log_dist": best_dist, "pow10": n}


def scan_ratios(constants, tolerance=0.005):
    names = list(constants.keys())
    N = len(names)
    matches = []
    for i in range(N):
        for j in range(i + 1, N):
            a, b = constants[names[i]], constants[names[j]]
            va, vb = a["value"], b["value"]
            if va <= 0 or vb <= 0:
                continue
            for r, direction in [(va/vb, f"{names[i]}/{names[j]}"),
                                  (vb/va, f"{names[j]}/{names[i]}")]:
                nt = nearest_target(r)
                if nt["log_dist"] < tolerance:
                    cross = (a["domain"] != b["domain"])
                    matches.append({
                        "ratio_expr": direction,
                        "domain_a": a["domain"], "domain_b": b["domain"],
                        "value": round(r, 8), "target": nt["name"],
                        "rel_error": nt["rel_error"], "log_dist": nt["log_dist"],
                        "cross_domain": cross,
                    })
    matches.sort(key=lambda m: m["log_dist"])
    return matches


def target_histogram(matches):
    hist = defaultdict(lambda: {"total": 0, "cross": 0, "domains": set()})
    for m in matches:
        t = m["target"]
        hist[t]["total"] += 1
        if m["cross_domain"]:
            hist[t]["cross"] += 1
        hist[t]["domains"].add(m["domain_a"])
        hist[t]["domains"].add(m["domain_b"])
    return hist


# ══════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    sparc_table = load_sparc_table()
    if sparc_table is None or not ROTMOD_DIR.exists():
        print("ERROR: SPARC data not found.")
        sys.exit(1)

    valid_galaxies = [g for g in sparc_table if g["Vflat"] > 0 and g["Q"] <= 2]
    gal_lookup = {g["name"]: g for g in valid_galaxies}

    print("=" * 78)
    print("gap47c: FE-METHOD RATIO SCAN OF THE BRANCH BOUNDARY")
    print("=" * 78)

    # ── Phase 1: Classify galaxies ────────────────────────────────────
    print("\nPhase 1: Classifying galaxies into branches...")

    density_props = []
    accel_props = []
    all_fit_params = {"density_k": [], "density_rho_kappa": [],
                      "accel_k": [], "accel_a0": []}

    for gi, ginfo in enumerate(valid_galaxies):
        rc = load_rotation_curve(ginfo["name"])
        if rc is None:
            continue
        Vbar = compute_Vbar(rc)
        density_result = compute_density_profile(Vbar, rc["r_kpc"])
        if density_result is None:
            continue
        rho_profile, valid_mask = density_result
        if np.sum(valid_mask) < 5:
            continue

        res_d = fit_density(rc, Vbar, rho_profile, valid_mask)
        res_a = fit_accel(rc, Vbar, valid_mask)

        all_fit_params["density_k"].append(res_d.x[0])
        all_fit_params["density_rho_kappa"].append(10**res_d.x[1])
        all_fit_params["accel_k"].append(res_a.x[0])
        all_fit_params["accel_a0"].append(10**res_a.x[1])

        props = {
            "Vflat": ginfo["Vflat"], "T": ginfo["T"],
            "L36": ginfo["L36_1e9Lsun"], "SBeff": ginfo["SBeff"],
            "SBdisk": ginfo["SBdisk"], "Rdisk": ginfo["Rdisk_kpc"],
            "Reff": ginfo["Reff_kpc"], "MHI": ginfo["MHI_1e9Msun"],
            "D_Mpc": ginfo["D_Mpc"],
            "k_density": res_d.x[0], "rho_kappa": 10**res_d.x[1],
            "k_accel": res_a.x[0], "a0_fit": 10**res_a.x[1],
        }

        if res_d.fun < res_a.fun:
            density_props.append(props)
        else:
            accel_props.append(props)

        if (gi + 1) % 20 == 0:
            print(f"  ... {gi + 1}/{len(valid_galaxies)}")

    print(f"\n  Density branch: {len(density_props)} galaxies")
    print(f"  Accel branch:   {len(accel_props)} galaxies")

    # ── Phase 2: Build constants dictionary from branch properties ────
    print("\n" + "=" * 78)
    print("Phase 2: Building constants from branch statistics")
    print("=" * 78)

    # Compute statistics for each branch
    def branch_stats(props_list, prefix):
        keys = ["Vflat", "T", "L36", "SBeff", "SBdisk", "Rdisk", "Reff",
                "MHI", "D_Mpc", "k_density", "rho_kappa", "k_accel", "a0_fit"]
        stats = {}
        for key in keys:
            vals = [p[key] for p in props_list if p[key] > 0]
            if vals:
                stats[f"{prefix}_med_{key}"] = np.median(vals)
                stats[f"{prefix}_mean_{key}"] = np.mean(vals)
        return stats

    d_stats = branch_stats(density_props, "D")
    a_stats = branch_stats(accel_props, "A")

    # Build the constants dictionary for ratio scanning
    GALAXY_CONSTANTS = {}

    # Branch medians
    for key, val in d_stats.items():
        GALAXY_CONSTANTS[key] = {"value": float(val), "domain": "density_branch"}
    for key, val in a_stats.items():
        GALAXY_CONSTANTS[key] = {"value": float(val), "domain": "accel_branch"}

    # Cross-branch ratios as explicit constants
    shared_keys = ["Vflat", "T", "L36", "SBeff", "SBdisk", "Rdisk", "Reff", "MHI"]
    for key in shared_keys:
        d_key = f"D_med_{key}"
        a_key = f"A_med_{key}"
        if d_key in d_stats and a_key in a_stats and d_stats[d_key] > 0 and a_stats[a_key] > 0:
            ratio = a_stats[a_key] / d_stats[d_key]
            GALAXY_CONSTANTS[f"ratio_A/D_{key}"] = {"value": float(ratio), "domain": "branch_ratio"}

    # Global fit parameter statistics
    for param_name in ["density_k", "density_rho_kappa", "accel_k", "accel_a0"]:
        vals = [v for v in all_fit_params[param_name] if v > 0]
        if vals:
            GALAXY_CONSTANTS[f"global_med_{param_name}"] = {
                "value": float(np.median(vals)), "domain": "fit_params"
            }
            GALAXY_CONSTANTS[f"global_mean_{param_name}"] = {
                "value": float(np.mean(vals)), "domain": "fit_params"
            }

    # Physical scale constants for cross-domain matching
    GALAXY_CONSTANTS["a0_MOND"] = {"value": _A0_MOND, "domain": "fundamental"}
    GALAXY_CONSTANTS["c_H0"] = {"value": 2.998e8 * 2.18e-18, "domain": "fundamental"}  # c × H₀
    GALAXY_CONSTANTS["G_Newton"] = {"value": _G, "domain": "fundamental"}
    GALAXY_CONSTANTS["kpc_m"] = {"value": _KPC_M, "domain": "fundamental"}

    # Iron constants for cross-domain check
    GALAXY_CONSTANTS["Fe56_A"] = {"value": 56, "domain": "nuclear"}
    GALAXY_CONSTANTS["Fe56_Z"] = {"value": 26, "domain": "nuclear"}
    GALAXY_CONSTANTS["Fe56_BE_A_MeV"] = {"value": 8.7903, "domain": "nuclear"}
    GALAXY_CONSTANTS["alpha_k"] = {"value": 0.875, "domain": "BRT"}
    GALAXY_CONSTANTS["C_coeff"] = {"value": 5.77, "domain": "BRT"}

    # Branch boundary values
    n_total = len(density_props) + len(accel_props)
    GALAXY_CONSTANTS["branch_fraction_density"] = {
        "value": len(density_props) / n_total, "domain": "topology"
    }
    GALAXY_CONSTANTS["branch_fraction_accel"] = {
        "value": len(accel_props) / n_total, "domain": "topology"
    }
    GALAXY_CONSTANTS["T_crossover"] = {
        "value": 5.5, "domain": "topology"  # midpoint between T=4 and T=7
    }

    print(f"\n  Constants dictionary: {len(GALAXY_CONSTANTS)} entries")
    print(f"  Domains: {set(v['domain'] for v in GALAXY_CONSTANTS.values())}")

    # Print key values
    print("\n  Key branch statistics:")
    for key in shared_keys:
        d_key = f"D_med_{key}"
        a_key = f"A_med_{key}"
        r_key = f"ratio_A/D_{key}"
        if d_key in d_stats and a_key in a_stats:
            ratio_val = a_stats[a_key] / d_stats[d_key] if d_stats[d_key] > 0 else 0
            print(f"    {key:10s}  D_med={d_stats[d_key]:10.3f}  A_med={a_stats[a_key]:10.3f}"
                  f"  A/D={ratio_val:.4f}")

    # ── Phase 3: Run ratio scanner ────────────────────────────────────
    print("\n" + "=" * 78)
    print("Phase 3: Fe-method ratio scan")
    print("=" * 78)

    matches = scan_ratios(GALAXY_CONSTANTS, tolerance=0.005)
    cross_matches = [m for m in matches if m["cross_domain"]]

    print(f"\n  Total matches (tol=0.005): {len(matches)}")
    print(f"  Cross-domain matches:     {len(cross_matches)}")

    # Target histogram
    hist = target_histogram(matches)
    print("\n  TARGET HISTOGRAM (all matches):")
    print(f"  {'Target':15s} {'Total':>6s} {'Cross':>6s} {'Domains':>8s}")
    print("  " + "-" * 45)
    sorted_targets = sorted(hist.items(), key=lambda x: -x[1]["total"])
    for tname, tdata in sorted_targets[:20]:
        print(f"  {tname:15s} {tdata['total']:6d} {tdata['cross']:6d}"
              f" {len(tdata['domains']):8d}")

    # Cross-domain histogram
    cross_hist = target_histogram(cross_matches)
    print("\n  TARGET HISTOGRAM (cross-domain only):")
    print(f"  {'Target':15s} {'Total':>6s} {'Domains':>8s}")
    print("  " + "-" * 35)
    sorted_cross = sorted(cross_hist.items(), key=lambda x: -x[1]["total"])
    for tname, tdata in sorted_cross[:15]:
        print(f"  {tname:15s} {tdata['total']:6d} {len(tdata['domains']):8d}")

    # ── Phase 4: Check for iron clusters ──────────────────────────────
    print("\n" + "=" * 78)
    print("Phase 4: Do iron's three clusters appear?")
    print("=" * 78)

    # Cluster A: 7/8
    cluster_a = sum(1 for m in cross_matches if m["target"] in {"7/8", "alpha_k"})
    # Cluster B: 2.22-2.24
    cluster_b = sum(1 for m in cross_matches if m["target"] in {"EPRL_Vj_exp"})
    # Cluster C: π-scaled
    cluster_c = sum(1 for m in cross_matches
                    if m["target"] in {"pi", "2pi", "1/(2pi)", "pi^2", "sqrt(pi)", "1/pi"})

    print(f"\n  Cluster A (7/8 = α_k):    {cluster_a} cross-domain matches")
    print(f"  Cluster B (2.22-2.24):    {cluster_b} cross-domain matches")
    print(f"  Cluster C (π-scaled):     {cluster_c} cross-domain matches")

    # Check dominant target
    if sorted_cross:
        dominant = sorted_cross[0]
        print(f"\n  DOMINANT TARGET: {dominant[0]} ({dominant[1]['total']} cross-domain hits)")

    # ── Phase 5: The key ratios ───────────────────────────────────────
    print("\n" + "=" * 78)
    print("Phase 5: Key cross-domain ratios")
    print("=" * 78)

    # Show top cross-domain matches
    print(f"\n  {'Ratio':40s} {'Value':>10s} {'Target':>10s} {'Error':>8s}")
    print("  " + "-" * 72)
    for m in cross_matches[:25]:
        print(f"  {m['ratio_expr']:40s} {m['value']:10.5f} {m['target']:>10s}"
              f" {m['rel_error']*100:7.3f}%")

    # ── Phase 6: Branch fraction check ────────────────────────────────
    print("\n" + "=" * 78)
    print("Phase 6: Branch partition numbers")
    print("=" * 78)

    n_d = len(density_props)
    n_a = len(accel_props)
    frac_d = n_d / n_total
    frac_a = n_a / n_total

    print(f"\n  Density: {n_d}/{n_total} = {frac_d:.4f}")
    print(f"  Accel:   {n_a}/{n_total} = {frac_a:.4f}")
    print(f"  Ratio D/A: {n_d/n_a:.4f}")
    print(f"  Ratio A/D: {n_a/n_d:.4f}")

    # Check against known ratios
    known_checks = {
        "7/8": 0.875,
        "1/phi": 1/PHI,
        "ln2": math.log(2),
        "1/sqrt2": 1/math.sqrt(2),
        "pi/4": math.pi/4,
        "5/6": 5/6,
        "e/pi": math.e/math.pi,
        "1/e": 1/math.e,
        "sqrt(pi)/pi": math.sqrt(math.pi)/math.pi,
    }

    print("\n  Branch fraction vs known constants:")
    for name, val in known_checks.items():
        err_d = abs(frac_d - val) / val * 100
        err_a = abs(frac_a - val) / val * 100
        err_ratio = abs(n_a/n_d - val) / val * 100
        markers = []
        if err_d < 5:
            markers.append(f"D={err_d:.1f}%")
        if err_a < 5:
            markers.append(f"A={err_a:.1f}%")
        if err_ratio < 5:
            markers.append(f"A/D={err_ratio:.1f}%")
        if markers:
            print(f"    {name:15s} = {val:.4f}  ← {', '.join(markers)}")

    # 56 = 7 × 8 check
    print(f"\n  n_d × n_a = {n_d} × {n_a} = {n_d * n_a}")
    print(f"  n_d + n_a = {n_total}")
    print("  7 × 8 = 56 (Fe-56 mass number)")
    print(f"  C(n_total, 2) = {n_total * (n_total - 1) // 2}")

    print("\n" + "=" * 78)

    # ── JSON Export ───────────────────────────────────────────────────
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Serialize histogram
    hist_export = {k: {"total": v["total"], "cross": v["cross"],
                       "n_domains": len(v["domains"])}
                   for k, v in hist.items()}
    cross_hist_export = {k: {"total": v["total"], "n_domains": len(v["domains"])}
                         for k, v in cross_hist.items()}

    output = {
        "script": "gap47c_branch_ratio_scan.py",
        "domain": "galaxies + multi-domain",
        "status": "exploratory",
        "n_galaxies": n_total,
        "n_density": n_d,
        "n_accel": n_a,
        "branch_fraction": {"density": frac_d, "accel": frac_a},
        "constants_scanned": len(GALAXY_CONSTANTS),
        "total_matches": len(matches),
        "cross_domain_matches": len(cross_matches),
        "target_histogram": hist_export,
        "cross_domain_histogram": cross_hist_export,
        "iron_clusters": {
            "A_seven_eighths": cluster_a,
            "B_2p22": cluster_b,
            "C_pi_scaled": cluster_c,
        },
        "dominant_target": sorted_cross[0][0] if sorted_cross else None,
        "top_cross_matches": cross_matches[:30],
    }

    out_path = RESULTS_DIR / "gap47c_branch_ratio_scan.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"  Results -> {out_path}")

    # ── Verification tests ──────────────────────────────────────────
    n_pass, n_fail = 0, 0
    print("\n" + "=" * 78)
    print("VERIFICATION TESTS")
    print("=" * 78)

    # T1: Both branches populated
    ok = n_d > 0 and n_a > 0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Both branches populated "
          f"({n_d} density + {n_a} accel = {n_total})")

    # T2: Total = 129 SPARC galaxies
    ok = n_total == 129
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: n_total = {n_total} (expected 129)")

    # T3: A/D ≈ 7/8 = 0.875 — gap114 prediction, 0.62% match
    ad_ratio = n_a / n_d
    ad_err = abs(ad_ratio - 7/8) / (7/8) * 100
    ok = ad_err < 5.0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: A/D = {n_a}/{n_d} = {ad_ratio:.4f} "
          f"(7/8 = 0.875, {ad_err:.2f}% off)")

    # T4: Density fraction ≈ 8/15 = 53.3% (EPRL vertex, gap178)
    density_err = abs(frac_d - 8/15) / (8/15) * 100
    ok = density_err < 10.0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Density fraction = {frac_d:.4f} "
          f"(8/15 = {8/15:.4f}, {density_err:.1f}% off)")

    # T5: Cross-domain matches found
    ok = len(cross_matches) > 0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: {len(cross_matches)} cross-domain matches")

    # T6: 7/8 cluster present
    ok = cluster_a > 0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Cluster A (7/8 = α_κ) = {cluster_a} hits")

    # T7: JSON output valid
    ok = out_path.exists()
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Results JSON written")

    print(f"\n  RESULTS: {n_pass}/{n_pass+n_fail} PASS, {n_fail}/{n_pass+n_fail} FAIL")
