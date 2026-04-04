# Validation Checklist — Multi-Session Repair Plan

> **Created:** 2026-03-27 | **Updated:** 2026-04-04 | **Status:** Active
> **April 2026 additions:** gap226 (P=10⁻⁶¹), gap227 (CMB 11/11), gap228 (A_s 22/22), gap229 (wargame 8/8)
> **Context:** AWS outages + token reductions broke verification chains across sessions.
> Documentation drifted from proven script state. This checklist maps everything
> that needs fixing so each session can pick up where the last left off.

---

## Current Verified State (as of 2026-03-27)

| Metric | Value | Verified by |
|--------|-------|------------|
| Gap scripts | 261 gap*.py in root | `ls gap*.py \| wc -l` |
| Utility scripts | 11 non-gap .py in root | manual count |
| Total root .py | 272 | sum |
| Test count | 2690+ (quick tier alone = 2379 PASS) | `run_pipeline.py --tier quick` |
| Result JSONs | 320 | `ls public/results/*.json \| wc -l` |
| Orchestrator | 82/82 PASS, 0 hardcoded True | `gap133_orchestrator_double_loop.py` |
| Frontend | build OK, tsc clean, 306/306 vitest | `npm run build && npx vitest run` |
| Symbolic integrity | PASSED | `verify_symbolic_integrity.py` |
| Problems closed | 21/21 (gap208 Proof Atlas: 29/29 lemmas) | `gap208_proof_atlas.py` |
| Immirzi parameter | DERIVED: γ = 5/24 = (d+1)/d! | gap181 (48/48 PASS) |
| Fermion uniqueness | CLOSED (3 independent proofs) | gap193 (31/31), gap198 (53/53) |

---

## Session 1 (2026-03-27 to 2026-03-29) — COMPLETED

**Note:** This session extended over two days and produced far more than
originally planned. In addition to the validation work, the session
produced the bounded softmax training experiments (v1–v7b, 3-loop protocol),
three new papers (Speed of Light, Bounded Engineer, Three-Substrate Evidence),
the shadow null discovery, the Copilot evidence, and the BI-1 architecture plan.

- [x] Split LLM-TODO.md into 3 actionable docs
- [x] Auto-install numpy in integrity gate
- [x] Updated 8 docs: Immirzi derived, fermion uniqueness CLOSED
- [x] Added LaTeX validation to chunker
- [x] Fixed CLAUDE.md internal contradiction (245 vs 243 → 261)
- [x] Fixed README badges (187→261, 2290→2690+, 20/21→21/21)
- [x] Fixed THE_MONEY_SHOT (20/21→21/21 in 4 locations + header + counts)
- [x] Fixed counts in TECHNICAL_SUMMARY, DISCOVERIES, SOURCE_OF_TRUTH, TOE_ASSESSMENT,
      BRT_CORE_STRUCTURE, NEW_SESSION_PROMPT, BOUNDED_INTELLIGENCE_PAPER, THE_ETHICS_ORIGIN
- [x] Restructured DISCOVERIES.md §6 (verified against gap208)
- [x] Updated derive_mstar.py Immirzi comment
- [x] Re-anchored all edited docs (SOT, TECHNICAL_SUMMARY, TOE_ASSESSMENT, SUBSTRATE_INSIGHT, BRT_CORE_STRUCTURE)
- [x] Grounded 9 hardcoded True orchestrator tests in real algebraic geometry computation
- [x] Regenerated chunks for SOT, THE_MONEY_SHOT, BOUNDED_INTELLIGENCE_PAPER, BOUNDED_DRIFT_FRAMEWORK

---

## Session 2 — "2657+" Sweep (13 files, ~30 edits)

These files still reference "2657+ tests" and/or "254 scripts":

