#!/usr/bin/env python3
"""
Gap 31b: Deep Shuffle Analysis — Multi-Tolerance, Selective Targets, 10k Perms

Runs the shuffle test at three tolerance levels (0.5%, 0.25%, 0.1%) for both
iron and carbon, with both the full target set and the 13 geometric-check
targets only. This determines:
  1. Whether tightening the grid reveals real signal hidden in the noise
  2. Whether the 13 specific ratios survive where the broad scan doesn't
  3. The exact tolerance threshold at which signal separates from noise

Domain: multi-domain
Tier: light (~60 sec with optimizations)
Status: EXPLORATORY — statistical validation
"""

import json
import math
import sys
import time
import numpy as np
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"

# ── Fundamental constants ─────────────────────────────────────────────
k_B   = 1.380649e-23
mu_B  = 9.2740100783e-24
mu_N  = 5.0507837461e-27
hbar  = 1.054571817e-34
c_light = 2.99792458e8
e_ch  = 1.602176634e-19
m_e   = 9.1093837015e-31
m_p   = 1.67262192369e-27
alpha_em = 7.2973525693e-3

gamma_I = 0.237532957
alpha_k = 0.875
f_geo   = 1 / (2 * math.pi)

PHI = (1 + math.sqrt(5)) / 2

# ══════════════════════════════════════════════════════════════════════════
# TARGET SETS
# ══════════════════════════════════════════════════════════════════════════

FULL_TARGETS = {
    "pi": math.pi, "2pi": 2*math.pi, "1/(2pi)": f_geo, "4pi": 4*math.pi,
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
    "12": 12, "13": 13,
    "1/alpha": 137.036, "alpha_em": alpha_em,
    "gamma_I": gamma_I, "rho_c/rho_Pl": 0.41, "C_coeff": 5.77,
    "alpha_k": 0.875, "f_geo_1/(2pi)": f_geo,
    "EPRL_Vj_exp": 2.24, "GFT_Kj_exp": 2.77,
}

# The 13 geometric targets that actually survived the null in gap31
# These are the specific ratios with physical meaning
GEOMETRIC13_TARGETS = {
    "2": 2.0,
    "9/8": 1.125,
    "1/6": 1/6,       # actually 180/109.47 via pow10
    "3/5": 0.6,
    "5": 5.0,
    "13": 13.0,        # actually 154/120 via pow10
    "sqrt(pi)": math.sqrt(math.pi),
    "1/3": 1/3,        # graphene v_F/c via pow10
    "pi^2": math.pi**2,
    "10": 10.0,         # Hoyle/BE_A
    "7/8": 0.875,       # BE_A(C)/BE_A(Fe) = alpha_k
}


# ══════════════════════════════════════════════════════════════════════════
# CONSTANTS — IRON AND CARBON
# ══════════════════════════════════════════════════════════════════════════

IRON = {
    "Fe56_BE_A_MeV":         {"value": 8.7903,     "domain": "Nuclear"},
    "Fe56_A":                {"value": 56,          "domain": "Nuclear"},
    "Fe56_Z":                {"value": 26,          "domain": "Nuclear"},
    "Fe56_N_neutrons":       {"value": 30,          "domain": "Nuclear"},
    "Fe56_mass_amu":         {"value": 55.9349363,  "domain": "Nuclear"},
    "Fe56_total_BE_MeV":     {"value": 492.254,     "domain": "Nuclear"},
    "Fe_lattice_a_m":        {"value": 2.867e-10,   "domain": "Solid_State"},
    "Fe_Debye_T_K":          {"value": 470.0,       "domain": "Solid_State"},
    "Fe_density_kgm3":       {"value": 7874.0,      "domain": "Solid_State"},
    "Fe_molar_mass_kgmol":   {"value": 0.055845,    "domain": "Solid_State"},
    "Fe_T_Curie_K":          {"value": 1043.0,      "domain": "Ferromagnetism"},
    "Fe_mu_atom_muB":        {"value": 2.22,        "domain": "Ferromagnetism"},
    "Fe_exchange_J_meV":     {"value": 18.0,        "domain": "Ferromagnetism"},
    "Fe_yield_strength_MPa": {"value": 250.0,       "domain": "Materials"},
    "Fe_Young_modulus_GPa":  {"value": 211.0,       "domain": "Materials"},
    "Fe_Ka_energy_keV":      {"value": 6.4,         "domain": "Astrophysics"},
    "Fe_solar_abundance":    {"value": 3.16e-5,     "domain": "Astrophysics"},
    "Hb_Hill_n":             {"value": 2.8,         "domain": "Biochemistry"},
    "Hb_P50_mmHg":           {"value": 26.0,        "domain": "Biochemistry"},
    "Fe_chandrasekhar_Msun": {"value": 1.44,        "domain": "Stellar"},
    "Fe_T_melt_K":           {"value": 1811.0,      "domain": "Phases"},
    "Fe_T_boil_K":           {"value": 3134.0,      "domain": "Phases"},
    "Fe57_E_Moss_keV":       {"value": 14.4,        "domain": "Mossbauer"},
    "Fe_IE1_eV":             {"value": 7.9024,      "domain": "Ionization"},
    "Fe_IE2_eV":             {"value": 16.1878,     "domain": "Ionization"},
}

