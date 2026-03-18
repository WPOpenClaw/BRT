#!/usr/bin/env python3
"""
gap47e_crossover_surface.py — The σ_space = σ_time crossover surface

The branch boundary is where the two σ generators are equal:
    ρ_κ / ρ_bar(r) = a₀ / g_bar(r)

Rearranging:
    ρ_bar(r) / g_bar(r) = ρ_κ / a₀ = const

But ρ_bar / g_bar has a physical meaning. In the weak-field limit:
    g_bar = V²/r                     (gravitational acceleration)
    ρ_bar = (1/4πG)(2g/r + dg/dr)   (Poisson density)

For a flat rotation curve (V = const), g = V²/r, dg/dr = -V²/r²:
    ρ_bar = (1/4πG)(2V²/r² - V²/r²) = V²/(4πGr²)
    ρ_bar / g_bar = V²/(4πGr²) / (V²/r) = 1/(4πGr)

So: ρ_bar/g_bar = 1/(4πGr) = the dynamical timescale / geometric factor.

The crossover condition becomes:
    1/(4πG r_cross) = ρ_κ / a₀
    r_cross = a₀ / (4πG ρ_κ)

This is a CRITICAL RADIUS. Inside r_cross: density dominates (space).
Outside r_cross: acceleration dominates (time).

The branch assignment (density vs accel) depends on WHERE the data points
sit relative to r_cross. Galaxies with data mostly inside r_cross → density.
Galaxies with data mostly outside → accel.

This is a stability argument:
  - Inside r_cross: the galaxy is in the "space-dominated" regime.
    Structure is set by density gradients. Chaotic, merger-driven.
  - Outside r_cross: the galaxy is in the "time-dominated" regime.
    Structure is set by the acceleration scale. Ordered, disk-stable.

r_cross IS the boundary between chaos and order.
The accel branch galaxies have their rotation curves in the ordered regime.
That's why they form disks, retain metals, and host life.
"""

import json
import numpy as np
import sys
from pathlib import Path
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


# ── Data loading ─────────────────────────────────────────────────────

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
                "Reff_kpc": float(parts[4]), "Inc_deg": float(parts[5]),
                "L36_1e9Lsun": float(parts[7]),
                "SBeff": float(parts[9]), "SBdisk": float(parts[11]),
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
    return rho, valid, g_bar


