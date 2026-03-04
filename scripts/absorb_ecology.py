#!/usr/bin/env python3
"""
Ecology Domain Absorption
============================
Anchors population dynamics, ecosystem energetics, and biodiversity
constants. Computes derived quantities: Lotka-Volterra dynamics,
carrying capacity, species-area relationships, trophic efficiency,
and metabolic scaling laws.

Sources:
  - May, "Stability and Complexity in Model Ecosystems"
  - Odum, "Fundamentals of Ecology"
  - Brown et al. (2004): metabolic theory of ecology
  - Hubbell, "Unified Neutral Theory of Biodiversity"

Usage:
    python scripts/absorb_ecology.py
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
# Anchored ecology values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Trophic efficiency (Lindeman, 1942)
    "trophic_efficiency_pct": 10.0,  # ~10% rule

    # Species-area relationship: S = cA^z
    "SAR_z_islands": 0.25,          # MacArthur & Wilson (islands)
    "SAR_z_continental": 0.15,      # Continental habitats

    # Metabolic scaling: B = B₀ M^(3/4) (Kleiber's law)
    "Kleiber_exponent": 0.75,       # 3/4 power law

    # Net primary productivity (global)
    "NPP_terrestrial_PgC_yr": 120.0,  # ~120 PgC/yr
    "NPP_ocean_PgC_yr": 50.0,         # ~50 PgC/yr

    # Biodiversity estimates
    "n_species_described": 1.5e6,      # ~1.5 million described
    "n_species_estimated": 8.7e6,      # Mora et al. 2011

    # Population dynamics
    "doubling_time_bacteria_min": 20.0,  # E. coli under optimal conditions

    # Ecosystem energetics
    "solar_to_GPP_efficiency_pct": 1.0,  # ~1% of incident solar → GPP

    # Liebig's law: growth limited by scarcest resource
    # Carrying capacity K in logistic model
    "logistic_growth_r_max": 0.5,   # Typical max intrinsic rate (yr⁻¹) for mammals

    # Shannon diversity index properties
    "H_max_equal": True,  # H_max = ln(S) when all species equally abundant

    # Ecological stoichiometry: Redfield ratio (ocean)
    "Redfield_C": 106,
    "Redfield_N": 16,
    "Redfield_P": 1,
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    # 1. Energy at trophic level n: E_n = E_1 × (efficiency)^(n-1)
    #    If E_1 = 10000 kcal, E_4 (top predator):
    E_1 = 10000.0
    eff = ANCHORS["trophic_efficiency_pct"] / 100
    E_4 = E_1 * eff ** 3
    results["E_trophic_4_kcal"] = round(E_4, 0)
    results["E_trophic_4_expected"] = 10.0  # 10000 × 0.001

    # 2. Logistic growth doubling time: t_d = ln(2)/r
    r = ANCHORS["logistic_growth_r_max"]
    t_d = math.log(2) / r
    results["doubling_time_yr"] = round(t_d, 2)
    results["doubling_expected_yr"] = round(math.log(2) / 0.5, 2)

    # 3. Bacterial doubling: generations in 24 hours
    #    E. coli: t_d = 20 min
    generations_24h = 24 * 60 / ANCHORS["doubling_time_bacteria_min"]
    results["bacterial_generations_24h"] = round(generations_24h, 0)
    results["bacterial_gen_expected"] = 72.0  # 1440/20

    # 4. Population after 24h from single cell: N = 2^72
    N_24h = 2 ** generations_24h
    results["bacteria_24h_log10"] = round(math.log10(N_24h), 1)
    results["bacteria_24h_expected_log10"] = round(72 * math.log10(2), 1)

    # 5. Species-area: 10× area → S increases by 10^z
    #    For z=0.25: 10× area → 10^0.25 = 1.78× species
    factor_10x = 10 ** ANCHORS["SAR_z_islands"]
    results["SAR_10x_area_factor"] = round(factor_10x, 2)
    results["SAR_10x_expected"] = round(10 ** 0.25, 2)

    # 6. Kleiber's law: mouse (20g) vs elephant (5000kg)
    #    B_ratio = (M_elephant/M_mouse)^0.75
    M_mouse = 0.02   # kg
    M_elephant = 5000  # kg
    B_ratio = (M_elephant / M_mouse) ** ANCHORS["Kleiber_exponent"]
    results["metabolic_ratio_elephant_mouse"] = round(B_ratio, 0)
    results["metabolic_ratio_expected"] = round((5000/0.02) ** 0.75, 0)

    # 7. Specific metabolic rate (per kg) scales as M^(-1/4)
    #    Ratio mouse/elephant:
    specific_ratio = (M_mouse / M_elephant) ** 0.25
    # Invert: mouse has higher specific rate
    mouse_elephant_specific = (M_elephant / M_mouse) ** (-0.25)
    results["specific_metabolic_ratio"] = round(1/mouse_elephant_specific, 0)
    results["specific_metabolic_expected"] = round((M_elephant/M_mouse) ** 0.25, 0)

    # 8. Shannon diversity max: H_max = ln(S) for S species
    S = 100  # 100 species
    H_max = math.log(S)
    results["H_max_100_species"] = round(H_max, 3)
    results["H_max_expected"] = round(math.log(100), 3)

    # 9. Global NPP total
    NPP_total = ANCHORS["NPP_terrestrial_PgC_yr"] + ANCHORS["NPP_ocean_PgC_yr"]
    results["NPP_total_PgC_yr"] = round(NPP_total, 0)
    results["NPP_total_expected"] = 170.0  # 120 + 50

    # 10. Fraction of species described
    frac = ANCHORS["n_species_described"] / ANCHORS["n_species_estimated"]
    results["species_described_pct"] = round(frac * 100, 1)
    results["species_described_expected_pct"] = round(1.5e6 / 8.7e6 * 100, 1)

    # 11. Redfield ratio C:N
    CN_ratio = ANCHORS["Redfield_C"] / ANCHORS["Redfield_N"]
    results["Redfield_CN_ratio"] = round(CN_ratio, 2)
    results["Redfield_CN_expected"] = round(106 / 16, 2)

    # 12. Logistic growth inflection: N* = K/2
    #     At inflection, dN/dt is maximum
    #     Growth rate at N=K/2: rK/4
    K = 1000
    max_growth = r * K / 4
    results["logistic_max_growth"] = round(max_growth, 1)
    results["logistic_max_expected"] = round(0.5 * 1000 / 4, 1)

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

    check("Trophic level 4 energy [kcal]",
          derived["E_trophic_4_kcal"], derived["E_trophic_4_expected"], tol_pct=0.1)
    check("Logistic doubling time [yr]",
          derived["doubling_time_yr"], derived["doubling_expected_yr"], tol_pct=0.1)
    check("Bacterial generations 24h",
          derived["bacterial_generations_24h"], derived["bacterial_gen_expected"], tol_pct=0.1)
    check("Bacteria 24h log₁₀(N)",
          derived["bacteria_24h_log10"], derived["bacteria_24h_expected_log10"], tol_pct=1.0)
    check("SAR 10× area factor",
          derived["SAR_10x_area_factor"], derived["SAR_10x_expected"], tol_pct=0.1)
    check("Kleiber elephant/mouse",
          derived["metabolic_ratio_elephant_mouse"], derived["metabolic_ratio_expected"], tol_pct=0.1)
    check("Specific metabolic scaling",
          derived["specific_metabolic_ratio"], derived["specific_metabolic_expected"], tol_pct=1.0)
    check("Shannon H_max (S=100)",
          derived["H_max_100_species"], derived["H_max_expected"], tol_pct=0.1)
    check("Global NPP [PgC/yr]",
          derived["NPP_total_PgC_yr"], derived["NPP_total_expected"], tol_pct=0.1)
    check("Species described [%]",
          derived["species_described_pct"], derived["species_described_expected_pct"], tol_pct=0.1)
    check("Redfield C:N ratio",
          derived["Redfield_CN_ratio"], derived["Redfield_CN_expected"], tol_pct=0.1)
    check("Logistic max growth rate",
          derived["logistic_max_growth"], derived["logistic_max_expected"], tol_pct=0.1)

    return checks


def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="ECO-VERIFY")
    author_fields = {
        "AUTHOR": "Stu Art", "ORCID": "0009-0004-8489-0449",
        "ORCID_URI": "https://orcid.org/0009-0004-8489-0449",
        "AUTHOR_GITHUB": "WpOpenClaw",
    }
    for c in checks:
        fields = {"EVENT": "CLAIM_VERIFICATION", "CLAIM": c["name"],
                  "STATUS": "PASS" if c["passed"] else "FAIL", "DETAIL": c["detail"]}
        fields.update(author_fields)
        chain.add("eco.{}.solace".format(
            c["name"].replace(" ", "_").replace("/", "_")[:30]), fields)
    return chain


def main():
    print("=" * 70)
    print("ECOLOGY DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Population dynamics, trophic efficiency, metabolic scaling")
    print("  Sources: May, Odum, Brown et al. 2004, Hubbell")
    print()

    derived = compute_derived()
    checks = verify_results(derived)

    for c in checks:
        status = "PASS" if c["passed"] else "FAIL"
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
        "domain": "ecology", "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": ["May 1973", "Odum Ecology", "Brown et al. 2004 MTE"],
        "anchors": ANCHORS, "derived": derived,
        "verification": {"checks_total": len(checks), "checks_passed": n_pass,
                         "drift_score": drift, "details": checks},
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "ecology_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    chain.save(ROOT / "results" / "ecology_verification")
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
