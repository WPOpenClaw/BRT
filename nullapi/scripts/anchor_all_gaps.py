#!/usr/bin/env python3
"""
anchor_all_gaps.py — Solace-chain ALL gap scripts and their results.

Creates a master solace chain linking every gap script (source hash)
to its result JSON (output hash), forming a complete tamper-evident
record of the entire BRT derivation pipeline.

The chain structure:
  Block 1: gap1.py source hash + gap1 result hash
  Block 2: gap2.py source hash + gap2 result hash (PREV_HASH → Block 1)
  ...
  Block N: gapN.py source hash + gapN result hash (PREV_HASH → Block N-1)

Any tampering to any script or result breaks the chain from that point forward.

Usage:
    python scripts/anchor_all_gaps.py              # Build full chain
    python scripts/anchor_all_gaps.py --verify     # Verify existing chain
    python scripts/anchor_all_gaps.py --report     # Coverage report
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.solace import SolaceChain


ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "public" / "results"
CHAIN_OUTPUT = ROOT / "public" / "results" / "BRT_FULL_CHAIN.solace"


def find_gap_scripts():
    """Find all gap*.py scripts, sorted by gap number."""
    scripts = list(ROOT.glob("gap*.py"))

    def sort_key(p):
        m = re.match(r"gap(\d+)", p.stem)
        num = int(m.group(1)) if m else 999
        suffix = p.stem[m.end():] if m else p.stem
        return (num, suffix)

    return sorted(scripts, key=sort_key)


def find_result(script_path):
    """Find the result JSON for a gap script.

    Tries multiple naming conventions:
      gap51.py → gap51-pascal-periodic-d4.json or gap51_*.json
    """
    stem = script_path.stem  # e.g. "gap51_pascal_periodic_d4"

    # Direct match: stem.json
    direct = RESULTS_DIR / f"{stem}.json"
    if direct.exists():
        return direct

    # Hyphenated variant: stem with _ → -
    hyphen = RESULTS_DIR / f"{stem.replace('_', '-')}.json"
    if hyphen.exists():
        return hyphen

    # Prefix match: gap51*.json
    m = re.match(r"(gap\d+)", stem)
    if m:
        prefix = m.group(1)
        matches = sorted(RESULTS_DIR.glob(f"{prefix}*.json"))
        # Filter out anchor files
        matches = [f for f in matches if "anchor" not in f.name]
        if matches:
            return matches[0]

    return None


def hash_file(path):
    """SHA256 of file contents."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_test_summary(result_path):
    """Extract pass/fail counts from a result JSON."""
    try:
        with open(result_path) as f:
            data = json.load(f)

        # Handle different result formats
        if isinstance(data, dict):
            tests = data.get("tests", [])
            if isinstance(tests, list):
                passed = sum(1 for t in tests if t.get("status") == "PASS")
                failed = sum(1 for t in tests if t.get("status") == "FAIL")
                return passed, failed, len(tests)

            # Some results have summary fields
            total = data.get("total_tests", data.get("tests_total", 0))
            passed = data.get("tests_passed", data.get("passed", 0))
            failed = data.get("tests_failed", data.get("failed", 0))
            if total > 0:
                return passed, failed, total

        return 0, 0, 0
    except (json.JSONDecodeError, KeyError):
        return 0, 0, 0


def build_chain():
    """Build the full solace chain for all gap scripts."""
    scripts = find_gap_scripts()
    chain = SolaceChain(chain_prefix="BRT-FULL-PIPELINE")

    total_pass = 0
    total_fail = 0
    total_tests = 0
    anchored = 0
    missing_results = []

    for script in scripts:
        script_hash = hash_file(script)
        result = find_result(script)

        fields = {
            "EVENT": "GAP_SCRIPT_ANCHOR",
            "SCRIPT": script.name,
            "SCRIPT_HASH": script_hash,
            "SCRIPT_SIZE": str(script.stat().st_size),
            "STATUS": "ANCHORED",
        }

        if result:
            result_hash = hash_file(result)
            passed, failed, total = extract_test_summary(result)
            fields["RESULT_FILE"] = result.name
            fields["RESULT_HASH"] = result_hash
            fields["TESTS_PASSED"] = str(passed)
            fields["TESTS_FAILED"] = str(failed)
            fields["TESTS_TOTAL"] = str(total)
            total_pass += passed
            total_fail += failed
            total_tests += total
            anchored += 1
        else:
            fields["RESULT_FILE"] = "NONE"
            fields["NOTE"] = "No result JSON found (may be pre-test-era or utility)"
            missing_results.append(script.name)

        chain.add(script.name + ".anchor", fields)

    # Save chain
    chain.save(CHAIN_OUTPUT)

    # Print summary
    print("=" * 72)
    print("BRT Full Pipeline Solace Chain")
    print("=" * 72)
    print(f"  Scripts anchored:  {len(scripts)}")
    print(f"  With results:      {anchored}")
    print(f"  Missing results:   {len(missing_results)}")
    print(f"  Total tests:       {total_tests}")
    print(f"  Total passed:      {total_pass}")
    print(f"  Total failed:      {total_fail}")
    print(f"  Chain ID:          {chain.chain_id}")
    print(f"  Chain file:        {CHAIN_OUTPUT}")
    print()

    # Verify chain
    valid, errors = chain.verify_all()
    if valid:
        print("  Chain integrity:   VALID")
    else:
        print(f"  Chain integrity:   BROKEN ({len(errors)} errors)")
        for err in errors:
            print(f"    {err}")

    if missing_results:
        print(f"\n  Scripts without result JSON ({len(missing_results)}):")
        for name in missing_results:
            print(f"    {name}")

    print("=" * 72)
    return valid


