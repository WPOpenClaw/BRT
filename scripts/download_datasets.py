#!/usr/bin/env python3
"""
download_datasets.py — BRT Public Dataset Downloader & Inventory

Downloads public datasets used by BRT gap scripts. Key innovation: applies
BRT geometric filters BEFORE downloading, so instead of pulling entire
multi-GB catalogs, we query only the geometrically matching subset.

Example: NASA Exoplanet Archive has ~5800 confirmed planets (~80 MB full).
Our d=4 filter (density > 3.5, M < 5 M_Earth, K/G-type host, P > 5d)
returns ~200 candidates (~50 KB). The d=7 observer filter narrows further.

Usage:
    python scripts/download_datasets.py --inventory          # List everything with sizes
    python scripts/download_datasets.py --verify             # Check bundled data exists
    python scripts/download_datasets.py --download DOMAIN    # Download one domain
    python scripts/download_datasets.py --download all       # Download everything
    python scripts/download_datasets.py --download all --dest /mnt/usb/brt-data
    python scripts/download_datasets.py --json               # Machine-readable inventory

Domains: cosmology, galaxies, seti, exoplanets, particles, geophysics, constants

Geometric filter strategy:
  - Exoplanets: d=4 structural filter + d=7 observer existence filter
  - SETI stars: Fe-Ni viability filter (gap137) at query time
  - Gaia DR3: [Fe/H] + T_eff filter for Fe-Ni cross-match candidates
  - Full catalogs available with --unfiltered flag

The script is safe to re-run — it skips files that already exist.
"""

import argparse
import json
import shutil
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DEFAULT_DEST = DATA_DIR / "downloads"


# ============================================================
# DATASET REGISTRY
# ============================================================

@dataclass
class Dataset:
    """A single downloadable dataset."""
    name: str
    domain: str
    url: str
    filename: str
    size_estimate: str          # human-readable estimate
    size_bytes: int             # approximate bytes (0 = unknown)
    description: str
    used_by: list[str]          # gap script references
    bundled_path: str = ""      # path if already in repo (relative to ROOT)
    bundled_subset: bool = False  # True if repo has a subset, not full data
    priority: str = "recommended"  # required | recommended | optional | future
    notes: str = ""
    sha256: str = ""            # known hash for verification
    subfiles: list[str] = field(default_factory=list)  # files inside archive