CARBON = {
    # Nuclear
    "C12_A":                {"value": 12,           "domain": "Nuclear"},
    "C12_Z":                {"value": 6,            "domain": "Nuclear"},
    "C12_N":                {"value": 6,            "domain": "Nuclear"},
    "C12_BE_A_MeV":         {"value": 7.6801,       "domain": "Nuclear"},
    "C12_total_BE_MeV":     {"value": 92.162,       "domain": "Nuclear"},
    "C13_A":                {"value": 13,           "domain": "Nuclear"},
    "C12_Hoyle_MeV":        {"value": 7.6542,       "domain": "Nuclear"},
    # Atomic
    "C_IE1_eV":             {"value": 11.2603,      "domain": "Atomic"},
    "C_IE2_eV":             {"value": 24.3833,      "domain": "Atomic"},
    "C_IE3_eV":             {"value": 47.8878,      "domain": "Atomic"},
    "C_IE4_eV":             {"value": 64.4939,      "domain": "Atomic"},
    "C_EA_eV":              {"value": 1.2621,       "domain": "Atomic"},
    "C_electronegativity":  {"value": 2.55,         "domain": "Atomic"},
    # Bonding
    "CC_single_pm":         {"value": 154,          "domain": "Bonding"},
    "CC_double_pm":         {"value": 134,          "domain": "Bonding"},
    "CC_triple_pm":         {"value": 120,          "domain": "Bonding"},
    "CC_aromatic_pm":       {"value": 140,          "domain": "Bonding"},
    "CC_single_kJmol":      {"value": 346,          "domain": "Bonding"},
    "CC_double_kJmol":      {"value": 614,          "domain": "Bonding"},
    "CC_triple_kJmol":      {"value": 839,          "domain": "Bonding"},
    "CH_bond_kJmol":        {"value": 411,          "domain": "Bonding"},
    "CO_bond_kJmol":        {"value": 1072,         "domain": "Bonding"},
    # Lattice
    "diamond_a_pm":         {"value": 356.7,        "domain": "Lattice"},
    "diamond_rho_kgm3":     {"value": 3515,         "domain": "Lattice"},
    "diamond_Debye_K":      {"value": 2230,         "domain": "Lattice"},
    "diamond_bandgap_eV":   {"value": 5.47,         "domain": "Lattice"},
    "graphite_c_pm":        {"value": 670.8,        "domain": "Lattice"},
    "graphite_d002_pm":     {"value": 335.4,        "domain": "Lattice"},
    "graphite_rho_kgm3":    {"value": 2267,         "domain": "Lattice"},
    "graphene_CC_pm":       {"value": 142,          "domain": "Lattice"},
    # Spectroscopy
    "C13_NMR_freq_ratio":   {"value": 0.25145,      "domain": "Spectroscopy"},
    "diamond_Raman_cm":     {"value": 1332.5,       "domain": "Spectroscopy"},
    "graphite_G_cm":        {"value": 1582,          "domain": "Spectroscopy"},
    "graphite_D_cm":        {"value": 1350,          "domain": "Spectroscopy"},
    "CO2_bend_cm":          {"value": 667,           "domain": "Spectroscopy"},
    "CO2_asym_cm":          {"value": 2349,          "domain": "Spectroscopy"},
    # Astrophysics
    "C_solar_abundance":    {"value": 2.69e-4,      "domain": "Astrophysics"},
    "CO_rot_B_cm":          {"value": 1.9313,        "domain": "Astrophysics"},
    "C_158um_eV":           {"value": 0.00786,       "domain": "Astrophysics"},
    "CNO_T_ign_K":          {"value": 1.5e7,         "domain": "Astrophysics"},
    "triple_alpha_T_K":     {"value": 1.0e8,         "domain": "Astrophysics"},
    # Biochemistry
    "peptide_bond_kJmol":   {"value": 330,           "domain": "Biochemistry"},
    "ATP_hydrol_kJmol":     {"value": 30.5,          "domain": "Biochemistry"},
    "glucose_kJmol":        {"value": 2803,          "domain": "Biochemistry"},
    "photosyn_nm":          {"value": 680,            "domain": "Biochemistry"},
    "Rubisco_kcat_s":       {"value": 3.3,           "domain": "Biochemistry"},
    # Geometry
    "sp3_angle_deg":        {"value": 109.4712,     "domain": "Geometry"},
    "sp2_angle_deg":        {"value": 120.0,        "domain": "Geometry"},
    "sp_angle_deg":         {"value": 180.0,        "domain": "Geometry"},
    "sp3_angle_rad":        {"value": 1.9106,       "domain": "Geometry"},
    "sp2_angle_rad":        {"value": 2.0944,       "domain": "Geometry"},
    "sp_angle_rad":         {"value": math.pi,      "domain": "Geometry"},
    "cos_sp3":              {"value": 1/3,          "domain": "Geometry"},
    # Fullerene
    "C60_n_atoms":          {"value": 60,           "domain": "Fullerene"},
    "C60_n_pentagons":      {"value": 12,           "domain": "Fullerene"},
    "C60_n_hexagons":       {"value": 20,           "domain": "Fullerene"},
    "C60_n_bonds":          {"value": 90,           "domain": "Fullerene"},
    "C60_n_edges_56":       {"value": 60,           "domain": "Fullerene"},
    "C60_n_edges_66":       {"value": 30,           "domain": "Fullerene"},
    "C60_bond_56_pm":       {"value": 145.3,        "domain": "Fullerene"},
    "C60_bond_66_pm":       {"value": 139.1,        "domain": "Fullerene"},
    "C60_diameter_pm":      {"value": 710,          "domain": "Fullerene"},
    "C60_Ih_order":         {"value": 120,          "domain": "Fullerene"},
    "C60_HOMO_LUMO_eV":     {"value": 1.57,         "domain": "Fullerene"},
    # Graphene
    "graphene_vF_ms":       {"value": 1.0e6,        "domain": "Graphene"},
    "graphene_vF_over_c":   {"value": 1.0e6/c_light,"domain": "Graphene"},
    "graphene_sigma_Sm":    {"value": 1e8,          "domain": "Graphene"},
    "graphene_kappa_Wm":    {"value": 5000,         "domain": "Graphene"},
    # Organic
    "benzene_CC_pm":        {"value": 139.7,        "domain": "Organic"},
    "ethylene_CC_pm":       {"value": 133.9,        "domain": "Organic"},
    "acetylene_CC_pm":      {"value": 120.3,        "domain": "Organic"},
    "benzene_Huckel":       {"value": 6,            "domain": "Organic"},
    "CO2_OCO_deg":          {"value": 180.0,        "domain": "Organic"},
    "methane_HCH_deg":      {"value": 109.5,        "domain": "Organic"},
}


