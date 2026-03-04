#!/usr/bin/env python3
"""
Black Hole Thermodynamics Domain Absorption
=============================================
Anchors fundamental constants and derives Hawking temperature, Bekenstein
entropy, Schwarzschild radius, luminosity, evaporation time, and surface
gravity. Cross-checks against textbook values (Hawking 1974, Bekenstein 1973).

This domain is fully derived from anchored constants — no free parameters.
BRT connection: bounded drift eliminates the singularity, implying information
is compressed rather than destroyed.

Sources:
  - Hawking, S.W. (1974) Nature 248, 30-31
  - Bekenstein, J.D. (1973) Phys. Rev. D 7, 2333
  - NIST CODATA 2018: fundamental constants
  - Misner, Thorne & Wheeler (1973): Gravitation

Usage:
    python scripts/absorb_black_hole_thermo.py
"""

import json
import math
import sys
from pathlib import Path
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.solace import SolaceBlock, SolaceChain

ROOT = Path(__file__).resolve().parent.parent

# ═══════════════════════════════════════════════════════════════════════
# Fundamental constants (NIST CODATA 2018)
# ═══════════════════════════════════════════════════════════════════════

G = 6.67430e-11             # Gravitational constant in m³/(kg·s²)
c = 2.99792458e8            # Speed of light in m/s
hbar = 1.054571817e-34      # Reduced Planck constant in J·s
k_B = 1.380649e-23          # Boltzmann constant in J/K
sigma_SB = 5.670374419e-8   # Stefan-Boltzmann constant in W/(m²·K⁴)
M_sun = 1.98892e30          # Solar mass in kg
pi = math.pi

# Planck units (derived)
l_P = math.sqrt(hbar * G / c ** 3)     # Planck length
m_P = math.sqrt(hbar * c / G)          # Planck mass
t_P = math.sqrt(hbar * G / c ** 5)     # Planck time
T_P = m_P * c ** 2 / k_B               # Planck temperature

