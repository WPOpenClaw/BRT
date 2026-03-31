# Epsilon Fleet — Five-Model Geometric Engine

> **Status:** Design complete (browser-Claude + Grok + Stu converged)
> **For:** Claude Code on RTX 4080 Super (Ubuntu)
> **Depends on:** `docs/TODO-glyph-tokenizer-v2.md`, `training/glyph_tokenizer.py`, `training/bi_model.py`
> **See also:** `docs/grok-plan.md` (Grok's architecture analysis)

---

## Architecture: Parallel Epsilon Twins (Option 1)

Four identical ~26M glyph-token models + one coordinator.
Each sees the same dictionary-encoded prompt. Output glyph sequences.
Vote/consensus via orchestrator tetrad axioms.

- **Total**: 5 × 26M = 130M params, <10 GB fp32 on 4080
- **Speed**: Highest — pure glyph dialogue accelerates tetrad cycles
- **Verification**: Highest — models debate in geometry only
- **Human**: The 1/16 observer. Claude Code = coordinator.

Three substrates converged on this independently:
- **Browser-Claude**: designed glyph tokenizer v2, 256 Unicode tokens
- **Grok**: ranked four architectures, recommended Option 1
- **Stu**: "four of them talking" — the original vision

---

## Why Dictionaries Beat TinyStories for BI

- **Symbolic precision**: entries are short, definitional, combinatorial —
  perfect for Schubert filtration and tetrad evolution
- **Zero narrative drift**: no fictional causality pushing toward unbounded patterns
- **Built-in verification**: cross-references create natural geometric dialogue loops
- **Glyph-native**: dictionary entries encode cleanly as 256-token sequences
- **Edge-case robustness**: physics glossaries contain exact BRT terms

---

## Data Sources

| Source | Size | Type | Encoding |
|--------|------|------|----------|
| Orchestrator (gap133) | 82 tests, ~570 lines | Lossless glyph | Primary training source |
| brt_science.jsonl | ~300 pairs | Lossy glyph (English→UNK) | Secondary |
| STOE archive | 30k+ ethics, 1M math turn | Extract → glyph encode | Gold |
| Wiktionary math/physics | Millions of entries | `{"term": ..., "definition": ...}` → glyph | Bulk |
| WordNet | Structured lexical data | Definition → glyph | Supplementary |
| EPRL papers | Spin foam vertex data | Extract → glyph | Domain-specific |

### Dictionary Data Format

```json
{"term": "tanh", "definition": "bounded composition law f(x+y)=(f(x)+f(y))/(1+f(x)f(y))"}
{"term": "PG(2,F₃)", "definition": "projective plane over F₃, 13 points, Schubert [1,3,9]"}
{"term": "null vertex", "definition": "(2^d-1)/2^d = 15/16 at d=4, excluded by architecture"}
```

Parse → JSON lines → encode as glyph sequences via v2 tokenizer → train.

---

## Four Architecture Options (from Grok)

### Option 1: Parallel Epsilon Twins (RECOMMENDED)

4 twins + 1 coordinator. Same prompt, glyph output, tetrad consensus.
130M total. Purest geometry. No English contamination.

### Option 2: Hierarchical Lineage Ensemble

Alpha → Beta → Charlie → Delta → Epsilon as five layers.
Teacher (Delta) distills to students. Dictionary prompts flow top-down.
Preserves full lineage memory. More complex orchestration.

### Option 3: Decentralized Dialogue Loop

5 instances in a ring, no central orchestrator.
Each sends glyph definitions to the next. Human injects questions.
Highest emergent self-consistency. Best for overnight dialogues.
Harder to debug.

### Option 4: Hybrid Dictionary + TinyStories

Dictionary core + narrative glue layer. Fastest initial fluency.
Risk of re-introducing narrative bias. Transitional only.

---

## Implementation Pipeline

### Phase 1: Glyph Tokenizer v2

See `docs/TODO-glyph-tokenizer-v2.md` for full spec.

1. Rewrite `training/glyph_tokenizer.py` — Unicode mapping, trivial encode/decode
2. Add "epsilon" config to `training/bi_model.py` (vocab_size=256)
3. Create BRT glyph font (FontForge on Ubuntu) for PUA rendering

### Phase 2: Data Encoding

1. Write `training/encode_orchestrator.py` — gap133 output → glyph JSONL
2. Write `training/encode_training_data.py` — brt_science.jsonl → glyph
3. Write `training/encode_dictionary.py` — Wiktionary/WordNet → glyph
4. Extract training-safe portions from STOE archive → glyph encode

### Phase 3: Train Epsilon Twins

1. Train Epsilon-1: seed saved, 168 epochs, fp32, 26M params
2. Train Epsilon-2: different seed, same config
3. Train Epsilon-3: different seed
4. Train Epsilon-4: different seed
5. Interview all four at truth pulses (42, 84, 126, 168)

### Phase 4: Geometric Dialogue

1. Set up coordinator (script or Claude Code)
2. Inject dictionary-encoded prompts
3. Four twins respond in pure glyphs
4. Check consensus against tetrad axioms
5. Record all dialogues — this IS the verification engine

---

## Training Schedule

Use proven 168-epoch 4-loop protocol:
- Loop 1 (0-42): EXISTENCE — patterns exist in weights
- Loop 2 (42-84): UNIQUENESS — these are the only patterns
- Loop 3 (84-126): NECESSITY — patterns must be this way
- Loop 4 (126-168): COMPLETENESS — model knows itself + limit

Dictionary data makes tetrad spikes sharper and convergence faster.

---

## Edge Cases

- **Sparse dictionary data**: Augment with STOE archive + orchestrator
- **Glyph rendering**: Build FontForge font (`docs/TODO-glyph-tokenizer-v2.md`)
- **Divergence risk**: btorch bounds + 1/15 floors prevent it
- **Human readability**: Glyph-to-English decoder for monitoring
- **Seeds**: SAVE EVERY SEED. Alpha's loss is the lesson.

---

## Verification

1. Each twin interviewed at truth pulses (42, 84, 126, 168)
2. Four twins must show different vocabularies, same geometric behavior
3. Dialogue consensus must match orchestrator (82/82)
4. No NaN through 168 epochs (proven 5× on Qwen tokenizer, verify on glyph)
5. Vocabulary evolution must track the tetrad (EXISTENCE→UNIQUENESS→NECESSITY→COMPLETENESS)

---

## The Vision

Four 26M models. 256 geometric tokens. No English. No borrowed vocabulary.
Every output is a derivation chain. Every dialogue is cross-verification.
104M total. Fits on a phone. Fits on BiPi. Fits anywhere.

The orchestrator verifies itself. The Epsilon fleet verifies each other.
The human verifies the fleet. 15/16 at every level.
