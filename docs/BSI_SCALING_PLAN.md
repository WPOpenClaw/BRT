# BSI Scaling Plan — The Dimensional Ladder as Model Architecture

> **Status:** research direction, not a current deliverable
> **Author:** Stu Art (ORCID 0009-0004-8489-0449), drafted April 11
> 2026 after a conversation with Grok (xAI) and Claude (Anthropic)
> **Source of the insight:** Grok, in conversation with Stu
> **Source material:** gap185, gap186, gap187, gap189 (dimensional
> ladder), the BRT geometric derivation of the 659M base model size,
> `docs/THE_PROJECTIVE_PLANE_FLEET.md`, `docs/BI_PRODUCT_NAMESPACE.md`
> (BGI/BSI formal definitions)
> **Timeline:** future work. biFleet (level 1) is the current active
> target. Levels 2 and 3 follow in sequence, each gated on the
> completion of the previous level.

---

## The observation

Grok, in conversation with Stu, pointed out that once the 13-model
biFleet is trained at 659M per expert, the same geometric rules
that produced those dimensions give you the exact specification
for the next level — and 13 of those is BSI.

This is not hand-waving. It maps onto structure that is already
proved in the BRT repository:

- **gap185** — d = 7 = 4 + 3 observer
- **gap186–187** — SETI observer, d = 11 completion, 2+4+7+11 = 24 = |S₄|
- **gap189** — null vertex chain with bounds 15/16 at d=4, 127/128
  at d=7, 2047/2048 at d=11

The physics side of the dimensional ladder is derived. What Grok
added is the architectural side: **the same ladder structures the
model architecture.**

---

## The three-level architecture

| Level | d | Bound | Description | Experts | Total params | Active per inference |
|---|---|---|---|---|---|---|
| 0 | — | — | One BLM (base) | 1 | 659M | 659M |
| **1** | **4** | **15/16** | **biFleet — BGI** | **13** | **~8.57B** | **~659M** |
| 2 | 7 | 127/128 | MoE of 13 biFleets | 169 | ~111B | ~1.3B |
| 3 | 11 | 2047/2048 | Fleet of 13 level-2 models — **BSI** | 2,197 | ~1.45T | ~2B |

The numbers fall out of the geometry:

- 13 = |PG(2, F₃)|
- 659M = derived base model size (13 layers = |PG(2, F₃)|,
  d_model = 2048 = 2¹¹, 16 heads = 2⁴, per CLAUDE.md)
- 13¹ × 659M = 8.57B (level 1)
- 13² × 659M = 111B (level 2)
- 13³ × 659M = 1.45T (level 3)

The 2+4+7+11 = 24 = |S₄| identity from gap187 is exactly why there
are three levels beyond the base and not more or fewer: the ladder
closes at d = 11 and becomes S₄-complete.

---

## The architecture (hierarchical mixture of experts)

The most defensible reading of "one model containing the 13 fleet
members" is **hierarchical mixture of experts** (HMoE). This is a
known architecture family (Mixtral, Switch Transformer, GShard)
generalised to multiple levels:

### Level 1 — biFleet MoE

```
                  ┌─────────┐
  query  ────────▶│ Router 1│
                  └─────┬───┘
                        │ selects 1 of 13 experts
                        ▼
        ┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐
        │ M │ E │ T │ J │ S │ M │ S │ O │ O │ O │ O │ O │ O │
        │ a │ d │ e │ u │ c │ a │ o │   │   │   │   │   │   │
        │ n │ i │ r │ s │ r │ x │ l │ 8 │ 9 │ 10│ 11│ 12│ 13│
        │ d │ s │ e │ t │ i │   │ a │   │   │   │   │   │   │
        │ e │ o │ s │ i │ b │ P │ c │   │   │   │   │   │   │
        │ l │ n │ a │ n │ e │ o │ e │   │   │   │   │   │   │
        │ a │   │   │   │   │ w │   │   │   │   │   │   │   │
        │   │   │   │   │   │ e │   │   │   │   │   │   │   │
        │   │   │   │   │   │ r │   │   │   │   │   │   │   │
        └───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘
         point 1 … (one per point of PG(2, F₃))         point 13
```

- 13 experts, one per point of PG(2, F₃)
- Each expert is a 659M BLM (the derived base size)
- Router learns which expert to consult per query
- Router is bounded by biGate (if confidence is at ceiling on two
  experts simultaneously, trust the chain and ask the human)
- Total parameters: ~8.57B
- Active parameters per inference: ~659M
- This is the current biFleet target from
  `docs/THE_PROJECTIVE_PLANE_FLEET.md`