# ═══════════════════════════════════════════════════════════════════════
# Anchored values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Fundamental constants
    "G_m3_kg_s2": G,
    "c_m_s": c,
    "hbar_Js": hbar,
    "k_B_JK": k_B,
    "sigma_SB_W_m2K4": sigma_SB,
    "M_sun_kg": M_sun,

    # Planck units (derived from CODATA)
    "Planck_length_m": l_P,
    "Planck_mass_kg": m_P,
    "Planck_time_s": t_P,
    "Planck_temperature_K": T_P,

    # Reference BH masses for verification
    "BH_1Msun_kg": M_sun,
    "BH_10Msun_kg": 10 * M_sun,

    # Known result: Schwarzschild radius of the Sun (textbook)
    "Schwarzschild_Sun_m": 2953.25,  # 2GM☉/c² ≈ 2953 m

    # Known result: Hawking temperature of 1 M☉ BH
    "Hawking_T_1Msun_K": 6.17e-8,   # ~62 nK (textbook value)

    # Known result: Bekenstein entropy of 1 M☉ BH
    "Bekenstein_S_1Msun_kB": 1.05e77,  # ~10⁷⁷ k_B

    # Known result: evaporation time of 1 M☉ BH
    "evap_time_1Msun_yr": 2.1e67,    # ~2×10⁶⁷ years (Page 1976)
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    M = M_sun  # Reference: 1 solar mass black hole

    # 1. Schwarzschild radius: r_s = 2GM/c²
    r_s = 2 * G * M / c ** 2
    results["Schwarzschild_radius_m"] = round(r_s, 2)
    results["Schwarzschild_expected_m"] = ANCHORS["Schwarzschild_Sun_m"]

    # 2. Hawking temperature: T_H = ħc³ / (8πGMk_B)
    T_H = hbar * c ** 3 / (8 * pi * G * M * k_B)
    results["Hawking_temp_K"] = T_H
    results["Hawking_temp_expected_K"] = ANCHORS["Hawking_T_1Msun_K"]

    # 3. Bekenstein-Hawking entropy: S/k_B = c³A / (4Għ)
    #    where A = 4πr_s² = 16πG²M²/c⁴
    A_horizon = 4 * pi * r_s ** 2
    S_BH_kB = c ** 3 * A_horizon / (4 * G * hbar)  # In units of k_B
    results["Bekenstein_entropy_kB"] = S_BH_kB
    results["Bekenstein_entropy_expected_kB"] = ANCHORS["Bekenstein_S_1Msun_kB"]

    # 4. Surface gravity: κ = c⁴ / (4GM)
    kappa = c ** 4 / (4 * G * M)
    results["surface_gravity_m_s2"] = kappa
    # Textbook: κ = c⁴/(4GM☉) ≈ 1.53 × 10¹² m/s²
    results["surface_gravity_expected_m_s2"] = c ** 4 / (4 * G * M_sun)

    # 5. Verify T_H = ħκ / (2πck_B) — consistency check
    T_H_from_kappa = hbar * kappa / (2 * pi * c * k_B)
    results["T_H_from_kappa_K"] = T_H_from_kappa
    results["T_H_from_kappa_expected_K"] = T_H  # Should be identical

    # 6. Hawking luminosity: L = ħc⁶ / (15360πG²M²)
    L_H = hbar * c ** 6 / (15360 * pi * G ** 2 * M ** 2)
    results["Hawking_luminosity_W"] = L_H
    # Textbook: ~9.0 × 10⁻²⁹ W for 1 M☉
    results["Hawking_luminosity_expected_W"] = 9.0e-29

    # 7. Evaporation time: t_evap = 5120πG²M³ / (ħc⁴)
    t_evap = 5120 * pi * G ** 2 * M ** 3 / (hbar * c ** 4)
    t_evap_yr = t_evap / (365.25 * 24 * 3600)
    results["evap_time_yr"] = t_evap_yr
    results["evap_time_expected_yr"] = ANCHORS["evap_time_1Msun_yr"]

    # 8. Planck unit verification: l_P = √(ħG/c³)
    l_P_computed = math.sqrt(hbar * G / c ** 3)
    results["Planck_length_m"] = l_P_computed
    results["Planck_length_expected_m"] = 1.616255e-35  # NIST CODATA

    # 9. Planck mass: m_P = √(ħc/G)
    m_P_computed = math.sqrt(hbar * c / G)
    results["Planck_mass_kg"] = m_P_computed
    results["Planck_mass_expected_kg"] = 2.176434e-8  # NIST CODATA

    # 10. Entropy scaling: S ∝ M² — check ratio for 10 M☉ vs 1 M☉
    M10 = 10 * M_sun
    r_s_10 = 2 * G * M10 / c ** 2
    A_10 = 4 * pi * r_s_10 ** 2
    S_10 = c ** 3 * A_10 / (4 * G * hbar)
    ratio_S = S_10 / S_BH_kB
    results["entropy_10M_1M_ratio"] = round(ratio_S, 1)
    results["entropy_ratio_expected"] = 100.0  # S ∝ M², so 10² = 100

    # 11. Temperature scaling: T_H ∝ 1/M — check ratio
    T_10 = hbar * c ** 3 / (8 * pi * G * M10 * k_B)
    ratio_T = T_H / T_10
    results["temp_1M_10M_ratio"] = round(ratio_T, 1)
    results["temp_ratio_expected"] = 10.0  # T ∝ 1/M

    # 12. First law consistency: dM = (κ/8πG) dA = T dS
    #     Check: T_H × (dS/dM) = c² (energy conservation)
    #     S = k_B × 4πGM²/(ħc), so dS/dM = k_B × 8πGM/(ħc)
    #     T × dS/dM = [ħc³/(8πGMk_B)] × [k_B × 8πGM/(ħc)] = c²
    dS_dM = 8 * pi * G * M * k_B / (hbar * c)  # J/(K·kg)
    first_law_check = T_H * dS_dM  # Should equal c² in m²/s²
    results["first_law_c2"] = first_law_check
    results["first_law_c2_expected"] = c ** 2

    return results


# ═══════════════════════════════════════════════════════════════════════
# Verification
# ═══════════════════════════════════════════════════════════════════════

