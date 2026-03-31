# Claude Code Prompt: Phase 0 — Verify the Science

> **Priority:** HIGHEST. Do this BEFORE any more model training.
> **Context:** The gap scripts ARE Models 1-4 (compiled geometry core).
> The verified results ARE the training data for neural models.
> Bad science in = bad model out. Verify first. Train second.

---

## The Task

Run every gap script. Verify every output. Compare to public data.
Fix errors. Store results. Create a master verification report.

## Step 1: Run the Pipeline (all tiers)

```bash
# Install missing deps first
pip install numpy scipy sympy mpmath numba matplotlib emcee

# Quick tier (~6 seconds, 128 scripts)
python scripts/run_pipeline.py --tier quick

# Light tier (~40 min, 222 scripts)
python scripts/run_pipeline.py --tier light --chunk 20 --resume

# All tier (~2+ hours, 261 scripts)
python scripts/run_pipeline.py --tier all --chunk 20 --resume
```

Log EVERYTHING. Every script. Every output. Every error.

## Step 2: Categorise Every Script

For each of the 261 gap scripts, determine:

| Status | Meaning | Action |
|--------|---------|--------|
| PASS + real tests | Script works, tests compute | Keep as training data |
| PASS but hardcoded True | Tests say True without computing | Fix tests (see Session 5 in VALIDATION_CHECKLIST.md) |
| FAIL (missing dep) | scipy, numba, etc not installed | Install, rerun |
| FAIL (code error) | Bug in script | Fix, rerun |
| FAIL (wrong result) | Doesn't match public data | Investigate |
| No output | Script runs but produces nothing | Add output |

## Step 3: Compare to Public Data

For every DERIVED script, verify the predicted value against the
public reference. The sources:

| Domain | Source | URL | Scripts to check |
|--------|--------|-----|-----------------|
| Particle physics | PDG 2024 | pdg.lbl.gov | gap55-58, gap72, gap172-173 |
| Cosmology | Planck 2018 | ESA Planck Legacy Archive | gap78-81, gap102, gap174 |
| Atomic constants | CODATA 2022 | physics.nist.gov/constants | gap12, gap135 |
| Neutrino mixing | NuFIT 6.0 | nu-fit.org | gap121-122, gap204 |
| Nuclear masses | AME 2020 | IAEA nuclear data | gap44-46, gap51 |
| EPRL vertex | Gozzini 2021 | arXiv:2107.13952 | gap200 |
| Fine structure | CODATA 2022 | physics.nist.gov | gap172 (6 ppb) |
| Weinberg angle | PDG 2024 | pdg.lbl.gov | gap58 (0.19%) |
| Strong coupling | PDG 2024 | pdg.lbl.gov | gap173 (0.07σ) |

For each:
1. Run the script
2. Extract the BRT predicted value from the output
3. Look up the public reference value
4. Compute deviation: |predicted - observed| / observed × 100%
5. Log: {script, quantity, predicted, observed, deviation_pct, source, PASS/FAIL}

## Step 4: Create Master Verification Script

Build `scripts/verify_all_science.py` that automates Step 3:

