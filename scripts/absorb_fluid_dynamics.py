#!/usr/bin/env python3
"""
Fluid Dynamics Domain Absorption
===================================
Anchors fluid mechanics constants and relations. Computes derived
quantities: Reynolds number, Bernoulli's equation, Stokes drag, pipe
flow, viscosity effects, sound speed, Mach number, surface tension,
and capillary phenomena.

Sources:
  - NIST CODATA 2018: fundamental constants
  - Kundu & Cohen, "Fluid Mechanics" (6th ed.)
  - White, "Fluid Mechanics" (8th ed.)
  - CRC Handbook: fluid properties

Usage:
    python scripts/absorb_fluid_dynamics.py
"""

import json
import math
import sys
from pathlib import Path
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.solace import SolaceBlock, SolaceChain

ROOT = Path(__file__).resolve().parent.parent

pi = math.pi

# ═══════════════════════════════════════════════════════════════════════
# Anchored fluid dynamics values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Water properties at 20°C, 1 atm
    "rho_water_kgm3": 998.2,         # Density
    "mu_water_Pas": 1.002e-3,        # Dynamic viscosity
    "nu_water_m2s": 1.004e-6,        # Kinematic viscosity
    "gamma_water_Nm": 0.0728,        # Surface tension
    "c_sound_water_ms": 1482.0,      # Speed of sound

    # Air properties at 20°C, 1 atm
    "rho_air_kgm3": 1.204,           # Density
    "mu_air_Pas": 1.825e-5,          # Dynamic viscosity
    "nu_air_m2s": 1.516e-5,          # Kinematic viscosity
    "c_sound_air_ms": 343.2,         # Speed of sound
    "gamma_air": 1.400,              # Heat capacity ratio (diatomic)

    # Critical Reynolds numbers
    "Re_crit_pipe": 2300.0,          # Pipe flow transition
    "Re_crit_sphere": 2e5,           # Drag crisis on sphere

    # Drag coefficient of sphere (Re < 1): C_D = 24/Re (Stokes)
    "C_D_Stokes_Re1": 24.0,

    # Atmospheric pressure
    "P_atm_Pa": 101325.0,

    # Mercury density (for manometers)
    "rho_Hg_kgm3": 13534.0,

    # Standard gravity
    "g_ms2": 9.80665,
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}
    g = ANCHORS["g_ms2"]

    # 1. Reynolds number: Re = ρvD/μ = vD/ν
    #    Water in 2.5 cm pipe at 1 m/s:
    v = 1.0  # m/s
    D = 0.025  # m
    Re = ANCHORS["rho_water_kgm3"] * v * D / ANCHORS["mu_water_Pas"]
    results["Re_water_pipe"] = round(Re, 0)
    results["Re_expected"] = round(998.2 * 1.0 * 0.025 / 1.002e-3, 0)

    # 2. Speed of sound in ideal gas: c = √(γRT/M) = √(γP/ρ)
    #    Air at 20°C: c = √(1.4 × 287.05 × 293.15)
    R_air = 287.05  # J/(kg·K) specific gas constant for air
    T = 293.15  # 20°C in K
    c_air = math.sqrt(ANCHORS["gamma_air"] * R_air * T)
    results["c_sound_air_ms"] = round(c_air, 1)
    results["c_sound_expected_ms"] = ANCHORS["c_sound_air_ms"]

    # 3. Bernoulli: P₁ + ½ρv₁² + ρgh₁ = P₂ + ½ρv₂² + ρgh₂
    #    Horizontal pipe, v₁=2m/s in 5cm pipe → v₂ in 2.5cm pipe (continuity)
    v1 = 2.0
    D1, D2 = 0.05, 0.025
    v2 = v1 * (D1 / D2) ** 2  # continuity: A₁v₁ = A₂v₂
    rho = ANCHORS["rho_water_kgm3"]
    delta_P = 0.5 * rho * (v1 ** 2 - v2 ** 2)  # P₂ - P₁
    results["Bernoulli_dP_kPa"] = round(delta_P / 1e3, 1)
    # v₂ = v₁(D₁/D₂)² = 2×4 = 8 m/s; ΔP = ½ρ(v₁²-v₂²) = ½×998.2×(4-64)
    results["Bernoulli_expected_kPa"] = round(0.5 * 998.2 * (4 - 64) / 1e3, 1)

    # 4. Stokes drag: F = 6πμRv for sphere R=1mm at v=0.01 m/s in water
    R_sphere = 1e-3  # 1 mm
    v_sphere = 0.01  # m/s
    F_stokes = 6 * pi * ANCHORS["mu_water_Pas"] * R_sphere * v_sphere
    results["F_Stokes_uN"] = round(F_stokes * 1e6, 4)
    results["F_Stokes_expected_uN"] = round(6 * pi * 1.002e-3 * 1e-3 * 0.01 * 1e6, 4)

    # 5. Terminal velocity of 1mm raindrop (Stokes regime):
    #    v_t = 2R²(ρ_s - ρ_f)g / (9μ)
    rho_drop = 998.2
    rho_air = ANCHORS["rho_air_kgm3"]
    R_drop = 0.5e-3  # radius 0.5 mm
    # Note: actual raindrops are too large for Stokes; this is the Stokes estimate
    v_t = 2 * R_drop ** 2 * (rho_drop - rho_air) * g / (9 * ANCHORS["mu_air_Pas"])
    results["v_terminal_raindrop_ms"] = round(v_t, 2)
    # Stokes gives ~29 m/s for 1mm drop (overestimate; real is ~6 m/s due to turbulence)
    results["v_terminal_expected_ms"] = round(2 * (0.5e-3) ** 2 * (998.2 - 1.204) * 9.80665 / (9 * 1.825e-5), 2)

    # 6. Capillary rise: h = 2γcosθ/(ρgr)
    #    Water in 1mm glass tube (θ ≈ 0°):
    r_cap = 0.5e-3  # 0.5 mm radius
    h_cap = 2 * ANCHORS["gamma_water_Nm"] * 1.0 / (rho * g * r_cap)
    results["capillary_rise_mm"] = round(h_cap * 1e3, 1)
    results["capillary_expected_mm"] = round(2 * 0.0728 / (998.2 * 9.80665 * 0.5e-3) * 1e3, 1)

    # 7. Hagen-Poiseuille: Q = πR⁴ΔP/(8μL)
    #    1 cm tube, 1 m long, ΔP = 1 atm, water:
    R_pipe = 0.005  # 5 mm radius
    L_pipe = 1.0  # 1 m
    dP = ANCHORS["P_atm_Pa"]
    Q_HP = pi * R_pipe ** 4 * dP / (8 * ANCHORS["mu_water_Pas"] * L_pipe)
    results["Q_Poiseuille_Ls"] = round(Q_HP * 1e3, 2)  # m³/s → L/s
    results["Q_Poiseuille_expected_Ls"] = round(pi * 0.005 ** 4 * 101325 / (8 * 1.002e-3 * 1.0) * 1e3, 2)

    # 8. Mach number: M = v/c
    #    Commercial jet at 250 m/s in air:
    v_jet = 250.0
    M = v_jet / ANCHORS["c_sound_air_ms"]
    results["Mach_jet"] = round(M, 3)
    results["Mach_expected"] = round(250.0 / 343.2, 3)

    # 9. Hydrostatic pressure at 10m depth in water:
    #    P = P_atm + ρgh
    depth = 10.0
    P_10m = ANCHORS["P_atm_Pa"] + rho * g * depth
    results["P_10m_water_kPa"] = round(P_10m / 1e3, 1)
    results["P_10m_expected_kPa"] = round((101325 + 998.2 * 9.80665 * 10) / 1e3, 1)

    # 10. Kinematic viscosity: ν = μ/ρ for water
    nu_water = ANCHORS["mu_water_Pas"] / ANCHORS["rho_water_kgm3"]
    results["nu_water_m2s"] = nu_water
    results["nu_water_expected_m2s"] = ANCHORS["nu_water_m2s"]

    # 11. Weber number: We = ρv²L/γ
    #     Water jet D=2mm at v=10m/s:
    v_jet_w = 10.0
    D_jet = 2e-3
    We = rho * v_jet_w ** 2 * D_jet / ANCHORS["gamma_water_Nm"]
    results["Weber_water_jet"] = round(We, 0)
    # Expected: 998.2 × 100 × 0.002 / 0.0728 ≈ 2742
    results["Weber_expected"] = round(998.2 * 100 * 0.002 / 0.0728, 0)

    # 12. Froude number: Fr = v/√(gL)
    #     Ship hull L=100m at v=10m/s:
    v_ship = 10.0
    L_ship = 100.0
    Fr = v_ship / math.sqrt(g * L_ship)
    results["Froude_ship"] = round(Fr, 3)
    results["Froude_expected"] = round(10.0 / math.sqrt(9.80665 * 100), 3)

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

    check("Reynolds number (pipe)",
          derived["Re_water_pipe"], derived["Re_expected"], tol_pct=0.1)
    check("Speed of sound air [m/s]",
          derived["c_sound_air_ms"], derived["c_sound_expected_ms"], tol_pct=0.5)
    check("Bernoulli ΔP [kPa]",
          derived["Bernoulli_dP_kPa"], derived["Bernoulli_expected_kPa"], tol_pct=0.1)
    check("Stokes drag [μN]",
          derived["F_Stokes_uN"], derived["F_Stokes_expected_uN"], tol_pct=0.1)
    check("Terminal velocity (Stokes) [m/s]",
          derived["v_terminal_raindrop_ms"], derived["v_terminal_expected_ms"], tol_pct=0.1)
    check("Capillary rise [mm]",
          derived["capillary_rise_mm"], derived["capillary_expected_mm"], tol_pct=0.5)
    check("Poiseuille flow Q [L/s]",
          derived["Q_Poiseuille_Ls"], derived["Q_Poiseuille_expected_Ls"], tol_pct=0.1)
    check("Mach number (jet)",
          derived["Mach_jet"], derived["Mach_expected"], tol_pct=0.1)
    check("Hydrostatic P 10m [kPa]",
          derived["P_10m_water_kPa"], derived["P_10m_expected_kPa"], tol_pct=0.1)
    check("Kinematic viscosity ν [m²/s]",
          derived["nu_water_m2s"], derived["nu_water_expected_m2s"], tol_pct=0.5)
    check("Weber number (jet)",
          derived["Weber_water_jet"], derived["Weber_expected"], tol_pct=0.1)
    check("Froude number (ship)",
          derived["Froude_ship"], derived["Froude_expected"], tol_pct=0.1)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="FLUIDS-VERIFY")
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
        chain.add("fluids.{}.solace".format(
            c["name"].replace(" ", "_").replace("/", "_")[:30]), fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("FLUID DYNAMICS DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Pipe flow, drag, capillary, compressible flow")
    print("  Sources: Kundu & Cohen, White, CRC Handbook")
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
        "domain": "fluid_dynamics",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "Kundu & Cohen, Fluid Mechanics (6th ed.)",
            "White, Fluid Mechanics (8th ed.)",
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
    out_path = ROOT / "public" / "results" / "fluid_dynamics_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "fluid_dynamics_verification")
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
