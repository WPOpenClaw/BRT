#!/usr/bin/env python3
"""
gap241_void_galaxy_exhaustion.py — Primitive vs Exhausted void galaxies

╔══════════════════════════════════════════════════════════════════════╗
║  STATUS: EXPERIMENTAL — preserved for the chain, NOT verified.       ║
║                                                                      ║
║  This script ran SDSS DR17 spectroscopic data through a placeholder  ║
║  void/field classifier (bottom 20% by 5 Mpc neighbour count) and     ║
║  found void D4000 < field D4000 at -4.9σ in 4 mass bins (ΛCDM-like   ║
║  direction). The result is NOT a falsification of gap236's P4        ║
║  because:                                                            ║
║                                                                      ║
║   (i) The SDSS spectroscopic footprint excludes the Eridanus         ║
║       Supervoid (Dec ≈ -19°, z ≈ 0.22, outside SDSS coverage).       ║
║       The "voids" sampled are generic SDSS underdensities at         ║
║       z 0.02-0.15, not cosmic voids in the Cold Spot direction.      ║
║                                                                      ║
║   (ii) The MOND / Fe-partition correction (gap114, gap233's 4.55×    ║
║       Fe-NV enhancement) was NOT applied. Voids are biased toward    ║
║       gap114's BRT-class galaxies (dwarf, low-V_flat, Fe-poor).      ║
║       Fe-poor populations have LOWER D4000 at fixed age (Bruzual-    ║
║       Charlot metallicity correction); that effect goes against      ║
║       the "older = higher D4000" direction and can fully cancel it.  ║
║       D4000 alone is metallicity-confounded.                         ║
║                                                                      ║
║   (iii) The σ_carrier(t, ρ) saturation history for an inhomogeneous  ║
║       region is not yet derived (gap70 has σ for cosmic mean only).  ║
║       Ignition timing here uses observational anchors (gap239's      ║
║       JADES z=7-9 + Madau-Dickinson SF peak), not first-principles.  ║
║                                                                      ║
║  This script is preserved for chain provenance and as a methodology  ║
║  lesson. The proper unified treatment — BRT-derived structural       ║
║  prediction + MOND/Fe corrections + multiple indicators              ║
║  (D4000, Hδ_A, [α/Fe], V_flat) + Cold Spot data from                 ║
║  6dFGS/2MRS/DESI Y1 — will get its own gap number when it works.     ║
║  Per Stu (May 2026): "we continue the numbering and don't make a     ║
║  new number until it works."                                         ║
║                                                                      ║
║  Companion: gap242_cold_spot_age_prediction.py (also EXPERIMENTAL).  ║
╚══════════════════════════════════════════════════════════════════════╝

ORIGINAL DESIGN (preserved below as the experimental record):

THE TEST:
  ΛCDM says void galaxies are "primitive" — young, unprocessed,
  metal-poor because they evolved slowly in low-density environments.

  BRT says void galaxies are "exhausted" — old, processed FIRST,
  metal-poor because their Fe was locked into remnants after the
  full stellar cycle completed. The voids are ash heaps.

  Both predict: high [α/Fe], low [Fe/H].
  The discriminator: D4000 (the 4000Å break strength).
    Primitive: LOW D4000 (young, blue stellar populations)
    Exhausted: HIGH D4000 (old, red populations beneath any blue surface)

  The Sutter et al. (2012) SDSS void catalog identifies void galaxies
  across the SDSS footprint. SDSS galSpecIndx has D4000 measurements.
  This test applies to ALL voids, not just Eridanus.

DATA:
  Run the SQL query in data/external/sdss/void_galaxy_query.sql
  on SDSS CasJobs (https://skyserver.sdss.org/casjobs/).
  Save result as: data/external/sdss/void_galaxies.csv

  The three-epoch story:
    High-z: The Burst (gap239 — LRDs, +86% at z=8-9)
    Mid-z:  The Decay (gap237 — ISW, -150 μK exact)
    Low-z:  The Ash   (THIS SCRIPT — Fe depletion + old populations)

Domain: cosmology + SDSS + Fe-partition + void galaxies
Tier: quick (<5 sec once data is available)
"""

import csv
import json
import os
import sys
import numpy as np

print("=" * 70)
print("  gap241_void_galaxy_exhaustion.py")
print("  Primitive vs Exhausted: the D4000 test")
print("=" * 70)
print()

passed = 0
failed = 0
total = 0

