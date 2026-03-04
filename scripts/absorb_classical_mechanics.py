#!/usr/bin/env python3
"""
Classical Mechanics & Gravitation Domain Absorption
=====================================================
Anchors gravitational and classical mechanics constants. Computes derived
quantities: orbital mechanics (Kepler), escape velocities, tidal forces,
Lagrange points, precession, gravitational potential energy, and
simple/coupled oscillator frequencies.

Sources:
  - NIST CODATA 2018: fundamental constants
  - IAU 2015: nominal solar/planetary values
  - JPL Horizons: planetary orbital elements
  - Goldstein, "Classical Mechanics" (3rd ed.)

Usage:
    python scripts/absorb_classical_mechanics.py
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
# Fundamental constants
# ═══════════════════════════════════════════════════════════════════════

G = 6.67430e-11              # Gravitational constant m³/(kg·s²)
c = 2.99792458e8             # Speed of light m/s
pi = math.pi

# Solar system (IAU 2015 nominal)
M_sun = 1.98892e30           # Solar mass kg
R_sun = 6.9634e8             # Solar radius m
M_earth = 5.9722e24          # Earth mass kg
R_earth = 6.3781e6           # Earth equatorial radius m
M_moon = 7.342e22            # Moon mass kg
R_moon = 1.7374e6            # Moon radius m
a_moon = 3.844e8             # Earth-Moon distance m
M_jupiter = 1.8982e27        # Jupiter mass kg

# Earth orbital parameters
a_earth = 1.496e11           # Earth-Sun distance (1 AU) m
T_earth = 365.256 * 86400    # Sidereal year in seconds

# ═══════════════════════════════════════════════════════════════════════
# Anchored classical mechanics values
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Gravitational constant
    "G_m3kgs2": G,

    # Solar system masses
    "M_sun_kg": M_sun,
    "M_earth_kg": M_earth,
    "M_moon_kg": M_moon,

    # Earth surface gravity
    "g_earth_ms2": 9.80665,       # Standard gravity (exact by definition)

    # Escape velocities (km/s)
    "v_esc_earth_kms": 11.186,    # Earth surface
    "v_esc_moon_kms": 2.38,       # Moon surface
    "v_esc_sun_kms": 617.5,       # Solar surface

    # Orbital periods
    "T_earth_s": T_earth,
    "T_moon_s": 27.322 * 86400,   # Sidereal month

    # Schwarzschild radius of Sun
    "r_s_sun_m": 2953.0,          # 2GM/c² ≈ 2953 m

    # Earth-Moon system
    "a_moon_m": a_moon,

    # Kepler's 3rd law: T² = 4π²a³/(GM)
    "kepler_3_earth_check": True,

    # Precession of Mercury: 42.98 arcsec/century (GR contribution)
    "mercury_precession_arcsec_century": 42.98,

    # Simple pendulum period: T = 2π√(L/g)
    "pendulum_1m_s": 2.006,       # L = 1 m
}

# ═══════════════════════════════════════════════════════════════════════
# Derived computations
# ═══════════════════════════════════════════════════════════════════════

def compute_derived():
    results = {}

    # 1. Surface gravity: g = GM/R²
    g_earth = G * M_earth / R_earth ** 2
    results["g_earth_ms2"] = round(g_earth, 3)
    results["g_earth_expected_ms2"] = ANCHORS["g_earth_ms2"]

    # 2. Escape velocity: v_esc = √(2GM/R)
    v_esc_earth = math.sqrt(2 * G * M_earth / R_earth)
    results["v_esc_earth_kms"] = round(v_esc_earth / 1e3, 3)
    results["v_esc_earth_expected_kms"] = ANCHORS["v_esc_earth_kms"]

    v_esc_moon = math.sqrt(2 * G * M_moon / R_moon)
    results["v_esc_moon_kms"] = round(v_esc_moon / 1e3, 2)
    results["v_esc_moon_expected_kms"] = ANCHORS["v_esc_moon_kms"]

    # 3. Kepler's 3rd law for Earth: T² = 4π²a³/(GM_sun)
    T_kepler = 2 * pi * math.sqrt(a_earth ** 3 / (G * M_sun))
    results["T_earth_kepler_s"] = T_kepler
    results["T_earth_expected_s"] = ANCHORS["T_earth_s"]

    # 4. Moon orbital period from Kepler's 3rd law
    T_moon_kepler = 2 * pi * math.sqrt(a_moon ** 3 / (G * M_earth))
    results["T_moon_kepler_s"] = T_moon_kepler
    results["T_moon_expected_s"] = ANCHORS["T_moon_s"]

    # 5. Schwarzschild radius of Sun: r_s = 2GM/c²
    r_s_sun = 2 * G * M_sun / c ** 2
    results["r_s_sun_m"] = round(r_s_sun, 1)
    results["r_s_sun_expected_m"] = ANCHORS["r_s_sun_m"]

    # 6. Gravitational PE of Earth-Sun: U = -GM_sun M_earth / a
    U_earth_sun = -G * M_sun * M_earth / a_earth
    results["U_earth_sun_J"] = U_earth_sun
    # Expected: ~-5.3 × 10³³ J
    results["U_earth_sun_expected_J"] = -5.3e33

    # 7. Orbital velocity of Earth: v = √(GM/a)
    v_orb_earth = math.sqrt(G * M_sun / a_earth)
    results["v_orb_earth_kms"] = round(v_orb_earth / 1e3, 2)
    results["v_orb_earth_expected_kms"] = 29.78  # ~29.8 km/s

    # 8. Simple pendulum: T = 2π√(L/g), L = 1 m
    T_pendulum = 2 * pi * math.sqrt(1.0 / ANCHORS["g_earth_ms2"])
    results["pendulum_1m_s"] = round(T_pendulum, 3)
    results["pendulum_1m_expected_s"] = ANCHORS["pendulum_1m_s"]

    # 9. GR Mercury precession: δφ = 6πGM/(ac²(1-e²)) per orbit
    #    Mercury: a = 5.791e10 m, e = 0.2056, T = 87.969 days
    a_merc = 5.791e10  # m
    e_merc = 0.2056
    T_merc = 87.969 * 86400  # s
    dphi_per_orbit = 6 * pi * G * M_sun / (a_merc * c ** 2 * (1 - e_merc ** 2))
    # Convert to arcsec: radians × (180/π) × 3600
    dphi_arcsec = dphi_per_orbit * 180 / pi * 3600
    # Per century: 100 years / T_merc orbits per year
    orbits_per_century = 100 * 365.25 * 86400 / T_merc
    precession_arcsec_century = dphi_arcsec * orbits_per_century
    results["mercury_precession_arcsec_century"] = round(precession_arcsec_century, 2)
    results["mercury_precession_expected"] = ANCHORS["mercury_precession_arcsec_century"]

    # 10. L1 Lagrange point distance: r_L1 ≈ a × (M_earth/(3M_sun))^(1/3)
    r_L1 = a_earth * (M_earth / (3 * M_sun)) ** (1.0 / 3)
    results["L1_distance_km"] = round(r_L1 / 1e3, 0)
    results["L1_expected_km"] = 1.5e6  # ~1.5 million km

    # 11. Tidal acceleration on Earth from Moon:
    #     a_tidal = 2GM_moon R_earth / d³
    a_tidal = 2 * G * M_moon * R_earth / a_moon ** 3
    results["tidal_accel_moon_ms2"] = a_tidal
    results["tidal_accel_expected_ms2"] = 1.1e-6  # ~1.1 μm/s²

    # 12. Gravitational binding energy of Earth:
    #     U = -3GM²/(5R) (uniform density sphere)
    U_bind = 3 * G * M_earth ** 2 / (5 * R_earth)
    results["U_bind_earth_J"] = U_bind
    results["U_bind_expected_J"] = 2.24e32  # ~2.24 × 10³² J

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

    check("Surface gravity g [m/s²]",
          derived["g_earth_ms2"], derived["g_earth_expected_ms2"], tol_pct=0.5)
    check("Escape velocity Earth [km/s]",
          derived["v_esc_earth_kms"], derived["v_esc_earth_expected_kms"], tol_pct=0.5)
    check("Escape velocity Moon [km/s]",
          derived["v_esc_moon_kms"], derived["v_esc_moon_expected_kms"], tol_pct=2.0)
    check("Kepler T_Earth [s]",
          derived["T_earth_kepler_s"], derived["T_earth_expected_s"], tol_pct=1.0)
    check("Kepler T_Moon [s]",
          derived["T_moon_kepler_s"], derived["T_moon_expected_s"], tol_pct=2.0)
    check("Schwarzschild radius Sun [m]",
          derived["r_s_sun_m"], derived["r_s_sun_expected_m"], tol_pct=1.0)
    check("Orbital velocity Earth [km/s]",
          derived["v_orb_earth_kms"], derived["v_orb_earth_expected_kms"], tol_pct=0.5)
    check("Pendulum T (1m) [s]",
          derived["pendulum_1m_s"], derived["pendulum_1m_expected_s"], tol_pct=0.5)
    check("Mercury GR precession [″/cy]",
          derived["mercury_precession_arcsec_century"], derived["mercury_precession_expected"], tol_pct=2.0)
    check("L1 Lagrange point [km]",
          derived["L1_distance_km"], derived["L1_expected_km"], tol_pct=5.0)
    check("Tidal acceleration Moon [m/s²]",
          derived["tidal_accel_moon_ms2"], derived["tidal_accel_expected_ms2"], tol_pct=10.0)
    check("Gravitational binding E [J]",
          derived["U_bind_earth_J"], derived["U_bind_expected_J"], tol_pct=5.0)

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(derived, checks):
    chain = SolaceChain(chain_prefix="CLASSICAL-VERIFY")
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
        chain.add("classical.{}.solace".format(
            c["name"].replace(" ", "_").replace("/", "_")[:30]), fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("CLASSICAL MECHANICS & GRAVITATION DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Orbital mechanics, Kepler, GR precession, oscillators")
    print("  Sources: IAU 2015, JPL Horizons, NIST CODATA, Goldstein")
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
        "domain": "classical_mechanics",
        "status": "absorbed",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "NIST CODATA 2018",
            "IAU 2015 nominal values",
            "JPL Horizons",
            "Goldstein, Classical Mechanics (3rd ed.)",
        ],
        "anchors": {k: v for k, v in ANCHORS.items()},
        "derived": {k: v for k, v in derived.items()},
        "verification": {
            "checks_total": len(checks), "checks_passed": n_pass,
            "drift_score": drift, "details": checks,
        },
        "chain": {"chain_id": chain.chain_id, "blocks": len(chain.blocks), "valid": valid},
    }
    out_path = ROOT / "public" / "results" / "classical_mechanics_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    chain.save(ROOT / "results" / "classical_mechanics_verification")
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
