#!/usr/bin/env python3
"""
build_master_chain.py — Assemble a master solace chain from verification outputs.

Combines hardware fingerprint, symbolic integrity, pipeline results,
and science verification into a single tamper-evident SHA256 chain.

Usage:
    python scripts/build_master_chain.py \
        --hardware public/results/hardware_fingerprint.json \
        --pipeline logs/latest/summary.json \
        --science public/results/BRT_SCIENCE_VERIFICATION_RESULTS.json \
        --symbolic logs/latest/symbolic_integrity.log

Output:
    public/results/BRT_HARDWARE_VERIFICATION.solace  (human-readable)
    public/results/BRT_HARDWARE_VERIFICATION.json    (machine-readable)
"""

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.solace import SolaceChain


ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "public" / "results"
CHAIN_OUTPUT = RESULTS_DIR / "BRT_HARDWARE_VERIFICATION"


def load_json(path):
    """Load a JSON file, return {} on failure."""
    p = Path(path)
    if not p.exists():
        print(f"  [WARN] {p} not found, skipping")
        return {}
    try:
        return json.loads(p.read_text())
    except json.JSONDecodeError:
        print(f"  [WARN] {p} invalid JSON, skipping")
        return {}


def parse_symbolic_log(path):
    """Parse verify_symbolic_integrity.py output for pass/fail counts."""
    p = Path(path)
    if not p.exists():
        return {"status": "NOT_RUN", "pass": 0, "fail": 0}
    text = p.read_text()
    n_pass = text.count("[PASS]")
    n_fail = text.count("[FAIL]")
    status = "PASSED" if "SYMBOLIC INTEGRITY: PASSED" in text else "FAILED"
    return {"status": status, "pass": n_pass, "fail": n_fail}


def get_git_hash():
    """Get current git HEAD hash."""
    try:
        r = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=10, cwd=str(ROOT),
        )
        return r.stdout.strip() if r.returncode == 0 else "unknown"
    except Exception:
        return "unknown"


