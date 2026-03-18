#!/usr/bin/env python3
"""
gap47f_fermi_geometry.py — BRT geometric constraints on the Fermi Paradox

The gap47 series established:
  - BRT partitions galaxies into density (disordered) and accel (ordered) branches
  - The partition ratio is 7/8 (A/D = 0.870)
  - Accel branch = massive spirals = 2.5× more iron per unit mass
  - 54% of density branch can't retain metals (V_flat < 100 km/s)
  - Crossover radius r_cross ≈ 4-5 kpc separates ordered from disordered regimes

This gives CONCRETE GEOMETRIC CONSTRAINTS on where life can exist:

Level 1 — GALAXY SELECTION: Only accel-branch galaxies (massive spirals)
Level 2 — RADIAL ZONE: Beyond r_cross in the time-dominated (ordered) regime
Level 3 — METALLICITY: Stars with sufficient [Fe/H] for rocky planets
Level 4 — HABITABLE ZONE: Kepler occurrence rates within the geometric filter

Each level is a bounded filter: ΔS = tanh(σ) at a different scale.
The Fermi Paradox isn't "where is everybody?"
It's "you're looking at the whole sky when the geometry says look HERE."

Data sources (all public):
  - SPARC (Lelli+2016): galaxy branch classification
  - Milky Way structure: Bland-Hawthorn & Gerhard 2016
  - Kepler occurrence rates: Petigura+2013, Dressing & Charbonneau 2015
  - Galactic metallicity gradient: Genovali+2014 Cepheids
  - Galactic Habitable Zone: Lineweaver+2004, Prantzos 2008
"""

import json
import numpy as np
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import ASTRO, FUND
    _A0_MOND = ASTRO["a0_MOND_ms2"]
    _KPC_M = ASTRO["pc_m"] * 1e3
    _G = FUND["G_m3kgs2"]
except ImportError:
    _A0_MOND = 1.2e-10
    _KPC_M = 3.086e19
    _G = 6.6743e-11

ROOT = Path(__file__).resolve().parent


# ══════════════════════════════════════════════════════════════════════
# PUBLIC DATA: Milky Way parameters
# Sources cited inline
# ══════════════════════════════════════════════════════════════════════

# Milky Way structural parameters
# Bland-Hawthorn & Gerhard 2016, ARA&A 54, 529
MW = {
    "V_flat_kms": 220,           # circular velocity (km/s)
    "R_sun_kpc": 8.2,            # Solar galactocentric radius (kpc)
    "R_disk_kpc": 2.6,           # disk scale length (kpc)
    "R_outer_kpc": 15.0,         # outer visible disk (kpc)
    "N_stars": 1e11,             # total stars (approx)
    "M_star_Msun": 5e10,         # stellar mass (M☉)
    "T_hubble": 4,               # Hubble type Sbc = 4
    "age_Gyr": 13.6,             # age of Milky Way
}

# Solar neighborhood metallicity
# Nordström+2004, Casagrande+2011
SOLAR_NEIGHBORHOOD = {
    "FeH_sun": 0.0,              # Solar [Fe/H] by definition
    "FeH_mean_local": -0.05,     # mean [Fe/H] within 100 pc
    "FeH_std_local": 0.20,       # scatter
}

# Galactic metallicity gradient
# Genovali+2014 (Cepheids), Luck & Lambert 2011
# d[Fe/H]/dR ≈ -0.06 dex/kpc (radial gradient)
METALLICITY_GRADIENT = {
    "dFeH_dR_dex_kpc": -0.06,    # Genovali+2014
    "FeH_at_Rsun": 0.0,          # reference point
    "R_ref_kpc": 8.2,            # reference radius
}

# Kepler occurrence rates
# Petigura+2013: η_Earth for Sun-like stars
# Dressing & Charbonneau 2015: η_Earth for M dwarfs
KEPLER = {
    "eta_earth_FGK": 0.22,       # Petigura+2013: 22% of FGK stars have Earth-like planet
    "eta_earth_M": 0.24,         # Dressing+2015: 24% of M dwarfs
    "eta_earth_all": 0.20,       # conservative average across all types
}

