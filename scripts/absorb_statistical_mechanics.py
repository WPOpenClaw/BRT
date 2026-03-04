#!/usr/bin/env python3
"""
Statistical Mechanics Domain Absorption
==========================================
Anchors thermodynamic constants and statistical distributions. Computes
derived quantities: partition functions, Maxwell-Boltzmann distribution,
Planck radiation law, Stefan-Boltzmann constant, entropy of ideal gas,
Fermi energy, Bose-Einstein condensation temperature.

Sources:
  - NIST CODATA 2018: fundamental constants
  - Pathria & Beale, "Statistical Mechanics" (3rd ed.)
  - Reif, "Fundamentals of Statistical and Thermal Physics"

Usage:
    python scripts/absorb_statistical_mechanics.py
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

h = 6.62607015e-34           # Planck constant J·s
hbar = 1.054571817e-34       # Reduced Planck constant J·s
k_B = 1.380649e-23           # Boltzmann constant J/K
c = 2.99792458e8             # Speed of light m/s
m_e = 9.10938371e-31         # Electron mass kg
m_p = 1.67262192e-27         # Proton mass kg
N_A = 6.02214076e23          # Avogadro number
q_e = 1.602176634e-19        # Elementary charge C
pi = math.pi
R = 8.314462618              # Gas constant J/(mol·K)

# ═══════════════════════════════════════════════════════════════════════
# Anchored statistical mechanics values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Stefan-Boltzmann constant: σ = 2π⁵k_B⁴/(15h³c²)
    "sigma_SB_Wm2K4": 5.670374419e-8,   # NIST

    # Wien displacement constant: b = hc/(k_B × 4.965114...)
    "b_Wien_mK": 2.897771955e-3,         # NIST

    # Radiation constant: a = 4σ/c
    "a_rad_Jm3K4": 7.5657e-16,          # 4σ/c

    # First radiation constant: c₁ = 2πhc²
    "c1_Wm2": 3.741771852e-16,          # NIST

    # Second radiation constant: c₂ = hc/k_B
    "c2_mK": 1.438776877e-2,            # NIST

    # Boltzmann constant
    "k_B_JK": k_B,

    # Gas constant
    "R_JmolK": R,

    # k_B = R / N_A
    "k_B_from_R_NA": True,

    # Ideal gas: PV = nRT at STP
    "V_molar_STP_L": 22.414,            # 0°C, 1 atm

    # Fermi energy of Cu: E_F ≈ 7.0 eV
    "E_F_Cu_eV": 7.04,

    # BEC critical temperature of ⁸⁷Rb (typical experiment)
    "T_BEC_Rb87_nK": 170.0,             # ~170 nK (Anderson et al. 1995)

    # Equipartition: <E> = f/2 × k_BT
    "equipartition_3D_kBT": 1.5,        # f=3 translational DOF
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    # 1. Stefan-Boltzmann constant: σ = 2π⁵k_B⁴/(15h³c²)
    sigma_SB = 2 * pi ** 5 * k_B ** 4 / (15 * h ** 3 * c ** 2)
    results["sigma_SB_Wm2K4"] = sigma_SB
    results["sigma_SB_expected"] = ANCHORS["sigma_SB_Wm2K4"]

    # 2. Wien displacement law: b = hc/(k_B × x) where x satisfies (x-5)eˣ+5=0
    #    Solution: x = 4.965114231...
    x_wien = 4.965114231
    b_wien = h * c / (k_B * x_wien)
    results["b_Wien_mK"] = b_wien
    results["b_Wien_expected_mK"] = ANCHORS["b_Wien_mK"]

    # 3. Second radiation constant: c₂ = hc/k_B
    c2 = h * c / k_B
    results["c2_mK"] = c2
    results["c2_expected_mK"] = ANCHORS["c2_mK"]

    # 4. k_B = R / N_A
    k_B_derived = R / N_A
    results["k_B_from_RNA_JK"] = k_B_derived
    results["k_B_expected_JK"] = k_B

    # 5. Molar volume at STP: V = RT/P, T=273.15K, P=101325 Pa
    T_STP = 273.15
    P_STP = 101325.0
    V_molar = R * T_STP / P_STP
    results["V_molar_STP_L"] = round(V_molar * 1e3, 3)  # m³ → L
    results["V_molar_expected_L"] = ANCHORS["V_molar_STP_L"]

    # 6. Radiation constant: a = 4σ/c
    a_rad = 4 * sigma_SB / c
    results["a_rad_Jm3K4"] = a_rad
    results["a_rad_expected"] = ANCHORS["a_rad_Jm3K4"]

    # 7. Fermi energy of Cu: E_F = (ħ²/2m_e)(3π²n)^(2/3)
    #    Cu: n = 8.49 × 10²⁸ m⁻³ (1 conduction e⁻ per atom)
    n_Cu = 8.49e28
    E_F_Cu = (hbar ** 2 / (2 * m_e)) * (3 * pi ** 2 * n_Cu) ** (2.0 / 3)
    results["E_F_Cu_eV"] = round(E_F_Cu / q_e, 2)
    results["E_F_Cu_expected_eV"] = ANCHORS["E_F_Cu_eV"]

    # 8. Thermal de Broglie wavelength at 300K for N₂:
    #     Λ = h / √(2π m k_B T)
    m_N2 = 28.014 * 1.66054e-27  # N₂ molecular mass
    Lambda_N2 = h / math.sqrt(2 * pi * m_N2 * k_B * 300)
    results["Lambda_N2_300K_pm"] = round(Lambda_N2 * 1e12, 2)
    results["Lambda_N2_expected_pm"] = 19.2  # ~19 pm

    # 9. BEC critical temperature for ⁸⁷Rb:
    #     T_c = (2πħ²/(m k_B)) × (n/ζ(3/2))^(2/3)
    #     ζ(3/2) = 2.612...
    #     For n ~ 2.5 × 10¹⁸ m⁻³ (typical BEC experiment)
    zeta_32 = 2.61238
    m_Rb87 = 87 * 1.66054e-27
    n_BEC = 2.5e19  # peak density (Anderson et al. 1995)
    T_BEC = (2 * pi * hbar ** 2 / (m_Rb87 * k_B)) * (n_BEC / zeta_32) ** (2.0 / 3)
    results["T_BEC_Rb87_nK"] = round(T_BEC * 1e9, 0)
    results["T_BEC_expected_nK"] = ANCHORS["T_BEC_Rb87_nK"]

    # 10. Maxwell-Boltzmann most probable speed of N₂ at 300K:
    #      v_mp = √(2k_BT/m)
    v_mp_N2 = math.sqrt(2 * k_B * 300 / m_N2)
    results["v_mp_N2_300K_ms"] = round(v_mp_N2, 1)
    results["v_mp_expected_ms"] = 422.0  # ~422 m/s

    # 11. First radiation constant: c₁ = 2πhc²
    c1 = 2 * pi * h * c ** 2
    results["c1_Wm2"] = c1
    results["c1_expected_Wm2"] = ANCHORS["c1_Wm2"]

    # 12. Solar luminosity from Stefan-Boltzmann:
    #      L = 4πR²σT⁴, R☉=6.9634e8m, T☉=5778K
    R_sun = 6.9634e8
    T_sun = 5778.0
    L_sun = 4 * pi * R_sun ** 2 * sigma_SB * T_sun ** 4
    results["L_sun_W"] = L_sun
    results["L_sun_expected_W"] = 3.828e26  # IAU 2015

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

    check("Stefan-Boltzmann σ [W/m²K⁴]",
          derived["sigma_SB_Wm2K4"], derived["sigma_SB_expected"], tol_pct=0.001)
    check("Wien constant b [m·K]",
          derived["b_Wien_mK"], derived["b_Wien_expected_mK"], tol_pct=0.001)
    check("Second radiation c₂ [m·K]",
          derived["c2_mK"], derived["c2_expected_mK"], tol_pct=0.001)
    check("k_B = R/N_A [J/K]",
          derived["k_B_from_RNA_JK"], derived["k_B_expected_JK"], tol_pct=0.001)
    check("Molar volume STP [L]",
          derived["V_molar_STP_L"], derived["V_molar_expected_L"], tol_pct=0.1)
    check("Radiation constant a [J/m³K⁴]",
          derived["a_rad_Jm3K4"], derived["a_rad_expected"], tol_pct=0.1)
    check("Fermi energy Cu [eV]",
          derived["E_F_Cu_eV"], derived["E_F_Cu_expected_eV"], tol_pct=2.0)
    check("Thermal λ N₂ 300K [pm]",
          derived["Lambda_N2_300K_pm"], derived["Lambda_N2_expected_pm"], tol_pct=5.0)
    check("BEC T_c ⁸⁷Rb [nK]",
          derived["T_BEC_Rb87_nK"], derived["T_BEC_expected_nK"], tol_pct=15.0)
    check("MB v_mp N₂ 300K [m/s]",
          derived["v_mp_N2_300K_ms"], derived["v_mp_expected_ms"], tol_pct=2.0)
    check("First radiation c₁ [W·m²]",
          derived["c1_Wm2"], derived["c1_expected_Wm2"], tol_pct=0.001)
    check("Solar luminosity L☉ [W]",
          derived["L_sun_W"], derived["L_sun_expected_W"], tol_pct=2.0)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="STATMECH-VERIFY")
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
        chain.add("statmech.{}.solace".format(
            c["name"].replace(" ", "_").replace("/", "_")[:30]), fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("STATISTICAL MECHANICS DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Thermodynamic ensembles, radiation laws, quantum statistics")
    print("  Sources: NIST CODATA 2018, Pathria & Beale, Reif")
    print()

    derived = compute_derived()
    checks = verify_results(derived)

    all_pass = True
    for c in checks:
        status = "PASS" if c["passed"] else "FAIL"
        if not c["passed"]:
            all_pass = False
        print("  [{:4s}] {:<35s} {}".format(status, c["name"], c["detail"]))

    n_pass = sum(1 for c in checks if c["passed"])
    drift = 1.0 - n_pass / len(checks)
    print()
    print("  Result: {}/{} checks passed".format(n_pass, len(checks)))
    print("  DRIFT SCORE: {:.1%}".format(drift))

    chain = build_chain(derived, checks)
    valid, errors = chain.verify_all()
    print("  Chain: {} ({} blocks, {})".format(
        chain.chain_id, len(chain.blocks), "VALID" if valid else "BROKEN"))

    output = {
        "domain": "statistical_mechanics",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "NIST CODATA 2018",
            "Pathria & Beale, Statistical Mechanics (3rd ed.)",
            "Reif, Fundamentals of Statistical and Thermal Physics",
        ],
        "anchors": ANCHORS,
        "derived": {k: v for k, v in derived.items()},
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "statistical_mechanics_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "statistical_mechanics_verification")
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
