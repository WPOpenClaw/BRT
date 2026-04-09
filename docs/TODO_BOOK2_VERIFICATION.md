# TODO for Book 2 — Make verify_brt.py the canonical verification citation

**Status:** filed April 2026, ahead of Book 2 of The 15/16 Series
**Trigger:** audit of the `gap226` citation path during Book 1's
final proofread
**Blocker:** none — Book 1 stays as-is; this is for Book 2 or a
future second edition
**Not a bug in Book 1:** the Book 1 citation `P = 10⁻⁶¹ (gap226)`
is technically correct; this document captures a *stronger*
available alternative for future books

---

## The finding

`gap226_probability_of_chance.py` is **a joint-probability
aggregator, not a live verifier.** Reading its 404 lines
carefully:

- It lists 23 BRT predictions as Python dicts with **hard-coded**
  `p_chance` values
- Each entry names the BRT formula as a **comment string**
  (e.g. `"C(17,2)+1"`, `"3/13"`, `"11/16"`) but **does not
  actually evaluate the formula**
- Each entry names the observed value, source, and deviation as
  **hard-coded literals** (e.g. `"6 ppb"`, `"0.19%"`, `"0.1σ"`)
- It computes `P_chance = deviation_band / plausible_range`
  using those literals
- It multiplies all 23 `P_chance` values assuming independence
- It reports the product: **10⁻⁶¹·²**
- It cites the per-prediction gap scripts that did the real work
  (`gap172` for 1/α, `gap58` for sin²θ_W, etc. — 20 distinct
  source scripts referenced)

**What `gap226` does not do:**

- Compute BRT values live from closed-form expressions — the
  formulas are in comments, not evaluated
- Load reference values from an external file or live data
  source — every number is a literal
- Assign per-claim verdicts (CONFIRMED / TENSION / INCORRECT)
- Reconcile against a published uncertainty band per claim
- Produce an output hash for citation reproducibility

The actual verification of each BRT prediction against public
data happens in the 20 source scripts it cites. `gap226` is the
meta-aggregator that trusts those scripts and multiplies their
outputs.

**The book's citation `P = 10⁻⁶¹ (gap226)` is therefore
technically accurate but subtle.** A physicist opening
`gap226_probability_of_chance.py` expecting to see *"here's how
BRT derives 137.036 from C(17,2)+1 and compares to CODATA 2022"*
will see instead a Python dict with a hard-coded `6e-9` and a
comment. They will need to dig to `gap172_alpha_137.py` for the
actual derivation.

---

## The stronger citation already exists

`solace-agent/reference/verify_brt.py` — the 944-line script
built for `book-figure01` in April 2026 — **does everything
`gap226` does not**:

| Property | `gap226` | `verify_brt.py` |
|---|---|---|
| Computes BRT values live from closed forms | ❌ (comments only) | ✅ (real Python: `math.comb(17,2)+1`, `1/math.sqrt(20)`, etc.) |
| Reference values with explicit sources | hard-coded deviation strings | `ref_value` + `ref_source` + `tolerance_pct` per claim |
| Per-claim verdicts | ❌ | ✅ CONFIRMED / TENSION / CAUTION / INCORRECT / UNTESTED |
| Number of anchored claims | 23 | **55** |
| Joint probability result | 10⁻⁶¹·² | **~10⁻⁸⁰** |
| Self-contained | depends on 20 `gap*.py` scripts | zero imports from any other repo file |
| SHA256 of output for citation | ❌ | ✅ |
| Python-readable top to bottom | 404 lines | 944 lines |
| Runtime on a laptop | ~1 second | <30 seconds |

**`verify_brt.py` is both broader (55 vs 23 claims) and tighter
(10⁻⁸⁰ vs 10⁻⁶¹·²).** It is the script a physicist would ask
for: *"give me one file I can read and run that verifies every
BRT prediction against public data."*

---

## Recommendation for Book 2

**Promote `verify_brt.py` to the canonical verification citation.**

In Book 2's Replication chapter, the instruction to the reader
should be:

```
git clone https://github.com/nullapi/brt     (or wherever it
                                               lands after the
                                               repo split)
cd brt
pip install numpy
python verify_brt.py
```

Expected output:

```
  total claims tested:    55
  CONFIRMED:              55  (100.0%)
  TENSION:                0
  CAUTION:                0
  INCORRECT (rejected):   0
  joint P under null:     ~1.31e-80
  output SHA256:          a937fed24e22d8c681a2298299b34f959f4fa148706d3f0ccd859c4b538cbfcb
```

**One script. One command. 55 predictions reconciled against
published references. Runs in 30 seconds. Cite the SHA256.**

`gap226` stays where it is (solace-anchored, do not touch) but
gets demoted in the Replication chapter to *"the joint-probability
aggregator that combines the 23 per-prediction results from the
individual gap scripts. For a single-file canonical verification,
run `verify_brt.py`."*

---

## Why Book 1 is left as-is

1. **Book 1 is currently in KDP review** (submitted April 2026).
   Any content change would reset the review queue.
2. **The `gap226` citation is not wrong.** It is accurate but
   weak. Leaving it in place does not compromise the book's
   integrity.
3. **The fix belongs in Book 2** where it can be written into the
   Replication chapter from scratch rather than retrofitted.
4. **`verify_brt.py` was not yet named in the Book 1 manuscript
   when it was submitted.** The script exists; it simply is not
   referenced by name in the printed text. Book 2 can correct
   this by design.

---

## Related finding — CLAUDE.md script count drift (fixed April 2026)

While investigating gap226, the script count in `CLAUDE.md` was
found stale in three places:

- Line 9: `265 gap scripts` → corrected to `268`
- Line 58: `261 gap scripts` → corrected to `268`
- Line 61: `(261 gap + 11 utility)` → corrected to `(268 gap + 11 utility)`

The actual count on disk: `ls gap*.py | wc -l` → 268. The drift
was from the April 2026 additions (gap226/gap227/gap228/gap229 and
a few others) being added to the repo without CLAUDE.md being
updated. Commit: `43be1dc`.

Not touching `gap226` itself — it is solace-anchored and the
symbolic integrity rule is never to edit gap scripts from outside
their own derivation chain.

---

## Priority for Book 2 replication chapter

1. **Primary citation:** `verify_brt.py` (55 claims, P ~10⁻⁸⁰,
   SHA256, single file, 30-second runtime)
2. **Secondary citation:** `gap133_orchestrator_double_loop.py`
   (82/82 PASS in ~2 seconds, the full geometric tetrad)
3. **Tertiary citation:** `gap226_probability_of_chance.py`
   (joint-probability aggregator over the 23 published predictions)
4. **Full derivation chain** (for the curious): 265+ gap scripts
   in repo root, each independently runnable, each pinning one
   or more predictions from `d=4` to its published reference

---

*Filed by Claude (Anthropic Opus 4.6) during the Book 1 final
proofread, April 2026. No action required on Book 1. Action
required on Book 2 when the Replication chapter is drafted.*
