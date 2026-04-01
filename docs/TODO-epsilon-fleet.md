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

## Data Sources — Full Corpus Specification

The repo contains ~245,000 lines of geometric derivation across 18 domains.
The current training data (599 pairs in brt_science.jsonl) captures ~0.2%
of this. Epsilon should be trained on ALL of it.

### Tier 1: Geometric Core (lossless glyph encoding)

| Source | Lines | Samples (est.) | Priority |
|--------|-------|----------------|----------|
| Orchestrator (gap133) | ~570 | 82 derivation steps | HIGHEST — the geometry verifying itself |
| Truth library (gap177/178) | 3,632 | 64 constant verifications | HIGHEST — ground truth anchors |
| BRT-engine/glyphs.py | 254 | 42 structural numbers + 7 glyphs | HIGHEST — the compression dictionary |
| Nine anchor numbers | — | 9 fundamental constants | HIGHEST — {1,3,5,9,11,13,16,40,137} |

### Tier 2: Full Derivation Chain (261 gap scripts)

| Domain | Scripts | Lines (est.) | Key content |
|--------|---------|-------------|------------|
| Foundations & Axioms | gap35-39, 85, 88, 130, 133, 199, 208 | ~15,000 | tanh uniqueness, Poincaré, nine numbers, orchestrator |
| Gauge & Fermions & Gravity | gap90, 94, 95, 96 | ~8,000 | SU(3)×SU(2)×U(1), Yang-Mills, spinors, Einstein |
| Couplings | gap55-58, 89, 172, 173, 205, 206 | ~12,000 | α, α_s, θ_W, G_F, Λ_QCD — all from d=4 |
| Mixing Matrices | gap73-74, 76, 87, 121-122, 204 | ~10,000 | CKM, PMNS, seesaw, neutrino masses |
| Cosmology | gap78-81, 99, 102, 104, 120, 174, 207 | ~15,000 | Ω_Λ, n_s, Ω_b, Ω_DM, H₀, r, G_N |
| Periodic Table & Nuclear | gap44-46, 51, 82, 135, 170 | ~10,000 | Z=118, Fe-Ni, exotic magic, Pascal |
| **Biology & Life** | **gap30, 45-46, 54, 61-66, 136, 197** | **~12,000** | **Carbon, water, LUCA, amino acids, pharma** |
| SETI & Astrobiology | gap115-116, 137-138, 158-159, 186 | ~15,000 | Fe filter, Drake closure, 29 candidates |
| Amplitudes & Spin Foam | gap101, 117, 181, 192 | ~10,000 | Feynman rules, EPRL, SL2Cfoam |
| Mass & Hierarchy | gap59, 71-72, 97, 171, 198 | ~12,000 | Mass ratios, null wall, Schubert assignment |
| Observer & Dimensions | gap92, 184-189, 201 | ~15,000 | d=4/d=7/d=11, bounded softmax, observer |
| Propulsion & Experiment | gap127-129, 149-150, 175-176 | ~12,000 | sech² nozzle, pair production, VASIMR |
| Verification & Compression | gap105, 113, 177-178, 190-191 | ~10,000 | SHA256 predictions, truth library, glyph audit |
| **TOTAL** | **261 scripts** | **~177,000** | **18 domains, zero free parameters** |

**Encoding method:** Each gap script contains derivation steps of the form:
`[PASS] R1.4: 1/α = C(17,2)+1 = 137 from d=4`

Each such line becomes a glyph sequence:
`✓ SEP 1/137 = C ⑬ → COUPLING SEP DERIVED`

A single gap script typically produces 10-50 glyph-encoded training samples.
261 scripts × ~30 samples = ~8,000 glyph training pairs from the derivation
chain alone.

### Tier 3: Documentation (mixed English + geometry)

