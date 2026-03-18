#!/usr/bin/env python3
"""
download_seti_catalog.py — Download & prepare SETI target catalogs for BRT analysis

Downloads publicly available SETI target catalogs and cross-matches with
stellar property databases to prepare data for gap48_seti_stratification.py.

Data sources (all public, no authentication required):
  1. Breakthrough Listen Exotica Catalog (Lacki+2021):
     - Sidereal targets CSV with RA, Dec, distance, proper motion
     - URL: https://seti.berkeley.edu/exotica/BLExoticaCatalog_20E_Sidereal.csv

  2. Breakthrough Listen Open Data Archive API:
     - Observation metadata with target names, positions, telescope, frequency
     - API: https://breakthroughinitiatives.org/opendatasearch
     - Docs: https://github.com/ggroode/bl-opendata

  3. Breakthrough Listen Primary Target List (Isaacson+2017):
     - 1702 nearby stars, the core BL sample
     - Paper: https://arxiv.org/abs/1701.06227
     - Target list PDF: https://seti.berkeley.edu/listen/BL_Target_Stars_All_Sky_3Jan2016.pdf
     - The actual machine-readable table is in the paper's appendix (VizieR J/PASP/129/054501)

  4. VizieR catalogs (CDS/Strasbourg):
     - Isaacson+2017 target table: J/PASP/129/054501
     - Gaia DR3: I/355/gaiadr3
     - APOGEE DR17: III/286 (stellar parameters incl. [Fe/H])
     - Geneva-Copenhagen Survey: V/130 (FGK dwarf [Fe/H])

  5. Gaia archive (TAP):
     - https://gea.esac.esa.int/tap-server/tap

Usage:
  python scripts/download_seti_catalog.py --all          # Download everything
  python scripts/download_seti_catalog.py --exotica      # BL Exotica CSV only
  python scripts/download_seti_catalog.py --primary      # BL primary targets (VizieR)
  python scripts/download_seti_catalog.py --archive      # BL observation metadata
  python scripts/download_seti_catalog.py --crossmatch   # Cross-match with Gaia/APOGEE

Output: data/seti/ directory with CSV files ready for gap48 analysis.

Dependencies:
  - requests (HTTP downloads)
  - astropy (optional, for FITS/VOTable parsing)
  - astroquery (optional, for VizieR/Gaia TAP queries)

If astropy/astroquery are not installed, the script falls back to
direct HTTP downloads of CSV files.
"""

import argparse
import csv
import io
import json
import time
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "seti"


# ══════════════════════════════════════════════════════════════════════
# HTTP UTILITIES
# ══════════════════════════════════════════════════════════════════════

def download_with_retry(url, max_retries=4, desc="file"):
    """Download URL with exponential backoff retry."""
    try:
        import requests
    except ImportError:
        print("  ERROR: 'requests' package required. Install with: pip install requests")
        return None

    delays = [2, 4, 8, 16]
    for attempt in range(max_retries + 1):
        try:
            print(f"  Downloading {desc}...")
            print(f"    URL: {url}")
            resp = requests.get(url, timeout=60)
            resp.raise_for_status()
            print(f"    OK: {len(resp.content)} bytes")
            return resp
        except requests.RequestException as e:
            if attempt < max_retries:
                delay = delays[min(attempt, len(delays) - 1)]
                print(f"    Retry {attempt + 1}/{max_retries} in {delay}s: {e}")
                time.sleep(delay)
            else:
                print(f"    FAILED after {max_retries} retries: {e}")
                return None


# ══════════════════════════════════════════════════════════════════════
# 1. BREAKTHROUGH LISTEN EXOTICA CATALOG
# ══════════════════════════════════════════════════════════════════════

EXOTICA_SIDEREAL_URL = (
    "https://seti.berkeley.edu/exotica/BLExoticaCatalog_20E_Sidereal.csv"
)
EXOTICA_SOLSYS_URL = (
    "https://seti.berkeley.edu/exotica/BLExoticaCatalog_20E_SolSys.csv"
)


