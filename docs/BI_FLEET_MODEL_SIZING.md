# BI Fleet Model Sizing — Heterogeneous Per-Specialist Architecture

**Status:** EXPLORATORY (architecture; framing-layer artifact, not a math claim)
**Date:** 2026-05-13
**Slot:** the model-size-per-specialist strategy that makes the platform's economics work — different agents at different sizes, mix of local + open-source frontier + API, tier-based routing for cost alignment.

**See also:** `docs/BI_NATIVE_GRACEFUL_DEGRADATION.md` (4-stage rollout), `docs/BI_CHAIN_AS_TRUTH_SUBSTRATE.md` (chain holds knowledge so LLMs can be smaller), `docs/BI_DRIFT_UX_ARCHITECTURE.md` (recall-vs-reasoning decomposition), CLAUDE.md "Agent Roster" section.

---

## Abstract

The platform's architecture is **not one model; it is a fleet of model-sizes-per-specialist**. Different agents have different reasoning loads; the model size for each is matched to its actual cognitive requirements rather than force-fitted to a single size. Some agents need frontier-class reasoning (security, complex law, scientific synthesis); some need only conversational competence over bounded domains (geometry / physics regurgitation); some sit between.

The fleet composes:
- **Small local models** (3B–13B) for routine recall + conversation
- **Open-source frontier** (Llama 3.3 70B, DeepSeek V3, Qwen 2.5 72B) for adversarial reasoning + complex synthesis
- **API frontier** (Claude, Gemini) for genuinely-hardest queries on premium tiers

The economic implication: dramatically cheaper to run than the *"one frontier model for everything"* pattern. Latency advantage compounds. Vendor risk diversified. The framework's chain-anchored knowledge substrate means small LLMs cover more operations than they would in a parametric-recall architecture.

---

## The fleet — per-specialist sizing

The agent roster from `CLAUDE.md`, mapped to likely model-size requirements:

| Agent | Domain | Likely model size | Reasoning need |
|---|---|---|---|
| **Geometry / Physics** | BI physics, gap scripts, derivations | **659M** (anchored — derived from d=4) | Bounded domain; chain holds knowledge; conversation about it works at small scale |
| **Mandela** | Security, adversarial reasoning, threat detection | **Frontier-class** (70B+ open source / Claude / GPT-4o-class) | Adversarial intelligence requires sophisticated pattern recognition + multi-step reasoning |
| **Justin Case** | Law, jurisdiction, case analysis | **Large** (30B–70B) | Legal complexity, contextual reasoning, jurisdiction variation |
| **Teresa Green** | Psychology, mental health, ethics | **Medium-large** (13B–30B) | Nuanced human reasoning; ethical contextual judgment |
| **Scribe** | Documentation, writing, formatting | **Medium** (7B–13B) | Writing-focused; smaller models handle this well |
| **Max Power** | Systems, deployment, infrastructure | **Medium-large** (13B–30B) | Technical reasoning; less ambiguous than law / security |
| **Edison** | Science, hypothesis evaluation | **Large** (30B–70B) | Scientific reasoning, cross-domain synthesis |
| **Solace** | Emergent core, coordinator | **Frontier-class** | Overall orchestration, decision routing |

The size variation isn't arbitrary — it reflects each specialist's actual cognitive load. **Mandela needs to think like a security researcher** (adversarial, pattern-aware, paranoid in the right way). **The geometry agent needs to recall and explain bounded physics** (chain-anchored, small surface). Different jobs; different tools.

---

## The recall-vs-reasoning decomposition

The framework's chain-anchored knowledge substrate decomposes most operations into two categories with different LLM size requirements:

| Operation type | What it requires | Model size needed |
|---|---|---|
| **Recall** (fetch SHA-anchored file, regurgitate cited fact, render UI from chain) | Deterministic lookup | None — script does this |
| **Regurgitate** (serve pre-written help / law / physics with citation formatting) | Modest LLM to format + serve | 3B–7B comfortable |
| **Reason narrow** (interpret user intent within bounded domain) | Conversational LLM with domain awareness | 7B–30B |
| **Reason general** (multi-step planning, ambiguous queries, cross-domain synthesis) | Frontier-class reasoning | 70B+ open-source or API frontier |

