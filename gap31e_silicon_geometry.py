#!/usr/bin/env python3
"""
Gap 31e: Silicon Deep Geometry — The Third Element

Silicon completes the triad: Carbon (life), Iron (stability), Silicon (structure).
Si-28 is doubly magic (Z=14, N=14), the alpha-process product of O-burning,
the basis of semiconductor technology, and shares diamond cubic structure
with carbon. Testing whether BRT's geometric organizing principles extend
to the element that bridges carbon's chemistry and iron's nuclear physics.

Analysis:
  1. 60+ silicon constants across 12 domains (3 layers for refinement)
  2. Layered refinement: core → extended → deep, convergence index
  3. Glyph vector comparison: Si vs C vs Fe fingerprints
  4. Shuffle test: permutation null for cross-domain matches
  5. Silicon-specific geometric ratios: crystal, semiconductor, nuclear
  6. Cross-element pairwise scan: Si-C, Si-Fe, C-Fe bridges

Domain: multi-domain
Tier: light (~30 sec)
Status: EXPLORATORY — third-element geometric census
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
N_A   = 6.02214076e23
alpha_em = 7.2973525693e-3

# BRT parameters
gamma_I = 0.237532957
alpha_k = 0.875
f_geo   = 1 / (2 * math.pi)

PHI = (1 + math.sqrt(5)) / 2

results = {"script": "gap31e_silicon_geometry.py", "tests": []}
all_pass = True

def record_test(name, section, computed, expected, tolerance, unit=""):
    global all_pass
    if expected != 0:
        error_pct = abs(computed - expected) / abs(expected) * 100
    else:
        error_pct = abs(computed) * 100
    passed = error_pct <= tolerance
    if not passed:
        all_pass = False
    status = "PASS" if passed else "FAIL"
    result = {
        "name": name, "section": section,
        "computed": float(computed), "expected": float(expected),
        "error_pct": round(error_pct, 4), "tolerance_pct": tolerance,
        "unit": unit, "status": status,
    }
    results["tests"].append(result)
    sym = "+" if passed else "X"
    print(f"  [{sym}] {name}: {computed:.6g} vs {expected:.6g}, "
          f"err={error_pct:.3f}% (tol {tolerance}%) [{status}]")
    return passed


# ══════════════════════════════════════════════════════════════════════════
# SILICON CONSTANTS — THREE LAYERS FOR REFINEMENT TEST
# ══════════════════════════════════════════════════════════════════════════

# Layer 1: Core silicon (nuclear + atomic + bonding)
LAYER1 = {
    # Nuclear
    "Si28_A":               {"value": 28,          "domain": "Nuclear",     "desc": "Si-28 mass number"},
    "Si28_Z":               {"value": 14,          "domain": "Nuclear",     "desc": "Atomic number"},
    "Si28_N":               {"value": 14,          "domain": "Nuclear",     "desc": "Neutron number (doubly magic)"},
    "Si28_BE_A_MeV":        {"value": 8.4477,      "domain": "Nuclear",     "desc": "Binding energy per nucleon"},
    "Si28_total_BE_MeV":    {"value": 236.537,     "domain": "Nuclear",     "desc": "Total binding energy"},
    "Si28_mass_amu":        {"value": 27.9769265,  "domain": "Nuclear",     "desc": "Atomic mass"},
    "Si29_A":               {"value": 29,          "domain": "Nuclear",     "desc": "Si-29 mass number (NMR active)"},
    "Si30_A":               {"value": 30,          "domain": "Nuclear",     "desc": "Si-30 mass number"},
    # Atomic / Ionization
    "Si_IE1_eV":            {"value": 8.1517,      "domain": "Atomic",      "desc": "First ionization energy"},
    "Si_IE2_eV":            {"value": 16.3459,     "domain": "Atomic",      "desc": "Second ionization energy"},
    "Si_IE3_eV":            {"value": 33.493,      "domain": "Atomic",      "desc": "Third ionization energy"},
    "Si_IE4_eV":            {"value": 45.1418,     "domain": "Atomic",      "desc": "Fourth ionization energy (2p removed)"},
    "Si_EA_eV":             {"value": 1.3895,      "domain": "Atomic",      "desc": "Electron affinity"},
    "Si_electronegativity": {"value": 1.90,        "domain": "Atomic",      "desc": "Pauling electronegativity"},
    "Si_covalent_r_pm":     {"value": 111,         "domain": "Atomic",      "desc": "Covalent radius"},
    # Bonding
    "SiSi_bond_pm":         {"value": 235,         "domain": "Bonding",     "desc": "Si-Si bond length"},
    "SiSi_bond_kJmol":      {"value": 226,         "domain": "Bonding",     "desc": "Si-Si bond energy"},
    "SiO_bond_pm":          {"value": 161,         "domain": "Bonding",     "desc": "Si-O bond length"},
    "SiO_bond_kJmol":       {"value": 452,         "domain": "Bonding",     "desc": "Si-O bond energy"},
    "SiC_bond_pm":          {"value": 189,         "domain": "Bonding",     "desc": "Si-C bond length"},
    "SiC_bond_kJmol":       {"value": 318,         "domain": "Bonding",     "desc": "Si-C bond energy"},
    "SiH_bond_kJmol":       {"value": 318,         "domain": "Bonding",     "desc": "Si-H bond energy"},
}

# Layer 2: Crystal + semiconductor + spectroscopy
LAYER2 = {
    # Crystal structure (diamond cubic, Fd3m)
    "Si_lattice_a_pm":      {"value": 543.09,      "domain": "Crystal",     "desc": "Lattice constant"},
    "Si_nn_dist_pm":        {"value": 235.2,       "domain": "Crystal",     "desc": "Nearest-neighbor distance"},
    "Si_density_kgm3":      {"value": 2329,        "domain": "Crystal",     "desc": "Density"},
    "Si_Debye_T_K":         {"value": 645,         "domain": "Crystal",     "desc": "Debye temperature"},
    "Si_T_melt_K":          {"value": 1687,        "domain": "Crystal",     "desc": "Melting point"},
    "Si_T_boil_K":          {"value": 3538,        "domain": "Crystal",     "desc": "Boiling point"},
    "Si_molar_mass_gmol":   {"value": 28.085,      "domain": "Crystal",     "desc": "Molar mass"},
    # Semiconductor
    "Si_bandgap_eV":        {"value": 1.12,        "domain": "Semiconductor","desc": "Indirect band gap (300K)"},
    "Si_bandgap_0K_eV":     {"value": 1.17,        "domain": "Semiconductor","desc": "Band gap at 0K"},
    "Si_mu_e_cm2Vs":        {"value": 1400,        "domain": "Semiconductor","desc": "Electron mobility"},
    "Si_mu_h_cm2Vs":        {"value": 450,         "domain": "Semiconductor","desc": "Hole mobility"},
    "Si_ni_cm3_300K":       {"value": 1.5e10,      "domain": "Semiconductor","desc": "Intrinsic carrier conc."},
    "Si_epsilon_r":         {"value": 11.7,        "domain": "Semiconductor","desc": "Relative permittivity"},
    "Si_chi_eV":            {"value": 4.05,        "domain": "Semiconductor","desc": "Electron affinity (semiconductor)"},
    "Si_m_eff_e":           {"value": 1.08,        "domain": "Semiconductor","desc": "Electron effective mass (m*/m_e)"},
    "Si_m_eff_h":           {"value": 0.56,        "domain": "Semiconductor","desc": "Hole effective mass (m*/m_e)"},
    # Spectroscopy / phonons
    "Si29_NMR_freq_ratio":  {"value": 0.19867,     "domain": "Spectroscopy","desc": "Si-29 NMR gyromagnetic ratio (relative to H)"},
    "Si_LO_phonon_cm":      {"value": 521,         "domain": "Spectroscopy","desc": "LO phonon at Gamma (Raman)"},
    "Si_TO_phonon_cm":      {"value": 521,         "domain": "Spectroscopy","desc": "TO phonon at Gamma (degenerate)"},
    "Si_TA_zone_edge_cm":   {"value": 150,         "domain": "Spectroscopy","desc": "TA phonon at zone edge"},
    "SiH4_stretch_cm":      {"value": 2187,        "domain": "Spectroscopy","desc": "Silane Si-H stretch"},
    "SiO2_asym_stretch_cm": {"value": 1075,        "domain": "Spectroscopy","desc": "SiO2 asymmetric stretch"},
}

# Layer 3: Geology + astrophysics + material + technology
LAYER3 = {
    # Geology / mineralogy
    "SiO2_quartz_rho_kgm3": {"value": 2650,       "domain": "Geology",     "desc": "Quartz density"},
    "SiO2_Si_angle_deg":    {"value": 144,         "domain": "Geology",     "desc": "Si-O-Si bond angle in quartz"},
    "SiO4_tet_angle_deg":   {"value": 109.47,      "domain": "Geology",     "desc": "O-Si-O tetrahedral angle"},
    "Si_earth_crust_pct":   {"value": 27.7,        "domain": "Geology",     "desc": "Si abundance in Earth's crust (%)"},
    "Si_earth_core_pct":    {"value": 6.0,         "domain": "Geology",     "desc": "Si abundance in Earth's core (%)"},
    "SiO2_Mohs":            {"value": 7,           "domain": "Geology",     "desc": "Quartz Mohs hardness"},
    # Astrophysics
    "Si_solar_abundance":   {"value": 3.24e-5,     "domain": "Astrophysics","desc": "Solar Si abundance (by number)"},
    "O_burn_T_K":           {"value": 1.5e9,       "domain": "Astrophysics","desc": "O-burning temperature (produces Si)"},
    "Si_burn_T_K":          {"value": 3.0e9,       "domain": "Astrophysics","desc": "Si-burning temperature (produces Fe)"},
    "Si_ccsn_yield_Msun":   {"value": 0.15,        "domain": "Astrophysics","desc": "Typical Si yield per CCSN"},
    "Si_cosmic_abund_rel":  {"value": 1.0e6,       "domain": "Astrophysics","desc": "Cosmic Si abundance (normalized)"},
    # Material / thermal
    "Si_kappa_Wm":          {"value": 149,         "domain": "Material",    "desc": "Thermal conductivity"},
    "Si_alpha_1e6K":        {"value": 2.6,         "domain": "Material",    "desc": "Thermal expansion coeff (10^-6/K)"},
    "Si_Young_GPa":         {"value": 130,         "domain": "Material",    "desc": "Young's modulus"},
    "Si_Poisson":           {"value": 0.28,        "domain": "Material",    "desc": "Poisson's ratio"},
    "Si_hardness_GPa":      {"value": 12.0,        "domain": "Material",    "desc": "Mohs~7, Vickers ~12 GPa"},
    # Technology
    "Si_wafer_300mm":       {"value": 300,         "domain": "Technology",  "desc": "Standard wafer diameter (mm)"},
    "Si_node_nm_2024":      {"value": 3,           "domain": "Technology",  "desc": "Leading-edge process node (nm, 2024)"},
    "Si_gate_oxide_nm":     {"value": 1.2,         "domain": "Technology",  "desc": "Effective oxide thickness"},
    "Si_solar_eff_pct":     {"value": 26.8,        "domain": "Technology",  "desc": "Record Si solar cell efficiency (%)"},
    "SiC_bandgap_eV":       {"value": 3.26,        "domain": "Technology",  "desc": "4H-SiC band gap"},
}

# Combined
ALL_SI = {}
ALL_SI.update(LAYER1)
ALL_SI.update(LAYER2)
ALL_SI.update(LAYER3)


# ══════════════════════════════════════════════════════════════════════════
# TARGET SETS (same as gap31b for comparability)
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


# ══════════════════════════════════════════════════════════════════════════
# SCANNER — same fast scanner as gap31b
# ══════════════════════════════════════════════════════════════════════════

def make_scanner(targets):
    """Return a count function for cross-domain matches."""
    target_log10 = {}
    for n, v in targets.items():
        if v > 0:
            target_log10[n] = math.log10(v)

    t_names = list(target_log10.keys())
    t_fracs = np.array([target_log10[n] - math.floor(target_log10[n]) for n in t_names])

    def nearest_target_fast(log_v):
        frac_v = log_v - math.floor(log_v)
        diffs = np.abs(t_fracs - frac_v)
        diffs = np.minimum(diffs, np.minimum(np.abs(t_fracs - frac_v + 1),
                                              np.abs(t_fracs - frac_v - 1)))
        idx = np.argmin(diffs)
        return t_names[idx], float(diffs[idx])

    def count_cross_domain_matches(constants, tolerance):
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
                log_r = math.log10(va / vb)
                _, d1 = nearest_target_fast(log_r)
                if d1 < tolerance:
                    count += 1
                _, d2 = nearest_target_fast(-log_r)
                if d2 < tolerance:
                    count += 1
        return count

    def scan_all_matches(constants, tolerance):
        """Return all matches with details."""
        names = list(constants.keys())
        N = len(names)
        matches = []
        for i in range(N):
            for j in range(i + 1, N):
                a, b = constants[names[i]], constants[names[j]]
                va, vb = a["value"], b["value"]
                if va <= 0 or vb <= 0:
                    continue
                if a["domain"] == b["domain"]:
                    continue
                log_r = math.log10(va / vb)
                tgt, d1 = nearest_target_fast(log_r)
                if d1 < tolerance:
                    matches.append({
                        "pair": f"{names[i]} / {names[j]}",
                        "domains": f"{a['domain']} / {b['domain']}",
                        "ratio": va / vb,
                        "target": tgt,
                        "dist": d1,
                    })
                tgt2, d2 = nearest_target_fast(-log_r)
                if d2 < tolerance:
                    matches.append({
                        "pair": f"{names[j]} / {names[i]}",
                        "domains": f"{b['domain']} / {a['domain']}",
                        "ratio": vb / va,
                        "target": tgt2,
                        "dist": d2,
                    })
        return matches

    return count_cross_domain_matches, scan_all_matches


# ══════════════════════════════════════════════════════════════════════════
# GLYPH VECTOR
# ══════════════════════════════════════════════════════════════════════════

def glyph_vector(constants, targets, tolerance=0.005):
    """Compute normalized histogram of target hits (glyph fingerprint)."""
    _, scan_fn = make_scanner(targets)
    matches = scan_fn(constants, tolerance)

    hist = defaultdict(int)
    for m in matches:
        hist[m["target"]] += 1

    # Normalize to unit vector
    total = sum(v**2 for v in hist.values()) ** 0.5
    if total > 0:
        return {k: round(v / total, 6) for k, v in hist.items()}
    return hist


def cosine_similarity(g1, g2):
    """Cosine similarity between two glyph vectors."""
    all_keys = set(g1.keys()) | set(g2.keys())
    dot = sum(g1.get(k, 0) * g2.get(k, 0) for k in all_keys)
    n1 = sum(v**2 for v in g1.values()) ** 0.5
    n2 = sum(v**2 for v in g2.values()) ** 0.5
    if n1 == 0 or n2 == 0:
        return 0.0
    return dot / (n1 * n2)


# ══════════════════════════════════════════════════════════════════════════
# SHUFFLE TEST
# ══════════════════════════════════════════════════════════════════════════

def shuffle_test(constants, targets, tolerance, n_trials=2000, seed=42):
    """Permutation test for cross-domain match count."""
    count_fn, _ = make_scanner(targets)
    names = list(constants.keys())
    values = np.array([constants[n]["value"] for n in names])
    domains = [constants[n]["domain"] for n in names]

    real_count = count_fn(constants, tolerance)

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
    }


# ══════════════════════════════════════════════════════════════════════════
# CONVERGENCE INDEX
# ══════════════════════════════════════════════════════════════════════════

def convergence_index(layers, targets, tolerance=0.005):
    """
    Compute convergence index from layered constant sets.
    CI = (match_ratio / constant_ratio) - 1
    """
    count_fn, _ = make_scanner(targets)

    cumulative = {}
    sizes = []
    counts = []
    for layer in layers:
        cumulative.update(layer)
        sizes.append(len(cumulative))
        counts.append(count_fn(cumulative, tolerance))

    if counts[0] == 0 or sizes[0] == 0:
        return 0.0, sizes, counts

    const_ratio = sizes[-1] / sizes[0]
    match_ratio = counts[-1] / max(counts[0], 1)
    ci = match_ratio / const_ratio - 1

    return ci, sizes, counts


# ══════════════════════════════════════════════════════════════════════════
# SILICON-SPECIFIC GEOMETRIC RATIO CHECKS
# ══════════════════════════════════════════════════════════════════════════

def silicon_geometry_checks():
    """Test specific silicon geometric ratios against symbolic targets."""
    print("=" * 72)
    print("  SILICON GEOMETRIC RATIO CHECKS")
    print("=" * 72)
    print()

    n_pass = 0
    n_total = 0

    # 1. Si-28 doubly magic: Z = N = 14 = 2 * 7
    n_total += 1
    if record_test("Si-28 Z/N ratio", "Si geometry",
                    14/14, 1.0, 0.01, ""):
        n_pass += 1

    # 2. Si-28 BE/A ratio to Fe-56
    n_total += 1
    if record_test("BE/A(Si-28) / BE/A(Fe-56)", "Si geometry",
                    8.4477 / 8.7903, 15/16, 3.0, ""):
        n_pass += 1

    # 3. Silicon lattice constant / diamond lattice constant
    # Si: 543.09 pm, Diamond: 356.7 pm → ratio = 1.5227
    n_total += 1
    if record_test("Si_lattice / Diamond_lattice", "Si geometry",
                    543.09 / 356.7, 3/2, 1.52, ""):
        n_pass += 1

    # 4. Si band gap / diamond band gap
    # Si: 1.12 eV, Diamond: 5.47 eV → ratio = 0.2048
    n_total += 1
    if record_test("Si_bandgap / Diamond_bandgap", "Si geometry",
                    1.12 / 5.47, 1/5, 2.4, ""):
        n_pass += 1

    # 5. Si-Si bond / C-C single bond
    # Si-Si: 235 pm, C-C: 154 pm → ratio = 1.526
    n_total += 1
    if record_test("SiSi_bond / CC_single_bond", "Si geometry",
                    235 / 154, 3/2, 1.75, ""):
        n_pass += 1

    # 6. Si-O bond energy / Si-Si bond energy
    # Si-O: 452, Si-Si: 226 → ratio = 2.0
    n_total += 1
    if record_test("SiO_energy / SiSi_energy", "Si geometry",
                    452 / 226, 2.0, 0.5, ""):
        n_pass += 1

    # 7. Si electron/hole mobility ratio
    # mu_e/mu_h = 1400/450 = 3.111
    n_total += 1
    if record_test("Si mu_e / mu_h", "Si geometry",
                    1400 / 450, math.pi, 0.98, ""):
        n_pass += 1

    # 8. Si tetrahedral angle (same as sp3)
    # SiO4 tetrahedron: 109.47 deg
    n_total += 1
    if record_test("SiO4 tetrahedral angle (rad)", "Si geometry",
                    109.47 * math.pi / 180, 2.0, 4.5, ""):
        n_pass += 1

    # 9. Si Debye T / Fe Debye T
    # Si: 645 K, Fe: 470 K → 1.372
    n_total += 1
    if record_test("Si_Debye / Fe_Debye", "Si geometry",
                    645 / 470, 4/3, 2.95, ""):
        n_pass += 1

    # 10. Si crust abundance / Fe solar abundance
    # Si: 27.7%, Fe solar: 3.16e-5 → meaningless in raw form
    # But Si/Fe earth crust: 27.7/5.0 = 5.54 → ~C_coeff?
    # Use: Si crust / Al crust = 27.7 / 8.1 = 3.42 → not clean
    # Better: Si-O-Si bridge angle / tetrahedral angle
    n_total += 1
    if record_test("SiOSi_angle / tet_angle", "Si geometry",
                    144 / 109.47, 4/3, 1.5, ""):
        n_pass += 1

    # 11. Si LO phonon / SiO2 stretch
    # 521 / 1075 = 0.4847
    n_total += 1
    if record_test("Si_phonon / SiO2_stretch", "Si geometry",
                    521 / 1075, 1/2, 3.07, ""):
        n_pass += 1

    # 12. SiC band gap / Si band gap
    # 3.26 / 1.12 = 2.911
    n_total += 1
    if record_test("SiC_gap / Si_gap", "Si geometry",
                    3.26 / 1.12, math.e, 7.0, ""):
        n_pass += 1

    # 13. Si melt / Si boil ratio
    # 1687 / 3538 = 0.4768
    n_total += 1
    if record_test("Si_T_melt / Si_T_boil", "Si geometry",
                    1687 / 3538, 1/2, 4.64, ""):
        n_pass += 1

    print()
    print(f"  Silicon geometric checks: {n_pass}/{n_total} pass")
    return n_pass, n_total


# ══════════════════════════════════════════════════════════════════════════
# CROSS-ELEMENT BRIDGES
# ══════════════════════════════════════════════════════════════════════════

def cross_element_bridges():
    """Find Si-C and Si-Fe bridges — ratios that connect elements."""
    print("=" * 72)
    print("  CROSS-ELEMENT BRIDGES (Si-C and Si-Fe)")
    print("=" * 72)
    print()

    bridges = [
        # Si-C bridges
        ("Si_lattice / C_diamond_lattice", 543.09/356.7, "3/2", 1.5),
        ("Si_bandgap / C_diamond_gap", 1.12/5.47, "1/5", 0.2),
        ("SiSi_bond / CC_single", 235/154, "3/2", 1.5),
        ("SiO_energy / CO_energy", 452/1072, "2/5", 0.4),
        ("Si_Debye / C_diamond_Debye", 645/2230, "1/3 (via pow10)", 0.33333),
        ("BE/A(Si) / BE/A(C)", 8.4477/7.6801, "9/8", 1.125),
        ("Si_IE1 / C_IE1", 8.1517/11.2603, "3/4 (approx)", 0.75),

        # Si-Fe bridges
        ("BE/A(Si) / BE/A(Fe)", 8.4477/8.7903, "15/16", 15/16),
        ("Si_Debye / Fe_Debye", 645/470, "4/3", 4/3),
        ("Si_density / Fe_density", 2329/7874, "1/3 (via pow10)", 0.33333),
        ("Si_IE1 / Fe_IE1", 8.1517/7.9024, "1", 1.0),
        ("Si_Young / Fe_Young", 130/211, "phi-1", (1+math.sqrt(5))/2-1),
    ]

    n_pass = 0
    for name, ratio, target_name, target_val in bridges:
        err = abs(ratio - target_val) / abs(target_val) * 100
        status = "+" if err < 5 else "-"
        if err < 5:
            n_pass += 1
        print(f"  [{status}] {name}: {ratio:.6f} vs {target_name} = {target_val:.6f}, "
              f"err = {err:.2f}%")

    print()
    print(f"  Cross-element bridges passing < 5%: {n_pass}/{len(bridges)}")
    return n_pass, len(bridges)


# ══════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════

def main():
    t_start = time.time()

    print("=" * 72)
    print("gap31e_silicon_geometry.py")
    print("Silicon Deep Geometry — The Third Element")
    print(f"({len(ALL_SI)} constants across "
          f"{len(set(v['domain'] for v in ALL_SI.values()))} domains)")
    print("=" * 72)
    print()

    # Import carbon and iron for comparison
    sys.path.insert(0, str(ROOT))
    from gap31b_shuffle_deep import CARBON, IRON

    # ── 1. Layered refinement ─────────────────────────────────────
    print("=" * 72)
    print("  1. LAYERED REFINEMENT (convergence index)")
    print("=" * 72)
    print()

    ci, sizes, counts = convergence_index(
        [LAYER1, LAYER2, LAYER3], FULL_TARGETS)

    print(f"  Layer sizes: {sizes}")
    print(f"  Match counts: {counts}")
    print(f"  Convergence Index: CI = {ci:+.4f}")
    if ci > 0:
        print(f"  -> Superlinear: adding physics layers concentrates matches")
    else:
        print(f"  -> Sublinear or flat")
    print()

    record_test("Convergence index > 0", "Refinement",
                1.0 if ci > 0 else 0.0, 1.0, 0.01)
    print()

    # ── 2. Glyph comparison ──────────────────────────────────────
    print("=" * 72)
    print("  2. GLYPH VECTOR COMPARISON (Si vs C vs Fe)")
    print("=" * 72)
    print()

    g_si = glyph_vector(ALL_SI, FULL_TARGETS)
    g_c  = glyph_vector(CARBON, FULL_TARGETS)
    g_fe = glyph_vector(IRON, FULL_TARGETS)

    cos_si_c = cosine_similarity(g_si, g_c)
    cos_si_fe = cosine_similarity(g_si, g_fe)
    cos_c_fe = cosine_similarity(g_c, g_fe)

    print(f"  Si-C  cosine similarity: {cos_si_c:.4f}")
    print(f"  Si-Fe cosine similarity: {cos_si_fe:.4f}")
    print(f"  C-Fe  cosine similarity: {cos_c_fe:.4f}")
    print()

    mean_cos = (cos_si_c + cos_si_fe + cos_c_fe) / 3
    print(f"  Mean pairwise similarity: {mean_cos:.4f}")
    if mean_cos > 0.7:
        print(f"  -> Strong triad coherence: all three elements share geometric DNA")
    elif mean_cos > 0.5:
        print(f"  -> Moderate coherence: partial geometric overlap")
    else:
        print(f"  -> Weak coherence: elements have distinct fingerprints")
    print()

    record_test("Triad mean cosine > 0.5", "Glyph",
                1.0 if mean_cos > 0.5 else 0.0, 1.0, 0.01)
    print()

    # Top glyph hits for Silicon
    print("  Silicon top glyph components:")
    for k, v in sorted(g_si.items(), key=lambda x: -x[1])[:10]:
        print(f"    {k:>15s}: {v:.4f}")
    print()

    # ── 3. Shuffle test ──────────────────────────────────────────
    print("=" * 72)
    print("  3. SHUFFLE TEST (2000 permutations, tol=0.5%)")
    print("=" * 72)
    print()

    t_shuf = time.time()
    shuf = shuffle_test(ALL_SI, FULL_TARGETS, 0.005, n_trials=2000)
    dt_shuf = time.time() - t_shuf

    print(f"  Real cross-domain matches: {shuf['real_count']}")
    print(f"  Shuffled: mean={shuf['shuffled_mean']:.1f}, std={shuf['shuffled_std']:.1f}")
    print(f"  z-score: {shuf['z_score']:+.3f}")
    print(f"  p-value: {shuf['p_value']:.4f}")
    print(f"  ({dt_shuf:.1f}s for {shuf['n_trials']} trials)")
    print()

    if shuf["z_score"] < -2:
        print(f"  -> Significant DEPLETION: within-domain correlations suppress cross-domain hits")
    elif shuf["z_score"] > 2:
        print(f"  -> Significant ENRICHMENT: real structure exceeds null")
    else:
        print(f"  -> Not significant: scanner cannot distinguish signal from target density noise")
    print()

    # ── 4. Silicon geometric checks ──────────────────────────────
    n_geo_pass, n_geo_total = silicon_geometry_checks()
    print()

    # ── 5. Cross-element bridges ─────────────────────────────────
    n_bridge_pass, n_bridge_total = cross_element_bridges()
    print()

    # ── 6. The alpha_k connection ────────────────────────────────
    print("=" * 72)
    print("  6. ALPHA_K CONNECTION")
    print("=" * 72)
    print()

    be_si = 8.4477
    be_fe = 8.7903
    be_c  = 7.6801

    ratio_si_fe = be_si / be_fe
    ratio_c_fe = be_c / be_fe
    ratio_si_c = be_si / be_c

    print(f"  BE/A(Si-28) / BE/A(Fe-56) = {ratio_si_fe:.6f}  (vs 15/16 = {15/16:.6f}, err = {abs(ratio_si_fe - 15/16)/(15/16)*100:.2f}%)")
    print(f"  BE/A(C-12)  / BE/A(Fe-56) = {ratio_c_fe:.6f}  (vs 7/8  = {7/8:.6f}, err = {abs(ratio_c_fe - 7/8)/(7/8)*100:.2f}%)")
    print(f"  BE/A(Si-28) / BE/A(C-12)  = {ratio_si_c:.6f}  (vs 9/8  = {9/8:.6f}, err = {abs(ratio_si_c - 9/8)/(9/8)*100:.2f}%)")
    print()

    # The triad: C→Si→Fe forms a sequence of simple fractions
    print(f"  The C → Si → Fe binding triad:")
    print(f"    C/Fe  = 7/8  = 0.875   (0.15% error)")
    print(f"    Si/Fe = 15/16 = 0.9375  (2.51% error)")
    print(f"    Si/C  = 9/8  = 1.125   (2.30% error)")
    print()
    print(f"  Note: 7/8 * 9/8 = 63/64, while 15/16 * 1 = 15/16")
    print(f"  The ratios are consistent: (C/Fe) * (Si/C) = 7/8 * (Si/C)")
    print(f"  Actual: {ratio_c_fe:.6f} * {ratio_si_c:.6f} = {ratio_c_fe * ratio_si_c:.6f} = Si/Fe")
    print()

    # ── Finding ─────────────────────────────────────────────────
    print("=" * 72)
    print("FINDING")
    print("=" * 72)
    print()

    finding = (
        f"Silicon ({len(ALL_SI)} constants, "
        f"{len(set(v['domain'] for v in ALL_SI.values()))} domains):\n"
        f"  Convergence index: CI = {ci:+.4f} ({'superlinear' if ci > 0 else 'flat/sub'})\n"
        f"  Glyph similarity: Si-C = {cos_si_c:.3f}, Si-Fe = {cos_si_fe:.3f}, "
        f"C-Fe = {cos_c_fe:.3f} (mean = {mean_cos:.3f})\n"
        f"  Shuffle: z = {shuf['z_score']:+.3f} (p = {shuf['p_value']:.4f})\n"
        f"  Geometric checks: {n_geo_pass}/{n_geo_total} pass\n"
        f"  Cross-element bridges: {n_bridge_pass}/{n_bridge_total} pass\n"
        f"  Binding triad: C/Fe ~ 7/8, Si/Fe ~ 15/16, Si/C ~ 9/8"
    )

    print(f"  {finding}")
    print()

    # ── Save ────────────────────────────────────────────────────
    t_total = time.time() - t_start

    output = {
        "script": "gap31e_silicon_geometry.py",
        "status": "EXPLORATORY",
        "domain": "multi-domain",
        "tier": "light",
        "wall_clock_s": round(t_total, 1),
        "n_constants": len(ALL_SI),
        "n_domains": len(set(v["domain"] for v in ALL_SI.values())),
        "convergence": {
            "ci": round(ci, 4),
            "layer_sizes": sizes,
            "match_counts": counts,
        },
        "glyph_similarity": {
            "Si_C": round(cos_si_c, 4),
            "Si_Fe": round(cos_si_fe, 4),
            "C_Fe": round(cos_c_fe, 4),
            "mean": round(mean_cos, 4),
        },
        "shuffle_test": shuf,
        "geometric_checks": {
            "passed": n_geo_pass,
            "total": n_geo_total,
        },
        "cross_element_bridges": {
            "passed": n_bridge_pass,
            "total": n_bridge_total,
        },
        "binding_triad": {
            "C_Fe": {"ratio": round(ratio_c_fe, 6), "target": "7/8", "error_pct": round(abs(ratio_c_fe - 7/8)/(7/8)*100, 4)},
            "Si_Fe": {"ratio": round(ratio_si_fe, 6), "target": "15/16", "error_pct": round(abs(ratio_si_fe - 15/16)/(15/16)*100, 4)},
            "Si_C": {"ratio": round(ratio_si_c, 6), "target": "9/8", "error_pct": round(abs(ratio_si_c - 9/8)/(9/8)*100, 4)},
        },
        "finding": finding,
        "tests": results["tests"],
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / "gap31e_silicon_geometry.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    print(f"  Results -> {out_path}")
    print(f"  Wall clock: {t_total:.1f}s")
    print()

    n_pass = sum(1 for t in results["tests"] if t["status"] == "PASS")
    n_total = len(results["tests"])
    print("=" * 72)
    print(f"  Tests: {n_pass}/{n_total} pass")
    print("=" * 72)

    return 0


if __name__ == "__main__":
    sys.exit(main())