def verify_results(derived):
    checks = []

    def check(name, computed, expected, tol_pct=2.0):
        rel_err = abs(computed - expected) / abs(expected) if expected != 0 else abs(computed)
        passed = rel_err < tol_pct / 100.0
        detail = "{:.6g} vs {:.6g} (Δ={:.2%})".format(computed, expected, rel_err)
        checks.append({"name": name, "computed": computed, "expected": expected,
                        "passed": passed, "detail": detail})
        return passed

    check("Schwarzschild radius [m]",
          derived["Schwarzschild_radius_m"], derived["Schwarzschild_expected_m"], tol_pct=0.5)
    check("Hawking temperature [K]",
          derived["Hawking_temp_K"], derived["Hawking_temp_expected_K"], tol_pct=2.0)
    check("Bekenstein entropy [k_B]",
          derived["Bekenstein_entropy_kB"], derived["Bekenstein_entropy_expected_kB"], tol_pct=5.0)
    check("T_H consistency (κ route)",
          derived["T_H_from_kappa_K"], derived["T_H_from_kappa_expected_K"], tol_pct=0.001)
    check("Hawking luminosity [W]",
          derived["Hawking_luminosity_W"], derived["Hawking_luminosity_expected_W"], tol_pct=10.0)
    check("Evaporation time [yr]",
          derived["evap_time_yr"], derived["evap_time_expected_yr"], tol_pct=5.0)
    check("Planck length [m]",
          derived["Planck_length_m"], derived["Planck_length_expected_m"], tol_pct=0.01)
    check("Planck mass [kg]",
          derived["Planck_mass_kg"], derived["Planck_mass_expected_kg"], tol_pct=0.01)
    check("Entropy scaling (S∝M²)",
          derived["entropy_10M_1M_ratio"], derived["entropy_ratio_expected"], tol_pct=0.1)
    check("Temperature scaling (T∝1/M)",
          derived["temp_1M_10M_ratio"], derived["temp_ratio_expected"], tol_pct=0.1)
    check("First law (TdS/dM = c²)",
          derived["first_law_c2"], derived["first_law_c2_expected"], tol_pct=0.001)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="BHTHERMO-VERIFY")
    author_fields = {
        "AUTHOR": "Stu Art", "ORCID": "0009-0004-8489-0449",
        "ORCID_URI": "https://orcid.org/0009-0004-8489-0449",
        "AUTHOR_GITHUB": "WpOpenClaw",
    }

    for c in checks:
        fields = {
            "EVENT": "CLAIM_VERIFICATION",
            "CLAIM": c["name"],
            "STATUS": "PASS" if c["passed"] else "FAIL",
            "DETAIL": c["detail"],
        }
        fields.update(author_fields)
        chain.add("bh.{}.solace".format(c["name"].replace(" ", "_").replace("/", "_")[:30]),
                   fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("BLACK HOLE THERMODYNAMICS DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Hawking radiation, Bekenstein entropy, BH mechanics")
    print("  Sources: Hawking (1974), Bekenstein (1973), NIST CODATA 2018")
    print()

    derived = compute_derived()
    checks = verify_results(derived)

    all_pass = True
    for c in checks:
        status = "PASS" if c["passed"] else "FAIL"
        if not c["passed"]:
            all_pass = False
        print("  [{:4s}] {:<30s} {}".format(status, c["name"], c["detail"]))

    n_pass = sum(1 for c in checks if c["passed"])
    drift = 1.0 - n_pass / len(checks)
    print()
    print("  Result: {}/{} checks passed".format(n_pass, len(checks)))
    print("  DRIFT SCORE: {:.1%}".format(drift))

    chain = build_chain(derived, checks)
    valid, errors = chain.verify_all()
    print("  Chain: {} ({} blocks, {})".format(
        chain.chain_id, len(chain.blocks), "VALID" if valid else "BROKEN"))

    # Save
    output = {
        "domain": "black_hole_thermodynamics",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "Hawking, S.W. (1974) Nature 248, 30-31",
            "Bekenstein, J.D. (1973) Phys. Rev. D 7, 2333",
            "NIST CODATA 2018",
        ],
        "anchors": ANCHORS,
        "derived": {k: v for k, v in derived.items()},
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "black_hole_thermo_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "black_hole_thermo_verification")
    print("  Saved: {}".format(out_path))

    print()
    print("=" * 70)
    if drift == 0 and valid:
        print("DOMAIN ABSORPTION: SUCCESS — drift-zero, chain valid")
    else:
        print("DOMAIN ABSORPTION: {}/{} passed, drift {:.1%}".format(n_pass, len(checks), drift))
    print("=" * 70)

    return 0 if (drift == 0 and valid) else 1


if __name__ == "__main__":
    sys.exit(main())
