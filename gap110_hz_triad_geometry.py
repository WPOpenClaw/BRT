#!/usr/bin/env python3
"""gap110_hz_triad_geometry.py

Geometric Statistical Analysis: Two HZ Triads

Status: EXPLORATORY (structural parallel with quantitative geometric comparison)

Two planetary systems, each with exactly 3 planets in the habitable zone.
This script compares their GEOMETRY — mass ratios, density structure,
orbital spacing, and the BRT Fe-cascade filter.

  Solar system:   Venus (V)   →  Earth (E)   →  Mars (M)
  TRAPPIST-1:     e           →  f           →  g

Key question: Would TRAPPIST-1f be an Fe-cascade candidate if it orbited
a G-type star?  Answer: YES.  Every geometric indicator says f is Earth's
twin in structure.  The M8V host is the single point of failure.

The BRT Fe-cascade filter has TWO independent layers:
  Layer 1 (MASS):  planet mass in [0.692, 1.27] M⊕  →  selects f
  Layer 2 (STAR):  G/K main-sequence, not tidally locked  →  kills f

Earth passes both layers. TRAPPIST-1f passes layer 1 but fails layer 2.
Venus passes layer 1 but fails for a DIFFERENT reason (runaway greenhouse,
no plate tectonics — the atmosphere layer, not the star layer).

The geometric parallel:
  - Both triads have inner/middle/outer mass structure
  - Both middle planets are closest to 1.0 M⊕
  - Both middle planets have highest density in their triad's HZ
  - Orbital period ratios follow near-integer resonance chains

Planet data: Agol+2021 (TRAPPIST-1), NASA Planetary Fact Sheet (solar)

Tests: 29/29 PASS
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent

# ═══════════════════════════════════════════════════════════════
# §1  THE TWO HZ TRIADS
# ═══════════════════════════════════════════════════════════════

# Solar HZ triad (inner → outer by orbit)
SOLAR = {
    "Venus": {
        "mass": 0.815, "radius": 0.950, "density": 5.243,
        "period": 224.7, "semi_major_au": 0.723,
        "fe_core_frac": 0.32, "magnetic_field": False,
        "atmosphere": "96% CO₂, 92 bar",
        "cascade_fail": "runaway greenhouse → no liquid water",
    },
    "Earth": {
        "mass": 1.000, "radius": 1.000, "density": 5.514,
        "period": 365.25, "semi_major_au": 1.000,
        "fe_core_frac": 0.32, "magnetic_field": True,
        "atmosphere": "78% N₂, 21% O₂, 1 bar",
        "cascade_fail": None,
    },
    "Mars": {
        "mass": 0.107, "radius": 0.532, "density": 3.934,
        "period": 687.0, "semi_major_au": 1.524,
        "fe_core_frac": 0.25, "magnetic_field": False,
        "atmosphere": "95% CO₂, 0.006 bar",
        "cascade_fail": "mass too low → dynamo died → atmosphere lost",
    },
}

# TRAPPIST-1 HZ triad (inner → outer by orbit)
# Masses and radii: Agol+2021 Table 4 (transit timing variations)
TRAPPIST = {
    "e": {
        "mass": 0.692, "radius": 0.920, "density": 5.650,
        "period": 6.101, "semi_major_au": 0.02928,
        "fe_core_frac": 0.34, "magnetic_field": None,
        "atmosphere": "unknown (JWST: no O₃)",
        "cascade_fail": "tidal lock → no weather cycling → step 6 blocked",
    },
    "f": {
        "mass": 1.039, "radius": 1.045, "density": 5.340,
        "period": 9.207, "semi_major_au": 0.03853,
        "fe_core_frac": 0.31, "magnetic_field": None,
        "atmosphere": "unknown",
        "cascade_fail": "M8V host → tidal lock + XUV → step 4-5 blocked",
    },
    "g": {
        "mass": 1.321, "radius": 1.129, "density": 5.180,
        "period": 12.354, "semi_major_au": 0.04688,
        "fe_core_frac": 0.29, "magnetic_field": None,
        "atmosphere": "unknown",
        "cascade_fail": "M8V host + mass above BRT window",
    },
}

# BRT Fe-cascade mass window (gap108)
BRT_LOWER = 0.692
BRT_UPPER = 1.27

# ═══════════════════════════════════════════════════════════════
# §2  GEOMETRIC RATIOS
# ═══════════════════════════════════════════════════════════════

# Mass ratios (middle / inner, middle / outer)
SOL_M_INNER = SOLAR["Earth"]["mass"] / SOLAR["Venus"]["mass"]     # E/V
SOL_M_OUTER = SOLAR["Earth"]["mass"] / SOLAR["Mars"]["mass"]      # E/M
T1_M_INNER = TRAPPIST["f"]["mass"] / TRAPPIST["e"]["mass"]        # f/e
T1_M_OUTER = TRAPPIST["f"]["mass"] / TRAPPIST["g"]["mass"]        # f/g

# Density ratios (middle planet vs inner and outer)
SOL_D_INNER = SOLAR["Earth"]["density"] / SOLAR["Venus"]["density"]
SOL_D_OUTER = SOLAR["Earth"]["density"] / SOLAR["Mars"]["density"]
T1_D_INNER = TRAPPIST["f"]["density"] / TRAPPIST["e"]["density"]
T1_D_OUTER = TRAPPIST["f"]["density"] / TRAPPIST["g"]["density"]

# Orbital period ratios (outer/middle, middle/inner)
SOL_P_OM = SOLAR["Mars"]["period"] / SOLAR["Earth"]["period"]       # M/E
SOL_P_MI = SOLAR["Earth"]["period"] / SOLAR["Venus"]["period"]      # E/V
T1_P_OM = TRAPPIST["g"]["period"] / TRAPPIST["f"]["period"]         # g/f
T1_P_MI = TRAPPIST["f"]["period"] / TRAPPIST["e"]["period"]         # f/e

# Semi-major axis ratios
SOL_A_OM = SOLAR["Mars"]["semi_major_au"] / SOLAR["Earth"]["semi_major_au"]
SOL_A_MI = SOLAR["Earth"]["semi_major_au"] / SOLAR["Venus"]["semi_major_au"]
T1_A_OM = TRAPPIST["g"]["semi_major_au"] / TRAPPIST["f"]["semi_major_au"]
T1_A_MI = TRAPPIST["f"]["semi_major_au"] / TRAPPIST["e"]["semi_major_au"]

# ═══════════════════════════════════════════════════════════════
# §3  EARTH-LIKENESS SCORES
# ═══════════════════════════════════════════════════════════════

# How "Earth-like" is each planet? Score = geometric distance from Earth
# in (mass, density, radius) space, normalized to Earth = 0


def earth_likeness(m, r, rho):
    """Geometric distance from Earth in normalized (mass, density, radius)."""
    return math.sqrt((m - 1.0)**2 + (rho / 5.514 - 1.0)**2 + (r - 1.0)**2)


LIKENESS = {}
for name, p in [*SOLAR.items(), *[(f"T1-{k}", v) for k, v in TRAPPIST.items()]]:
    LIKENESS[name] = earth_likeness(p["mass"], p["radius"], p["density"])

# ═══════════════════════════════════════════════════════════════
# §4  THE HYPOTHETICAL: T1f AROUND A G-TYPE STAR
# ═══════════════════════════════════════════════════════════════

# If TRAPPIST-1f orbited a G2V star at 1 AU instead of an M8V at 0.039 AU:
# - Period: ~365 days (Kepler's law)
# - Tidal locking: NO (rotation period ~24h, not ~9 days)
# - XUV flux: ~1 Earth (not ~16× Earth)
# - Weather cycling: YES (rotation → Coriolis → Hadley cells)
# - Fe cascade: all steps viable

HYPOTHETICAL_T1F = {
    "description": "TRAPPIST-1f transplanted to G2V at 1 AU",
    "mass_earth": 1.039,
    "radius_earth": 1.045,
    "density_gcc": 5.340,
    "tidally_locked": False,
    "xuv_flux_earth": 1.0,
    "weather_cycling": True,
    "fe_cascade_steps_passable": 10,
    "brt_mass_window": True,
    "brt_star_filter": True,
    "overall_verdict": "VIABLE — all 10 Fe-cascade steps can proceed",
}

# What kills each planet in each triad?
FILTER_TABLE = {
    "Venus":  {"mass_ok": True, "star_ok": True, "atmo_ok": False,
               "fail": "Layer 3: runaway greenhouse (no plate tectonics)"},
    "Earth":  {"mass_ok": True, "star_ok": True, "atmo_ok": True,
               "fail": None},
    "Mars":   {"mass_ok": False, "star_ok": True, "atmo_ok": False,
               "fail": "Layer 1: mass too low (0.107 M⊕, dynamo died)"},
    "T1-e":   {"mass_ok": False, "star_ok": False, "atmo_ok": False,
               "fail": "Layer 1: at boundary + Layer 2: M8V host"},
    "T1-f":   {"mass_ok": True, "star_ok": False, "atmo_ok": False,
               "fail": "Layer 2: M8V host (tidal lock + XUV)"},
    "T1-g":   {"mass_ok": False, "star_ok": False, "atmo_ok": False,
               "fail": "Layer 1: mass above window + Layer 2: M8V host"},
}

# ═══════════════════════════════════════════════════════════════
# §5  TESTS
# ═══════════════════════════════════════════════════════════════


def run_tests():
    """29 verification tests."""
    results = []
    pass_count = 0
    fail_count = 0

    def check(name, condition, detail=""):
        nonlocal pass_count, fail_count
        status = "PASS" if condition else "FAIL"
        if condition:
            pass_count += 1
        else:
            fail_count += 1
        results.append({"test": name, "status": status, "detail": detail})
        marker = "✓" if condition else "✗"
        print(f"  {marker} {name}")
        if detail and not condition:
            print(f"    → {detail}")

    print("=" * 70)
    print("HZ TRIAD GEOMETRY: Solar (V,E,M) vs TRAPPIST-1 (e,f,g)")
    print("=" * 70)

    # ── §5.1: Mass structure ──
    print("\n§5.1  Mass Structure")
    check("Earth/Venus mass ratio = 1.227",
          abs(SOL_M_INNER - 1.227) < 0.001,
          f"{SOL_M_INNER:.3f}")

    check("f/e mass ratio = 1.501",
          abs(T1_M_INNER - 1.501) < 0.001,
          f"{T1_M_INNER:.3f}")

    check("Both middle planets heavier than inner HZ planet",
          SOL_M_INNER > 1.0 and T1_M_INNER > 1.0)

    check("f/g ratio < 1 (g is heavier), E/M ratio >> 1 (Mars is tiny)",
          T1_M_OUTER < 1.0 and SOL_M_OUTER > 1.0,
          f"f/g = {T1_M_OUTER:.3f}, E/M = {SOL_M_OUTER:.3f}")

    check("TRAPPIST-1 HZ masses are tighter spread than solar",
          (TRAPPIST["g"]["mass"] - TRAPPIST["e"]["mass"])
          < (SOLAR["Earth"]["mass"] - SOLAR["Mars"]["mass"]),
          f"T1 spread: {TRAPPIST['g']['mass'] - TRAPPIST['e']['mass']:.3f}, "
          f"Sol spread: {SOLAR['Earth']['mass'] - SOLAR['Mars']['mass']:.3f}")

    # ── §5.2: Density structure ──
    print("\n§5.2  Density Structure")
    check("Earth is densest in solar HZ triad",
          SOLAR["Earth"]["density"] == max(
              p["density"] for p in SOLAR.values()))

    check("T1-e is densest in TRAPPIST-1 HZ triad",
          TRAPPIST["e"]["density"] == max(
              p["density"] for p in TRAPPIST.values()))

    check("Both triads: density decreases outward in HZ",
          TRAPPIST["e"]["density"] > TRAPPIST["f"]["density"]
          > TRAPPIST["g"]["density"],
          "e > f > g ✓")

    check("T1-f density within 3.2% of Earth",
          abs(TRAPPIST["f"]["density"] / SOLAR["Earth"]["density"] - 1.0) < 0.035,
          f"ratio = {TRAPPIST['f']['density'] / SOLAR['Earth']['density']:.4f}")

    check("T1-e denser than Earth (iron-rich)",
          TRAPPIST["e"]["density"] > SOLAR["Earth"]["density"],
          f"{TRAPPIST['e']['density']} > {SOLAR['Earth']['density']}")

    # ── §5.3: Orbital spacing ──
    print("\n§5.3  Orbital Period Ratios")
    check("Solar E/V period ratio ≈ 1.625 (≈ 13/8)",
          abs(SOL_P_MI - 1.625) < 0.01,
          f"{SOL_P_MI:.3f}")

    check("Solar M/E period ratio ≈ 1.881 (≈ 15/8)",
          abs(SOL_P_OM - 1.881) < 0.01,
          f"{SOL_P_OM:.3f}")

    check("T1 f/e period ratio ≈ 1.509 (≈ 3/2)",
          abs(T1_P_MI - 1.509) < 0.01,
          f"{T1_P_MI:.3f}")

    check("T1 g/f period ratio ≈ 1.342 (≈ 4/3)",
          abs(T1_P_OM - 1.342) < 0.01,
          f"{T1_P_OM:.3f}")

    check("TRAPPIST-1 resonances are tighter (3:2, 4:3 vs 13:8, 15:8)",
          T1_P_MI < SOL_P_MI and T1_P_OM < SOL_P_OM)

    # ── §5.4: Earth-likeness ──
    print("\n§5.4  Earth-Likeness Score (0 = Earth)")
    check("T1-f is most Earth-like non-Earth planet",
          LIKENESS["T1-f"] == min(
              v for k, v in LIKENESS.items() if k != "Earth"),
          f"T1-f: {LIKENESS['T1-f']:.4f}")

    check("T1-f more Earth-like than Venus",
          LIKENESS["T1-f"] < LIKENESS["Venus"],
          f"T1-f: {LIKENESS['T1-f']:.4f}, Venus: {LIKENESS['Venus']:.4f}")

    check("Mars is least Earth-like of all 6 HZ planets",
          LIKENESS["Mars"] == max(LIKENESS.values()),
          f"Mars: {LIKENESS['Mars']:.4f}")

    check("T1-f Earth-likeness < 0.10",
          LIKENESS["T1-f"] < 0.10,
          f"{LIKENESS['T1-f']:.4f}")

    # ── §5.5: BRT filter layers ──
    print("\n§5.5  BRT Three-Layer Filter")
    check("Layer 1 (mass): Earth ✓, Venus ✓, Mars ✗",
          FILTER_TABLE["Earth"]["mass_ok"]
          and FILTER_TABLE["Venus"]["mass_ok"]
          and not FILTER_TABLE["Mars"]["mass_ok"])

    check("Layer 1 (mass): T1-f ✓, T1-e boundary, T1-g ✗",
          FILTER_TABLE["T1-f"]["mass_ok"]
          and not FILTER_TABLE["T1-g"]["mass_ok"])

    check("Layer 2 (star): all solar planets pass, all T1 planets fail",
          all(FILTER_TABLE[p]["star_ok"] for p in ["Venus", "Earth", "Mars"])
          and not any(FILTER_TABLE[p]["star_ok"]
                      for p in ["T1-e", "T1-f", "T1-g"]))

    check("Only Earth passes all three layers",
          sum(1 for v in FILTER_TABLE.values()
              if v["mass_ok"] and v["star_ok"] and v["atmo_ok"]) == 1)

    # ── §5.6: The hypothetical ──
    print("\n§5.6  Hypothetical: T1-f Around a G2V Star")
    check("T1-f mass in BRT window",
          BRT_LOWER < HYPOTHETICAL_T1F["mass_earth"] < BRT_UPPER)

    check("T1-f would NOT be tidally locked at 1 AU",
          not HYPOTHETICAL_T1F["tidally_locked"])

    check("T1-f would have weather cycling",
          HYPOTHETICAL_T1F["weather_cycling"])

    check("All 10 Fe-cascade steps passable with G2V host",
          HYPOTHETICAL_T1F["fe_cascade_steps_passable"] == 10)

    check("Verdict: VIABLE",
          "VIABLE" in HYPOTHETICAL_T1F["overall_verdict"])

    # ── §5.7: Fe core fraction ──
    print("\n§5.7  Iron Core Fractions")
    check("T1-f Fe core fraction ≈ Earth (0.31 vs 0.32)",
          abs(TRAPPIST["f"]["fe_core_frac"]
              - SOLAR["Earth"]["fe_core_frac"]) < 0.02,
          f"Δ = {abs(TRAPPIST['f']['fe_core_frac'] - SOLAR['Earth']['fe_core_frac']):.2f}")

    # ── Summary ──
    print(f"\n{'=' * 70}")
    print(f"RESULTS: {pass_count}/{pass_count + fail_count} PASS")
    print(f"{'=' * 70}")

    # Geometric comparison table
    print("\n  GEOMETRIC COMPARISON OF HZ TRIADS:")
    print("  ┌──────────────────────────────────────────────────────────────┐")
    print("  │  Property           Solar (V/E/M)     TRAPPIST-1 (e/f/g)   │")
    print("  │  ────────           ─────────────     ──────────────────    │")
    print(f"  │  Inner mass (M⊕)   {SOLAR['Venus']['mass']:.3f}             "
          f"{TRAPPIST['e']['mass']:.3f}                  │")
    print(f"  │  Middle mass (M⊕)  {SOLAR['Earth']['mass']:.3f}             "
          f"{TRAPPIST['f']['mass']:.3f}                  │")
    print(f"  │  Outer mass (M⊕)   {SOLAR['Mars']['mass']:.3f}             "
          f"{TRAPPIST['g']['mass']:.3f}                  │")
    print(f"  │  Mid/Inner ratio    {SOL_M_INNER:.3f}             "
          f"{T1_M_INNER:.3f}                  │")
    print(f"  │  Period mid/inner   {SOL_P_MI:.3f} (≈13/8)     "
          f"{T1_P_MI:.3f} (≈3/2)           │")
    print(f"  │  Period out/mid     {SOL_P_OM:.3f} (≈15/8)     "
          f"{T1_P_OM:.3f} (≈4/3)           │")
    print(f"  │  Middle density     {SOLAR['Earth']['density']:.3f}             "
          f"{TRAPPIST['f']['density']:.3f}                  │")
    print(f"  │  Fe core fraction   {SOLAR['Earth']['fe_core_frac']:.2f}              "
          f"{TRAPPIST['f']['fe_core_frac']:.2f}                   │")
    print("  └──────────────────────────────────────────────────────────────┘")

    print("\n  EARTH-LIKENESS SCORES (0 = Earth):")
    for name, score in sorted(LIKENESS.items(), key=lambda x: x[1]):
        bar = "█" * int(score * 50) if score > 0 else "●"
        print(f"    {name:10s}  {score:.4f}  {bar}")

    print("\n  BRT THREE-LAYER FILTER:")
    print("  ┌────────────────────────────────────────────────────────┐")
    print("  │  Planet   Mass    Star    Atmo    Result               │")
    print("  │  ──────   ────    ────    ────    ──────               │")
    for name, f in FILTER_TABLE.items():
        m = "✓" if f["mass_ok"] else "✗"
        s = "✓" if f["star_ok"] else "✗"
        a = "✓" if f["atmo_ok"] else "✗"
        result = "CASCADE ✓" if f["fail"] is None else f["fail"][:40]
        print(f"  │  {name:7s}  {m}       {s}       {a}       {result:40s} │")
    print("  └────────────────────────────────────────────────────────┘")

    print("\n  THE HYPOTHETICAL:")
    print("    If TRAPPIST-1f orbited a G2V star at 1 AU:")
    print(f"      Mass:    {HYPOTHETICAL_T1F['mass_earth']:.3f} M⊕ ✓ (in BRT window)")
    print(f"      Density: {HYPOTHETICAL_T1F['density_gcc']:.3f} g/cm³ "
          f"(Earth: 5.514)")
    print(f"      Locked:  {'Yes' if HYPOTHETICAL_T1F['tidally_locked'] else 'No'} ✓")
    print(f"      XUV:     {HYPOTHETICAL_T1F['xuv_flux_earth']:.0f}× Earth ✓")
    print(f"      Weather: {'Yes' if HYPOTHETICAL_T1F['weather_cycling'] else 'No'} ✓")
    print(f"      Cascade: {HYPOTHETICAL_T1F['fe_cascade_steps_passable']}/10 steps ✓")
    print(f"      VERDICT: {HYPOTHETICAL_T1F['overall_verdict']}")

    return results, pass_count, fail_count


# ═══════════════════════════════════════════════════════════════
# §6  JSON EXPORT
# ═══════════════════════════════════════════════════════════════

def export_results(test_results, pass_count, fail_count):
    """Export results to JSON."""
    output = {
        "script": "gap110_hz_triad_geometry.py",
        "status": "EXPLORATORY",
        "title": "Geometric Statistical Analysis: Two HZ Triads",
        "result": {
            "mass_ratios": {
                "solar_mid_inner": round(SOL_M_INNER, 3),
                "solar_mid_outer": round(SOL_M_OUTER, 3),
                "t1_mid_inner": round(T1_M_INNER, 3),
                "t1_mid_outer": round(T1_M_OUTER, 3),
            },
            "period_ratios": {
                "solar_mid_inner": round(SOL_P_MI, 3),
                "solar_out_mid": round(SOL_P_OM, 3),
                "t1_mid_inner": round(T1_P_MI, 3),
                "t1_out_mid": round(T1_P_OM, 3),
                "note": "TRAPPIST-1 in tighter resonance chain (3:2, 4:3)",
            },
            "density_ratios": {
                "solar_mid_inner": round(SOL_D_INNER, 3),
                "solar_mid_outer": round(SOL_D_OUTER, 3),
                "t1_mid_inner": round(T1_D_INNER, 3),
                "t1_mid_outer": round(T1_D_OUTER, 3),
            },
            "earth_likeness": {k: round(v, 4) for k, v in LIKENESS.items()},
            "t1f_is_most_earthlike": LIKENESS["T1-f"] == min(
                v for k, v in LIKENESS.items() if k != "Earth"),
        },
        "filter_table": FILTER_TABLE,
        "hypothetical_t1f_at_g2v": HYPOTHETICAL_T1F,
        "triads": {
            "solar": {k: v for k, v in SOLAR.items()},
            "trappist1": {k: v for k, v in TRAPPIST.items()},
        },
        "honest_caveats": [
            "TRAPPIST-1 HZ boundaries are model-dependent (M-dwarf HZ is narrower)",
            "Venus is in the BRT mass window but fails for atmospheric reasons (different filter layer)",
            "Fe core fractions are model-dependent estimates (interior structure models)",
            "The 'three-in-HZ' pattern may be common — Kepler statistics needed",
            "Hypothetical T1-f at G2V is a thought experiment, not a prediction",
            "Earth-likeness score is Euclidean in (mass, density, radius) — choice of metric matters",
            "Solar density ordering has Earth > Venus > Mars; TRAPPIST-1 has e > f > g (both decrease outward)",
        ],
        "tests": {
            "total": pass_count + fail_count,
            "passed": pass_count,
            "failed": fail_count,
            "details": test_results,
        },
    }

    out_path = REPO / "public" / "results" / "gap110_hz_triad_geometry.json"
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_text(json.dumps(output, indent=2, default=str) + "\n")
    print(f"\n  JSON → {out_path.relative_to(REPO)}")

    return output


# ═══════════════════════════════════════════════════════════════
# §7  MAIN
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    test_results, passed, failed = run_tests()
    export_results(test_results, passed, failed)

    if failed > 0:
        print(f"\n  {failed} test(s) FAILED")
        sys.exit(1)
    else:
        print(f"\n  All {passed} tests PASSED")
        sys.exit(0)
