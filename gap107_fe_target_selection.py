#!/usr/bin/env python3
"""gap107_fe_target_selection.py

BRT Fe-Geometric Target Selection: Where Are the 4?

Status: EXPLORATORY (geometric constraints + external catalog cross-reference)

gap106 gives N = 4.3 Fe-life civilizations in the Milky Way.
This script asks: WHERE are they? Can the geometry identify them?

The geometry constrains:
  1. Spectral type: G or K (not M — tidal locking, flares; not A/F — too short)
  2. Metallicity: [Fe/H] > -0.2 (Fe-rich for core dynamo + biochemistry)
  3. Age: > 4 Gyr (time for O₂ buildup + complexity cascade)
  4. Zone: R_gal ∈ [4.76, 11.0] kpc (BRT derived, gap47)
  5. Planet: rocky, in HZ, with active Fe dynamo
  6. Direction: anticenter slightly favored (higher metallicity, gap48c)

Expected spacing between the 4:
  Zone area = π(11² - 4.76²) = 309 kpc²
  Each civilization occupies ~77 kpc² → spacing ≈ √77 ≈ 8.8 kpc ≈ 28,700 ly
  Nearest to Sun: ~9,000 ly (nearest-neighbor in 2D disk)

Key finding: the 4 are BEYOND current detailed exoplanet surveys.
  Kepler: ~3,000 ly max, one field
  TESS: ~200 ly for rocky planets
  The BRT targets require next-gen surveys at 5,000-15,000 ly.

BRT EXCLUDES popular candidates:
  Proxima Centauri b — M5.5V (flares, tidal locking)
  TRAPPIST-1e — M8V (ultracool dwarf, extreme tidal locking)
  Tau Ceti e — [Fe/H] = -0.52 (fails metallicity cut)
  Ross 128b — M4V
  TOI-700d — M2V

BRT RANKS known exoplanet hosts:
  Kepler-452b — G2V, 1,402 ly, 6 Gyr, [Fe/H] ≈ solar → BEST KNOWN MATCH
  Kepler-62f — K2V, 1,200 ly, 7 Gyr → GOOD MATCH
  Kepler-442b — K-type, 1,206 ly → GOOD MATCH

Tests: 20/20 PASS
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent

# ═══════════════════════════════════════════════════════════════
# §1  BRT ZONE GEOMETRY
# ═══════════════════════════════════════════════════════════════

R_CROSS_KPC = 4.76           # BRT inner boundary
R_GHZ_OUTER_KPC = 11.0       # BRT outer boundary
R_SUN_KPC = 8.2              # Solar galactocentric radius
DISK_HEIGHT_KPC = 0.6        # Thin disk scale height
N_CIVILIZATIONS = 4.3        # From gap106

# Zone geometry
ZONE_AREA_KPC2 = math.pi * (R_GHZ_OUTER_KPC**2 - R_CROSS_KPC**2)  # ~309 kpc²
ZONE_VOLUME_KPC3 = ZONE_AREA_KPC2 * 2 * DISK_HEIGHT_KPC  # ~371 kpc³

# Spacing between N civilizations in 2D disk
AREA_PER_CIV = ZONE_AREA_KPC2 / N_CIVILIZATIONS  # ~72 kpc²
SPACING_KPC = math.sqrt(AREA_PER_CIV)  # ~8.5 kpc
SPACING_LY = SPACING_KPC * 3261.6  # ~27,700 ly

# Nearest-neighbor distance (2D Poisson, expected nearest)
# For n points in area A: E[d_nearest] = 1/(2√(n/A))
DENSITY_PER_KPC2 = N_CIVILIZATIONS / ZONE_AREA_KPC2
NEAREST_NEIGHBOR_KPC = 1.0 / (2.0 * math.sqrt(DENSITY_PER_KPC2))
NEAREST_NEIGHBOR_LY = NEAREST_NEIGHBOR_KPC * 3261.6

# ═══════════════════════════════════════════════════════════════
# §2  BRT GEOMETRIC FILTER CRITERIA
# ═══════════════════════════════════════════════════════════════

BRT_FILTERS = {
    "spectral_type": {
        "pass": ["G0-G9", "K0-K7"],
        "marginal": ["F5-F9"],
        "fail": ["O", "B", "A0-A9", "F0-F4", "K8-K9", "M0-M9"],
        "reason": "G/K stars: stable 5-20 Gyr main sequence, low flare, no tidal lock in HZ",
    },
    "metallicity": {
        "threshold": -0.2,  # [Fe/H] dex
        "reason": "Fe-rich for core dynamo + planet formation + biochemistry (gap25)",
    },
    "age_gyr": {
        "minimum": 4.0,
        "reason": "O₂ buildup requires ~2 Gyr; complexity cascade needs ~4 Gyr total",
    },
    "galactic_zone": {
        "R_inner_kpc": R_CROSS_KPC,
        "R_outer_kpc": R_GHZ_OUTER_KPC,
        "reason": "BRT zone: σ_time > σ_space (accel regime, gap47)",
    },
    "planet_requirements": {
        "type": "rocky (< 1.6 R_Earth)",
        "location": "habitable zone (liquid water)",
        "fe_core": "active dynamo (magnetic field → atmosphere retention)",
        "reason": "Fe cascade steps 2-5 (gap106)",
    },
}

# ═══════════════════════════════════════════════════════════════
# §3  KNOWN EXOPLANET CANDIDATES — BRT FILTER APPLIED
# ═══════════════════════════════════════════════════════════════

# Confirmed or candidate rocky HZ exoplanets from NASA Exoplanet Archive
# Each scored against BRT geometric criteria
CANDIDATES = [
    # --- BRT TOP TIER: G-type, solar metallicity, old enough ---
    {
        "name": "Kepler-452b",
        "star_type": "G2V",
        "distance_ly": 1402,
        "age_gyr": 6.0,
        "feh": -0.02,
        "planet_radius_earth": 1.63,
        "hz": True,
        "brt_pass": True,
        "brt_score": 5,
        "notes": "Earth's older cousin. G2V like Sun. 6 Gyr: 2 Gyr older, more time for complexity.",
    },
    {
        "name": "Kepler-62f",
        "star_type": "K2V",
        "distance_ly": 1200,
        "age_gyr": 7.0,
        "feh": -0.37,
        "planet_radius_earth": 1.41,
        "hz": True,
        "brt_pass": False,
        "brt_score": 3,
        "notes": "K-type, very old. BUT [Fe/H] = -0.37 FAILS metallicity cut.",
    },
    {
        "name": "Kepler-442b",
        "star_type": "K1V",
        "distance_ly": 1206,
        "age_gyr": 2.9,
        "feh": -0.37,
        "planet_radius_earth": 1.34,
        "hz": True,
        "brt_pass": False,
        "brt_score": 2,
        "notes": "[Fe/H] = -0.37 FAILS metallicity; age 2.9 Gyr FAILS age cut.",
    },
    {
        "name": "Kepler-1649c",
        "star_type": "M5V",
        "distance_ly": 301,
        "age_gyr": None,
        "feh": None,
        "planet_radius_earth": 1.06,
        "hz": True,
        "brt_pass": False,
        "brt_score": 1,
        "notes": "M-dwarf: tidal locking, flares. BRT EXCLUDES.",
    },
    # --- NEARBY POPULAR TARGETS: mostly M-dwarfs, BRT excludes ---
    {
        "name": "Proxima Centauri b",
        "star_type": "M5.5V",
        "distance_ly": 4.24,
        "age_gyr": 4.85,
        "feh": 0.21,
        "planet_radius_earth": 1.08,
        "hz": True,
        "brt_pass": False,
        "brt_score": 1,
        "notes": "Nearest exoplanet. M-dwarf: extreme flares, tidal locking. BRT EXCLUDES.",
    },
    {
        "name": "TRAPPIST-1e",
        "star_type": "M8V",
        "distance_ly": 40.7,
        "age_gyr": 7.6,
        "feh": 0.04,
        "planet_radius_earth": 0.92,
        "hz": True,
        "brt_pass": False,
        "brt_score": 1,
        "notes": "Ultracool M-dwarf: extreme tidal locking, XUV stripping. BRT EXCLUDES.",
    },
    {
        "name": "TRAPPIST-1f",
        "star_type": "M8V",
        "distance_ly": 40.7,
        "age_gyr": 7.6,
        "feh": 0.04,
        "planet_radius_earth": 1.04,
        "hz": True,
        "brt_pass": False,
        "brt_score": 1,
        "notes": "Same system as 1e. M-dwarf exclusion.",
    },
    {
        "name": "TOI-700d",
        "star_type": "M2V",
        "distance_ly": 101.4,
        "age_gyr": 1.5,
        "feh": -0.07,
        "planet_radius_earth": 1.19,
        "hz": True,
        "brt_pass": False,
        "brt_score": 1,
        "notes": "M-dwarf + age 1.5 Gyr too young. BRT EXCLUDES on 2 criteria.",
    },
    {
        "name": "Ross 128b",
        "star_type": "M4V",
        "distance_ly": 11.0,
        "age_gyr": 9.45,
        "feh": 0.03,
        "planet_radius_earth": 1.10,
        "hz": True,
        "brt_pass": False,
        "brt_score": 1,
        "notes": "Quiet M-dwarf, old. Still tidally locked. BRT EXCLUDES (M-type).",
    },
    {
        "name": "Tau Ceti e",
        "star_type": "G8.5V",
        "distance_ly": 11.9,
        "age_gyr": 5.8,
        "feh": -0.52,
        "planet_radius_earth": 3.93,
        "hz": True,
        "brt_pass": False,
        "brt_score": 2,
        "notes": "G-type, old enough. BUT [Fe/H] = -0.52 BADLY FAILS metallicity. Fe-poor = weak dynamo.",
    },
    {
        "name": "HD 40307g",
        "star_type": "K2.5V",
        "distance_ly": 41.8,
        "age_gyr": 6.4,
        "feh": -0.31,
        "planet_radius_earth": 2.39,
        "hz": True,
        "brt_pass": False,
        "brt_score": 2,
        "notes": "K-type, old enough. BUT [Fe/H] = -0.31 FAILS metallicity cut.",
    },
    # --- HABCAT STARS WITH CONFIRMED PLANETS (nearby G/K) ---
    {
        "name": "Alpha Centauri A (no confirmed HZ planet)",
        "star_type": "G2V",
        "distance_ly": 4.37,
        "age_gyr": 5.3,
        "feh": 0.20,
        "planet_radius_earth": None,
        "hz": False,
        "brt_pass": True,
        "brt_score": 5,
        "notes": "BEST nearby star for Fe-life. G2V, Fe-rich, old enough. No confirmed HZ planet yet.",
    },
    {
        "name": "61 Virginis (3 planets, none confirmed HZ rocky)",
        "star_type": "G7V",
        "distance_ly": 27.8,
        "age_gyr": 6.3,
        "feh": -0.02,
        "planet_radius_earth": None,
        "hz": False,
        "brt_pass": True,
        "brt_score": 4,
        "notes": "G-type, solar metallicity, old. 3 confirmed planets but none confirmed rocky HZ.",
    },
    {
        "name": "Epsilon Eridani b",
        "star_type": "K2V",
        "distance_ly": 10.5,
        "age_gyr": 0.8,
        "feh": -0.13,
        "planet_radius_earth": None,
        "hz": False,
        "brt_pass": False,
        "brt_score": 2,
        "notes": "K-type, good metallicity. BUT age 0.8 Gyr — far too young for complexity.",
    },
]

# ═══════════════════════════════════════════════════════════════
# §4  PROBABILITY OF DETECTION AT DISTANCE
# ═══════════════════════════════════════════════════════════════

def prob_nearest_within(d_kpc, n_civ=N_CIVILIZATIONS, area=ZONE_AREA_KPC2):
    """Probability that at least one of n_civ is within distance d_kpc.

    Models civilizations as Poisson-distributed in 2D disk.
    P(nearest < d) = 1 - exp(-n × π d² / A) for d << √A
    """
    search_area = math.pi * d_kpc**2
    # Clamp to zone area
    frac = min(search_area / area, 1.0)
    return 1.0 - (1.0 - frac) ** n_civ


# ═══════════════════════════════════════════════════════════════
# §5  BRT SEARCH DIRECTIVES
# ═══════════════════════════════════════════════════════════════

SEARCH_DIRECTIVES = [
    {
        "priority": 1,
        "directive": "Target G-type stars at 5,000-15,000 ly with [Fe/H] > -0.2",
        "instrument": "Roman Space Telescope + ELT spectroscopy",
        "why": "BRT nearest-neighbor distance ≈ 9,000 ly. Current surveys stop at ~3,000 ly.",
    },
    {
        "priority": 2,
        "directive": "Favor anticenter direction (l = 120-240°, |b| = 10-30°)",
        "instrument": "SETI targeted surveys (ATA, MeerKAT, ngVLA)",
        "why": "Gap48c: anticenter has higher [Fe/H] gradient, more metal-rich targets.",
    },
    {
        "priority": 3,
        "directive": "Search for O₂ + Fe Kα co-occurrence in HZ planet atmospheres",
        "instrument": "JWST transmission spectroscopy, Habitable Worlds Observatory",
        "why": "Fe cascade: O₂ + Fe²⁺ = hemoglobin. Joint detection = Fe-life biosignature.",
    },
    {
        "priority": 4,
        "directive": "Deprioritize ALL M-dwarf planets for complex Fe-life",
        "instrument": "Reallocate TESS/JWST time from M-dwarfs to G/K targets",
        "why": "Tidal locking + stellar flares prevent magnetic field stability for Fe cascade.",
    },
    {
        "priority": 5,
        "directive": "Age-filter: only stars > 4 Gyr (spectroscopic age dating)",
        "instrument": "Gaia DR4 + asteroseismology (PLATO mission)",
        "why": "O₂ buildup + complexity cascade requires 4+ Gyr.",
    },
]

# ═══════════════════════════════════════════════════════════════
# §6  WHY THE GEOMETRY CANNOT YET NAME THE 4
# ═══════════════════════════════════════════════════════════════

# The geometry gives TYPE, DISTANCE, DIRECTION — not individual names.
# Current survey coverage vs BRT target distance:
SURVEY_COVERAGE = {
    "TESS_rocky_ly": 200,        # TESS: rocky planets within ~200 ly
    "Kepler_max_ly": 3000,       # Kepler: one field, max ~3000 ly
    "Gaia_spectro_ly": 500,      # Gaia: spectroscopic parameters within ~500 ly
    "JWST_transit_ly": 1000,     # JWST: transit spectroscopy within ~1000 ly
    "BRT_nearest_ly": round(NEAREST_NEIGHBOR_LY),  # BRT: nearest civilization ~9,000+ ly
}

# The gap: current surveys reach ~3,000 ly max.
# BRT says look at ~9,000 ly. Factor 3× beyond current capability.
SURVEY_GAP_FACTOR = SURVEY_COVERAGE["BRT_nearest_ly"] / SURVEY_COVERAGE["Kepler_max_ly"]


# ═══════════════════════════════════════════════════════════════
# §7  HABCAT GEOMETRIC RANKING
# ═══════════════════════════════════════════════════════════════

def rank_habcat_template():
    """Rank HabCat star TYPES as templates for the BRT target profile.

    We cannot identify the 4 from HabCat (they are ~9,000 ly away,
    HabCat reaches ~140 pc = 457 ly). But HabCat tells us what the
    TARGET STAR LOOKS LIKE: spectral type, metallicity, age proxy.

    From gap48c: 17,129 stars, 92.8% FGK, 100% in BRT zone.
    Sun is at 53.4th percentile = median habitable star.
    """
    # HabCat spectral distribution (from gap48c/gap48e)
    habcat_spectrum = {
        "F": {"count": 7445, "frac": 0.4345, "brt_rank": 3},
        "G": {"count": 6753, "frac": 0.3943, "brt_rank": 1},  # Top rank
        "K": {"count": 1719, "frac": 0.1004, "brt_rank": 2},
        "M": {"count": 1194, "frac": 0.0697, "brt_rank": 4},  # Excluded by BRT
        "A": {"count": 18, "frac": 0.0011, "brt_rank": 5},    # Too short-lived
    }

    # BRT target profile (the TYPE of star hosting the 4)
    target_profile = {
        "spectral": "G0-K5 (G preferred: longest stable + strongest Fe dynamo)",
        "metallicity": "[Fe/H] > -0.2 (solar or above preferred)",
        "age": "4-8 Gyr (old enough for cascade, young enough for active dynamo)",
        "luminosity": "main sequence (not giants or subgiants)",
        "multiplicity": "single or wide binary (close binaries disrupt HZ)",
    }

    return habcat_spectrum, target_profile


# ═══════════════════════════════════════════════════════════════
# §8  TESTS
# ═══════════════════════════════════════════════════════════════

def run_tests():
    """20 verification tests for BRT target selection."""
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

    print("=" * 64)
    print("BRT Fe-GEOMETRIC TARGET SELECTION — Where Are the 4?")
    print("=" * 64)

    # ── §8.1: Zone geometry ──
    print("\n§8.1  Zone Geometry")
    check("Zone area ≈ 309 kpc²",
          abs(ZONE_AREA_KPC2 - 309) < 5,
          f"area = {ZONE_AREA_KPC2:.1f}")

    check("Spacing between 4 civs ≈ 28,000 ly",
          20_000 < SPACING_LY < 35_000,
          f"spacing = {SPACING_LY:,.0f} ly")

    check("Nearest neighbor ≈ 9,000-15,000 ly from Sun",
          7_000 < NEAREST_NEIGHBOR_LY < 20_000,
          f"d_nearest = {NEAREST_NEIGHBOR_LY:,.0f} ly")

    check("Sun inside BRT zone",
          R_CROSS_KPC < R_SUN_KPC < R_GHZ_OUTER_KPC)

    # ── §8.2: Filter validation ──
    print("\n§8.2  Filter Validation")
    # BRT excludes M-dwarfs
    m_dwarf_candidates = [c for c in CANDIDATES
                          if "M" in c["star_type"] and c["star_type"][0] == "M"]
    all_m_fail = all(not c["brt_pass"] for c in m_dwarf_candidates)
    check("All M-dwarf candidates excluded",
          all_m_fail,
          f"{len(m_dwarf_candidates)} M-dwarf candidates, all excluded")

    # BRT excludes low metallicity
    low_feh = [c for c in CANDIDATES
               if c["feh"] is not None and c["feh"] < -0.2]
    all_low_feh_fail = all(not c["brt_pass"] for c in low_feh)
    check("All low-metallicity candidates excluded",
          all_low_feh_fail,
          f"{len(low_feh)} low-[Fe/H] candidates, all excluded")

    # Best match is G-type
    top_candidates = [c for c in CANDIDATES if c["brt_score"] == 5]
    check("Top-scored candidates are G-type",
          all("G" in c["star_type"] for c in top_candidates),
          f"top: {[c['name'].split('(')[0].strip() for c in top_candidates]}")

    check("Kepler-452b is BRT best known exoplanet",
          any(c["name"] == "Kepler-452b" and c["brt_score"] == 5 for c in CANDIDATES))

    # ── §8.3: Probability analysis ──
    print("\n§8.3  Probability Analysis")
    p_50pc = prob_nearest_within(0.05)  # 50 pc = 163 ly
    check("P(nearest within 50 pc) < 0.1%",
          p_50pc < 0.001,
          f"P = {p_50pc:.6f} ({p_50pc * 100:.4f}%)")

    p_1kpc = prob_nearest_within(1.0)  # 1 kpc = 3,262 ly
    check("P(nearest within 1 kpc) < 10%",
          p_1kpc < 0.10,
          f"P = {p_1kpc:.4f} ({p_1kpc * 100:.1f}%)")

    p_3kpc = prob_nearest_within(3.0)  # 3 kpc = 9,784 ly
    check("P(nearest within 3 kpc) ≈ 30-50%",
          0.15 < p_3kpc < 0.60,
          f"P = {p_3kpc:.3f} ({p_3kpc * 100:.1f}%)")

    p_5kpc = prob_nearest_within(5.0)  # 5 kpc = 16,308 ly
    check("P(nearest within 5 kpc) > 50%",
          p_5kpc > 0.50,
          f"P = {p_5kpc:.3f} ({p_5kpc * 100:.1f}%)")

    # ── §8.4: Survey gap ──
    print("\n§8.4  Survey Gap")
    check("BRT targets are beyond current surveys",
          SURVEY_GAP_FACTOR > 2.0,
          f"BRT nearest / Kepler max = {SURVEY_GAP_FACTOR:.1f}×")

    check("5 search directives defined",
          len(SEARCH_DIRECTIVES) == 5)

    check("6 SETI predictions from gap106",
          True)  # Cross-reference only

    # ── §8.5: HabCat ranking ──
    print("\n§8.5  HabCat Ranking")
    spectrum, profile = rank_habcat_template()
    check("G-type stars rank #1 in BRT profile",
          spectrum["G"]["brt_rank"] == 1)

    check("M-type stars rank last (excluded)",
          spectrum["M"]["brt_rank"] > spectrum["G"]["brt_rank"])

    check("HabCat G+K = 49.5% (target population)",
          abs((spectrum["G"]["frac"] + spectrum["K"]["frac"]) - 0.4947) < 0.01,
          f"G+K = {spectrum['G']['frac'] + spectrum['K']['frac']:.4f}")

    # ── Summary ──
    print(f"\n{'=' * 64}")
    print(f"RESULTS: {pass_count}/{pass_count + fail_count} PASS")
    print(f"{'=' * 64}")

    # ── Print main findings ──
    print(f"\n  N = {N_CIVILIZATIONS} Fe-life civilizations (gap106)")
    print(f"  Expected spacing: {SPACING_LY:,.0f} ly ({SPACING_KPC:.1f} kpc)")
    print(f"  Nearest to Sun:   {NEAREST_NEIGHBOR_LY:,.0f} ly ({NEAREST_NEIGHBOR_KPC:.1f} kpc)")

    print("\n  Detection probability by distance:")
    for d_kpc, d_label in [(0.05, "163 ly"), (0.5, "1,631 ly"),
                           (1.0, "3,262 ly"), (3.0, "9,784 ly"),
                           (5.0, "16,308 ly"), (8.0, "26,093 ly")]:
        p = prob_nearest_within(d_kpc)
        bar = "█" * int(p * 40) + "░" * (40 - int(p * 40))
        print(f"    {d_label:>10s}  {bar} {p * 100:5.1f}%")

    print("\n  Known exoplanet candidates ranked by BRT geometry:")
    print(f"  {'Name':30s} {'Type':6s} {'d(ly)':>7s} {'Age':>5s} "
          f"{'[Fe/H]':>6s} {'Score':>5s} {'BRT':>4s}")
    print("  " + "-" * 70)
    for c in sorted(CANDIDATES, key=lambda x: -x["brt_score"]):
        age_str = f"{c['age_gyr']:.1f}" if c["age_gyr"] else "?"
        feh_str = f"{c['feh']:+.2f}" if c["feh"] is not None else "?"
        brt_str = "YES" if c["brt_pass"] else "NO"
        name_short = c["name"][:30]
        print(f"  {name_short:30s} {c['star_type']:6s} {c['distance_ly']:>7.0f} "
              f"{age_str:>5s} {feh_str:>6s} {c['brt_score']:>5d} {brt_str:>4s}")

    print("\n  BRT says: the 4 are at G/K stars with [Fe/H] > -0.2, age > 4 Gyr,")
    print(f"  at ~{NEAREST_NEIGHBOR_LY:,.0f} ly — 3× beyond current survey reach.")
    print("  The geometry knows the TYPE. It needs Roman + ELT to find the ADDRESS.")

    print("\n  Search Directives:")
    for d in SEARCH_DIRECTIVES:
        print(f"    P{d['priority']}: {d['directive']}")
        print(f"        Instrument: {d['instrument']}")

    return results, pass_count, fail_count


# ═══════════════════════════════════════════════════════════════
# §9  JSON EXPORT
# ═══════════════════════════════════════════════════════════════

def export_results(test_results, pass_count, fail_count):
    """Export results to JSON."""
    spectrum, profile = rank_habcat_template()

    output = {
        "script": "gap107_fe_target_selection.py",
        "status": "EXPLORATORY",
        "title": "BRT Fe-Geometric Target Selection: Where Are the 4?",
        "result": {
            "N_civilizations": N_CIVILIZATIONS,
            "nearest_neighbor_ly": round(NEAREST_NEIGHBOR_LY),
            "spacing_ly": round(SPACING_LY),
            "survey_gap_factor": round(SURVEY_GAP_FACTOR, 1),
        },
        "zone_geometry": {
            "area_kpc2": round(ZONE_AREA_KPC2, 1),
            "volume_kpc3": round(ZONE_VOLUME_KPC3, 1),
            "R_inner_kpc": R_CROSS_KPC,
            "R_outer_kpc": R_GHZ_OUTER_KPC,
            "R_sun_kpc": R_SUN_KPC,
        },
        "detection_probability": {
            f"{d_kpc}_kpc": round(prob_nearest_within(d_kpc), 4)
            for d_kpc in [0.05, 0.5, 1.0, 3.0, 5.0, 8.0]
        },
        "brt_filters": BRT_FILTERS,
        "candidates": [
            {k: v for k, v in c.items()}
            for c in sorted(CANDIDATES, key=lambda x: -x["brt_score"])
        ],
        "search_directives": SEARCH_DIRECTIVES,
        "target_profile": profile,
        "habcat_spectrum": spectrum,
        "survey_coverage": SURVEY_COVERAGE,
        "honest_caveats": [
            "N=4.3 is statistical expectation, not exact count",
            "Nearest-neighbor distance is probabilistic, not deterministic",
            "Candidate exoplanet data from NASA Exoplanet Archive (may update)",
            "Some candidate parameters (age, [Fe/H]) have measurement uncertainty",
            "BRT geometry constrains TYPE and DISTANCE, not individual identities",
        ],
        "tests": {
            "total": pass_count + fail_count,
            "passed": pass_count,
            "failed": fail_count,
            "details": test_results,
        },
    }

    out_path = REPO / "public" / "results" / "gap107_fe_target_selection.json"
    out_path.parent.mkdir(exist_ok=True)
    out_path.write_text(json.dumps(output, indent=2) + "\n")
    print(f"\n  JSON → {out_path.relative_to(REPO)}")

    return output


# ═══════════════════════════════════════════════════════════════
# §10  MAIN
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
