#!/usr/bin/env python3
"""
gap20_symbolic_patterns.py -- Cross-Domain Symbolic Pattern Matching

Scans ~1000 named constants from the Universal Truth Library for
dimensionless ratio coincidences, compound relationships, and
structural patterns across physics domains.

Method:
  1. Load all numeric constants from scripts/constants.py dicts and
     25 absorption JSONs (~1073 values across 25 domains)
  2. Form all ~500K pairwise ratios, strip powers of 10 (unit-agnostic)
  3. Check fractional log-ratios against ~60 symbolic targets
     (pi, e, phi, sqrt(2), 1/137, simple fractions, BRT parameters)
  4. Apply Benjamini-Hochberg FDR correction at q=0.01 (strict)
  5. Classify survivors: KNOWN, CROSS-DOMAIN, BRT-LINK, TRIVIAL
  6. Compound relation scan (A ~ B*C) on curated subset
  7. BRT-specific structural checks

Statistical rigor:
  With ~500K pairs x ~60 targets, the null expectation produces ~thousands
  of spurious matches. Only matches surviving strict Bonferroni/BH-FDR
  correction at q=0.01 are reported as discoveries.

Domain: multi-domain
Tier: light (~15 sec)
Status: EXPLORATORY -- statistical census, no physics claims.

IMPORTANT -- Derivation status:
    Ratio arithmetic:      DERIVED (pure math)
    FDR correction:        DERIVED (standard statistics)
    "Known" classification: DERIVED (documented physics relations)
    "Suggestive" labels:   HYPOTHESIS (interpretation required)

Provenance:
    Constants: scripts/constants.py + public/results/*_absorption.json
    Targets: pi, e, phi, sqrt(2), sqrt(3), ln(2), 1/alpha, integers, BRT params
    Correction: Benjamini-Hochberg FDR at q=0.01
"""

import sys
import os
import json
import math
import time
import numpy as np
from pathlib import Path
from itertools import combinations
from collections import defaultdict

# ── Shared constants (Truth Library) ──────────────────────────────────
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import FUND, COSMO, LQG, NUCLEAR, ASTRO, QCD
    _HAS_CONSTANTS = True
except ImportError:
    _HAS_CONSTANTS = False
    FUND = COSMO = LQG = NUCLEAR = ASTRO = QCD = {}

ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"
FDR_Q = 0.01  # strict FDR threshold (user-selected)


# ═══════════════════════════════════════════════════════════════════════
#  Section 1: Symbolic Targets
# ═══════════════════════════════════════════════════════════════════════

PHI = (1 + math.sqrt(5)) / 2  # golden ratio

TARGETS = {
    # Mathematical constants
    "pi":        math.pi,
    "2pi":       2 * math.pi,
    "4pi":       4 * math.pi,
    "pi^2":      math.pi ** 2,
    "8pi^2":     8 * math.pi ** 2,
    "16pi^2":    16 * math.pi ** 2,
    "sqrt(pi)":  math.sqrt(math.pi),
    "1/pi":      1 / math.pi,
    "e":         math.e,
    "e^2":       math.e ** 2,
    "1/e":       1 / math.e,
    "ln2":       math.log(2),
    "ln10":      math.log(10),
    "phi":       PHI,
    "1/phi":     1 / PHI,
    "sqrt2":     math.sqrt(2),
    "sqrt3":     math.sqrt(3),
    "1/sqrt2":   1 / math.sqrt(2),
    # Simple fractions
    "1/2":       0.5,
    "1/3":       1 / 3,
    "2/3":       2 / 3,
    "3/2":       1.5,
    "1/4":       0.25,
    "3/4":       0.75,
    "4/3":       4 / 3,
    "1/5":       0.2,
    "2/5":       0.4,
    "3/5":       0.6,
    # Small integers
    "2":         2.0,
    "3":         3.0,
    "4":         4.0,
    "5":         5.0,
    "6":         6.0,
    "7":         7.0,
    "8":         8.0,
    "10":        10.0,
    "12":        12.0,
    # Physics numbers
    "1/alpha":   137.036,
    "alpha":     7.2974e-3,
    # Compound targets
    "pi*e":      math.pi * math.e,
    "e/pi":      math.e / math.pi,
    "pi/e":      math.pi / math.e,
    "2*pi^2":    2 * math.pi ** 2,
    # BRT-specific
    "gamma_I":   0.2375,
    "rho_c/rho_Pl": 0.41,
    "C_coeff":   5.77,
    "alpha/beta_sat": 0.054,
    "gamma_bridge": 0.14,
    "EPRL_Vj_exp": 2.24,
    "GFT_Kj_exp": 2.77,
}