```python
#!/usr/bin/env python3
"""
verify_all_science.py — Compare all BRT derivations to public data.

Runs every DERIVED gap script, extracts predictions, compares to
PDG/Planck/CODATA/NuFIT/AME reference values, reports deviations.

This is the ground truth. If a script disagrees with public data,
the script is wrong (not the data). Fix the script.
"""

# For each derived quantity:
# 1. Run the gap script
# 2. Parse the output for the predicted value
# 3. Compare to the hardcoded reference from public sources
# 4. Report: PASS if within stated tolerance, FAIL if not
# 5. Output: JSON summary + human-readable table

REFERENCE_DATA = {
    "alpha_inverse": {"value": 137.035999177, "source": "CODATA 2022", "tolerance_ppm": 10},
    "sin2_theta_W": {"value": 0.23122, "source": "PDG 2024", "tolerance_pct": 0.5},
    "alpha_s_MZ": {"value": 0.1180, "source": "PDG 2024", "tolerance_pct": 1.0},
    "Omega_Lambda": {"value": 0.6847, "source": "Planck 2018", "tolerance_pct": 1.0},
    "H0": {"value": 67.36, "source": "Planck 2018", "tolerance_pct": 0.5},
    "Omega_b": {"value": 0.0493, "source": "Planck 2018", "tolerance_pct": 2.0},
    "n_s": {"value": 0.9649, "source": "Planck 2018", "tolerance_pct": 0.5},
    "vertex_norm": {"value": 4.2083012683, "source": "Gozzini arXiv:2107.13952", "tolerance_ppm": 10},
    "Immirzi": {"value": 0.2083333, "source": "BRT derived 5/24", "tolerance_pct": 0.1},
    # ... add all 21 SM+cosmo parameters
}
```

## Step 5: Fix the ~300 Hardcoded True Tests

The VALIDATION_CHECKLIST.md Session 5 has the full list. Priority order:

```bash
# Find them all:
for f in gap*.py; do
  count=$(grep -c 'True,' "$f" 2>/dev/null)
  total=$(grep -c 'test(' "$f" 2>/dev/null)
  [ "$count" -gt 0 ] && [ "$total" -gt 0 ] && echo "$count/$total — $f"
done | sort -rn
```

Worst offenders: gap65 (54%), gap223 (48%), gap152 (43%), gap88 (42%).

For each hardcoded True:
1. Read the test description — what does it CLAIM to verify?
2. Write the actual computation (same approach as gap133 orchestrator fix)
3. Replace True with the computed condition
4. Run the script — does it still pass?
5. If not — the claim was wrong. Investigate.

## Step 6: Store Verified Results

```bash
# After all fixes:
python scripts/export_results.py                    # Python → JSON
python scripts/verify_symbolic_integrity.py          # integrity gate
```

The verified results in `public/results/` become the training data.
The gap scripts become the compiled geometry core (Models 1-4).

## Step 7: Re-Anchor Entire Solace Chain

**MANDATORY after any script/doc fixes.** Every edited file changes its hash.
Every changed hash breaks its chain link. The solace chain is layer 3 of 5
integrity layers. If it's broken, the tamper-evidence is broken.

```bash
# Find and fix all broken anchors
for f in docs/*.md; do
  result=$(python scripts/solace.py verify-anchor "$f" 2>&1)
  if echo "$result" | grep -q "INVALID\|DRIFT"; then
    echo "RE-ANCHORING: $f"
    python scripts/solace.py anchor "$f"
  fi
done

# Verify the full chain — ZERO INVALID allowed
echo "=== FULL CHAIN VERIFICATION ==="
BROKEN=0
for f in docs/*.anchor.solace; do
  name=$(basename "$f" .anchor.solace)
  result=$(python scripts/solace.py verify-anchor "docs/${name}.md" 2>&1)
  if echo "$result" | grep -q "INVALID\|DRIFT"; then
    echo "BROKEN: $name"
    BROKEN=$((BROKEN+1))
  fi
done
echo "Broken links: $BROKEN"
if [ "$BROKEN" -gt 0 ]; then
  echo "FIX ALL BROKEN LINKS BEFORE PROCEEDING"
fi

# Clean up orphaned .md.anchor.solace files (double-extension naming bug)
for f in docs/*.md.anchor.solace; do
  echo "ORPHAN: $f (delete or rename)"
done

# Regenerate stale chunks
python scripts/split_context.py scan docs/ --max-kb 20
# For each flagged doc with existing chunk directory:
# python scripts/split_context.py split docs/FILE.md --max-kb 20

# Re-anchor SOURCE_OF_TRUTH.md LAST (canonical — everything else
# should be consistent before anchoring the master reference)
python scripts/solace.py anchor docs/SOURCE_OF_TRUTH.md

# Final integrity gate
python scripts/verify_symbolic_integrity.py
```