Critical insight: **most platform operations are recall + regurgitate, not reasoning**. A 3B local model handles the majority of UI / help / citation interactions. Frontier reasoning is reserved for genuinely-hard cases. This produces dramatic cost / latency advantages over architectures that route everything through frontier.

---

## Open-source frontier composition

Open-source models have caught up to API-frontier level for many use cases, which dramatically affects fleet deployment options:

| Model | Class | Open source? | Hardware needed |
|---|---|---|---|
| **Llama 3.1 405B** | Frontier | Yes (Llama license) | Multi-A100 / H100 |
| **Llama 3.3 70B** | Near-frontier | Yes (Llama license) | 2×A100 or 1×H100 |
| **DeepSeek V3 671B** (MoE, ~37B active) | Frontier | Yes (MIT) | 4×A100 for full quality |
| **Qwen 2.5 72B** | Very capable | Yes (Apache 2.0) | 2×A100 |
| **Mistral Large 2 123B** | Near-frontier | Yes (research) | 2×A100 |
| **Phi-3.5 Mini (3.8B)** | Conversational | Yes (MIT) | Single GPU / CPU possible |
| **Llama 3.2 (1B / 3B)** | Small conversational | Yes (Llama license) | CPU possible |

The framework can deploy:
- **Mandela** as fine-tuned Llama 3.3 70B (security-tuned, locally hostable)
- **Justin Case** as Qwen 2.5 72B (Apache 2.0 — clean commercial licensing)
- **Edison** as DeepSeek V3 (frontier-class via MoE — efficient at inference)
- **Geometry / Scribe / Max Power** as smaller local models
- **API frontier (Claude / Gemini)** as escalation path for genuinely-hardest cases

Single-vendor dependency reduced. Vendor risk diversified. The graceful-degradation pattern applies per-agent.

---

## Tier-based routing for cost alignment

The commercial answer to *"who pays for which model"*:

| Tier | Local / cheap models | Open-source frontier | API frontier | Use case |
|---|---|---|---|---|
| **Free** | Yes (Phi-3, small Llama) | No | No | Casual users, light queries, regurgitation |
| **Standard** | Yes (7B–13B) | Limited | Limited (small quota) | Regular users, moderate complexity |
| **Premium** | Yes | Yes | Significant quota | Power users, complex queries |
| **Pro / Enterprise** | Yes | Yes | Unlimited / dedicated | Technical users, hardest queries, professional use |

The pricing model is structurally honest: users who need frontier reasoning pay for it; users who don't aren't subsidising those who do. The cost-of-service alignment is clean — the platform doesn't pretend frontier inference is free, doesn't bundle it into flat pricing that overcharges casual users, doesn't gate artificially.

This composes with `docs/BICOIN_BIDRIFT_FINANCE.md` directly: biCoin path provides 10% bonus on premium and pro tiers; audit chain records which model handled each query; usage is transparently tracked.

---

## The "master of everything" critique

Frontier-LLM development pursues the goal of a single model that knows everything. This produces:

- Increasing parameter counts (1B → 100B → 1T+)
- Increasing training cost (millions to hundreds of millions of dollars)
- Increasing inference cost (per-token costs roughly proportional to model size)
- Increasing latency (larger models are slower)
- Increasing vendor concentration (only a few orgs can train at this scale)

**The framework's alternative**: chain holds the knowledge; LLM holds the conversation. **Two separable concerns, each maintained at its own cadence.**

- Knowledge updates don't require retraining (chain entries added incrementally)
- Conversational improvements don't require re-encoding all knowledge (model swaps without losing facts)
- The "right size" for each agent is the smallest size that handles its scope, not the largest size that handles all scopes
- Model evolution doesn't break the framework — newer / better models slot into the same architecture

This is structurally cheaper and structurally more reliable than master-of-everything pursuit. **The master-of-everything goal becomes unnecessary when the platform doesn't ask any single model to be master of everything.**

---