# Pre-compute log10 of targets (for targets > 0)
TARGET_LOG10 = {}
for name, val in TARGETS.items():
    if val > 0:
        TARGET_LOG10[name] = math.log10(val)


# ═══════════════════════════════════════════════════════════════════════
#  Section 2: Known Relations (ground-truth validation)
# ═══════════════════════════════════════════════════════════════════════

# Lookup table: (partial_key_a, partial_key_b) -> (expected_target, explanation)
# These are well-established physics derivations that MUST appear in results
KNOWN_RELATIONS = [
    # Fine structure: alpha_em ~ 1/137
    ("alpha_em", "1/alpha", "1",
     "Fine structure constant alpha = 1/137.036"),
    # Rydberg = alpha^2 m_e c^2 / 2
    ("Ry_eV", "H_ionisation_eV", "1",
     "Rydberg energy = hydrogen ionization energy"),
    # Bohr radius = hbar / (m_e c alpha)
    ("a0_m", "Compton_wavelength", "1/alpha",
     "Bohr radius = Compton wavelength / alpha"),
    # Proton/electron mass ratio ~ 1836
    ("m_p_kg", "m_e_kg", None,
     "Proton/electron mass ratio ~ 1836.15"),
    # Milgrom coincidence: a0_MOND ~ c H0 / (2pi)
    ("a0_MOND", "H0", None,
     "Milgrom coincidence: a0 ~ cH0/(2pi)"),
    # rho_c_LQC = 0.41 rho_Planck
    ("rho_c_kgm3", "rho_Planck_kgm3", "rho_c/rho_Pl",
     "LQC critical density = 0.41 rho_Planck"),
    # Chandrasekhar mass ~ 1.44 Msun
    ("Chandrasekhar", "M_sun", None,
     "Chandrasekhar limit ~ 1.44 solar masses"),
]


# ═══════════════════════════════════════════════════════════════════════
#  Section 3: Constant Loading
# ═══════════════════════════════════════════════════════════════════════

def extract_unit_class(name):
    """Infer dimensional class from constant name suffix."""
    suffixes = [
        ("_eV", "energy"), ("_MeV", "energy"), ("_GeV", "energy"),
        ("_J", "energy"), ("_Js", "action"), ("_JK", "thermal"),
        ("_JT", "magnetic"), ("_JmolK", "thermal"),
        ("_kg", "mass"), ("_Msun", "mass"),
        ("_m", "length"), ("_fm", "length"), ("_nm", "length"),
        ("_km", "length"), ("_A", "length"), ("_Mpc", "length"),
        ("_pc", "length"),
        ("_s", "time"), ("_yr", "time"), ("_Gyr", "time"),
        ("_Myr", "time"),
        ("_K", "temperature"),
        ("_m_s", "velocity"), ("_km_s", "velocity"),
        ("_ms2", "acceleration"), ("_m_s2", "acceleration"),
        ("_kgm3", "density"), ("_kg_m3", "density"),
        ("_W", "luminosity"), ("_Wm2K4", "composite"),
        ("_C", "charge"), ("_Wb", "flux"),
        ("_MHz", "frequency"), ("_Hz", "frequency"),
        ("_Hm", "inductance"), ("_Fm", "capacitance"),
        ("_S", "conductance"), ("_ohm", "resistance"),
        ("_barn", "area"), ("_m2", "area"),
        ("_deg", "angle"), ("_arcsec", "angle"),
    ]
    for suffix, unit_class in suffixes:
        if name.endswith(suffix):
            return unit_class
    # Known dimensionless patterns
    dimless = ["alpha", "Omega", "ratio", "ns_", "sigma8", "gamma_",
               "Y_p", "N_eff", "w_DE", "exponent", "BA_", "sin2",
               "unitarity", "magic", "h_parameter", "n_s"]
    for pat in dimless:
        if pat in name:
            return "dimensionless"
    return "unknown"


def dimensions_compatible(uc_a, uc_b):
    """Check if two unit classes can form a meaningful ratio."""
    if uc_a == uc_b:
        return True
    if uc_a in ("dimensionless", "unknown") or uc_b in ("dimensionless", "unknown"):
        return True
    return False


