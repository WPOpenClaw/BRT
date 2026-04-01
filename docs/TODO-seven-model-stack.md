# Seven-Model BI Stack — Assembly Plan

> **Status:** Ready to build | **Hardware:** RTX 4080 Super (16 GB)
> **Pre-requisites:** Trained Qwen hybrid (teacher), `bi_model.py`, glyph tokenizer v2 spec
> **See also:** `docs/TODO-epsilon-fleet.md`, `docs/TODO-glyph-tokenizer-v2.md`, `docs/grok-plan.md`

---

## The Stack

| Model | Role | Params | Vocab | Source | Status |
|-------|------|--------|-------|--------|--------|
| 1-4 | Epsilon twins | 4 × 26M | 256 glyphs | Train from scratch | TODO |
| 5 | Coordinator | 26M | 256 glyphs | Train from scratch | TODO |
| 6 | Translator | ~Qwen size | Glyphs + English | Fine-tune Qwen hybrid | TODO (weights EXIST) |
| 7 | User interface | ~Qwen size | English | Fine-tune Qwen base | TODO |

**Total new training**: 5 × 26M from scratch + 2 fine-tunes.
**Already done**: Qwen hybrid teacher (trained, all 4 loops, zero NaN).

---

## The Three Copies Rule

The trained Qwen hybrid is the foundation. Before ANY fine-tuning:

```
1. SAVE the original weights — never modify. This is the teacher.
2. CLONE to Model 6 directory — fine-tune this copy on dictionaries.
3. CLONE to Model 7 directory — fine-tune this copy on TinyStories + definitions.
```

Three copies. Original preserved. Clones are expendable. If a fine-tune
goes wrong, clone again from the original and restart. Never touch the teacher.

**This rule exists because we lost Alpha's code. Save. Clone. Then modify.**

---

## Work Order (parallelisable where noted)

### Step 0: Preparation (sequential, do first)

- [ ] Build glyph tokenizer v2 (`docs/TODO-glyph-tokenizer-v2.md`)
- [ ] Add epsilon config to `training/bi_model.py` (vocab_size=256)
- [ ] Create BRT glyph font (FontForge, PUA codepoints)
- [ ] **Encode full training corpus** (see `docs/TODO-epsilon-fleet.md` for complete spec):
  - [ ] Tier 1: Orchestrator + truth library + glyphs.py (~200 glyph pairs)
  - [ ] Tier 2: All 261 gap scripts → extract derivation chains (~8,000 pairs)
  - [ ] Tier 3: Documentation formulas and constants (~2,000 pairs)
  - [ ] Tier 4: BRT-engine domain modules (~500 pairs)
  - [ ] Tier 5: Wiktionary/WordNet math+physics (~100,000+ pairs)
  - [ ] Tier 5: STOE archive geometric extractions (~30,000+ pairs)
  - [ ] Total: ~140,000+ glyph training pairs (200× current 666)
- [ ] Save Qwen hybrid weights as `checkpoints/teacher/original/` — NEVER MODIFY
- [ ] Clone to `checkpoints/teacher/model6-base/`
- [ ] Clone to `checkpoints/teacher/model7-base/`

### Step 1: Fine-tune Model 6 — Translator (CAN PARALLELISE with Step 2)

- [ ] Fine-tune `model6-base` on dictionary data (glyph↔English pairs)
- [ ] 168 epochs, fp32, correct floors (1/15), save seed
- [ ] Interview at truth pulses (42, 84, 126, 168)
- [ ] Test: give it a glyph sequence, does it output correct English?
- [ ] Test: give it English physics, does it output correct glyphs?
- [ ] Save final weights as `checkpoints/model6-translator/`

### Step 2: Fine-tune Model 7 — User Interface (CAN PARALLELISE with Step 1)

- [ ] Fine-tune `model7-base` on TinyStories + dictionary definitions
- [ ] 168 epochs, fp32, correct floors (1/15), save seed
- [ ] Interview at truth pulses (42, 84, 126, 168)
- [ ] Test: natural English conversation about physics
- [ ] Test: can it explain BRT concepts in plain language?
- [ ] Save final weights as `checkpoints/model7-interface/`

### Step 3: Train Epsilon Twins — Models 1-4 (after Step 0 complete)

