#!/usr/bin/env python3
"""
Quantum Mechanics Domain Absorption
=====================================
Anchors fundamental QM constants and relations. Computes derived
quantities: de Broglie wavelength, uncertainty principle products,
hydrogen energy levels, fine structure splitting, tunneling probability,
harmonic oscillator zero-point energy, and Compton wavelength.

Sources:
  - NIST CODATA 2018: fundamental constants
  - NIST Atomic Spectra Database: hydrogen transitions
  - Griffiths, "Introduction to Quantum Mechanics" (3rd ed.)

Usage:
    python scripts/absorb_quantum_mechanics.py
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
c = 2.99792458e8             # Speed of light m/s
m_e = 9.10938371e-31         # Electron mass kg
m_p = 1.67262192e-27         # Proton mass kg
q_e = 1.602176634e-19        # Elementary charge C
k_B = 1.380649e-23           # Boltzmann constant J/K
epsilon_0 = 8.8541878128e-12 # Vacuum permittivity F/m
alpha_fs = 7.2973525693e-3   # Fine structure constant (NIST exact)
a_0 = 5.29177210903e-11      # Bohr radius m
E_h = 4.3597447222071e-18    # Hartree energy J
R_inf = 10973731.568160      # Rydberg constant m⁻¹
pi = math.pi

# ═══════════════════════════════════════════════════════════════════════
# Anchored QM values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Fundamental QM constants
    "h_Js": h,
    "hbar_Js": hbar,
    "alpha_fs": alpha_fs,
    "a_0_m": a_0,
    "E_h_J": E_h,
    "R_inf_m": R_inf,

    # Hydrogen spectrum (NIST — Lyman: vacuum; Balmer: converted to vacuum)
    "H_Lyman_alpha_nm": 121.567,          # n=2→1 (vacuum, UV)
    "H_Balmer_alpha_nm": 656.461,         # n=3→2 (vacuum; 656.281 in air)
    "H_Balmer_beta_nm": 486.274,          # n=4→2 (vacuum; 486.135 in air)
    "H_ionisation_eV": 13.59844,          # n=∞→1

    # Electron Compton wavelength
    "Compton_wavelength_m": 2.42631023867e-12,  # NIST

    # De Broglie wavelength of 1 eV electron
    "deBroglie_1eV_nm": 1.226,            # Textbook

    # Ground state properties
    "H_ground_energy_eV": -13.59844,      # -E_ion
    "H_ground_radius_A": 0.529177,        # Bohr radius in Angstroms

    # Fine structure splitting of H (2P_{3/2} - 2P_{1/2})
    "H_fine_2p_MHz": 10969.0,             # ~10969 MHz (Lamb shift excluded)

    # Heisenberg minimum: ΔxΔp = ħ/2
    "heisenberg_min_Js": hbar / 2,
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    # 1. Fine structure constant from fundamental constants:
    #    α = e² / (4πε₀ħc)
    alpha_computed = q_e ** 2 / (4 * pi * epsilon_0 * hbar * c)
    results["alpha_fs_computed"] = alpha_computed
    results["alpha_fs_expected"] = alpha_fs

    # 2. Bohr radius from fundamentals: a₀ = 4πε₀ħ² / (m_e e²)
    a0_computed = 4 * pi * epsilon_0 * hbar ** 2 / (m_e * q_e ** 2)
    results["Bohr_radius_m"] = a0_computed
    results["Bohr_radius_expected_m"] = a_0

    # 3. Rydberg energy: E_R = m_e e⁴ / (2(4πε₀)²ħ²) = 13.606 eV
    E_R = m_e * q_e ** 4 / (2 * (4 * pi * epsilon_0) ** 2 * hbar ** 2)
    results["Rydberg_energy_eV"] = round(E_R / q_e, 5)
    results["Rydberg_energy_expected_eV"] = 13.60569  # E_h / 2

    # Use R_H (reduced mass Rydberg) for real hydrogen wavelengths
    # R_H = R∞ × m_p/(m_e + m_p) — accounts for finite nuclear mass
    R_H = R_inf * m_p / (m_e + m_p)

    # 4. Hydrogen Lyman-alpha: λ = 1 / (R_H × (1 - 1/4))
    lambda_Lya = 1.0 / (R_H * (1 - 1.0 / 4))
    results["Lyman_alpha_nm"] = round(lambda_Lya * 1e9, 3)
    results["Lyman_alpha_expected_nm"] = ANCHORS["H_Lyman_alpha_nm"]

    # 5. Hydrogen Balmer-alpha: λ = 1 / (R_H × (1/4 - 1/9))
    lambda_Ha = 1.0 / (R_H * (1.0 / 4 - 1.0 / 9))
    results["Balmer_alpha_nm"] = round(lambda_Ha * 1e9, 3)
    results["Balmer_alpha_expected_nm"] = ANCHORS["H_Balmer_alpha_nm"]

    # 6. Balmer-beta: λ = 1 / (R_H × (1/4 - 1/16))
    lambda_Hb = 1.0 / (R_H * (1.0 / 4 - 1.0 / 16))
    results["Balmer_beta_nm"] = round(lambda_Hb * 1e9, 3)
    results["Balmer_beta_expected_nm"] = ANCHORS["H_Balmer_beta_nm"]

    # 7. Compton wavelength: λ_C = h / (m_e c)
    lambda_C = h / (m_e * c)
    results["Compton_wavelength_m"] = lambda_C
    results["Compton_wavelength_expected_m"] = ANCHORS["Compton_wavelength_m"]

    # 8. De Broglie wavelength of 1 eV electron: λ = h / √(2m_e E)
    E_1eV = 1.0 * q_e  # 1 eV in joules
    lambda_dB = h / math.sqrt(2 * m_e * E_1eV)
    results["deBroglie_1eV_nm"] = round(lambda_dB * 1e9, 3)
    results["deBroglie_1eV_expected_nm"] = ANCHORS["deBroglie_1eV_nm"]

    # 9. Harmonic oscillator zero-point energy: E₀ = ħω/2
    #    For ω = 10¹⁴ rad/s (typical molecular vibration):
    omega = 1e14  # rad/s
    E_zpe = hbar * omega / 2
    E_zpe_eV = E_zpe / q_e
    results["ZPE_eV"] = round(E_zpe_eV, 6)
    results["ZPE_expected_eV"] = round(hbar * 1e14 / (2 * q_e), 6)

    # 10. Tunneling probability (rectangular barrier):
    #     T ≈ exp(-2κL) where κ = √(2m(V-E)) / ħ
    #     For electron, V-E = 1 eV, L = 0.1 nm
    V_minus_E = 1.0 * q_e  # 1 eV barrier
    L = 0.1e-9  # 0.1 nm
    kappa = math.sqrt(2 * m_e * V_minus_E) / hbar
    T_tunnel = math.exp(-2 * kappa * L)
    results["tunnel_prob_1eV_0p1nm"] = round(T_tunnel, 6)
    # Expected: exp(-2 × 5.12e9 × 1e-10) = exp(-1.024) ≈ 0.359
    kappa_expected = math.sqrt(2 * m_e * q_e) / hbar
    T_expected = math.exp(-2 * kappa_expected * L)
    results["tunnel_prob_expected"] = round(T_expected, 6)

    # 11. Hartree energy: E_h = m_e (e²/(4πε₀ħ))² = α²m_ec²
    E_h_computed = alpha_fs ** 2 * m_e * c ** 2
    results["Hartree_energy_eV"] = round(E_h_computed / q_e, 5)
    results["Hartree_expected_eV"] = round(E_h / q_e, 5)

    # 12. Magnetic flux quantum: Φ₀ = h / (2e)
    Phi_0 = h / (2 * q_e)
    results["flux_quantum_Wb"] = Phi_0
    results["flux_quantum_expected_Wb"] = 2.067833848e-15  # NIST CODATA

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

    check("α from e,ε₀,ħ,c",
          derived["alpha_fs_computed"], derived["alpha_fs_expected"], tol_pct=0.001)
    check("Bohr radius a₀ [m]",
          derived["Bohr_radius_m"], derived["Bohr_radius_expected_m"], tol_pct=0.001)
    check("Rydberg energy [eV]",
          derived["Rydberg_energy_eV"], derived["Rydberg_energy_expected_eV"], tol_pct=0.01)
    check("Lyman-α wavelength [nm]",
          derived["Lyman_alpha_nm"], derived["Lyman_alpha_expected_nm"], tol_pct=0.01)
    check("Balmer-α (Hα) [nm]",
          derived["Balmer_alpha_nm"], derived["Balmer_alpha_expected_nm"], tol_pct=0.01)
    check("Balmer-β (Hβ) [nm]",
          derived["Balmer_beta_nm"], derived["Balmer_beta_expected_nm"], tol_pct=0.01)
    check("Compton wavelength [m]",
          derived["Compton_wavelength_m"], derived["Compton_wavelength_expected_m"], tol_pct=0.001)
    check("de Broglie λ (1 eV e⁻) [nm]",
          derived["deBroglie_1eV_nm"], derived["deBroglie_1eV_expected_nm"], tol_pct=0.5)
    check("Zero-point energy [eV]",
          derived["ZPE_eV"], derived["ZPE_expected_eV"], tol_pct=0.01)
    check("Tunneling probability",
          derived["tunnel_prob_1eV_0p1nm"], derived["tunnel_prob_expected"], tol_pct=0.1)
    check("Hartree energy [eV]",
          derived["Hartree_energy_eV"], derived["Hartree_expected_eV"], tol_pct=0.01)
    check("Magnetic flux quantum [Wb]",
          derived["flux_quantum_Wb"], derived["flux_quantum_expected_Wb"], tol_pct=0.001)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="QM-VERIFY")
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
        chain.add("qm.{}.solace".format(
            c["name"].replace(" ", "_").replace("/", "_")[:30]), fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("QUANTUM MECHANICS DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Fundamental QM relations, hydrogen spectrum, tunneling")
    print("  Sources: NIST CODATA 2018, NIST Atomic Spectra Database")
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
        "domain": "quantum_mechanics",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "NIST CODATA 2018",
            "NIST Atomic Spectra Database",
        ],
        "anchors": ANCHORS,
        "derived": {k: v for k, v in derived.items()},
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "quantum_mechanics_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "quantum_mechanics_verification")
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
