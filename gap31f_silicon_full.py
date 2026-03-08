#!/usr/bin/env python3
"""
Gap 31f: Silicon Full Pipeline — Robustness, Topology, Visualizations

Comprehensive silicon analysis mirroring the carbon workflow with all
robustness checks requested:
  1. Expanded constants (~75 across 12 domains, 3 layers)
  2. Glyph embeddings → embeddings/silicon.npy + meta.csv
  3. Anchor definitions → anchors/silicon_geo.json + .npy
  4. Multi-tolerance shuffle (0.5%, 0.25%, 0.1%)
  5. Rotation null for anchors (10k rotations)
  6. Mass-controlled permutation for binding ratios
  7. Convergence bootstrap (1000 resamples) + LODO
  8. Alpha_k pairwise enrichment with process-stratified nulls
  9. Persistence diagrams (H0-H2) + bottleneck distances
  10. Visualizations: triad heatmap, binding staircase, network graph,
      rotation null histograms, convergence plot

Domain: multi-domain
Tier: moderate (~3-5 min)
Status: EXPLORATORY — full robustness pipeline
"""

import json
import math
import sys
import time
import csv
import numpy as np
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"
EMBED_DIR = ROOT / "embeddings"
ANCHOR_DIR = ROOT / "anchors"
RUNS_DIR = ROOT / "runs"

for d in [RESULTS_DIR, EMBED_DIR, ANCHOR_DIR, RUNS_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# ── Fundamental constants ─────────────────────────────────────────────
k_B   = 1.380649e-23
hbar  = 1.054571817e-34
c_light = 2.99792458e8
e_ch  = 1.602176634e-19
m_e   = 9.1093837015e-31
m_p   = 1.67262192369e-27
N_A   = 6.02214076e23
alpha_em = 7.2973525693e-3

gamma_I = 0.237532957
alpha_k = 0.875
f_geo   = 1 / (2 * math.pi)
PHI = (1 + math.sqrt(5)) / 2

TIMESTAMP = time.strftime("%Y%m%dT%H%M%S")

# ══════════════════════════════════════════════════════════════════════════
# SILICON CONSTANTS — EXPANDED (~75 across 12 domains)
# ══════════════════════════════════════════════════════════════════════════

LAYER1 = {
    # Nuclear (isotopes + binding)
    "Si28_A":               {"value": 28,          "domain": "Nuclear",     "desc": "Si-28 mass number"},
    "Si28_Z":               {"value": 14,          "domain": "Nuclear",     "desc": "Atomic number"},
    "Si28_N":               {"value": 14,          "domain": "Nuclear",     "desc": "Neutron number"},
    "Si28_BE_A_MeV":        {"value": 8.4477,      "domain": "Nuclear",     "desc": "BE/A (AME2020)"},
    "Si28_total_BE_MeV":    {"value": 236.537,     "domain": "Nuclear",     "desc": "Total binding energy"},
    "Si28_mass_amu":        {"value": 27.9769265,  "domain": "Nuclear",     "desc": "Atomic mass (AME2020)"},
    "Si29_A":               {"value": 29,          "domain": "Nuclear",     "desc": "Si-29 (NMR active, I=1/2)"},
    "Si30_A":               {"value": 30,          "domain": "Nuclear",     "desc": "Si-30 mass number"},
    "Si29_BE_A_MeV":        {"value": 8.4485,      "domain": "Nuclear",     "desc": "Si-29 BE/A"},
    "Si30_BE_A_MeV":        {"value": 8.5207,      "domain": "Nuclear",     "desc": "Si-30 BE/A"},
    # Atomic / Ionization
    "Si_IE1_eV":            {"value": 8.1517,      "domain": "Atomic",      "desc": "1st ionization energy"},
    "Si_IE2_eV":            {"value": 16.3459,     "domain": "Atomic",      "desc": "2nd ionization energy"},
    "Si_IE3_eV":            {"value": 33.493,      "domain": "Atomic",      "desc": "3rd ionization energy"},
    "Si_IE4_eV":            {"value": 45.1418,     "domain": "Atomic",      "desc": "4th ionization energy"},
    "Si_EA_eV":             {"value": 1.3895,      "domain": "Atomic",      "desc": "Electron affinity"},
    "Si_electronegativity": {"value": 1.90,        "domain": "Atomic",      "desc": "Pauling electronegativity"},
    "Si_covalent_r_pm":     {"value": 111,         "domain": "Atomic",      "desc": "Covalent radius"},
    "Si_vdW_r_pm":          {"value": 210,         "domain": "Atomic",      "desc": "van der Waals radius"},
    # Bonding
    "SiSi_bond_pm":         {"value": 235,         "domain": "Bonding",     "desc": "Si-Si bond length"},
    "SiSi_bond_kJmol":      {"value": 226,         "domain": "Bonding",     "desc": "Si-Si bond energy"},
    "SiO_bond_pm":          {"value": 161,         "domain": "Bonding",     "desc": "Si-O bond length"},
    "SiO_bond_kJmol":       {"value": 452,         "domain": "Bonding",     "desc": "Si-O bond energy"},
    "SiC_bond_pm":          {"value": 189,         "domain": "Bonding",     "desc": "Si-C bond length"},
    "SiC_bond_kJmol":       {"value": 318,         "domain": "Bonding",     "desc": "Si-C bond energy"},
    "SiH_bond_kJmol":       {"value": 318,         "domain": "Bonding",     "desc": "Si-H bond energy"},
    "SiN_bond_kJmol":       {"value": 355,         "domain": "Bonding",     "desc": "Si-N bond energy"},
    "SiF_bond_kJmol":       {"value": 565,         "domain": "Bonding",     "desc": "Si-F bond energy"},
}

LAYER2 = {
    # Crystal structure (diamond cubic, Fd3m)
    "Si_lattice_a_pm":      {"value": 543.09,      "domain": "Crystal",     "desc": "Lattice constant"},
    "Si_nn_dist_pm":        {"value": 235.2,       "domain": "Crystal",     "desc": "Nearest-neighbor distance"},
    "Si_density_kgm3":      {"value": 2329,        "domain": "Crystal",     "desc": "Density"},
    "Si_Debye_T_K":         {"value": 645,         "domain": "Crystal",     "desc": "Debye temperature"},
    "Si_T_melt_K":          {"value": 1687,        "domain": "Crystal",     "desc": "Melting point"},
    "Si_T_boil_K":          {"value": 3538,        "domain": "Crystal",     "desc": "Boiling point"},
    "Si_molar_mass_gmol":   {"value": 28.085,      "domain": "Crystal",     "desc": "Molar mass"},
    "Si_coord_number":      {"value": 4,           "domain": "Crystal",     "desc": "Coordination number (diamond cubic)"},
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
    "Si_E_direct_eV":       {"value": 3.4,         "domain": "Semiconductor","desc": "Direct band gap at Gamma"},
    # Spectroscopy / phonons
    "Si29_NMR_freq_ratio":  {"value": 0.19867,     "domain": "Spectroscopy","desc": "Si-29 NMR gyromagnetic ratio"},
    "Si_LO_phonon_cm":      {"value": 521,         "domain": "Spectroscopy","desc": "LO phonon at Gamma (Raman)"},
    "Si_TA_zone_edge_cm":   {"value": 150,         "domain": "Spectroscopy","desc": "TA phonon at zone edge"},
    "SiH4_stretch_cm":      {"value": 2187,        "domain": "Spectroscopy","desc": "Silane Si-H stretch"},
    "SiO2_asym_stretch_cm": {"value": 1075,        "domain": "Spectroscopy","desc": "SiO2 asymmetric stretch"},
    "Si29_NMR_shift_ppm":   {"value": -81.0,       "domain": "Spectroscopy","desc": "Si-29 chemical shift in SiO2"},
}

LAYER3 = {
    # Geology / mineralogy
    "SiO2_quartz_rho_kgm3": {"value": 2650,       "domain": "Geology",     "desc": "Quartz density"},
    "SiO2_Si_angle_deg":    {"value": 144,         "domain": "Geology",     "desc": "Si-O-Si bond angle in quartz"},
    "SiO4_tet_angle_deg":   {"value": 109.47,      "domain": "Geology",     "desc": "O-Si-O tetrahedral angle"},
    "Si_earth_crust_pct":   {"value": 27.7,        "domain": "Geology",     "desc": "Si abundance in Earth's crust (%)"},
    "Si_earth_core_pct":    {"value": 6.0,         "domain": "Geology",     "desc": "Si abundance in Earth's core (%)"},
    "SiO2_Mohs":            {"value": 7,           "domain": "Geology",     "desc": "Quartz Mohs hardness"},
    "olivine_SiO4_deg":     {"value": 109.47,      "domain": "Geology",     "desc": "SiO4 angle in olivine"},
    # Astrophysics
    "Si_solar_abundance":   {"value": 3.24e-5,     "domain": "Astrophysics","desc": "Solar Si abundance (by number)"},
    "O_burn_T_K":           {"value": 1.5e9,       "domain": "Astrophysics","desc": "O-burning temperature"},
    "Si_burn_T_K":          {"value": 3.0e9,       "domain": "Astrophysics","desc": "Si-burning temperature"},
    "Si_ccsn_yield_Msun":   {"value": 0.15,        "domain": "Astrophysics","desc": "Typical Si yield per CCSN"},
    "Si_cosmic_abund_rel":  {"value": 1.0e6,       "domain": "Astrophysics","desc": "Cosmic Si abundance (normalized)"},
    # Material / thermal
    "Si_kappa_Wm":          {"value": 149,         "domain": "Material",    "desc": "Thermal conductivity"},
    "Si_alpha_1e6K":        {"value": 2.6,         "domain": "Material",    "desc": "Thermal expansion coeff (10^-6/K)"},
    "Si_Young_GPa":         {"value": 130,         "domain": "Material",    "desc": "Young's modulus"},
    "Si_Poisson":           {"value": 0.28,        "domain": "Material",    "desc": "Poisson's ratio"},
    "Si_hardness_GPa":      {"value": 12.0,        "domain": "Material",    "desc": "Mohs~7, Vickers ~12 GPa"},
    "Si_specific_heat_Jkg": {"value": 710,         "domain": "Material",    "desc": "Specific heat capacity"},
    # Compounds / allotropes
    "SiC_4H_bandgap_eV":    {"value": 3.26,        "domain": "Compound",    "desc": "4H-SiC band gap"},
    "SiC_lattice_a_pm":     {"value": 308.1,       "domain": "Compound",    "desc": "3C-SiC lattice constant"},
    "SiO2_bandgap_eV":      {"value": 8.9,         "domain": "Compound",    "desc": "SiO2 band gap"},
    "Si3N4_bandgap_eV":     {"value": 5.3,         "domain": "Compound",    "desc": "Si3N4 band gap"},
    "silicene_gap_meV":     {"value": 1.55,        "domain": "Compound",    "desc": "Silicene SO gap (predicted)"},
}

ALL_SI = {}
ALL_SI.update(LAYER1)
ALL_SI.update(LAYER2)
ALL_SI.update(LAYER3)


# ══════════════════════════════════════════════════════════════════════════
# TARGETS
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
    "gamma_I": gamma_I, "alpha_k": 0.875, "f_geo_1/(2pi)": f_geo,
}