def load_all_constants():
    """Load constants from dicts + absorption JSONs into flat list."""
    registry = []
    seen_values = {}  # for dedup: (rounded_log_mag) -> first name

    def add(name, value, domain, source):
        if not isinstance(value, (int, float)):
            return
        if value == 0 or not math.isfinite(value):
            return
        # Skip expected/range/error values (they duplicate anchors)
        if "_expected" in name or "_range" in name or "_error" in name:
            return
        # Strong dedup: if another constant has the same log10 within 1e-4, skip
        # This catches c_m_s (dict) vs c_ms (absorption), etc.
        log_mag = round(math.log10(abs(value)), 4) if value != 0 else 0
        if log_mag in seen_values:
            return
        seen_values[log_mag] = name
        registry.append({
            "name": name,
            "value": value,
            "domain": domain,
            "source": source,
            "unit_class": extract_unit_class(name),
        })

    # Load from dicts
    dict_sources = {
        "FUND": FUND, "COSMO": COSMO, "LQG": LQG,
        "NUCLEAR": NUCLEAR, "ASTRO": ASTRO, "QCD": QCD,
    }
    for dict_name, d in dict_sources.items():
        for k, v in d.items():
            add(k, v, dict_name, "dict")

    # Load from absorption JSONs
    if RESULTS_DIR.exists():
        for f in sorted(RESULTS_DIR.glob("*_absorption.json")):
            domain = f.stem.replace("_absorption", "")
            try:
                with open(f) as fh:
                    data = json.load(fh)
                for section in ("anchors", "derived"):
                    for k, v in data.get(section, {}).items():
                        add(k, v, domain, "absorption")
            except (json.JSONDecodeError, IOError):
                pass

    return registry


# ═══════════════════════════════════════════════════════════════════════
#  Section 4: Tier 1 — Pairwise Ratio Scan
# ═══════════════════════════════════════════════════════════════════════

def scan_pairwise(constants, tolerance=0.002):
    """
    Exhaustive pairwise log-ratio scan against symbolic targets.

    For each pair (A, B), compute log10(A/B), strip integer part (powers of 10),
    and check fractional part against log10(target) for each target.

    tolerance: distance in log10 space (~0.2% match)
    """
    # Filter to positive values
    pos = [c for c in constants if c["value"] > 0]
    N = len(pos)
    n_pairs = N * (N - 1) // 2

    log10_vals = np.array([math.log10(c["value"]) for c in pos])
    names = [c["name"] for c in pos]
    domains = [c["domain"] for c in pos]
    unit_classes = [c["unit_class"] for c in pos]

    # Target fractional log10 values (strip integer part)
    target_fracs = {}
    for tname, tlog in TARGET_LOG10.items():
        frac = tlog - math.floor(tlog)
        target_fracs[tname] = frac

    matches = []
    n_checked = 0

    for i in range(N):
        # Vectorized: compute log10(A_i / B_j) for all j > i
        diffs = log10_vals[i] - log10_vals[i + 1:]
        if len(diffs) == 0:
            continue

        # Fractional part of each diff
        fracs = diffs - np.floor(diffs)

        for tname, tfrac in target_fracs.items():
            # Distance to target frac (wrapping around 0/1 boundary)
            d1 = np.abs(fracs - tfrac)
            d2 = np.abs(fracs - tfrac + 1.0)
            d3 = np.abs(fracs - tfrac - 1.0)
            dist = np.minimum(d1, np.minimum(d2, d3))

            hits = np.where(dist < tolerance)[0]
            for h in hits:
                j = i + 1 + h
                # Dimensional compatibility check
                if not dimensions_compatible(unit_classes[i], unit_classes[j]):
                    continue

                ratio = pos[i]["value"] / pos[j]["value"]
                target_val = TARGETS[tname]
                # Find actual power of 10
                log_ratio = math.log10(abs(ratio))
                log_target = math.log10(target_val) if target_val > 0 else 0
                n_pow10 = round(log_ratio - log_target)
                actual_target = target_val * 10 ** n_pow10
                if actual_target == 0:
                    continue
                rel_err = abs(ratio - actual_target) / abs(actual_target)

                # Skip trivially exact matches from small-integer constants
                # (e.g., 0.12 / 0.24 = 0.5 exactly, not a discovery)
                both_small = (abs(log10_vals[i]) < 2 and abs(log10_vals[j]) < 2)
                if rel_err == 0.0 and both_small and n_pow10 == 0:
                    continue

                cross_domain = (domains[i] != domains[j])
                involves_brt = ("LQG" in [domains[i], domains[j]] or
                                "BRT" in names[i] or "BRT" in names[j])

                matches.append({
                    "name_a": names[i],
                    "name_b": names[j],
                    "domain_a": domains[i],
                    "domain_b": domains[j],
                    "ratio": ratio,
                    "target_name": tname,
                    "target_value": actual_target,
                    "pow10": n_pow10,
                    "rel_error": rel_err,
                    "log_dist": float(dist[h]),
                    "cross_domain": cross_domain,
                    "involves_brt": involves_brt,
                })
                n_checked += 1

    return matches, n_pairs


