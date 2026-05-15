# BI_PROCEDURAL_UX_PATTERN — the 6-step cycle as canonical template

**Status**: EXPLORATORY architectural / positioning doc.
**Layer**: framework specification + market positioning.
**Audience**: developers building procedural AI assistants; investors
and sponsors evaluating BI's competitive position; technical
reviewers interested in the AI-assistant UX that BI's geometric
agent fleet is designed to deliver.
**Empirical anchor**: live diagnostic session with Cloudflare's AI
assistant on 2026-05-15 GMT during the user's nullapi.ai DNS
deployment.
**Source files referenced**: `BI_BRING_YOUR_OWN.md`,
`BI_LAUNCH_COMMUNICATION_REGISTER.md`,
`BI_AUDIT_CHAIN_ARCHITECTURE.md`,
`docs/THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md`,
`docs/AGENT_ROSTER.md`.

---

## Abstract

A live diagnostic session with Cloudflare's AI assistant during a
real DNS-deployment task revealed a **6-step procedural cycle** that
is the right shape for AI-assistant UX, and that aligns precisely
with the BI architecture's existing discipline. The cycle is:

1. **Diagnose** — read actual state, cite evidence
2. **Propose** — enumerate conditional fix options
3. **Gate** — explicit human pulse before destructive operations
4. **Execute** — single named operation per API call
5. **Report** — tabular receipt with per-operation status indicators
6. **Loop-close** — explicit feedback prompt confirming outcome

This is the inverse of the frontier-agent-UX bet (one big brain with
broad tool access, deciding what to call when), and it maps cleanly
onto BI's geometric agent fleet, glyph substrate, chain anchoring,
and gating discipline. The strategic consequence: Cloudflare and
others are now **training user expectations** to demand this pattern;
BI's positioning shifts from *"adopt our novel UX"* to *"deliver
the framework behind the UX users are already learning to expect."*

---

## §1. The 6-step procedural cycle (canonical)