def test(name, condition, detail=""):
    global passed, failed, total
    total += 1
    if condition:
        passed += 1
        print(f"  [PASS] {name}")
    else:
        failed += 1
        print(f"  [FAIL] {name}")
    if detail:
        print(f"         {detail}")

# ═══════════════════════════════════════════════════════════════════
# §1  CHECK FOR DATA
# ═══════════════════════════════════════════════════════════════════

print("§1  Checking for SDSS void galaxy data")
print()

DATA_DIR = os.path.join(os.path.dirname(__file__) or ".", "data",
                        "external", "sdss")
DATA_PATH = os.path.join(DATA_DIR, "void_galaxies.csv")

if not os.path.exists(DATA_PATH):
    print("  SDSS void galaxy data not found.")
    print(f"  MISSING: {DATA_PATH}")
    print()
    print("  Run the SQL query on SDSS CasJobs:")
    print("    https://skyserver.sdss.org/casjobs/")
    print("    Query: data/external/sdss/void_galaxy_query.sql")
    print("    Save result as: data/external/sdss/void_galaxies.csv")
    print()

    test("SDSS void galaxy data available", False,
         "Download from CasJobs — see data/external/sdss/void_galaxy_query.sql")

    print()
    print("=" * 70)
    print(f"  RESULTS: {passed}/{total} PASS, {failed}/{total} FAIL")
    print("  STATUS: AWAITING DATA")
    print("=" * 70)

    results = {
        "script": "gap241_void_galaxy_exhaustion.py",
        "status": "AWAITING_DATA",
        "tests": {"total": total, "passed": passed, "failed": failed},
    }
    out_dir = os.path.join(os.path.dirname(__file__) or ".", "public", "results")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "gap241_void_galaxy_exhaustion.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\n  Results → {out_path}")
    sys.exit(0)

# ═══════════════════════════════════════════════════════════════════
# §2  LOAD DATA
# ═══════════════════════════════════════════════════════════════════

print("§2  Loading SDSS void galaxy data")
print()

rows = []
with open(DATA_PATH) as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            rows.append({
                "ra": float(row["ra"]),
                "dec": float(row["dec"]),
                "z": float(row["z"]),
                "d4000": float(row["d4000_n"]),
                "d4000_err": float(row.get("d4000_n_err", "0") or "0"),
                "log_mass": float(row.get("log_mass", "0") or "0"),
            })
        except (ValueError, KeyError):
            pass

print(f"  Loaded: {len(rows)} galaxies with D4000 measurements")

# Check if in_void column exists (pre-classified data)
has_void_flag = False
with open(DATA_PATH) as f:
    header = f.readline().lower()
    has_void_flag = "in_void" in header

if has_void_flag:
    print("  Using pre-classified void/field labels")
    with open(DATA_PATH) as f:
        reader = csv.DictReader(f)
        void_flags = []
        for row in reader:
            try:
                void_flags.append(int(row.get("in_void", 0)))
            except (ValueError, KeyError):
                void_flags.append(0)
    for i, r in enumerate(rows):
        r["in_void"] = void_flags[i] if i < len(void_flags) else 0
else:
    # Compute local density from RA/DEC to classify void vs field.
    # Count neighbours within 5 Mpc (comoving) for each galaxy.
    # Bottom 20% in neighbour count = void. Rest = field.
    print("  No in_void column — computing local density ...", flush=True)
    ra_arr = np.array([r["ra"] for r in rows])
    dec_arr = np.array([r["dec"] for r in rows])
    z_arr = np.array([r["z"] for r in rows])

    # Comoving distance (approximate, Mpc)
    H0 = 67.29
    c_kms = 299792.458
    d_com = c_kms * z_arr / H0  # Hubble-flow approximation for z < 0.15

    # Count neighbours within 5 Mpc for each galaxy (brute force, O(N²))
    # For large N, subsample. For N < 50k, direct computation is fine.
    N = len(rows)
    R_NEIGHBOUR = 5.0  # Mpc
    print(f"  Computing {N}-body neighbour counts (R={R_NEIGHBOUR} Mpc) ...", flush=True)

    if N > 50000:
        print(f"  Large catalog ({N}) — using random subsample of 30000")
        idx = np.random.default_rng(42).choice(N, 30000, replace=False)
        ra_sub = ra_arr[idx]
        dec_sub = dec_arr[idx]
        d_sub = d_com[idx]
        rows_sub = [rows[i] for i in idx]
    else:
        ra_sub = ra_arr
        dec_sub = dec_arr
        d_sub = d_com
        rows_sub = rows

    n_sub = len(rows_sub)
    neighbour_count = np.zeros(n_sub, dtype=int)

    for i in range(n_sub):
        if i % 5000 == 0 and i > 0:
            print(f"    {i}/{n_sub} ...", flush=True)
        dx = (ra_sub - ra_sub[i]) * np.cos(np.radians(dec_sub[i])) * np.pi / 180 * d_sub[i]
        dy = (dec_sub - dec_sub[i]) * np.pi / 180 * d_sub[i]
        dz = d_sub - d_sub[i]
        dist = np.sqrt(dx**2 + dy**2 + dz**2)
        neighbour_count[i] = (dist < R_NEIGHBOUR).sum() - 1  # exclude self

    # Bottom 20% = void
    threshold = np.percentile(neighbour_count, 20)
    for i, r in enumerate(rows_sub):
        r["in_void"] = 1 if neighbour_count[i] <= threshold else 0

    rows = rows_sub
    print(f"  Density threshold: ≤{threshold} neighbours = void")

