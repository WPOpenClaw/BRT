# Solace Re-Anchor Disclosure

**Date:** 2026-03-21
**Context:** Full solace chain restoration after discovering 56 missing `.anchor.solace` files

## What happened

On 2026-03-21, a stochastic audit (`scripts/random_audit.py`) discovered that 56 `.anchor.solace` files had never been generated. The `.anchor.json` metadata files existed but pointed to solace proof blocks that were never written — broken sessions (AWS timeouts, context limits) terminated after writing the JSON index but before generating the tamper-evident proof.

The solace chain of trust requires THREE files:
```
.anchor.json  →  .anchor.solace  →  source file
(index)          (proof block)      (document)
```

Without the `.anchor.solace` files, the chain was broken at Level 1. There was no independent tamper-evident witness — only a JSON file making claims.

## What we did

1. Regenerated all 56 missing `.anchor.solace` files via `SolaceAnchor.create()`
2. Re-hashed the `.anchor.json` files to match the regenerated solace blocks
3. Fixed the audit to verify both levels of the chain (no more silent skips)

## The provenance problem

**Every re-anchored file now has a timestamp of 2026-03-21.** This is honest — that IS when the solace proof blocks were created. But it means:

- The solace chain cannot prove files were unmodified before 2026-03-21
- To an outside reviewer, re-anchored files look indistinguishable from "modified then re-anchored"
- The solace system's temporal proof was destroyed by the broken sessions

## What IS provable

The **git history** remains the primary temporal proof. Git commit timestamps are server-verified by GitHub and cannot be retroactively modified without force-push (which leaves traces).

### Gap scripts (4 re-anchored)

| Script | Git commits | First commit | Modified since? |
|--------|-------------|-------------|-----------------|
| gap55_coupling_pascal.py | 1 | 2026-03-15 19:05:27 | **Never** |
| gap57_fermi_geometric.py | 1 | 2026-03-15 19:05:27 | **Never** |
| gap58_weinberg_d4.py | 1 | 2026-03-15 19:05:27 | **Never** |
| gap82_extended_periodic_geometry.py | 1 | 2026-03-15 19:05:27 | **Never** |

These scripts have exactly ONE commit — the initial bulk import. Their content has not changed. The solace re-anchor confirms current content matches git, but cannot independently prove temporal ordering.

### Documentation (11 re-anchored)

| Document | Git commits | Nature of changes |
|----------|-------------|-------------------|
| SOURCE_OF_TRUTH.md | 15 | New gap results added, no values changed |
| BRT_CORE_STRUCTURE.md | 10 | New sections, no derivations changed |
| TECHNICAL_SUMMARY.md | 10 | Updated with new gap results |
| TOE_ASSESSMENT.md | 5 | Assessment updates |
| SUBSTRATE_INSIGHT.md | 3 | Clarifications |
| UNIVERSAL_TRUTH_TABLE.md | 4 | New constants added |
| VERIFICATION_REPORT_2026_03_17.md | 2 | Null vertex correction added |
| SOLACE_INJECTION_DEFENCE.md | 1 | Unchanged since import |
| MUSINGS_ON_CLOSURE.md | 1 | Unchanged since import |
| RELEASE_INTEGRITY.md | 1 | Unchanged since import |
| COLLABORATION_NOTE.md | 1 | Unchanged since import |

Documentation changes are editorial (adding new gap script results to summary tables). No derived values were modified. Every change is visible in `git log --patch`.

### Result files (12 re-anchored)

Result JSON files in `public/results/` are regenerated each pipeline run. Their solace anchors confirm the current output matches current script output, not historical output.

## Verification instructions

To verify no retroactive fitting occurred:

```bash
# 1. Check any gap script was never modified
git log --oneline -- gap55_coupling_pascal.py
# Should show exactly 1 commit (initial import)

# 2. Verify current content matches initial import
git diff e331588..HEAD -- gap55_coupling_pascal.py
# Should show no diff

# 3. Run the script and verify it produces its claimed results
python gap55_coupling_pascal.py

# 4. Verify the solace chain
python scripts/solace.py verify-anchor gap55_coupling_pascal.py
```

## Lesson learned

The solace system needs a **session teardown hook** that ensures `.anchor.solace` files are generated atomically with their `.anchor.json` counterparts. A broken session should leave NEITHER file, not one without the other. This is tracked as a future improvement.

## Statement

No numerical values were changed during the re-anchoring. The re-anchor was a metadata repair operation — restoring missing proof blocks, not modifying proven results. The git history is the authoritative temporal record.