def build_chain(hw_path, pipeline_path, science_path, symbolic_path):
    """Build the master verification chain from individual outputs."""
    chain = SolaceChain(chain_prefix="BRT-HARDWARE-VERIFY")

    # ── Block 1: HARDWARE_ANCHOR ──
    hw = load_json(hw_path) if hw_path else {}
    chain.add("hardware_anchor.solace", {
        "EVENT": "HARDWARE_ANCHOR",
        "CPU": hw.get("cpu", "unknown"),
        "GPU": hw.get("gpu", "none"),
        "RAM": hw.get("ram", "unknown"),
        "OS": hw.get("os", "unknown"),
        "KERNEL": hw.get("kernel", "unknown"),
        "HOSTNAME": hw.get("hostname", "unknown"),
        "PYTHON": hw.get("python", "unknown"),
        "NUMPY": hw.get("numpy", "unknown"),
        "STATUS": "ANCHORED",
    })

    # ── Block 2: SYMBOLIC_INTEGRITY ──
    sym = parse_symbolic_log(symbolic_path) if symbolic_path else {
        "status": "NOT_RUN", "pass": 0, "fail": 0,
    }
    sot_path = ROOT / "docs" / "SOURCE_OF_TRUTH.md"
    sot_hash = "none"
    if sot_path.exists():
        sot_hash = hashlib.sha256(sot_path.read_bytes()).hexdigest()[:16]
    chain.add("symbolic_integrity.solace", {
        "EVENT": "SYMBOLIC_INTEGRITY",
        "STATUS": sym["status"],
        "PASS_COUNT": str(sym["pass"]),
        "FAIL_COUNT": str(sym["fail"]),
        "SOT_HASH": sot_hash,
    })

    # ── Block 3: PIPELINE_SUMMARY ──
    pipe = load_json(pipeline_path) if pipeline_path else {}
    tier = pipe.get("tier", "unknown")
    elapsed = pipe.get("total_elapsed_seconds", pipe.get("elapsed_seconds", 0))
    # Pipeline summary has a 'results' array with per-script entries
    results = pipe.get("results", [])
    if results:
        total = len(results)
        passed = sum(1 for r in results if r.get("status") == "PASS")
        failed = sum(1 for r in results if r.get("status") == "FAIL")
        skipped = sum(1 for r in results if r.get("status") == "SKIP")
    else:
        total = pipe.get("total", 0)
        passed = pipe.get("passed", 0)
        failed = pipe.get("failed", 0)
        skipped = pipe.get("skipped", 0)
    chain.add("pipeline_summary.solace", {
        "EVENT": "PIPELINE_SUMMARY",
        "TIER": str(tier),
        "TOTAL": str(total),
        "PASSED": str(passed),
        "FAILED": str(failed),
        "SKIPPED": str(skipped),
        "ELAPSED_SECONDS": str(elapsed),
        "STATUS": "FULL_PASS" if failed == 0 and total > 0 else "PARTIAL",
    })

    # ── Block 4: SCIENCE_VERIFICATION ──
    sci = load_json(science_path) if science_path else {}
    claims_total = sci.get("claims_total", 0)
    claims_pass = sci.get("claims_passed", 0)
    claims_fail = sci.get("claims_failed", 0)
    chain.add("science_verification.solace", {
        "EVENT": "SCIENCE_VERIFICATION",
        "TOTAL_CLAIMS": str(claims_total),
        "CLAIMS_PASS": str(claims_pass),
        "CLAIMS_FAIL": str(claims_fail),
        "STATUS": "ALL_CONFIRMED" if claims_fail == 0 and claims_total > 0 else "INCOMPLETE",
    })

    # ── Block 5: CHAIN_SEAL ──
    all_hashes = "".join(b.hash for b in chain.blocks)
    master_hash = hashlib.sha256(all_hashes.encode()).hexdigest()
    git_hash = get_git_hash()

    all_pass = (
        sym.get("status") == "PASSED"
        and failed == 0
        and total > 0
        and claims_fail == 0
        and claims_total > 0
    )

    chain.add("chain_seal.solace", {
        "EVENT": "CHAIN_SEAL",
        "MASTER_HASH": master_hash,
        "GIT_COMMIT": git_hash,
        "VERIFICATION_COMPLETE": datetime.now(timezone.utc).isoformat(),
        "STATUS": "FULL_PASS" if all_pass else "PARTIAL",
        "NOTE": "Hardware anchor verification chain — tamper-evident record",
    })

    return chain


def main():
    parser = argparse.ArgumentParser(
        description="Build master hardware verification solace chain",
    )
    parser.add_argument("--hardware", default=None, help="hardware_fingerprint.json")
    parser.add_argument("--pipeline", default=None, help="Pipeline summary JSON")
    parser.add_argument("--science", default=None, help="Science verification JSON")
    parser.add_argument("--symbolic", default=None, help="Symbolic integrity log")
    args = parser.parse_args()

    print("Building master hardware verification chain...")
    chain = build_chain(args.hardware, args.pipeline, args.science, args.symbolic)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    solace_path, json_path = chain.save(CHAIN_OUTPUT.with_suffix(".solace"))

    valid, errors = chain.verify_all()
    print(f"  Blocks: {len(chain.blocks)}")
    print(f"  Chain integrity: {'VALID' if valid else 'BROKEN'}")
    if errors:
        for e in errors:
            print(f"  ERROR: {e}")
    print(f"  Output: {solace_path}")
    print(f"  JSON:   {json_path}")

    # Print seal status
    seal = chain.blocks[-1]
    print(f"  Status: {seal.fields.get('STATUS', 'unknown')}")
    print(f"  Master hash: {seal.fields.get('MASTER_HASH', 'unknown')[:32]}...")

    return 0 if valid else 1


if __name__ == "__main__":
    sys.exit(main())

