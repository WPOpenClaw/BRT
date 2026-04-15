#!/usr/bin/env python3
"""integrity_log.py -- Solace-chained append-only audit log for integrity gates.

Shared helper used by:
  - verify_symbolic_integrity.py
  - verify_no_hedging.py

Every run of an integrity gate writes exactly one JSON line to
logs/integrity/<script>.jsonl. Each line carries a SHA256 that links
it to the previous line in the same file — a solace-style chain.
Tampering with any historical entry breaks the chain and is detectable
with `integrity_log.py --verify <script>`.

Why this exists
---------------
Before this helper, integrity gates left no audit trail. A failure on
Sunday fixed by Wednesday left no record it had ever happened. The
`.hedge_verified` state file was a single-value snapshot that got
overwritten every run — no history, no accountability, no way for a
fresh VM to know what the previous state actually was.

Solace-chained logs fix that:
  - Every run, including failures, is recorded forever
  - The SHA256 chain means old entries cannot be silently edited
  - A fresh VM that discovers pre-existing hedging logs the discovery
  - The chain is git-tracked and pushed with the repo — reviewers see it

Chain format
------------
Each line is a JSON object with these fields:
  timestamp   ISO 8601 UTC
  script      short name of the calling script
  status      short label (PASSED / FAILED / CLEAN / etc.)
  passed      count of checks passed
  failed      count of checks failed
  git_head    short git SHA at time of run
  host_info   { host, user, platform, python }
  details     script-specific extra data (optional)
  prev_hash   SHA256 of the previous entry's line (64 chars, or "0"*64 for first)
  entry_hash  SHA256 of the canonical JSON of this entry without entry_hash

The entry_hash is computed over the JSON of the entry with entry_hash
temporarily removed and prev_hash intact. To verify a chain, walk the
file in order: for each line, recompute entry_hash and check that the
next line's prev_hash matches it.
"""

from __future__ import annotations

import getpass
import hashlib
import json
import os
import platform
import socket
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOG_DIR = REPO / "logs" / "integrity"
ZERO_HASH = "0" * 64


# ──────────────────────────────────────────────────────────────────
# Host / environment fingerprint
# ──────────────────────────────────────────────────────────────────


def _host_info() -> dict:
    """Minimal host fingerprint for correlating runs across machines."""
    try:
        user = getpass.getuser()
    except Exception:
        user = os.environ.get("USER", "unknown")
    return {
        "host": socket.gethostname(),
        "user": user,
        "platform": platform.platform(terse=True),
        "python": platform.python_version(),
    }


def _git_head() -> str:
    """Return the current git HEAD short SHA, or 'unknown'."""
    try:
        import subprocess
        result = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=REPO, capture_output=True, text=True, timeout=5,
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except Exception:
        pass
    return "unknown"


# ──────────────────────────────────────────────────────────────────
# Chain primitives
# ──────────────────────────────────────────────────────────────────


def _canonical_json(obj: dict) -> str:
    """Deterministic JSON serialisation for hashing.

    Uses sorted keys and no whitespace so the same dict always hashes
    to the same string across platforms and Python versions.
    """
    return json.dumps(obj, sort_keys=True, separators=(",", ":"))


def _compute_entry_hash(entry: dict) -> str:
    """SHA256 of the entry, ignoring any existing entry_hash field.

    The entry_hash covers every other field (including prev_hash), so
    any change to any field breaks the chain.
    """
    without = {k: v for k, v in entry.items() if k != "entry_hash"}
    canon = _canonical_json(without)
    return hashlib.sha256(canon.encode("utf-8")).hexdigest()


def _last_entry(log_file: Path) -> dict | None:
    """Return the last JSON entry in the log file, or None if empty."""
    if not log_file.exists():
        return None
    with log_file.open("rb") as f:
        # Read last line efficiently for small-to-medium files
        try:
            f.seek(-4096, os.SEEK_END)
        except OSError:
            f.seek(0)
        tail = f.read().splitlines()
    for line in reversed(tail):
        line = line.strip()
        if not line:
            continue
        try:
            return json.loads(line)
        except json.JSONDecodeError:
            continue
    return None


# ──────────────────────────────────────────────────────────────────
# Public API
# ──────────────────────────────────────────────────────────────────