# ══════════════════════════════════════════════════════════════════════════
# SCANNER
# ══════════════════════════════════════════════════════════════════════════

def make_scanner(targets):
    """Return (count_fn, scan_fn) for cross-domain ratio matching."""
    target_log10 = {n: math.log10(v) for n, v in targets.items() if v > 0}
    t_names = list(target_log10.keys())
    t_fracs = np.array([target_log10[n] - math.floor(target_log10[n]) for n in t_names])

    def nearest_target(log_v):
        frac_v = log_v - math.floor(log_v)
        diffs = np.abs(t_fracs - frac_v)
        diffs = np.minimum(diffs, np.minimum(np.abs(t_fracs - frac_v + 1),
                                              np.abs(t_fracs - frac_v - 1)))
        idx = np.argmin(diffs)
        return t_names[idx], float(diffs[idx])

    def count_fn(constants, tolerance):
        names = list(constants.keys())
        N = len(names)
        count = 0
        for i in range(N):
            for j in range(i + 1, N):
                a, b = constants[names[i]], constants[names[j]]
                va, vb = a["value"], b["value"]
                if va <= 0 or vb <= 0 or a["domain"] == b["domain"]:
                    continue
                log_r = math.log10(va / vb)
                _, d1 = nearest_target(log_r)
                if d1 < tolerance:
                    count += 1
                _, d2 = nearest_target(-log_r)
                if d2 < tolerance:
                    count += 1
        return count

    def scan_fn(constants, tolerance):
        names = list(constants.keys())
        N = len(names)
        matches = []
        for i in range(N):
            for j in range(i + 1, N):
                a, b = constants[names[i]], constants[names[j]]
                va, vb = a["value"], b["value"]
                if va <= 0 or vb <= 0 or a["domain"] == b["domain"]:
                    continue
                log_r = math.log10(va / vb)
                tgt, d1 = nearest_target(log_r)
                if d1 < tolerance:
                    matches.append({"pair": f"{names[i]}/{names[j]}",
                                    "domains": f"{a['domain']}/{b['domain']}",
                                    "ratio": va/vb, "target": tgt, "dist": d1})
                tgt2, d2 = nearest_target(-log_r)
                if d2 < tolerance:
                    matches.append({"pair": f"{names[j]}/{names[i]}",
                                    "domains": f"{b['domain']}/{a['domain']}",
                                    "ratio": vb/va, "target": tgt2, "dist": d2})
        return matches

    return count_fn, scan_fn


# ══════════════════════════════════════════════════════════════════════════
# GLYPH VECTOR + COSINE
# ══════════════════════════════════════════════════════════════════════════

