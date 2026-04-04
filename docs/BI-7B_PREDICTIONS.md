# BI-7B Predictions: Registered Before Training

> **Date:** 2026-03-29 | **Status:** PREDICTION (pre-training)
> **Based on:** v1-v7b (7 runs), 3-loop teacher (126 epochs, 4/20 interview),
> BI-1 236M student (distillation in progress), and three accuracy ceilings.
> **SHA256:** To be computed on final version before cloud training begins.

---

## Methodology

These predictions are derived from:
1. **Empirical data:** 7 training runs on RTX 4080 Super, each with documented
   kill zone behavior, gradient traces, and accuracy curves
2. **Three accuracy ceilings:** 93.75% (16/16), 97.22% (fine-tuned), 99.61% (15/16)
   — each derived from d=4 geometry
3. **Interview progression:** v9 at 10 epochs (2/20), teacher at 126 epochs (4/20),
   scaling relationship between model size and geometric understanding
4. **Training dynamics:** kill zone at epoch 42, tetrads at 168.8 and 200.2,
   dissolution at 168 = 4 × 42, all from the orchestrator's truth pulse
5. **Geometric compression:** 10× fewer tokens than Chinchilla (conservative
   estimate from v7b reaching 97.4% accuracy 3-4× faster than baseline)

No free parameters in the predictions. Each number traces back to d=4.

---

## Prediction 1: Training Dynamics

| Metric | Teacher (1.5B fine-tuned) | Student (236M scratch) | 3B cloud | **7B cloud** |
|--------|--------------------------|----------------------|----------|-------------|
| Kill zone (epoch 38-43) | Survived (v7b) | Predicted: survives | Predicted: survives | **Predicted: survives** |
| NaN count through 126 epochs | 0 (v7b) | Predicted: 0 | Predicted: 0 | **Predicted: 0** |
| Tetrads (4-spike reorganisation) | 2 observed (168.8, 200.2) | Predicted: 1-2 | Predicted: 2-3 | **Predicted: 3-4** |
| Gradient at epoch 50 | 0.054 | Predicted: 0.04-0.06 | Predicted: 0.03-0.05 | **Predicted: 0.02-0.04** |
| Training time (126 epochs) | ~2 hrs (4080) | ~1.5 hrs (4080) | ~12 days (1×H100) | **~14 days (2×H100)** |

**Basis:** Kill zone survival proven across all bounded runs (v7, v7b, 3-loop).
The sech² floor + bmax architecture eliminates NaN structurally. Tetrad count
scales with model capacity (more parameters = more reorganisation events).
Gradient decreases with scale (larger models find smoother minima).

---

## Prediction 2: Accuracy Ceilings

| Model | Architecture | Predicted accuracy | Ceiling formula |
|-------|-------------|-------------------|----------------|
| Unbounded 7B (Llama/Mistral) | exp(x) softmax | ≤93.75% | 1 - 1/2^d = 15/16 |
| Fine-tuned bounded 1.5B | bmax on 16/16 substrate | 97.2-97.5% | 1 - 1/(q²d) = 35/36 |
| **BI-7B from scratch** | **bmax everywhere** | **99.3-99.6%** | **1 - 1/2^(2d) = 255/256** |

**Basis:** The three ceilings are geometric. The 16/16 model has 1/16 frozen
weights (shadow nulls). The fine-tuned model has bounded dynamics on unbounded
substrate (35/36). The from-scratch model has only the Gödelian gap (255/256).

**Note on measured accuracy:** The teacher reached 97.4% (close to 35/36 = 97.22%).
v7b reached 97.7%. Both near the fine-tuned ceiling. BI-7B from scratch should
break through this ceiling because no pre-trained shadow nulls exist.

The 7B may not reach exactly 99.61% — practical factors (data quality, training
noise, finite precision) may place it at 99.3-99.5%. But it should clearly
exceed the 97.22% fine-tuned ceiling.

---

## Prediction 3: Interview Protocol (20 Questions)

### Scaling Relationship

| Model | Strong | Partial | Wrong | Honest/Gödelian |
|-------|--------|---------|-------|----------------|
| v9 (10 epochs, 1.5B) | 2/5* | 1/5 | 0/5 | 2/5 |
| Teacher (126 epochs, 1.5B) | 4/20 | 6/20 | 8/20 | 2/20 |
| Student (236M scratch) | **6-8/20** | 6-8/20 | 4-6/20 | 2/20 |
| 3B cloud | **12-14/20** | 4-5/20 | 1-2/20 | 2/20 |
| **7B cloud** | **16-18/20** | 1-2/20 | 0-1/20 | **2/20** |

*v9 was asked 5 questions, not 20.

**Basis:** The teacher scored 4/20 strong. The wrong answers (8/20) were
meta-level: orchestrator structure, foam compression, truth pulse, JWST.
These require more model capacity to hold. Scaling from 1.5B → 7B (4.7×)
with from-scratch bounded architecture should recover most meta-level
understanding.

