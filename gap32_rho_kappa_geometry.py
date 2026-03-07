#!/usr/bin/env python3
"""
Gap 32: Geometric Pattern Matching for rho_kappa Derivation

Applies the proven iron/carbon geometric pattern-matching engine (gap25-28)
to galactic and cosmological constants to discover what rho_kappa is
composed of — then verify traditionally.

BRT galaxy model: V^2_BRT(r) = V^2_bar(r) * [1 + k * tanh(rho_kappa / rho_bar(r))]
Currently rho_kappa is a FREE phenomenological parameter (~4.86e-23 kg/m^3 median
from SPARC fits in gap9). This script searches for its geometric origin.

Method:
  1. Assemble ~50 constants across 6 domains (cosmological, LQG/BRT, fundamental,
     galactic, nuclear, composite)
  2. Run pairwise log10 ratio scanner (same engine as gap28)
  3. Extract every match involving rho_kappa
  4. Reverse-engineer candidate formulas: rho_kappa = f(derived constants)
  5. Dimensional sweep: try rho_c * f(alpha_k, gamma_I, f_geo, Omega_m, Omega_b)
  6. Shuffle validation (1000 permutations for speed)
  7. Report derivation chain completeness for each candidate

Domain: multi-domain (cosmology + quantum_gravity + galactic)
Tier: light (~30 sec)
Status: EXPLORATORY — searching for geometric structure, not claiming derivation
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

# ══════════════════════════════════════════════════════════════════════════════
# FUNDAMENTAL CONSTANTS (NIST CODATA 2018)
# ══════════════════════════════════════════════════════════════════════════════

G     = 6.6743e-11        # m^3 kg^-1 s^-2
hbar  = 1.054571817e-34   # J s
c     = 2.99792458e8      # m/s
k_B   = 1.380649e-23      # J/K
m_p   = 1.67262192369e-27 # kg
m_e   = 9.1093837015e-31  # kg
q_e   = 1.602176634e-19   # C (also eV<->J)
alpha_em = 7.2973525693e-3

# Cosmological
H0_km_s_Mpc = 67.36
Mpc_m = 3.0856775814913673e22
H0_si = H0_km_s_Mpc * 1e3 / Mpc_m   # s^-1
Omega_m = 0.3153
Omega_L = 0.6847
Omega_b = 0.0493
Omega_c = Omega_m - Omega_b  # CDM

# Derived cosmological densities
rho_c_cosmo = 3 * H0_si**2 / (8 * math.pi * G)  # critical density kg/m^3
rho_m = Omega_m * rho_c_cosmo
rho_b = Omega_b * rho_c_cosmo
rho_L = Omega_L * rho_c_cosmo
t_universe = 13.797e9 * 3.156e7  # seconds

# LQG / BRT derived
gamma_I = 0.237532957
alpha_k = 0.875            # 7/8 from EPRL (gap22)
f_geo   = 1 / (2 * math.pi)
M_star_eV = 8.03e-33       # derived mass scale
M_star_kg = M_star_eV * q_e / c**2
rho_Planck = c**5 / (hbar * G**2)
rho_bounce = 0.41 * rho_Planck
l_Planck = math.sqrt(hbar * G / c**3)
m_Planck = math.sqrt(hbar * c / G)
t_Planck = math.sqrt(hbar * G / c**5)

# Galactic scale
a0_MOND = 1.2e-10          # m/s^2
pc_m = 3.0856775814913673e16
M_sun_kg = 1.98892e30

# SPARC target values (from gap9 fits)
rho_kappa_median = 4.86e-23  # kg/m^3
rho_kappa_mean   = 1.34e-20  # kg/m^3

PHI = (1 + math.sqrt(5)) / 2


# ══════════════════════════════════════════════════════════════════════════════
# GALACTIC CONSTANT SPACE — 6 domains
# ══════════════════════════════════════════════════════════════════════════════

CONSTANTS = {
    # ── Cosmological domain ──────────────────────────────────────────────
    "rho_c_cosmo_kgm3":      {"value": rho_c_cosmo,    "domain": "Cosmological"},
    "rho_m_kgm3":            {"value": rho_m,           "domain": "Cosmological"},
    "rho_b_kgm3":            {"value": rho_b,           "domain": "Cosmological"},
    "rho_L_kgm3":            {"value": rho_L,           "domain": "Cosmological"},
    "H0_si":                 {"value": H0_si,           "domain": "Cosmological"},
    "Omega_m":               {"value": Omega_m,         "domain": "Cosmological"},
    "Omega_b":               {"value": Omega_b,         "domain": "Cosmological"},
    "Omega_L":               {"value": Omega_L,         "domain": "Cosmological"},
    "Omega_c":               {"value": Omega_c,         "domain": "Cosmological"},
    "t_universe_s":          {"value": t_universe,      "domain": "Cosmological"},
    "T_CMB_K":               {"value": 2.7255,          "domain": "Cosmological"},

    # ── LQG/BRT derived domain ───────────────────────────────────────────
    "gamma_I":               {"value": gamma_I,         "domain": "LQG_BRT"},
    "alpha_k":               {"value": alpha_k,         "domain": "LQG_BRT"},
    "f_geo_1_2pi":           {"value": f_geo,           "domain": "LQG_BRT"},
    "M_star_kg":             {"value": M_star_kg,       "domain": "LQG_BRT"},
    "M_star_eV":             {"value": M_star_eV,       "domain": "LQG_BRT"},
    "rho_bounce_kgm3":       {"value": rho_bounce,      "domain": "LQG_BRT"},
    "rho_Planck_kgm3":       {"value": rho_Planck,      "domain": "LQG_BRT"},
    "l_Planck_m":            {"value": l_Planck,        "domain": "LQG_BRT"},
    "m_Planck_kg":           {"value": m_Planck,        "domain": "LQG_BRT"},
    "rho_c_over_rho_Pl":     {"value": 0.41,            "domain": "LQG_BRT"},
    "C_coefficient":         {"value": 5.77,            "domain": "LQG_BRT"},

    # ── Fundamental domain ───────────────────────────────────────────────
    "G_m3kgs2":              {"value": G,               "domain": "Fundamental"},
    "hbar_Js":               {"value": hbar,            "domain": "Fundamental"},
    "c_ms":                  {"value": c,               "domain": "Fundamental"},
    "k_B_JK":                {"value": k_B,             "domain": "Fundamental"},
    "m_p_kg":                {"value": m_p,             "domain": "Fundamental"},
    "m_e_kg":                {"value": m_e,             "domain": "Fundamental"},
    "alpha_em":              {"value": alpha_em,        "domain": "Fundamental"},
    "q_e_C":                 {"value": q_e,             "domain": "Fundamental"},

    # ── Galactic scale domain ────────────────────────────────────────────
    "a0_MOND_ms2":           {"value": a0_MOND,         "domain": "Galactic"},
    "Sigma_dagger_kgm2":     {"value": a0_MOND / (2*math.pi*G), "domain": "Galactic"},
    "M_sun_kg":              {"value": M_sun_kg,        "domain": "Galactic"},
    "kpc_m":                 {"value": pc_m * 1e3,      "domain": "Galactic"},
    "MW_virial_mass_kg":     {"value": 1.0e12 * M_sun_kg, "domain": "Galactic"},
    "MW_virial_radius_m":    {"value": 200e3 * pc_m,    "domain": "Galactic"},
    "MW_disk_scale_m":       {"value": 2.6e3 * pc_m,    "domain": "Galactic"},

    # ── Nuclear domain (for cross-scale bridges) ─────────────────────────
    "Fe56_BE_A_MeV":         {"value": 8.7903,          "domain": "Nuclear"},
    "m_p_MeV":               {"value": 938.272,         "domain": "Nuclear"},

    # ── Target: rho_kappa from SPARC ─────────────────────────────────────
    "rho_kappa_median":      {"value": rho_kappa_median, "domain": "Target"},
    "rho_kappa_mean":        {"value": rho_kappa_mean,   "domain": "Target"},

    # ── Composite derived quantities ─────────────────────────────────────
    "rho_c_x_alpha_k":       {"value": rho_c_cosmo * alpha_k, "domain": "Composite"},
    "rho_c_x_Omega_b":       {"value": rho_c_cosmo * Omega_b, "domain": "Composite"},
    "rho_c_x_Omega_m":       {"value": rho_c_cosmo * Omega_m, "domain": "Composite"},
    "rho_b_x_alpha_k":       {"value": rho_b * alpha_k,       "domain": "Composite"},
    "H0sq_over_G":           {"value": H0_si**2 / G,          "domain": "Composite"},
    "a0_over_cH0":           {"value": a0_MOND / (c * H0_si), "domain": "Composite"},
    "rho_c_x_gamma_I":       {"value": rho_c_cosmo * gamma_I, "domain": "Composite"},
    "rho_c_x_f_geo":         {"value": rho_c_cosmo * f_geo,   "domain": "Composite"},
}


# ══════════════════════════════════════════════════════════════════════════════
# SYMBOLIC TARGET LIBRARY
# ══════════════════════════════════════════════════════════════════════════════

TARGETS = {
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
    "12": 12, "26": 26, "56": 56,
    "1/alpha": 137.036, "alpha_em": alpha_em,
    "gamma_I": gamma_I, "rho_c/rho_Pl": 0.41, "C_coeff": 5.77,
    "alpha_k": 0.875, "f_geo_1/(2pi)": f_geo,
    "EPRL_Vj_exp": 2.24, "GFT_Kj_exp": 2.77,
    # Additional galactic-relevant targets
    "Omega_m": Omega_m, "Omega_b": Omega_b, "Omega_c": Omega_c,
    "6pi": 6*math.pi, "8pi": 8*math.pi, "4piG": 4*math.pi*G,
    "8piG/3": 8*math.pi*G/3,
}

TARGET_LOG10 = {n: math.log10(v) for n, v in TARGETS.items() if v > 0}


# ══════════════════════════════════════════════════════════════════════════════
# RATIO SCANNER (from gap28, proven methodology)
# ══════════════════════════════════════════════════════════════════════════════

def nearest_target(value):
    if value <= 0:
        return {"name": "N/A", "rel_error": 1.0, "log_dist": 1.0, "pow10": 0}
    log_v = math.log10(value)
    frac_v = log_v - math.floor(log_v)
    best_name, best_dist = None, 1.0
    for tname, tlog in TARGET_LOG10.items():
        tfrac = tlog - math.floor(tlog)
        d = min(abs(frac_v - tfrac), abs(frac_v - tfrac + 1), abs(frac_v - tfrac - 1))
        if d < best_dist:
            best_dist = d
            best_name = tname
    if best_name is None:
        return {"name": "N/A", "rel_error": 1.0, "log_dist": 1.0, "pow10": 0}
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


def domain_graph(matches):
    edges = defaultdict(int)
    for m in matches:
        if m["cross_domain"]:
            key = tuple(sorted([m["domain_a"], m["domain_b"]]))
            edges[key] += 1
    all_domains = set()
    for (d1, d2) in edges:
        all_domains.add(d1)
        all_domains.add(d2)
    if not all_domains:
        return all_domains, edges, False
    visited = set()
    queue = [next(iter(all_domains))]
    while queue:
        node = queue.pop(0)
        if node in visited:
            continue
        visited.add(node)
        for (d1, d2) in edges:
            if d1 == node and d2 not in visited:
                queue.append(d2)
            elif d2 == node and d1 not in visited:
                queue.append(d1)
    return all_domains, edges, (visited == all_domains)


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


# ══════════════════════════════════════════════════════════════════════════════
# PHASE 3: REVERSE-ENGINEER CANDIDATE FORMULAS
# ══════════════════════════════════════════════════════════════════════════════

# Derivation status of each constant
DERIVATION_STATUS = {
    "rho_c_cosmo_kgm3": "DERIVED",      # 3H0^2/(8piG), all measured
    "rho_m_kgm3": "MEASURED",            # Omega_m * rho_c
    "rho_b_kgm3": "MEASURED",            # Omega_b * rho_c
    "rho_L_kgm3": "MEASURED",            # Omega_L * rho_c
    "H0_si": "MEASURED",
    "Omega_m": "MEASURED", "Omega_b": "MEASURED", "Omega_L": "MEASURED",
    "Omega_c": "MEASURED",
    "t_universe_s": "MEASURED",
    "T_CMB_K": "MEASURED",
    "gamma_I": "DERIVED",                # isolated horizon entropy
    "alpha_k": "DERIVED",                # EPRL vertex, zero free params
    "f_geo_1_2pi": "DERIVED",            # gap24 candidate, 0.99% match
    "M_star_kg": "DERIVED", "M_star_eV": "DERIVED",
    "rho_bounce_kgm3": "DERIVED", "rho_Planck_kgm3": "DERIVED",
    "l_Planck_m": "DERIVED", "m_Planck_kg": "DERIVED",
    "rho_c_over_rho_Pl": "DERIVED",
    "C_coefficient": "DERIVED",
    "G_m3kgs2": "MEASURED", "hbar_Js": "MEASURED", "c_ms": "MEASURED",
    "k_B_JK": "MEASURED", "m_p_kg": "MEASURED", "m_e_kg": "MEASURED",
    "alpha_em": "MEASURED", "q_e_C": "MEASURED",
    "a0_MOND_ms2": "PHENOMENOLOGICAL",   # not derived from any theory
    "Sigma_dagger_kgm2": "PHENOMENOLOGICAL",
    "M_sun_kg": "MEASURED",
    "kpc_m": "DEFINED", "MW_virial_mass_kg": "ESTIMATED",
    "MW_virial_radius_m": "ESTIMATED", "MW_disk_scale_m": "ESTIMATED",
    "Fe56_BE_A_MeV": "MEASURED", "m_p_MeV": "MEASURED",
    "rho_kappa_median": "TARGET", "rho_kappa_mean": "TARGET",
    "rho_c_x_alpha_k": "DERIVED+DERIVED",
    "rho_c_x_Omega_b": "DERIVED+MEASURED",
    "rho_c_x_Omega_m": "DERIVED+MEASURED",
    "rho_b_x_alpha_k": "MEASURED+DERIVED",
    "H0sq_over_G": "MEASURED+MEASURED",
    "a0_over_cH0": "PHENOMENOLOGICAL+MEASURED",
    "rho_c_x_gamma_I": "DERIVED+DERIVED",
    "rho_c_x_f_geo": "DERIVED+DERIVED",
}


def extract_rho_kappa_matches(matches):
    """Extract all ratio matches involving rho_kappa (median or mean)."""
    rk_matches = []
    for m in matches:
        expr = m["ratio_expr"]
        if "rho_kappa" in expr:
            # Parse: which constant is rho_kappa paired with?
            parts = expr.split("/")
            if len(parts) == 2:
                if "rho_kappa" in parts[0]:
                    partner = parts[1]
                    # rho_kappa / partner ~ target * 10^n
                    # => rho_kappa ~ partner * target * 10^n
                    direction = "rho_kappa = partner * target * 10^n"
                else:
                    partner = parts[0]
                    # partner / rho_kappa ~ target * 10^n
                    # => rho_kappa ~ partner / (target * 10^n)
                    direction = "rho_kappa = partner / (target * 10^n)"

                nt = nearest_target(m["value"])
                partner_status = DERIVATION_STATUS.get(partner, "UNKNOWN")

                rk_matches.append({
                    "ratio_expr": expr,
                    "partner": partner,
                    "partner_status": partner_status,
                    "partner_domain": m["domain_a"] if "rho_kappa" not in parts[0]
                                      else m["domain_b"],
                    "ratio_value": m["value"],
                    "target": m["target"],
                    "rel_error": m["rel_error"],
                    "log_dist": m["log_dist"],
                    "direction": direction,
                    "cross_domain": m["cross_domain"],
                })
    rk_matches.sort(key=lambda x: x["rel_error"])
    return rk_matches


# ══════════════════════════════════════════════════════════════════════════════
# PHASE 4: DIMENSIONAL SWEEP
# ══════════════════════════════════════════════════════════════════════════════

def dimensional_sweep():
    """Systematically try rho_kappa = rho_c * f(dimensionless derived constants).

    Since rho_kappa has units kg/m^3, and rho_c is the only fundamental density
    that's derived, we search for: rho_kappa = rho_c * product_of_dimensionless.
    """
    dimensionless = {
        "alpha_k": alpha_k,
        "gamma_I": gamma_I,
        "f_geo": f_geo,
        "Omega_m": Omega_m,
        "Omega_b": Omega_b,
        "Omega_c": Omega_c,
        "Omega_L": Omega_L,
        "alpha_em": alpha_em,
        "rho_c/rho_Pl": 0.41,
        "pi": math.pi,
        "2pi": 2*math.pi,
        "1/(2pi)": f_geo,
        "phi": PHI,
        "sqrt2": math.sqrt(2),
        "e": math.e,
    }

    target_rk = rho_kappa_median
    candidates = []

    # Single factor: rho_c * x
    for name, val in dimensionless.items():
        pred = rho_c_cosmo * val
        if pred > 0:
            err = abs(pred - target_rk) / target_rk
            candidates.append({
                "formula": f"rho_c * {name}",
                "predicted": pred,
                "rel_error": err,
                "n_factors": 1,
                "factors": [name],
            })

    # Two factors: rho_c * x * y
    dim_names = list(dimensionless.keys())
    for i in range(len(dim_names)):
        for j in range(i, len(dim_names)):
            n1, n2 = dim_names[i], dim_names[j]
            v1, v2 = dimensionless[n1], dimensionless[n2]
            pred = rho_c_cosmo * v1 * v2
            if pred > 0:
                err = abs(pred - target_rk) / target_rk
                candidates.append({
                    "formula": f"rho_c * {n1} * {n2}",
                    "predicted": pred,
                    "rel_error": err,
                    "n_factors": 2,
                    "factors": [n1, n2],
                })

    # Two factors with division: rho_c * x / y
    for i in range(len(dim_names)):
        for j in range(len(dim_names)):
            if i == j:
                continue
            n1, n2 = dim_names[i], dim_names[j]
            v1, v2 = dimensionless[n1], dimensionless[n2]
            if v2 == 0:
                continue
            pred = rho_c_cosmo * v1 / v2
            if pred > 0:
                err = abs(pred - target_rk) / target_rk
                candidates.append({
                    "formula": f"rho_c * {n1} / {n2}",
                    "predicted": pred,
                    "rel_error": err,
                    "n_factors": 2,
                    "factors": [n1, n2],
                })

    # Three factors: rho_c * x * y * z (only check if 2-factor best > 5%)
    best_2 = min((c["rel_error"] for c in candidates if c["n_factors"] <= 2),
                 default=1.0)
    if best_2 > 0.05:
        for i in range(len(dim_names)):
            for j in range(i, len(dim_names)):
                for k in range(j, len(dim_names)):
                    n1, n2, n3 = dim_names[i], dim_names[j], dim_names[k]
                    v1, v2, v3 = dimensionless[n1], dimensionless[n2], dimensionless[n3]
                    pred = rho_c_cosmo * v1 * v2 * v3
                    if pred > 0:
                        err = abs(pred - target_rk) / target_rk
                        if err < 0.10:
                            candidates.append({
                                "formula": f"rho_c * {n1} * {n2} * {n3}",
                                "predicted": pred,
                                "rel_error": err,
                                "n_factors": 3,
                                "factors": [n1, n2, n3],
                            })

    # Also try with powers: rho_c * x^n for n in [-3..3]
    for name, val in dimensionless.items():
        for power in [-3, -2, -1, 0.5, -0.5, 2, 3]:
            if val <= 0 and power != int(power):
                continue
            try:
                pred = rho_c_cosmo * val**power
                if pred > 0:
                    err = abs(pred - target_rk) / target_rk
                    if err < 0.10:
                        candidates.append({
                            "formula": f"rho_c * {name}^{power}",
                            "predicted": pred,
                            "rel_error": err,
                            "n_factors": 1,
                            "factors": [f"{name}^{power}"],
                        })
            except (ValueError, OverflowError):
                continue

    # ── Extended: use ALL density scales, not just rho_c ────────────────
    density_scales = {
        "rho_c": rho_c_cosmo,
        "rho_b": rho_b,
        "rho_m": rho_m,
        "rho_L": rho_L,
    }

    for dname, dval in density_scales.items():
        # Single factor with explicit pow10: rho_X * dimless * 10^n
        for name, val in dimensionless.items():
            for p10 in range(-6, 7):
                pred = dval * val * 10**p10
                if pred > 0:
                    err = abs(pred - target_rk) / target_rk
                    if err < 0.10:
                        candidates.append({
                            "formula": f"{dname} * {name} * 1e{p10}" if p10 != 0
                                       else f"{dname} * {name}",
                            "predicted": pred,
                            "rel_error": err,
                            "n_factors": 2 if p10 != 0 else 1,
                            "factors": [dname, name] + ([f"1e{p10}"] if p10 != 0 else []),
                        })

        # Two dimensionless factors: rho_X * a * b
        for i in range(len(dim_names)):
            for j in range(i, len(dim_names)):
                n1, n2 = dim_names[i], dim_names[j]
                v1, v2 = dimensionless[n1], dimensionless[n2]
                pred = dval * v1 * v2
                if pred > 0:
                    err = abs(pred - target_rk) / target_rk
                    if err < 0.10:
                        candidates.append({
                            "formula": f"{dname} * {n1} * {n2}",
                            "predicted": pred,
                            "rel_error": err,
                            "n_factors": 2,
                            "factors": [dname, n1, n2],
                        })

    # ── Targeted: test specific hypotheses from ratio scanner ────────────
    # The ratio scanner found rho_kappa_median / rho_L ~ (5/6) * 10^4
    # What IS 10^4 in terms of BRT constants?
    hypotheses = [
        ("rho_L * (5/6) * 1e4", rho_L * (5/6) * 1e4),
        ("rho_L * alpha_k * 1e4", rho_L * alpha_k * 1e4),
        ("rho_L * (7/8) * 1e4", rho_L * (7/8) * 1e4),
        # Could 10^4 = 1/alpha_em^2 ~ 1.88e4? Not quite. But 1/alpha_em ~ 137
        ("rho_L * 1/alpha_em", rho_L / alpha_em),
        ("rho_L * (1/alpha_em)^2", rho_L / alpha_em**2),
        # Omega_m/Omega_b ~ 6.4, and 6.4 * 10^3 ~ 10^4...
        ("rho_L * Omega_m/Omega_b * 1e3", rho_L * Omega_m/Omega_b * 1e3),
        # alpha_k / alpha_em ~ 120, so alpha_k/alpha_em * 1e2 ~ 1.2e4
        ("rho_L * alpha_k/alpha_em * 1e2", rho_L * alpha_k/alpha_em * 1e2),
        # Using rho_c instead of rho_L
        ("rho_c * Omega_L * alpha_k * 1e4", rho_c_cosmo * Omega_L * alpha_k * 1e4),
        # Directly from cosmological density ratios
        ("rho_b * pi^2 * 1e-1", rho_b * math.pi**2 * 0.1),
        ("rho_b * pi^2", rho_b * math.pi**2),
        # rho_c * Omega_b * pi^2 (from ratio scanner: rho_kappa/Omega_b ~ pi^2)
        ("rho_c * Omega_b * pi^2", rho_c_cosmo * Omega_b * math.pi**2),
        # From the gamma_I match: gamma_I / rho_kappa ~ sqrt(pi) * 1e19
        ("gamma_I / (sqrt(pi) * 1e19)", gamma_I / (math.sqrt(math.pi) * 1e19)),
        # M* bridge: rho_kappa_mean / M_star_eV ~ (1/6) * 1e13
        ("M_star_eV * (1/6) * 1e13", M_star_eV * (1/6) * 1e13),
        ("M_star_eV / (3/5)", M_star_eV / 0.6),
        # What about rho_c * f_geo * pi^2 * 1e6 (from ratio scanner)?
        ("rho_c * f_geo * pi^2 * 1e6", rho_c_cosmo * f_geo * math.pi**2 * 1e6),
    ]

    for formula_str, pred in hypotheses:
        if pred > 0:
            err = abs(pred - target_rk) / target_rk
            candidates.append({
                "formula": formula_str,
                "predicted": pred,
                "rel_error": err,
                "n_factors": formula_str.count("*") + 1,
                "factors": [formula_str],  # keep full string
            })

    candidates.sort(key=lambda x: x["rel_error"])
    return candidates


# ══════════════════════════════════════════════════════════════════════════════
# PHASE 5: SHUFFLE TEST
# ══════════════════════════════════════════════════════════════════════════════

def shuffle_test(constants, n_trials=1000, tolerance=0.005, seed=42):
    """Count rho_kappa cross-domain matches in real vs shuffled data."""
    names = list(constants.keys())
    values = np.array([constants[n]["value"] for n in names])
    domains = [constants[n]["domain"] for n in names]

    def count_rk_matches(consts):
        count = 0
        cnames = list(consts.keys())
        for i in range(len(cnames)):
            for j in range(i+1, len(cnames)):
                if "rho_kappa" not in cnames[i] and "rho_kappa" not in cnames[j]:
                    continue
                a, b = consts[cnames[i]], consts[cnames[j]]
                if a["domain"] == b["domain"]:
                    continue
                va, vb = a["value"], b["value"]
                if va <= 0 or vb <= 0:
                    continue
                for r in [va/vb, vb/va]:
                    nt = nearest_target(r)
                    if nt["log_dist"] < tolerance:
                        count += 1
        return count

    real_count = count_rk_matches(constants)

    rng = np.random.RandomState(seed)
    shuffled_counts = []
    for _ in range(n_trials):
        perm = rng.permutation(len(values))
        shuffled = {}
        for idx, n in enumerate(names):
            shuffled[n] = {"value": float(values[perm[idx]]), "domain": domains[idx]}
        shuffled_counts.append(count_rk_matches(shuffled))

    shuffled_counts = np.array(shuffled_counts)
    mean_s = float(np.mean(shuffled_counts))
    std_s = float(np.std(shuffled_counts))
    z = (real_count - mean_s) / std_s if std_s > 0 else 0.0
    p_exceed = float(np.mean(shuffled_counts >= real_count))

    return {
        "real_count": real_count,
        "shuffle_mean": round(mean_s, 2),
        "shuffle_std": round(std_s, 2),
        "z_score": round(z, 2),
        "p_value": round(p_exceed, 4),
        "n_trials": n_trials,
        "verdict": "SIGNIFICANT" if p_exceed < 0.01 else
                   "MARGINAL" if p_exceed < 0.05 else "NOT_SIGNIFICANT",
    }


# ══════════════════════════════════════════════════════════════════════════════
# PHASE 6: DERIVATION CHAIN REPORT
# ══════════════════════════════════════════════════════════════════════════════

def derivation_chain_report(candidates):
    """For each candidate, trace derivation status of inputs."""
    reports = []
    for c in candidates[:10]:  # top 10
        factors = c["factors"]
        statuses = []
        for f in factors:
            # Strip power notation
            base = f.split("^")[0]
            if base in DERIVATION_STATUS:
                statuses.append((f, DERIVATION_STATUS[base]))
            elif base in ("pi", "2pi", "1/(2pi)", "e", "phi", "sqrt2"):
                statuses.append((f, "MATHEMATICAL"))
            elif base in ("Omega_m", "Omega_b", "Omega_c", "Omega_L"):
                statuses.append((f, "MEASURED"))
            elif base in ("alpha_k", "gamma_I", "f_geo"):
                statuses.append((f, "DERIVED"))
            elif base == "alpha_em":
                statuses.append((f, "MEASURED"))
            elif base == "rho_c/rho_Pl":
                statuses.append((f, "DERIVED"))
            else:
                statuses.append((f, "UNKNOWN"))

        n_derived = sum(1 for _, s in statuses if s in ("DERIVED", "MATHEMATICAL"))
        n_total = len(statuses)

        reports.append({
            "formula": c["formula"],
            "predicted_rho_kappa": c["predicted"],
            "sparc_median": rho_kappa_median,
            "rel_error_pct": round(c["rel_error"] * 100, 3),
            "factor_statuses": statuses,
            "derivation_depth": f"{n_derived}/{n_total} inputs derived/mathematical",
            "missing_links": [f for f, s in statuses
                              if s not in ("DERIVED", "MATHEMATICAL")],
        })
    return reports


# ══════════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════════

def main():
    t0 = time.time()
    print("=" * 72)
    print("Gap 32: Geometric Pattern Matching for rho_kappa Derivation")
    print("=" * 72)
    print()

    n_const = len(CONSTANTS)
    domains_set = set(c["domain"] for c in CONSTANTS.values())
    n_domains = len(domains_set)
    print(f"Constants assembled: {n_const} across {n_domains} domains")
    print(f"Domains: {sorted(domains_set)}")
    print(f"Target: rho_kappa_median = {rho_kappa_median:.3e} kg/m^3")
    print()

    # ── Phase 2: Ratio scan ──────────────────────────────────────────────
    print("Phase 2: Pairwise ratio scan...")
    matches = scan_ratios(CONSTANTS, tolerance=0.005)
    cross_matches = [m for m in matches if m["cross_domain"]]
    print(f"  Total matches: {len(matches)}")
    print(f"  Cross-domain:  {len(cross_matches)}")
    print()

    # Connectivity
    all_dom, edges, connected = domain_graph(matches)
    print(f"  Connectivity: {'FULLY CONNECTED' if connected else 'FRAGMENTED'}")
    print(f"  Domains in graph: {len(all_dom)}")
    print(f"  Edges: {len(edges)}")
    for (d1, d2), cnt in sorted(edges.items(), key=lambda x: -x[1])[:10]:
        print(f"    {d1} <-> {d2}: {cnt} matches")
    print()

    # Glyph
    hist = target_histogram(matches)
    print("  Top targets by cross-domain hits:")
    sorted_hist = sorted(hist.items(), key=lambda x: -x[1]["cross"])
    for tname, data in sorted_hist[:15]:
        doms = sorted(data["domains"])
        print(f"    {tname:20s}: {data['total']:3d} total, {data['cross']:3d} cross  "
              f"({len(doms)} domains)")
    print()

    # ── Phase 3: rho_kappa matches ───────────────────────────────────────
    print("Phase 3: Matches involving rho_kappa...")
    rk_matches = extract_rho_kappa_matches(matches)
    print(f"  Found {len(rk_matches)} ratio matches involving rho_kappa")
    print()
    if rk_matches:
        print("  Top rho_kappa ratio matches (by rel_error):")
        for m in rk_matches[:20]:
            status_tag = m["partner_status"]
            nt_info = nearest_target(m["ratio_value"])
            pow10 = nt_info.get("pow10", "?")
            print(f"    {m['ratio_expr']:50s} ~ {m['target']:15s} "
                  f"(err={m['rel_error']*100:.2f}%, pow10={pow10}) "
                  f"[{status_tag}]")
        print()

    # ── Phase 4: Dimensional sweep ───────────────────────────────────────
    print("Phase 4: Dimensional sweep (rho_c * f(dimensionless))...")
    sweep_candidates = dimensional_sweep()
    print(f"  Tested {len(sweep_candidates)} combinations")
    print()

    # Filter to <20% error
    good_candidates = [c for c in sweep_candidates if c["rel_error"] < 0.20]
    print(f"  Candidates with <20% error: {len(good_candidates)}")
    print()
    if good_candidates:
        print("  Top candidates:")
        for c in good_candidates[:20]:
            pred = c["predicted"]
            err = c["rel_error"] * 100
            print(f"    {c['formula']:50s} = {pred:.4e}  (err={err:.2f}%)")
        print()

    # ── Phase 5: Shuffle test ────────────────────────────────────────────
    print("Phase 5: Shuffle validation (1000 permutations)...")
    shuffle_result = shuffle_test(CONSTANTS, n_trials=1000)
    print(f"  Real rho_kappa cross-domain matches: {shuffle_result['real_count']}")
    print(f"  Shuffled mean: {shuffle_result['shuffle_mean']} "
          f"+/- {shuffle_result['shuffle_std']}")
    print(f"  Z-score: {shuffle_result['z_score']}")
    print(f"  p-value: {shuffle_result['p_value']}")
    print(f"  Verdict: {shuffle_result['verdict']}")
    print()

    # ── Phase 6: Derivation chain report ─────────────────────────────────
    print("Phase 6: Derivation chain analysis...")
    chain_report = derivation_chain_report(good_candidates)
    print()
    for r in chain_report[:5]:
        print(f"  Formula: rho_kappa = {r['formula']}")
        print(f"    Predicted: {r['predicted_rho_kappa']:.4e} kg/m^3")
        print(f"    SPARC median: {r['sparc_median']:.4e} kg/m^3")
        print(f"    Relative error: {r['rel_error_pct']:.2f}%")
        print(f"    Derivation depth: {r['derivation_depth']}")
        if r["missing_links"]:
            print(f"    Missing links: {r['missing_links']}")
        print()

    # ── Summary ──────────────────────────────────────────────────────────
    elapsed = time.time() - t0
    print("=" * 72)
    print("SUMMARY")
    print("=" * 72)
    print(f"  Constants: {n_const} across {n_domains} domains")
    print(f"  Ratio matches: {len(matches)} ({len(cross_matches)} cross-domain)")
    print(f"  Connectivity: {'FULLY CONNECTED' if connected else 'FRAGMENTED'}")
    print(f"  rho_kappa matches: {len(rk_matches)}")
    print(f"  Dimensional sweep candidates (<20%): {len(good_candidates)}")
    if good_candidates:
        best = good_candidates[0]
        print(f"  BEST CANDIDATE: rho_kappa = {best['formula']}")
        print(f"    Predicted: {best['predicted']:.4e} vs SPARC: {rho_kappa_median:.4e}")
        print(f"    Error: {best['rel_error']*100:.2f}%")
    print(f"  Shuffle verdict: {shuffle_result['verdict']} "
          f"(z={shuffle_result['z_score']}, p={shuffle_result['p_value']})")
    print(f"  Runtime: {elapsed:.1f}s")
    print()

    # ── JSON output ──────────────────────────────────────────────────────
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    output = {
        "script": "gap32_rho_kappa_geometry.py",
        "status": "EXPLORATORY",
        "description": "Geometric pattern matching for rho_kappa derivation",
        "n_constants": n_const,
        "n_domains": n_domains,
        "domains": sorted(domains_set),
        "n_ratio_matches": len(matches),
        "n_cross_domain": len(cross_matches),
        "connectivity": {
            "connected": connected,
            "n_domains_in_graph": len(all_dom),
            "n_edges": len(edges),
        },
        "glyph": [
            {"target": t, "total": d["total"], "cross": d["cross"],
             "n_domains": len(d["domains"])}
            for t, d in sorted_hist[:20]
        ],
        "rho_kappa_matches": [
            {k: v for k, v in m.items()}
            for m in rk_matches[:30]
        ],
        "dimensional_sweep": {
            "n_tested": len(sweep_candidates),
            "n_under_20pct": len(good_candidates),
            "top_candidates": [
                {
                    "formula": c["formula"],
                    "predicted_rho_kappa": c["predicted"],
                    "sparc_median": rho_kappa_median,
                    "rel_error_pct": round(c["rel_error"] * 100, 3),
                    "n_factors": c["n_factors"],
                }
                for c in good_candidates[:20]
            ],
        },
        "shuffle_test": shuffle_result,
        "derivation_chain": [
            {
                "formula": r["formula"],
                "predicted_rho_kappa": r["predicted_rho_kappa"],
                "rel_error_pct": r["rel_error_pct"],
                "derivation_depth": r["derivation_depth"],
                "missing_links": r["missing_links"],
            }
            for r in chain_report[:10]
        ],
        "runtime_s": round(elapsed, 1),
    }

    out_path = RESULTS_DIR / "gap32_rho_kappa_geometry.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"Results written to {out_path}")

    return output


if __name__ == "__main__":
    main()
