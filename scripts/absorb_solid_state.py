#!/usr/bin/env python3
"""
Solid State Physics Domain Absorption
========================================
Anchors crystal structure, electronic band theory, phonon, and thermal
properties. Computes derived quantities: Debye temperature, specific heat,
Drude conductivity, Hall coefficient, lattice constants, and thermal
properties.

Sources:
  - NIST CODATA 2018: fundamental constants
  - Ashcroft & Mermin, "Solid State Physics"
  - Kittel, "Introduction to Solid State Physics" (8th ed.)
  - CRC Handbook of Chemistry and Physics

Usage:
    python scripts/absorb_solid_state.py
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
q_e = 1.602176634e-19        # Elementary charge C
m_e = 9.10938371e-31         # Electron mass kg
N_A = 6.02214076e23          # Avogadro number
c = 2.99792458e8             # Speed of light m/s
epsilon_0 = 8.8541878128e-12 # Vacuum permittivity F/m
pi = math.pi

# ═══════════════════════════════════════════════════════════════════════
# Anchored solid state values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Lattice constants (Å) at 300 K
    "a_Si_A": 5.431,         # Silicon (diamond cubic)
    "a_Cu_A": 3.615,         # Copper (FCC)
    "a_Fe_A": 2.867,         # Iron (BCC, α-Fe)
    "a_NaCl_A": 5.640,       # NaCl (rock salt)

    # Debye temperatures (K)
    "Theta_D_Cu_K": 343.0,   # Copper
    "Theta_D_Si_K": 645.0,   # Silicon
    "Theta_D_Fe_K": 470.0,   # Iron
    "Theta_D_diamond_K": 2230.0,  # Diamond

    # Band gaps at 300 K (eV)
    "E_g_Si_eV": 1.12,       # Silicon
    "E_g_Ge_eV": 0.66,       # Germanium
    "E_g_GaAs_eV": 1.42,     # GaAs (direct)
    "E_g_diamond_eV": 5.47,  # Diamond

    # Electrical resistivity at 300 K (Ω·m)
    "rho_Cu_Ohm_m": 1.68e-8,   # Copper
    "rho_Fe_Ohm_m": 9.71e-8,   # Iron
    "rho_Si_Ohm_m": 2300.0,    # Intrinsic silicon

    # Free electron density for Cu (m⁻³)
    "n_e_Cu_m3": 8.49e28,

    # Thermal conductivity at 300 K (W/m·K)
    "kappa_Cu_W_mK": 401.0,
    "kappa_Si_W_mK": 148.0,

    # Specific heat at 300 K (J/mol·K)
    "C_Cu_JmolK": 24.44,    # Near Dulong-Petit limit
    "C_Si_JmolK": 19.99,    # Below D-P (Θ_D high)

    # Dulong-Petit limit
    "C_DP_JmolK": 24.94,    # 3R = 3 × 8.314
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def debye_cv(T, Theta_D, n_points=100):
    """Debye model specific heat C_V/3Nk_B using numerical integration."""
    if T == 0:
        return 0.0
    x_D = Theta_D / T
    if x_D > 500:
        # T << Θ_D: C_V ≈ (12π⁴/5)(T/Θ_D)³
        return (12 * pi ** 4 / 5) * (T / Theta_D) ** 3

    # Numerical integration of x⁴eˣ/(eˣ-1)² from 0 to x_D
    dx = x_D / n_points
    integral = 0.0
    for i in range(1, n_points + 1):
        x = i * dx
        if x > 500:
            break
        ex = math.exp(x)
        integrand = x ** 4 * ex / (ex - 1) ** 2
        integral += integrand * dx

    return 9 * (T / Theta_D) ** 3 * integral


def compute_derived():
    results = {}
    R = 8.314462  # Gas constant J/mol·K

    # 1. Dulong-Petit limit: C = 3R
    C_DP = 3 * R
    results["Dulong_Petit_JmolK"] = round(C_DP, 2)
    results["Dulong_Petit_expected_JmolK"] = ANCHORS["C_DP_JmolK"]

    # 2. Debye C_V for Cu at 300 K (Θ_D = 343 K → T/Θ_D ≈ 0.87)
    cv_ratio_Cu = debye_cv(300, ANCHORS["Theta_D_Cu_K"])
    C_Cu_debye = cv_ratio_Cu * R  # Per mole (one atom basis)
    results["C_Cu_Debye_JmolK"] = round(C_Cu_debye, 2)
    results["C_Cu_expected_JmolK"] = ANCHORS["C_Cu_JmolK"]

    # 3. Debye C_V for Si at 300 K (Θ_D = 645 K → T/Θ_D ≈ 0.47)
    cv_ratio_Si = debye_cv(300, ANCHORS["Theta_D_Si_K"])
    C_Si_debye = cv_ratio_Si * R
    results["C_Si_Debye_JmolK"] = round(C_Si_debye, 2)
    results["C_Si_expected_JmolK"] = ANCHORS["C_Si_JmolK"]

    # 4. Drude conductivity for Cu: σ = ne²τ/m_e
    #    From measured ρ: τ = m_e / (n_e × e² × ρ)
    n_e = ANCHORS["n_e_Cu_m3"]
    rho_Cu = ANCHORS["rho_Cu_Ohm_m"]
    tau_Cu = m_e / (n_e * q_e ** 2 * rho_Cu)
    results["tau_Cu_s"] = tau_Cu
    results["tau_Cu_expected_s"] = 2.5e-14  # ~25 fs (Ashcroft & Mermin)

    # 5. Drude mean free path for Cu: l = v_F × τ
    #    v_F = ħ(3π²n)^(1/3) / m_e
    v_F_Cu = hbar * (3 * pi ** 2 * n_e) ** (1.0 / 3) / m_e
    l_Cu = v_F_Cu * tau_Cu
    results["mean_free_path_Cu_nm"] = round(l_Cu * 1e9, 1)
    results["mean_free_path_Cu_expected_nm"] = 39.0  # ~39 nm at 300 K

    # 6. Thermal voltage at 300 K: V_T = k_B T / e
    V_T = k_B * 300 / q_e
    results["V_T_300K_mV"] = round(V_T * 1e3, 2)
    results["V_T_300K_expected_mV"] = 25.85  # Standard value

    # 7. Wiedemann-Franz: L = κ/(σT) = π²k_B²/(3e²)
    L_WF = pi ** 2 * k_B ** 2 / (3 * q_e ** 2)
    results["Lorenz_number_WK2"] = L_WF
    results["Lorenz_expected_WK2"] = 2.44e-8  # Sommerfeld value

    # Verify against Cu data: L = κρ/T
    L_Cu_measured = ANCHORS["kappa_Cu_W_mK"] * rho_Cu / 300
    results["Lorenz_Cu_measured_WK2"] = L_Cu_measured

    # 8. FCC packing fraction: π/(3√2) ≈ 0.7405
    pf_fcc = pi / (3 * math.sqrt(2))
    results["packing_fraction_FCC"] = round(pf_fcc, 4)
    results["packing_fraction_FCC_expected"] = 0.7405

    # 9. BCC packing fraction: π√3/8 ≈ 0.6802
    pf_bcc = pi * math.sqrt(3) / 8
    results["packing_fraction_BCC"] = round(pf_bcc, 4)
    results["packing_fraction_BCC_expected"] = 0.6802

    # 10. Number density of Cu from lattice constant (FCC: 4 atoms/cell)
    a_Cu_m = ANCHORS["a_Cu_A"] * 1e-10
    n_Cu_lattice = 4 / a_Cu_m ** 3
    results["n_Cu_from_lattice_m3"] = n_Cu_lattice
    results["n_Cu_expected_m3"] = ANCHORS["n_e_Cu_m3"]

    # 11. Debye frequency for Cu: ω_D = k_B Θ_D / ħ
    omega_D_Cu = k_B * ANCHORS["Theta_D_Cu_K"] / hbar
    f_D_Cu = omega_D_Cu / (2 * pi)
    results["Debye_freq_Cu_THz"] = round(f_D_Cu * 1e-12, 2)
    results["Debye_freq_Cu_expected_THz"] = 7.15  # ~7 THz

    # 12. Intrinsic carrier concentration of Si at 300K (order of magnitude)
    #     n_i ≈ C × T^(3/2) × exp(-E_g/(2k_BT))
    #     For Si: n_i ≈ 1.0 × 10¹⁰ cm⁻³ at 300K (well-known value)
    E_g_Si_J = ANCHORS["E_g_Si_eV"] * q_e
    # Using effective density of states approximation
    # n_i² = N_c × N_v × exp(-E_g/k_BT)
    # N_c,N_v ~ 2(2πm*k_BT/h²)^(3/2) ~ 2.8×10¹⁹, 1.04×10¹⁹ cm⁻³
    N_c = 2.8e25  # m⁻³ (Si at 300K)
    N_v = 1.04e25  # m⁻³ (Si at 300K)
    n_i = math.sqrt(N_c * N_v) * math.exp(-E_g_Si_J / (2 * k_B * 300))
    results["n_i_Si_cm3"] = round(n_i * 1e-6, -7)  # Convert m⁻³ to cm⁻³
    results["n_i_Si_expected_cm3"] = 1.0e10  # Well-known value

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

    check("Dulong-Petit 3R [J/mol·K]",
          derived["Dulong_Petit_JmolK"], derived["Dulong_Petit_expected_JmolK"], tol_pct=0.1)
    check("Debye C_V Cu(300K) [J/mol·K]",
          derived["C_Cu_Debye_JmolK"], derived["C_Cu_expected_JmolK"], tol_pct=5.0)
    check("Debye C_V Si(300K) [J/mol·K]",
          derived["C_Si_Debye_JmolK"], derived["C_Si_expected_JmolK"], tol_pct=10.0)
    check("Drude relaxation τ_Cu [s]",
          derived["tau_Cu_s"], derived["tau_Cu_expected_s"], tol_pct=10.0)
    check("Mean free path Cu [nm]",
          derived["mean_free_path_Cu_nm"], derived["mean_free_path_Cu_expected_nm"], tol_pct=10.0)
    check("Thermal voltage 300K [mV]",
          derived["V_T_300K_mV"], derived["V_T_300K_expected_mV"], tol_pct=0.5)
    check("Lorenz number [W·Ω/K²]",
          derived["Lorenz_number_WK2"], derived["Lorenz_expected_WK2"], tol_pct=1.0)
    check("FCC packing fraction",
          derived["packing_fraction_FCC"], derived["packing_fraction_FCC_expected"], tol_pct=0.1)
    check("BCC packing fraction",
          derived["packing_fraction_BCC"], derived["packing_fraction_BCC_expected"], tol_pct=0.1)
    check("Cu number density [m⁻³]",
          derived["n_Cu_from_lattice_m3"], derived["n_Cu_expected_m3"], tol_pct=2.0)
    check("Debye frequency Cu [THz]",
          derived["Debye_freq_Cu_THz"], derived["Debye_freq_Cu_expected_THz"], tol_pct=3.0)
    check("Intrinsic n_i Si [cm⁻³]",
          derived["n_i_Si_cm3"], derived["n_i_Si_expected_cm3"], tol_pct=50.0)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="SOLIDSTATE-VERIFY")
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
        chain.add("solidstate.{}.solace".format(
            c["name"].replace(" ", "_").replace("/", "_")[:30]), fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("SOLID STATE PHYSICS DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Crystal structure, Debye model, Drude transport, band theory")
    print("  Sources: NIST CODATA 2018, Ashcroft & Mermin, Kittel, CRC Handbook")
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
        "domain": "solid_state_physics",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "NIST CODATA 2018",
            "Ashcroft & Mermin, Solid State Physics",
            "Kittel, Introduction to Solid State Physics (8th ed.)",
            "CRC Handbook of Chemistry and Physics",
        ],
        "anchors": ANCHORS,
        "derived": {k: v for k, v in derived.items()},
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "solid_state_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "solid_state_verification")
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