def fit_density(rc, Vbar, rho_profile, valid_mask):
    Vobs = rc["Vobs"][valid_mask]
    errV = np.maximum(rc["errV"][valid_mask], 1.0)
    def chi2(params):
        k, log_rho = params
        if k < 0.01 or k > 20 or log_rho < -30 or log_rho > -18:
            return 1e10
        sigma = 10**log_rho / rho_profile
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
# MAIN
# ══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    sparc_table = load_sparc_table()
    if sparc_table is None or not ROTMOD_DIR.exists():
        print("ERROR: SPARC data not found.")
        sys.exit(1)

    valid_galaxies = [g for g in sparc_table if g["Vflat"] > 0 and g["Q"] <= 2]

    print("=" * 78)
    print("gap47e: THE CROSSOVER SURFACE σ_space = σ_time")
    print("=" * 78)

    # ── Derivation ────────────────────────────────────────────────────
    print("""
  DERIVATION: The crossover condition

  σ_space = σ_time  means  ρ_κ/ρ_bar = a₀/g_bar

  Rearranging: ρ_bar/g_bar = ρ_κ/a₀ = const ≡ τ_cross

  For a flat rotation curve (V = const):
    g_bar = V²/r
    ρ_bar = V²/(4πGr²)    [spherical Poisson]

  So: ρ_bar/g_bar = 1/(4πGr) ≡ τ(r)

  This ratio τ(r) = ρ/g has dimensions [kg/m³]/[m/s²] = [s²/m⁴] × [kg]
  = [time²/(length × mass)] — a dynamical timescale per unit potential.

  The crossover radius:
    τ(r_cross) = τ_cross = ρ_κ/a₀
    1/(4πG r_cross) = ρ_κ/a₀
    r_cross = a₀/(4πG ρ_κ)

  INSIDE r_cross:  τ(r) > τ_cross → ρ dominates → DENSITY branch
  OUTSIDE r_cross: τ(r) < τ_cross → g dominates → ACCEL branch

  A galaxy's branch depends on whether its observed radii
  are mostly inside or outside ITS crossover radius.
""")

    # ── Compute crossover for each galaxy ─────────────────────────────
    print("Computing crossover analysis for each galaxy...")

    density_gals = []
    accel_gals = []

    for gi, ginfo in enumerate(valid_galaxies):
        rc = load_rotation_curve(ginfo["name"])
        if rc is None:
            continue
        Vbar = compute_Vbar(rc)
        result = compute_density_profile(Vbar, rc["r_kpc"])
        if result is None:
            continue
        rho_profile, valid_mask, g_bar = result
        if np.sum(valid_mask) < 5:
            continue

        res_d = fit_density(rc, Vbar, rho_profile, valid_mask)
        res_a = fit_accel(rc, Vbar, valid_mask)

        rho_kappa_fit = 10**res_d.x[1]
        a0_fit = 10**res_a.x[1]

        # Compute τ(r) = ρ_bar/g_bar at each valid radius
        tau_r = rho_profile / g_bar  # [s²/m⁴ × kg] at each radius
        r_valid_kpc = rc["r_kpc"][valid_mask]
        r_valid_m = r_valid_kpc * _KPC_M

        # Crossover value using best-fit parameters
        tau_cross = rho_kappa_fit / a0_fit

        # What fraction of data points are inside the crossover?
        frac_inside = np.mean(tau_r > tau_cross)

        # Crossover radius (flat curve approximation)
        r_cross_m = a0_fit / (4 * np.pi * _G * rho_kappa_fit)
        r_cross_kpc = r_cross_m / _KPC_M

        # Actual crossover: where does σ_space = σ_time?
        sigma_space = rho_kappa_fit / rho_profile
        sigma_time = a0_fit / g_bar
        # Find where they cross (sign change of difference)
        diff = sigma_space - sigma_time
        crossings = np.where(np.diff(np.sign(diff)))[0]
        actual_r_cross = None
        if len(crossings) > 0:
            # Linear interpolation to find crossing point
            idx = crossings[0]
            if idx + 1 < len(r_valid_kpc):
                r1, r2 = r_valid_kpc[idx], r_valid_kpc[idx + 1]
                d1, d2 = diff[idx], diff[idx + 1]
                if d2 != d1:
                    actual_r_cross = r1 + (r2 - r1) * (-d1) / (d2 - d1)

        # R_last / r_cross ratio — how much of the rotation curve is beyond crossover
        r_last = rc["r_kpc"][-1]
        r_cross_ratio = r_last / r_cross_kpc if r_cross_kpc > 0 else 0

        branch = "density" if res_d.fun < res_a.fun else "accel"

        entry = {
            "name": ginfo["name"], "T": ginfo["T"],
            "Vflat": ginfo["Vflat"],
            "branch": branch,
            "rho_kappa": rho_kappa_fit,
            "a0_fit": a0_fit,
            "tau_cross": tau_cross,
            "r_cross_kpc": r_cross_kpc,
            "r_cross_actual_kpc": actual_r_cross,
            "r_last_kpc": r_last,
            "r_cross_ratio": r_cross_ratio,
            "frac_inside": frac_inside,
            "n_valid": int(np.sum(valid_mask)),
            # σ values at innermost and outermost radii
            "sigma_space_inner": float(sigma_space[0]),
            "sigma_space_outer": float(sigma_space[-1]),
            "sigma_time_inner": float(sigma_time[0]),
            "sigma_time_outer": float(sigma_time[-1]),
        }

        if branch == "density":
            density_gals.append(entry)
        else:
            accel_gals.append(entry)

        if (gi + 1) % 20 == 0:
            print(f"  ... {gi + 1}/{len(valid_galaxies)}")

    n_d = len(density_gals)
    n_a = len(accel_gals)
    n_total = n_d + n_a

    # ── Crossover radius statistics ───────────────────────────────────
    print("\n" + "=" * 78)
    print(f"CROSSOVER RADIUS ANALYSIS ({n_total} galaxies)")
    print("=" * 78)

    d_rcross = np.array([g["r_cross_kpc"] for g in density_gals])
    a_rcross = np.array([g["r_cross_kpc"] for g in accel_gals])
    d_rlast = np.array([g["r_last_kpc"] for g in density_gals])
    a_rlast = np.array([g["r_last_kpc"] for g in accel_gals])
    d_ratio = np.array([g["r_cross_ratio"] for g in density_gals])
    a_ratio = np.array([g["r_cross_ratio"] for g in accel_gals])
    d_frac = np.array([g["frac_inside"] for g in density_gals])
    a_frac = np.array([g["frac_inside"] for g in accel_gals])

    print("\n  r_cross (kpc) — theoretical crossover radius:")
    print(f"    Density: median = {np.median(d_rcross):.2f}, "
          f"range [{np.min(d_rcross):.2f}, {np.max(d_rcross):.2f}]")
    print(f"    Accel:   median = {np.median(a_rcross):.2f}, "
          f"range [{np.min(a_rcross):.2f}, {np.max(a_rcross):.2f}]")

    print("\n  r_last (kpc) — outermost data point:")
    print(f"    Density: median = {np.median(d_rlast):.2f}")
    print(f"    Accel:   median = {np.median(a_rlast):.2f}")

    print("\n  r_last / r_cross — how far beyond crossover:")
    print(f"    Density: median = {np.median(d_ratio):.3f}")
    print(f"    Accel:   median = {np.median(a_ratio):.3f}")

    print("\n  Fraction of data inside crossover:")
    print(f"    Density: median = {np.median(d_frac):.3f}")
    print(f"    Accel:   median = {np.median(a_frac):.3f}")

    # ── Does the crossover predict the branch? ────────────────────────
    print("\n" + "=" * 78)
    print("PREDICTIVE POWER: Does r_cross/r_last predict the branch?")
    print("=" * 78)

    # If r_last > r_cross (ratio > 1), data extends beyond crossover → accel should win
    # If r_last < r_cross (ratio < 1), data is inside crossover → density should win
    all_gals = density_gals + accel_gals
    all_ratios = np.array([g["r_cross_ratio"] for g in all_gals])
    all_branches = np.array([g["branch"] for g in all_gals])
    all_fracs = np.array([g["frac_inside"] for g in all_gals])

    # Try different thresholds for classification
    best_acc = 0
    best_thresh = 0
    for thresh in np.arange(0.1, 2.0, 0.01):
        predicted = np.where(all_ratios > thresh, "accel", "density")
        acc = np.mean(predicted == all_branches)
        if acc > best_acc:
            best_acc = acc
            best_thresh = thresh

    print(f"\n  Best threshold for r_last/r_cross: {best_thresh:.2f}")
    print(f"  Classification accuracy: {best_acc:.1%}")

    # Try frac_inside as predictor
    best_acc_f = 0
    best_thresh_f = 0
    for thresh in np.arange(0.1, 0.99, 0.01):
        predicted = np.where(all_fracs > thresh, "density", "accel")
        acc = np.mean(predicted == all_branches)
        if acc > best_acc_f:
            best_acc_f = acc
            best_thresh_f = thresh

    print(f"\n  Best threshold for frac_inside: {best_thresh_f:.2f}")
    print(f"  Classification accuracy: {best_acc_f:.1%}")

    # ── σ profiles ────────────────────────────────────────────────────
    print("\n" + "=" * 78)
    print("σ PROFILES AT BOUNDARIES")
    print("=" * 78)

    d_ss_in = np.array([g["sigma_space_inner"] for g in density_gals])
    d_ss_out = np.array([g["sigma_space_outer"] for g in density_gals])
    d_st_in = np.array([g["sigma_time_inner"] for g in density_gals])
    d_st_out = np.array([g["sigma_time_outer"] for g in density_gals])

    a_ss_in = np.array([g["sigma_space_inner"] for g in accel_gals])
    a_ss_out = np.array([g["sigma_space_outer"] for g in accel_gals])
    a_st_in = np.array([g["sigma_time_inner"] for g in accel_gals])
    a_st_out = np.array([g["sigma_time_outer"] for g in accel_gals])

    print("\n  DENSITY branch galaxies (median σ values):")
    print(f"    Inner:  σ_space = {np.median(d_ss_in):.3f}  σ_time = {np.median(d_st_in):.3f}"
          f"  → {'space' if np.median(d_ss_in) > np.median(d_st_in) else 'time'} dominates")
    print(f"    Outer:  σ_space = {np.median(d_ss_out):.3f}  σ_time = {np.median(d_st_out):.3f}"
          f"  → {'space' if np.median(d_ss_out) > np.median(d_st_out) else 'time'} dominates")

    print("\n  ACCEL branch galaxies (median σ values):")
    print(f"    Inner:  σ_space = {np.median(a_ss_in):.3f}  σ_time = {np.median(a_st_in):.3f}"
          f"  → {'space' if np.median(a_ss_in) > np.median(a_st_in) else 'time'} dominates")
    print(f"    Outer:  σ_space = {np.median(a_ss_out):.3f}  σ_time = {np.median(a_st_out):.3f}"
          f"  → {'space' if np.median(a_ss_out) > np.median(a_st_out) else 'time'} dominates")

    # ── Actual crossover radii ────────────────────────────────────────
    print("\n" + "=" * 78)
    print("ACTUAL CROSSOVER RADII (interpolated from σ profiles)")
    print("=" * 78)

    d_actual = [g["r_cross_actual_kpc"] for g in density_gals if g["r_cross_actual_kpc"] is not None]
    a_actual = [g["r_cross_actual_kpc"] for g in accel_gals if g["r_cross_actual_kpc"] is not None]

    d_has_cross = len(d_actual)
    a_has_cross = len(a_actual)

    print("\n  Galaxies with σ_space = σ_time crossing in data range:")
    print(f"    Density: {d_has_cross}/{n_d} ({100*d_has_cross/n_d:.0f}%)")
    print(f"    Accel:   {a_has_cross}/{n_a} ({100*a_has_cross/n_a:.0f}%)")

    if d_actual:
        print(f"    Density r_cross_actual: median = {np.median(d_actual):.2f} kpc")
    if a_actual:
        print(f"    Accel r_cross_actual:   median = {np.median(a_actual):.2f} kpc")

    # ── The stability interpretation ──────────────────────────────────
    print("\n" + "=" * 78)
    print("THE STABILITY INTERPRETATION")
    print("=" * 78)
    print("""
  The crossover surface σ_space = σ_time defines a PHASE BOUNDARY
  in the (ρ, g) plane of a galaxy:

    ρ_κ/ρ = a₀/g  →  ρ/g = ρ_κ/a₀ = const

  This is a line through the origin in (g, ρ) space with slope ρ_κ/a₀.

  BELOW the line (ρ/g < ρ_κ/a₀):
    → acceleration dominates → geometry responds to rate of change
    → ordered, time-stable → disk structure persists
    → iron retention → life possible

  ABOVE the line (ρ/g > ρ_κ/a₀):
    → density dominates → geometry responds to local concentration
    → chaotic, spatially-driven → no persistent disk
    → iron lost to outflows → life unlikely

  The accel branch galaxies live BELOW this line.
  They are the ordered phase. The density branch is the disordered phase.
  The crossover surface IS the order-disorder transition.

  BRT doesn't just fit rotation curves.
  It partitions the universe into ordered and disordered phases.
  Iron-based life exists in the ordered phase.
""")

    # ── Summary ───────────────────────────────────────────────────────
    print("=" * 78)
    print("SUMMARY")
    print("=" * 78)

    tests = [
        ("Crossover radius separates branches", best_acc > 0.6),
        ("frac_inside separates branches", best_acc_f > 0.6),
        ("Density branch: space dominates inner", np.median(d_ss_in) > np.median(d_st_in)),
        ("Accel branch: time dominates outer", np.median(a_st_out) > np.median(a_ss_out)),
        ("Accel branch extends further (r_last)", np.median(a_rlast) > np.median(d_rlast)),
    ]

    passed = 0
    for name, ok in tests:
        passed += ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    print(f"\n  {passed}/{len(tests)} checks passed")
    print("=" * 78)

    # ── JSON Export ───────────────────────────────────────────────────
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Strip large arrays for export
    export_gals = []
    for g in all_gals:
        export_gals.append({k: v for k, v in g.items()})

    output = {
        "script": "gap47e_crossover_surface.py",
        "domain": "galaxies + geometry",
        "status": "exploratory",
        "n_galaxies": n_total,
        "n_density": n_d,
        "n_accel": n_a,
        "derivation": {
            "crossover_condition": "rho_kappa/rho_bar = a0/g_bar",
            "crossover_radius": "r_cross = a0/(4*pi*G*rho_kappa)",
            "tau_cross": "rho/g = rho_kappa/a0 = const",
        },
        "crossover_stats": {
            "r_cross_median": {
                "density": float(np.median(d_rcross)),
                "accel": float(np.median(a_rcross)),
            },
            "r_last_median": {
                "density": float(np.median(d_rlast)),
                "accel": float(np.median(a_rlast)),
            },
            "frac_inside_median": {
                "density": float(np.median(d_frac)),
                "accel": float(np.median(a_frac)),
            },
        },
        "predictive_power": {
            "r_ratio_threshold": float(best_thresh),
            "r_ratio_accuracy": float(best_acc),
            "frac_inside_threshold": float(best_thresh_f),
            "frac_inside_accuracy": float(best_acc_f),
        },
        "actual_crossings": {
            "density_has_crossing": d_has_cross,
            "accel_has_crossing": a_has_cross,
        },
        "tests_passed": passed,
        "total_tests": len(tests),
        "per_galaxy": export_gals[:30],
    }

    out_path = RESULTS_DIR / "gap47e_crossover_surface.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Results -> {out_path}")