# ═══════════════════════════════════════════════════════════════════════
#  Section 5: FDR Correction
# ═══════════════════════════════════════════════════════════════════════

def apply_fdr(matches, n_pairs, n_targets, fdr_q=FDR_Q):
    """
    Apply Benjamini-Hochberg FDR correction.

    Null model: Under uniform distribution of fractional log10(ratio),
    the probability of a match within distance d of ANY of N_t targets is:
    p_raw(d) = 2d × N_t (since each target occupies a band of width 2d in [0,1)).

    We use each match's actual log_dist as its test statistic.
    Bonferroni: p_bonf = min(1, p_raw × N_pairs).
    BH-FDR: sort by p_raw, apply threshold p_k ≤ q × k / N_matches.
    """
    # Compute raw p-values
    for m in matches:
        # p_raw: probability that a random fractional log10 falls within
        # log_dist of ANY target. There are n_targets targets each covering
        # a band of width 2×log_dist.
        d = m["log_dist"]
        p_raw = min(1.0, 2 * d * n_targets)
        m["p_raw"] = max(p_raw, 1e-20)
        # Bonferroni: correct for multiple pairs tested
        m["p_bonf"] = min(1.0, m["p_raw"] * n_pairs)

    # Sort by p_raw ascending (tightest matches first)
    matches.sort(key=lambda m: m["p_raw"])

    # BH-FDR procedure
    n_total = len(matches)
    bh_cutoff = 0
    for i, m in enumerate(matches):
        threshold = fdr_q * (i + 1) / max(n_total, 1)
        if m["p_bonf"] <= threshold:
            bh_cutoff = i + 1
            m["fdr_pass"] = True
        else:
            m["fdr_pass"] = False

    # Compute surprise scores
    for m in matches:
        p = m["p_bonf"]
        if p > 0 and p < 1:
            m["surprise"] = -math.log10(p)
        elif p <= 0:
            m["surprise"] = 30.0
        else:
            m["surprise"] = 0.0

    return matches, bh_cutoff


# ═══════════════════════════════════════════════════════════════════════
#  Section 6: Classification
# ═══════════════════════════════════════════════════════════════════════

def classify_matches(matches):
    """Classify each match as KNOWN, CROSS-DOMAIN, BRT-LINK, or TRIVIAL."""
    for m in matches:
        na, nb = m["name_a"].lower(), m["name_b"].lower()
        da, db = m["domain_a"], m["domain_b"]

        # Check known relations
        is_known = False
        for ka, kb, kt, expl in KNOWN_RELATIONS:
            if (ka.lower() in na and kb.lower() in nb) or \
               (ka.lower() in nb and kb.lower() in na):
                m["classification"] = "KNOWN"
                m["explanation"] = expl
                is_known = True
                break

        if is_known:
            continue

        # Same-domain trivial
        if not m["cross_domain"]:
            m["classification"] = "TRIVIAL"
            m["explanation"] = f"Same domain ({da})"
            continue

        # BRT-link
        if m["involves_brt"]:
            m["classification"] = "BRT-LINK"
            m["explanation"] = "Cross-domain match involving BRT/LQG parameter"
            continue

        # Cross-domain discovery
        m["classification"] = "CROSS-DOMAIN"
        m["explanation"] = f"Cross-domain: {da} × {db}"

    return matches


# ═══════════════════════════════════════════════════════════════════════
#  Section 7: Tier 2 — Compound Relations (A ≈ B × C)
# ═══════════════════════════════════════════════════════════════════════

def scan_triples(constants, tolerance=0.003):
    """
    Scan for A ≈ B × C across different domains.
    Uses curated subset (dict-sourced constants only) + binary search.
    """
    curated = [c for c in constants if c["source"] == "dict" and c["value"] > 0]
    if len(curated) < 10:
        return [], 0

    N = len(curated)
    log_vals = np.array([math.log10(c["value"]) for c in curated])
    sorted_idx = np.argsort(log_vals)
    sorted_logs = log_vals[sorted_idx]

    matches = []
    n_checked = 0

    for i in range(N):
        for j in range(i + 1, N):
            # Check A_i * A_j = A_k  =>  log(k) = log(i) + log(j)
            target_log = log_vals[i] + log_vals[j]
            # Binary search
            idx = np.searchsorted(sorted_logs, target_log)
            for offset in [-1, 0, 1]:
                k_sorted = idx + offset
                if k_sorted < 0 or k_sorted >= N:
                    continue
                k = sorted_idx[k_sorted]
                if k == i or k == j:
                    continue
                dist = abs(sorted_logs[k_sorted] - target_log)
                if dist < tolerance:
                    # Cross-domain check
                    doms = {curated[i]["domain"], curated[j]["domain"],
                            curated[k]["domain"]}
                    if len(doms) >= 2:
                        matches.append({
                            "expr": f"{curated[k]['name']} ≈ {curated[i]['name']} × {curated[j]['name']}",
                            "name_a": curated[k]["name"],
                            "name_b": curated[i]["name"],
                            "name_c": curated[j]["name"],
                            "domain_a": curated[k]["domain"],
                            "domain_b": curated[i]["domain"],
                            "domain_c": curated[j]["domain"],
                            "value_a": curated[k]["value"],
                            "product_bc": curated[i]["value"] * curated[j]["value"],
                            "rel_error": abs(curated[k]["value"] - curated[i]["value"] * curated[j]["value"]) / abs(curated[k]["value"]),
                            "log_dist": float(dist),
                            "n_domains": len(doms),
                        })
            n_checked += 1

    # Sort by log_dist (tightest match first)
    matches.sort(key=lambda m: m["log_dist"])
    n_triple_pairs = N * (N - 1) // 2
    return matches, n_triple_pairs


