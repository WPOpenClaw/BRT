#!/usr/bin/env python3
"""
Astrophysics Domain Absorption
================================
Anchors stellar structure, main sequence relations, Kepler's laws,
and compact object properties. Computes derived quantities: stellar
luminosity-mass relation, Eddington luminosity, Chandrasekhar mass,
Jeans mass, Wien peak of stellar spectra, escape velocity, and
Roche limit.

Sources:
  - IAU 2015 nominal solar values
  - Eddington (1926): stellar structure
  - Chandrasekhar (1931): white dwarf mass limit
  - NIST CODATA 2018
  - Cox (2000): Allen's Astrophysical Quantities

Usage:
    python scripts/absorb_astrophysics.py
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

G = 6.67430e-11             # Gravitational constant m³/(kg·s²)
c = 2.99792458e8            # Speed of light m/s
h = 6.62607015e-34          # Planck constant J·s
k_B = 1.380649e-23          # Boltzmann constant J/K
sigma_SB = 5.670374419e-8   # Stefan-Boltzmann constant W/(m²·K⁴)
m_p = 1.67262192e-27        # Proton mass kg
m_e = 9.10938371e-31        # Electron mass kg
sigma_T = 6.6524587e-29     # Thomson cross section m²
hbar = 1.054571817e-34      # Reduced Planck constant J·s
pi = math.pi

# ═══════════════════════════════════════════════════════════════════════
# IAU 2015 nominal solar values
# ═══════════════════════════════════════════════════════════════════════

M_sun = 1.98892e30          # Solar mass kg
R_sun = 6.957e8             # Solar radius m
L_sun = 3.828e26            # Solar luminosity W
T_sun = 5772                # Solar effective temperature K
AU_m = 1.495978707e11       # Astronomical unit m

# ═══════════════════════════════════════════════════════════════════════
# Anchored astrophysical values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Solar properties (IAU 2015)
    "M_sun_kg": M_sun,
    "R_sun_m": R_sun,
    "L_sun_W": L_sun,
    "T_sun_K": T_sun,

    # Main sequence mass-luminosity relation: L ∝ M^α
    # For M ~ 2-20 M☉: α ≈ 3.5 (Duric 2003)
    "MS_luminosity_exponent": 3.5,

    # Chandrasekhar mass limit (white dwarfs)
    "Chandrasekhar_mass_Msun": 1.44,     # Chandrasekhar (1931)

    # Eddington luminosity of 1 M☉
    "Eddington_L_sun_W": 1.26e31,        # L_Edd = 4πGMc/κ_es

    # Wien displacement law constant
    "Wien_b_m_K": 2.8977729e-3,          # NIST CODATA

    # Earth orbital parameters
    "Earth_orbital_period_s": 3.156e7,    # ~365.25 days
    "Earth_semimajor_AU": 1.0,

    # Neutron star properties
    "NS_typical_mass_Msun": 1.4,
    "NS_typical_radius_km": 10.0,         # ~10 km

    # Escape velocity from Earth's surface
    "v_esc_Earth_km_s": 11.186,           # km/s

    # Roche limit (rigid body): d = R_M × (2 ρ_M / ρ_m)^(1/3)
    # For Earth-Moon: ~9490 km (rigid), ~18260 km (fluid)
    "Roche_Earth_Moon_rigid_km": 9490,
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    # 1. Stefan-Boltzmann luminosity: L = 4πR²σT⁴
    L_SB = 4 * pi * R_sun ** 2 * sigma_SB * T_sun ** 4
    results["L_sun_SB_W"] = L_SB
    results["L_sun_expected_W"] = L_sun

    # 2. Wien peak wavelength of the Sun: λ_max = b / T
    lambda_max = ANCHORS["Wien_b_m_K"] / T_sun
    results["Wien_peak_sun_nm"] = round(lambda_max * 1e9, 1)
    results["Wien_peak_expected_nm"] = 502.0  # ~502 nm (green-yellow)

    # 3. Eddington luminosity: L_Edd = 4πGMc / κ_es
    #    κ_es = σ_T / m_p (electron scattering opacity for ionized hydrogen)
    kappa_es = sigma_T / m_p
    L_Edd = 4 * pi * G * M_sun * c / kappa_es
    results["Eddington_L_W"] = L_Edd
    results["Eddington_L_expected_W"] = ANCHORS["Eddington_L_sun_W"]

    # 4. Chandrasekhar mass: M_Ch = (5.83 / μ_e²) M☉
    #    For μ_e = 2 (helium/carbon WD): M_Ch ≈ 1.46 M☉
    #    More precisely: M_Ch = (ħc/G)^(3/2) × 5.83 / (m_p² μ_e²)
    #    Simplified: ~1.44 M☉ for μ_e = 2
    mu_e = 2.0  # Mean molecular weight per electron (He/C WD)
    M_Ch = 5.83 * M_sun / mu_e ** 2
    results["Chandrasekhar_Msun"] = round(M_Ch / M_sun, 2)
    results["Chandrasekhar_expected_Msun"] = ANCHORS["Chandrasekhar_mass_Msun"]

    # 5. Kepler's third law: P² = (4π²/GM) a³
    #    For Earth: P² = (4π²/GM☉) × (1 AU)³
    P_sq = 4 * pi ** 2 * AU_m ** 3 / (G * M_sun)
    P_s = math.sqrt(P_sq)
    results["Earth_period_s"] = round(P_s, 0)
    results["Earth_period_expected_s"] = ANCHORS["Earth_orbital_period_s"]

    # 6. Solar surface gravity: g = GM/R²
    g_sun = G * M_sun / R_sun ** 2
    results["g_sun_m_s2"] = round(g_sun, 1)
    results["g_sun_expected_m_s2"] = 274.0  # Standard value

    # 7. Escape velocity: v_esc = √(2GM/R)
    #    For Earth: M_E = 5.972e24 kg, R_E = 6.371e6 m
    M_E = 5.972e24
    R_E = 6.371e6
    v_esc = math.sqrt(2 * G * M_E / R_E) / 1000  # km/s
    results["v_esc_Earth_km_s"] = round(v_esc, 3)
    results["v_esc_expected_km_s"] = ANCHORS["v_esc_Earth_km_s"]

    # 8. Neutron star surface gravity
    M_NS = ANCHORS["NS_typical_mass_Msun"] * M_sun
    R_NS = ANCHORS["NS_typical_radius_km"] * 1000  # m
    g_NS = G * M_NS / R_NS ** 2
    results["g_NS_m_s2"] = g_NS
    results["g_NS_expected_m_s2"] = 1.86e12  # ~2 × 10¹² m/s²

    # 9. Schwarzschild radius of 10 M☉ BH
    r_s_10 = 2 * G * (10 * M_sun) / c ** 2
    results["r_s_10Msun_km"] = round(r_s_10 / 1000, 2)
    results["r_s_10Msun_expected_km"] = 29.54  # ~30 km

    # 10. Main sequence lifetime: τ_MS ∝ M/L ∝ M^(1-α)
    #     For 10 M☉ star: τ = τ_sun × (M/M☉)^(1-3.5)
    #     τ_sun ≈ 10 Gyr (main sequence)
    tau_sun_Gyr = 10.0
    M_ratio = 10.0
    tau_10 = tau_sun_Gyr * M_ratio ** (1 - ANCHORS["MS_luminosity_exponent"])
    results["MS_lifetime_10Msun_Myr"] = round(tau_10 * 1000, 1)  # Convert Gyr to Myr
    results["MS_lifetime_10Msun_expected_Myr"] = 31.6  # ~30 Myr for 10 M☉

    # 11. Jeans mass (order of magnitude):
    #     M_J ~ (5kT / (Gμm_p))^(3/2) × (3/(4πρ))^(1/2)
    #     For a molecular cloud: T ~ 10K, n ~ 10⁴ cm⁻³, μ = 2.3
    T_cloud = 10.0  # K
    n_cloud = 1e4 * 1e6  # cm⁻³ → m⁻³
    mu_cloud = 2.3
    rho_cloud = n_cloud * mu_cloud * m_p
    M_J = ((5 * k_B * T_cloud / (G * mu_cloud * m_p)) ** 1.5 *
           (3 / (4 * pi * rho_cloud)) ** 0.5)
    results["Jeans_mass_Msun"] = round(M_J / M_sun, 1)
    results["Jeans_mass_expected_Msun"] = 5.0  # ~1-10 M☉ for T=10K, n=10⁴ cm⁻³

    # 12. Roche limit (rigid body): d = R_M × (2 ρ_M / ρ_m)^(1/3)
    #     Earth-Moon: ρ_E = 5515 kg/m³, ρ_Moon = 3346 kg/m³
    rho_E = 5515.0  # kg/m³
    rho_Moon = 3346.0
    d_Roche = R_E * (2 * rho_E / rho_Moon) ** (1.0 / 3.0) / 1000  # km
    results["Roche_Earth_Moon_km"] = round(d_Roche, 0)
    results["Roche_expected_km"] = ANCHORS["Roche_Earth_Moon_rigid_km"]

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

    check("L☉ from Stefan-Boltzmann [W]",
          derived["L_sun_SB_W"], derived["L_sun_expected_W"], tol_pct=1.0)
    check("Wien peak λ_max [nm]",
          derived["Wien_peak_sun_nm"], derived["Wien_peak_expected_nm"], tol_pct=1.0)
    check("Eddington luminosity [W]",
          derived["Eddington_L_W"], derived["Eddington_L_expected_W"], tol_pct=5.0)
    check("Chandrasekhar mass [M☉]",
          derived["Chandrasekhar_Msun"], derived["Chandrasekhar_expected_Msun"], tol_pct=5.0)
    check("Earth orbital period [s]",
          derived["Earth_period_s"], derived["Earth_period_expected_s"], tol_pct=1.0)
    check("Solar surface gravity [m/s²]",
          derived["g_sun_m_s2"], derived["g_sun_expected_m_s2"], tol_pct=1.0)
    check("Escape velocity Earth [km/s]",
          derived["v_esc_Earth_km_s"], derived["v_esc_expected_km_s"], tol_pct=0.5)
    check("NS surface gravity [m/s²]",
          derived["g_NS_m_s2"], derived["g_NS_expected_m_s2"], tol_pct=5.0)
    check("r_s(10 M☉) [km]",
          derived["r_s_10Msun_km"], derived["r_s_10Msun_expected_km"], tol_pct=1.0)
    check("MS lifetime (10 M☉) [Myr]",
          derived["MS_lifetime_10Msun_Myr"], derived["MS_lifetime_10Msun_expected_Myr"], tol_pct=5.0)
    check("Jeans mass [M☉]",
          derived["Jeans_mass_Msun"], derived["Jeans_mass_expected_Msun"], tol_pct=50.0)
    check("Roche limit Earth-Moon [km]",
          derived["Roche_Earth_Moon_km"], derived["Roche_expected_km"], tol_pct=5.0)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="ASTRO-VERIFY")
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
        chain.add("astro.{}.solace".format(
            c["name"].replace(" ", "_").replace("/", "_")[:30]), fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("ASTROPHYSICS DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Stellar structure, Kepler, compact objects, stability")
    print("  Sources: IAU 2015, Chandrasekhar (1931), NIST CODATA 2018")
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
        "domain": "astrophysics",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "IAU 2015 nominal solar values",
            "Chandrasekhar (1931)",
            "Eddington (1926)",
            "NIST CODATA 2018",
        ],
        "anchors": ANCHORS,
        "derived": derived,
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "astrophysics_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "astrophysics_verification")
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