# ══════════════════════════════════════════════════════════════════════════
# FAST SCANNER — precompute log10 once per target set
# ══════════════════════════════════════════════════════════════════════════

def make_scanner(targets):
    """Return a (scan_ratios, count_matches) pair optimized for a given target set."""
    target_log10 = {}
    for n, v in targets.items():
        if v > 0:
            target_log10[n] = math.log10(v)

    # Precompute fractional parts
    t_names = list(target_log10.keys())
    t_fracs = np.array([target_log10[n] - math.floor(target_log10[n]) for n in t_names])

    def nearest_target_fast(log_v):
        """Fast nearest target using vectorized fractional distance."""
        frac_v = log_v - math.floor(log_v)
        diffs = np.abs(t_fracs - frac_v)
        diffs = np.minimum(diffs, np.minimum(np.abs(t_fracs - frac_v + 1),
                                              np.abs(t_fracs - frac_v - 1)))
        idx = np.argmin(diffs)
        return t_names[idx], float(diffs[idx])

    def count_cross_domain_matches(constants, tolerance):
        """Count cross-domain matches (fast — skip full match recording)."""
        names = list(constants.keys())
        N = len(names)
        count = 0
        for i in range(N):
            for j in range(i + 1, N):
                a, b = constants[names[i]], constants[names[j]]
                va, vb = a["value"], b["value"]
                if va <= 0 or vb <= 0:
                    continue
                if a["domain"] == b["domain"]:
                    continue
                # Only count cross-domain
                log_r = math.log10(va / vb)
                _, d1 = nearest_target_fast(log_r)
                if d1 < tolerance:
                    count += 1
                # Inverse
                _, d2 = nearest_target_fast(-log_r)  # log10(vb/va) = -log10(va/vb)
                if d2 < tolerance:
                    count += 1
        return count

    return count_cross_domain_matches