def download_exotica():
    """Download BL Exotica Catalog sidereal targets."""
    print("\n" + "=" * 70)
    print("1. BREAKTHROUGH LISTEN EXOTICA CATALOG (Lacki+2021)")
    print("=" * 70)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_path = DATA_DIR / "bl_exotica_sidereal.csv"

    resp = download_with_retry(EXOTICA_SIDEREAL_URL, desc="Exotica Sidereal CSV")
    if resp is None:
        return None

    out_path.write_bytes(resp.content)
    print(f"  Saved to: {out_path}")

    # Parse and summarize
    lines = resp.text.strip().split("\n")
    print(f"  Total lines: {len(lines)} (including header)")

    # Try to parse as CSV
    reader = csv.DictReader(io.StringIO(resp.text))
    fields = reader.fieldnames
    print(f"  Columns: {fields}")

    n_rows = 0
    n_with_coords = 0
    for row in reader:
        n_rows += 1
        ra = row.get("RA (decimal)", row.get("RA", ""))
        dec = row.get("Dec (decimal)", row.get("Dec", ""))
        if ra and dec:
            try:
                float(ra)
                float(dec)
                n_with_coords += 1
            except ValueError:
                pass

    print(f"  Data rows: {n_rows}")
    print(f"  With coordinates: {n_with_coords}")
    return out_path


# ══════════════════════════════════════════════════════════════════════
# 2. BL PRIMARY TARGETS (Isaacson+2017) via VizieR
# ══════════════════════════════════════════════════════════════════════

# VizieR TAP endpoint for the Isaacson+2017 table
VIZIER_TAP_URL = "https://tapvizier.cds.unistra.fr/TAPVizieR/tap/sync"
ISAACSON_CATALOG = "J/PASP/129/054501"


def download_primary_vizier():
    """
    Download BL primary target list from VizieR (Isaacson+2017).

    The paper's Table 1 contains 1702 stars with:
    - HIP number, HD number, Name
    - RA, Dec (J2000)
    - Distance (pc)
    - Spectral type
    - V magnitude

    VizieR catalog: J/PASP/129/054501
    """
    print("\n" + "=" * 70)
    print("2. BL PRIMARY TARGETS (Isaacson+2017) via VizieR TAP")
    print("=" * 70)

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # ADQL query for the primary target table
    adql = f"""
    SELECT *
    FROM "{ISAACSON_CATALOG}/table1"
    """

    params = {
        "REQUEST": "doQuery",
        "LANG": "ADQL",
        "FORMAT": "csv",
        "QUERY": adql.strip(),
    }

    url = VIZIER_TAP_URL + "?" + urlencode(params)
    resp = download_with_retry(url, desc="Isaacson+2017 Table 1 (VizieR)")

    if resp is None:
        print("  Trying alternative table name...")
        # Try alternative table names
        for table_suffix in ["table2", "table3", "targets", "cat"]:
            adql_alt = f'SELECT * FROM "{ISAACSON_CATALOG}/{table_suffix}"'
            params["QUERY"] = adql_alt.strip()
            url_alt = VIZIER_TAP_URL + "?" + urlencode(params)
            resp = download_with_retry(
                url_alt, desc=f"Isaacson+2017 {table_suffix}")
            if resp is not None:
                break

    if resp is None:
        # Fallback: list available tables in the catalog
        print("\n  Listing available tables in catalog...")
        adql_tables = """
        SELECT table_name, description
        FROM TAP_SCHEMA.tables
        WHERE table_name LIKE '%054501%'
        """
        params["QUERY"] = adql_tables.strip()
        url_tables = VIZIER_TAP_URL + "?" + urlencode(params)
        resp_tables = download_with_retry(url_tables, desc="catalog table list")
        if resp_tables:
            print(f"  Available tables:\n{resp_tables.text[:2000]}")
        return None

    out_path = DATA_DIR / "bl_primary_isaacson2017.csv"
    out_path.write_bytes(resp.content)
    print(f"  Saved to: {out_path}")

    # Summarize
    lines = resp.text.strip().split("\n")
    print(f"  Total lines: {len(lines)}")
    if len(lines) > 1:
        print(f"  Header: {lines[0][:200]}")
        print(f"  First row: {lines[1][:200]}")
    return out_path