# Galactic Habitable Zone (GHZ)
# Lineweaver+2004, Prantzos 2008, Gowanlock+2011
GHZ = {
    "R_inner_kpc": 4.0,          # inner boundary (too much radiation, too many SNe)
    "R_outer_kpc": 11.0,         # outer boundary (too metal-poor)
    "peak_kpc": 8.0,             # peak habitability radius
    "fraction_of_disk": 0.20,    # ~20% of disk area is in GHZ (Lineweaver+2004)
}

# Galaxy census
# From gap47 SPARC analysis
SPARC_CENSUS = {
    "n_total": 129,
    "n_accel": 60,               # massive spirals (life-possible)
    "n_density": 69,             # dwarfs/irregulars (life-unlikely)
    "accel_fraction": 60/129,    # 0.465
    "AD_ratio": 60/69,           # 0.870 ≈ 7/8
}

# Galaxy type fractions in the local universe
# From galaxy surveys (SDSS, 2dF)
# Spirals: ~60-70% of bright galaxies, ~30% of all galaxies
# Massive spirals (Sa-Sc): ~20-25% of all galaxies
GALAXY_FRACTIONS = {
    "all_galaxies_observable": 2e12,  # ~2 trillion (Conselice+2016)
    "spirals_fraction": 0.30,         # spirals as fraction of all
    "massive_spirals_fraction": 0.22, # Sa-Sc with V_flat > 100 km/s
    "accel_branch_fraction": SPARC_CENSUS["accel_fraction"],
}

# Iron-critical thresholds
# Rocky planet formation requires [Fe/H] > -0.5 approximately
# Gonzalez+2001, Fischer & Valenti 2005
IRON_THRESHOLDS = {
    "FeH_min_rocky": -0.5,       # minimum [Fe/H] for rocky planets
    "FeH_min_earthlike": -0.2,   # for Earth-mass rocky planets (tighter)
    "V_flat_metal_retention": 100,  # km/s, below which metals lost to outflows
}


# ══════════════════════════════════════════════════════════════════════
# COMPUTATIONS
# ══════════════════════════════════════════════════════════════════════

def metallicity_at_radius(R_kpc):
    """[Fe/H] at galactocentric radius R using Cepheid gradient."""
    return (METALLICITY_GRADIENT["FeH_at_Rsun"] +
            METALLICITY_GRADIENT["dFeH_dR_dex_kpc"] *
            (R_kpc - METALLICITY_GRADIENT["R_ref_kpc"]))


def stellar_density_profile(R_kpc, R_d=None):
    """Exponential disk stellar surface density Σ(R) ∝ exp(-R/R_d).
    Returns normalized fraction of total stars per kpc²."""
    if R_d is None:
        R_d = MW["R_disk_kpc"]
    return np.exp(-R_kpc / R_d) / (2 * np.pi * R_d**2)


def fraction_of_stars_in_annulus(R_inner, R_outer, R_d=None):
    """Fraction of disk stars between R_inner and R_outer."""
    if R_d is None:
        R_d = MW["R_disk_kpc"]
    # For exponential disk: F(R) = 1 - (1 + R/R_d) * exp(-R/R_d)
    def F(R):
        x = R / R_d
        return 1 - (1 + x) * np.exp(-x)
    return F(R_outer) - F(R_inner)


