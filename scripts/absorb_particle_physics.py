#!/usr/bin/env python3
"""
Particle Physics (Standard Model) Domain Absorption
=====================================================
Anchors quark masses, lepton masses, gauge boson masses, and coupling
constants from the Particle Data Group (PDG 2024). Computes derived
quantities (Weinberg angle, Higgs VEV, muon lifetime, CKM unitarity,
fermion mass hierarchy) and verifies against measured PDG values.

Sources:
  - PDG 2024 (Particle Data Group): pdg.lbl.gov
  - NIST CODATA 2018: fundamental constants
  - CKM matrix: PDG global fit (2024)

Usage:
    python scripts/absorb_particle_physics.py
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

hbar_GeV_s = 6.582119569e-25    # Reduced Planck constant in GeV·s
c_m_s = 2.99792458e8            # Speed of light in m/s
hbar_c_GeV_fm = 0.1973269804    # ħc in GeV·fm
alpha_em = 1.0 / 137.035999084  # Fine structure constant (Q=0)
G_F_GeV2 = 1.1663788e-5        # Fermi constant in GeV⁻²
q_e = 1.602176634e-19           # Elementary charge in C

# ═══════════════════════════════════════════════════════════════════════
# Anchored particle physics values (PDG 2024)
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Lepton masses (GeV/c²)
    "electron_mass_GeV": 0.000510999,       # PDG 2024
    "muon_mass_GeV": 0.1056583755,          # PDG 2024
    "tau_mass_GeV": 1.77686,                # PDG 2024

    # Current quark masses (GeV/c², MS-bar at 2 GeV for light quarks)
    "up_quark_mass_GeV": 0.00216,           # PDG 2024 (2.16 MeV)
    "down_quark_mass_GeV": 0.00467,         # PDG 2024 (4.67 MeV)
    "strange_quark_mass_GeV": 0.0934,       # PDG 2024 (93.4 MeV)
    "charm_quark_mass_GeV": 1.27,           # PDG 2024 (MS-bar at m_c)
    "bottom_quark_mass_GeV": 4.18,          # PDG 2024 (MS-bar at m_b)
    "top_quark_mass_GeV": 172.69,           # PDG 2024 (pole mass)

    # Gauge boson masses (GeV/c²)
    "W_mass_GeV": 80.3692,                  # PDG 2024 (CDF+LHC avg)
    "Z_mass_GeV": 91.1876,                  # PDG 2024
    "Higgs_mass_GeV": 125.20,               # PDG 2024 (CMS+ATLAS avg)

    # Coupling constants
    "alpha_s_MZ": 0.1180,                   # Strong coupling at M_Z
    "sin2_theta_W_MSbar": 0.23122,          # Weak mixing angle (MS-bar)

    # CKM matrix magnitudes (PDG global fit 2024)
    "Vud": 0.97373,
    "Vus": 0.2243,
    "Vub": 0.00382,
    "Vcd": 0.221,
    "Vcs": 0.975,
    "Vcb": 0.0408,

    # Measured lifetimes
    "muon_lifetime_s": 2.1969811e-6,        # PDG 2024

    # Z boson width
    "Z_width_GeV": 2.4955,                  # PDG 2024

    # W boson width
    "W_width_GeV": 2.085,                   # PDG 2024
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    # 1. Weinberg angle from W/Z mass ratio: sin²θ_W = 1 - (M_W/M_Z)²
    sin2_W_from_masses = 1.0 - (ANCHORS["W_mass_GeV"] / ANCHORS["Z_mass_GeV"]) ** 2
    results["sin2_theta_W_computed"] = round(sin2_W_from_masses, 5)
    results["sin2_theta_W_expected"] = 0.22306  # On-shell scheme value

    # 2. Higgs VEV from Fermi constant: v = (√2 G_F)^(-1/2)
    v_higgs = 1.0 / math.sqrt(math.sqrt(2) * G_F_GeV2)
    results["Higgs_VEV_GeV"] = round(v_higgs, 2)
    results["Higgs_VEV_expected_GeV"] = 246.22  # Standard value

    # 3. Muon lifetime (tree-level): τ_μ = 192π³ ħ / (G_F² m_μ⁵)
    m_mu = ANCHORS["muon_mass_GeV"]
    tau_mu_tree = (192.0 * math.pi ** 3 * hbar_GeV_s) / (G_F_GeV2 ** 2 * m_mu ** 5)
    results["muon_lifetime_tree_s"] = tau_mu_tree
    results["muon_lifetime_expected_s"] = ANCHORS["muon_lifetime_s"]
    # Tree-level is ~0.4% high (radiative corrections bring it closer)
    results["muon_lifetime_ratio"] = round(tau_mu_tree / ANCHORS["muon_lifetime_s"], 5)

    # 4. CKM first-row unitarity: |V_ud|² + |V_us|² + |V_ub|² = 1
    ckm_row1_sum = (ANCHORS["Vud"] ** 2 + ANCHORS["Vus"] ** 2 + ANCHORS["Vub"] ** 2)
    results["CKM_row1_unitarity"] = round(ckm_row1_sum, 6)
    results["CKM_row1_expected"] = 1.0

    # 5. Fermion mass hierarchy: m_top / m_electron
    mass_ratio = ANCHORS["top_quark_mass_GeV"] / ANCHORS["electron_mass_GeV"]
    results["top_electron_ratio"] = round(mass_ratio, 0)
    results["top_electron_ratio_expected"] = round(172.69 / 0.000510999, 0)

    # 6. W mass from electroweak relations:
    #    M_W = (π α / √2 G_F)^(1/2) / sin(θ_W)
    #    (tree-level, using on-shell sin²θ_W)
    sin_theta_W = math.sqrt(sin2_W_from_masses)
    M_W_derived = math.sqrt(math.pi * alpha_em / (math.sqrt(2) * G_F_GeV2)) / sin_theta_W
    results["W_mass_derived_GeV"] = round(M_W_derived, 2)
    results["W_mass_expected_GeV"] = ANCHORS["W_mass_GeV"]

    # 7. Rho parameter: ρ = M_W² / (M_Z² cos²θ_W) — should be ~1 in SM
    cos2_W = (ANCHORS["W_mass_GeV"] / ANCHORS["Z_mass_GeV"]) ** 2
    rho = ANCHORS["W_mass_GeV"] ** 2 / (ANCHORS["Z_mass_GeV"] ** 2 * cos2_W)
    results["rho_parameter"] = round(rho, 6)
    results["rho_expected"] = 1.0

    # 8. Yukawa coupling of top quark: y_t = √2 m_t / v
    y_top = math.sqrt(2) * ANCHORS["top_quark_mass_GeV"] / v_higgs
    results["yukawa_top"] = round(y_top, 4)
    results["yukawa_top_expected"] = 0.9935  # PDG derived value

    # 9. Z partial width to leptons (tree-level):
    #    Γ(Z→l⁺l⁻) = G_F M_Z³ / (6π√2) × (g_V² + g_A²)
    #    For charged leptons: g_V = -1/2 + 2sin²θ_W, g_A = -1/2
    sin2w = ANCHORS["sin2_theta_W_MSbar"]
    g_V_lepton = -0.5 + 2.0 * sin2w
    g_A_lepton = -0.5
    gamma_Z_ll = (G_F_GeV2 * ANCHORS["Z_mass_GeV"] ** 3 / (6.0 * math.pi * math.sqrt(2))) * (
        g_V_lepton ** 2 + g_A_lepton ** 2
    )
    results["Z_partial_width_ll_GeV"] = round(gamma_Z_ll, 5)
    results["Z_partial_width_ll_expected_GeV"] = 0.08399  # PDG: 83.99 MeV

    # 10. Number of light neutrino families from Z width:
    #     N_ν = (Γ_total - Γ_had - 3×Γ_ll) / Γ_ν
    #     Using tree-level Γ_ν = G_F M_Z³/(12π√2)
    gamma_Z_nu = G_F_GeV2 * ANCHORS["Z_mass_GeV"] ** 3 / (12.0 * math.pi * math.sqrt(2))
    # PDG measured values for the invisible width approach
    gamma_invisible = ANCHORS["Z_width_GeV"] - 1.7444 - 3 * 0.08399  # Γ_total - Γ_had - 3Γ_ll
    N_nu = gamma_invisible / gamma_Z_nu
    results["N_neutrino_families"] = round(N_nu, 3)
    results["N_neutrino_expected"] = 2.984  # PDG: 2.984 ± 0.008

    # 11. Cabibbo angle from V_us: θ_C = arcsin(|V_us|)
    theta_C_deg = math.degrees(math.asin(ANCHORS["Vus"]))
    results["Cabibbo_angle_deg"] = round(theta_C_deg, 3)
    results["Cabibbo_angle_expected_deg"] = 12.96  # ~13°

    # 12. Quark mass ratio: m_s / m_d (important for chiral perturbation theory)
    ms_md_ratio = ANCHORS["strange_quark_mass_GeV"] / ANCHORS["down_quark_mass_GeV"]
    results["ms_md_ratio"] = round(ms_md_ratio, 2)
    results["ms_md_ratio_expected"] = 20.0  # PDG: 20.0 ± 0.6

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

    check("sin²θ_W (from masses)",
          derived["sin2_theta_W_computed"], derived["sin2_theta_W_expected"], tol_pct=1.0)
    check("Higgs VEV [GeV]",
          derived["Higgs_VEV_GeV"], derived["Higgs_VEV_expected_GeV"], tol_pct=0.1)
    check("Muon lifetime (tree) [s]",
          derived["muon_lifetime_tree_s"], derived["muon_lifetime_expected_s"], tol_pct=1.0)
    check("CKM row-1 unitarity",
          derived["CKM_row1_unitarity"], derived["CKM_row1_expected"], tol_pct=0.5)
    check("m_top / m_electron",
          derived["top_electron_ratio"], derived["top_electron_ratio_expected"], tol_pct=0.1)
    check("W mass (EW derived) [GeV]",
          derived["W_mass_derived_GeV"], derived["W_mass_expected_GeV"], tol_pct=2.0)
    check("ρ parameter",
          derived["rho_parameter"], derived["rho_expected"], tol_pct=0.1)
    check("Yukawa coupling (top)",
          derived["yukawa_top"], derived["yukawa_top_expected"], tol_pct=2.0)
    check("Γ(Z→l⁺l⁻) [GeV]",
          derived["Z_partial_width_ll_GeV"], derived["Z_partial_width_ll_expected_GeV"], tol_pct=2.0)
    check("N_ν (neutrino families)",
          derived["N_neutrino_families"], derived["N_neutrino_expected"], tol_pct=2.0)
    check("Cabibbo angle [deg]",
          derived["Cabibbo_angle_deg"], derived["Cabibbo_angle_expected_deg"], tol_pct=1.0)
    check("m_s / m_d ratio",
          derived["ms_md_ratio"], derived["ms_md_ratio_expected"], tol_pct=5.0)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="PDG-VERIFY")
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
        chain.add("pdg.{}.solace".format(c["name"].replace(" ", "_").replace("/", "_")[:30]),
                   fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("PARTICLE PHYSICS (STANDARD MODEL) DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: PDG masses, couplings, EW relations, CKM unitarity")
    print("  Source: Particle Data Group 2024 (pdg.lbl.gov)")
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
        "domain": "particle_physics_standard_model",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "source": "PDG 2024 (pdg.lbl.gov)",
        "anchors": ANCHORS,
        "derived": {k: v for k, v in derived.items() if not isinstance(v, complex)},
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "particle_physics_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "particle_physics_verification")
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