## Composition with the framework

Each layer has its bounded property AND its variable property:

| Layer | Bounded | Variable |
|---|---|---|
| Math substrate | tanh / sech² primitives | Specific derivations |
| Chain integrity | SHA prev-hash discipline | Specific entries |
| Truth library | 64-constant scope | Adding constants incrementally |
| LLM substrate | Conversational competence requirement | Specific model choice |
| UI | SHA-anchored file format | Specific themes |
| Agent fleet | Per-specialist scope | Per-specialist model choice |

As LLM technology evolves, the chain doesn't have to change; the LLM choice updates within the same architecture. **The fleet is model-agnostic by design.**

---

## Honest hedges

- **Model sizes per specialist are empirical questions, not derived constants.** The 659M geometry size is anchored (BRT geometry: 13 layers = |PG(2,F₃)|). Other specialist sizes need testing. Per-operation sizing is empirical.
- **Open-source frontier requires substantial hardware.** Running Llama 3.3 70B locally needs serious GPU (multi-A100 or equivalent); not every deployment can host. Hybrid (some local, some API) is realistic for most stages.
- **Performance vs cost trade-offs need testing across operation classes.** A/B testing per agent + operation class will surface the right model choice. Pre-commitment is premature.
- **Tier-based pricing has political dimensions.** Free-tier users may complain about being routed to weaker models; premium users may expect *"the best"* indiscriminately. Communicating the tier model clearly matters as much as designing it well.
- **Open-source model licensing varies.** Llama license is permissive but not Apache; DeepSeek MIT; Qwen Apache 2.0; Mistral varies. Commercial deployment needs per-model licence review.
- **Frontier-API capabilities continue to evolve.** Claude / Gemini / GPT may add specific capabilities (long context, tool use, RLHF discipline) that open-source hasn't fully matched. The composition advantage requires staying current on capability comparison.
- **Inference infrastructure has its own complexity.** Serving 70B+ models at scale needs vLLM / TGI / SGLang or similar; model-serving operations is its own engineering discipline beyond the architecture design.

---

## Open questions (spec phase)

- **Per-agent model selection.** Specific model choice per agent (Llama 70B vs Qwen 72B vs DeepSeek for Mandela?) requires evaluation across security-task benchmarks.
- **Quantisation strategy.** 4-bit / 8-bit / fp16 — which precision for which deployment context? Affects hardware needs significantly.
- **MoE vs dense.** DeepSeek V3 is MoE; trades hardware needs for routing complexity. Worth evaluation per agent.
- **Fine-tuning strategy.** Per-agent fine-tuning on domain corpus (legal, security, scientific) vs zero-shot frontier. Trade-offs in accuracy vs maintenance cost.
- **Routing logic.** When does a query escalate from local to open-source frontier to API frontier? Heuristics, ML classifier, or LLM-decided routing all viable.
- **Cost monitoring.** Audit chain captures which model handled which query; spec-phase work on cost tracking and tier compliance.
- **Failover protocol.** When a specific model is unavailable (API outage, local GPU failure), how does the fleet route around? Spec-phase resilience design.

---

## Status

EXPLORATORY — fleet architecture proposal. The underlying agent roster is named in `CLAUDE.md`. The 659M geometry size is anchored. Other agent model-sizing requires empirical evaluation. The open-source-frontier composition is achievable today with available models.

The math layer is untouched. The fleet architecture composes with chain anchoring, audit chain, biCoin tier pricing, and graceful degradation across all stages.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud session on 2026-05-13. The heterogeneous-fleet observation, per-specialist sizing (Mandela frontier, geometry 659M, etc.), the open-source-has-caught-up insight, tier-based routing, and the master-of-everything critique were named by the user; the LLM contribution was structuring the model-size tables, the recall-vs-reasoning decomposition, the composition tables, and the open-questions list.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: framing-layer artifact, not a math derivation. The 659M geometry sizing is anchored (derived from PG(2,F₃) = 13 layers, per `gap199`); other agent sizes are empirically pending. Specific open-source model claims reference public model releases verifiable independently. LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the user's.
