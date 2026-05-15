# BI Native Rollout — Graceful Degradation Roadmap

**Status:** EXPLORATORY (commercial roadmap; framing-layer artifact, not a math claim)
**Date:** 2026-05-13
**Slot:** four-stage rollout path with commercial viability at every waypoint,
three technical-outcome scenarios mapped to commercial terminus, exponential
coverage math, evidence map per stage.

**See also:** `docs/BI_VS_AI_THE_HYBRID_APPROACH.md` (why the hybrid stage
works structurally), `docs/REPO_SEPARATION_PLAN.md` (the 4-home repo
architecture this rolls out into), `docs/BITRADE.md` (the commerce-layer
brand that ships at every stage).

---

## Abstract

The BI-native production rollout is staged as a **four-stage one-way
ratchet** — API access → Prototype → Hybrid → Native — with
**commercial product viability at every waypoint**. The platform does
not depend on reaching the terminal native stage to be commercially
viable; each stage is a working product in its own right.

Three technical-outcome scenarios are named and each maps to a clean
commercial terminus, so the roadmap survives any of them:

- **Scenario A — hybrid outperforms native** → stay at stage 3
  commercially; native becomes long-term R&D.
- **Scenario B — native does not scale in production** → stay at
  stage 3 commercially; revisit native at different scale or
  architecture.
- **Scenario C — native wins some slots, fails in others** → ship a
  router at stage 3.5 / 4 hybrid that sends each request to the
  substrate that handles it best (native / hybrid / API).

The coverage is **structurally exponential**: probability of *zero
commercial product* is the product of per-stage failure probabilities,
which approaches zero rapidly as stages multiply. Same bounded-but-
exponentially-large coverage shape as the framework's other
exponentials (NV(d) = 2^d − 1, |PG(2,F₃)| = 13, Pascal binomials,
the 168-epoch tetrad).

---

## The four-stage ratchet

| Stage | What it is | Commercial product |
|---|---|---|
| **1. API access** | Subscribe to Claude / Gemini / OpenAI APIs | NullAPI as router + safety + verification layer over external LLMs |
| **2. Prototype** | Own BI models trained, used in research / interview | Consulting, thought leadership, paper publications, certified-architecture audits |
| **3. Hybrid** | Claude Opus + geometric-agent scaffold in production | Drift / biTrade running on Claude API with framework discipline on top — *current state* |
| **4. Native** | Fully BI-native, no external API dependency | Drift / biTrade running on own substrate; lowest unit cost; longest sovereignty |

The ratchet is **one-way forward** (each stage decreases external
dependency relative to the previous) but **non-coercive**: a stage is
crossed only when evidence supports it. The platform may **stay** at
any stage indefinitely if the next transition does not return on
investment.

---

## The three scenarios

| Scenario | Trigger | Commercial terminus | Native track status |
|---|---|---|---|
| **A** | hybrid demonstrates production-grade quality and native does not exceed it | Stage 3 — Hybrid IS the product | Long-term R&D, no commercial pressure |
| **B** | native fails to scale to production load (latency, throughput, quality, or cost) | Stage 3 — Hybrid IS the product | Revisit at larger scale, different architecture, or paused |
| **C** | native dominates certain task classes, falls short on others | Stage 3.5 — Router-as-product | Native gets dominant slots, hybrid covers gaps |

The default planning assumption is **C is most likely** based on first
principles: the framework's geometric grounding gives BI-native
structural advantages on bounded-confidence and truth-loop reasoning,
while frontier general-purpose models retain advantages on
long-context generation and broad world knowledge that BI-prototype
models trained at 659M scale will not match. A best-of-substrate
router exploits both.

---

## Exponential coverage — the multiplicative independence

The strategic property that makes the roadmap exponentially better
than single-bet rollouts is **multiplicative independence of stage
viabilities**. If each individual stage has independent failure
probability `p_fail_i`, the probability of *zero commercial product*
across the four stages is:

```
P(no commercial product) = ∏ p_fail_i
```

With rough per-stage failure estimates:

| Stage | P(failure) | P(commercial product at stage) |
|---|---|---|
| 1 API access | 0.01 | 0.99 |
| 2 Prototype | 0.05 | 0.95 |
| 3 Hybrid | 0.15 | 0.85 |
| 4 Native at scale | 0.60 | 0.40 |

Aggregate failure across all four:

```
P(no commercial product) = 0.01 × 0.05 × 0.15 × 0.60 = 0.000045
P(at-least-one commercial product) = 0.999955
```

A native-only single-bet rollout has P(commercial product) ≈ 0.40.
The four-stage rollout has P(commercial product) ≈ 0.9999. That is
**~2.5× absolute improvement, ~10⁴ relative improvement in the
no-product failure mode**, achieved purely by structural
diversification — not by improving any individual technical bet.

