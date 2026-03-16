#!/usr/bin/env python3
"""
compare_results.py — Compare BRT pipeline results before/after data updates.

Loads a baseline snapshot and current results, computes relative changes,
flags shifts beyond threshold.

Usage:
    python scripts/compare_results.py                   # compare current vs baseline
    python scripts/compare_results.py --save-baseline   # save current as new baseline
    python scripts/compare_results.py --json            # output as JSON
    python scripts/compare_results.py --threshold 1.0   # flag changes > 1%

Exit codes:
    0 = all within tolerance
    1 = some flagged (yellow/red)
    2 = critical shift (red)
"""

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "public" / "results"
BASELINE_DIR = ROOT / "logs" / "baseline_results"
LOG_DIR = ROOT / "logs"
REPORT_FILE = LOG_DIR / "comparison_report.json"

# Numeric keys to track in result files
TRACKABLE_TYPES = (int, float)


# ═══════════════════════════════════════════════════════════════════════
# Snapshot management
# ═══════════════════════════════════════════════════════════════════════

def load_results(directory: Path) -> dict[str, dict]:
    """Load all JSON result files from a directory."""
    results = {}
    if not directory.exists():
        return results
    for f in sorted(directory.glob("*.json")):
        try:
            data = json.loads(f.read_text())
            results[f.stem] = data
        except (json.JSONDecodeError, OSError):
            continue
    return results


def save_baseline() -> int:
    """Copy current results as baseline snapshot."""
    BASELINE_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for f in sorted(RESULTS_DIR.glob("*.json")):
        dest = BASELINE_DIR / f.name
        dest.write_text(f.read_text())
        count += 1
    # Save metadata
    meta = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "file_count": count,
    }
    (BASELINE_DIR / "_baseline_meta.json").write_text(json.dumps(meta, indent=2) + "\n")
    return count


# ═══════════════════════════════════════════════════════════════════════
# Comparison engine
# ═══════════════════════════════════════════════════════════════════════

def extract_numerics(data: dict | list, prefix: str = "") -> dict[str, float]:
    """Recursively extract numeric values from a JSON structure."""
    result = {}
    if isinstance(data, dict):
        for k, v in data.items():
            path = f"{prefix}.{k}" if prefix else k
            if isinstance(v, TRACKABLE_TYPES) and not isinstance(v, bool):
                result[path] = float(v)
            elif isinstance(v, (dict, list)):
                result.update(extract_numerics(v, path))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            path = f"{prefix}[{i}]"
            if isinstance(v, TRACKABLE_TYPES) and not isinstance(v, bool):
                result[path] = float(v)
            elif isinstance(v, (dict, list)):
                result.update(extract_numerics(v, path))
    return result


def compare_result_pair(
    name: str,
    baseline: dict,
    current: dict,
    threshold: float,
) -> list[dict]:
    """Compare two result JSONs, return list of changes above threshold."""
    old_nums = extract_numerics(baseline)
    new_nums = extract_numerics(current)

    changes = []
    for key in sorted(set(old_nums) & set(new_nums)):
        old_val = old_nums[key]
        new_val = new_nums[key]
        if old_val == new_val:
            continue
        if old_val == 0:
            delta_pct = float("inf") if new_val != 0 else 0.0
        else:
            delta_pct = abs(new_val - old_val) / abs(old_val) * 100.0
        if delta_pct >= threshold * 0.01:  # include even tiny changes
            severity = (
                "green" if delta_pct < 0.01
                else "yellow" if delta_pct < threshold
                else "red"
            )
            changes.append({
                "script": name,
                "metric": key,
                "old": old_val,
                "new": new_val,
                "delta_pct": round(delta_pct, 6),
                "severity": severity,
            })
    return changes


def compare_all(
    baseline: dict[str, dict],
    current: dict[str, dict],
    threshold: float,
) -> list[dict]:
    """Compare all matching result files."""
    all_changes = []
    common = sorted(set(baseline) & set(current))
    for name in common:
        changes = compare_result_pair(name, baseline[name], current[name], threshold)
        all_changes.extend(changes)
    return all_changes


# ═══════════════════════════════════════════════════════════════════════
# Reporting
# ═══════════════════════════════════════════════════════════════════════

def print_report(changes: list[dict], threshold: float) -> None:
    """Print human-readable comparison report."""
    if not changes:
        print("\n  No changes detected between baseline and current results.")
        return

    flagged = [c for c in changes if c["delta_pct"] >= threshold]
    critical = [c for c in changes if c["severity"] == "red"]

    print(f"\n  Total changes: {len(changes)}")
    print(f"  Flagged (>{threshold}%): {len(flagged)}")
    print(f"  Critical: {len(critical)}")

    if flagged:
        print(f"\n  {'Script':<30} {'Metric':<30} {'Old':<14} {'New':<14} {'Delta %':<10}")
        print("  " + "-" * 100)
        for c in sorted(flagged, key=lambda x: -x["delta_pct"])[:50]:
            print(
                f"  {c['script']:<30} {c['metric']:<30} "
                f"{c['old']:<14.6g} {c['new']:<14.6g} {c['delta_pct']:<10.4f}"
            )


def save_report(changes: list[dict], threshold: float) -> None:
    """Save comparison report as JSON."""
    LOG_DIR.mkdir(exist_ok=True)
    report = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "threshold_pct": threshold,
        "total_changes": len(changes),
        "flagged": len([c for c in changes if c["delta_pct"] >= threshold]),
        "critical": len([c for c in changes if c["severity"] == "red"]),
        "results_shifted": changes,
    }
    REPORT_FILE.write_text(json.dumps(report, indent=2) + "\n")


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main() -> None:
    parser = argparse.ArgumentParser(description="Compare BRT results before/after data updates")
    parser.add_argument("--save-baseline", action="store_true", help="Save current results as baseline")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--threshold", type=float, default=1.0, help="Flag changes above this %% (default: 1.0)")
    args = parser.parse_args()

    if args.save_baseline:
        count = save_baseline()
        print(f"  Saved {count} result files as baseline to {BASELINE_DIR.relative_to(ROOT)}")
        return

    print("=== BRT Results Comparison ===")

    # Load baseline
    baseline = load_results(BASELINE_DIR)
    if not baseline:
        print("  No baseline found. Run with --save-baseline first.")
        print("  Usage: python scripts/compare_results.py --save-baseline")
        sys.exit(0)

    # Load current
    current = load_results(RESULTS_DIR)
    print(f"  Baseline: {len(baseline)} files")
    print(f"  Current:  {len(current)} files")

    # Compare
    changes = compare_all(baseline, current, args.threshold)

    if args.json:
        save_report(changes, args.threshold)
        report = json.loads(REPORT_FILE.read_text())
        print(json.dumps(report, indent=2))
    else:
        print_report(changes, args.threshold)
        save_report(changes, args.threshold)

    # Exit code
    critical = [c for c in changes if c["severity"] == "red"]
    flagged = [c for c in changes if c["delta_pct"] >= args.threshold]
    if critical:
        sys.exit(2)
    elif flagged:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()