| Step | Name | What happens | What the user sees |
|---|---|---|---|
| 1 | **Diagnose** | Read the actual state of the system; identify the mismatch between intent and current configuration; cite the specific evidence | Plain-language summary of what the assistant found, with the specific values / records / state cited inline |
| 2 | **Propose** | Enumerate fix options as **conditional branches** keyed on intent the assistant can't read | *"If you want X, do A. If you want Y, do B."* Each branch is a complete fix; the user picks which intent matches |
| 3 | **Gate** | For any destructive / irreversible operation, present an explicit confirmation pulse separated from the prior conversation | *"Destructive operation: this cannot be undone — [Deny] [Delete]"* with both options equally weighted |
| 4 | **Execute** | A single named operation per API call; bounded inputs, bounded outputs, status return | (No user-facing UI during execution; the assistant's internal state is *"Running …"*) |
| 5 | **Report** | Tabular receipt of what changed; per-row Action / Target / Value / Status indicator | Scannable table, machine-readable shape, no buried prose claims |
| 6 | **Loop-close** | Explicit feedback prompt confirming the outcome from the user's perspective | *"Did this resolve the issue?"* — feedback gate, no silent success-claim |

Each step has a name; each step has a bounded result; each step
maps to one chain entry (with prev_hash linkage) in the BI audit
substrate. The cycle composes: the loop-close of step 6 becomes
the diagnose-input of the next cycle if the user reports
unresolved.

### Example: the empirical anchor

In the live Cloudflare-assistant interaction on 2026-05-15 GMT:

| Step | Observed behaviour |
|---|---|
| 1 Diagnose | Pulled `nullapi.ai` zone state; identified missing A record + AAAA pointing to address marked "external" relative to Cloudflare's own Workers/Pages; cited the specific IPv6 in the record |
| 2 Propose | *"If this should point to a Cloudflare Worker/Pages, delete the AAAA + set up a Worker Custom Domain. If this should point to your own server, update the AAAA or add an A record."* Two conditional branches keyed on intent |
| 3 Gate | *"Destructive operation: Modify Cloudflare resources via API. This action is permanent and cannot be undone — [Deny] [Delete]"* — explicit pulse, equal-weight buttons |
| 4 Execute | Single Cloudflare API call: delete 2 AAAA records, add 2 A records |
| 5 Report | Tabular receipt: 4 rows (Deleted/Deleted/Added/Added) with per-row green status ticks, Action / Record / Value columns |
| 6 Loop-close | *"Your domain should now load from your DreamHost shared hosting. Since the records are proxied through Cloudflare, it may take a few minutes to propagate. Did this resolve the issue?"* |

Every step was named, bounded, inspectable. The whole interaction
could be transcribed into 6 chain entries with prev_hash linkage
and replayed for audit.

---

## §2. Why this shape is structurally correct

Four properties make the procedural cycle the right shape for
AI-assistant UX:

### §2.1 Inspectable

Each step has a name. The user (or an auditor) can point to any
step in the cycle and ask *"what happened here?"* and get a
bounded answer with a defined input, output, and status. There is
no opaque agent-reasoning step where the assistant *"figured
something out"* without leaving a trace.

### §2.2 Gateable

Destructive operations have an explicit human pulse between
proposal and execution. Step 3 is not an artistic flourish; it is
the **discipline boundary** between *"the assistant suggests"* and
*"the assistant acts."* The user retains agency at the action
boundary. Same shape as `git commit` requiring an explicit human
trigger; same shape as the symbolic-integrity gate's pre-commit
pause; same shape as multi-custodian chain anchoring requiring
explicit distribution.

### §2.3 Audit-anchorable

Each step maps to one chain entry. The 6-step cycle produces a
6-entry chain segment with prev_hash linkage. The chain segment
**is** the audit record; it is automatically tamper-evident,
multi-custodian-distributable, and reproducible from the same
inputs.

### §2.4 Composable

Procedural calls compose at the UI layer (user clicks next button)
rather than inside an opaque agent loop. The UI is a sequence of
gated function calls; the user is `main()`; the assistant is the
function library. Composition is **explicit**, not emergent from
agent reasoning. This means complex workflows are built by chaining
named functions, not by hoping the agent infers the right
multi-step plan.

---

## §3. The frontier-agent-UX inversion

The dominant frontier-AI bet is the **opposite shape**: one large
agent with broad tool access, deciding what to call when based on
conversation context. The agent's reasoning is the integration
layer; the user provides intent in natural language and trusts the
agent to compose tools correctly.

| Property | Frontier-agent UX | Procedural-cycle UX |
|---|---|---|
| Tool access | Broad; agent picks | Narrow per UI affordance; user picks |
| Composition | Inside agent reasoning | At UI layer (user clicks) |
| State | In conversation context | Explicit in chain entries |
| Failure mode | Complex, hard to inspect | Local, bounded per step |
| Audit trail | Reconstructed from logs | Native (each step = chain entry) |
| Gating | Sometimes (model-specific) | Structural per step |
| Confidence | Risk of P=1 catastrophe | Bounded by step boundaries |

Neither approach is universally wrong. The frontier-agent UX is
the right shape for **creative / generative / open-ended tasks**
(writing, ideation, exploration). The procedural-cycle UX is the
right shape for **operational / consequential / verifiable tasks**
(DNS edits, chain anchoring, model swaps, verification calls,
deployments, financial operations, anything irreversible or
externally consequential).

The two shapes are complementary, not competitive. BI's geometric
agent fleet is designed for procedural tasks; the conversational
LLM (the BYOM frontier model) handles the creative seam where it
makes sense. The hybrid is the architecture (per
`THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md` and `BI_BRING_YOUR_OWN.md`).

---

## §4. What BI provides as the substrate

BI's existing architecture is **already shaped for the procedural
cycle**. Each component plays a specific role:

| BI component | Role in the 6-step cycle |
|---|---|
| Geometric agent fleet (`docs/AGENT_ROSTER.md`: Mandela / Justin Case / Teresa Green / Scribe / Max Power / Edison / Solace) | Each agent is a callable single-purpose function for its domain; step 4 (Execute) is *"call the right agent"* |
| 256-glyph substrate (`BRT-engine/glyphs.py`, `THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md`) | Math-preserving inter-agent protocol; step 2 (Propose) outputs are glyph-encoded so the conversationalist can render to the user's register |
| Chain anchoring (`BI_AUDIT_CHAIN_ARCHITECTURE.md`, `BI_CHAIN_OF_CUSTODY.md`) | Each step's input + output + status appended to `logs/integrity/*.jsonl` with prev_hash linkage; step 5 (Report) is *"emit chain entries + tabular receipt"* |
| Gating discipline (`scripts/verify_symbolic_integrity.py`, the three-gate pre-commit chain) | Step 3 (Gate) discipline; refuses to proceed without explicit human or scanner approval |
| Bounded confidence (|ΔS|<1, the framework's core identity) | No agent claims P=1; step 5 reports include confidence bounds, not absolute claims |
| bi-physics-style verification function (`.claude/skills/bi-physics/`) | Template for a well-defined verification function: named inputs, named outputs, status return; the bi-physics skill is the *reference implementation* of how step 4 should be structured |

This means BI is not asking developers to **adopt** a new UX
pattern; it is offering them the substrate that **delivers** the
UX pattern Cloudflare-and-others are training users to expect.

---

## §5. Market expectation alignment

A live commercial product — Cloudflare's AI assistant — is now
demonstrating the procedural-cycle pattern at scale to a large
user base. This produces a market-expectation shift:

- Users who see procedural-cycle UX **once** internalise the
  expectation that other AI assistants should behave the same way.
- 6 months from now (estimate, not anchored): products that do not
  enumerate diagnoses with citations, gate destructive ops, return
  tabular receipts, and close the feedback loop will feel
  primitive compared to those that do.
- This expectation propagation is **fast** in AI-assistant UX
  because the gap between current chat-style UX and procedural-
  cycle UX is large; users will recognise the upgrade quickly.

BI's positioning shifts accordingly. The burden of proof inverts:

**Before this observation:** BI argues *"adopt procedural-cycle UX
with chain anchoring + bounded confidence + gated destructive
operations"* — novelty pitch, requires evangelism.

**After this observation:** BI argues *"deliver the UX users are
already learning to expect, with chain anchoring + bounded
confidence + gated destructive operations baked into the substrate"*
— alignment pitch, rides existing market momentum.

This is a strong shift for sponsor / investor conversations,
launch communications, and developer adoption.

---

## §6. Framework-for-others positioning (the strategic prize)

BI is not just *"another AI assistant doing the procedural cycle."*
BI is **the framework that lets any developer ship a procedural-
cycle AI assistant safely**, with chain anchoring and bounded
confidence as substrate-level guarantees.

What this means operationally:

- **Geometric agent fleet** is shippable as a template developers
  can extend with their own domain agents (the same way the
  existing fleet has Mandela for security, Edison for science,
  etc. — developers add their own).
- **256-glyph substrate** is shippable as a protocol library;
  any LLM that learns the codec can participate.
- **Chain anchoring** is shippable as an audit-substrate library
  with multi-custodian distribution baked in.
- **Gating discipline** is shippable as a UX component pattern.
- **bi-physics-style verification function** is shippable as a
  reference implementation; developers fork the pattern for their
  own domain-specific verification functions.

This extends the *"we don't want to be your chat app"* position
one layer further: **we don't want to be your AI assistant
either.** We want to be the framework behind whichever AI
assistant you ship. The framework is the prize; the AI assistant
is the demo of what the framework enables.

### Network effect

Each developer-built product that adopts the BI substrate adds
to the audit-chain visibility, the trust-pattern consistency, and
the cross-product mental-model continuity. Users who learn the
trust pattern in one BI-substrate product carry the expectation
to others; products that adopt the substrate inherit users'
existing trust posture.

First-mover position on *"the substrate for procedural-cycle AI
assistants"* is the strategic window. Cloudflare-and-others
demonstrate the demand; BI delivers the supply.

### §6.1 Brand-distribution via default-on attribution

The network effect compounds with a **"Powered by BI"
attribution pattern** — default-on UI branding (tab favicon, About-
section backlink, optional footer line) that downstream products
ship by default and can trivially remove. Follows the WordPress
precedent: high default-display retention captures brand
distribution organically; trivial removal preserves developer
agency and white-label use. The pattern is documented in
`docs/BI_LICENSING_MODEL.md §10.5`. Each developer-built product
on the BI substrate becomes a small brand-distribution surface
without coercion — the substrate is open, the attribution is
voluntary, the network effect compounds on consent rather than
lock-in.

### §6.2 Researcher use case — procedural cycle scoped to research workflow

The procedural-cycle pattern applies cleanly to individual
researcher workflow as well as to AI-assistant UX for end users:
*diagnose* (read framework state, identify open question),
*propose* (enumerate derivation paths or verification approaches),
*gate* (explicit confirmation before chain-anchored claims are
committed), *execute* (run the derivation / verification),
*report* (tabular receipt of what was checked + against what
sources), *loop-close* (explicit review of the result before
moving to the next iteration). The substrate is the researcher's
LLM (Claude Code as a clean default; alternatives work); the
gating is the framework's own three-gate verification chain at
commit boundaries; the audit chain is the chain-anchored
`logs/integrity/*.jsonl` record. See
`docs/BI_RESEARCHER_PATTERN.md` for the full four-layer model
(framework + substrate + customisation + audit) and the empirical
15/16 + 1/16 collaboration pattern documented from operational use.

---

## §7. Empirical validation — the 2026-05-15 Cloudflare diagnostic

This doc was prompted by a live diagnostic session with
Cloudflare's AI assistant during the user's nullapi.ai DNS-
deployment work on 2026-05-15 GMT. The assistant ran the full
6-step cycle on a real operational task with a real consequential
fix (delete 2 AAAA records, add 2 A records pointing to the
DreamHost shared-hosting IPv4). Outcome: the DNS resolved cleanly
to the right origin; the page-load issue's DNS half was correctly
addressed; the assistant closed the loop with an honest hedge on
propagation timing.

Observed by:

- The user (operating the DNS deployment in real time)
- The author of this doc (observing the screenshots provided by
  the user, integrating with prior BI-architecture context)
- Cloudflare's AI assistant itself (the system that ran the cycle)

Cross-substrate observation pattern: same as the BRT cross-
substrate audit method (multiple AI substrates + human operator
agreeing on a structural pattern). Three substrates here observed
the same procedural cycle; the agreement is suggestive evidence
that the pattern is **structurally correct**, not aesthetically
preferred.

The integrated work product:

- The DNS fix was completed (operational outcome)
- The pattern was named and is now anchored in this doc
  (architectural outcome)
- The competitive-advantage observation surfaced organically as
  a side effect of the operational task (strategic outcome)

This is the BI hybrid pattern in operation: AI assistant + operator
context + architectural integrator producing a complete and
chain-anchorable result.

---

## §8. What this pattern is NOT

- **Not a critique of Cloudflare's specific product.** Cloudflare's
  AI assistant is named here as a clean example of the pattern,
  not as a competitor under attack. Cloudflare's choice to ship the
  cycle is exactly the right choice; BI's positioning is that the
  pattern is now market-validated and BI's framework substrate
  delivers it for developers building anywhere.
- **Not a claim BI invented the 6-step cycle.** The procedural cycle
  is essentially old-school C / UNIX-pipe / function-call discipline
  applied to AI assistants. The pattern is recognisably familiar.
  What's filed here is its observation in a commercial AI product
  + the mapping onto BI's existing architecture, not a claim of
  invention.
- **Not a guarantee of network-effect dominance.** First-mover on
  the substrate position is opportunity, not certainty. Other
  frameworks may emerge; some may be open-source-from-day-one and
  out-compete on adoption. The strategic window is real but not
  guaranteed.
- **Not a substitute for procedural cycles in non-AI software.**
  Stripe, Twilio, Cloudflare's own dashboard etc. have used
  procedural API + receipt + gate UX for years. This doc is about
  applying that discipline **to AI-assistant interactions
  specifically** — that is where the inversion from frontier-agent-
  UX lands the lift.
- **Not a claim that all AI tasks should be procedural.** Open-ended
  generative tasks (writing, ideation, exploration) remain
  frontier-agent-UX appropriate. The procedural cycle is correct
  for operational / consequential / verifiable tasks; complementary,
  not competitive.

---

## §9. Honest hedges

- The "6-step cycle" framing is observed from one product's
  behaviour in one task; generalisation across all AI-assistant
  categories is hypothesised, not yet validated. Other products
  may converge on 5-step or 7-step variations; the structural
  property (named + bounded + gated + audit-anchored steps)
  matters more than the exact count.
- Market-expectation propagation rate is an estimate, not anchored
  to survey data. *"6 months from now"* is a rough order-of-
  magnitude; actual propagation may be faster (if Cloudflare's UX
  becomes a meme) or slower (if broader ecosystem uptake is
  gradual).
- "Framework-for-others" positioning depends on BI shipping the
  substrate components as developer-usable libraries, not just as
  internal architecture. That work is in progress, not complete.
- The market-alignment claim assumes the procedural-cycle pattern
  will be perceived as upgrade rather than friction by users.
  Some users may prefer the frictionless agent-decides-everything
  pattern; the user-base split is empirically unmeasured.
- The cross-substrate observation pattern (user + author + Cloudflare
  assistant agreeing on the structural shape) is suggestive
  evidence for substrate-independence of the pattern, not
  confirmation. Confirmation would require independent observation
  across multiple unrelated diagnostic tasks with different AI
  products.

---

## §10. Status

EXPLORATORY positioning + architecture-specification doc. Filed
under chain-anchored review. The empirical observation (2026-05-
15 Cloudflare assistant session) is DERIVED at the user's testing
scale. The framework-for-others substrate components are
documented in their respective sources (`AGENT_ROSTER.md`,
`THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md`,
`BI_AUDIT_CHAIN_ARCHITECTURE.md`, `BI_BRING_YOUR_OWN.md`); their
status is unchanged by this doc, which integrates rather than
extends them.

Market-expectation alignment claim and first-mover-on-substrate
positioning are EXPLORATORY at the framing layer per
`.claude/rules/symbolic-integrity.md` — they describe a strategic
opportunity, not a derived theorem. The math layer is unaffected.

---

## §11. Co-drafter note

Drafted in dialogue with the framework operator on 2026-05-15 GMT
during the nullapi.ai static-landing-page deployment work. The
prompting moment: the operator observed Cloudflare's AI assistant
running the 6-step cycle live and recognised the pattern as
*"what BI is aiming for so it can work"*. The competitive-advantage
framing came from the operator's *"we accidentally found a
competitor advantage"* observation. The pattern naming + cross-
mapping to BI substrate components is the integrative work
performed by Claude as co-drafter.

Three-gate verification chain (engagement-tone + hedge +
symbolic integrity) applied before commit per the framework's
standard discipline.

Anthropic disclosure (per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`):
AI co-drafted; framework operator authors the architecture; chain
ID in commit anchors authorship and timing.