if __name__ == "__main__":
    print("=" * 78)
    print("gap47f: BRT GEOMETRIC CONSTRAINTS ON THE FERMI PARADOX")
    print("=" * 78)

    # ══════════════════════════════════════════════════════════════════
    # LEVEL 1: Galaxy Selection
    # ══════════════════════════════════════════════════════════════════
    print("\n" + "=" * 78)
    print("LEVEL 1: GALAXY SELECTION — Which galaxies can host life?")
    print("=" * 78)

    f_gal = GALAXY_FRACTIONS["accel_branch_fraction"]
    n_life_galaxies = GALAXY_FRACTIONS["all_galaxies_observable"] * f_gal

    print(f"""
  Observable galaxies:         ~{GALAXY_FRACTIONS['all_galaxies_observable']:.0e}
  Accel branch fraction:       {f_gal:.1%} (from SPARC, gap47b)
  A/D ratio:                   {SPARC_CENSUS['AD_ratio']:.3f} (0.6% from 7/8)

  BRT filter: Only massive spirals (T ≤ 5, V_flat > 100 km/s)
  → Life-possible galaxies:    ~{n_life_galaxies:.1e}

  Why: These galaxies have:
    - Deep potential wells → retain supernova ejecta (iron stays)
    - Ordered disk structure → regulated star formation
    - 2.5× more iron per unit mass (gap47d)
    - Time-dominated σ regime → stable over Gyr timescales

  Standard assumption: ALL galaxies equally likely → overcount by {1/f_gal:.1f}×
""")

    # ══════════════════════════════════════════════════════════════════
    # LEVEL 2: Radial Zone within Galaxy
    # ══════════════════════════════════════════════════════════════════
    print("=" * 78)
    print("LEVEL 2: RADIAL ZONE — Where in a galaxy?")
    print("=" * 78)

    # BRT crossover radius from gap47e
    r_cross_brt = 4.76  # kpc, median for accel branch (gap47e)

    # GHZ from literature
    r_inner_ghz = GHZ["R_inner_kpc"]
    r_outer_ghz = GHZ["R_outer_kpc"]

    # BRT-constrained zone: must be BEYOND r_cross AND inside GHZ outer limit
    r_inner_brt = max(r_cross_brt, r_inner_ghz)
    r_outer_brt = r_outer_ghz

    # What fraction of stars fall in each zone?
    f_ghz = fraction_of_stars_in_annulus(r_inner_ghz, r_outer_ghz)
    f_brt = fraction_of_stars_in_annulus(r_inner_brt, r_outer_brt)
    f_disk_total = fraction_of_stars_in_annulus(0, MW["R_outer_kpc"])

    print(f"""
  Milky Way parameters:
    V_flat = {MW['V_flat_kms']} km/s, R_sun = {MW['R_sun_kpc']} kpc
    Disk scale length = {MW['R_disk_kpc']} kpc
    Hubble type = Sbc (T = {MW['T_hubble']}) → ACCEL BRANCH

  BRT crossover radius: r_cross = {r_cross_brt:.2f} kpc (gap47e median)
    → Inside r_cross: density-dominated (disordered, space regime)
    → Outside r_cross: accel-dominated (ordered, time regime)

  Galactic Habitable Zone (Lineweaver+2004):
    {r_inner_ghz:.1f} - {r_outer_ghz:.1f} kpc

  BRT-constrained habitable zone:
    {r_inner_brt:.2f} - {r_outer_brt:.1f} kpc (must be beyond r_cross AND in GHZ)

  Sun at {MW['R_sun_kpc']} kpc: {'INSIDE' if r_inner_brt <= MW['R_sun_kpc'] <= r_outer_brt else 'OUTSIDE'} BRT habitable zone

  Stellar fractions (exponential disk):
    Full GHZ ({r_inner_ghz}-{r_outer_ghz} kpc):      {f_ghz:.1%} of disk stars
    BRT zone ({r_inner_brt:.1f}-{r_outer_brt} kpc):       {f_brt:.1%} of disk stars
    BRT narrows the zone by:        {f_ghz/f_brt:.2f}× (if inner GHZ < r_cross)
""")

    # Metallicity profile across the zone
    print("  Metallicity profile [Fe/H] across BRT zone:")
    print(f"  {'R (kpc)':>8s}  {'[Fe/H]':>8s}  {'Rocky?':>8s}  {'Regime':>12s}")
    print("  " + "-" * 44)
    for R in np.arange(2, 14, 1):
        feh = metallicity_at_radius(R)
        rocky = "Yes" if feh > IRON_THRESHOLDS["FeH_min_rocky"] else "No"
        regime = "density" if R < r_cross_brt else "accel"
        marker = " ← Sun" if abs(R - MW["R_sun_kpc"]) < 0.5 else ""
        marker += " ← r_cross" if abs(R - r_cross_brt) < 0.5 else ""
        print(f"  {R:8.1f}  {feh:8.2f}  {rocky:>8s}  {regime:>12s}{marker}")

    # ══════════════════════════════════════════════════════════════════
    # LEVEL 3: Iron Filter
    # ══════════════════════════════════════════════════════════════════
    print("\n" + "=" * 78)
    print("LEVEL 3: IRON FILTER — Which stars have enough iron?")
    print("=" * 78)

    # At what radius does [Fe/H] drop below rocky planet threshold?
    R_rocky_limit = (IRON_THRESHOLDS["FeH_min_rocky"] -
                     METALLICITY_GRADIENT["FeH_at_Rsun"]) / \
                    METALLICITY_GRADIENT["dFeH_dR_dex_kpc"] + \
                    METALLICITY_GRADIENT["R_ref_kpc"]

    R_earthlike_limit = (IRON_THRESHOLDS["FeH_min_earthlike"] -
                         METALLICITY_GRADIENT["FeH_at_Rsun"]) / \
                        METALLICITY_GRADIENT["dFeH_dR_dex_kpc"] + \
                        METALLICITY_GRADIENT["R_ref_kpc"]

    # BRT + iron zone
    r_outer_iron = min(r_outer_brt, R_rocky_limit)
    f_brt_iron = fraction_of_stars_in_annulus(r_inner_brt, r_outer_iron)

    print(f"""
  Rocky planet threshold: [Fe/H] > {IRON_THRESHOLDS['FeH_min_rocky']}
    → Limit radius: R < {R_rocky_limit:.1f} kpc (Genovali+2014 gradient)

  Earth-like threshold: [Fe/H] > {IRON_THRESHOLDS['FeH_min_earthlike']}
    → Limit radius: R < {R_earthlike_limit:.1f} kpc

  BRT + iron zone (rocky planets):
    {r_inner_brt:.1f} - {r_outer_iron:.1f} kpc
    Fraction of disk stars: {f_brt_iron:.1%}

  BRT + iron zone (Earth-like):
    {r_inner_brt:.1f} - {min(r_outer_brt, R_earthlike_limit):.1f} kpc
    Fraction of disk stars: {fraction_of_stars_in_annulus(r_inner_brt, min(r_outer_brt, R_earthlike_limit)):.1%}
""")

    # ══════════════════════════════════════════════════════════════════
    # LEVEL 4: Planet Occurrence
    # ══════════════════════════════════════════════════════════════════
    print("=" * 78)
    print("LEVEL 4: KEPLER OCCURRENCE RATES — Earth-like planets in the zone")
    print("=" * 78)

    eta_earth = KEPLER["eta_earth_all"]
    n_stars_zone = MW["N_stars"] * f_brt_iron
    n_earths_zone = n_stars_zone * eta_earth

    print(f"""
  Kepler η_Earth (conservative): {eta_earth:.0%} of stars have Earth-like planet
    (Petigura+2013: {KEPLER['eta_earth_FGK']:.0%} FGK, Dressing+2015: {KEPLER['eta_earth_M']:.0%} M)

  Stars in BRT habitable zone: {n_stars_zone:.2e}
  Earth-like planets in zone:  {n_earths_zone:.2e}
""")

    # ══════════════════════════════════════════════════════════════════
    # THE FERMI NUMBERS
    # ══════════════════════════════════════════════════════════════════
    print("=" * 78)
    print("THE FERMI NUMBERS: BRT-constrained vs unconstrained")
    print("=" * 78)

    # Unconstrained: all galaxies, full disk, all stars
    n_stars_unconstrained = MW["N_stars"]
    n_earths_unconstrained = n_stars_unconstrained * eta_earth
    n_galaxies_unconstrained = GALAXY_FRACTIONS["all_galaxies_observable"]

    # BRT-constrained
    n_galaxies_brt = n_life_galaxies
    n_stars_per_galaxy_brt = MW["N_stars"] * f_brt_iron  # using MW as template
    n_earths_per_galaxy_brt = n_stars_per_galaxy_brt * eta_earth

    # Total search volume reduction
    galaxy_filter = f_gal
    radial_filter = f_brt_iron / f_disk_total
    total_filter = galaxy_filter * radial_filter

    print(f"""
  UNCONSTRAINED (standard assumption):
    Galaxies:              {n_galaxies_unconstrained:.0e}
    Stars per galaxy:      {n_stars_unconstrained:.0e}
    Earth-like per galaxy: {n_earths_unconstrained:.0e}
    Total search volume:   100%

  BRT-CONSTRAINED:
    Galaxies:              {n_galaxies_brt:.1e} ({galaxy_filter:.1%} of all)
    Stars per galaxy:      {n_stars_per_galaxy_brt:.1e} ({f_brt_iron:.1%} of disk)
    Earth-like per galaxy: {n_earths_per_galaxy_brt:.1e}
    Total search volume:   {total_filter:.2%}

  SEARCH VOLUME REDUCTION: {1/total_filter:.0f}×
    Galaxy filter:         {1/galaxy_filter:.1f}× (accel branch only)
    Radial filter:         {1/radial_filter:.1f}× (beyond r_cross, in GHZ, sufficient Fe)
    Combined:              {1/total_filter:.0f}×
""")

    # ══════════════════════════════════════════════════════════════════
    # THE ANSWER TO FERMI
    # ══════════════════════════════════════════════════════════════════
    print("=" * 78)
    print("THE GEOMETRIC ANSWER TO FERMI")
    print("=" * 78)
    print(f"""
  "Where is everybody?"

  BRT says: they're in the {f_gal:.0%} of galaxies that are massive spirals,
  between {r_inner_brt:.0f} and {r_outer_iron:.0f} kpc from center, where:
    - The acceleration threshold σ = a₀/g_bar dominates (ordered phase)
    - Metallicity [Fe/H] > {IRON_THRESHOLDS['FeH_min_rocky']} (enough iron for rocky planets)
    - Disk structure is stable over Gyr (time-dominated regime)

  The search volume is {total_filter:.2%} of the naive estimate.
  That's a {1/total_filter:.0f}× reduction.

  The Fermi Paradox is partly a GEOMETRY problem:
    - 53% of galaxies can't retain iron (density branch, V_flat < 100 km/s)
    - Inside r_cross ≈ {r_cross_brt:.0f} kpc: disordered regime, no stable disks
    - Beyond R ≈ {R_rocky_limit:.0f} kpc: too metal-poor for rocky planets

  You're not looking for a needle in a haystack.
  You're looking for a needle in a specific drawer.
  BRT tells you which drawer.

  The partition ratio is 7/8. The same geometry that organizes
  iron's nuclear structure organizes which galaxies make iron,
  which regions retain it, and where life can use it.
""")

    # ══════════════════════════════════════════════════════════════════
    # FALSIFIABLE PREDICTIONS
    # ══════════════════════════════════════════════════════════════════
    print("=" * 78)
    print("FALSIFIABLE PREDICTIONS")
    print("=" * 78)
    print("""
  P1: Biosignatures (if detected) will be found in galaxies with V_flat > 100 km/s
  P2: Biosignatures will cluster at R > r_cross from galactic center
  P3: Host stars will have [Fe/H] > -0.5 (rocky planet threshold)
  P4: No biosignatures in irregular/dwarf galaxies (density branch)
  P5: The radial distribution of biosignatures will peak at 7-9 kpc
      (the BRT zone overlapping the GHZ, where the Sun sits)
  P6: SETI signal density should correlate with galactic morphology,
      not just stellar density — spirals >> ellipticals >> irregulars
  P7: Within the Milky Way, the density of habitable systems should
      DROP inside r_cross ≈ 5 kpc despite HIGHER stellar density
      (the crossover from ordered to disordered regime)
""")

    # ══════════════════════════════════════════════════════════════════
    # MILKY WAY SPECIFIC: Where to point SETI telescopes
    # ══════════════════════════════════════════════════════════════════
    print("=" * 78)
    print("MILKY WAY: Where to point the telescopes")
    print("=" * 78)

    # Optimal SETI zone in the Milky Way
    # Beyond r_cross, sufficient metallicity, in GHZ
    R_seti_inner = r_inner_brt
    R_seti_outer = min(r_outer_brt, R_earthlike_limit)
    f_seti = fraction_of_stars_in_annulus(R_seti_inner, R_seti_outer)
    n_stars_seti = MW["N_stars"] * f_seti
    n_earths_seti = n_stars_seti * eta_earth

    # Galactic longitude coverage
    # Stars in annulus R_inner to R_outer as seen from R_sun
    # The SETI zone is an annulus — from the Sun, it's visible in all directions
    # but with varying line-of-sight depth

    print(f"""
  BRT optimal SETI zone: {R_seti_inner:.1f} - {R_seti_outer:.1f} kpc
  Stars in zone:         {n_stars_seti:.1e} ({f_seti:.1%} of all MW stars)
  Earth-like planets:    {n_earths_seti:.1e}

  Sun's position: {MW['R_sun_kpc']} kpc — INSIDE the optimal zone

  Priority directions (from Sun at 8.2 kpc):
    - Galactic plane, ℓ = 0° to 360° (full disk in the annulus)
    - Favor ℓ ≈ 90° and 270° (tangent to the annulus — maximum
      line-of-sight through the SETI zone)
    - AVOID galactic center (ℓ ≈ 0°) — inside r_cross, disordered regime
    - AVOID anti-center beyond 12 kpc — too metal-poor

  Key: The BRT zone is a RING, not a sphere.
  The disk geometry means most targets are in the galactic plane,
  within ±1 kpc of the midplane. This is already where SETI looks —
  but BRT says WHY it's the right place, and narrows the radial range.
""")

    # ── Summary checks ────────────────────────────────────────────────
    print("=" * 78)
    print("SUMMARY CHECKS")
    print("=" * 78)

    checks = [
        ("Sun is in BRT habitable zone",
         r_inner_brt <= MW["R_sun_kpc"] <= r_outer_brt),
        ("Sun is in accel branch galaxy (MW is Sbc)",
         MW["T_hubble"] <= 5),
        ("Sun is beyond r_cross",
         MW["R_sun_kpc"] > r_cross_brt),
        ("Solar [Fe/H] above rocky threshold",
         SOLAR_NEIGHBORHOOD["FeH_sun"] > IRON_THRESHOLDS["FeH_min_rocky"]),
        ("MW V_flat above metal retention threshold",
         MW["V_flat_kms"] > IRON_THRESHOLDS["V_flat_metal_retention"]),
        ("BRT zone overlaps GHZ",
         r_inner_brt < r_outer_ghz and r_outer_brt > r_inner_ghz),
        ("Search volume reduction > 10×",
         1 / total_filter > 10),
    ]

    passed = 0
    for name, ok in checks:
        passed += ok
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    print(f"\n  {passed}/{len(checks)} checks passed")
    print("=" * 78)

    # ── JSON Export ───────────────────────────────────────────────────
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output = {
        "script": "gap47f_fermi_geometry.py",
        "domain": "astrobiology + galaxies",
        "status": "exploratory",
        "filters": {
            "level_1_galaxy": {
                "description": "Accel branch (massive spirals) only",
                "fraction": float(f_gal),
                "AD_ratio": float(SPARC_CENSUS["AD_ratio"]),
                "n_galaxies": float(n_life_galaxies),
            },
            "level_2_radial": {
                "description": "Beyond r_cross, inside GHZ",
                "r_inner_kpc": float(r_inner_brt),
                "r_outer_kpc": float(r_outer_brt),
                "r_cross_kpc": float(r_cross_brt),
                "fraction_of_disk_stars": float(f_brt),
            },
            "level_3_iron": {
                "description": "[Fe/H] > -0.5 for rocky planets",
                "R_limit_kpc": float(R_rocky_limit),
                "FeH_threshold": float(IRON_THRESHOLDS["FeH_min_rocky"]),
                "fraction_of_disk_stars": float(f_brt_iron),
            },
            "level_4_planets": {
                "eta_earth": float(eta_earth),
                "n_earths_in_zone": float(n_earths_zone),
            },
        },
        "search_volume_reduction": float(1 / total_filter),
        "total_filter_fraction": float(total_filter),
        "milky_way": {
            "seti_zone_inner_kpc": float(R_seti_inner),
            "seti_zone_outer_kpc": float(R_seti_outer),
            "n_stars_in_zone": float(n_stars_seti),
            "n_earths_in_zone": float(n_earths_seti),
            "sun_in_zone": bool(r_inner_brt <= MW["R_sun_kpc"] <= r_outer_brt),
        },
        "predictions": [
            "P1: Biosignatures in V_flat > 100 km/s galaxies only",
            "P2: Biosignatures at R > r_cross from galactic center",
            "P3: Host stars [Fe/H] > -0.5",
            "P4: No biosignatures in irregular/dwarf galaxies",
            "P5: Biosignature radial peak at 7-9 kpc",
            "P6: SETI density correlates with morphology not stellar density",
            "P7: Habitable density drops inside r_cross despite higher stellar density",
        ],
        "tests_passed": passed,
        "total_tests": len(checks),
    }

    out_path = RESULTS_DIR / "gap47f_fermi_geometry.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Results -> {out_path}")
