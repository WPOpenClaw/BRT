---
description: Working within token and timeout limits (PhD-critical)
---

# Token & Timeout Limit Constraints

As of March 2026, per-request output is capped at ~10k tokens and timeout at 300s.
This project has 234+ Python scripts averaging 300-700 lines. Adapt accordingly.

## Chunked Writing Pattern (MANDATORY for scripts > 80 lines)

When writing a new gap script or any file > 80 lines:

1. **Write** the initial chunk (~80 lines): docstring, imports, constants, helper functions, first section. End with the marker `# === END ===`
2. **Edit/append** each subsequent section (~30-60 lines): replace `# === END ===` with new section code + `# === END ===`
3. **Final Edit**: replace the last `# === END ===` with the summary/export block (no marker)
4. **Run** the script + `ruff check` after all chunks are written
5. **Fix** any issues with targeted edits

### Why this works:
- Each chunk is self-contained — no need to hold the full file in context
- The `# === END ===` marker is always unique (only one instance at file bottom)
- Edit tool does string replacement, so appends are reliable
- Each chunk is well under 10k tokens

### Example chunk sizes for a ~320 line gap script:
- Chunk 1 (Write): header + constants + helpers + S1 (~85 lines)
- Chunks 2-6 (Edit): one section each (~30-60 lines)
- Chunk 7 (Edit): summary + JSON export (~35 lines)

## Verification Chain

The trust chain depends on numpy. On fresh sessions:
```bash
pip install numpy                                    # FIRST — unblocks everything
python scripts/verify_symbolic_integrity.py          # <1s — CI gate
python scripts/run_pipeline.py --tier quick          # ~12s — 117 fast scripts
python scripts/solace.py verify-anchor docs/SOURCE_OF_TRUTH.md  # <1s — trust anchor
```

If numpy is missing, the ENTIRE verification chain breaks:
- verify_symbolic_integrity.py → FAILS at import
- test_mstar_propagator.py → FAILS
- export_results.py → FAILS
- verify_all_claims.py → FAILS

Only solace.py and verify_no_hedging.py survive without numpy (pure stdlib).

## Pipeline Chunking (for timeout environments)

```bash
python scripts/run_pipeline.py --tier light --chunk 20 --resume
```

This runs 20 scripts at a time and auto-resumes from where it left off.

## What NOT to attempt in a single request:
- Writing a full gap script (> 80 lines) in one Write call
- Running the full light pipeline (40 min) without --chunk
- Reading + understanding + rewriting a 600+ line file in one turn

## PhD Trust Chain Priority

This is academic research, not a website. The trust chain matters:
1. SHA256 prediction hashes (gap105) — registered before measurements
2. Solace chain anchors — tamper-evident verification
3. 64-constant truth library (gap177/178) — cross-verified against CODATA/PDG/NuFIT/Planck
4. Symbolic integrity gate — blocks commits if verification fails
5. Pipeline pass rates — 2415+ tests across 191 scripts

Never skip verification. Never hedge proven results. Never break the chain.

## Future enhancement — chunk-size configurability (not yet implemented)

The ~80-line chunk threshold above is calibrated against the
framework operator's per-request output budget as of 2026-03
(claude-opus-4-x family, ~10k token output cap). A future
enhancement would parameterise the threshold via a config entry
(e.g., `chunk_size_lines` in `CLAUDE.md` or a settings file) so
that researchers using substrates with different context-window
budgets can tune up or down:

- **Smaller local models** (Llama-3-8B, Mistral-7B): smaller chunks
  to avoid read-back overflow
- **Standard frontier substrates**: ~80-line default
- **Extended-context substrates** (1M-token windows, etc.): larger
  chunks to reduce the number of Edit operations

Filed at `docs/OPEN_THREADS.md §21`. Current default works; the
configurability is iterative improvement for cross-substrate
portability, not a fix.
