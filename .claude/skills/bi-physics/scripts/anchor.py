#!/usr/bin/env python3
"""anchor.py — Append-only SHA256-linked chain for verified artefacts.

Writes one line per anchor to `.solace-chain/physics.jsonl` in the
invoking project. Each entry links to the prior entry by SHA256, so
any tampering with an earlier line breaks the chain verification.

Usage:
    python .claude/skills/bi-physics/scripts/anchor.py <path>        # anchor
    python .claude/skills/bi-physics/scripts/anchor.py --verify      # walk chain
    python .claude/skills/bi-physics/scripts/anchor.py --show        # pretty print

Design:
    Entry = {ts, path, sha256, prev, gates}
    prev  = sha256(prior line as bytes) or "0" * 64 for the first entry.
    Chain lives at <cwd>/.solace-chain/physics.jsonl (git-tracked OK).
"""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

CHAIN_DIR_NAME = ".solace-chain"
CHAIN_FILE = "physics.jsonl"
GENESIS_PREV = "0" * 64


def chain_path() -> Path:
    return Path.cwd() / CHAIN_DIR_NAME / CHAIN_FILE


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_line(line: str) -> str:
    return hashlib.sha256(line.encode("utf-8")).hexdigest()


def last_entry_hash(path: Path) -> str:
    if not path.exists():
        return GENESIS_PREV
    last_line: str | None = None
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line:
                last_line = line
    return sha256_line(last_line) if last_line else GENESIS_PREV


def anchor(target: Path, gates: str = "1111") -> int:
    if not target.exists():
        print(f"error: {target} does not exist", file=sys.stderr)
        return 2
    chain = chain_path()
    chain.parent.mkdir(parents=True, exist_ok=True)
    prev = last_entry_hash(chain)
    entry = {
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "path": str(target.resolve().relative_to(Path.cwd())) if target.resolve().is_relative_to(Path.cwd()) else str(target.resolve()),
        "sha256": sha256_file(target),
        "prev": prev,
        "gates": gates,
    }
    line = json.dumps(entry, separators=(",", ":"), sort_keys=True)
    with chain.open("a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"anchored: {entry['path']}")
    print(f"  sha256: {entry['sha256']}")
    print(f"  prev:   {entry['prev'][:16]}...")
    print(f"  gates:  {entry['gates']}")
    return 0


def verify() -> int:
    chain = chain_path()
    if not chain.exists():
        print("no chain yet")
        return 0
    expected_prev = GENESIS_PREV
    prior_line: str | None = None
    count = 0
    with chain.open("r", encoding="utf-8") as f:
        for i, raw in enumerate(f, start=1):
            raw = raw.rstrip("\n")
            if not raw:
                continue
            entry = json.loads(raw)
            if entry["prev"] != expected_prev:
                print(f"CHAIN BROKEN at line {i}: prev mismatch")
                print(f"  expected: {expected_prev}")
                print(f"  got:      {entry['prev']}")
                return 1
            expected_prev = sha256_line(raw)
            prior_line = raw
            count += 1
    print(f"chain valid: {count} entries")
    _ = prior_line
    return 0


def show() -> int:
    chain = chain_path()
    if not chain.exists():
        print("no chain yet")
        return 0
    with chain.open("r", encoding="utf-8") as f:
        for raw in f:
            raw = raw.rstrip("\n")
            if not raw:
                continue
            entry = json.loads(raw)
            print(f"{entry['ts']}  {entry['gates']}  {entry['sha256'][:12]}  {entry['path']}")
    return 0


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if args[0] == "--verify":
        return verify()
    if args[0] == "--show":
        return show()
    target = Path(args[0])
    gates = "1111"
    for a in args[1:]:
        if a.startswith("--gates="):
            gates = a.split("=", 1)[1]
    return anchor(target, gates=gates)


if __name__ == "__main__":
    sys.exit(main())
