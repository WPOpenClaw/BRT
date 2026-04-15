#!/usr/bin/env python3
"""four_gate.py — BI four-gate runtime wrapper.

Runs the four gates in sequence. On any failure, prints a structured
gap-report and exits non-zero. On all pass, prints a receipt (SHA256 of
the concatenated gate outputs) and exits 0.

Gate order (fixed):
  1. Geometry     — orchestrator.py            (d²=2^d at d=4 still holds)
  2. Reality      — verify.py                  (claims match anchored data)
  3. Language     — verify_no_hedging.py       (no hedging on derived)
  4. Consistency  — verify_no_contradictions.py (no cross-reference drift)

Each gate exits 0 on pass, non-zero on fail. This wrapper short-circuits.

Usage:
    python .claude/skills/bi-physics/scripts/four_gate.py
    python .claude/skills/bi-physics/scripts/four_gate.py --verbose
"""

from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

GATES = [
    ("1", "GEOMETRY",    HERE / "orchestrator.py"),
    ("2", "REALITY",     HERE / "verify.py"),
    ("3", "LANGUAGE",    HERE / "verify_no_hedging.py"),
    ("4", "CONSISTENCY", HERE / "verify_no_contradictions.py"),
]


def run_gate(num: str, name: str, script: Path, verbose: bool) -> tuple[bool, str]:
    """Run one gate. Return (passed, captured_output)."""
    if not script.exists():
        return False, f"[GATE {num} — {name}] FAIL: script missing at {script}\n"
    try:
        result = subprocess.run(
            [sys.executable, str(script)],
            capture_output=True,
            text=True,
            timeout=300,
        )
    except subprocess.TimeoutExpired:
        return False, f"[GATE {num} — {name}] FAIL: timeout after 300s\n"
    output = result.stdout + result.stderr
    if verbose:
        print(output)
    return result.returncode == 0, output


def main() -> int:
    verbose = "--verbose" in sys.argv or "-v" in sys.argv
    receipts: list[str] = []
    for num, name, script in GATES:
        passed, output = run_gate(num, name, script, verbose)
        status = "PASS" if passed else "FAIL"
        print(f"[GATE {num} — {name}] {status}")
        receipts.append(output)
        if not passed:
            print()
            print("=" * 64)
            print(f"ABORT — Gate {num} ({name}) failed. No answer produced.")
            print("=" * 64)
            if not verbose:
                print()
                print("Re-run with --verbose to see the gate's output.")
            return int(num)
    combined = "\n".join(receipts).encode("utf-8")
    receipt = hashlib.sha256(combined).hexdigest()
    print()
    print("=" * 64)
    print(f"[RECEIPT] sha256: {receipt}")
    print("All four gates passed. Answer may be produced.")
    print("=" * 64)
    return 0


if __name__ == "__main__":
    sys.exit(main())