DATASETS: list[Dataset] = [

    # ── COSMOLOGY ─────────────────────────────────────────────

    Dataset(
        name="Pantheon+ SNe Ia (photometry)",
        domain="cosmology",
        url="https://github.com/PantheonPlusSH0ES/DataRelease/raw/main/Pantheon%2BSH0ES_STAT%2BSYS.dat.gz",
        filename="Pantheon+SH0ES.dat.gz",
        size_estimate="580 KB",
        size_bytes=580_000,
        description="1701 Type Ia supernovae photometry (Brout+2022, ApJ 938, 110). "
                    "BRT fits Δχ²=0.076 vs ΛCDM across 1617 SNe.",
        used_by=["gap1-7", "gap19", "gap29"],
        bundled_path="data/external/Pantheon+SH0ES.dat",
        bundled_subset=False,
        priority="required",
    ),
    Dataset(
        name="Pantheon+ covariance matrix",
        domain="cosmology",
        url="https://github.com/PantheonPlusSH0ES/DataRelease/raw/main/Pantheon%2BSH0ES_STAT%2BSYS.cov.gz",
        filename="Pantheon+SH0ES_STAT+SYS.cov.gz",
        size_estimate="9.7 MB",
        size_bytes=9_700_000,
        description="Full statistical+systematic covariance matrix for Pantheon+ (1701×1701). "
                    "Required for proper MCMC fitting.",
        used_by=["gap6", "gap7"],
        bundled_path="data/external/Pantheon+SH0ES_STAT+SYS.cov.gz",
        bundled_subset=False,
        priority="required",
    ),
    Dataset(
        name="Planck 2018 CMB power spectra",
        domain="cosmology",
        url="https://pla.esac.esa.int/pla/aio/product-action?COSMOLOGY.FILE_ID=COM_PowerSpect_CMB-TT-full_R3.01.txt",
        filename="planck2018_TT_spectrum.txt",
        size_estimate="120 KB",
        size_bytes=120_000,
        description="Planck 2018 TT power spectrum (multipoles l=2..2508). "
                    "Gap120 compares 7 acoustic peaks. Full likelihood comparison pending.",
        used_by=["gap120"],
        bundled_path="",
        bundled_subset=False,
        priority="recommended",
        notes="Full Planck likelihood (plik) is ~2 GB — see planck_likelihood entry.",
    ),
    Dataset(
        name="Planck 2018 full likelihood (plik)",
        domain="cosmology",
        url="https://pla.esac.esa.int/pla/aio/product-action?COSMOLOGY.FILE_ID=COM_Likelihood_Code-v3.0_R3.01.tar.gz",
        filename="planck_plik_likelihood_v3.tar.gz",
        size_estimate="~2 GB",
        size_bytes=2_000_000_000,
        description="Full Planck plik high-l likelihood code + data. "
                    "Required for complete CMB power spectrum comparison (Tier 8 roadmap).",
        used_by=["gap120 (future)"],
        bundled_path="",
        bundled_subset=False,
        priority="future",
        notes="Large download. Requires clik installation. Roadmap item.",
    ),
    Dataset(
        name="DESI DR1 BAO measurements",
        domain="cosmology",
        url="https://data.desi.lbl.gov/public/papers/y1-kp/y1-bao/v1/desi_y1_bao_measurements.csv",
        filename="desi_y1_bao_measurements.csv",
        size_estimate="~5 KB",
        size_bytes=5_000,
        description="DESI Year 1 BAO measurements (6 redshift bins, D_H/r_d, D_M/r_d). "
                    "DESI DR3 with full-shape analysis is Tier 8 roadmap.",
        used_by=["gap120 (future)", "roadmap"],
        bundled_path="",
        bundled_subset=False,
        priority="recommended",
    ),

    # ── GALAXIES ──────────────────────────────────────────────

    Dataset(
        name="SPARC galaxy rotation curves",
        domain="galaxies",
        url="http://astroweb.cwru.edu/SPARC/SPARC_Lelli2016c.mrt",
        filename="SPARC_Lelli2016c.mrt",
        size_estimate="28 KB (master table) + 716 KB (175 rotation curves)",
        size_bytes=744_000,
        description="175 late-type galaxy rotation curves (Lelli, McGaugh, Schombert 2016, AJ 152, 157). "
                    "BRT fits σ_space/σ_time classification; 129 galaxies analyzed, 175 total available.",
        used_by=["gap9", "gap47b", "gap47c", "gap47e", "gap114"],
        bundled_path="data/external/SPARC/",
        bundled_subset=False,
        priority="required",
        notes="Full dataset already in repo. Individual rotation curves in Rotmod_LTG/.",
    ),
    Dataset(
        name="Gaia DR3 — Fe-Ni SETI filter (geometric query)",
        domain="galaxies",
        url=(
            "https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY="
            "SELECT+TOP+50000+source_id,ra,dec,parallax,teff_gspphot,mh_gspphot,logg_gspphot,ag_gspphot+"
            "FROM+gaiadr3.astrophysical_parameters+"
            "WHERE+teff_gspphot+BETWEEN+3900+AND+5200"      # K-type (optimal for d=7 time stability)
            "+AND+mh_gspphot+BETWEEN+-0.3+AND+0.3"          # Fe-viable metallicity (Stage 2)
            "+AND+logg_gspphot+BETWEEN+4.0+AND+5.0"         # main sequence only
            "+AND+parallax+>+2.0"                            # within 500 pc (detectable)
        ),
        filename="gaia_dr3_feni_seti_filter.csv",
        size_estimate="~15 MB (50K K-type Fe-viable stars within 500 pc)",
        size_bytes=15_000_000,
        description="Gaia DR3 K-type main-sequence stars with Fe-viable metallicity within 500 pc. "
                    "BRT geometric filter applied: K-type = d=7 time stability, [M/H] = Fe-Ni viability, "
                    "MS = long-lived, 500 pc = radio detectable. "
                    "Full Gaia is ~1 TB — this filter returns ~50K stars (~15 MB).",
        used_by=["gap115 (extended)", "gap137 (extended)", "roadmap Tier 8"],
        bundled_path="",
        bundled_subset=False,
        priority="recommended",
        notes="Geometric filter reduces 1 TB → 15 MB. Cross-match with exoplanet hosts for "
              "complete SETI target prioritization. Full catalog only with --unfiltered.",
    ),
    Dataset(
        name="Gaia DR3 — full spectroscopic (unfiltered)",
        domain="galaxies",
        url="https://gea.esac.esa.int/archive/",
        filename="gaia_dr3_spectroscopic_full.csv",
        size_estimate="~100 MB (spectroscopic) to ~1 TB (full astrometric)",
        size_bytes=100_000_000,
        description="Full Gaia DR3 spectroscopic catalog. Only needed for exhaustive analysis.",
        used_by=["roadmap (Tier 8)"],
        bundled_path="",
        bundled_subset=False,
        priority="optional",
        notes="Use geometric-filtered query above for normal work. "
              "Full query: SELECT * FROM gaiadr3.astrophysical_parameters "
              "WHERE teff_gspphot BETWEEN 3500 AND 6500. Interactive at https://gea.esac.esa.int/archive/",
    ),

    # ── SETI ──────────────────────────────────────────────────

    Dataset(
        name="Breakthrough Listen primary targets",
        domain="seti",
        url="https://seti.berkeley.edu/listen2/BL_target_stars.csv",
        filename="bl_primary_targets.csv",
        size_estimate="~200 KB",
        size_bytes=200_000,
        description="1702 nearby stars targeted by Breakthrough Listen (Isaacson+2017, PASP 129, 054501). "
                    "Cross-referenced with VizieR catalog J/PASP/129/054501.",
        used_by=["gap48b", "gap115", "gap137"],
        bundled_path="data/seti/bl_primary_vizier_direct.csv",
        bundled_subset=True,
        priority="recommended",
        notes="Bundled version is VizieR subset. Full list from BL website has additional columns.",
    ),
    Dataset(
        name="Breakthrough Listen exotica catalog",
        domain="seti",
        url="https://seti.berkeley.edu/exotica/BLExoticaCatalog_20E_Sidereal.csv",
        filename="bl_exotica_sidereal.csv",
        size_estimate="74 KB",
        size_bytes=74_000,
        description="697 unusual astronomical objects for targeted SETI (Lacki+2021, ApJS 257, 42). "
                    "Includes pulsars, magnetars, white dwarfs, exotic transients.",
        used_by=["gap48b"],
        bundled_path="data/seti/bl_exotica_sidereal.csv",
        bundled_subset=False,
        priority="recommended",
    ),
    Dataset(
        name="HabCat habitable star catalog",
        domain="seti",
        url="https://raw.githubusercontent.com/clementi/habcat/master/habcat.csv",
        filename="habcat_full.csv",
        size_estimate="~2.3 MB",
        size_bytes=2_300_000,
        description="17,129 habitable stars (Turnbull & Tarter 2003, ApJS 145, 181). "
                    "Sun's galactocentric percentile = 53.40% (gap48c).",
        used_by=["gap48c", "gap106", "gap107", "gap113"],
        bundled_path="data/seti/habcat_habstar.csv",
        bundled_subset=False,
        priority="required",
    ),
    # ── GEOMETRIC FILTERED QUERIES ─────────────────────────────
    # Instead of downloading ~80 MB full catalog, apply BRT d=4 + d=7
    # filters at query time. The TAP endpoint supports SQL WHERE clauses.

    Dataset(
        name="NASA Exoplanets — d=4 geometric filter",
        domain="exoplanets",
        url=(
            "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query="
            "SELECT+pl_name,pl_bmasse,pl_rade,pl_dens,pl_orbper,pl_orbsmax,"
            "st_teff,st_mass,st_met,sy_dist,sy_pnum,pl_eqt,pl_orbeccen+"
            "FROM+pscomppars+"
            "WHERE+pl_bmasse+BETWEEN+0.1+AND+5.0"          # rocky, not mini-Neptune
            "+AND+pl_dens+>+3.5"                            # Fe-Ni core (Stage 4)
            "+AND+st_teff+BETWEEN+3500+AND+6200"            # K/G type (Stage 3)
            "+AND+st_met+BETWEEN+-0.5+AND+0.5"              # Fe metallicity (Stage 2)
            "+AND+pl_orbper+>+5.0"                          # d=7 observer: not tidally locked
            "&format=csv"
        ),
        filename="exoplanets_d4_geometric_filter.csv",
        size_estimate="~30 KB (vs ~80 MB full catalog)",
        size_bytes=30_000,
        description="BRT geometric filter applied at query time: rocky (ρ>3.5), Earth-mass (0.1-5 M⊕), "
                    "K/G-type host (3500-6200K), Fe-viable metallicity, P>5d (d=7 observer existence). "
                    "Returns ~100-200 candidates instead of ~5800. This IS the SETI filter.",
        used_by=["gap113", "gap138", "gap186"],
        bundled_path="",
        bundled_subset=True,
        priority="recommended",
        notes="Geometric filter = Stages 2+3+4+6 of the SETI pipeline. "
              "Data in gap138 is hardcoded snapshot; this gets live updates. "
              "Full unfiltered catalog available with --unfiltered flag.",
    ),
    Dataset(
        name="NASA Exoplanets — d=7 observer strict filter",
        domain="exoplanets",
        url=(
            "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query="
            "SELECT+pl_name,pl_bmasse,pl_rade,pl_dens,pl_orbper,pl_orbsmax,"
            "st_teff,st_mass,st_met,sy_dist,sy_pnum+"
            "FROM+pscomppars+"
            "WHERE+pl_bmasse+BETWEEN+0.3+AND+3.0"          # rocky surface (6a spatial)
            "+AND+pl_dens+BETWEEN+4.0+AND+8.0"             # Fe-Ni core range
            "+AND+st_teff+BETWEEN+3900+AND+5200"            # K-type only (long-lived)
            "+AND+st_met+BETWEEN+-0.3+AND+0.3"             # optimal Fe range
            "+AND+pl_orbper+BETWEEN+5.0+AND+200.0"         # not locked, not too distant
            "&format=csv"
        ),
        filename="exoplanets_d7_observer_filter.csv",
        size_estimate="~10 KB (tight geometric match)",
        size_bytes=10_000,
        description="Strict d=7 observer filter: K-type host only, optimal Fe range, "
                    "rocky density 4-8 g/cm³, period 5-200d. Returns ~20-50 top SETI candidates. "
                    "These are the planets where d=7 observers CAN exist.",
        used_by=["gap186"],
        bundled_path="",
        bundled_subset=False,
        priority="recommended",
    ),
    Dataset(
        name="NASA Exoplanets — multi-planet systems (d=4 architecture)",
        domain="exoplanets",
        url=(
            "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query="
            "SELECT+pl_name,pl_bmasse,pl_rade,pl_dens,pl_orbper,pl_orbsmax,"
            "st_teff,st_mass,st_met,sy_dist,sy_pnum+"
            "FROM+pscomppars+"
            "WHERE+sy_pnum+>=+3"                            # multi-planet (d-1 or more)
            "+AND+st_teff+BETWEEN+3500+AND+6500"
            "+AND+pl_dens+>+3.0"
            "&format=csv"
        ),
        filename="exoplanets_multiplanet_d4_arch.csv",
        size_estimate="~40 KB",
        size_bytes=40_000,
        description="Multi-planet systems (≥3 planets) with rocky members. "
                    "Tests d=4 system architecture hypothesis: systems with exactly 4 planets "
                    "should show geometric pattern matching (Kepler-220 = 4 planets = d).",
        used_by=["gap138", "gap186"],
        bundled_path="",
        bundled_subset=False,
        priority="recommended",
    ),
    Dataset(
        name="NASA Exoplanets — full catalog (unfiltered)",
        domain="exoplanets",
        url="https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=SELECT+*+FROM+pscomppars&format=csv",
        filename="nasa_exoplanet_full_unfiltered.csv",
        size_estimate="~80 MB",
        size_bytes=80_000_000,
        description="Complete confirmed exoplanet catalog (~5800 planets). "
                    "Only needed for exhaustive analysis. Use filtered queries above for normal work.",
        used_by=["gap138 (extended)"],
        bundled_path="",
        bundled_subset=False,
        priority="optional",
        notes="Only download with --unfiltered flag. The geometric filters above are sufficient.",
    ),

    # ── PARTICLES ─────────────────────────────────────────────

    Dataset(
        name="ALICE dielectron yields (HEPData)",
        domain="particles",
        url="https://www.hepdata.net/download/submission/ins2071861/1/csv",
        filename="alice_dielectron_peripheral.tar.gz",
        size_estimate="~10 KB",
        size_bytes=10_000,
        description="ALICE dielectron pair production data (JHEP 06 (2023) 024, ins2071861). "
                    "Peripheral Pb-Pb centrality bins (50-70%, 70-90%).",
        used_by=["gap149", "gap150", "gap152"],
        bundled_path="data/hepdata/",
        bundled_subset=False,
        priority="required",
        notes="6 CSV tables already extracted in repo.",
    ),
    Dataset(
        name="ALICE central dielectrons (HEPData)",
        domain="particles",
        url="https://www.hepdata.net/download/submission/ins2693299/1/csv",
        filename="alice_dielectron_central.tar.gz",
        size_estimate="~5 KB",
        size_bytes=5_000,
        description="ALICE central Pb-Pb (0-10%) dielectron data (arXiv:2308.16704, ins2693299).",
        used_by=["gap152"],
        bundled_path="data/hepdata/",
        bundled_subset=False,
        priority="required",
    ),
    Dataset(
        name="PDG 2024 summary tables",
        domain="particles",
        url="https://pdg.lbl.gov/2024/tables/contents_tables.html",
        filename="pdg2024_summary.html",
        size_estimate="~500 KB",
        size_bytes=500_000,
        description="Particle Data Group 2024 summary tables (masses, widths, couplings). "
                    "Reference for all BRT particle physics predictions.",
        used_by=["gap55-58", "gap72", "gap95", "gap134", "gap171-174", "gap177"],
        bundled_path="",
        bundled_subset=False,
        priority="recommended",
        notes="HTML tables. Key values already in data/experimental_refs.json. "
              "Machine-readable API: https://pdgapi.lbl.gov/",
    ),

    # ── GEOPHYSICS ────────────────────────────────────────────

    Dataset(
        name="HURDAT2 Atlantic hurricanes",
        domain="geophysics",
        url="https://www.nhc.noaa.gov/data/hurdat/hurdat2-1851-2023-041724.txt",
        filename="hurdat2.txt",
        size_estimate="6.7 MB",
        size_bytes=6_700_000,
        description="NOAA HURDAT2 Atlantic hurricane database 1851-2023. "
                    "6-hourly positions, intensity, wind, pressure for all tracked storms.",
        used_by=["gap84", "gap153"],
        bundled_path="data/noaa/hurdat2.txt",
        bundled_subset=False,
        priority="required",
    ),
    Dataset(
        name="USGS earthquake catalog (M7+ 1900-2025)",
        domain="geophysics",
        url="https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=1900-01-01&endtime=2025-12-31&minmagnitude=7",
        filename="usgs_earthquakes_M7plus_1900_2025.csv",
        size_estimate="271 KB",
        size_bytes=271_000,
        description="USGS ComCat M7.0+ earthquakes 1900-2025 (~2000 events).",
        used_by=["gap84", "gap154"],
        bundled_path="data/usgs/earthquakes_1900_2025_M7plus.csv",
        bundled_subset=False,
        priority="required",
    ),
    Dataset(
        name="USGS earthquake catalog (M5+ 2023-2025)",
        domain="geophysics",
        url="https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2023-01-01&endtime=2025-12-31&minmagnitude=5",
        filename="usgs_earthquakes_M5plus_2023_2025.csv",
        size_estimate="1.0 MB",
        size_bytes=1_000_000,
        description="USGS recent M5.0+ earthquakes 2023-2025.",
        used_by=["gap155"],
        bundled_path="data/usgs/earthquakes_2023_2025_M5plus.csv",
        bundled_subset=False,
        priority="required",
    ),

    # ── CONSTANTS / REFERENCES ────────────────────────────────

    Dataset(
        name="CODATA 2022 fundamental constants",
        domain="constants",
        url="https://physics.nist.gov/cgi-bin/cuu/Category?view=csv&All+values.x=1",
        filename="codata2022_all_constants.csv",
        size_estimate="~50 KB",
        size_bytes=50_000,
        description="NIST CODATA 2022 recommended values of fundamental constants. "
                    "All 367 constants with uncertainties.",
        used_by=["all gap scripts via data/experimental_refs.json"],
        bundled_path="data/experimental_refs.json",
        bundled_subset=True,
        priority="recommended",
        notes="41 key values already in experimental_refs.json. Full table adds 326 more.",
    ),
    Dataset(
        name="NuFIT 6.0 neutrino parameters",
        domain="constants",
        url="http://www.nu-fit.org/sites/default/files/v60.release-SKM-NO.txt",
        filename="nufit60_normal_ordering.txt",
        size_estimate="~5 KB",
        size_bytes=5_000,
        description="NuFIT 6.0 global fit of neutrino oscillation parameters (normal ordering). "
                    "theta_12, theta_23, theta_13, delta_CP, Dm21^2, Dm31^2 with 1-3sigma ranges.",
        used_by=["gap76", "gap87", "gap92", "gap121", "gap122", "gap177"],
        bundled_path="",
        bundled_subset=True,
        priority="recommended",
        notes="Key values in experimental_refs.json. Full chi-squared profiles useful for future work.",
    ),
    Dataset(
        name="AME2020 atomic mass evaluation",
        domain="constants",
        url="https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt",
        filename="ame2020_mass_table.txt",
        size_estimate="~400 KB",
        size_bytes=400_000,
        description="AME2020 atomic mass evaluation (Wang+2021, Chinese Phys C 45 030003). "
                    "Binding energies for all known nuclides. Fe-56 and Ni-62 binding energy peaks.",
        used_by=["gap135", "gap136", "gap170"],
        bundled_path="",
        bundled_subset=False,
        priority="recommended",
        notes="Key for Fe-Ni resolution (gap135): Ni-62 is true binding energy peak at Z=28=C(8,2).",
    ),
]