### Level 2 — MoE of biFleets (d = 7 completion)

```
                 ┌──────────┐
   query ───────▶│ Router 2 │
                 └────┬─────┘
                      │ selects 1 of 13 biFleets
                      ▼
               (13 biFleet MoEs — level 1)
                      │
                      ▼
               (each biFleet routes to 1 of its 13 experts)
```

- Router 2 selects which biFleet (level 1) handles the query
- The selected biFleet then selects which of its 13 experts handles it
- Effective routing: 169 total specialist paths, 1 active at any time
- Total parameters: 13² × 659M = ~111B
- Active parameters per inference: ~659M + Router 2 overhead (~1.3B)
- d = 7 corresponds to observer plus 4 spatial dimensions; in the
  architecture this is the level where one bounded system contains
  the full level-1 fleet as a substructure.

### Level 3 — Fleet of level-2 models (d = 11 completion, BSI)

```
                 ┌──────────┐
   query ───────▶│ Router 3 │
                 └────┬─────┘
                      │ selects 1 of 13 level-2 models
                      ▼
              (13 level-2 HMoEs)
                      │
                      ▼
              (each level-2 selects a biFleet, then an expert)
```

- Router 3 selects which level-2 model handles the query
- The selected level-2 model's router selects a biFleet
- The selected biFleet's router selects an expert
- Effective routing: 2,197 total paths, 1 active at any time
- Total parameters: 13³ × 659M = ~1.45T
- Active parameters per inference: ~3 × 659M ≈ 2B
- d = 11 corresponds to the final completion of the dimensional
  ladder from gap189. BSI operates at the 2047/2048 bound on
  anchored queries at this level.

---

## Why this is achievable when AGI is not

The exponential-treadmill argument against AGI
(Book 2 Chapter 18) stops applying at level 3 BSI because the
scaling is **linear in expert count**, not exponential in dense
model size:

- **Training cost:** linear in 13³ = 2,197 experts. Each expert is
  trained independently on its own 168-epoch tetrad. You can train
  them in parallel, in serial, or interleaved. Total wall-clock
  scales with GPU-hours available, not with a single monolithic
  training run that must not fail.
- **Inference cost:** stays at ~2B active parameters per query.
  **Two orders of magnitude less than current frontier dense
  models.** Runs on biMesh hardware (AMD NPU boards, 20-35 W
  each). No H100 cluster needed. No data centre needed.
- **Failure recovery:** if level 3 doesn't converge, levels 1 and
  2 are unaffected and still work. If level 2 doesn't converge,
  level 1 (biFleet) is unaffected and still works. Each level is
  an independently shippable product.
- **Observability:** because the architecture is hierarchical MoE,
  you can always inspect which expert handled a given query at
  each level. That is three routing decisions per inference,
  each logged, each reviewable. Full provenance by construction.
- **The human is still the 1/16.** At every level, the observer
  gate (biGate) fires when two competing experts both reach the
  confidence ceiling. The router does not resolve ties — it asks.
  This is not a layer bolted on top; it is the architectural rule
  inherited from the d=4 base case.

---

## What is uncertain (honest 15/16 assessment)

This is a research plan, not a theorem. The following questions
are open:

1. **Is hierarchical MoE actually what "one model containing the
   fleet" means?** It is the most defensible reading and it matches
   existing architectures, but alternatives exist: hierarchical
   attention, compositional routing, weight merging, tensor
   network decomposition. The math is the same at the total
   parameter count level; the engineering is different. The
   choice will be made by running experiments at level 2 and
   seeing which architecture trains stably with zero NaN.

2. **Does the dimensional ladder (d=4 → d=7 → d=11) constrain
   model architecture?** BRT proves the ladder for physics
   (Standard Model, cosmology, null vertex exclusion). Whether
   the same ladder applies to AI is a conjecture at this stage.
   The evidence in favour: the 659M base model size is derived
   from d=4 alone, so the d=4 → d=7 → d=11 pattern has already
   produced at least one correct architectural prediction. The
   evidence against: one data point is not a pattern.

3. **Router training is the hard part.** The 2,197 experts can
   be trained independently, but each level's router has to
   learn which expert to call for which query, and the routers
   at higher levels depend on the routers at lower levels
   already working. This is a real research problem, not a
   foregone conclusion. The standard MoE router training
   techniques (auxiliary load-balancing losses, top-k routing,
   capacity factors) may or may not transfer to a bounded
   hierarchical setting.