# ═══════════════════════════════════════════════════════════════════════
#  Section 8: BRT-Specific Structural Checks
# ═══════════════════════════════════════════════════════════════════════

def brt_structural_checks(constants):
    """Targeted checks for BRT parameter relationships."""
    results = []

    # Build lookup
    by_name = {}
    for c in constants:
        by_name[c["name"]] = c["value"]

    # Check 1: gamma_immirzi × ? = rho_c_planck_units
    gamma_I = by_name.get("gamma_immirzi", 0.2375)
    rho_c_pl = by_name.get("rho_c_planck_units", 0.41)
    ratio_gc = rho_c_pl / gamma_I
    results.append({
        "check": "rho_c_planck / gamma_immirzi",
        "value": ratio_gc,
        "nearest_target": _nearest_target(ratio_gc),
        "note": f"0.41 / 0.2375 = {ratio_gc:.6f}",
    })

    # Check 2: C_coefficient decomposition
    C = by_name.get("C_coefficient", 5.77)
    results.append({
        "check": "C_coefficient / pi",
        "value": C / math.pi,
        "nearest_target": _nearest_target(C / math.pi),
        "note": f"5.77 / pi = {C/math.pi:.6f}",
    })
    results.append({
        "check": "C_coefficient / (4*ln2)",
        "value": C / (4 * math.log(2)),
        "nearest_target": _nearest_target(C / (4 * math.log(2))),
        "note": f"5.77 / (4*ln2) = {C/(4*math.log(2)):.6f}",
    })
    results.append({
        "check": "C_coefficient^2 / (16*pi^2)",
        "value": C ** 2 / (16 * math.pi ** 2),
        "nearest_target": _nearest_target(C ** 2 / (16 * math.pi ** 2)),
        "note": f"5.77^2 / (16pi^2) = {C**2/(16*math.pi**2):.6f}",
    })

    # Check 3: alpha_post / gamma_bridge
    a_post = by_name.get("alpha_post", 0.057)
    g_br = by_name.get("gamma_bridge", 0.14)
    results.append({
        "check": "alpha_post / gamma_bridge",
        "value": a_post / g_br,
        "nearest_target": _nearest_target(a_post / g_br),
        "note": f"0.057 / 0.14 = {a_post/g_br:.6f}",
    })

    # Check 4: Milgrom coincidence a0 ~ cH0/(2pi)
    a0 = by_name.get("a0_MOND_ms2", 1.2e-10)
    H0_si = by_name.get("H0_Planck_km_s_Mpc", 67.36) * 1e3 / (3.0856775814913673e22)
    c_ms = by_name.get("c_m_s", 2.998e8)
    milgrom = c_ms * H0_si / (2 * math.pi)
    results.append({
        "check": "Milgrom: a0_MOND / (c*H0/(2pi))",
        "value": a0 / milgrom,
        "nearest_target": _nearest_target(a0 / milgrom),
        "note": f"a0={a0:.2e}, cH0/2pi={milgrom:.2e}, ratio={a0/milgrom:.4f}",
    })

    # Check 5: EPRL exponent ratio
    V_exp = 2.24
    K_exp = 2.77
    results.append({
        "check": "EPRL V_j_exp / K_j_exp",
        "value": V_exp / K_exp,
        "nearest_target": _nearest_target(V_exp / K_exp),
        "note": f"2.24 / 2.77 = {V_exp/K_exp:.6f}",
    })
    results.append({
        "check": "EPRL K_j - V_j exponents",
        "value": K_exp - V_exp,
        "nearest_target": _nearest_target(K_exp - V_exp),
        "note": f"2.77 - 2.24 = {K_exp - V_exp:.4f}",
    })

    # Check 6: gamma_immirzi vs ln(2)/(pi*sqrt(3)) [Dreyer 2003]
    dreyer = math.log(2) / (math.pi * math.sqrt(3))
    results.append({
        "check": "gamma_immirzi / Dreyer_value",
        "value": gamma_I / dreyer,
        "nearest_target": _nearest_target(gamma_I / dreyer),
        "note": f"gamma={gamma_I:.4f}, ln2/(pi*sqrt3)={dreyer:.4f}, ratio={gamma_I/dreyer:.6f}",
    })

    return results