def download_primary_fallback():
    """
    Fallback: Download the BL primary target list PDF and extract manually.
    Also try CDS/VizieR direct catalog access.
    """
    print("\n" + "=" * 70)
    print("2b. BL PRIMARY TARGETS — CDS/VizieR direct access")
    print("=" * 70)

    # Try direct VizieR catalog download (CSV format)
    vizier_url = (
        "https://vizier.cds.unistra.fr/viz-bin/votable?"
        "-source=J/PASP/129/054501&-out.max=unlimited&-out.form=CSV"
    )
    resp = download_with_retry(vizier_url, desc="VizieR direct CSV")
    if resp:
        out_path = DATA_DIR / "bl_primary_vizier_direct.csv"
        out_path.write_bytes(resp.content)
        print(f"  Saved to: {out_path}")
        return out_path

    return None


# ══════════════════════════════════════════════════════════════════════
# 3. BL OPEN DATA ARCHIVE API
# ══════════════════════════════════════════════════════════════════════

BL_ARCHIVE_API = "https://breakthroughinitiatives.org/opendatasearch"


def query_bl_archive(target="", limit=500):
    """
    Query the BL Open Data Archive for observation metadata.

    API returns JSON with fields:
    - target, telescope, utc, mjd, ra, decl, center_freq, file_type,
      size, md5sum, url

    Parameters:
        target: Target name filter (empty = all targets, "HIP" = Hipparcos stars)
        limit: Max results (API caps at 500)
    """
    try:
        import requests
    except ImportError:
        print("  ERROR: 'requests' required")
        return None

    # The API endpoint (from ggroode/bl-opendata documentation)
    api_url = "https://blpd0.ssl.berkeley.edu/api/query"

    params = {"target": target}
    print(f"  Querying BL archive API for target='{target}'...")

    try:
        resp = requests.get(api_url, params=params, timeout=30)
        if resp.status_code == 200:
            data = resp.json()
            print(f"  Got {len(data)} results")
            return data
        else:
            print(f"  HTTP {resp.status_code}: {resp.text[:200]}")
    except Exception as e:
        print(f"  API query failed: {e}")

    return None


def download_archive_metadata():
    """
    Download unique target list from BL archive by querying for HIP stars.
    """
    print("\n" + "=" * 70)
    print("3. BL OPEN DATA ARCHIVE — observation metadata")
    print("=" * 70)

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Query for targets with "HIP" prefix (Hipparcos stars = primary targets)
    data = query_bl_archive(target="HIP")

    if data is None:
        print("  Archive API not accessible from this environment.")
        print("  To query manually:")
        print("    curl 'https://blpd0.ssl.berkeley.edu/api/query?target=HIP'")
        print("  Or visit: https://seti.berkeley.edu/opendata")
        return None

    # Extract unique targets with positions
    targets = {}
    for entry in data:
        name = entry.get("target", "")
        if name not in targets:
            targets[name] = {
                "target": name,
                "ra": entry.get("ra", ""),
                "decl": entry.get("decl", ""),
                "telescope": entry.get("telescope", ""),
                "n_observations": 0,
            }
        targets[name]["n_observations"] += 1

    print(f"  Unique targets: {len(targets)}")

    # Save to CSV
    out_path = DATA_DIR / "bl_archive_targets.csv"
    if targets:
        with open(out_path, "w", newline="") as f:
            writer = csv.DictWriter(
                f, fieldnames=["target", "ra", "decl", "telescope", "n_observations"])
            writer.writeheader()
            for t in sorted(targets.values(), key=lambda x: x["target"]):
                writer.writerow(t)
        print(f"  Saved to: {out_path}")
    return out_path


# ══════════════════════════════════════════════════════════════════════
# 4. CROSS-MATCH WITH GAIA DR3 AND APOGEE
# ══════════════════════════════════════════════════════════════════════

GAIA_TAP_URL = "https://gea.esac.esa.int/tap-server/tap/sync"