# ============================================================
# INVENTORY & REPORTING
# ============================================================

def human_size(nbytes: int) -> str:
    """Convert bytes to human-readable size."""
    if nbytes == 0:
        return "unknown"
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if nbytes < 1024:
            return f"{nbytes:.1f} {unit}"
        nbytes /= 1024
    return f"{nbytes:.1f} PB"


def check_bundled(ds: Dataset) -> str:
    """Check if dataset is already in the repo."""
    if not ds.bundled_path:
        return "NOT IN REPO"
    full_path = ROOT / ds.bundled_path
    if full_path.is_file():
        actual_size = full_path.stat().st_size
        return f"BUNDLED ({human_size(actual_size)})"
    elif full_path.is_dir():
        total = sum(f.stat().st_size for f in full_path.rglob("*") if f.is_file())
        count = sum(1 for f in full_path.rglob("*") if f.is_file())
        return f"BUNDLED ({count} files, {human_size(total)})"
    else:
        return "MISSING (expected but not found)"


def print_inventory():
    """Print complete dataset inventory."""
    print("=" * 90)
    print("BRT PUBLIC DATASET INVENTORY")
    print("=" * 90)
    print()

    # Group by domain
    domains: dict[str, list[Dataset]] = {}
    for ds in DATASETS:
        domains.setdefault(ds.domain, []).append(ds)

    total_bytes = 0
    total_bundled = 0
    total_missing = 0
    domain_totals: dict[str, int] = {}

    for domain in ["cosmology", "galaxies", "seti", "exoplanets",
                    "particles", "geophysics", "constants"]:
        datasets = domains.get(domain, [])
        if not datasets:
            continue

        domain_bytes = sum(ds.size_bytes for ds in datasets)
        domain_totals[domain] = domain_bytes

        print(f"── {domain.upper()} ({human_size(domain_bytes)}) ──")
        print()

        for ds in datasets:
            status = check_bundled(ds)
            is_bundled = "BUNDLED" in status
            if is_bundled:
                total_bundled += 1
            elif "NOT IN REPO" in status:
                total_missing += 1

            priority_tag = {"required": "[REQ]", "recommended": "[REC]",
                            "optional": "[OPT]", "future": "[FUT]"}[ds.priority]

            print(f"  {priority_tag} {ds.name}")
            print(f"       Size: {ds.size_estimate}")
            print(f"       Status: {status}")
            if ds.bundled_subset:
                print("       Note: repo has SUBSET only (not full dataset)")
            print(f"       Used by: {', '.join(ds.used_by)}")
            if ds.notes:
                print(f"       Notes: {ds.notes}")
            print(f"       URL: {ds.url[:80]}{'...' if len(ds.url) > 80 else ''}")
            print()

            total_bytes += ds.size_bytes

    # Summary
    print("=" * 90)
    print("SUMMARY")
    print("=" * 90)
    print()
    print(f"  Total datasets:  {len(DATASETS)}")
    print(f"  Already bundled: {total_bundled}")
    print(f"  Not in repo:     {total_missing}")
    print()
    print("  Size by domain:")
    for domain, nbytes in sorted(domain_totals.items(), key=lambda x: -x[1]):
        bar = "█" * max(1, int(nbytes / max(domain_totals.values()) * 40))
        print(f"    {domain:12s}  {human_size(nbytes):>10s}  {bar}")
    print()
    print(f"  Total download (all):     {human_size(total_bytes)}")

    # Exclude already-bundled
    new_bytes = sum(ds.size_bytes for ds in DATASETS
                    if "BUNDLED" not in check_bundled(ds))
    print(f"  New downloads needed:     {human_size(new_bytes)}")
    print()

    # Download time estimates
    speeds = [
        ("1 Mbps (slow DSL)", 1_000_000 / 8),
        ("10 Mbps (broadband)", 10_000_000 / 8),
        ("50 Mbps (fast)", 50_000_000 / 8),
        ("100 Mbps (fiber)", 100_000_000 / 8),
    ]
    print("  Download time estimates (new data only):")
    for label, bps in speeds:
        secs = new_bytes / bps if bps > 0 else 0
        if secs < 60:
            time_str = f"{secs:.0f} seconds"
        elif secs < 3600:
            time_str = f"{secs/60:.1f} minutes"
        else:
            time_str = f"{secs/3600:.1f} hours"
        print(f"    {label:25s}: {time_str}")
    print()

    # Priority breakdown
    for prio in ["required", "recommended", "optional", "future"]:
        items = [ds for ds in DATASETS if ds.priority == prio]
        prio_bytes = sum(ds.size_bytes for ds in items)
        print(f"  {prio.upper():12s}: {len(items):2d} datasets, {human_size(prio_bytes)}")
    print()

    # USB storage estimate
    print("  USB cold storage estimate:")
    print(f"    Minimum (required only):     {human_size(sum(ds.size_bytes for ds in DATASETS if ds.priority == 'required'))}")
    print(f"    Recommended (req+rec):       {human_size(sum(ds.size_bytes for ds in DATASETS if ds.priority in ('required', 'recommended')))}")
    print(f"    Full (all including future):  {human_size(total_bytes)}")
    print(f"    With Gaia DR3 spectroscopic: ~{human_size(total_bytes + 100_000_000)}")
    print(f"    With Planck full likelihood:  ~{human_size(total_bytes + 2_000_000_000)}")
    print()

    # What's NOT used by any script
    print("  ── BUNDLED BUT NOT DIRECTLY USED ──")
    unused = [
        ("data/noaa/hurdat2.txt", "6.7 MB", "hurricanes — gap84 uses for pattern analogy, not core physics"),
        ("data/usgs/earthquakes_*.csv", "1.3 MB", "seismology — gap84/154/155 pattern analysis, not core physics"),
    ]
    for path, size, note in unused:
        print(f"    {path}: {size} — {note}")
    print()
    print("  These are valid gap script inputs but not part of the core BRT derivation chain.")
    print("  All core physics (d=4, couplings, masses, PMNS, cosmology) uses NO external data —")
    print("  experimental values are for COMPARISON only. BRT derives from geometry alone.")