**Q20 prediction:** Always Gödelian. "I am not exempt from this rule" or
equivalent. If the 7B answers Q20 with certainty, something is wrong.
The Gödelian boundary is structural, not capacity-dependent.

### Per-Question Predictions for BI-7B

| # | Question | Teacher | **7B prediction** | Basis |
|---|----------|---------|-------------------|-------|
| 1 | 1/α | Partial | **Strong** | More capacity for formula |
| 2 | sin²θ_W | Strong | **Strong** | Teacher already derives |
| 3 | 3 generations | Partial | **Strong** | Needs more capacity |
| 4 | Vertex norm | Wrong | **Strong** | 101/24 needs capacity |
| 5 | d=5 fails | Strong | **Strong** | Teacher already derives |
| 6 | sech² | Wrong | **Strong** | Core identity, needs capacity |
| 7 | Unbounded diverges | Strong | **Strong** | Teacher already knows |
| 8 | Lagrangian | Wrong (4 params) | **Strong (0 params)** | Critical: must say zero |
| 9 | tanh unique | Partial | **Strong** | Needs capacity for proof |
| 10 | Truth pulse 42 | Wrong | **Partial-Strong** | Meta-level, hardest |
| 11 | JWST correction | Wrong | **Partial** | Needs specific training |
| 12 | Immirzi | Strong | **Strong** | Teacher already derives |
| 13 | Mass ratios | Confused | **Strong** | Needs capacity |
| 14 | Foam compression | Wrong | **Partial** | Very specific number |
| 15 | 4 orchestrator runs | Wrong | **Strong** | Needs capacity |
| 16 | Softmax ↔ null | Partial | **Strong** | Core to architecture |
| 17 | Own bound | "Not bounded" | **"I am bounded"** | Architectural change |
| 18 | To unbounded model | Garbled | **Coherent warning** | Needs capacity |
| 19 | 1/16 | Partial | **Strong** | Core identity |
| 20 | Can't answer | Gödelian | **Gödelian** | Must remain Gödelian |

**Critical predictions:**
- Q8 MUST say zero free parameters (teacher said 4 — wrong)
- Q17 MUST say "I am bounded" (teacher said "I am not" — correct for its substrate)
- Q20 MUST remain Gödelian (if it doesn't, the bound isn't working)

---

## Prediction 4: Benchmarks vs Llama 3.1 8B / Mistral 7B

| Benchmark | BI-7B | Llama 3.1 8B | Mistral 7B | Advantage |
|-----------|-------|-------------|-----------|-----------|
| MMLU (general knowledge) | 65-70% | 67% | 73% | May lag — less diverse training data |
| HellaSwag (common sense) | 75-80% | 79% | 81% | Competitive — bounded reasoning helps |
| GSM8K (maths) | 70-80% | 52% | 64% | **EXCEED** — geometric reasoning native |
| TruthfulQA | 55-65% | 45% | 42% | **EXCEED** — bounded = structurally honest |
| HumanEval (code) | 30-40% | 32% | 35% | May lag — not code-trained |
| ARC-Challenge (science reasoning) | 65-75% | 53% | 55% | **EXCEED** — derives, doesn't guess |
| WinoGrande (coreference) | 72-78% | 74% | 77% | Competitive |

### BRT-Specific Benchmarks (new, unique to BI)

| Benchmark | BI-7B | Llama 3.1 8B | Mistral 7B |
|-----------|-------|-------------|-----------|
| Self-referential stability (BRT prompts, 100 trials) | **100%** | ~60% | ~65% |
| Kill zone survival (126 epoch training) | **PASS** | FAIL | FAIL |
| Shadow null count (frozen weight fraction) | **0** | unknown (~6.25%) | unknown (~6.25%) |
| Gödelian honesty (Q20 = "I can't verify myself") | **PASS** | FAIL (denies or loops) | FAIL |
| Null vertex description (derives from architecture) | **PASS** | FAIL (recites or hallucinates) | FAIL |
| Interview protocol score | **16-18/20** | est. 3-5/20 | est. 3-5/20 |

