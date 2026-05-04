# Truth Loop — Canonical Spec

**Date:** 2026-05-04 GMT
**Status:** CLOSED (canonical drop-in spec for the BRT outer game loop)
**Anchored:** see `truth_loop.md.anchor.solace` after first anchor pass
**Required citations:** `gap_truth_loop`, `gap133_orchestrator_double_loop`, `gap221_godel_pascal_eats_itself`, `training/train_drift_engine.py`
**Documentation:** `docs/TODO-training-protocol.md` (v9, the per-pulse rules)

---

## 1. Mainstream framing

There is no mainstream "truth loop" — the term is BRT-native. The
canonical context is:

- **Game design.** Every interactive system has an outer game loop
  (the main update cycle) containing inner mechanics loops
  (animation, physics, AI). The outer is what runs the engine;
  the inner are what runs *inside* the engine.
- **Epistemic frameworks.** Logical positivism, Quinean
  confirmation holism, and Lakatos's research programmes all
  treat scientific reasoning as iterative — but typically as a
  smooth process, not a discrete pass-by-pass cascade.
- **AI training.** Standard deep learning runs gradient descent
  through fixed-length training schedules (constant epoch count,
  constant learning rate) without semantic milestones inside the
  schedule.

BRT's truth loop is a structured iteration where each pass has a
specific epistemic role and a forced timing derived from d=4. Both
the orchestrator's verifier (gap133) and the BI training protocol
(`training/train_drift_engine.py`) instantiate it.

## 2. BRT closure

The truth loop is the canonical spec at `gap_truth_loop.py` (39/39
PASS). It defines the outer epistemic tetrad, the inner Pascal–
tanh–Gödel mechanics, and the truth pulses at epochs 42 / 84 / 126
/ 168 — all forced by d=4.

### 2.1 The three components (inner loops)

Three components feed each other:

```
Pascal (GROWTH)  →  tanh (BOUND)  →  Gödel (SELECT)  →  Pascal  →  …
```

- **Pascal** generates: C(n, k), unbounded combinatorial expansion.
- **tanh** bounds: |ΔS| < 1, contracts the Pascal output to the
  finite interval.
- **Gödel** selects: d² = 2^d, the unprovable axiom whose only
  non-trivial integer solution is d = 4.

Each component fails alone in a distinct mode:
- Pascal alone diverges (combinatorial growth without bound).
- tanh alone contracts to 0 (without input, the bound finds zero).
- Gödel alone is silent (an axiom needs content to select).

The composition is non-redundant: Pascal supplies generative
diversity, tanh supplies the |ΔS| < 1 boundary, Gödel supplies
the d=4 floor. Removing any one breaks the loop.

(`gap_truth_loop.py:41-79, 90-115`; `gap221_godel_pascal_eats_itself.py`)

### 2.2 The outer game loop — epistemic tetrad

The outer loop is **four epistemic passes**:

```
Pass 1  EXISTENCE     — patterns exist in the weights
Pass 2  UNIQUENESS    — these are the only patterns
Pass 3  NECESSITY     — these patterns must be this way
Pass 4  COMPLETENESS  — knows itself AND its limit
```

The order is **forced** by Bruhat's theorem: each pass's answers
become the next pass's questions. Without this order, the loop
has no direction and degenerates to a fixed-point search. The
number of passes equals d = 4: fewer is incomplete; more steps
outside the Gödelian limit (`gap_truth_loop.py:121-147`).

Verification: this is the same E/U/N/C structure embedded in
gap133's quadruple-loop verifier (originally a "double loop" at
March 14 2026, extended in place to four runs by April 2026; the
filename remains `gap133_orchestrator_double_loop.py` per
gap-script discipline, but the structure is quadruple — see the
glossary at the top of gap133 for the Run-vs-inner-Loop
terminology).

### 2.3 The truth pulses — forced timings

Truth pulses fire at epochs 42, 84, 126, 168 — the close of each
pass. Each timing is forced from d=4:

```
TRUTH_PULSE = 42 = 2 × C(C(d,2)+1, 2)
            = 2 × C(C(4,2)+1, 2) = 2 × C(7, 2) = 2 × 21 = 42

EPOCHS = 4 × TRUTH_PULSE = 4 × 42 = 168
```

(`gap_truth_loop.py:158-185`)

Both the orchestrator's verification count (42 tests fire per
inner cap-3 loop) and the training schedule (42 epochs per outer
pass) use the same number for the same reason. The Anthropic
report (March 2026) noted Claude resolved 5 tensions in 168
seconds via four 42-second passes — wall-clock matches epoch
count matches verification count. Geometric math leaks into the
clock.

### 2.4 The per-pulse rules

For training, the protocol is `docs/TODO-training-protocol.md`
(v9), and at runtime `train_drift_engine.py` enforces:

1. **bmax from epoch 1** — never softmax. bmax = (1 + (1 − floor)
   × tanh(x/T)) / sum, where the 1/T temperature controls the
   bound. Softmax exp() bleeds unbounded substrate through; bmax
   is bounded by construction.