def crossmatch_gaia(target_csv):
    """
    Cross-match BL targets with Gaia DR3 for precise parallaxes and
    Galactic coordinates.

    Uses Gaia TAP service with ADQL cone search around each target.
    """
    print("\n" + "=" * 70)
    print("4. CROSS-MATCH WITH GAIA DR3")
    print("=" * 70)

    if target_csv is None or not Path(target_csv).exists():
        print("  No target CSV available. Run --exotica or --primary first.")
        return None

    # Read target positions
    targets = []
    with open(target_csv) as f:
        reader = csv.DictReader(f)
        for row in reader:
            ra_key = next((k for k in row if "RA" in k.upper() or "ra" in k), None)
            dec_key = next(
                (k for k in row if "DEC" in k.upper() or "dec" in k.lower()), None)
            if ra_key and dec_key:
                try:
                    ra = float(row[ra_key])
                    dec = float(row[dec_key])
                    name = row.get("Name", row.get("target", row.get("name", "")))
                    targets.append({"name": name, "ra": ra, "dec": dec})
                except ValueError:
                    continue

    print(f"  Targets with coordinates: {len(targets)}")

    if not targets:
        print("  No valid coordinates found in target CSV.")
        return None

    # For a full cross-match, we'd upload the target table to Gaia TAP
    # and do a positional cross-match. For now, generate the ADQL template.

    print("\n  === GAIA DR3 CROSS-MATCH INSTRUCTIONS ===")
    print()
    print("  Option A: Use astroquery (Python)")
    print("  -" * 35)
    print("""
    from astroquery.gaia import Gaia
    from astropy.coordinates import SkyCoord
    import astropy.units as u

    # For each target:
    coord = SkyCoord(ra=RA_deg, dec=DEC_deg, unit='deg', frame='icrs')
    j = Gaia.cone_search_async(coord, radius=5*u.arcsec)
    result = j.get_results()
    # result contains: parallax, l, b, phot_g_mean_mag, etc.
    """)

    print("  Option B: Use Gaia TAP directly")
    print("  -" * 35)

    # Generate sample ADQL for first 5 targets
    sample = targets[:5]
    conditions = []
    for t in sample:
        conditions.append(
            f"CONTAINS(POINT('ICRS', ra, dec), "
            f"CIRCLE('ICRS', {t['ra']:.6f}, {t['dec']:.6f}, 0.00139)) = 1"
        )

    adql = f"""
    SELECT source_id, ra, dec, parallax, parallax_error,
           l, b, phot_g_mean_mag, bp_rp, teff_gspphot,
           logg_gspphot, mh_gspphot
    FROM gaiadr3.gaia_source
    WHERE {' OR '.join(conditions)}
    """
    print(f"  Sample ADQL query (first {len(sample)} targets):")
    print(f"  {adql}")

    print("\n  Option C: Use CDS X-Match service")
    print("  -" * 35)
    print("  Upload target CSV to: https://cdsxmatch.cds.unistra.fr/")
    print("  Cross-match with: I/355/gaiadr3 (Gaia DR3)")
    print("  Radius: 5 arcsec")
    print("  Output: CSV with parallax, l, b, Teff, [M/H]")

    # Generate the script that does the actual cross-match
    script_path = DATA_DIR / "run_gaia_crossmatch.py"
    script_content = '''#!/usr/bin/env python3
"""
run_gaia_crossmatch.py — Cross-match BL targets with Gaia DR3 + APOGEE

Requirements:
  pip install astroquery astropy requests

This script:
  1. Reads BL target positions from CSV
  2. Queries Gaia DR3 via TAP for parallax, l, b, Teff, [M/H]
  3. Computes galactocentric radius R_gal for each target
  4. Queries APOGEE DR17 via VizieR for spectroscopic [Fe/H]
  5. Outputs merged catalog ready for gap48 analysis
"""

import csv
import sys
import time
from pathlib import Path

import numpy as np

try:
    from astroquery.gaia import Gaia
    from astroquery.vizier import Vizier
    from astropy.coordinates import SkyCoord, Galactocentric
    import astropy.units as u
    HAS_ASTRO = True
except ImportError:
    HAS_ASTRO = False
    print("astroquery/astropy not installed. Install with:")
    print("  pip install astroquery astropy")
    sys.exit(1)

DATA_DIR = Path(__file__).resolve().parent
ROOT = DATA_DIR.parent.parent


def load_targets(csv_path):
    """Load target RA, Dec from CSV."""
    targets = []
    with open(csv_path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            ra_key = next((k for k in row if "RA" in k.upper()), None)
            dec_key = next((k for k in row if "DEC" in k.upper()), None)
            if ra_key and dec_key:
                try:
                    targets.append({
                        "name": row.get("Name", row.get("target", "")),
                        "ra": float(row[ra_key]),
                        "dec": float(row[dec_key]),
                    })
                except ValueError:
                    continue
    return targets


def gaia_crossmatch(targets, radius_arcsec=5):
    """Cross-match target list with Gaia DR3."""
    results = []
    print(f"Cross-matching {len(targets)} targets with Gaia DR3...")
    for i, t in enumerate(targets):
        if i % 50 == 0:
            print(f"  {i}/{len(targets)}...")
        coord = SkyCoord(ra=t["ra"]*u.deg, dec=t["dec"]*u.deg, frame="icrs")
        try:
            j = Gaia.cone_search_async(coord, radius=radius_arcsec*u.arcsec)
            r = j.get_results()
            if len(r) > 0:
                # Take closest match
                best = r[0]
                results.append({
                    "name": t["name"],
                    "ra": t["ra"],
                    "dec": t["dec"],
                    "gaia_source_id": str(best["source_id"]),
                    "parallax_mas": float(best["parallax"]),
                    "parallax_err": float(best["parallax_error"]),
                    "l_deg": float(best["l"]),
                    "b_deg": float(best["b"]),
                    "G_mag": float(best["phot_g_mean_mag"]),
                    "teff": float(best.get("teff_gspphot", 0)),
                    "mh": float(best.get("mh_gspphot", 0)),
                })
            time.sleep(0.1)  # Rate limit
        except Exception as e:
            print(f"  WARN: {t['name']}: {e}")
    return results


def compute_rgal(results, R_sun_kpc=8.2):
    """Compute galactocentric radius from Gaia parallax + Galactic coords."""
    for r in results:
        if r["parallax_mas"] > 0:
            d_kpc = 1.0 / r["parallax_mas"]  # parallax in mas → distance in kpc
            l = np.radians(r["l_deg"])
            b = np.radians(r["b_deg"])
            x = d_kpc * np.cos(b) * np.cos(l)
            y = d_kpc * np.cos(b) * np.sin(l)
            X_gc = R_sun_kpc - x
            Y_gc = y
            r["R_gal_kpc"] = float(np.sqrt(X_gc**2 + Y_gc**2))
            r["d_kpc"] = d_kpc
        else:
            r["R_gal_kpc"] = None
            r["d_kpc"] = None
    return results


def apogee_crossmatch(results, radius_arcsec=5):
    """Cross-match with APOGEE DR17 for spectroscopic [Fe/H]."""
    print(f"Cross-matching {len(results)} targets with APOGEE DR17...")
    v = Vizier(columns=["RAJ2000", "DEJ2000", "[Fe/H]", "[alpha/Fe]",
                        "Teff", "logg", "Vhelio"],
               row_limit=1)
    for i, r in enumerate(results):
        if i % 50 == 0:
            print(f"  {i}/{len(results)}...")
        coord = SkyCoord(ra=r["ra"]*u.deg, dec=r["dec"]*u.deg, frame="icrs")
        try:
            result = v.query_region(coord, radius=radius_arcsec*u.arcsec,
                                    catalog="III/286")
            if result and len(result) > 0 and len(result[0]) > 0:
                row = result[0][0]
                r["apogee_feh"] = float(row["[Fe/H]"]) if "[Fe/H]" in row.colnames else None
                r["apogee_alpha_fe"] = float(row["[alpha/Fe]"]) if "[alpha/Fe]" in row.colnames else None
            else:
                r["apogee_feh"] = None
                r["apogee_alpha_fe"] = None
            time.sleep(0.1)
        except Exception:
            r["apogee_feh"] = None
            r["apogee_alpha_fe"] = None
    return results


def save_merged(results, out_path):
    """Save merged catalog to CSV."""
    if not results:
        print("No results to save.")
        return
    fields = list(results[0].keys())
    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in results:
            writer.writerow(r)
    print(f"Saved {len(results)} targets to {out_path}")


if __name__ == "__main__":
    # Look for any downloaded target CSV
    csvs = list(DATA_DIR.glob("bl_*.csv"))
    if not csvs:
        print("No BL target CSV found. Run download_seti_catalog.py first.")
        sys.exit(1)

    target_csv = csvs[0]
    print(f"Using: {target_csv}")

    targets = load_targets(target_csv)
    print(f"Loaded {len(targets)} targets")

    # Gaia cross-match
    gaia_results = gaia_crossmatch(targets)
    print(f"Gaia matches: {len(gaia_results)}")

    # Compute R_gal
    gaia_results = compute_rgal(gaia_results)

    # APOGEE cross-match
    gaia_results = apogee_crossmatch(gaia_results)

    # Save
    out_path = DATA_DIR / "bl_targets_merged.csv"
    save_merged(gaia_results, out_path)
    print(f"\\nDone. Feed this into gap48_seti_stratification.py")
'''
    script_path.write_text(script_content)
    print(f"\n  Generated cross-match script: {script_path}")
    return None


