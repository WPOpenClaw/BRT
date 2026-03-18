#!/usr/bin/env python3
"""
ingest_and_rerun.py — Orchestrator: fetch data, identify affected scripts, rerun, compare.

Chains the full update cycle:
  1. update_constants.py --check → identify what changed
  2. Identify affected gap scripts from constant_dependencies.json
  3. run_pipeline.py --gap <affected> → rerun only affected scripts
  4. compare_results.py → diff old vs new results

Usage:
    python scripts/ingest_and_rerun.py                    # dry-run check
    python scripts/ingest_and_rerun.py --apply            # apply + rerun + compare
    python scripts/ingest_and_rerun.py --apply --tier light  # full tier instead of targeted
    python scripts/ingest_and_rerun.py --json             # JSON output for OpenClaw
"""

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"


def run_cmd(cmd: list[str], timeout: int = 600) -> tuple[int, str]:
    """Run a command and return (exit_code, stdout)."""
    try:
        result = subprocess.run(
            cmd,
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=timeout,
            env={**__import__("os").environ, "PYTHONPATH": str(ROOT)},
        )
        return result.returncode, result.stdout + result.stderr
    except subprocess.TimeoutExpired:
        return -1, "Command timed out"
    except FileNotFoundError:
        return -1, f"Command not found: {cmd[0]}"


def step_check_updates(apply: bool) -> tuple[list[dict], list[str]]:
    """Step 1: Check for constant updates."""
    code, output = run_cmd(
        [sys.executable, str(SCRIPTS / "update_constants.py"), "--json"],
        timeout=30,
    )
    if code != 0:
        print(f"  [WARN] update_constants.py exited with code {code}")
        print(output[-500:])
        return [], []

    try:
        data = json.loads(output)
        changes = data.get("changes", [])
        affected = data.get("affected_scripts", [])
        return changes, affected
    except json.JSONDecodeError:
        print("  [WARN] Could not parse update_constants.py output")
        return [], []


def step_save_baseline() -> None:
    """Step 2: Save current results as baseline before rerun."""
    code, output = run_cmd(
        [sys.executable, str(SCRIPTS / "compare_results.py"), "--save-baseline"],
        timeout=30,
    )
    if code != 0:
        print(f"  [WARN] Failed to save baseline: {output[-200:]}")


def step_apply_updates() -> None:
    """Step 2b: Apply constant updates."""
    code, output = run_cmd(
        [sys.executable, str(SCRIPTS / "update_constants.py"), "--apply"],
        timeout=30,
    )
    if code != 0:
        print(f"  [WARN] update_constants.py --apply exited with code {code}")
    else:
        print("  Constants updated.")


def step_rerun_scripts(affected: list[str], tier: str | None) -> str:
    """Step 3: Rerun affected gap scripts."""
    if tier:
        cmd = [sys.executable, str(SCRIPTS / "run_pipeline.py"), "--tier", tier]
    elif affected:
        cmd = [sys.executable, str(SCRIPTS / "run_pipeline.py"), "--gap"] + affected
    else:
        return "No scripts to rerun"

    print(f"  Running: {' '.join(cmd[-5:])}")
    code, output = run_cmd(cmd, timeout=3600)  # up to 1 hour
    if code != 0:
        return f"Pipeline exited with code {code}\n{output[-500:]}"
    return output[-500:]


def step_compare_results() -> dict:
    """Step 4: Compare results after rerun."""
    code, output = run_cmd(
        [sys.executable, str(SCRIPTS / "compare_results.py"), "--json"],
        timeout=60,
    )
    try:
        return json.loads(output)
    except json.JSONDecodeError:
        return {"error": "Could not parse comparison output", "raw": output[-500:]}


def main() -> None:
    parser = argparse.ArgumentParser(description="BRT ingest → rerun → compare orchestrator")
    parser.add_argument("--apply", action="store_true", help="Apply updates and rerun (default: dry-run)")
    parser.add_argument("--tier", choices=["light", "moderate", "heavy"], help="Override: run full tier instead of targeted scripts")
    parser.add_argument("--json", action="store_true", help="Output final report as JSON")
    args = parser.parse_args()

    print("=== BRT Ingest & Rerun Orchestrator ===")
    print(f"  Mode: {'APPLY' if args.apply else 'CHECK (dry-run)'}")
    print(f"  Time: {datetime.now(timezone.utc).isoformat()}")
    print()

    # Step 1: Check what changed
    print("Step 1: Checking for constant updates...")
    changes, affected = step_check_updates(apply=False)

    if not changes:
        print("  No changes detected from trusted sources.")
        if args.json:
            print(json.dumps({"status": "no_changes", "timestamp": datetime.now(timezone.utc).isoformat()}))
        return

    print(f"  Found {len(changes)} changed constant(s)")
    for c in changes:
        print(f"    {c['key']}: {c['old']} → {c['new']} ({c['delta_pct']}%)")

    if affected:
        print(f"  Affected scripts: {', '.join(affected)}")

    if not args.apply:
        print("\n  Dry-run complete. To apply and rerun:")
        print("    python scripts/ingest_and_rerun.py --apply")
        if args.json:
            print(json.dumps({
                "status": "check_only",
                "changes": changes,
                "affected_scripts": affected,
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }))
        return

    # Step 2: Save baseline and apply
    print("\nStep 2: Saving baseline and applying updates...")
    step_save_baseline()
    step_apply_updates()

    # Step 3: Rerun
    print(f"\nStep 3: Rerunning {'tier ' + args.tier if args.tier else str(len(affected)) + ' affected scripts'}...")
    pipeline_output = step_rerun_scripts(affected, args.tier)
    print(f"  Pipeline output (last 200 chars): {pipeline_output[-200:]}")

    # Step 4: Compare
    print("\nStep 4: Comparing results...")
    comparison = step_compare_results()

    # Summary
    print("\n=== Summary ===")
    print(f"  Constants changed: {len(changes)}")
    print(f"  Scripts rerun: {len(affected) if not args.tier else 'full ' + (args.tier or 'light')}")
    flagged = comparison.get("flagged", 0)
    critical = comparison.get("critical", 0)
    print(f"  Results flagged: {flagged}")
    print(f"  Critical shifts: {critical}")

    if args.json:
        report = {
            "status": "applied",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "constants_changed": changes,
            "affected_scripts": affected,
            "comparison": comparison,
        }
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