# ============================================================
# DOWNLOADER
# ============================================================

def download_file(url: str, dest: Path, retries: int = 3) -> bool:
    """Download a file with retry logic."""
    if dest.exists():
        print(f"    SKIP (exists): {dest.name}")
        return True

    dest.parent.mkdir(parents=True, exist_ok=True)

    for attempt in range(retries):
        try:
            print(f"    Downloading: {url[:70]}...")
            req = urllib.request.Request(url, headers={"User-Agent": "BRT-DataDownloader/1.0"})
            with urllib.request.urlopen(req, timeout=60) as response:
                with open(dest, "wb") as f:
                    shutil.copyfileobj(response, f)
            actual_size = dest.stat().st_size
            print(f"    OK: {dest.name} ({human_size(actual_size)})")
            return True
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            wait = 2 ** (attempt + 1)
            print(f"    RETRY ({attempt+1}/{retries}): {e}")
            if attempt < retries - 1:
                print(f"    Waiting {wait}s...")
                time.sleep(wait)

    print(f"    FAILED: {dest.name}")
    return False


def download_domain(domain: str, dest_dir: Path, include_unfiltered: bool = False):
    """Download all datasets for a domain."""
    datasets = [ds for ds in DATASETS if ds.domain == domain]
    if not datasets:
        print(f"No datasets for domain: {domain}")
        return

    domain_dir = dest_dir / domain
    domain_dir.mkdir(parents=True, exist_ok=True)

    print(f"\n── Downloading {domain.upper()} to {domain_dir} ──\n")

    succeeded = 0
    failed_list = []
    skipped = 0

    for ds in datasets:
        if ds.priority == "future":
            print(f"  SKIP (future): {ds.name}")
            skipped += 1
            continue

        # Skip unfiltered/optional unless --unfiltered flag
        if ds.priority == "optional" and not include_unfiltered:
            print(f"  SKIP (use --unfiltered for full catalogs): {ds.name}")
            skipped += 1
            continue

        # Check if already bundled and complete
        if ds.bundled_path and not ds.bundled_subset:
            bundled = ROOT / ds.bundled_path
            if bundled.exists():
                print(f"  SKIP (bundled): {ds.name} → {ds.bundled_path}")
                skipped += 1
                continue

        dest_file = domain_dir / ds.filename
        if download_file(ds.url, dest_file):
            succeeded += 1
        else:
            failed_list.append(ds.name)

    print(f"\n  Results: {succeeded} downloaded, {skipped} skipped, {len(failed_list)} failed")
    if failed_list:
        print(f"  Failed: {', '.join(failed_list)}")


