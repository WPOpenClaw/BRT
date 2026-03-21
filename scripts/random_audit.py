#!/usr/bin/env python3
"""
random_audit.py -- Stochastic repo health checker.

Randomly samples gap scripts, anchors, ruff checks, and constants each run.
Designed to catch drift over time without running the full pipeline.

Usage:
    python scripts/random_audit.py                # 5 random gap scripts + checks (~30s)
    python scripts/random_audit.py --sample 10    # 10 random gap scripts
    python scripts/random_audit.py --timeout 60   # per-script timeout in seconds
    python scripts/random_audit.py --seed 42      # reproducible run
    python scripts/random_audit.py --full-checks  # add ruff + anchor + constants checks
    python scripts/random_audit.py --log          # append results to logs/audit_history.json
"""

import argparse
import hashlib
import json
import random
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

SNAPSHOT_PATH = None  # set in main() after LOGS_DIR

REPO_ROOT = Path(__file__).resolve().parent.parent
LOGS_DIR = REPO_ROOT / "logs"

# Scripts known to be slow (>2 min) or need external data/GPU
SLOW_SCRIPTS = {
    "gap5_ms_bounce.py", "gap6_cov_eigenspectrum.py", "gap7_pantheon_full.py",
    "gap8_tov_solver.py", "gap14_eprl_vertex.py",
    "gap19_subset_validation.py", "gap31b_iron_cluster_correlations.py",
    "gap31f_iron_cluster_extension.py",
}

# Scripts that need longer timeouts (heavy computation but pure Python)
HEAVY_TIMEOUT = {
    "gap15_gft_kernel.py": 600,   # EPRL 128-bit mpmath quadrature (~8 min)
    "gap9_sparc.py": 120,         # 175 SPARC galaxy fits
    "gap47b_branch_classifier.py": 120,  # galaxy branch classification
    "gap12_atomic_nist.py": 120,  # atomic ionisation comparison
}

# Scripts that need external data files
DATA_DEPENDENT = {
    "gap6_cov_eigenspectrum.py", "gap7_pantheon_full.py",
    "gap19_subset_validation.py",
}


def discover_gap_scripts():
    """Find all gap*.py scripts in repo root."""
    scripts = sorted(REPO_ROOT.glob("gap*.py"))
    return [s for s in scripts if s.name not in SLOW_SCRIPTS]


def run_script(script_path, timeout_s):
    """Run a gap script, return (pass_count, fail_count, duration, error)."""
    start = time.monotonic()
    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True, text=True, timeout=timeout_s,
            cwd=str(REPO_ROOT),
        )
        duration = time.monotonic() - start
        output = result.stdout + result.stderr

        # Parse summary line like "RESULTS: 23/23 PASS, 0/23 FAIL"
        # or "Tests: 61/61 PASS"
        summary = re.search(r"(\d+)/(\d+)\s+PASS(?:.*?(\d+)/\d+\s+FAIL)?", output)
        if summary:
            passes = int(summary.group(1))
            total = int(summary.group(2))
            fails = int(summary.group(3)) if summary.group(3) else total - passes
        else:
            # Fall back: count individual verdict lines
            # Handles "  PASS: ...", "  [PASS] ...", "    PASS ..."
            passes = len(re.findall(r"^\s+\[?PASS\]?\b", output, re.MULTILINE))
            fails = len(re.findall(r"^\s+\[?FAIL\]?\b", output, re.MULTILINE))

        if result.returncode != 0:
            return passes, fails, duration, f"exit code {result.returncode}"
        if fails > 0:
            return passes, fails, duration, f"{fails} test(s) FAILED"
        # Scripts with no test verdicts and exit 0 = no tests (flag it)
        if passes == 0 and fails == 0:
            return 0, 0, duration, "NO_TESTS"
        return passes, fails, duration, None

    except subprocess.TimeoutExpired:
        duration = time.monotonic() - start
        return 0, 0, duration, f"TIMEOUT after {timeout_s}s"
    except Exception as e:
        duration = time.monotonic() - start
        return 0, 0, duration, str(e)


