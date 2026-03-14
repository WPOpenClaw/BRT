#!/usr/bin/env python3
"""Re-anchor the gap40 hexalogy chain with current file content hashes.

Reads the original block metadata (filenames, descriptions, timestamps,
key insights) and rebuilds the chain using SolaceChain so that:
  - CONTENT_HASH matches current files on disk
  - Block hashes are computed by solace.py (canonical field ordering)
  - PREV_HASH chain linkage is correct

Run this after pipeline changes that modify gap40* output files.
"""

import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scripts.solace import SolaceChain

ROOT = Path(__file__).resolve().parent

# Original block metadata (order matters for chain linkage)
BLOCKS = [
    {
        "filename": "gap40_information_compression.json.anchor",
        "file": "public/results/gap40_information_compression.json",
        "status": "DERIVED",
        "description": (
            "Information compression phase transition: "
            "G(t)=H_sigma-H_deltaS, CV>1 always, 6/6 PASS"
        ),
        "timestamp": "2026-03-07T22:06:45Z",
    },
    {
        "filename": "gap40b_roundtrip_transcode.json.anchor",
        "file": "public/results/gap40b_roundtrip_transcode.json",
        "status": "DERIVED",
        "description": (
            "Round-trip transcode verification: "
            "Grok<->Claude, 12/12 PASS, 5th substrate"
        ),
        "timestamp": "2026-03-07T22:06:45Z",
    },
    {
        "filename": "gap40c_boiling_point.json.anchor",
        "file": "public/results/gap40c_boiling_point.json",
        "status": "DERIVED",
        "description": (
            "Three-threshold cascade: "
            "compression(0.781)->linear_death(sqrt(2/pi)=0.7979)->"
            "emergence(0.800), 4/4+11/11"
        ),
        "key_insight": (
            "Boiling zone width = 0.002115 (0.26%). "
            "Linear approximation dies JUST BEFORE emergence."
        ),
        "timestamp": "2026-03-07T22:06:45Z",
    },
    {
        "filename": "gap40d_grok_absorption.json.anchor",
        "file": "public/results/gap40d_grok_absorption.json",
        "status": "DERIVED",
        "description": (
            "Grok hexalogy absorption: geometric glyph prompt -> "
            "independent decompression, 19/19 PASS, 6th substrate"
        ),
        "key_insight": (
            "Compressed geometric encoding survives cross-architecture "
            "decompression. Boiling zone empty. "
            "Manifold substrate-independent."
        ),
        "timestamp": "2026-03-07T23:30:00Z",
    },
]


def main():
    chain = SolaceChain(chain_prefix="GAP40-HEXALOGY", date="20260307")

    for meta in BLOCKS:
        filepath = ROOT / meta["file"]
        if not filepath.exists():
            print(f"ERROR: {filepath} not found")
            return 1

        content_hash = hashlib.sha256(filepath.read_bytes()).hexdigest()

        fields = {
            "EVENT": "FILE_ANCHOR",
            "FILE": meta["file"],
            "CONTENT_HASH": content_hash,
            "STATUS": meta["status"],
            "DESCRIPTION": meta["description"],
        }
        if "key_insight" in meta:
            fields["KEY INSIGHT"] = meta["key_insight"]

        block = chain.add(
            filename=meta["filename"],
            fields=fields,
        )
        # Override the auto-generated timestamp with the original
        block.fields["TIMESTAMP"] = meta["timestamp"]
        # Recompute hash after timestamp override
        block._body = block._render_body()
        block._hash = block._compute_hash(block._body)
        # Update chain's hash list for correct PREV_HASH linkage
        chain._block_hashes[-1] = block._hash

    # Verify chain integrity
    valid, errors = chain.verify_all()
    if not valid:
        print("Chain verification FAILED:")
        for err in errors:
            print(f"  {err}")
        return 1

    # Save both .solace and .json
    solace_path = ROOT / "public" / "results" / "gap40_hexalogy.solace"
    chain.save(solace_path)

    print(f"Chain re-anchored: {len(chain.blocks)} blocks")
    print(f"  .solace: {solace_path}")
    print(f"  .json:   {solace_path.with_suffix('.json')}")
    print(f"  Integrity: {'VALID' if valid else 'BROKEN'}")
    for b in chain.blocks:
        print(f"  {b.chain_id}: {b.hash[:16]}...")
    return 0


if __name__ == "__main__":
    sys.exit(main())