def glyph_vector(constants, targets, tolerance=0.005):
    _, scan_fn = make_scanner(targets)
    matches = scan_fn(constants, tolerance)
    hist = defaultdict(int)
    for m in matches:
        hist[m["target"]] += 1
    total = sum(v**2 for v in hist.values()) ** 0.5
    if total > 0:
        return {k: v / total for k, v in hist.items()}
    return dict(hist)

def cosine_sim(g1, g2):
    keys = set(g1) | set(g2)
    dot = sum(g1.get(k, 0) * g2.get(k, 0) for k in keys)
    n1 = sum(v**2 for v in g1.values()) ** 0.5
    n2 = sum(v**2 for v in g2.values()) ** 0.5
    return dot / (n1 * n2) if n1 > 0 and n2 > 0 else 0.0

def glyph_to_array(glyph, all_keys):
    """Convert glyph dict to numpy array with consistent key ordering."""
    return np.array([glyph.get(k, 0.0) for k in all_keys])


# ══════════════════════════════════════════════════════════════════════════
# SHUFFLE TEST
# ══════════════════════════════════════════════════════════════════════════

def shuffle_test(constants, targets, tolerance, n_trials=2000, seed=42):
    count_fn, _ = make_scanner(targets)
    names = list(constants.keys())
    values = np.array([constants[n]["value"] for n in names])
    domains = [constants[n]["domain"] for n in names]
    real_count = count_fn(constants, tolerance)
    rng = np.random.RandomState(seed)
    shuffled_counts = np.zeros(n_trials, dtype=int)
    for trial in range(n_trials):
        perm = rng.permutation(len(values))
        shuffled = {n: {"value": float(values[perm[idx]]), "domain": domains[idx]}
                    for idx, n in enumerate(names)}
        shuffled_counts[trial] = count_fn(shuffled, tolerance)
    mean_s = float(np.mean(shuffled_counts))
    std_s = float(np.std(shuffled_counts))
    z = (real_count - mean_s) / std_s if std_s > 0 else 0.0
    p = float(np.mean(shuffled_counts >= real_count))
    return {"real_count": int(real_count), "shuffled_mean": round(mean_s, 2),
            "shuffled_std": round(std_s, 2), "z_score": round(z, 3),
            "p_value": round(p, 4), "n_trials": n_trials,
            "shuffled_counts": shuffled_counts}


# ══════════════════════════════════════════════════════════════════════════
# ROTATION NULL FOR ANCHORS
# ══════════════════════════════════════════════════════════════════════════

def rotation_null(observed_cosines, glyph_dim, n_rotations=10000, seed=42):
    """
    Test whether observed cosine similarities between element glyphs
    exceed what random orthonormal rotations would produce.
    """
    rng = np.random.RandomState(seed)
    null_cosines = np.zeros(n_rotations)

    for i in range(n_rotations):
        # Random unit vectors in glyph_dim dimensions
        v1 = rng.randn(glyph_dim)
        v2 = rng.randn(glyph_dim)
        v1 /= np.linalg.norm(v1)
        v2 /= np.linalg.norm(v2)
        null_cosines[i] = float(np.dot(v1, v2))

    results = {}
    for name, obs in observed_cosines.items():
        z = (obs - np.mean(null_cosines)) / np.std(null_cosines)
        p = float(np.mean(null_cosines >= obs))
        results[name] = {
            "observed": round(obs, 6),
            "null_mean": round(float(np.mean(null_cosines)), 6),
            "null_std": round(float(np.std(null_cosines)), 6),
            "z_score": round(z, 3),
            "p_value": round(p, 6),
        }

    return results, null_cosines


# ══════════════════════════════════════════════════════════════════════════
# MASS-CONTROLLED PERMUTATION FOR BINDING RATIOS
# ══════════════════════════════════════════════════════════════════════════

def mass_controlled_binding_test(n_trials=10000, seed=42):
    """
    Test the eighths staircase: permute BE/A within mass-neighbor bins
    (deltaA = +/-5) to see if C/Fe~7/8, Si/Fe~15/16, Si/C~9/8 survive.
    """
    # AME2020 binding energies for alpha-process nuclei
    nuclei = {
        "He-4":  {"A":  4, "BE_A": 7.0739},
        "C-12":  {"A": 12, "BE_A": 7.6801},
        "N-14":  {"A": 14, "BE_A": 7.4756},
        "O-16":  {"A": 16, "BE_A": 7.9762},
        "Ne-20": {"A": 20, "BE_A": 8.0325},
        "Mg-24": {"A": 24, "BE_A": 8.2607},
        "Si-28": {"A": 28, "BE_A": 8.4477},
        "S-32":  {"A": 32, "BE_A": 8.4932},
        "Ar-36": {"A": 36, "BE_A": 8.5199},
        "Ca-40": {"A": 40, "BE_A": 8.5513},
        "Ti-44": {"A": 44, "BE_A": 8.5334},
        "Cr-48": {"A": 48, "BE_A": 8.5723},
        "Fe-56": {"A": 56, "BE_A": 8.7903},
        "Ni-62": {"A": 62, "BE_A": 8.7945},
    }

    names = list(nuclei.keys())
    be_a = np.array([nuclei[n]["BE_A"] for n in names])
    masses = np.array([nuclei[n]["A"] for n in names])

    # Observed ratios
    c_idx = names.index("C-12")
    si_idx = names.index("Si-28")
    fe_idx = names.index("Fe-56")

    obs_c_fe = be_a[c_idx] / be_a[fe_idx]
    obs_si_fe = be_a[si_idx] / be_a[fe_idx]
    obs_si_c = be_a[si_idx] / be_a[c_idx]

    targets = {"C/Fe": (obs_c_fe, 7/8), "Si/Fe": (obs_si_fe, 15/16), "Si/C": (obs_si_c, 9/8)}

    rng = np.random.RandomState(seed)
    perm_errors = {k: np.zeros(n_trials) for k in targets}

    for trial in range(n_trials):
        # Mass-controlled permutation: shuffle BE/A within mass bins
        shuffled_be = be_a.copy()
        # Create bins of deltaA = 10 (i.e., neighbors within +/-5)
        for center_a in range(0, 70, 10):
            mask = (masses >= center_a) & (masses < center_a + 10)
            indices = np.where(mask)[0]
            if len(indices) > 1:
                shuffled_vals = shuffled_be[indices].copy()
                rng.shuffle(shuffled_vals)
                shuffled_be[indices] = shuffled_vals

        for name, (obs, tgt) in targets.items():
            if name == "C/Fe":
                r = shuffled_be[c_idx] / shuffled_be[fe_idx]
            elif name == "Si/Fe":
                r = shuffled_be[si_idx] / shuffled_be[fe_idx]
            else:
                r = shuffled_be[si_idx] / shuffled_be[c_idx]
            perm_errors[name][trial] = abs(r - tgt) / tgt * 100

    results = {}
    for name, (obs, tgt) in targets.items():
        obs_err = abs(obs - tgt) / tgt * 100
        p_better = float(np.mean(perm_errors[name] <= obs_err))
        results[name] = {
            "observed_ratio": round(obs, 6),
            "target": round(tgt, 6),
            "observed_error_pct": round(obs_err, 4),
            "p_better_or_equal": round(p_better, 4),
            "null_median_error_pct": round(float(np.median(perm_errors[name])), 4),
        }

    return results