| # | File | Issues | Edits needed |
|---|------|--------|-------------|
| 1 | `docs/ANTHROPIC_REPORT.md` | "254 scripts, 2657+ tests" × 6 | 6 |
| 2 | `docs/SUBSTRATE_INSIGHT.md` | "2657+ across 254" × 3 | 3 + re-anchor |
| 3 | `docs/SOLACE_OS_KERNEL.md` | "254/2657+" + internal inconsistency (also says 2690) | 2 |
| 4 | `docs/METHODOLOGY_AND_HUMAN_AGENCY.md` | "2657+ across 208+" + "254 files" | 2 |
| 5 | `docs/BOUNDED_SCIENCE_AGENT.md` | "2657+ across 254" | 1 |
| 6 | `docs/ONE_RED_BALLOON_PAPER.md` | "2657+ tests PASS" | 1 |
| 7 | `docs/GODELIAN_OBSERVER_PAPER.md` | "2657+ tests" | 1 |
| 8 | `docs/OUTREACH_SOCIAL_POSTS.md` | "2657+" social media ref | 1 |
| 9 | `docs/LOCAL_LLM_PLAN.md` | "2290+" | 1 |
| 10 | `docs/chunks/BOUNDED_INTELLIGENCE_PAPER/chunk_000.md` | "2657+" | regenerate from source |
| 11 | `docs/chunks/BOUNDED_INTELLIGENCE_PAPER/chunk_002.md` | "2657+" × 2 | regenerate from source |
| 12 | `docs/chunks/THE_GEOMETRIC_FOAM_PAPER/chunk_000.md` | "2657+" | regenerate from source |
| 13 | `docs/chunks/SOURCE_OF_TRUTH/readable/chunk_010.md` | "2200+", "227 scripts" | regenerate or manual |

**After edits:** Re-anchor all edited docs. Regenerate chunks for sources with chunk dirs.

---

## Session 3 — Readable Chunks + Stale Anchor Cleanup

1. **Readable chunks** (`docs/chunks/SOURCE_OF_TRUTH/readable/`): 11 files that are a
   separate human-readable split. Likely need full regeneration or deletion if redundant
   with the main chunks. Investigate the `split_context.py` readable mode.

2. **Orphaned .md.anchor.solace files**: Several docs have both `FOO.anchor.solace` AND
   `FOO.md.anchor.solace` — the double-extension variant is a naming bug from an earlier
   session. Audit and clean up.

3. **Anchor coverage**: Run `verify-anchor` on ALL docs. Any doc that was ever edited
   without re-anchoring has a broken chain. Fix systematically.

4. **AUTHOR.anchor.solace**: Missing `content_hash` field — structural issue.

---

## Session 4 — Large Unchunked Docs

23 docs exceed 20KB but have no chunk directory. Run `split_context.py scan` and
chunk the most critical:

| Priority | File | Size | Why |
|----------|------|------|-----|
| HIGH | SOLACE_OS_KERNEL.md | 51.6 KB | Core architecture doc |
| HIGH | THE_INVISIBLE_WALL_PAPER.md | 47.8 KB | Published paper |
| HIGH | THE_GEOMETRY_OF_TRUST_PAPER.md | 35.0 KB | Published paper |
| HIGH | THE_CONFIDENCE_CATASTROPHE.md | 33.1 KB | Published paper |
| MED | GEOMETRIC_BINARY_PAPER.md | 27.6 KB | Derivation chain |
| MED | TOE_COMPARISON_REPORT.md | 26.6 KB | Reference doc |
| MED | BIPI_UPDATE_ARCHITECTURE.md | 26.4 KB | Product architecture |
| MED | ONE_RED_BALLOON_PAPER.md | 26.3 KB | Published paper |
| MED | paper_fermion_triplicity.md | 26.1 KB | Published paper |
| LOW | Others (13 files, 20-25 KB each) | ~300 KB total | As time allows |

---

## Session 5 — Ground ~300 Hardcoded True Tests Across 60+ Scripts

**CRITICAL FINDING (Session 1 audit):** The orchestrator's 9 hardcoded `True` tests
were the tip of the iceberg. A full audit found **~300+ hardcoded `True` conditions
across 60+ gap scripts**. Same shadow space pattern — tests that say PASS without
computing anything.