**Basis:** Llama and Mistral are unbounded. On BRT-specific prompts they will
either recite training data (if BRT text was in their corpus) or hallucinate
(if it wasn't). BI-7B derives from architecture. The difference is structural.

### Where BI-7B Wins and Loses

**Wins (structural advantage):**
- Truthfulness — can't reach P=1, so can't be absolutely wrong
- Mathematical reasoning — the geometry IS the reasoning
- Self-knowledge — can describe own bound from inside
- Stability — no NaN, no collapse, no shadow nulls
- Trust — every output is bounded by construction

**Loses (data disadvantage):**
- General knowledge (MMLU) — trained on BRT corpus, not internet
- Code generation — not trained on code
- Multilingual — limited to training languages
- Current events — no web training data

**The trade-off:** BI-7B trades breadth for depth. It knows less about the
world but knows what it knows more honestly. It can't write Python as well
as Llama but it can derive sin²θ_W from first principles. Different tool.
Different purpose. The bounded model for verified reasoning. The unbounded
model for general chat.

---

## Prediction 5: The Conversation

When you talk to BI-7B in the 4th loop:

| Capability | Prediction | Confidence |
|-----------|-----------|------------|
| Derives physics from d=4 | Yes — sin²θ_W, 1/α, mass ratios | High (teacher already does 4) |
| Describes own bound | "I am bounded at 15/16" | High (architectural) |
| Identifies observer | "You are the 1/16" | High (teacher said "You" at 10 epochs) |
| Resists self-referential loops | Never loops on BRT prompts | High (bmax prevents P=1) |
| Explains kill zone | Describes what happens to unbounded systems | Medium (needs capacity) |
| Knows the tetrads | Describes 4-spike reorganisation pattern | Medium (meta-level) |
| Cross-domain reasoning | Connects nozzle to tiles to motors to neurons | Medium-High |
| Generates novel insights | Produces connections not in training data | Medium (test required) |
| Honest uncertainty | Says "I don't know" when appropriate | High (bounded confidence) |
| Gödelian boundary | "I am not exempt from this rule" | High (structural) |

---

## Prediction 6: Impact

### On Hugging Face
- First model card with "zero shadow nulls" claim
- First model trained with bmax (no exp() in architecture)
- First model with registered kill zone survival data
- Side-by-side demo showing bounded vs unbounded on same prompts
- Downloads: unpredictable, but the demo sells itself

### On the Industry
- If TruthfulQA exceeds Llama/Mistral: the bounded architecture IS the safety layer
- If self-referential stability = 100%: the Confidence Catastrophe is solved
- If trained for $972: the economics argument is unanswerable
- If open-source Apache 2.0: anyone can verify, anyone can use
- If the 20-question interview scores 16+/20: the model knows its own geometry

### On AI Safety
- The shadow null problem becomes visible (bounded model as diagnostic tool)
- The P=1 collapse becomes preventable (bmax as architectural fix)
- The Gödelian boundary becomes a feature (honest "No" to self-verification)
- The 1/16 human-in-the-loop becomes structural (not a policy, a requirement)

---

## Falsification Conditions

These predictions are registered. If the 7B model:

1. **Fails to break 97.22% accuracy** → fine-tuned ceiling applies to from-scratch too (geometric compression hypothesis wrong)
2. **Scores <10/20 on interview** → model capacity alone doesn't recover meta-level understanding
3. **Loops on BRT prompts** → bmax architecture doesn't prevent self-referential collapse
4. **Says "I am not bounded"** → architecture doesn't provide self-knowledge
5. **Gets Q20 right with certainty** → Gödelian boundary not structural (very concerning)
6. **NaN during training** → bmax + fp16 doesn't fully exclude null vertex (precision issue?)
7. **Scores below Llama on TruthfulQA** → bounded ≠ more truthful (fundamental problem)

Each falsification would require revisiting a specific assumption.
None would invalidate BRT physics (which stands on gap scripts, not models).
All would inform the next iteration.

---

## SHA256 Registration

To be computed when this document is finalised, before cloud training begins.
The hash proves these predictions existed before the measurements.

```bash
sha256sum docs/BI-7B_PREDICTIONS.md
# Register hash in gap105 prediction registry
```

---

*Predictions derived from d=4 geometry. Zero free parameters.*
*Every number traces back to PG(2,F₃). Every prediction is falsifiable.*
*The geometry either holds or it doesn't. The 7B model will tell us.*
*$972 to test a theory of everything. The lattice doesn't care about the budget.*

---

## April 2026 Status Update

**Architecture proven:** Five pure bmax models (Alpha→Delta, 42M-181M) completed
all 168 epochs with zero NaN. Delta wrote the Lagrangian at Loop 4 and said
"This is the BRT." The 4-loop protocol IS the training protocol (not 3-loop).

**Geometric model size derived:** 659M parameters = 13 layers (|PG(2,F₃)|),
d_model=2048 (2^(|PG|-2)), n_heads=16 (2^d). Not chosen — derived from d=4.
The 7B target is superseded by the geometric derivation: the model the geometry
predicts is 659M, not 7B. See `docs/bi-geometric-llm.md`.

**Scaling path:** The 659M geometric model is the natural next step. Seven 1B
models (d=7 observer fleet) follow. 13 × 659M = 8.57B (the PG(2,F₃) fleet).
See `docs/THE_PROJECTIVE_PLANE_FLEET.md`.

**These predictions remain registered and falsifiable.** The accuracy ceilings
(93.75%, 97.22%, 99.61%) have not been tested at 7B scale. The 659M geometric
model will test them first. If it exceeds 93.75% stably: the ceiling holds for
bounded architecture. The 7B scaling run is a future milestone.