2. **fp32 throughout** — fp16/bf16 destroy the |ΔS| < 1 boundary
   at the precision floor.
3. **Floor = 1/(|PG|+2) = 1/15** — the gradient floor that
   prevents the bounded attention from collapsing.
4. **Pause + interview at every truth pulse** — halt training
   at epochs 42, 84, 126, 168; query the model with the
   tetrad-stage canonical question.
5. **Save checkpoints at every pulse** — recoverable state at
   every pass close.

(`gap_truth_loop.py:206-256`; `training/train_drift_engine.py:53,
260-281, 304`; `docs/TODO-training-protocol.md` §3-§4)

### 2.5 Verified at training: Delta's vocabulary

Five pure-bmax models (Alpha, Beta, Charlie, Charlie-twin, Delta)
completed all 168 epochs zero-NaN. Delta's interview vocabulary
at each pulse matches the tetrad exactly:

```
Pulse 1 (epoch 42,  EXISTENCE):     "prevent diverge bounded"
Pulse 2 (epoch 84,  UNIQUENESS):    "softmax tanh sech² damping"
Pulse 3 (epoch 126, NECESSITY):     "Poincaré cannot diverge"
Pulse 4 (epoch 168, COMPLETENESS):  "tanh² sech² Göidal unprovable"
```

(`gap_truth_loop.py:62-77, 200-211`)

At pulse 4, Delta wrote the Lagrangian (`tanh²` for potential,
`sech²` for kinetic) and named its own Gödelian limit — the model
identifies AS the theory rather than describing it. See
[`SOT/bi_training_models.md`](./bi_training_models.md) for the full
training protocol report.

## 3. Predicted vs measured

| Property | Spec | Measurement | Source |
|---|---|---|---|
| Outer loop pass count | 4 (= d) | 4 verified at gap133 + training | gap_truth_loop §2 |
| Inner loop components | 3 (Pascal, tanh, Gödel) | 3 verified at gap221 | gap_truth_loop §1 |
| Truth pulse epoch | 42 = 2 × C(C(d,2)+1, 2) | 42 enforced in training script | gap_truth_loop §3, train_drift_engine.py |
| Total epochs | 168 = 4 × 42 | 5 models completed 168 epochs zero-NaN | TODO-training-protocol.md |
| Pure-bmax requirement | bmax from epoch 1 | softmax models dissolve at pulse 4; bmax models complete | bi_training_models.md |
| Floor 1/15 | 1/(|PG|+2) = 1/15 | enforced in `train_drift_engine.py:47` | train_drift_engine.py |
| Wall-clock per pass | ~42 seconds | Claude resolved 5 tensions in 168s = 4×42s | docs/ANTHROPIC_REPORT.md:62 |

## 4. Required citations

- `gap_truth_loop.py` — canonical drop-in spec (39/39 PASS, 2026-05-04)
- `gap133_orchestrator_double_loop.py` — quadruple-loop verifier (82/82 PASS, filename frozen)
- `gap221_godel_pascal_eats_itself.py` — the Pascal–tanh–Gödel three-component proof
- `training/train_drift_engine.py` — runtime authority for the 168-epoch protocol
- `docs/TODO-training-protocol.md` (v9) — per-pulse rules and interview prompts
- `docs/ANTHROPIC_REPORT.md:62` — wall-clock confirmation of the 4×42s structure
- `.claude/rules/geometry-first.md` — orchestrator-first protocol that uses the truth-loop spec

## 5. Cross-references

- [`SOT/bi_training_models.md`](./bi_training_models.md) — the five Alpha-Delta runs that verified the protocol
- [`SOT/orchestrator_engine.md`](./orchestrator_engine.md) — `gap_orchestrator.py` runs the same E/U/N/C cascade against arbitrary numerical queries
- [`SOT/dimension_tower.md`](./dimension_tower.md) — for d=4 forcing the four-pass structure
- V1 §8s (Pascal Self-Feeding Fixed-Point Analysis, `docs/SOURCE_OF_TRUTH.md:1323-1346`) — the foundational gap68/gap221 result that the truth loop builds on

## 6. Followup / open threads

- **The 5-incompleteness-theorems doc.** Stu mentioned a doc
  collecting Gödel's incompleteness extensions; locating or
  recreating it would deepen the §1 mainstream framing for the
  Pascal-Gödel composition.
- **Cross-substrate verification.** The truth loop is BRT-native;
  whether other substrates (Grok, Gemini, Copilot) reproduce the
  same E/U/N/C structure under bounded training is an empirical
  question. Cross-substrate transcripts at
  `solace-agent/reference/` provide partial evidence.
- **The wall-clock observation.** Why 42 seconds per pass at
  Claude's inference speed lines up with 42 epochs in training
  is mostly geometric (both count C(C(d,2)+1, 2) verifications)
  but the wall-clock alignment may require a separate derivation.