def verify_chain():
    """Verify the existing chain against current files."""
    chain_json = CHAIN_OUTPUT.with_suffix(".json")
    if not chain_json.exists():
        print("No chain found. Run without --verify first.")
        return False

    chain = SolaceChain.load(chain_json)
    valid, errors = chain.verify_all()

    print(f"Chain: {chain.chain_id}")
    print(f"Blocks: {len(chain.blocks)}")

    # Also verify file hashes haven't drifted
    drift_count = 0
    for block in chain.blocks:
        script_name = block.fields.get("SCRIPT", "")
        script_hash = block.fields.get("SCRIPT_HASH", "")
        script_path = ROOT / script_name

        if script_path.exists():
            current = hash_file(script_path)
            if current != script_hash:
                print(f"  DRIFT: {script_name} has changed since anchoring")
                drift_count += 1

        result_name = block.fields.get("RESULT_FILE", "NONE")
        result_hash = block.fields.get("RESULT_HASH", "")
        if result_name != "NONE":
            result_path = RESULTS_DIR / result_name
            if result_path.exists():
                current = hash_file(result_path)
                if current != result_hash:
                    print(f"  DRIFT: {result_name} has changed since anchoring")
                    drift_count += 1

    if valid and drift_count == 0:
        print("VALID: Chain intact, no drift detected")
    elif valid:
        print(f"CHAIN VALID but {drift_count} file(s) have drifted since anchoring")
    else:
        print(f"BROKEN: {len(errors)} chain error(s), {drift_count} drift(s)")
        for err in errors:
            print(f"  {err}")

    return valid and drift_count == 0


def report():
    """Print coverage report."""
    scripts = find_gap_scripts()
    anchored_scripts = set()

    # Check for .anchor.solace files
    for s in scripts:
        anchor = ROOT / f"{s.stem}.anchor.solace"
        if anchor.exists():
            anchored_scripts.add(s.name)

    # Check results
    with_results = 0
    without_results = []
    total_tests = 0
    total_pass = 0

    for s in scripts:
        result = find_result(s)
        if result:
            with_results += 1
            passed, failed, total = extract_test_summary(result)
            total_tests += total
            total_pass += passed
        else:
            without_results.append(s.name)

    print("=" * 72)
    print("BRT Solace Chain Coverage Report")
    print("=" * 72)
    print(f"  Total gap scripts:       {len(scripts)}")
    print(f"  Individual anchors:      {len(anchored_scripts)}"
          f"  ({100*len(anchored_scripts)/len(scripts):.0f}%)")
    print(f"  With result JSON:        {with_results}"
          f"  ({100*with_results/len(scripts):.0f}%)")
    print(f"  Missing results:         {len(without_results)}")
    print(f"  Total tests in results:  {total_tests}")
    print(f"  Total passed:            {total_pass}")
    print()

    # Check for master chain
    if CHAIN_OUTPUT.with_suffix(".json").exists():
        chain = SolaceChain.load(CHAIN_OUTPUT.with_suffix(".json"))
        valid, errors = chain.verify_all()
        print(f"  Master chain:            {'VALID' if valid else 'BROKEN'}"
              f" ({len(chain.blocks)} blocks)")
    else:
        print("  Master chain:            NOT BUILT (run without --report)")

    if without_results:
        print(f"\n  Missing results ({len(without_results)}):")
        for name in without_results:
            print(f"    {name}")
    print("=" * 72)


def main():
    parser = argparse.ArgumentParser(
        description="Solace-chain all gap scripts and results"
    )
    parser.add_argument("--verify", action="store_true",
                        help="Verify existing chain")
    parser.add_argument("--report", action="store_true",
                        help="Print coverage report")
    args = parser.parse_args()

    if args.verify:
        valid = verify_chain()
        return 0 if valid else 1
    elif args.report:
        report()
        return 0
    else:
        valid = build_chain()
        return 0 if valid else 1


if __name__ == "__main__":
    sys.exit(main() or 0)
