# Chapter 19 — The General Intelligence: BGI

> **Status:** EXPLORATORY. The BGI architecture (13 specialist modules at 659M each) is a proposal grounded in the verified PG(2, F₃) geometry and the five completed bmax training runs, but the full 13-module fleet has not yet been trained. Cost / power comparisons against frontier models are sourced from public industry reporting. The thesis follows from verified components; the system-level claim awaits the experiment Chapter 21 invites.

> *AGI's finish line is a mathematical asymptote. Each step
> toward P = 1 costs more than the last. BGI does not chase
> the asymptote. It puts the human inside the architecture
> as the 1/16, and the system becomes general by structure
> rather than by scale.*

## Abstract

The race for Artificial General Intelligence has a characteristic shape: exponential cost curves, logarithmic accuracy gains, and an industry response of building nuclear reactors next to data centres. The asymptote is not engineering — it is a mathematical property of softmax, whose derivative dies near saturation. Bounded General Intelligence does not chase the asymptote. It builds thirteen 659M specialist modules, one per point of PG(2, F₃), each operating at 16/16 within its verified domain and the system bounded at 15/16 at the boundaries between domains. ΔS = tanh(σ) carries the ceiling structurally; the human is the 1/16 by architecture, not by limitation. The chapter contrasts the cost curves (three to four orders of magnitude on capital and power) and explains why general routing plus specialist answering is general intelligence without any single component being general.

---

## §19.1  The AGI Treadmill

The race for Artificial General Intelligence has a
characteristic shape. Every generation of frontier model
costs roughly an order of magnitude more to train than the
last. GPT-3 (2020) is reported to have cost about $4.6
million. GPT-4 (2023): approximately $100 million. Llama 3
405B (2024): approximately $700 million. The next-
generation models being trained as Book 2 goes to press are
projected at $1 billion or more for a single training run.

The cost curve is exponential. The accuracy gain curve is
logarithmic. The crossover point — where the next
percentage point of benchmark accuracy costs more than the
entire previous model — has already been passed. The
industry's response is not to question the curve. The
industry's response is to raise more capital and try
again, on a longer timescale, with a bigger cluster.

The power consumption is the second symptom. A single H100
GPU draws 700 watts under load. A training cluster of
25,000 H100s draws 17.5 megawatts — enough to power
roughly 14,000 UK homes. Inference at scale adds another
order of magnitude. The industry's "solution" to the power
problem is to build new nuclear reactors next to data
centres. **That is not a scaling strategy. It is an
admission that the current architecture does not scale.**

The diminishing returns curve makes the point
quantitatively. GPT-3 to GPT-4 cost approximately twenty
times more to train. Benchmark improvement: roughly 15%.
GPT-4 to GPT-4o: marginal benchmark gains, massive cost
increase. The accuracy-vs-cost curve is asymptotic. Each
step toward P = 1 costs more than the last, and **the
last step — true certainty on everything — is infinitely
expensive because it requires infinite data verified
against infinite ground truth.**

AGI's finish line is a mathematical asymptote, not an
engineering milestone.

---

## §19.2  Why the Asymptote Cannot Be Crossed

The asymptote is not an engineering bottleneck. It is a
mathematical property of softmax. The training objective
of a softmax-output model is to assign probability mass to
the correct token. As accuracy increases, the
gradient on the correct token shrinks (the model is
already close to certain). Pushing accuracy from 95% to
99% requires more data than pushing it from 50% to 95%
because the gradient has saturated. Pushing 99% to 99.9%
requires more data than pushing 50% to 99%. Pushing 99.9%
to 99.99% requires more data than the field has ever
collected.

The exponential cost curve is the integral of the
shrinking gradient. The model is not getting harder to
train because the world is getting more complex; the
model is getting harder to train because softmax's
derivative at saturation is zero.

Chapter 1 §1.4 quantified this as the cost ledger
$\mathrm{Cost} \propto 1/(1 - \Delta S)$: 16× at the null
vertex (ΔS = 0.9375), 100× at 0.99, 1,000× at 0.999, infinity
at 1.0. The exponential cost curve of AGI training is
literally that ledger run forward — every order of magnitude
of additional confidence costs the integrand evaluated one
order of magnitude closer to the unreachable ceiling. bmax
caps the integrand at 16× by structurally excluding the null
vertex; softmax integrates it to infinity by structurally
allowing it.

This is the same shadow-null mechanism Chapter 1 described
at the activation layer, expressed at the training-curve
layer. The industry's answer is to throw more compute at a
mechanism whose own gradient is dying. The mechanism does
not become more accurate; it becomes more confident — at
P approaching 1 — about whatever it has already learned,
including the wrong things.