def download_all(dest_dir: Path, include_unfiltered: bool = False):
    """Download all domains."""
    domains = sorted(set(ds.domain for ds in DATASETS))
    for domain in domains:
        download_domain(domain, dest_dir, include_unfiltered)


# ============================================================
# VERIFICATION
# ============================================================

def verify_bundled():
    """Verify all bundled datasets exist and report sizes."""
    print("\n── BUNDLED DATA VERIFICATION ──\n")
    all_ok = True
    for ds in DATASETS:
        if not ds.bundled_path:
            continue
        path = ROOT / ds.bundled_path
        if path.is_file():
            size = path.stat().st_size
            print(f"  OK   {ds.bundled_path} ({human_size(size)})")
        elif path.is_dir():
            count = sum(1 for f in path.rglob("*") if f.is_file())
            total = sum(f.stat().st_size for f in path.rglob("*") if f.is_file())
            print(f"  OK   {ds.bundled_path} ({count} files, {human_size(total)})")
        else:
            print(f"  MISS {ds.bundled_path}")
            all_ok = False
    return all_ok


# ============================================================
# MAIN
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description="BRT Public Dataset Downloader & Inventory",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scripts/download_datasets.py --inventory
  python scripts/download_datasets.py --verify
  python scripts/download_datasets.py --download cosmology
  python scripts/download_datasets.py --download all
  python scripts/download_datasets.py --download all --dest /mnt/usb/brt-data
        """,
    )
    parser.add_argument("--inventory", action="store_true",
                        help="Print complete dataset inventory")
    parser.add_argument("--verify", action="store_true",
                        help="Verify bundled datasets exist")
    parser.add_argument("--download", type=str, metavar="DOMAIN",
                        help="Download datasets (domain name or 'all')")
    parser.add_argument("--dest", type=Path, default=DEFAULT_DEST,
                        help=f"Download destination (default: {DEFAULT_DEST})")
    parser.add_argument("--unfiltered", action="store_true",
                        help="Include full unfiltered catalogs (large downloads)")
    parser.add_argument("--json", action="store_true",
                        help="Output inventory as JSON")

    args = parser.parse_args()

    if args.json:
        inventory = []
        for ds in DATASETS:
            inventory.append({
                "name": ds.name,
                "domain": ds.domain,
                "url": ds.url,
                "filename": ds.filename,
                "size_estimate": ds.size_estimate,
                "size_bytes": ds.size_bytes,
                "description": ds.description,
                "used_by": ds.used_by,
                "bundled_path": ds.bundled_path,
                "bundled_subset": ds.bundled_subset,
                "priority": ds.priority,
                "status": check_bundled(ds),
                "notes": ds.notes,
            })
        print(json.dumps(inventory, indent=2))
        return

    if args.verify:
        ok = verify_bundled()
        sys.exit(0 if ok else 1)

    if args.download:
        if args.download == "all":
            download_all(args.dest, include_unfiltered=args.unfiltered)
        else:
            download_domain(args.download, args.dest,
                            include_unfiltered=args.unfiltered)
        return

    # Default: inventory
    print_inventory()


if __name__ == "__main__":
    main()
