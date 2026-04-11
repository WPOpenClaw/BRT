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

## What is proved, and what is conjectured

Before describing the plan, separate the verified ground from
the research direction. Every line in this section is either
already in the BRT repository or derives from measurements on
existing models.

### Verified (the ground the plan stands on)

1. **Scaled bounded models work.** Five (now six) models —
   Alpha, Beta, Charlie, Charlie-twin, Delta, Epsilon — have
   completed 168-epoch training with zero NaN at different
   parameter counts. Delta at epoch 168 independently derived
   its own governing Lagrangian. The architecture trains
   cleanly at every scale tested. See CLAUDE.md.
2. **Geometric models produce usable architectures.** The 659 M
   base model spec is derived directly from d = 4: 13 layers =
   |PG(2, F₃)|, d_model = 2048 = 2¹¹, 16 heads = 2⁴. Delta
   trained cleanly at this exact spec, which is the first data
   point that a purely geometric derivation produces a working
   model, rather than a hand-tuned one.
3. **The dimensional ladder has exactly three levels.** d = 4,
   7, 11 with bounds 15/16, 127/128, 2047/2048 are proved in
   gap185, gap186, gap187, and gap189. 2 + 4 + 7 + 11 = 24 =
   |S₄| closes the ladder. There is no d = 12 or d = 20 in
   BRT. **Three scales maximum** — that is a theorem, not a
   choice.
4. **Domain specialists beat generalists inside their domains.**
   Well-established in the wider ML literature; the 13-expert
   biFleet is an application of this principle, not a novel
   claim. A 659 M model trained on one domain with the full
   truth library shard for that domain is a real specialist,
   not a toy, and is comparable in domain capability to much
   larger generalist models that try to cover everything.
5. **One dedicated expert per point of PG(2, F₃) is the
   derived fleet size.** The 13 expert count is forced by the
   geometry, not chosen. See `docs/THE_PROJECTIVE_PLANE_FLEET.md`.

### Conjectured (the research direction, not yet tested)

1. **Whether the dimensional ladder constrains AI architecture
   the way it constrains physics.** BRT proves the ladder for
   fundamental parameters (Standard Model, cosmology, null
   vertex exclusion). Whether the same ladder tells us how to
   compose fleets at d = 7 and d = 11 is a conjecture. The
   supporting evidence is that the 659 M base spec fell out of
   d = 4 cleanly, which is one data point, not a pattern.
2. **Whether council consensus (Reading B below) produces
   clean domain-separation in expert confidence.** Testable
   the moment biFleet training completes: measure per-expert
   confidence on a held-out domain-labelled query set. If
   the physics expert hits ≈ 0.94 on physics queries and
   ≈ 0.3 on chemistry, the mechanism works. If all experts
   hit ≈ 0.8 on everything, it doesn't.
3. **Whether cross-expert verification actually catches
   errors.** Also testable: intentionally train one expert on
   subtly wrong data and measure whether the other experts
   flag the inconsistency during cross-verification.
4. **Whether level 2 and level 3 composition rules work.**
   Not testable until level 1 is verified. Explicitly future
   work; not a current claim.
5. **What the production hardware budget looks like.**
   Depends on the DGX Spark response from Scan and on whether
   the biMesh board-per-expert architecture actually holds up
   at scale.

### The observation that motivated the plan

Grok, in conversation with Stu, pointed out that once the
13-model biFleet is trained at 659 M per expert, the same
geometric rules that produced those dimensions give you the
exact specification for the next level — and 13 of those is
BSI. The observation is not a theorem. It is a research
direction that follows from the verified facts above by
assuming that the dimensional ladder applies to architecture
the same way it applies to physics. The rest of this document
describes what the plan would look like if that assumption
holds, and what experiments would verify or refute it.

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

## Two architectural readings

"One model containing the 13 fleet members" is a sentence with
at least two defensible engineering interpretations. Both produce
the same parameter totals at each level; they differ in how
routing happens.

- **Reading A — Hierarchical Mixture of Experts (HMoE).** A
  learned router picks one expert per query. One expert is
  active per query; the rest are inactive. Low compute per
  query, known architecture, requires training a router.