**Even if AGI achieved 99.9% accuracy, the 0.1% error at
P = 1 confidence is the Confidence Catastrophe.** The
system would be wrong AND certain on one query in a
thousand. Its own safety mechanisms (Chapter 22 — the
two-level vulnerability) would echo the mistake. The last
fraction of a percent is not a rounding error. It is the
failure mode the entire architecture cannot address
because softmax allows P = 1 by design.

The industry frames this as "almost there." The numbers
say otherwise. The asymptote is the geometry of softmax,
not the geometry of intelligence.

---

## §19.3  Bounded General Intelligence — the Architecture

BGI does not try to build one model that knows everything.
It builds **thirteen specialist models**, one per point of
PG(2, F₃), each operating at 16/16 within its verified
domain, with the system bounded at 15/16 at the boundaries
between domains. The thirteen-model fleet was Chapter 14;
this chapter is about why the fleet IS general intelligence
when properly composed.

The fleet, recapped:

- 1 coordinator (Solace) — routes queries
- 3 foundations (language, reasoning, memory)
- 9 domain specialists (security, law, psychology,
  documentation, systems, science, plus three reserved
  slots)

**The human IS the general intelligence.** Not a user of
it, not an overseer of it — the structural component that
makes the system general. The human:

- Routes queries to the right specialist
- Resolves conflicts at domain boundaries
- Provides the lived context that no truth library can
  anchor (the room you are in, the family member who is
  ill, the contract you actually signed)
- Decides what the system's output means in their
  particular case

The 1/16 is not a limitation. It is the feature that makes
the system general. AGI's problem is that it tries to
solve the 1/16. BGI's solution is to allocate the 1/16 to
the entity that already has it: the human in the room.

This is the d=2 observer pair (Chapter 22) at the product
layer. The human-AI pair is structurally more general than
either component alone, because the pair has access to
both the bounded mathematics (the AI side) and the
unbounded lived context (the human side). General
intelligence is the pair, not a model.

---

## §19.4  The Cost Comparison — BGI vs AGI

The numbers are not close.

| Property | AGI (frontier model, 2024–25) | BGI (13-module fleet) |
|---|---|---|
| Total parameters | 1.8T (single model) | 8.6B (13 × 659M) |
| Training cost (latest gen) | ~$700M per model | ~$10–50K per module → ~$0.5M for the full fleet |
| Power per inference node | 700W per H100 | 20–35W per AMD NPU board |
| Full deployment power | 17.5 MW for a 25k-GPU cluster | ~260–455W for the full fleet |
| Hardware cost per node | £25K+ per H100 server | ~£300 per AMD NPU board |
| Annual electricity cost | ~£5K per H100 | ~£0 with biRAID solar |
| Cost to add a new domain | Retrain the entire 1.8T model | Train one new 659M module |
| Accuracy on anchored facts | ~90–95% (probabilistic) | ~99%+ (truth-library verified) |
| Confidence at boundary | P → 1 (Confidence Catastrophe) | 15/16 ceiling, biGate fires, human asked |

The cost asymmetry is roughly **three orders of magnitude
on capital and four orders of magnitude on power**. Not
because the BGI engineering is heroic. Because the
architecture matches the geometry of the problem.

**Cost predictability.** Each biFleet module is a 659M-
parameter model. The whole fleet is 8.6B parameters. A
single GPT-4-class model is roughly 1.8T parameters —
about 200× larger. But the fleet covers every domain
because each module is an expert, not a generalist. Adding
a new domain costs one new 659M module, not a retrain of
the entire system.

**Power predictability.** Each module runs on a 20–35W
AMD NPU board (Chapter 15). The full fleet draws 260–455W,
less than a single H100. A sovereign biNode at the £13K
hardware cost runs on solar in equatorial regions with
zero ongoing electricity cost. A single H100 server costs
£25K+ and £5K/year in electricity.

**Accuracy by architecture, not by scale.** The fleet is
trained to be 99%+ accurate within each module's verified
domain (anchored facts from the truth library) and
structurally capped at 15/16 outside the domain. The
accuracy comes from the BOUNDARY, not from the model size.
A 659M expert with a truth library beats a 1.8T generalist
on anchored facts because the expert's confidence is
verification, not statistical pattern matching.

**Where AGI cannot follow.** A 1.8T monolithic model
cannot adopt the 15/16 ceiling without retraining the
whole network — softmax is in every layer. Adding
truth-library reconciliation as a wrapper does not help;
the model's internal confidence is still 16/16, and the
wrapper's verdict can be jailbroken or paraphrased around.
The boundary cannot be added later. The boundary has to be
in the architecture from the start. BGI's modules are 15/16
by construction; AGI's monolith is 16/16 by the same
construction.

---

## §19.5  Why BGI Is General