def log_run(
    script: str,
    status: str,
    passed: int,
    failed: int,
    *,
    details: dict | None = None,
) -> Path:
    """Append one chain-linked run record to the integrity log for `script`.

    Parameters
    ----------
    script : str
        Short name of the calling script, e.g. "verify_symbolic_integrity"
        or "verify_no_hedging". Used as the log filename stem.
    status : str
        "PASSED", "FAILED", or another short label (e.g. "CLEAN").
    passed : int
        Number of checks/files that passed.
    failed : int
        Number of checks/files that failed.
    details : dict, optional
        Any extra key/value pairs to include in the log entry.

    Returns
    -------
    Path
        Path of the log file the line was appended to.
    """
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    log_file = LOG_DIR / f"{script}.jsonl"

    # Determine prev_hash from the current tip of the chain
    last = _last_entry(log_file)
    prev_hash = last["entry_hash"] if last and "entry_hash" in last else ZERO_HASH

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "script": script,
        "status": status,
        "passed": passed,
        "failed": failed,
        "git_head": _git_head(),
        "host_info": _host_info(),
        "prev_hash": prev_hash,
    }
    if details:
        entry["details"] = details

    entry["entry_hash"] = _compute_entry_hash(entry)

    # Append-only write. Never rewrite existing lines.
    with log_file.open("a", encoding="utf-8") as f:
        f.write(_canonical_json(entry) + "\n")

    return log_file


def verify_chain(script: str) -> tuple[bool, int, str]:
    """Verify the SHA256 chain for `script`'s log.

    Returns
    -------
    (ok, n_entries, message)
        ok         True if chain is intact, False if broken
        n_entries  Number of entries read
        message    Human-readable verdict
    """
    log_file = LOG_DIR / f"{script}.jsonl"
    if not log_file.exists():
        return True, 0, f"No log at {log_file} (nothing to verify)."

    expected_prev = ZERO_HASH
    n = 0
    for lineno, raw in enumerate(log_file.read_text(encoding="utf-8").splitlines(), 1):
        raw = raw.strip()
        if not raw:
            continue
        try:
            entry = json.loads(raw)
        except json.JSONDecodeError as e:
            return False, n, f"Line {lineno}: malformed JSON ({e})."

        got_prev = entry.get("prev_hash", "")
        if got_prev != expected_prev:
            return (False, n,
                    f"Line {lineno}: chain break — prev_hash={got_prev[:12]}... "
                    f"expected={expected_prev[:12]}...")

        recomputed = _compute_entry_hash(entry)
        if recomputed != entry.get("entry_hash", ""):
            return (False, n,
                    f"Line {lineno}: entry_hash mismatch — content has been "
                    f"edited since writing.")

        expected_prev = entry["entry_hash"]
        n += 1

    return True, n, f"Chain OK ({n} entries)."


def tail_log(script: str, n: int = 10) -> list[dict]:
    """Read the last `n` entries from the given script's log."""
    log_file = LOG_DIR / f"{script}.jsonl"
    if not log_file.exists():
        return []
    lines = log_file.read_text(encoding="utf-8").splitlines()
    entries = []
    for line in lines[-n:]:
        line = line.strip()
        if not line:
            continue
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return entries


# ──────────────────────────────────────────────────────────────────
# CLI
# ──────────────────────────────────────────────────────────────────


def main() -> int:
    """CLI: list logs, tail entries, or verify a chain."""
    import argparse
    parser = argparse.ArgumentParser(
        description="Show / verify integrity log entries."
    )
    parser.add_argument(
        "script", nargs="?", default=None,
        help="Script name (e.g. verify_symbolic_integrity). "
             "Omit to list all scripts with logs.",
    )
    parser.add_argument(
        "-n", "--lines", type=int, default=10,
        help="Number of recent entries to show (default: 10).",
    )
    parser.add_argument(
        "--verify", action="store_true",
        help="Verify the SHA256 chain for the given script.",
    )
    args = parser.parse_args()

    if not LOG_DIR.exists():
        print(f"No integrity logs yet. Directory will be created at: {LOG_DIR}")
        return 0

    if args.script is None:
        logs = sorted(LOG_DIR.glob("*.jsonl"))
        if not logs:
            print(f"No integrity logs found in {LOG_DIR}")
            return 0
        print(f"Integrity logs in {LOG_DIR}:")
        for log in logs:
            n_entries = sum(1 for _ in log.open())
            print(f"  {log.name}  ({n_entries} entries)")
        return 0

    if args.verify:
        ok, n, msg = verify_chain(args.script)
        prefix = "[OK]  " if ok else "[FAIL]"
        print(f"{prefix} {args.script}: {msg}")
        return 0 if ok else 1

    entries = tail_log(args.script, args.lines)
    if not entries:
        print(f"No entries for '{args.script}' in {LOG_DIR}")
        return 0

    print(f"Last {len(entries)} entries for {args.script}:")
    for e in entries:
        ts = e.get("timestamp", "?")[:19]
        status = e.get("status", "?")
        passed = e.get("passed", "?")
        failed = e.get("failed", "?")
        host = e.get("host_info", {}).get("host", "?")
        git = e.get("git_head", "?")
        chain = e.get("entry_hash", "?")[:12]
        print(f"  {ts}  {status:8s}  {passed}P/{failed}F  "
              f"host={host}  git={git}  chain={chain}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