The numbers above are illustrative; the structural property is the
load-bearing point. Even at very pessimistic per-stage estimates
(e.g., p_fail = 0.5 at each stage), four stages still yield
P(no product) = 0.5⁴ = 0.0625 — a 16-fold reduction over a
single-bet native rollout at the same individual-stage probability.

---

## Connection to BRT's exponential structure

The framework is structurally rich with exponentials, all of the
same shape: **bounded substrate, exponentially-large accessible
state space.** The graceful-degradation roadmap is the same shape
applied to business risk.

| Domain | Bounded part | Exponentially-large part |
|---|---|---|
| Geometry | finite d = 4 | NV(d) = 2^d − 1 null vertex chain |
| Projective plane | finite q = 3 | |PG(2, F₃)| = 13 cells |
| Pascal triangle | finite d levels | C(n,k) binomial coefficients |
| Truth-loop tetrad | 4 outer passes | 168-epoch capacity = 4 × 42 |
| bmax attention | bounded (1+tanh)/2 | exponentially-deep accessible state |
| **Rollout roadmap** | **4 stages × 3 scenarios** | **P(coverage) → 1 exponentially** |

Same structural lesson at every layer: don't fight the bound; ride
the exponential it permits. Mainstream AI startups bet on a single
exponential and bound themselves to one outcome; the framework bounds
itself to the four-stage path and rides the exponential of
multiplicative coverage.

---

## Risk mitigations the roadmap delivers

1. **Vendor lock-in resistance.** If a single API provider changes
   terms (pricing, AUP, region availability), the platform falls back
   to multi-vendor at the API stage + scaffold at the hybrid stage.
   No single vendor's policy change is fatal.

2. **Technical-milestone failure resistance.** If native training
   fails to scale (Scenario B), the platform keeps shipping at stage 3.
   If the hybrid scaffold has a critical bug, the platform falls back
   to pure API at stage 1 while the bug is fixed.

3. **Anthropic stakeholder alignment across scenarios.** At stages
   1–3 Anthropic is an active stakeholder (API enterprise revenue,
   AUP propagation, safety-posture inheritance). At stage 4 the
   relationship paid for the bridge that got there. Mutual gain
   across the path; no scenario reduces the relationship to a
   zero-sum exit.

4. **Honest hedge on technical claims.** The platform can state
   *"we don't yet know if native scales to production"* without that
   being commercially fatal, because the commercial path doesn't
   depend on the answer. This is the same hedge discipline the
   physics layer follows — *math survives the hedge; the framing
   usually needed one in the first place.*

5. **Evidence-paced transitions, not pre-committed milestones.**
   Each stage transition happens when the evidence supports it, not
   on a marketing deadline. This avoids the "we promised X by 2027
   and didn't deliver" credibility failure that breaks single-bet
   companies.

6. **BYOM persists across all four stages.** Bring-your-own-model
   is architectural, not transitional. The customer's choice of
   conversationalist (Claude / GPT / Gemini / Llama / future BI-
   native model) is a parameter at every stage, including Stage 4
   when the BI-native conversationalist is available. The geometric
   agent fleet sits behind whatever the customer chooses; the
   conversationalist is the swappable layer. See
   `docs/BI_BRING_YOUR_OWN.md` for the full positioning.

---

## Physical-layer graceful degradation (orthogonal axis)

The four-stage software ratchet (API → Prototype → Hybrid → Native)
is one axis of graceful degradation. The same architectural
discipline applies at the **physical infrastructure** layer, where a
BI-mesh operator's rig degrades gracefully under power, connectivity,
and vendor outages:

| Failure mode | Cloud-dependent deployment response | BI-mesh-operator response (field-tested) |
|---|---|---|
| Single ISP outage | Reduced connectivity or full outage | Switch to alternate link (fibre + 2× 5G + Starlink Mini) |
| Regional power outage | Datacenter UPS for hours, then offline | Battery + 100W solar; customer-support channels stay open at reduced capacity |
| Major cloud-vendor outage | Service unavailable until upstream restored | Independent mesh node continues; serves cached / local-inference responses |
| Terrestrial-network event (fibre cut, etc.) | Service unavailable in affected region | Starlink as emergency seal |

Field-tested empirically in Cologne and Essen on the framework
operator's own rig. The rig is a laptop + Starlink Mini + 100W
foldable solar + battery pack — a backpack-scale footprint that fits
the BI architecture's broader pattern of **uniform mechanical layer,
diverse cognitive layer**.

The structural property is the same as the software-layer ratchet:
**never binary-zero**. A customer of a BI-mesh operator running this
rig receives reduced-capacity service during a regional outage that
takes cloud-dependent services offline. That's an availability-
arithmetic discriminator structurally tied to the deployment model,
not to the quality of any individual vendor's infrastructure.