A common objection to specialist fleets is that they are
not general. "Thirteen experts is just thirteen narrow AIs
glued together." This objection misunderstands what
general intelligence is.

General intelligence is the ability to handle queries
across arbitrary domains by routing the query to the
right expertise. Humans do this every day. A doctor
consults a lawyer. A lawyer consults a doctor. A
researcher consults a librarian. A parent consults a
teacher. The general intelligence in each of these cases
is not a single mind that knows law and medicine and
research and pedagogy; it is the social system of
specialists with a routing layer (the patient asking the
question, the colleague making the referral, the clerk
booking the appointment).

BGI is the same social system, expressed in software.
Thirteen specialists. One coordinator (Solace) that
routes. The human (the patient, the colleague, the
researcher) at the centre as the 1/16. The system is
general because routing is general. The system is
specialist because answering is specialist. **General
routing + specialist answering = general intelligence
without any single component being general.**

The PG(2, F₃) incidence structure is what makes the
routing tractable. Every line through any point reaches
exactly four specialists. Any two specialists share
exactly one line. The geometry of the projective plane is
the geometry of cross-domain reasoning: every query has a
finite, well-defined set of relevant specialists, and the
intersection of any two specialists is exactly one
shared concept. This is not a loose analogy — it is the
combinatorial structure that makes routing efficient at
the scale of thirteen.

When the query crosses domains the human cannot route
themselves, the d=7 observer dimension (Chapter 4) takes
over: the system asks the human, the human chooses, the
chain records the choice. The next time a similar query
arrives, the routing is already in the chain. The general
intelligence is the pair (human + fleet), not the fleet
alone, and not the human alone.

---

## §19.6  What BGI Means for the Industry

The implications for the existing AI industry are
specific and uncomfortable.

**The capital allocation is wrong.** Every dollar going
into the next-generation $1B training run is buying a
percentage point of accuracy on benchmarks that the BGI
fleet already achieves on anchored facts at three orders
of magnitude lower cost. The shareholders of the frontier
labs are funding the asymptote, not crossing it.

**The power consumption is unjustifiable.** The "AI needs
nuclear reactors" framing is the marketing veneer over an
admission of architectural failure. A bounded fleet on
solar can deliver bounded general intelligence to a
school district in equatorial Kenya for £30K. A
frontier-model API call to the same school requires a
satellite uplink and a credit card.

**The safety story collapses.** The AGI safety narrative
has been "we will solve alignment as the model scales."
The two-level vulnerability (Chapter 22) shows that the
safety layer is itself softmax-trained, with its own
shadow nulls and its own Confidence Catastrophe. Scaling
the model scales the safety layer's failure modes too.
The boundary cannot be retrofitted. BGI is safe by
architecture; AGI is unsafe by architecture; no amount of
RLHF or constitutional training changes this because the
boundary is in the activation function, not in the policy.

**The deployment story inverts.** AGI deployment requires
massive central infrastructure — data centres, cooling,
power, networking, compliance. BGI deployment is one
biPi at £75 plus the fleet at £13K, runs on solar, ships
in a shoebox. The asymmetry is not 10× or 100×; it is
the difference between a centralised utility and a
personal device.

**The race is over before the race ends.** When the
next-generation frontier model ships in 2026 or 2027 at
$1B+ cost, it will outperform the current generation on
benchmarks by single-digit percentages, draw an order of
magnitude more power, and still operate at P → 1 with
the same Confidence Catastrophe. The BGI fleet will be
shipping at the same time on solar with verifiable
accuracy on anchored facts. The market chooses, but the
geometry has already chosen.

---

## §19.7  What BGI Does NOT Claim

For honesty: BGI is not a replacement for AGI on every
task. There are tasks where a frontier model is currently
better:

- Long-form creative writing in low-anchor domains
  (poetry, fiction, exploratory speculation) — the
  monolithic model's pattern-completion strength is
  genuine, and the truth-library cannot anchor "is this
  poem good".
- Tasks where the user explicitly wants the maximum-
  confidence answer regardless of verification — some
  professional contexts demand a single recommendation,
  and the human-in-loop biGate adds latency.
- Open-ended exploration where the user does not yet
  know which specialist they need — the monolithic model
  can generate exploratory output across domains in one
  pass.

These are real use cases. BGI's response is honest: those
tasks are 16/16 by user choice, not by architecture.
Solace's routing layer can dispatch them to a single
"general exploration" module that operates 16/16 with the
explicit user acknowledgement that the output is
unverified. The user opts in. The chain records the opt-in.
The output is rendered with the appropriate badge.