# ══════════════════════════════════════════════════════════════════════
# 5. FULL PIPELINE
# ══════════════════════════════════════════════════════════════════════

def download_all():
    """Run all download steps."""
    print("=" * 70)
    print("SETI CATALOG DOWNLOAD PIPELINE FOR BRT ANALYSIS")
    print("=" * 70)

    results = {}

    # Step 1: Exotica catalog
    results["exotica"] = download_exotica()

    # Step 2: Primary targets via VizieR
    results["primary"] = download_primary_vizier()
    if results["primary"] is None:
        results["primary"] = download_primary_fallback()

    # Step 3: Archive metadata
    results["archive"] = download_archive_metadata()

    # Step 4: Generate cross-match instructions
    target_csv = results.get("exotica") or results.get("primary")
    crossmatch_gaia(target_csv)

    # Summary
    print("\n" + "=" * 70)
    print("DOWNLOAD SUMMARY")
    print("=" * 70)
    for name, path in results.items():
        status = f"OK: {path}" if path else "FAILED (see above)"
        print(f"  {name:15s}: {status}")

    print(f"\n  Data directory: {DATA_DIR}")
    print("  Next: python scripts/download_seti_catalog.py --crossmatch")
    print("  Then: python gap48_seti_stratification.py")

    # Also generate a summary JSON for gap48 to consume
    summary = {
        "data_dir": str(DATA_DIR),
        "files": {
            k: str(v) if v else None for k, v in results.items()
        },
        "sources": {
            "exotica": {
                "url": EXOTICA_SIDEREAL_URL,
                "reference": "Lacki+2021, ApJS, 257, 42",
                "arxiv": "2006.11304",
            },
            "primary": {
                "vizier": ISAACSON_CATALOG,
                "reference": "Isaacson+2017, PASP, 129, 054501",
                "arxiv": "1701.06227",
            },
            "archive": {
                "url": "https://seti.berkeley.edu/opendata",
                "api": "https://blpd0.ssl.berkeley.edu/api/query",
                "reference": "Lebofsky+2019, PASP, 131, 124505",
                "arxiv": "1906.07391",
            },
            "gaia": {
                "tap": GAIA_TAP_URL,
                "catalog": "I/355/gaiadr3",
            },
            "apogee": {
                "vizier": "III/286",
                "reference": "SDSS DR17",
            },
        },
    }
    summary_path = DATA_DIR / "catalog_summary.json"
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"\n  Summary: {summary_path}")


# ══════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Download SETI target catalogs for BRT analysis")
    parser.add_argument("--all", action="store_true",
                        help="Download all catalogs")
    parser.add_argument("--exotica", action="store_true",
                        help="Download BL Exotica Catalog only")
    parser.add_argument("--primary", action="store_true",
                        help="Download BL primary targets (Isaacson+2017)")
    parser.add_argument("--archive", action="store_true",
                        help="Query BL Open Data Archive API")
    parser.add_argument("--crossmatch", action="store_true",
                        help="Generate Gaia/APOGEE cross-match script")
    args = parser.parse_args()

    if args.all or not any([args.exotica, args.primary, args.archive,
                            args.crossmatch]):
        download_all()
    else:
        if args.exotica:
            download_exotica()
        if args.primary:
            path = download_primary_vizier()
            if path is None:
                download_primary_fallback()
        if args.archive:
            download_archive_metadata()
        if args.crossmatch:
            csvs = list(DATA_DIR.glob("bl_*.csv"))
            if csvs:
                crossmatch_gaia(csvs[0])
            else:
                print("No target CSV found. Run --exotica or --primary first.")
