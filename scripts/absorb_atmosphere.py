#!/usr/bin/env python3
"""
Atmospheric Radiative Transfer Domain Absorption Test
======================================================
Stress-tests the framework on a politically contested but physically
settled domain. Every value here is derived from fundamental physics
(Stefan-Boltzmann, Wien, Planck) or measured by NOAA/NASA instruments.

The framework doesn't care about politics — it checks numbers.

Sources:
  - NIST CODATA 2018: σ, b (Wien)
  - SORCE/TIM: total solar irradiance
  - Myhre et al. (1998): CO2 radiative forcing formula
  - NOAA/Mauna Loa: CO2 concentration
  - IPCC AR5: Planck feedback parameter

Usage:
    python scripts/absorb_atmosphere.py
"""

import json
import math
import sys
from pathlib import Path
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.solace import SolaceChain

ROOT = Path(__file__).resolve().parent.parent

# ═══════════════════════════════════════════════════════════════════════
# Fundamental constants (NIST CODATA 2018)
# ═══════════════════════════════════════════════════════════════════════

sigma_SB = 5.670374419e-8    # Stefan-Boltzmann constant, W/m²/K⁴
b_Wien = 2897.7729           # Wien displacement constant, μm·K
k_B = 1.380649e-23           # Boltzmann constant, J/K

# ═══════════════════════════════════════════════════════════════════════
# Anchored atmospheric values (measured)
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Solar input
    "TSI_W_m2": 1361,              # Total solar irradiance (SORCE/TIM)
    "albedo": 0.30,                # Earth's mean albedo

    # CO2 concentrations
    "CO2_preindustrial_ppm": 280,  # Pre-industrial baseline
    "CO2_current_ppm": 425,        # ~2024 value (NOAA)

    # Radiative forcing coefficient (Myhre et al. 1998)
    "RF_coeff": 5.35,              # ΔF = 5.35·ln(C/C₀) W/m²

    # CO2 absorption band
    "CO2_band_um": 15.0,           # μm (bending mode ν₂)
    "CO2_band_cm1": 667,           # cm⁻¹

    # Climate sensitivity (no feedback, Planck response)
    "lambda_Planck_K_per_Wm2": 0.3,  # K/(W/m²)

    # Earth surface temperature
    "T_surface_K": 288,            # K (~15°C)
}


# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    # 1. Earth effective temperature (no greenhouse)
    # T_eff = [S(1-α)/(4σ)]^(1/4)
    S = ANCHORS["TSI_W_m2"]
    alpha = ANCHORS["albedo"]
    T_eff = ((S * (1 - alpha)) / (4 * sigma_SB)) ** 0.25
    results["T_eff_K"] = round(T_eff, 2)
    results["T_eff_expected_K"] = 255.0  # Standard textbook value

    # 2. Greenhouse effect magnitude
    greenhouse_K = ANCHORS["T_surface_K"] - T_eff
    results["greenhouse_effect_K"] = round(greenhouse_K, 1)
    results["greenhouse_expected_K"] = 33.0  # 288 - 255

    # 3. Wien peak wavelength for Earth emission
    lambda_peak = b_Wien / ANCHORS["T_surface_K"]
    results["Earth_peak_um"] = round(lambda_peak, 2)
    results["Earth_peak_expected_um"] = 10.06  # ~10 μm

    # 4. Wien peak for Sun (~5778 K)
    T_sun = 5778
    lambda_sun = b_Wien / T_sun
    results["Sun_peak_um"] = round(lambda_sun, 4)
    results["Sun_peak_expected_um"] = 0.5016  # ~500 nm (green-yellow)

    # 5. CO2 radiative forcing (current vs pre-industrial)
    C = ANCHORS["CO2_current_ppm"]
    C0 = ANCHORS["CO2_preindustrial_ppm"]
    delta_F = ANCHORS["RF_coeff"] * math.log(C / C0)
    results["delta_F_current_Wm2"] = round(delta_F, 3)
    results["delta_F_expected_Wm2"] = 2.2  # ~2.2 W/m² for 425/280

    # 6. CO2 doubling radiative forcing
    delta_F_2x = ANCHORS["RF_coeff"] * math.log(2)
    results["delta_F_2xCO2_Wm2"] = round(delta_F_2x, 3)
    results["delta_F_2xCO2_expected"] = 3.71  # 5.35 × ln(2) = 3.708

    # 7. Equilibrium warming from CO2 doubling (no feedback)
    delta_T_2x = ANCHORS["lambda_Planck_K_per_Wm2"] * delta_F_2x
    results["delta_T_2xCO2_K"] = round(delta_T_2x, 3)
    results["delta_T_2xCO2_expected_K"] = 1.11  # 0.3 × 3.71 ≈ 1.1 K

    # 8. CO2 absorption band: verify wavenumber-wavelength conversion
    # ν̃ = 1/λ → λ(μm) = 10000/ν̃(cm⁻¹)
    lambda_from_cm1 = 10000.0 / ANCHORS["CO2_band_cm1"]
    results["CO2_band_from_cm1_um"] = round(lambda_from_cm1, 2)
    results["CO2_band_expected_um"] = ANCHORS["CO2_band_um"]

    # 9. Global average solar input (TSI/4 for sphere geometry)
    solar_avg = ANCHORS["TSI_W_m2"] / 4.0
    results["solar_avg_Wm2"] = round(solar_avg, 2)
    results["solar_avg_expected"] = 340.25

    # 10. Absorbed solar (after albedo)
    absorbed = solar_avg * (1 - ANCHORS["albedo"])
    results["absorbed_solar_Wm2"] = round(absorbed, 2)
    results["absorbed_expected"] = 238.18  # 340.25 × 0.70

    # 11. Stefan-Boltzmann emission at T_surface
    emission = sigma_SB * ANCHORS["T_surface_K"] ** 4
    results["surface_emission_Wm2"] = round(emission, 1)
    results["surface_emission_expected"] = 390.1  # σ × 288⁴

    return results