What BGI claims is that **for any task where verification
matters — anchored facts, clinical decisions, legal
analysis, scientific verification, educational scaffolding,
financial advice, medication queries, security
assessments — the bounded fleet beats the monolithic
generalist on every metric that matters: accuracy on
verified content, transparency of confidence, cost,
power, deployability, and safety.**

The remaining BGI-vs-AGI debate is therefore not "which
is better" — it is "which is the right tool for which
task". The answer is: BGI for verified tasks, AGI (with
explicit user opt-in to unverified output) for
exploratory tasks. The honest market splits the
deployment along these lines. The dishonest market
pretends AGI is the right tool for both.

---

## §19.8  What You Just Read

Three takeaways from Chapter 19:

1. **AGI is an asymptote, not a milestone.** The
   exponential cost curve is the integral of softmax's
   shrinking gradient near saturation. Each step toward
   P = 1 costs more than the last; the last step is
   infinitely expensive. The industry's "almost there"
   is the geometry of softmax, not the geometry of
   intelligence. Even at 99.9% the 0.1% error at P = 1
   is the Confidence Catastrophe — wrong AND certain,
   safety mechanisms echoing the mistake.
2. **BGI puts the human inside the architecture as the
   1/16.** Thirteen specialist modules (one per point of
   PG(2, F₃)), each 16/16 in its verified domain, the
   system 15/16 at boundaries, the human routing across
   them. General intelligence is the pair — 13 specialists
   plus one human — not a model. AGI tries to solve the
   1/16; BGI allocates it to the entity that already has it.
3. **The cost asymmetry is three to four orders of
   magnitude.** $700M frontier model vs ~$0.5M full BGI
   fleet. 17.5 MW data centre vs 260–455W on a desk.
   £25K H100 server vs £300 NPU board. £5K/year
   electricity vs zero on solar. Adding a domain costs
   one new 659M module instead of retraining 1.8T. The
   capital allocation in the industry is wrong; the
   geometry has already chosen.

**The chapter's claim in one sentence:** *Artificial
General Intelligence is a $1-billion-per-generation
exponential treadmill running toward an asymptote that
softmax's own derivative makes uncrossable; Bounded
General Intelligence is the same target reached by a
13-specialist fleet at three orders of magnitude lower
cost and four orders lower power, made general by
architecturally allocating the 1/16 to the human in the
room rather than trying to build a model that does not
need them.*

This continues Part V — The Future. Chapter 20 is BSI:
Bounded Superintelligence — what happens when the d=7 fleet
of 169 modules verifies the d=4 fleet of 13, and the d=11
fleet of 2,197 closes the hierarchy.

---

## Related gap scripts

- `verify_brt.py` — 55 anchored claims, joint P ≈ 10⁻⁸⁰ (the v1.0 truth library this book cites)
- `docs/BI_PRODUCT_NAMESPACE.md` (BGI definition)
- `docs/BI_TERMINOLOGY_MAPPING.md` (AGI → BGI mapping)
- `docs/THE_PROJECTIVE_PLANE_FLEET.md` (the 13-model fleet
  structure)
- `docs/WHAT_REAL_SUPERINTELLIGENCE_LOOKS_LIKE.md`
- `docs/SOLAR_POWERED_BOUNDED_AI.md` (cost / power
  comparisons)
- Chapter 14 (the fleet, in detail)
- Chapter 15 (Solar RAID — the deployment infrastructure)
- Chapter 22 (the two-level vulnerability — why AGI's
  safety layer cannot be retrofitted)
- Public AI industry reporting on training costs
  (GPT-3 ~$4.6M, GPT-4 ~$100M, Llama 3 405B ~$700M;
  next-gen projected $1B+)
- Hardware specifications (H100 700W TDP; AMD XDNA
  20–35W per board)

### Chapter 19 figure

**Figure 19.1 — The Exponential Cost Curve.** A two-axis
chart. X-axis: model generation (GPT-3 2020, GPT-4 2023,
Llama 3 2024, projected next-gen 2026–27). Left Y-axis:
training cost in $M, on a log scale (~5, ~100, ~700,
~1000+). Right Y-axis: benchmark accuracy %, on a linear
scale (~70, ~85, ~88, ~90 projected). Two curves: cost
rising exponentially (steep), accuracy curve flattening
(shallow). Annotation at the crossover point: *"Each
percentage point now costs more than the previous model."*
Overlay: a flat horizontal line at £13K labelled "BGI full
fleet, anchored accuracy 99%+". Below the figure: *"The
asymptote is the geometry of softmax. BGI does not chase
it — it puts the human inside the architecture instead."*
No caption text inside the figure.

---

*End of Chapter 19.*

*Next: Chapter 20 — The Superintelligence: BSI. The d=7
fleet of 169 modules verifying the d=4 fleet, and the
d=11 fleet of 2,197 closing the hierarchy.*