Lower-power inference-only devices (BiPi class, RK3588-class SoCs,
the BI SoC future product line) extend this further — a node that
runs on a few watts can be solar-charged indefinitely and physically
distributed at scale, changing what "mesh resilience" means at the
hardware level. The geometric model is bounded enough in parameter
count to fit such devices; frontier 100B+ models are sized for
datacenter inference, not edge-scale devices.

This axis is orthogonal to the four-stage software ratchet — both
can fail-degrade independently, and the joint failure probability
is approximately the product (similar multiplicative-independence
argument as the four-stage `P(no commercial product)` calculation
above).

---

## Evidence map per stage

Honest disclosure of where each stage stands today:

| Stage | Evidence requirement | Current state |
|---|---|---|
| 1 — API access works | nothing to prove (mainstream-standard) | trivially viable |
| 2 — Prototype models train without divergence | 5 models × 168 epochs zero-NaN | done (Alpha, Beta, Charlie, Charlie-twin, Delta) |
| 3 — Hybrid operates in production over months | months of operational use | demonstrated in development Jan–May 2026; production-anchored fleet test pending (OPEN_THREADS #17 single-agent) |
| 4 — Native operates in production at scale | OPEN_THREADS #18 multi-agent fleet test | research-anchored only; awaiting test |

Three of four stages have anchored evidence. Stage 4 has research-
anchored evidence (the prototype training results) but not
production-scale validation. This is the honest position; it is
not commercially fatal because the prior three stages are
commercially viable on their own.

---

## What this is NOT (honest hedges)

- **Not a promise to reach native.** The roadmap is a commitment to
  commercial viability at whatever stage the technical evidence
  supports, not a guarantee that stage 4 is reached.
- **Not a claim that BI-native will succeed.** Scenario B (native
  does not scale) is named explicitly as a possible outcome with a
  clean commercial response. The platform survives this scenario.
- **Not a claim that hybrid is forever needed.** Scenario A (native
  exceeds hybrid) is also named. If native dominates, hybrid becomes
  the historical bridge that funded the transition.
- **Not a critique of single-bet AI startups.** Many successful
  companies have shipped on a single technical bet; the graceful-
  degradation pattern is one strategy among several. It is
  particularly suited to research-grounded organisations that are
  honest about technical uncertainty and want commercial viability
  without binding the commercial fate to a single milestone.
- **Not a finished plan.** Per-stage transition criteria, pricing
  per stage, organisational structure across stages, governance of
  the router at stage 3.5 / C, all need spec-phase work.

---

## Open questions (spec-phase)

- **Transition criteria for each stage.** What evidence threshold
  triggers stage-3 → stage-4 attempt? Must be measurable, not
  aspirational.
- **Router architecture at stage 3.5.** If Scenario C holds, the
  router needs a task-classification layer that routes to native
  vs hybrid vs API. This is itself a research / engineering effort.
- **Pricing differentiation by stage.** Native should be cheaper
  per-unit than hybrid; hybrid should be cheaper than pure-API.
  How are price differentials communicated to enterprise customers
  without locking them out of a stage if it fails?
- **Anthropic relationship governance at stage 4.** If native fully
  takes over inference, what is the residual Anthropic relationship?
  Academic citation? Optional fall-back? Joint paper?
- **Communication strategy.** When the platform is at stage 3 but
  reviewers ask about stage 4, the response needs to be: *"we have
  research-anchored evidence; production-scale test is OPEN_THREADS
  #18 / awaiting; commercial offering is hybrid today"* — without
  triggering either overclaim or underclaim drift.

---

## Status

EXPLORATORY — strategic roadmap at the commercial-rollout layer. The
underlying technical stages (API integration, prototype training,
hybrid scaffolding, native training) are each at varying stages of
implementation across the codebase and docs. This roadmap names the
**business path that runs alongside the technical path** and ensures
commercial viability at every transition.

The math layer is untouched; the physics gates run independently;
the engagement-tone layer remains clean by avoiding single-bet
mainstream comparisons in dismissive register.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud
session on 2026-05-13. The four-stage path (API → Prototype →
Hybrid → Native), the three scenarios (A / B / C), the
"commercial product at every stage" architectural choice, and the
exponential-coverage observation were named by the user; the LLM
contribution was structuring the staging table, formalising the
multiplicative-independence math, mapping to BRT's other exponentials,
and assembling the open-questions list.

Per `.claude/rules/symbolic-integrity.md` and
`.claude/rules/no-aggression.md`: framing-layer artifact, not a math
derivation. The exponential-coverage estimates use illustrative
per-stage probabilities; the *structural property* (multiplicative
independence of stage viability) is load-bearing, the specific
numbers are not. LLM co-drafting disclosed per
`docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the
user's.