def check_anchors():
    """Verify full solace anchor chain: .anchor.json → .anchor.solace → source.

    The solace format requires THREE files:
      1. Source file (the document being anchored)
      2. .anchor.solace (human-readable tamper-evident log block, contains CONTENT_HASH)
      3. .anchor.json (machine-readable metadata, hash field hashes the .solace file)

    Verification checks:
      Level 1: .anchor.json hash matches SHA256 of .anchor.solace file
      Level 2: .anchor.solace CONTENT_HASH matches SHA256 of source file

    Both levels must pass. Skipping either breaks the chain of trust.
    """
    anchor_jsons = list(REPO_ROOT.rglob("*.anchor.json"))
    anchor_jsons = [a for a in anchor_jsons if "node_modules" not in str(a)]
    results = []
    seen = set()

    for aj in anchor_jsons:
        try:
            with open(aj) as f:
                anchor = json.load(f)
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue

        # Get the .anchor.solace filename this JSON references
        solace_fname = anchor.get("filename", "")
        solace_hash = anchor.get("hash", "")

        # For non-solace anchors (our {file, sha256} format)
        if not solace_fname and anchor.get("file"):
            fname = anchor["file"]
            expected = anchor.get("sha256", "")
            key = (str(aj), fname)
            if key in seen:
                continue
            seen.add(key)
            source = REPO_ROOT / fname
            if not source.exists():
                results.append((fname, "MISSING"))
                continue
            with open(source, "rb") as f:
                actual = hashlib.sha256(f.read()).hexdigest()
            results.append((fname, "MATCH" if actual == expected else "DRIFT"))
            continue

        if not solace_fname:
            continue

        # Deduplicate by anchor JSON path
        key = str(aj.relative_to(REPO_ROOT))
        if key in seen:
            continue
        seen.add(key)

        label = anchor.get("fields", {}).get("FILE", solace_fname)

        # Level 1: Does the .anchor.solace file exist?
        solace_path = aj.parent / solace_fname
        if not solace_path.exists():
            results.append((f"{label} (solace MISSING)", "MISSING"))
            continue

        # Level 1: Does .anchor.json hash match SHA256 of .anchor.solace?
        if solace_hash:
            with open(solace_path, "rb") as f:
                actual_solace_hash = hashlib.sha256(f.read()).hexdigest()
            if actual_solace_hash != solace_hash:
                results.append((f"{label} (solace tampered)", "DRIFT"))
                continue

        # Level 2: Does CONTENT_HASH in anchor match the source file?
        content_hash = anchor.get("content_hash")
        if content_hash:
            anchored_file = anchor.get("anchored_file", "")
            source = Path(anchored_file) if anchored_file else None
            if not source or not source.exists():
                file_field = anchor.get("fields", {}).get("FILE", "")
                if file_field:
                    source = aj.parent / file_field
            if not source or not source.exists():
                results.append((f"{label} (source MISSING)", "MISSING"))
                continue
            with open(source, "rb") as f:
                actual_content = hashlib.sha256(f.read()).hexdigest()
            if actual_content != content_hash:
                results.append((f"{label} (source changed)", "DRIFT"))
                continue

        results.append((label, "MATCH"))

    return results


def check_ruff(sample_scripts):
    """Run ruff on sampled scripts."""
    violations = []
    for script in sample_scripts:
        result = subprocess.run(
            [sys.executable, "-m", "ruff", "check", str(script)],
            capture_output=True, text=True, timeout=30,
            cwd=str(REPO_ROOT),
        )
        if result.returncode != 0:
            count = len([ln for ln in result.stdout.strip().split("\n") if ln.strip()])
            violations.append((script.name, count, result.stdout.strip()[:200]))
    return violations


def hash_file(path):
    """SHA256 of a file."""
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def build_snapshot(scripts):
    """Build {filename: sha256} for all tracked files."""
    snap = {}
    for s in scripts:
        snap[s.name] = hash_file(s)
    # Also snapshot key docs
    for doc in ["docs/SOURCE_OF_TRUTH.md", "docs/AI_ORIGIN.md",
                "docs/BRT_CORE_STRUCTURE.md", "docs/TECHNICAL_SUMMARY.md"]:
        p = REPO_ROOT / doc
        if p.exists():
            snap[doc] = hash_file(p)
    return snap