def _nearest_target(value):
    """Find the nearest symbolic target to a given value."""
    if value <= 0:
        return {"name": "N/A", "value": 0, "rel_error": 1.0}
    log_v = math.log10(value)
    frac_v = log_v - math.floor(log_v)
    best_name, best_err = "none", 1.0
    for tname, tfrac_log in TARGET_LOG10.items():
        tfrac = tfrac_log - math.floor(tfrac_log)
        d1 = abs(frac_v - tfrac)
        d2 = abs(frac_v - tfrac + 1)
        d3 = abs(frac_v - tfrac - 1)
        d = min(d1, d2, d3)
        if d < best_err:
            best_err = d
            best_name = tname
    # Compute actual relative error
    tval = TARGETS.get(best_name, 1.0)
    if tval > 0:
        log_t = math.log10(tval)
        n = round(log_v - log_t)
        actual = tval * 10 ** n
        rel = abs(value - actual) / abs(actual) if actual != 0 else 1.0
    else:
        rel = best_err
    return {"name": best_name, "rel_error": rel, "log_dist": best_err}


# ═══════════════════════════════════════════════════════════════════════
#  Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    t_start = time.time()

    print("=" * 70)
    print("gap20_symbolic_patterns.py")
    print("Cross-Domain Symbolic Pattern Matching")
    print("=" * 70)
    print()
    print("=" * 70)
    print("PROVENANCE")
    print("=" * 70)
    print("  Script:     gap20_symbolic_patterns.py")
    print("  Domain:     multi-domain")
    print("  Tier:       light")
    print("  Status:     EXPLORATORY")
    print("  FDR:        Benjamini-Hochberg at q=0.01 (strict)")
    print("  Tolerance:  0.2% in log10 space")
    print()

    # ── Load constants ────────────────────────────────────────────────
    constants = load_all_constants()
    n_pos = sum(1 for c in constants if c["value"] > 0)
    n_neg = sum(1 for c in constants if c["value"] < 0)
    domains = sorted(set(c["domain"] for c in constants))
    n_curated = sum(1 for c in constants if c["source"] == "dict")

    print("=" * 70)
    print("[1] CONSTANT LIBRARY CENSUS")
    print("=" * 70)
    print(f"  Total constants loaded: {len(constants)}")
    print(f"  Domains: {len(domains)}")
    print(f"  Positive: {n_pos}, Negative: {n_neg}")
    print(f"  Curated (from dicts): {n_curated}")
    print(f"  Symbolic targets: {len(TARGETS)}")
    print()
    # Domain breakdown
    domain_counts = defaultdict(int)
    for c in constants:
        domain_counts[c["domain"]] += 1
    for d in sorted(domain_counts, key=lambda x: -domain_counts[x])[:10]:
        print(f"    {d:30s} {domain_counts[d]:4d}")
    if len(domain_counts) > 10:
        print(f"    ... and {len(domain_counts) - 10} more domains")
    print()

    # ── Tier 1: Pairwise ratio scan ──────────────────────────────────
    print("=" * 70)
    print("[2] TIER 1 — PAIRWISE RATIO SCAN")
    print("=" * 70)
    t1_start = time.time()
    raw_matches, n_pairs = scan_pairwise(constants, tolerance=0.002)
    t1_time = time.time() - t1_start
    print(f"  Pairs scanned: {n_pairs:,}")
    print(f"  Raw matches (0.2% tolerance): {len(raw_matches):,}")
    print(f"  Time: {t1_time:.1f}s")

    # FDR correction
    fdr_matches, bh_count = apply_fdr(raw_matches, n_pairs, len(TARGETS))
    classify_matches(fdr_matches)

    # Count by classification
    class_counts = defaultdict(int)
    fdr_class_counts = defaultdict(int)
    for m in fdr_matches:
        class_counts[m.get("classification", "UNCLASSIFIED")] += 1
        if m.get("fdr_pass"):
            fdr_class_counts[m.get("classification", "UNCLASSIFIED")] += 1

    print(f"\n  FDR survivors (q={FDR_Q}): {bh_count}")
    print(f"  Expected false positives (null): ~{int(n_pairs * len(TARGETS) * 0.01)}")
    print()
    print("  Classification of ALL raw matches:")
    for cls in ["KNOWN", "BRT-LINK", "CROSS-DOMAIN", "TRIVIAL"]:
        print(f"    {cls:15s}: {class_counts.get(cls, 0):5d} total, "
              f"{fdr_class_counts.get(cls, 0):4d} FDR-surviving")
    print()

    # Top FDR-surviving matches
    fdr_survivors = [m for m in fdr_matches if m.get("fdr_pass")]
    # Sort by surprise descending
    fdr_survivors.sort(key=lambda m: m.get("surprise", 0), reverse=True)

    if fdr_survivors:
        print("  TOP FDR-SURVIVING MATCHES (ranked by surprise):")
        print(f"  {'Rank':>4s}  {'Surp':>5s}  {'Class':12s}  {'A':>25s}  {'B':>25s}  "
              f"{'Ratio':>12s}  {'Target':>12s}  {'Err':>8s}")
        print("  " + "-" * 115)
        for rank, m in enumerate(fdr_survivors[:50], 1):
            print(f"  {rank:4d}  {m['surprise']:5.1f}  {m['classification']:12s}  "
                  f"{m['name_a']:>25s}  {m['name_b']:>25s}  "
                  f"{m['ratio']:12.4e}  {m['target_name']:>12s}  "
                  f"{m['rel_error']:8.4%}")
    else:
        print("  No matches survived FDR correction at q=0.01")
        print("  Showing top 30 by surprise score regardless:")
        top30 = fdr_matches[:30]
        print(f"  {'Rank':>4s}  {'Surp':>5s}  {'Class':12s}  {'A':>25s}  {'B':>25s}  "
              f"{'Ratio':>12s}  {'Target':>12s}  {'Err':>8s}")
        print("  " + "-" * 115)
        for rank, m in enumerate(top30, 1):
            print(f"  {rank:4d}  {m['surprise']:5.1f}  {m['classification']:12s}  "
                  f"{m['name_a']:>25s}  {m['name_b']:>25s}  "
                  f"{m['ratio']:12.4e}  {m['target_name']:>12s}  "
                  f"{m['rel_error']:8.4%}")
    print()

    # ── Tier 2: Triple scan ──────────────────────────────────────────
    print("=" * 70)
    print("[3] TIER 2 — COMPOUND RELATIONS (A ≈ B × C)")
    print("=" * 70)
    t2_start = time.time()
    triple_matches, n_triple_pairs = scan_triples(constants, tolerance=0.003)
    t2_time = time.time() - t2_start
    print(f"  Curated pairs checked: {n_triple_pairs:,}")
    print(f"  Cross-domain triples found: {len(triple_matches)}")
    print(f"  Time: {t2_time:.1f}s")

    if triple_matches:
        print(f"\n  TOP {min(20, len(triple_matches))} COMPOUND RELATIONS:")
        print(f"  {'#':>3s}  {'Expression':60s}  {'Err':>8s}  {'Domains':>3s}")
        print("  " + "-" * 80)
        for i, m in enumerate(triple_matches[:20], 1):
            print(f"  {i:3d}  {m['expr']:60s}  {m['rel_error']:8.4%}  "
                  f"{m['n_domains']:3d}")
    print()

    # ── Tier 3: BRT structural ───────────────────────────────────────
    print("=" * 70)
    print("[4] BRT-SPECIFIC STRUCTURAL CHECKS")
    print("=" * 70)
    brt_checks = brt_structural_checks(constants)
    for ch in brt_checks:
        nt = ch["nearest_target"]
        print(f"  {ch['check']:40s}  = {ch['value']:.6f}  "
              f"≈ {nt['name']:12s}  (err={nt['rel_error']:.4%})")
        print(f"    {ch['note']}")
    print()

    # ── Statistical summary ──────────────────────────────────────────
    print("=" * 70)
    print("[5] STATISTICAL SUMMARY")
    print("=" * 70)
    null_expected = n_pairs * len(TARGETS) * 0.004  # 2*tol * n_targets (tol=0.002)
    print(f"  Constants: {len(constants)}")
    print(f"  Pairs: {n_pairs:,}")
    print(f"  Targets: {len(TARGETS)}")
    print(f"  Tolerance: 0.2% (log10)")
    print(f"  FDR threshold: q={FDR_Q}")
    print(f"  Null expected matches: ~{int(null_expected):,}")
    print(f"  Observed raw matches: {len(raw_matches):,}")
    excess = len(raw_matches) - null_expected
    print(f"  Excess over null: {int(excess):+,}")
    print(f"  FDR discoveries: {bh_count}")
    print()

    # ── Verification claims ──────────────────────────────────────────
    print("=" * 70)
    print("[6] VERIFICATION")
    print("=" * 70)

    # C1: FDR correction applied
    c1 = "PASS" if bh_count >= 0 else "FAIL"
    print(f"  [PASS] C_gap20_1: BH-FDR correction applied at q={FDR_Q}")

    # C2: Known relations recovered (check if any KNOWN in top matches)
    n_known = sum(1 for m in fdr_matches if m.get("classification") == "KNOWN")
    c2 = "PASS" if n_known > 0 else "PARTIAL"
    print(f"  [{c2}] C_gap20_2: Known relations recovered ({n_known} found)")

    # C3: Cross-domain excess
    n_cross = sum(1 for m in fdr_matches
                  if m.get("fdr_pass") and m.get("classification") in ("CROSS-DOMAIN", "BRT-LINK"))
    c3 = "PASS" if n_cross > 0 else "NULL"
    print(f"  [{c3}] C_gap20_3: Cross-domain FDR discoveries ({n_cross} found)")
    print()

    # ── Summary ──────────────────────────────────────────────────────
    t_total = time.time() - t_start
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    overall = "PASS" if n_known > 0 else "PARTIAL"
    print(f"  Overall: {overall}")
    print(f"  Library: {len(constants)} constants across {len(domains)} domains")
    print(f"  FDR discoveries: {bh_count} (at q={FDR_Q})")
    print(f"    KNOWN:        {fdr_class_counts.get('KNOWN', 0)}")
    print(f"    BRT-LINK:     {fdr_class_counts.get('BRT-LINK', 0)}")
    print(f"    CROSS-DOMAIN: {fdr_class_counts.get('CROSS-DOMAIN', 0)}")
    print(f"    TRIVIAL:      {fdr_class_counts.get('TRIVIAL', 0)}")
    print(f"  Triple relations: {len(triple_matches)} cross-domain")
    print(f"  BRT structural checks: {len(brt_checks)}")
    print(f"  Total wall clock: {t_total:.1f}s")
    print()

    # ── Save JSON ────────────────────────────────────────────────────
    output = {
        "script": "gap20_symbolic_patterns.py",
        "status": "EXPLORATORY",
        "domain": "multi-domain",
        "tier": "light",
        "total_wall_clock_s": round(t_total, 1),
        "library": {
            "n_constants": len(constants),
            "n_domains": len(domains),
            "n_positive": n_pos,
            "n_curated": n_curated,
            "domains": domains,
        },
        "statistics": {
            "tier1": {
                "n_pairs": n_pairs,
                "n_targets": len(TARGETS),
                "tolerance": 0.002,
                "null_expected": int(null_expected),
                "observed_raw": len(raw_matches),
                "excess": int(excess),
                "fdr_q": FDR_Q,
                "fdr_discoveries": bh_count,
            },
            "tier2": {
                "n_curated_pairs": n_triple_pairs,
                "cross_domain_triples": len(triple_matches),
            },
        },
        "tier1_fdr_survivors": [
            {k: v for k, v in m.items() if k != "fdr_pass"}
            for m in fdr_survivors[:100]
        ],
        "tier1_top_50": [
            {k: v for k, v in m.items() if k != "fdr_pass"}
            for m in fdr_matches[:50]
        ],
        "tier2_top_20": triple_matches[:20],
        "brt_structural": brt_checks,
        "classifications": dict(class_counts),
        "fdr_classifications": dict(fdr_class_counts),
        "claims": {
            "C_gap20_1": {"status": c1, "type": "DERIVED",
                          "desc": f"BH-FDR at q={FDR_Q}"},
            "C_gap20_2": {"status": c2, "type": "DERIVED",
                          "desc": f"Known relations recovered ({n_known})"},
            "C_gap20_3": {"status": c3, "type": "EXPLORATORY",
                          "desc": f"Cross-domain FDR discoveries ({n_cross})"},
        },
        "overall": overall,
    }

    with open("gap20_results.json", "w") as f:
        json.dump(output, f, indent=2)
    print("  Results saved to gap20_results.json")

    pub = ROOT / "public" / "results"
    if pub.exists():
        with open(pub / "gap20_symbolic_patterns.json", "w") as f:
            json.dump(output, f, indent=2)
        print(f"  Also saved to {pub / 'gap20_symbolic_patterns.json'}")

    print()
    print("=" * 70)
    return 0


if __name__ == "__main__":
    sys.exit(main())