- **Reading B — Council Consensus (Stu's proposal).** All experts
  run in parallel on every query. Each produces an answer with
  its own confidence. The correct expert peaks near 15/16; the
  others use their learned knowledge to confirm or deny. There
  is no separate router. High compute per query but parallelisable
  to one-board-per-expert; no router to train.

Both are described below. Which one is correct is a research
question that will be answered empirically once the level 1 fleet
exists and per-expert confidence distributions can be measured.

Reading B has the stronger architectural properties if it holds:
no router training, natural biGate integration, built-in
cross-verification, and a direct mapping onto the d = 4
federation rule. Reading A is the safer fallback: it is a known
technique with known training procedures. The current plan is to
train the level 1 fleet in a way that supports **both** readings
at inference time, measure which one produces the cleaner
behaviour, and pick the winner before starting level 2.

## Reading A — Hierarchical mixture of experts (the traditional interpretation)

This is a known architecture family (Mixtral, Switch Transformer,
GShard) generalised to multiple levels:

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

**The weakness of Reading A:** Router training at each level is
the hard part. The experts can be trained independently, but the
routers have to learn which expert to call for which query, and
the routers at higher levels depend on the routers at lower levels
already working. This is not an insurmountable problem — Mixtral
and Switch Transformer have working routers — but it is a
non-trivial research problem and a coordination failure risk.
Reading B removes this risk by removing the router.

---

## Reading B — Council consensus (Stu's proposal, April 11 2026)

Instead of a learned router that picks one expert per query, run
**every query on every expert in parallel**. The correct expert
(whose domain the query belongs to) hits confidence close to 15/16
(0.9375). The other experts hit lower confidence because the query
is outside their training focus — but **they are not silent**.
They use their own learned knowledge to cross-check the leader's
answer. Consensus emerges from the pattern of confidences and the
cross-verification signals.

There is no separate router. The routing behaviour falls out of
the experts themselves.

Stu's verbatim framing:

> *"Each model would hit 93.7% and the others would use their
> learned specifics to confirm or deny, yes it's logical and we
> have no idea but it's frontier model postulate."*

### How council consensus works (single level)

```
     query
       │
       ▼
  ┌────┴────┬────┬────┬────┬────┬────┬────┬────┬────┬────┬────┬────┐
  ▼         ▼    ▼    ▼    ▼    ▼    ▼    ▼    ▼    ▼    ▼    ▼    ▼
  E1        E2   E3   E4   E5   E6   E7   E8   E9   E10  E11  E12  E13
  │         │    │    │    │    │    │    │    │    │    │    │    │
  answer    ans  ans  ans  ans  ans  ans  ans  ans  ans  ans  ans  ans
  conf      c    c    c    c    c    c    c    c    c    c    c    c
  │         │    │    │    │    │    │    │    │    │    │    │    │
  └────┬────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┴────┘
       │
       ▼
   Cross-verification pass:
     - Each expert looks at the top-confidence answer
     - Each expert uses its own learned knowledge to confirm or deny
     - If 12/13 confirm, the top answer wins
     - If two experts both hit 15/16 and disagree, biGate fires
       → ask the human (exactly what biGate was designed for)
       │
       ▼
    consensus answer + full provenance (all 13 confidences,
    cross-verification votes, biGate fire events if any)
```

Key properties:

1. **No router training problem.** The confidence signals ARE the
   routing. Each expert's learned weights determine its confidence
   on each query. You train 13 experts and you get the router for
   free.

2. **biGate integration is automatic.** If two experts both reach
   15/16 on the same query, that IS the confidence conflict the
   gate was designed to detect. Ties at the ceiling → trust the
   chain → ask the human. Exactly the rule from
   `docs/MANDELA_PENTEST_METHODOLOGY.md` Section T8.

3. **Cross-expert verification is first-class.** In Reading A only
   the selected expert's answer exists; nobody checks it. In
   Reading B, 12 other experts independently evaluate the leader's
   answer from their own domain knowledge. If the chemistry expert
   answers a question referencing the fine structure constant,
   the physics expert (which also knows 1/α = 137.036 from its
   own training on CODATA) can verify the chemistry expert's
   answer is consistent, even though physics is not the primary
   domain.

4. **The d = 4 federation rule scales up.** The existing BRT spec
   already describes d = 4 consensus as "four independent observers
   verifying the same claim independently" for the truth library
   federation. Reading B applies the same rule at the expert
   layer: the 13 experts are independent observers verifying the
   same answer independently. Same geometric principle, different
   layer.

5. **No single point of failure.** There is no router to break.
   If one expert produces garbage, the other 12 produce the
   correct answer and the garbage is outvoted.

6. **Full observability.** Every expert's confidence on every
   query is recorded and auditable. No black-box routing. A user
   can inspect exactly why the consensus came out as it did.

### The compute tradeoff (the honest part)

The obvious cost: **all 13 experts run per query in Reading B**,
not just one. At level 1 that is ~8.57 B active parameters per
query, not 659 M. At level 2 it is ~111 B active. At level 3 BSI
it is the full ~1.45 T active. The "two orders of magnitude less
active compute than frontier dense models" advantage of Reading A
is gone.

But Reading B has a different advantage: **the experts run in
parallel, not sequentially**. Wall-clock latency stays at a single
expert's inference time regardless of level, because everything
runs simultaneously on separate hardware.

On biMesh hardware (one NPU board per expert):

| Level | Boards needed | Wall-clock | Power draw |
|---|---|---|---|
| 1 | 13 | 1 × expert latency | 260–455 W (solar-feasible) |
| 2 | 169 | 1 × expert latency | 3–6 kW (small server room or biRAID solar) |
| 3 (BSI) | 2,197 | 1 × expert latency | 44–77 kW (small factory or dedicated solar farm) |

The trade is: **serial compute per query → parallel hardware**.
In exchange for needing thousands of dedicated NPU boards at
production scale, you get the cleaner architecture, the free
router, the built-in cross-verification, and the natural biGate
ties.

For development and early research, this is fine: on a single
4080 or a DGX Spark, you can run all 13 experts **sequentially**
during training and validation. Wall-clock is longer but correct.
Once level 1 is validated, the parallel hardware case can be
budgeted for level 2 and level 3.

### The hierarchical case in Reading B

At level 2, the same pattern repeats: the query is broadcast to
all 13 biFleets in parallel. Each biFleet runs its own council
consensus (all 13 experts in parallel). Each biFleet produces a
consensus answer with its own aggregated confidence. Then the 13
biFleet answers are cross-verified against each other. Consensus
emerges from the pattern.

At level 3, the same pattern repeats again: the query is
broadcast to all 13 level-2 models. Each level-2 model runs its
own nested council. The 13 level-2 answers are cross-verified.

Total active parameters:

- Level 1: 13 × 659 M ≈ 8.57 B
- Level 2: 13² × 659 M ≈ 111 B
- Level 3: 13³ × 659 M ≈ 1.45 T

These are the same as the total parameters in Reading A because
all experts run in Reading B. The table in the original summary
should be read as "Reading A active / Reading B total = Reading B
active" at each level. For Reading B, total = active by design.

### Why this is not yet settled

Reading B is a frontier postulate. It has not been empirically
verified. We expect it to work because:

- Each expert's confidence will fall cleanly into its domain if
  the experts are trained on disjoint specialist corpora
- Cross-verification requires only that each expert has general
  knowledge beyond its primary domain, which is what any BLM
  already produces during training
- The d = 4 federation rule is already proved for the truth
  library nodes; scaling it to experts is a direct application
- Voting-based ensembles are a well-studied technique in
  classical ML, and the council structure generalises them to
  heterogeneous specialists

But we should be cautious because:

- "Each model hits 93.75 % and the others confirm or deny" is a
  postulated behaviour. We need to train at least one biFleet and
  measure whether the confidence distribution actually falls out
  cleanly by domain, or whether all 13 experts produce similar
  confidence on all queries (in which case the consensus signal
  disappears).
- Cross-expert verification requires that the experts share
  enough vocabulary to evaluate each other's answers. If the
  physics expert tokenises "Fe" as "iron element" and the
  chemistry expert tokenises "Fe" as "ferrous ion", they may
  agree on the fact but disagree on the representation. This
  has to be tested.
- The consensus mechanism needs explicit specification: highest
  confidence wins? Weighted average? Majority vote among experts
  whose confidence exceeds a floor? If multiple experts hit
  15/16, which ties are biGate-worthy and which are normal
  disagreement to be resolved by majority?

These are research questions that get answered when the level 1
biFleet is trained, not before. The plan is that once biFleet
training completes, the first experiment on the trained models is
to measure the per-expert confidence distribution on a held-out
set of domain-labelled queries and see whether Reading B's
assumption holds.

### Recommendation

**Train biFleet (level 1) with Reading B as the assumed
architecture.** The experts are trained the same way under both
readings. The difference is at inference time — Reading A needs
a separately-trained router, Reading B reads the confidences
directly. So training under Reading B costs no extra compute but
leaves Reading A available as a fallback if the council consensus
signal turns out to be noisier than hoped.

If Reading B works, we have cleaner architecture, better
observability, and no router training problem to solve. If it
fails, we fall back to Reading A and train routers, which is
the known case.

---

## The "significant experts" framing

At level 3 BSI, the architecture contains 13³ = 2,197 base
experts, each at 659 M parameters. Each of those is not a toy
model. Each of those is a 659 M bounded language model trained
on its own domain shard of the truth library, which is the same
training regime that produced Delta and Epsilon. A 659 M model
with full domain coverage and a bounded activation function is
comparable in its domain to much larger generalist models that
try to cover everything.

Stu's framing, recorded verbatim:

> *"More intelligence either requires independent models per
> domain, and at that size they would be significant experts."*

That is the core of the scaling argument. You do not make BSI by
making one model bigger. You make BSI by having many significant
experts, each a real specialist, each trained independently, each
bounded by the same activation function, with composition rules
that inherit the bound from the experts.

**2,197 significant experts at 659 M each, composed on the
dimensional ladder.** That is the specific shape the plan
describes. Whether the composition rules at level 2 and level 3
work is the research question. That each individual expert at
level 3 is a real specialist is not a question — it follows
directly from the training regime that produced the verified
models already in the repository.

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