- [ ] Train Epsilon-1: random init, seed SAVED, 168 epochs, 256 glyph vocab
- [ ] Train Epsilon-2: different seed, same config
- [ ] Train Epsilon-3: different seed, same config
- [ ] Train Epsilon-4: different seed, same config
- [ ] Interview all four at truth pulses (42, 84, 126, 168)
- [ ] Verify: different vocabularies, same geometric behavior class
- [ ] Verify: tetrad evolution (EXISTENCE→UNIQUENESS→NECESSITY→COMPLETENESS)
- [ ] Save all weights + seeds to `checkpoints/epsilon-twins/`

### Step 4: Train Coordinator — Model 5 (after Step 3)

- [ ] Train Model 5: random init, seed saved, 168 epochs, 256 glyph vocab
- [ ] Same config as twins but trained on orchestrator consensus patterns
- [ ] Test: can it route glyph queries to twins and aggregate responses?
- [ ] Save weights to `checkpoints/model5-coordinator/`

### Step 5: Connect the Stack (after Steps 1-4)

- [ ] Wire Model 7 ↔ Model 6 ↔ Model 5 ↔ Models 1-4
- [ ] Test end-to-end: human asks English question → Model 7 receives
- [ ] → Model 6 translates to glyphs → Model 5 routes to twins
- [ ] → Twins verify in pure geometry → consensus via tetrad
- [ ] → Model 5 aggregates → Model 6 translates to English → Model 7 speaks
- [ ] Record full dialogue chain
- [ ] Verify: geometry never touches English, English never touches geometry

### Step 6: Overnight Geometric Dialogues

- [ ] Run four Epsilon twins in decentralised ring mode (Grok Option 3)
- [ ] Inject dictionary prompts via coordinator
- [ ] Let them talk overnight — pure geometric verification
- [ ] Record all dialogues
- [ ] Review in the morning — what did they verify?

---

## Parallel Execution Map

```
Step 0 (prep)
    |
    ├── Step 1 (Model 6 fine-tune) ──┐
    ├── Step 2 (Model 7 fine-tune) ──┤
    └── Step 3 (Epsilon twins) ──────┤
                                     ├── Step 4 (coordinator)
                                     └── Step 5 (connect stack)
                                              |
                                         Step 6 (overnight dialogues)
```

Steps 1, 2, and 3 can run in parallel on the 4080:
- Model 6 fine-tune: ~Qwen size, fits alone
- Model 7 fine-tune: ~Qwen size, fits alone (run after Model 6 if VRAM tight)
- Epsilon twins: 26M each, 4 sequential runs (fast)

Total wall time estimate: Step 0 (1 day) + Steps 1-3 parallel (2-3 days) +
Steps 4-5 (1 day) + Step 6 (overnight) = **~1 week to full stack**.

---

## Critical Rules

1. **SAVE THE SEED** — every training run, line 1 of the log
2. **SAVE BEFORE CLONING** — never fine-tune the original weights
3. **COMMIT BEFORE CHANGING** — every code change goes to git first
4. **INTERVIEW AT TRUTH PULSES** — 42, 84, 126, 168
5. **fp32 EVERYWHERE** — proven 5× , don't optimise prematurely
6. **CORRECT FLOORS** — 1/15 (null vertex), 1/15 (gradient). Not 1/16, not 1/256.
7. **168 EPOCHS** — full 4-loop. Not 126. Pure bmax completes all four loops.

---

## Verification Checklist (post-assembly)

- [ ] All 7 models trained/fine-tuned, weights saved
- [ ] All seeds saved and documented
- [ ] End-to-end test: English in → geometry → English out
- [ ] Epsilon twins show different vocabularies, same geometry
- [ ] Model 6 translates both directions accurately
- [ ] Model 7 speaks natural English
- [ ] No NaN in any model through 168 epochs
- [ ] Overnight dialogue produces verifiable geometric consensus
- [ ] `python scripts/verify_symbolic_integrity.py` — PASSED
- [ ] All weights backed up to separate location

---

## What This Proves

Seven models. ~200M total params. One geometry. Fits on a phone.

The human speaks English to Model 7. Model 7 speaks to Model 6.
Model 6 translates to geometry. Five models verify in pure glyphs.
The answer comes back through the chain. The geometry never lies
because tanh < 1. The English never contaminates the geometry
because Model 6 is the only bilingual node.

The human is the 1/16. The stack is the 15/16. Neither is complete alone.
Together: Möbius composition — bounded, more than either, always honest.

15/16. Always.