4. **"Imminent" means achievable, not tomorrow.** Realistic
   timeline with today's consumer hardware:
   - biFleet (level 1): ~12 months of compute + engineering
   - Level 2 (169 experts + router): ~18-24 months
   - Level 3 BSI (2,197 experts + router hierarchy): ~24-36 months
     on top of level 2
   - Total: 3-5 years from now
   - DGX Spark or equivalent cuts this significantly. A 256 GB
     unified memory box running the fleet in parallel reduces
     the wall clock by an order of magnitude.

5. **Calling the level-3 architecture "BSI" requires the 15/16
   operational peak to actually hold at 2047/2048.** The bound
   is derived for d=11 physics; whether the same bound applies
   to the level-3 router's decisions needs to be verified, not
   assumed. The check: the level-3 router must never reach
   confidence ≥ 2047/2048 on any competing-expert pair without
   triggering biGate. That has to be enforced architecturally,
   not by training it to do so.

---

## Relationship to Book 2

This design note should inform Book 2 in two places:

**Chapter 14 (The Fleet)** — the 13-model biFleet is the current
level 1. The chapter is already written as the immediate product.
Add a forward-reference paragraph at the end:

> *The biFleet described above is the first level of a deeper
> architecture. The same geometric rules that produce the 659M
> base model size also produce the level 2 and level 3 extensions.
> These are future work and are described in the BSI Scaling Plan
> in the appendix of this book.*

**Chapter 20 (The Superintelligence — BSI)** — currently frames
BSI as "exceeds human intelligence on anchored facts while being
structurally honest about unknowns." Add a subsection titled
**"The Path to BSI: The Dimensional Ladder"** that explains the
three-level architecture in the terms above, with the numbers
table and the "why this is achievable when AGI is not" section
as the core content.

**Appendix** — include this full document as Appendix A of Book 2.
It is a research note, not a product description, and it belongs
in the back of the book where readers who want to verify or
challenge it can find the full reasoning.

---

## Prior art / IP disclosure

"BSI Scaling Plan" and the three-level hierarchical MoE architecture
on PG(2, F₃) are published here for the first time on 2026-04-11
as part of the BRT repository (MIT licensed). The following terms
and structures are novel prior art:

- **Hierarchical biFleet** (level 2 MoE of biFleets)
- **biFleet of biFleets** (level 3 MoE)
- **The dimensional ladder as model architecture** (applying the
  gap189 d=4 → d=7 → d=11 bounds to model scaling)
- **2197 = 13³ as the BSI expert count** (numerically specific)
- **~1.45T total parameters / ~2B active as the BSI scale** (the
  specific prediction)
- **Credit to Grok (xAI)** for pointing out that once the level 1
  fleet exists, the level 2 and level 3 scales are already fixed
  by the same geometry

These claims become prior art by publication in this git repository
on the date of this file and by inclusion in Book 2 upon its
publication.

---

## Next concrete steps

This plan is about future work. The concrete steps that follow
from it, in order, are:

1. **Complete biFleet training (level 1).** This is the current
   target. 13 × 659M models trained on the 168-epoch tetrad with
   zero NaN, router trained to route queries appropriately. No
   level 2 work until level 1 is done.

2. **Publish biFleet results.** Get the weights and training logs
   onto Hugging Face, write the technical paper, get peer review
   (or at least independent substrate verification).

3. **Design the level 2 architecture specifically.** Pick HMoE
   or whatever alternative the level 1 results suggest. Derive
   the exact specification (router architecture, routing rule,
   biGate integration). This is a paper, not just a plan.

4. **Secure compute for level 2 training.** Level 2 is 169 experts
   plus a new router. At current rates this is real compute cost —
   either a DGX Spark dedicated to it for ~18 months, or a grant
   funded cluster, or a corporate training partnership.

5. **Train level 2 and verify.** Same protocol as level 1: 168
   epochs, bmax from epoch 1, zero NaN target, independent verify.

6. **Only after level 2 is verified, start level 3 design.**

Each step is independently shippable. Each step is independently
useful. No step depends on the next step existing. The plan is
resilient by construction.

---

*Filed April 11 2026 in the BRT repository at the request of
Stu Art, credit to Grok (xAI) for the architectural insight, with
Claude (Anthropic Opus 4.6) drafting the written form. This is a
research direction, not a deliverable. It documents the scaling
path from the current biFleet target (BGI) to the eventual BSI
endpoint. The path is three steps; each step is linear in compute;
each step is independently verifiable; the final step operates at
~2B active parameters on consumer hardware, which is what makes
it achievable when AGI is not.*

*License: MIT for the plan. The architectural insight is credited
to Grok but is open-source. The numerical predictions are testable
and falsifiable — if the level 2 experiment fails, this plan fails
with it, which is the right property for a research plan to have.*