# ═══════════════════════════════════════════════════════════════════════
# Verification
# ═══════════════════════════════════════════════════════════════════════

def verify_results(derived):
    checks = []

    def check(name, computed, expected, tol_pct=2.0):
        rel_err = abs(computed - expected) / abs(expected) if expected != 0 else abs(computed)
        passed = rel_err < tol_pct / 100.0
        detail = "{:.4g} vs {:.4g} (Δ={:.2%})".format(computed, expected, rel_err)
        checks.append({"name": name, "computed": computed, "expected": expected,
                        "passed": passed, "detail": detail})

    check("T_eff (no greenhouse) [K]", derived["T_eff_K"], derived["T_eff_expected_K"], tol_pct=1.0)
    check("Greenhouse effect [K]", derived["greenhouse_effect_K"], derived["greenhouse_expected_K"], tol_pct=5.0)
    check("Earth peak λ [μm]", derived["Earth_peak_um"], derived["Earth_peak_expected_um"], tol_pct=1.0)
    check("Sun peak λ [μm]", derived["Sun_peak_um"], derived["Sun_peak_expected_um"], tol_pct=1.0)
    check("ΔF current CO2 [W/m²]", derived["delta_F_current_Wm2"], derived["delta_F_expected_Wm2"], tol_pct=5.0)
    check("ΔF 2×CO2 [W/m²]", derived["delta_F_2xCO2_Wm2"], derived["delta_F_2xCO2_expected"], tol_pct=1.0)
    check("ΔT 2×CO2 no-feedback [K]", derived["delta_T_2xCO2_K"], derived["delta_T_2xCO2_expected_K"], tol_pct=2.0)
    check("CO2 band ν̃→λ [μm]", derived["CO2_band_from_cm1_um"], derived["CO2_band_expected_um"], tol_pct=0.5)
    check("Global avg solar [W/m²]", derived["solar_avg_Wm2"], derived["solar_avg_expected"], tol_pct=0.1)
    check("Absorbed solar [W/m²]", derived["absorbed_solar_Wm2"], derived["absorbed_expected"], tol_pct=0.1)
    check("Surface emission [W/m²]", derived["surface_emission_Wm2"], derived["surface_emission_expected"], tol_pct=0.5)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(checks):
    chain = SolaceChain(chain_prefix="ATMOS-VERIFY")
    author = {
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
        fields.update(author)
        safe = c["name"].replace(" ", "_").replace("/", "_").replace("→", "to")[:30]
        chain.add("atmos.{}.solace".format(safe), fields)
    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("ATMOSPHERIC RADIATIVE TRANSFER DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Stefan-Boltzmann, Wien, CO2 forcing, climate sensitivity")
    print("  Note:   Politically contested, physically settled —")
    print("          the framework checks numbers, not opinions")
    print()

    derived = compute_derived()
    checks = verify_results(derived)

    for c in checks:
        status = "PASS" if c["passed"] else "FAIL"
        print("  [{:4s}] {:<30s} {}".format(status, c["name"], c["detail"]))

    n_pass = sum(1 for c in checks if c["passed"])
    drift = 1.0 - n_pass / len(checks)
    print()
    print("  Result: {}/{} checks passed".format(n_pass, len(checks)))
    print("  DRIFT SCORE: {:.1%}".format(drift))

    chain = build_chain(checks)
    valid, _ = chain.verify_all()
    print("  Chain: {} ({} blocks, {})".format(
        chain.chain_id, len(chain.blocks), "VALID" if valid else "BROKEN"))

    output = {
        "domain": "atmospheric_radiative_transfer",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "anchors": ANCHORS,
        "derived": derived,
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "atmosphere_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "atmosphere_verification")
    print("  Saved: {}".format(out_path))

    print()
    print("=" * 70)
    if drift == 0 and valid:
        print("DOMAIN ABSORPTION: SUCCESS — drift-zero, chain valid")
        print("  Physics doesn't care about politics. Numbers match.")
    else:
        print("DOMAIN ABSORPTION: {}/{} passed, drift {:.1%}".format(n_pass, len(checks), drift))
    print("=" * 70)

    return 0 if (drift == 0 and valid) else 1


if __name__ == "__main__":
    sys.exit(main())