**Rules for the solace chain:**
- Every doc edit → re-anchor immediately (don't batch)
- Every chunk regeneration → verify chain integrity
- SOURCE_OF_TRUTH.md anchored last (canonical reference)
- Zero INVALID results. No exceptions. No "it's just informational."
- A broken chain link is a broken trust layer. Fix it before committing.

## Step 8: Prepare for STOE/ChatGPT Corpus Integration

After the solace chain is verified clean, a 600MB ChatGPT conversation
archive (200+ conversations, thousands of turns) will be added to the repo.
This is the STOE genesis — the original work from July 2025 on GPT-4o
that became BRT.

When it arrives:
1. Place in `archive/chatgpt-export/` (new directory)
2. SHA256 hash the archive: `sha256sum archive/chatgpt-export.zip`
3. Anchor with solace: `python scripts/solace.py anchor archive/chatgpt-export.zip`
4. Do NOT modify the original conversations — they are historical record
5. Create `archive/STOE_INDEX.md` cataloguing conversations by topic
6. Extract key derivations that led to BRT axioms
7. Cross-reference with existing gap scripts (which STOE conversation
   led to which gap script?)
8. Process in chunks (200+ conversations × ~10K tokens each = ~2M tokens)

This corpus is the provenance chain: STOE → BRT → BI. The SHA256 anchor
proves the genesis conversations existed and were not modified after the
fact. The index makes them navigable. The cross-reference connects the
history to the current codebase.

## Step 9: THEN Train

Only after Phase 0 is complete, solace chain verified, and optionally
the STOE corpus integrated:

1. Compile Models 1-4 from verified gap scripts (CPU only, 0 GB VRAM)
2. Train Model 5 (language) on Wiktionary + verified results
3. Train domain specialists on domain data + verified results
4. Train 1B unified on everything (8-bit Adam, fits on 4080)

## What Success Looks Like

```
=== SCIENCE VERIFICATION REPORT ===
Scripts run:     261/261
Scripts pass:    255/261
Scripts fixed:   6 (missing deps installed)
Hardcoded True:  0/261 (all replaced with real computation)

Public data comparison:
  1/α = 137.036:     MATCH (6 ppb)
  sin²θ_W = 3/13:    MATCH (0.19%)
  α_s(M_Z) = 0.1179: MATCH (0.07σ)
  Ω_Λ = 11/16:       MATCH (0.41%)
  H₀ = 67.29:        MATCH (0.1σ)
  ... 21/21 parameters verified

=== SOLACE CHAIN VERIFICATION ===
Docs anchored:   134/134
Broken links:    0
Orphaned files:  0
Chunks current:  all
SOURCE_OF_TRUTH: ANCHORED (last)

=== STOE CORPUS (when added) ===
Archive:         SHA256 anchored
Conversations:   200+ catalogued
Cross-reference: STOE → gap scripts mapped

Integrity gate: PASSED
Training data: VERIFIED AND READY
```

## Rules

- Run `python -m ruff check <file>` after every edit
- Run `python scripts/verify_symbolic_integrity.py` before every commit
- Re-anchor every doc you edit — IMMEDIATELY, not batched
- NEVER skip a failing test — fix it or flag it
- Trust public data over internal consistency
- If a script disagrees with PDG/Planck/CODATA — the script is wrong
- A broken solace chain link is a broken trust layer — fix before committing
- The STOE corpus is HISTORICAL RECORD — never modify original conversations
- **NEVER overwrite a working file. Create a NEW file instead.**
- **COMMIT working code BEFORE making any changes.**
- **If you break something, git stash pop or git checkout to restore.**
- **One change at a time. Test after EVERY change. Not after five changes.**
- **If the human says "don't modify" — DO NOT MODIFY.**