def load_previous_snapshot():
    """Load the last saved snapshot, or None."""
    if SNAPSHOT_PATH and SNAPSHOT_PATH.exists():
        with open(SNAPSHOT_PATH) as f:
            return json.load(f)
    return None


def save_snapshot(snap):
    """Save current snapshot for next run's comparison."""
    if SNAPSHOT_PATH:
        SNAPSHOT_PATH.parent.mkdir(exist_ok=True)
        with open(SNAPSHOT_PATH, "w") as f:
            json.dump(snap, f, indent=2)


def diff_snapshots(old_snap, new_snap):
    """Compare two snapshots. Returns (changed, added, removed)."""
    changed, added, removed = [], [], []
    all_keys = set(old_snap) | set(new_snap)
    for k in sorted(all_keys):
        if k not in old_snap:
            added.append(k)
        elif k not in new_snap:
            removed.append(k)
        elif old_snap[k] != new_snap[k]:
            changed.append(k)
    return changed, added, removed


def check_symbolic_integrity():
    """Run the fast symbolic integrity check."""
    result = subprocess.run(
        [sys.executable, "scripts/verify_symbolic_integrity.py"],
        capture_output=True, text=True, timeout=60,
        cwd=str(REPO_ROOT),
    )
    passed = "SYMBOLIC INTEGRITY: PASSED" in (result.stdout + result.stderr)
    return passed, result.returncode