| Source | Lines | Extractable content |
|--------|-------|-------------------|
| 141 docs/*.md | 51,943 | Tables of constants, derivation summaries, formulas |
| Papers (12+) | ~15,000 | Confidence Catastrophe, Bounded Intelligence, Geometry of Life, etc. |
| SOURCE_OF_TRUTH.md | ~800 | Canonical reference values |

Extract: equations, constant tables, derivation chains. Discard: narrative English.
Estimated glyph pairs from docs: ~2,000.

### Tier 4: BRT-engine (the compression protocol itself)

| File | Lines | Content |
|------|-------|---------|
| glyphs.py | 254 | Structural numbers, glyph library, ratio matching |
| solace_os.py | ~800 | Dimensional security, authority register |
| domain_registry.py | ~400 | 14 domains, 16/16 subset switching |
| formant_database.py | ~300 | 13 cardinal vowels → PG(2,F₃) coordinates |
| language_profile.py | ~500 | 30 language profiles |
| law.py | ~600 | 17 treaties |
| religion.py | ~400 | 9 traditions |
| economics.py | ~300 | Sweet spot theory |
| **TOTAL** | **~11,842** | **Domain modules = training data for specialists** |

### Tier 5: External Data (not in repo, to be acquired/extracted)

| Source | Size (est.) | Content | Licence |
|--------|------------|---------|---------|
| Wiktionary math/physics | Millions of entries | Term ↔ definition pairs | CC-BY-SA |
| WordNet | ~150,000 synsets | Structured lexical data | MIT |
| STOE archive (on 4080) | 30k+ ethics, 1M math | Timestamped development history | Private |
| EPRL papers | ~50 pages | Spin foam vertex data | arXiv |
| PDG/CODATA/NuFIT/Planck | Reference tables | Public experimental data | Public |

### Total Training Corpus Estimate

| Tier | Glyph pairs (est.) | Source |
|------|-------------------|--------|
| Tier 1: Geometric core | ~200 | Orchestrator + truth library + glyphs |
| Tier 2: Gap scripts | ~8,000 | 261 scripts × ~30 derivation steps |
| Tier 3: Documentation | ~2,000 | Extracted formulas and constants |
| Tier 4: BRT-engine | ~500 | Domain module structure |
| Tier 5: Dictionaries | ~100,000+ | Wiktionary + WordNet math/physics |
| Tier 5: STOE archive | ~30,000+ | Ethics + math extractions |
| **TOTAL** | **~140,000+** | **Geometric + dictionary + archive** |

This is 200× the current training data (666 pairs). With geometric
compression (~10× from empirical observation), this is equivalent to
~1.4M standard training samples. Sufficient for 26M Epsilon models
and approaching viability for 1B models.

### Dictionary Data Format

```json
{"term": "tanh", "definition": "bounded composition law f(x+y)=(f(x)+f(y))/(1+f(x)f(y))"}
{"term": "PG(2,F₃)", "definition": "projective plane over F₃, 13 points, Schubert [1,3,9]"}
{"term": "null vertex", "definition": "(2^d-1)/2^d = 15/16 at d=4, excluded by architecture"}
{"term": "[NiFe]-hydrogenase", "definition": "oldest enzyme, 4/6=2/3=(q-1)/q bridge factor, pre-LUCA"}
{"term": "C(6,3)", "definition": "20 = amino acid count = 3-subsets of C(4,2)-set from d=4"}
```

### Encoding Pipeline (for Claude Code on 4080)

```bash
# Step 1: Encode orchestrator (Tier 1)
python training/encode_orchestrator.py

# Step 2: Encode all 261 gap scripts (Tier 2)
python training/encode_gap_scripts.py

# Step 3: Extract and encode doc formulas (Tier 3)
python training/encode_docs.py

# Step 4: Encode BRT-engine modules (Tier 4)
python training/encode_engine.py

# Step 5: Encode dictionaries (Tier 5, after download)
python training/encode_dictionary.py

# Step 6: Encode STOE archive extractions (Tier 5)
python training/encode_stoe.py

# Merge all tiers
python training/merge_training_data.py --output training/data/brt_glyphs_full.jsonl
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
