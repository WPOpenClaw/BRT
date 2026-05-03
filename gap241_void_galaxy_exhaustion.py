#!/usr/bin/env python3
"""
gap241_void_galaxy_exhaustion.py — Primitive vs Exhausted void galaxies

STATUS: AWAITING DATA (needs SDSS CasJobs query result)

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
                "d4000_err": float(row.get("d4000_n_err", 0)),
                "log_mass": float(row.get("log_mass", 0)),
                "in_void": int(row.get("in_void", 0)),
            })
        except (ValueError, KeyError):
            pass

data = {k: np.array([r[k] for r in rows]) for k in rows[0]}
n_void = (data["in_void"] == 1).sum()
n_field = (data["in_void"] == 0).sum()

print(f"  Total galaxies: {len(rows)}")
print(f"  Void galaxies: {n_void}")
print(f"  Field galaxies: {n_field}")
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
    "status": "EXPLORATORY",
    "tests": {"total": total, "passed": passed, "failed": failed},
    "d4000_void_mean": round(mean_void, 4),
    "d4000_field_mean": round(mean_field, 4),
    "difference_sigma": round(diff_sigma, 1),
    "brt_prediction": "void D4000 > field D4000 (exhausted, not primitive)",
    "lcdm_prediction": "void D4000 < field D4000 (primitive, slow evolution)",
    "chain": ["gap237", "gap239", "gap240", "gap241"],
}

out_dir = os.path.join(os.path.dirname(__file__) or ".", "public", "results")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "gap241_void_galaxy_exhaustion.json")
with open(out_path, "w") as f:
    json.dump(results, f, indent=2)
print(f"\n  Results → {out_path}")