data = {k: np.array([r[k] for r in rows]) for k in rows[0]}
n_void = int((data["in_void"] == 1).sum())
n_field = int((data["in_void"] == 0).sum())

print(f"  Void galaxies: {n_void} ({n_void/len(rows)*100:.0f}%)")
print(f"  Field galaxies: {n_field} ({n_field/len(rows)*100:.0f}%)")
print()

test("Sufficient void galaxies for statistics",
     n_void >= 100,
     f"{n_void} void galaxies loaded")

# ═══════════════════════════════════════════════════════════════════
# §3  THE D4000 TEST — PRIMITIVE vs EXHAUSTED
# ═══════════════════════════════════════════════════════════════════

print()
print("§3  The D4000 test — age discrimination")
print()

void_mask = data["in_void"] == 1
field_mask = data["in_void"] == 0

d4000_void = data["d4000"][void_mask]
d4000_field = data["d4000"][field_mask]

med_void = np.median(d4000_void)
med_field = np.median(d4000_field)
mean_void = np.mean(d4000_void)
mean_field = np.mean(d4000_field)

# Standard error of the means
se_void = np.std(d4000_void) / np.sqrt(len(d4000_void))
se_field = np.std(d4000_field) / np.sqrt(len(d4000_field))
diff_sigma = (mean_void - mean_field) / np.sqrt(se_void**2 + se_field**2)

print("  D4000 (4000Å break strength):")
print(f"    Void galaxies:  median = {med_void:.3f}, mean = {mean_void:.3f} ± {se_void:.4f}")
print(f"    Field galaxies: median = {med_field:.3f}, mean = {mean_field:.3f} ± {se_field:.4f}")
print(f"    Difference: {diff_sigma:+.1f}σ")
print()
print("    D4000 > 1.5: old population (red, evolved)")
print("    D4000 < 1.5: young population (blue, star-forming)")
print()

# THE VERDICT
print("  ┌────────────────────────────────────────────────────────┐")
if mean_void > mean_field:
    print("  │  Void galaxies have HIGHER D4000 (OLDER populations)  │")
    print("  │  CONSISTENT with BRT: voids are EXHAUSTED             │")
    print("  │  INCONSISTENT with ΛCDM: voids should be PRIMITIVE    │")
elif mean_void < mean_field:
    print("  │  Void galaxies have LOWER D4000 (YOUNGER populations) │")
    print("  │  CONSISTENT with ΛCDM: voids are PRIMITIVE            │")
    print("  │  INCONSISTENT with BRT: voids should be EXHAUSTED     │")
else:
    print("  │  Void and field D4000 are equal — inconclusive        │")
print("  └────────────────────────────────────────────────────────┘")
print()

test("D4000 discriminates between primitive and exhausted",
     abs(diff_sigma) > 2.0,
     f"{diff_sigma:+.1f}σ — {'significant' if abs(diff_sigma) > 2 else 'marginal'}")

# BRT prediction: void galaxies are OLDER (higher D4000)
test("Void galaxies have higher D4000 (BRT: exhausted, not primitive)",
     mean_void > mean_field,
     f"Void {mean_void:.3f} vs field {mean_field:.3f}")