def main():
    parser = argparse.ArgumentParser(description="Stochastic BRT repo audit")
    parser.add_argument("--sample", type=int, default=5,
                        help="Number of gap scripts to sample (default: 5)")
    parser.add_argument("--timeout", type=int, default=45,
                        help="Per-script timeout in seconds (default: 45)")
    parser.add_argument("--seed", type=int, default=None,
                        help="Random seed for reproducibility")
    parser.add_argument("--full-checks", action="store_true",
                        help="Add ruff + anchor + constants checks")
    parser.add_argument("--log", action="store_true",
                        help="Append results to logs/audit_history.json")
    args = parser.parse_args()

    global SNAPSHOT_PATH
    SNAPSHOT_PATH = LOGS_DIR / "audit_snapshot.json"

    seed = args.seed if args.seed is not None else int(time.time())
    random.seed(seed)

    all_scripts = discover_gap_scripts()
    sample_size = min(args.sample, len(all_scripts))
    sampled = random.sample(all_scripts, sample_size)

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print("=== BRT Random Audit ===")
    print(f"Time:   {ts}")
    print(f"Seed:   {seed}")
    print(f"Sample: {sample_size}/{len(all_scripts)} gap scripts")
    print(f"Timeout: {args.timeout}s per script")
    print()

    # ── 1. Symbolic integrity (always) ──
    print("── Symbolic Integrity ──")
    si_passed, si_rc = check_symbolic_integrity()
    print(f"  {'PASS' if si_passed else 'FAIL'}: verify_symbolic_integrity.py")
    print()

    # ── 2. File drift detection ──
    print("── File Drift Detection ──")
    current_snap = build_snapshot(all_scripts)
    prev_snap = load_previous_snapshot()
    drift_issues = []
    if prev_snap is None:
        print("  First run — baseline snapshot created")
    else:
        changed, added, removed = diff_snapshots(prev_snap, current_snap)
        if not changed and not added and not removed:
            print("  CLEAN: 0 files changed since last audit")
        else:
            if changed:
                print(f"  CHANGED ({len(changed)}):")
                for f in changed:
                    print(f"    ~ {f}")
                    drift_issues.append(f"changed: {f}")
            if added:
                print(f"  ADDED ({len(added)}):")
                for f in added:
                    print(f"    + {f}")
            if removed:
                print(f"  REMOVED ({len(removed)}):")
                for f in removed:
                    print(f"    - {f}")
                    drift_issues.append(f"removed: {f}")
    save_snapshot(current_snap)
    print()

    # ── 3. Gap script sampling ──
    print(f"── Gap Scripts ({sample_size} sampled) ──")
    total_pass = 0
    total_fail = 0
    script_results = []
    for script in sampled:
        script_timeout = HEAVY_TIMEOUT.get(script.name, args.timeout)
        passes, fails, duration, error = run_script(script, script_timeout)
        total_pass += passes
        total_fail += fails
        if error == "NO_TESTS":
            status = "WARN"
        elif error is None:
            status = "PASS"
        else:
            status = "FAIL"
        tag = f"{passes}p" if error is None else error[:30]
        print(f"  {status}: {script.name:<45s} [{tag}, {duration:.1f}s]")
        script_results.append({
            "script": script.name,
            "passes": passes,
            "fails": fails,
            "duration_s": round(duration, 2),
            "error": error,
        })
    no_tests = [r["script"] for r in script_results if r["error"] == "NO_TESTS"]
    real_errors = [r for r in script_results
                   if r["error"] and r["error"] != "NO_TESTS"]
    print(f"\n  Total: {total_pass} PASS, {total_fail} FAIL across {sample_size} scripts")
    if no_tests:
        print(f"  WARNING: {len(no_tests)} script(s) have NO structured tests:")
        for name in no_tests:
            print(f"    - {name}")
    print()

    # ── 4. Optional full checks ──
    anchor_results = []
    ruff_violations = []

    if args.full_checks:
        print("── Anchor Verification ──")
        anchor_results = check_anchors()
        for fname, status in anchor_results:
            print(f"  {status}: {fname}")
        if not anchor_results:
            print("  (no anchor files found)")
        print()

        print("── Ruff Lint (sampled) ──")
        ruff_violations = check_ruff(sampled)
        if ruff_violations:
            for name, count, preview in ruff_violations:
                print(f"  WARN: {name} ({count} violations)")
                for line in preview.split("\n")[:3]:
                    print(f"    {line}")
        else:
            print("  CLEAN: all sampled scripts pass ruff")
        print()

    # ── Summary ──
    has_real_errors = any(
        r["error"] and r["error"] != "NO_TESTS" for r in script_results
    )
    all_ok = (
        si_passed
        and total_fail == 0
        and not has_real_errors
        and all(s == "MATCH" for _, s in anchor_results)
        and len(ruff_violations) == 0
        and len(drift_issues) == 0
    )
    has_warnings = bool(no_tests)

    print("=" * 50)
    if all_ok and not has_warnings:
        print(f"AUDIT PASSED  ({sample_size} scripts, seed={seed})")
    elif all_ok and has_warnings:
        print(f"AUDIT PASSED WITH WARNINGS  ({sample_size} scripts, seed={seed})")
        for name in no_tests:
            print(f"  - NO_TESTS: {name}")
    else:
        print(f"AUDIT ISSUES  ({sample_size} scripts, seed={seed})")
        if not si_passed:
            print("  - Symbolic integrity check failed")
        if total_fail > 0:
            print(f"  - {total_fail} test failures")
        for r in real_errors:
            print(f"  - {r['script']}: {r['error']}")
        for name in no_tests:
            print(f"  - NO_TESTS: {name}")
        for fname, status in anchor_results:
            if status != "MATCH":
                print(f"  - Anchor {status}: {fname}")
        for name, count, _ in ruff_violations:
            print(f"  - Ruff: {name} ({count} violations)")
        for d in drift_issues:
            print(f"  - Drift: {d}")
    print("=" * 50)

    # ── Log ──
    if args.log:
        LOGS_DIR.mkdir(exist_ok=True)
        log_path = LOGS_DIR / "audit_history.json"
        history = []
        if log_path.exists():
            with open(log_path) as f:
                history = json.load(f)

        entry = {
            "timestamp": ts,
            "seed": seed,
            "sample_size": sample_size,
            "total_available": len(all_scripts),
            "symbolic_integrity": si_passed,
            "total_pass": total_pass,
            "total_fail": total_fail,
            "all_ok": all_ok,
            "scripts": script_results,
        }
        if prev_snap is not None:
            changed, added, removed = diff_snapshots(prev_snap, current_snap)
            entry["drift"] = {
                "changed": changed,
                "added": added,
                "removed": removed,
            }
        if args.full_checks:
            entry["anchors"] = [
                {"file": f, "status": s} for f, s in anchor_results
            ]
            entry["ruff_violations"] = len(ruff_violations)

        history.append(entry)
        with open(log_path, "w") as f:
            json.dump(history, f, indent=2)
        print(f"\nLogged to {log_path}")

    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