Worst offenders (by % hardcoded):

| Script | Hardcoded/Total | % |
|--------|----------------|---|
| gap65_extended_pressure_d4.py | 14/26 | 54% |
| gap223_bounded_intelligence.py | 20/42 | 48% |
| gap152_qgp_edge_ratio.py | 13/30 | 43% |
| gap88_axiom_to_lagrangian.py | 11/26 | 42% |
| gap224_bounded_economics.py | 14/36 | 39% |
| gap136_fe_ni_hydrogenase_bridge.py | 15/47 | 32% |
| gap150_bounded_equilibrium_crossover.py | 16/53 | 30% |
| gap119_orchestrator_full_chain.py | 14/84 | 17% |

**Approach (same as gap133 fix):**
1. Replace with real computation (preferred)
2. Mark as THEOREM_CITED if referencing published proof not computable inline
3. Remove if it's a status label

**This is the biggest task.** Run full pipeline after each batch of fixes.
Prioritize DERIVED scripts over EXPLORATORY.

**Command to find them all:**
```bash
for f in gap*.py; do
  count=$(grep -c 'True,' "$f" 2>/dev/null); total=$(grep -c 'test(' "$f" 2>/dev/null)
  [ "$count" -gt 0 ] && [ "$total" -gt 0 ] && echo "$count/$total — $f"
done | sort -rn
```

---

## Session 6 — Derivation Chain Verification

Verify the compressed geometric binary and BiPi derivation chains:

1. **GEOMETRIC_BINARY_PAPER.md** — Check claims against gap scripts (gap139 compression
   protocol, gap190-191 Python absorption). Verify 5-step protocol numbers.

2. **BiPi product docs** (BIPI_UPDATE_ARCHITECTURE.md, BI_CHIP_ROADMAP.md, BI_ON_CHIP.md):
   Check that hardware specs, operation counts (24 = |S₄|), and performance claims
   trace back to verified gap script results.

3. **Solace OS docs** (SOLACE_OS_KERNEL.md): Verify dimensional security claims
   (d=4/d=7/d=11) against gap185-189 results.

4. **Domain modules** (BRT-engine/*.py): Verify law.py, religion.py, economics.py etc.
   reference correct constants from the truth library (gap177/178).

---

## Session 6 — Cross-Substrate Verification Docs

1. **prompts/grok_toe_verification_results.md**: "41/42 claims PASS" — verify the 1
   INCONCLUSIVE, check if it's since been resolved.

2. **prompts/CROSS_SUBSTRATE_VERIFICATION.md**: Verify claims about Claude, Grok,
   Copilot verification counts match current state.

3. **docs/VERIFICATION_REPORT_2026_03_17.md**: Point-in-time snapshot — mark as
   historical or update.

---

## Session 7+ — Pipeline & Continuous Verification

1. Run `--tier light` (222 scripts, ~40 min) with `--chunk 20 --resume` to get
   full test count and verify the "2690+" claim precisely.

2. Create a `scripts/verify_doc_consistency.py` that:
   - Counts gap*.py files
   - Runs quick pipeline and counts PASS
   - Greps all docs for numerical claims
   - Reports mismatches automatically
   This prevents future drift.

3. Add a pre-commit hook or CI step that runs doc consistency check.

---

## Rules for Future Sessions

1. **Every doc edit → re-anchor** (`python scripts/solace.py anchor docs/FILE.md`)
2. **Every chunk source edit → regenerate chunks** (`python scripts/split_context.py split`)
3. **Run integrity gate before every commit** (now auto-installs numpy)
4. **Never hardcode `True` in a test** — compute or don't claim
5. **Verify against public data** — PDG, Planck, CODATA, not internal consistency alone
6. **Update counts from the bottom up** — run `ls gap*.py | wc -l` first, then propagate
7. **This checklist is the manifest** — check items off, don't discover drift ad hoc