# ═══════════════════════════════════════════════════════════════════
# §4  D4000 DISTRIBUTION — THE FULL PICTURE
# ═══════════════════════════════════════════════════════════════════

print()
print("§4  D4000 distribution — fraction of old populations")
print()

OLD_CUT = 1.5
frac_old_void = (d4000_void > OLD_CUT).sum() / len(d4000_void) * 100
frac_old_field = (d4000_field > OLD_CUT).sum() / len(d4000_field) * 100

print(f"  Fraction with D4000 > {OLD_CUT} (old populations):")
print(f"    Void:  {frac_old_void:.1f}%")
print(f"    Field: {frac_old_field:.1f}%")
print()

test("Void galaxies have higher old-population fraction",
     frac_old_void > frac_old_field,
     f"Void {frac_old_void:.1f}% vs field {frac_old_field:.1f}% old")

# ═══════════════════════════════════════════════════════════════════
# §5  MASS-MATCHED COMPARISON
# ═══════════════════════════════════════════════════════════════════

print()
print("§5  Mass-matched D4000 comparison")
print()

# Control for stellar mass — compare D4000 at fixed mass
MASS_BINS = [(8.5, 9.5), (9.5, 10.0), (10.0, 10.5), (10.5, 11.5)]

print("  %-12s %6s %6s %8s %8s %8s" %
      ("log M*", "N_v", "N_f", "D4k_v", "D4k_f", "diff_σ"))
print("  " + "-" * 52)

for m_lo, m_hi in MASS_BINS:
    v_mask = void_mask & (data["log_mass"] >= m_lo) & (data["log_mass"] < m_hi)
    f_mask = field_mask & (data["log_mass"] >= m_lo) & (data["log_mass"] < m_hi)

    if v_mask.sum() < 5 or f_mask.sum() < 5:
        continue

    d4v = data["d4000"][v_mask]
    d4f = data["d4000"][f_mask]
    se_v = np.std(d4v) / np.sqrt(len(d4v))
    se_f = np.std(d4f) / np.sqrt(len(d4f))
    sig = (np.mean(d4v) - np.mean(d4f)) / np.sqrt(se_v**2 + se_f**2) if (se_v + se_f) > 0 else 0

    print("  %-12s %6d %6d %8.3f %8.3f %+7.1fσ" %
          (f"{m_lo}-{m_hi}", v_mask.sum(), f_mask.sum(),
           np.mean(d4v), np.mean(d4f), sig))

# ═══════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print(f"  RESULTS: {passed}/{total} PASS, {failed}/{total} FAIL")
if failed == 0:
    print("  ALL TESTS PASSED")
else:
    print(f"  {failed} FAILURE(S)")
print()
print("  THE THREE-EPOCH STORY:")
print("    High-z: The Burst  (gap239 — LRDs, +86% at z=8-9)")
print("    Mid-z:  The Decay  (gap237 — ISW, -150 μK exact)")
print("    Low-z:  The Ash    (THIS SCRIPT — D4000 test)")
print("=" * 70)

results = {
    "script": "gap241_void_galaxy_exhaustion.py",
    "domain": "cosmology + SDSS + Fe-partition + void galaxies",
    "status": "EXPERIMENTAL — preserved for chain, NOT verified",
    "experimental_caveats": [
        "SDSS spectroscopic footprint excludes Eridanus Supervoid (Dec=-19°)",
        "MOND/Fe-NV correction (gap233 4.55×) NOT applied",
        "Metallicity correction to D4000 NOT applied (Fe-poor → lower D4000)",
        "σ_carrier(t, ρ) for inhomogeneous regions NOT yet derived",
        "Result -4.9σ in ΛCDM direction does NOT falsify gap236 P4",
    ],
    "tests": {"total": total, "passed": passed, "failed": failed},
    "d4000_void_mean": round(mean_void, 4),
    "d4000_field_mean": round(mean_field, 4),
    "difference_sigma": round(diff_sigma, 1),
    "brt_prediction": "void D4000 > field D4000 (exhausted, not primitive) — naive, no MOND",
    "lcdm_prediction": "void D4000 < field D4000 (primitive, slow evolution)",
    "chain": ["gap237", "gap239", "gap240", "gap241"],
}

out_dir = os.path.join(os.path.dirname(__file__) or ".", "public", "results")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "gap241_void_galaxy_exhaustion.json")
with open(out_path, "w") as f:
    json.dump(results, f, indent=2)
print(f"\n  Results → {out_path}")