# ══════════════════════════════════════════════════════════════════════════
# CONVERGENCE BOOTSTRAP + LODO
# ══════════════════════════════════════════════════════════════════════════

def convergence_bootstrap(constants, targets, n_boots=1000, seed=42):
    count_fn, _ = make_scanner(targets)
    rng = np.random.RandomState(seed)
    names = list(constants.keys())
    N = len(names)
    sizes = [max(5, N // 3), max(10, 2 * N // 3), N]

    cis = []
    for _ in range(n_boots):
        boot_names = rng.choice(names, size=N, replace=True)
        boot = {f"{n}_{i}": constants[n] for i, n in enumerate(boot_names)}
        boot_list = list(boot.keys())
        counts = []
        for size in sizes:
            subset = {n: boot[n] for n in boot_list[:size]}
            counts.append(count_fn(subset, 0.005))
        if counts[0] > 0:
            ci = (counts[-1] / max(counts[0], 1)) / (sizes[-1] / sizes[0]) - 1
            cis.append(ci)

    cis = np.array(cis)
    return {
        "mean": round(float(np.mean(cis)), 4),
        "std": round(float(np.std(cis)), 4),
        "ci_2.5": round(float(np.percentile(cis, 2.5)), 4),
        "ci_97.5": round(float(np.percentile(cis, 97.5)), 4),
        "median": round(float(np.median(cis)), 4),
        "frac_positive": round(float(np.mean(cis > 0)), 4),
        "n_boots": len(cis),
        "layer_sizes": sizes,
    }


def leave_one_domain_out(constants, targets):
    count_fn, _ = make_scanner(targets)
    domains = sorted(set(v["domain"] for v in constants.values()))
    N = len(constants)
    results = []
    for drop in domains:
        subset = {k: v for k, v in constants.items() if v["domain"] != drop}
        if len(subset) < 5:
            continue
        sub_names = list(subset.keys())
        sub_N = len(sub_names)
        sub_sizes = [max(3, sub_N // 3), max(6, 2 * sub_N // 3), sub_N]
        counts = [count_fn({n: subset[n] for n in sub_names[:s]}, 0.005) for s in sub_sizes]
        ci = ((counts[-1] / max(counts[0], 1)) / (sub_sizes[-1] / sub_sizes[0]) - 1) if counts[0] > 0 else 0.0
        results.append({"dropped": drop, "n_dropped": N - len(subset),
                        "n_remaining": len(subset), "ci": round(ci, 4)})
    return results


# ══════════════════════════════════════════════════════════════════════════
# ALPHA_K PAIRWISE ENRICHMENT + PROCESS-STRATIFIED NULL
# ══════════════════════════════════════════════════════════════════════════

def alpha_k_pairwise_enrichment(n_trials=10000, seed=42):
    """
    Count pairwise BE/A ratios matching 7/8 family within 1%,
    compare to uniform and process-stratified nulls.
    """
    nuclei = {
        "He-4":  {"A":  4, "BE_A": 7.0739, "process": "BBN"},
        "C-12":  {"A": 12, "BE_A": 7.6801, "process": "triple-alpha"},
        "N-14":  {"A": 14, "BE_A": 7.4756, "process": "CNO"},
        "O-16":  {"A": 16, "BE_A": 7.9762, "process": "He-burning"},
        "Ne-20": {"A": 20, "BE_A": 8.0325, "process": "C-burning"},
        "Mg-24": {"A": 24, "BE_A": 8.2607, "process": "C-burning"},
        "Si-28": {"A": 28, "BE_A": 8.4477, "process": "O-burning"},
        "S-32":  {"A": 32, "BE_A": 8.4932, "process": "O-burning"},
        "Ca-40": {"A": 40, "BE_A": 8.5513, "process": "Si-burning"},
        "Fe-56": {"A": 56, "BE_A": 8.7903, "process": "Si-burning"},
        "Ni-62": {"A": 62, "BE_A": 8.7945, "process": "NSE"},
    }

    names = list(nuclei.keys())
    be_a = np.array([nuclei[n]["BE_A"] for n in names])
    processes = [nuclei[n]["process"] for n in names]
    unique_processes = sorted(set(processes))

    targets_78 = {"7/8": 0.875, "8/7": 8/7}

    def count_78_pairs(be_vals):
        n = len(be_vals)
        count = 0
        for i in range(n):
            for j in range(i+1, n):
                r = be_vals[i] / be_vals[j]
                for tval in targets_78.values():
                    if abs(r - tval) / tval < 0.01:
                        count += 1
                    if abs(1/r - tval) / tval < 0.01:
                        count += 1
        return count

    observed = count_78_pairs(be_a)

    rng = np.random.RandomState(seed)

    # Uniform null
    uniform_counts = np.zeros(n_trials, dtype=int)
    for t in range(n_trials):
        perm_be = rng.permutation(be_a)
        uniform_counts[t] = count_78_pairs(perm_be)

    # Process-stratified null: shuffle within process groups
    process_indices = {p: [i for i, pp in enumerate(processes) if pp == p]
                       for p in unique_processes}
    strat_counts = np.zeros(n_trials, dtype=int)
    for t in range(n_trials):
        perm_be = be_a.copy()
        for p, idxs in process_indices.items():
            if len(idxs) > 1:
                vals = perm_be[idxs].copy()
                rng.shuffle(vals)
                perm_be[idxs] = vals
        strat_counts[t] = count_78_pairs(perm_be)

    def stats(null_counts):
        m = float(np.mean(null_counts))
        s = float(np.std(null_counts))
        z = (observed - m) / s if s > 0 else 0.0
        p = float(np.mean(null_counts >= observed))
        return {"null_mean": round(m, 2), "null_std": round(s, 2),
                "z": round(z, 3), "p": round(p, 4)}

    return {
        "observed_pairs": int(observed),
        "n_nuclei": len(names),
        "uniform_null": stats(uniform_counts),
        "process_stratified_null": stats(strat_counts),
    }


# ══════════════════════════════════════════════════════════════════════════
# PERSISTENCE DIAGRAMS + BOTTLENECK DISTANCES
# ══════════════════════════════════════════════════════════════════════════

def compute_persistence(elements_glyphs, all_keys):
    """
    Compute Vietoris-Rips persistence for each element's glyph embedding
    and pairwise bottleneck distances.

    Falls back to scipy-only distance-matrix approach if gtda is not installed.
    """
    from scipy.spatial.distance import directed_hausdorff, pdist, squareform

    try:
        from gtda.homology import VietorisRipsPersistence
        _has_gtda = True
    except ImportError:
        _has_gtda = False

    persistence_results = {}
    diagrams = {}

    for elem_name, glyph in elements_glyphs.items():
        # Create point cloud from glyph: each nonzero component becomes a point
        # in (target_index, weight) space
        points = []
        for i, k in enumerate(all_keys):
            w = glyph.get(k, 0.0)
            if w > 0:
                points.append([float(i), w])

        if len(points) < 3:
            persistence_results[elem_name] = {"n_points": len(points), "H0": 0, "H1": 0}
            continue

        pts_arr = np.array(points)

        if _has_gtda:
            pts = pts_arr.reshape(1, -1, 2)  # shape (1, n_pts, 2)
            vr = VietorisRipsPersistence(homology_dimensions=[0, 1], n_jobs=1)
            dgm = vr.fit_transform(pts)[0]  # shape (n_features, 3)

            h0 = dgm[dgm[:, 2] == 0]
            h1 = dgm[dgm[:, 2] == 1]

            h0_pers = h0[:, 1] - h0[:, 0] if len(h0) > 0 else np.array([])
            h1_pers = h1[:, 1] - h1[:, 0] if len(h1) > 0 else np.array([])

            persistence_results[elem_name] = {
                "n_points": len(points),
                "H0_features": int(len(h0)),
                "H0_max_persistence": round(float(np.max(h0_pers)), 6) if len(h0_pers) > 0 else 0,
                "H1_features": int(len(h1)),
                "H1_max_persistence": round(float(np.max(h1_pers)), 6) if len(h1_pers) > 0 else 0,
            }
            diagrams[elem_name] = dgm
        else:
            # Fallback: compute H0 from single-linkage (MST) on distance matrix
            dists = pdist(pts_arr)
            dist_mat = squareform(dists)
            n = len(pts_arr)

            # Kruskal-style H0: sort edges, track components via union-find
            edges = sorted(
                (dist_mat[i, j], i, j)
                for i in range(n) for j in range(i + 1, n)
            )
            parent = list(range(n))

            def find(x):
                while parent[x] != x:
                    parent[x] = parent[parent[x]]
                    x = parent[x]
                return x

            h0_deaths = []
            for d, u, v in edges:
                ru, rv = find(u), find(v)
                if ru != rv:
                    parent[ru] = rv
                    h0_deaths.append(d)

            persistence_results[elem_name] = {
                "n_points": n,
                "H0_features": n,
                "H0_max_persistence": round(float(max(h0_deaths)), 6) if h0_deaths else 0,
                "H1_features": 0,
                "H1_max_persistence": 0,
                "note": "gtda not installed — H0 only (MST fallback)",
            }
            # Store birth-death pairs for Hausdorff comparison
            dgm = np.array([[0.0, d] for d in h0_deaths] + [[0.0, 0.0]])
            diagrams[elem_name] = dgm

    if not _has_gtda and diagrams:
        print("  [NOTE] gtda not installed — using scipy MST fallback (H0 only)")

    # Bottleneck-like distance: use Hausdorff on persistence diagrams
    bottleneck = {}
    elem_names = list(diagrams.keys())
    for i, n1 in enumerate(elem_names):
        for n2 in elem_names[i + 1:]:
            d1 = diagrams[n1][:, :2] if diagrams[n1].ndim == 2 and diagrams[n1].shape[1] >= 2 else diagrams[n1]
            d2 = diagrams[n2][:, :2] if diagrams[n2].ndim == 2 and diagrams[n2].shape[1] >= 2 else diagrams[n2]
            dh1 = directed_hausdorff(d1, d2)[0]
            dh2 = directed_hausdorff(d2, d1)[0]
            bottleneck[f"{n1}-{n2}"] = round(max(dh1, dh2), 6)

    return persistence_results, bottleneck


# ══════════════════════════════════════════════════════════════════════════
# VISUALIZATIONS
# ══════════════════════════════════════════════════════════════════════════

def generate_plots(triad_cosines, binding_data, rotation_results, null_cosines,
                   convergence_data, lodo_data, shuffle_results):
    """Generate all visualization PNGs."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plot_dir = RESULTS_DIR

    # 1. Triad cosine heatmap
    fig, ax = plt.subplots(figsize=(5, 4))
    labels = ["Si", "C", "Fe"]
    matrix = np.ones((3, 3))
    matrix[0, 1] = matrix[1, 0] = triad_cosines["Si-C"]
    matrix[0, 2] = matrix[2, 0] = triad_cosines["Si-Fe"]
    matrix[1, 2] = matrix[2, 1] = triad_cosines["C-Fe"]
    im = ax.imshow(matrix, cmap="YlOrRd", vmin=0.8, vmax=1.0)
    ax.set_xticks(range(3))
    ax.set_yticks(range(3))
    ax.set_xticklabels(labels)
    ax.set_yticklabels(labels)
    for i in range(3):
        for j in range(3):
            ax.text(j, i, f"{matrix[i,j]:.3f}", ha="center", va="center", fontsize=12,
                    color="white" if matrix[i,j] > 0.95 else "black")
    plt.colorbar(im, ax=ax, label="Cosine Similarity")
    ax.set_title("C-Si-Fe Triad Glyph Cosine Similarity")
    plt.tight_layout()
    plt.savefig(str(plot_dir / "triad_cosine_heatmap.png"), dpi=150)
    plt.close()

    # 2. Binding staircase plot
    fig, ax = plt.subplots(figsize=(8, 5))
    # Plot all nuclei
    for nuc in binding_data:
        color = "red" if nuc["name"] in ("C-12", "Si-28", "Fe-56") else "gray"
        size = 80 if nuc["name"] in ("C-12", "Si-28", "Fe-56") else 30
        ax.scatter(nuc["A"], nuc["BE_A"], c=color, s=size, zorder=5 if color == "red" else 3)
        if nuc["name"] in ("C-12", "Si-28", "Fe-56"):
            ax.annotate(nuc["name"], (nuc["A"], nuc["BE_A"]),
                       textcoords="offset points", xytext=(8, 5), fontsize=9, fontweight="bold")
    # Eighths grid lines
    fe_be = 8.7903
    for frac, label in [(7/8, "7/8"), (15/16, "15/16")]:
        ax.axhline(fe_be * frac, color="blue", alpha=0.3, ls="--", lw=1)
        ax.text(65, fe_be * frac + 0.02, f"Fe * {label}", fontsize=8, color="blue", alpha=0.6)
    ax.set_xlabel("Mass Number A")
    ax.set_ylabel("BE/A (MeV)")
    ax.set_title("Nuclear Binding Curve with Eighths Staircase")
    ax.set_xlim(0, 70)
    ax.set_ylim(6.5, 9.0)
    plt.tight_layout()
    plt.savefig(str(plot_dir / "binding_staircase.png"), dpi=150)
    plt.close()

    # 3. Rotation null histogram
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(null_cosines, bins=80, density=True, alpha=0.7, color="steelblue", label="Random pairs")
    for name, data in rotation_results.items():
        ax.axvline(data["observed"], color="red", lw=2, ls="--",
                  label=f"{name} = {data['observed']:.3f} (z={data['z_score']:.1f})")
    ax.set_xlabel("Cosine Similarity")
    ax.set_ylabel("Density")
    ax.set_title("Rotation Null: Observed vs Random Glyph Cosines")
    ax.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig(str(plot_dir / "rotation_null_histogram.png"), dpi=150)
    plt.close()

    # 4. Convergence + LODO plot
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Convergence bands
    for elem, data in convergence_data.items():
        color = {"Si": "green", "C": "orange", "Fe": "blue"}[elem]
        ax1.bar(elem, data["mean"], yerr=[[data["mean"] - data["ci_2.5"]],
                [data["ci_97.5"] - data["mean"]]], capsize=8, color=color, alpha=0.7)
    ax1.axhline(0, color="black", lw=0.5)
    ax1.set_ylabel("Convergence Index")
    ax1.set_title("Bootstrap CI (95%) for Convergence Index")

    # LODO traces
    for elem, lodo in lodo_data.items():
        color = {"Si": "green", "C": "orange", "Fe": "blue"}[elem]
        _domains = [r["dropped"] for r in lodo]
        cis = [r["ci"] for r in lodo]
        ax2.scatter(range(len(cis)), cis, c=color, label=elem, s=40, alpha=0.7)
        ax2.plot(range(len(cis)), cis, c=color, alpha=0.3)
    ax2.axhline(0, color="black", lw=0.5, ls="--")
    ax2.set_ylabel("CI after domain removal")
    ax2.set_title("Leave-One-Domain-Out")
    ax2.legend()
    plt.tight_layout()
    plt.savefig(str(plot_dir / "convergence_lodo.png"), dpi=150)
    plt.close()

    # 5. Multi-tolerance shuffle comparison
    fig, ax = plt.subplots(figsize=(8, 5))
    tols = [0.005, 0.0025, 0.001]
    tol_labels = ["0.5%", "0.25%", "0.1%"]
    for elem, color in [("Si", "green"), ("C", "orange"), ("Fe", "blue")]:
        zs = [shuffle_results.get(f"{elem}_{t}", {}).get("z_score", 0) for t in tols]
        ax.plot(tol_labels, zs, "o-", color=color, label=elem, markersize=8)
    ax.axhline(0, color="black", lw=0.5)
    ax.axhline(-2, color="red", lw=0.5, ls="--", alpha=0.5)
    ax.axhline(2, color="red", lw=0.5, ls="--", alpha=0.5)
    ax.set_xlabel("Tolerance")
    ax.set_ylabel("z-score")
    ax.set_title("Multi-Tolerance Shuffle: z-scores by Element")
    ax.legend()
    plt.tight_layout()
    plt.savefig(str(plot_dir / "multi_tolerance_shuffle.png"), dpi=150)
    plt.close()

    print(f"  Plots saved to {plot_dir}/")


# ══════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════

def main():
    t_start = time.time()

    print("=" * 72)
    print("gap31f_silicon_full.py")
    print(f"Silicon Full Pipeline ({len(ALL_SI)} constants, "
          f"{len(set(v['domain'] for v in ALL_SI.values()))} domains)")
    print("=" * 72)
    print()

    sys.path.insert(0, str(ROOT))
    from gap31b_shuffle_deep import CARBON, IRON

    output = {
        "script": "gap31f_silicon_full.py",
        "status": "EXPLORATORY",
        "timestamp": TIMESTAMP,
        "n_constants": len(ALL_SI),
        "n_domains": len(set(v["domain"] for v in ALL_SI.values())),
        "domains": sorted(set(v["domain"] for v in ALL_SI.values())),
    }

    # ══════════════════════════════════════════════════════════════
    # 1. EMBEDDINGS
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  1. GLYPH EMBEDDINGS")
    print("=" * 72)
    print()

    g_si = glyph_vector(ALL_SI, FULL_TARGETS)
    g_c  = glyph_vector(CARBON, FULL_TARGETS)
    g_fe = glyph_vector(IRON, FULL_TARGETS)

    all_keys = sorted(set(list(g_si.keys()) + list(g_c.keys()) + list(g_fe.keys())))

    # Save embeddings
    si_arr = glyph_to_array(g_si, all_keys)
    c_arr  = glyph_to_array(g_c, all_keys)
    fe_arr = glyph_to_array(g_fe, all_keys)

    emb_matrix = np.stack([si_arr, c_arr, fe_arr])
    np.save(str(EMBED_DIR / "silicon.npy"), si_arr)
    np.save(str(EMBED_DIR / "triad_embeddings.npy"), emb_matrix)

    with open(str(EMBED_DIR / "meta.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["element", "n_constants", "n_domains"] + all_keys)
        w.writerow(["Silicon", len(ALL_SI), len(set(v["domain"] for v in ALL_SI.values()))] +
                   [round(si_arr[i], 6) for i in range(len(all_keys))])
        w.writerow(["Carbon", len(CARBON), len(set(v["domain"] for v in CARBON.values()))] +
                   [round(c_arr[i], 6) for i in range(len(all_keys))])
        w.writerow(["Iron", len(IRON), len(set(v["domain"] for v in IRON.values()))] +
                   [round(fe_arr[i], 6) for i in range(len(all_keys))])

    print(f"  Embedding dimension: {len(all_keys)}")
    print(f"  Silicon: {np.count_nonzero(si_arr)}/{len(all_keys)} nonzero components")
    print(f"  Carbon:  {np.count_nonzero(c_arr)}/{len(all_keys)} nonzero")
    print(f"  Iron:    {np.count_nonzero(fe_arr)}/{len(all_keys)} nonzero")
    print("  Saved: embeddings/silicon.npy, embeddings/triad_embeddings.npy, embeddings/meta.csv")
    print()

    # ══════════════════════════════════════════════════════════════
    # 2. TRIAD COSINES + ROTATION NULL
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  2. TRIAD COSINES + ROTATION NULL (10k rotations)")
    print("=" * 72)
    print()

    cos_si_c = cosine_sim(g_si, g_c)
    cos_si_fe = cosine_sim(g_si, g_fe)
    cos_c_fe = cosine_sim(g_c, g_fe)
    triad_cosines = {"Si-C": cos_si_c, "Si-Fe": cos_si_fe, "C-Fe": cos_c_fe}

    print(f"  Si-C:  {cos_si_c:.4f}")
    print(f"  Si-Fe: {cos_si_fe:.4f}")
    print(f"  C-Fe:  {cos_c_fe:.4f}")
    print(f"  Mean:  {np.mean(list(triad_cosines.values())):.4f}")
    print()

    rot_results, null_cosines = rotation_null(triad_cosines, len(all_keys))
    print("  Rotation null results (10k random orthonormal pairs):")
    for name, r in rot_results.items():
        print(f"    {name}: obs={r['observed']:.4f}, null={r['null_mean']:.4f}+/-{r['null_std']:.4f}, "
              f"z={r['z_score']:+.1f}, p={r['p_value']:.6f}")
    print()

    output["glyph_similarity"] = triad_cosines
    output["rotation_null"] = rot_results

    # ══════════════════════════════════════════════════════════════
    # 3. ANCHORS
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  3. SILICON ANCHORS")
    print("=" * 72)
    print()

    si_anchors = [
        {"name": "BE/A(Si)/BE/A(Fe)", "value": 8.4477/8.7903, "target": "15/16", "target_value": 15/16,
         "error_pct": abs(8.4477/8.7903 - 15/16)/(15/16)*100},
        {"name": "Si_lattice/C_lattice", "value": 543.09/356.7, "target": "3/2", "target_value": 1.5,
         "error_pct": abs(543.09/356.7 - 1.5)/1.5*100},
        {"name": "Si_gap/C_gap", "value": 1.12/5.47, "target": "1/5", "target_value": 0.2,
         "error_pct": abs(1.12/5.47 - 0.2)/0.2*100},
        {"name": "SiSi_bond/CC_bond", "value": 235/154, "target": "3/2", "target_value": 1.5,
         "error_pct": abs(235/154 - 1.5)/1.5*100},
        {"name": "SiO_E/SiSi_E", "value": 452/226, "target": "2", "target_value": 2.0,
         "error_pct": 0.0},
        {"name": "mu_e/mu_h", "value": 1400/450, "target": "pi", "target_value": math.pi,
         "error_pct": abs(1400/450 - math.pi)/math.pi*100},
        {"name": "Si_Debye/Fe_Debye", "value": 645/470, "target": "4/3", "target_value": 4/3,
         "error_pct": abs(645/470 - 4/3)/(4/3)*100},
        {"name": "SiOSi_angle/tet_angle", "value": 144/109.47, "target": "4/3", "target_value": 4/3,
         "error_pct": abs(144/109.47 - 4/3)/(4/3)*100},
        {"name": "Si_Young/Fe_Young", "value": 130/211, "target": "phi-1", "target_value": PHI-1,
         "error_pct": abs(130/211 - (PHI-1))/(PHI-1)*100},
        {"name": "BE/A(Si)/BE/A(C)", "value": 8.4477/7.6801, "target": "9/8", "target_value": 9/8,
         "error_pct": abs(8.4477/7.6801 - 9/8)/(9/8)*100},
        {"name": "Si_phonon/SiO2_stretch", "value": 521/1075, "target": "1/2", "target_value": 0.5,
         "error_pct": abs(521/1075 - 0.5)/0.5*100},
        {"name": "tet_angle_rad", "value": 109.47*math.pi/180, "target": "2", "target_value": 2.0,
         "error_pct": abs(109.47*math.pi/180 - 2.0)/2.0*100},
    ]

    for a in si_anchors:
        a["error_pct"] = round(a["error_pct"], 4)
        status = "PASS" if a["error_pct"] < 5 else "FAIL"
        print(f"  [{'+' if status == 'PASS' else 'X'}] {a['name']}: "
              f"{a['value']:.6f} vs {a['target']} = {a['target_value']:.6f} "
              f"({a['error_pct']:.2f}%)")

    n_anchor_pass = sum(1 for a in si_anchors if a["error_pct"] < 5)
    print(f"\n  Anchors passing: {n_anchor_pass}/{len(si_anchors)}")
    print()

    # Save anchors
    anchor_json = {"silicon_anchors": si_anchors,
                   "n_pass": n_anchor_pass, "n_total": len(si_anchors)}
    with open(str(ANCHOR_DIR / "silicon_geo.json"), "w") as f:
        json.dump(anchor_json, f, indent=2)
    np.save(str(ANCHOR_DIR / "silicon_geo.npy"),
            np.array([a["value"] for a in si_anchors]))
    print("  Saved: anchors/silicon_geo.json, anchors/silicon_geo.npy")
    print()

    output["anchors"] = {"passed": n_anchor_pass, "total": len(si_anchors)}

    # ══════════════════════════════════════════════════════════════
    # 4. MULTI-TOLERANCE SHUFFLE
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  4. MULTI-TOLERANCE SHUFFLE (Si, C, Fe)")
    print("=" * 72)
    print()

    tolerances = [0.005, 0.0025, 0.001]
    elements = {"Si": ALL_SI, "C": CARBON, "Fe": IRON}
    shuffle_results = {}

    for tol in tolerances:
        for elem_name, elem_data in elements.items():
            key = f"{elem_name}_{tol}"
            n_trials = 500 if len(elem_data) > 60 else 2000
            t0 = time.time()
            result = shuffle_test(elem_data, FULL_TARGETS, tol, n_trials=n_trials)
            dt = time.time() - t0
            # Don't store full array in JSON
            _counts_arr = result.pop("shuffled_counts")
            shuffle_results[key] = result
            print(f"  {elem_name} tol={tol:.4f}: real={result['real_count']}, "
                  f"null={result['shuffled_mean']:.0f}+/-{result['shuffled_std']:.1f}, "
                  f"z={result['z_score']:+.3f}, p={result['p_value']:.4f} ({dt:.1f}s)")

    print()
    output["multi_tolerance_shuffle"] = shuffle_results

    # ══════════════════════════════════════════════════════════════
    # 5. CONVERGENCE BOOTSTRAP + LODO
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  5. CONVERGENCE BOOTSTRAP (1000 resamples) + LODO")
    print("=" * 72)
    print()

    convergence_data = {}
    lodo_data = {}
    for elem_name, elem_data in elements.items():
        t0 = time.time()
        boot = convergence_bootstrap(elem_data, FULL_TARGETS, n_boots=1000)
        dt = time.time() - t0
        convergence_data[elem_name] = boot
        print(f"  {elem_name}: CI = {boot['mean']:+.4f} [{boot['ci_2.5']:+.4f}, {boot['ci_97.5']:+.4f}], "
              f"P(>0) = {boot['frac_positive']:.1%} ({dt:.1f}s)")

        lodo = leave_one_domain_out(elem_data, FULL_TARGETS)
        lodo_data[elem_name] = lodo
        n_pos = sum(1 for r in lodo if r["ci"] > 0)
        print(f"    LODO: {n_pos}/{len(lodo)} domains positive")

    print()
    output["convergence_bootstrap"] = convergence_data
    output["lodo"] = {k: v for k, v in lodo_data.items()}

    # ══════════════════════════════════════════════════════════════
    # 6. MASS-CONTROLLED BINDING PERMUTATION
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  6. MASS-CONTROLLED BINDING PERMUTATION (10k trials)")
    print("=" * 72)
    print()

    mass_ctrl = mass_controlled_binding_test(n_trials=10000)
    for name, r in mass_ctrl.items():
        print(f"  {name}: obs_ratio={r['observed_ratio']:.6f}, "
              f"target={r['target']:.6f}, err={r['observed_error_pct']:.4f}%, "
              f"p(better)={r['p_better_or_equal']:.4f}")
    print()
    output["mass_controlled_binding"] = mass_ctrl

    # ══════════════════════════════════════════════════════════════
    # 7. ALPHA_K PAIRWISE ENRICHMENT
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  7. ALPHA_K PAIRWISE ENRICHMENT (uniform + process-stratified)")
    print("=" * 72)
    print()

    ak_enrich = alpha_k_pairwise_enrichment(n_trials=10000)
    print(f"  Observed 7/8-family pairs: {ak_enrich['observed_pairs']}")
    print(f"  Uniform null: mean={ak_enrich['uniform_null']['null_mean']:.1f}, "
          f"z={ak_enrich['uniform_null']['z']:+.3f}, p={ak_enrich['uniform_null']['p']:.4f}")
    print(f"  Process-stratified null: mean={ak_enrich['process_stratified_null']['null_mean']:.1f}, "
          f"z={ak_enrich['process_stratified_null']['z']:+.3f}, "
          f"p={ak_enrich['process_stratified_null']['p']:.4f}")
    print()
    output["alpha_k_enrichment"] = ak_enrich

    # ══════════════════════════════════════════════════════════════
    # 8. PERSISTENCE DIAGRAMS
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  8. PERSISTENCE DIAGRAMS + BOTTLENECK DISTANCES")
    print("=" * 72)
    print()

    elem_glyphs = {"Si": g_si, "C": g_c, "Fe": g_fe}
    pers_results, bottleneck = compute_persistence(elem_glyphs, all_keys)

    for elem, pr in pers_results.items():
        print(f"  {elem}: {pr['n_points']} pts, "
              f"H0={pr.get('H0_features', 0)} (max_pers={pr.get('H0_max_persistence', 0):.4f}), "
              f"H1={pr.get('H1_features', 0)} (max_pers={pr.get('H1_max_persistence', 0):.4f})")

    print()
    print("  Bottleneck (Hausdorff) distances:")
    for pair, dist in bottleneck.items():
        print(f"    {pair}: {dist:.6f}")
    print()

    output["persistence"] = pers_results
    output["bottleneck_distances"] = bottleneck

    # ══════════════════════════════════════════════════════════════
    # 9. VISUALIZATIONS
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("  9. GENERATING VISUALIZATIONS")
    print("=" * 72)
    print()

    binding_data = [
        {"name": "He-4", "A": 4, "BE_A": 7.0739},
        {"name": "C-12", "A": 12, "BE_A": 7.6801},
        {"name": "N-14", "A": 14, "BE_A": 7.4756},
        {"name": "O-16", "A": 16, "BE_A": 7.9762},
        {"name": "Ne-20", "A": 20, "BE_A": 8.0325},
        {"name": "Mg-24", "A": 24, "BE_A": 8.2607},
        {"name": "Si-28", "A": 28, "BE_A": 8.4477},
        {"name": "S-32", "A": 32, "BE_A": 8.4932},
        {"name": "Ca-40", "A": 40, "BE_A": 8.5513},
        {"name": "Fe-56", "A": 56, "BE_A": 8.7903},
        {"name": "Ni-62", "A": 62, "BE_A": 8.7945},
    ]

    try:
        generate_plots(triad_cosines, binding_data, rot_results, null_cosines,
                       convergence_data, lodo_data, shuffle_results)
    except ImportError as e:
        print(f"  [SKIP] Plots not generated ({e})")
        print()

    # ══════════════════════════════════════════════════════════════
    # 10. FINDING
    # ══════════════════════════════════════════════════════════════
    print("=" * 72)
    print("FINDING")
    print("=" * 72)
    print()

    mean_cos = np.mean(list(triad_cosines.values()))
    si_boot = convergence_data["Si"]

    finding = (
        f"Silicon full pipeline ({len(ALL_SI)} constants, "
        f"{len(set(v['domain'] for v in ALL_SI.values()))} domains):\n"
        f"  Triad cosines: Si-C={cos_si_c:.3f}, Si-Fe={cos_si_fe:.3f}, C-Fe={cos_c_fe:.3f} "
        f"(mean={mean_cos:.3f})\n"
        f"  Rotation null: all cosines z > {min(r['z_score'] for r in rot_results.values()):.0f} "
        f"(p < {max(r['p_value'] for r in rot_results.values()):.4f})\n"
        f"  Bootstrap CI: Si [{si_boot['ci_2.5']:+.2f}, {si_boot['ci_97.5']:+.2f}], "
        f"P(>0) = {si_boot['frac_positive']:.0%}\n"
        f"  Mass-controlled binding: C/Fe p={mass_ctrl['C/Fe']['p_better_or_equal']:.4f}, "
        f"Si/Fe p={mass_ctrl['Si/Fe']['p_better_or_equal']:.4f}\n"
        f"  Alpha_k enrichment: {ak_enrich['observed_pairs']} pairs, "
        f"uniform z={ak_enrich['uniform_null']['z']:+.1f}, "
        f"stratified z={ak_enrich['process_stratified_null']['z']:+.1f}\n"
        f"  Persistence: Si H1={pers_results['Si'].get('H1_features', 0)}, "
        f"C H1={pers_results['C'].get('H1_features', 0)}, "
        f"Fe H1={pers_results['Fe'].get('H1_features', 0)}\n"
        f"  Anchors: {n_anchor_pass}/{len(si_anchors)} pass"
    )
    print(f"  {finding}")
    print()

    output["finding"] = finding

    # ══════════════════════════════════════════════════════════════
    # SAVE
    # ══════════════════════════════════════════════════════════════
    t_total = time.time() - t_start
    output["wall_clock_s"] = round(t_total, 1)

    out_path = RESULTS_DIR / "gap31f_silicon_full.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"  Results -> {out_path}")

    # Run manifest
    run_path = RUNS_DIR / f"gap31f_{TIMESTAMP}.json"
    with open(run_path, "w") as f:
        json.dump({"script": "gap31f_silicon_full.py", "timestamp": TIMESTAMP,
                   "wall_clock_s": round(t_total, 1),
                   "n_constants": len(ALL_SI),
                   "mean_cosine": round(mean_cos, 4),
                   "si_ci_95": [si_boot["ci_2.5"], si_boot["ci_97.5"]],
                   }, f, indent=2)

    # CSV summary
    csv_path = RESULTS_DIR / "gap31f_silicon_full.csv"
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "value"])
        w.writerow(["n_constants", len(ALL_SI)])
        w.writerow(["cos_Si_C", round(cos_si_c, 4)])
        w.writerow(["cos_Si_Fe", round(cos_si_fe, 4)])
        w.writerow(["cos_C_Fe", round(cos_c_fe, 4)])
        w.writerow(["ci_Si_mean", si_boot["mean"]])
        w.writerow(["ci_Si_2.5", si_boot["ci_2.5"]])
        w.writerow(["ci_Si_97.5", si_boot["ci_97.5"]])
        w.writerow(["anchors_pass", n_anchor_pass])
        w.writerow(["anchors_total", len(si_anchors)])
        w.writerow(["wall_clock_s", round(t_total, 1)])

    print(f"  CSV -> {csv_path}")
    print(f"  Run manifest -> {run_path}")
    print(f"  Wall clock: {t_total:.1f}s")
    print()
    print("=" * 72)

    return 0


if __name__ == "__main__":
    sys.exit(main())
