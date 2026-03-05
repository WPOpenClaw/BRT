#!/usr/bin/env python3
"""
check_constants.py — Verify that key constants in gap scripts match scripts/constants.py.

Gap scripts are intentionally self-contained (no cross-imports), so this script
checks that their hardcoded values stay consistent with the canonical source.

Usage:
    python scripts/check_constants.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Canonical values from scripts/constants.py (subset most commonly duplicated)
CANONICAL = {
    "rho_c": (2.11e96, 1e93),       # LQC critical density, tolerance
    "gamma": (0.2375, 1e-3),         # Immirzi parameter (truncated form)
    "H0": (67.4, 0.5),              # Hubble constant (some scripts use 67.36)
    "alpha": (0.03, 1e-6),           # BRT fiducial alpha
    "beta": (0.5, 1e-6),             # BRT fiducial beta
}

# Patterns to find these constants in Python files
PATTERNS = {
    "rho_c": re.compile(r'rho_c\s*=\s*([\d.]+[eE][+\-]?\d+)'),  # scientific notation only
    "gamma": re.compile(r'gamma\s*=\s*(0\.2375\w*)'),
    "H0": re.compile(r'H0\s*=\s*([\d.]+)'),
    "alpha": re.compile(r'alpha\s*=\s*(0\.0[23]\d*)'),
    "beta": re.compile(r'beta\s*=\s*(0\.[05]\d*)'),
}

def check_file(path: Path) -> list[str]:
    """Check a single file for constant mismatches. Returns list of warnings."""
    warnings = []
    text = path.read_text()

    for name, pattern in PATTERNS.items():
        canonical_val, tolerance = CANONICAL[name]
        for match in pattern.finditer(text):
            try:
                found_val = float(match.group(1))
            except ValueError:
                continue

            diff = abs(found_val - canonical_val)
            if name in ("gamma",):
                # gamma can be 0.2375 (truncated) or 0.2375329572 (full)
                if abs(found_val - 0.2375) < 1e-6 or abs(found_val - 0.2375329572) < 1e-10:
                    continue
            if diff > tolerance:
                # H0 can legitimately be 67.36 (Planck) or 67.4 (rounded)
                if name == "H0" and abs(found_val - 67.36) < 0.01:
                    continue
                warnings.append(
                    f"  {path.name}: {name} = {found_val} "
                    f"(canonical: {canonical_val}, diff: {diff:.2e})"
                )

    return warnings


def main():
    gap_files = sorted(ROOT.glob("gap*.py"))
    all_warnings: list[str] = []

    print(f"Checking {len(gap_files)} gap scripts against canonical constants...")
    print()

    for f in gap_files:
        warnings = check_file(f)
        all_warnings.extend(warnings)

    if all_warnings:
        print(f"Found {len(all_warnings)} potential mismatches:")
        for w in all_warnings:
            print(w)
        print()
        print("Review these values against docs/SOURCE_OF_TRUTH.md")
        sys.exit(1)
    else:
        print("All gap script constants are consistent with canonical values.")
        sys.exit(0)


if __name__ == "__main__":
    main()
