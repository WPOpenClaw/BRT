#!/usr/bin/env python3
"""
verify_data.py -- Verify integrity of Pantheon+ data files and JSON exports.

Checks:
  1. Pantheon+SH0ES.dat: row count, column structure, calibrator distribution
  2. Pantheon+SH0ES_STAT+SYS.cov.gz: file exists, gzip integrity
  3. MD5 checksum of .dat file
  4. JSON export files in web/data/python-results/

Usage:
    python scripts/verify_data.py
"""

import gzip
import hashlib
import json
import os
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXPECTED_MD5 = "2049b142e6aad384470b3364aa10f3fa"
EXPECTED_LINES = 1702  # 1 header + 1701 data rows
EXPECTED_COLUMNS = {
    "CID", "IDSURVEY", "zHD", "m_b_corr", "IS_CALIBRATOR", "USED_IN_SH0ES_HF",
}
EXPECTED_JSON_FILES = [
    "constraint-contours.json",
    "mcmc-summary.json",
    "tov-curves.json",
    "sparc-fits.json",
    "lattice-qcd.json",
    "atomic-comparison.json",
]


def verify_all(quiet=False):
    """Run all verification checks. Returns True if all pass."""
    dat_path = os.path.join(REPO_ROOT, "data", "external", "Pantheon+SH0ES.dat")
    cov_path = os.path.join(REPO_ROOT, "data", "external", "Pantheon+SH0ES_STAT+SYS.cov.gz")
    json_dir = os.path.join(REPO_ROOT, "web", "data", "python-results")

    passed = 0
    failed = 0

    def check(ok, pass_msg, fail_msg):
        nonlocal passed, failed
        if ok:
            passed += 1
            if not quiet:
                print(f"  PASS  {pass_msg}")
        else:
            failed += 1
            print(f"  FAIL  {fail_msg}")

    # ── 1. Pantheon+SH0ES.dat ────────────────────────────────────────

    if not quiet:
        print("Pantheon+SH0ES.dat")

    if not os.path.isfile(dat_path):
        print("  FAIL  File not found")
        return False

    with open(dat_path, "r") as f:
        lines = f.readlines()

    check(
        len(lines) == EXPECTED_LINES,
        f"Line count = {len(lines)} (1 header + 1701 SNe)",
        f"Expected {EXPECTED_LINES} lines, got {len(lines)}",
    )

    header = lines[0].strip().split()
    missing = EXPECTED_COLUMNS - set(header)
    check(
        not missing,
        f"All required columns present ({len(header)} total)",
        f"Missing columns: {missing}",
    )

    # MD5 checksum
    md5 = hashlib.md5()
    with open(dat_path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            md5.update(chunk)
    digest = md5.hexdigest()
    check(
        digest == EXPECTED_MD5,
        f"MD5 checksum matches ({digest[:16]}...)",
        f"MD5 mismatch: expected {EXPECTED_MD5}, got {digest}",
    )

    # Parse calibrator distribution (requires reading columns)
    if "IS_CALIBRATOR" in set(header) and "zHD" in set(header):
        cal_idx = header.index("IS_CALIBRATOR")
        zhd_idx = header.index("zHD")
        n_cal = 0
        n_non_cal = 0
        n_analysis = 0
        for line in lines[1:]:
            cols = line.strip().split()
            if len(cols) > max(cal_idx, zhd_idx):
                is_cal = int(cols[cal_idx])
                zhd = float(cols[zhd_idx])
                if is_cal == 1:
                    n_cal += 1
                else:
                    n_non_cal += 1
                    if zhd > 0.01:
                        n_analysis += 1

        check(
            n_cal > 0 and n_non_cal > 1500 and n_cal + n_non_cal == 1701,
            f"Calibrators = {n_cal}, Non-calibrators = {n_non_cal}, Total = {n_cal + n_non_cal}",
            f"Unexpected calibrator distribution: {n_cal} cal, {n_non_cal} non-cal",
        )
        check(
            1500 <= n_analysis <= 1650,
            f"Analysis SNe (z > 0.01) = {n_analysis}",
            f"Unexpected analysis count: {n_analysis} (expected ~1580)",
        )

    # ── 2. Covariance matrix ─────────────────────────────────────────

    if not quiet:
        print("\nPantheon+SH0ES_STAT+SYS.cov.gz")

    check(
        os.path.isfile(cov_path),
        f"File present ({os.path.getsize(cov_path) / (1024*1024):.1f} MB)" if os.path.isfile(cov_path) else "",
        "File not found",
    )

    if os.path.isfile(cov_path):
        try:
            with gzip.open(cov_path, "rb") as gz:
                gz.read(1024)
            check(True, "Gzip integrity OK", "")
        except Exception as e:
            check(False, "", f"Gzip corrupted: {e}")

    # ── 3. JSON export files ─────────────────────────────────────────

    if not quiet:
        print("\nJSON exports (web/data/python-results/)")

    for fname in EXPECTED_JSON_FILES:
        fpath = os.path.join(json_dir, fname)
        if not os.path.isfile(fpath):
            check(False, "", f"{fname} not found")
            continue
        try:
            with open(fpath, "r") as f:
                json.load(f)
            check(True, f"{fname} valid JSON", "")
        except json.JSONDecodeError as e:
            check(False, "", f"{fname} invalid JSON: {e}")

    # ── Summary ──────────────────────────────────────────────────────

    total = passed + failed
    if not quiet:
        print(f"\n{'='*50}")
        print(f"  {passed}/{total} checks passed", end="")
        if failed:
            print(f", {failed} FAILED")
        else:
            print(" — all OK")
        print(f"{'='*50}")

    return failed == 0


if __name__ == "__main__":
    ok = verify_all(quiet=False)
    sys.exit(0 if ok else 1)