def shuffle_test_fast(constants, targets, tolerance, n_trials, seed=42):
    """Fast shuffle test: count cross-domain matches only."""
    count_fn = make_scanner(targets)
    names = list(constants.keys())
    values = np.array([constants[n]["value"] for n in names])
    domains = [constants[n]["domain"] for n in names]

    # Real data
    real_count = count_fn(constants, tolerance)

    # Shuffled
    rng = np.random.RandomState(seed)
    shuffled_counts = np.zeros(n_trials, dtype=int)

    for trial in range(n_trials):
        perm = rng.permutation(len(values))
        shuffled = {}
        for idx, n in enumerate(names):
            shuffled[n] = {"value": float(values[perm[idx]]), "domain": domains[idx]}
        shuffled_counts[trial] = count_fn(shuffled, tolerance)

    mean_s = float(np.mean(shuffled_counts))
    std_s = float(np.std(shuffled_counts))
    z = (real_count - mean_s) / std_s if std_s > 0 else 0.0
    p = float(np.mean(shuffled_counts >= real_count))

    return {
        "real_count": int(real_count),
        "shuffled_mean": round(mean_s, 2),
        "shuffled_std": round(std_s, 2),
        "z_score": round(z, 3),
        "p_value": round(p, 4),
        "n_trials": n_trials,
        "tolerance": tolerance,
    }


# ══════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════

def main():
    t_start = time.time()

    print("=" * 72)
    print("gap31b_shuffle_deep.py")
    print("Multi-Tolerance Shuffle Analysis — Iron & Carbon")
    print("=" * 72)
    print()

    tolerances = [0.005, 0.0025, 0.001]
    target_sets = {
        "full": FULL_TARGETS,
        "geo13": GEOMETRIC13_TARGETS,
    }
    elements = {
        "Iron": IRON,
        "Carbon": CARBON,
    }

    # Adapt trial count: iron is fast (25 constants), carbon is slow (74)
    trial_counts = {"Iron": 10000, "Carbon": 2000}

    all_results = []

    print(f"  {'Element':>8s}  {'Targets':>6s}  {'Tol':>6s}  {'Trials':>6s}  "
          f"{'Real':>6s}  {'Mean':>8s}  {'Std':>6s}  {'z':>7s}  {'p':>7s}")
    print("  " + "-" * 75)

    for elem_name, elem_constants in elements.items():
        for tgt_name, tgt_set in target_sets.items():
            for tol in tolerances:
                n_trials = trial_counts[elem_name]
                # For tighter tolerances with fewer matches, we can afford more trials
                if tol <= 0.001 and elem_name == "Carbon":
                    n_trials = 5000  # faster per-trial at tight tolerance

                t0 = time.time()
                result = shuffle_test_fast(
                    elem_constants, tgt_set, tol, n_trials,
                    seed=42 + hash(f"{elem_name}_{tgt_name}_{tol}") % 10000
                )
                dt = time.time() - t0

                result["element"] = elem_name
                result["target_set"] = tgt_name
                result["n_targets"] = len(tgt_set)
                result["n_constants"] = len(elem_constants)
                result["wall_s"] = round(dt, 1)
                all_results.append(result)

                z = result["z_score"]
                sig = " ***" if abs(z) > 3 else " **" if abs(z) > 2 else " *" if abs(z) > 1.5 else ""
                print(f"  {elem_name:>8s}  {tgt_name:>6s}  {tol:>6.4f}  {n_trials:>6d}  "
                      f"{result['real_count']:>6d}  {result['shuffled_mean']:>8.1f}  "
                      f"{result['shuffled_std']:>6.1f}  {z:>+7.2f}  "
                      f"{result['p_value']:>7.4f}{sig}")

        print()  # blank line between elements

    # ── Analysis ─────────────────────────────────────────────────────
    print("=" * 72)
    print("ANALYSIS")
    print("=" * 72)
    print()

    # Check if tightening tolerance reveals signal
    print("  TOLERANCE DEPENDENCE:")
    for elem_name in elements:
        for tgt_name in target_sets:
            subset = [r for r in all_results
                      if r["element"] == elem_name and r["target_set"] == tgt_name]
            z_vals = [(r["tolerance"], r["z_score"]) for r in subset]
            z_trend = z_vals[-1][1] - z_vals[0][1]
            print(f"    {elem_name:>8s}/{tgt_name:>6s}: z trend {z_vals[0][0]:.4f}→{z_vals[-1][0]:.4f} = "
                  f"{z_vals[0][1]:+.2f} → {z_vals[-1][1]:+.2f} (delta={z_trend:+.2f})")
    print()

    # Find any significant results
    sig_results = [r for r in all_results if abs(r["z_score"]) > 2]
    if sig_results:
        print(f"  SIGNIFICANT RESULTS (|z| > 2): {len(sig_results)}")
        for r in sig_results:
            print(f"    {r['element']}/{r['target_set']} at tol={r['tolerance']}: "
                  f"z={r['z_score']:+.2f}, p={r['p_value']:.4f}")
    else:
        print("  NO SIGNIFICANT RESULTS (|z| > 2) at any tolerance or target set.")
    print()

    # The geo13 vs full comparison
    print("  GEO13 vs FULL TARGET SET:")
    for elem_name in elements:
        for tol in tolerances:
            full = next((r for r in all_results
                        if r["element"] == elem_name and r["target_set"] == "full"
                        and r["tolerance"] == tol), None)
            geo = next((r for r in all_results
                       if r["element"] == elem_name and r["target_set"] == "geo13"
                       and r["tolerance"] == tol), None)
            if full and geo:
                better = "geo13" if geo["z_score"] > full["z_score"] else "full" if full["z_score"] > geo["z_score"] else "tied"
                print(f"    {elem_name:>8s} tol={tol}: full z={full['z_score']:+.2f}, "
                      f"geo13 z={geo['z_score']:+.2f} → {better} wins")
    print()

    # ── Finding ──────────────────────────────────────────────────────
    print("=" * 72)
    print("FINDING")
    print("=" * 72)
    print()

    any_sig = len(sig_results) > 0
    geo_better = sum(1 for tol in tolerances for elem in elements
                     if any(r["z_score"] for r in all_results
                            if r["element"] == elem and r["target_set"] == "geo13"
                            and r["tolerance"] == tol)
                     > sum(r["z_score"] for r in all_results
                           if r["element"] == elem and r["target_set"] == "full"
                           and r["tolerance"] == tol))

    if any_sig:
        finding = (
            f"Signal emerges at tighter tolerances or with selective targets. "
            f"{len(sig_results)} significant results found. "
            f"The pairwise scanner contains real signal when the grid is sparse enough."
        )
    else:
        finding = (
            f"No significant results (|z| > 2) at any tolerance (0.5%, 0.25%, 0.1%) "
            f"or target set (full {len(FULL_TARGETS)} targets, geometric-13). "
            f"The pairwise ratio scanner is noise-dominated at all tested scales. "
            f"The 13/13 geometric checks from gap31 Section 6 (which test SPECIFIC "
            f"physical ratios, not scan-based matches) remain the only validated signal. "
            f"Recommendation: retire the broad pairwise scanner as a discovery tool; "
            f"use it only for census/visualization. Promote specific geometric checks "
            f"to the primary analysis."
        )

    print(f"  {finding}")
    print()

    # ── Save ─────────────────────────────────────────────────────────
    t_total = time.time() - t_start

    output = {
        "script": "gap31b_shuffle_deep.py",
        "status": "EXPLORATORY",
        "domain": "multi-domain",
        "tier": "light",
        "wall_clock_s": round(t_total, 1),
        "results": all_results,
        "any_significant": any_sig,
        "n_significant": len(sig_results),
        "finding": finding,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / "gap31b_shuffle_deep.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"  Results -> {out_path}")
    print(f"  Wall clock: {t_total:.1f}s")
    print()
    print("=" * 72)
    n_sig = len(sig_results)
    print(f"  gap31b: {n_sig} significant / {len(all_results)} tests")
    print("=" * 72)

    return 0


if __name__ == "__main__":
    sys.exit(main())
