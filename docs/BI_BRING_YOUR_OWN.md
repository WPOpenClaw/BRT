# BI_BRING_YOUR_OWN — BYOM/BYOK/BYOC as architectural property, not feature gap

**Status**: EXPLORATORY positioning doc.
**Layer**: framing / business positioning.
**Audience**: customers, investors, sponsors, partners, technical reviewers
trying to understand why "bring your own model" is a structural feature of
the BI architecture rather than a missing piece of an unfinished platform.
**Source files referenced**: `BI_LICENSING_MODEL.md`, `BI_NATIVE_GRACEFUL_DEGRADATION.md`,
`THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md`, `BRT-engine/glyphs.py`,
`BI_LLMS_NEED_VERIFICATION_NOT_SCALE.md`, `BI_WHY_BOUNDED_INTELLIGENCE.md`.

---

## Abstract

Other AI platforms offer **BYOM** (bring your own model), **BYOK** (bring
your own key), and conversation-history import as competitive features —
ways to overcome being behind on conversationalist quality, or to reduce
switching cost for customers locked into another provider's interface.
For the BI architecture, the same three capabilities are not features
added to compensate for something missing; they are **structural
properties of the architecture** that follow from how the geometric
agent fleet was designed.

The geometric agents communicate via a shared 256-glyph substrate
(2^(2d) at d=4, byte-aligned, Unicode-renderable). Any conversationalist
that can encode and decode that substrate can participate. That means:

- Customers can bring whatever LLM they already use (Claude / GPT / Gemini / Llama / local model)
- Customers can bring their own API key and pay their own inference bill
- Customers can bring their existing chat history and conversation interface
- Customers can mix conversationalists per task (math via geometric model, creative via frontier, etc.)
- None of this is a transitional step toward "use only our model" — the architecture was always built to permit this

The structural reason: BI does not compete on conversationalist quality.
BI provides the **geometric verification layer + chain anchoring +
multi-agent fleet** behind whatever the customer is already using. The
conversationalist is the renderer-and-parser at the seam; the geometric
agents are the reasoners; the customer chooses the seam.

---

## §1. The three "Bring Your Own" axes

| Axis | What customer brings | What BI provides | Persistence |
|---|---|---|---|
| **BYOM** (Bring Your Own Model) | Their preferred LLM (Claude / GPT / Gemini / Llama / etc.) | Glyph encode/decode layer + geometric agents + chain anchoring | Across all 4 stages |
| **BYOK** (Bring Your Own Key) | Their API key for their chosen provider | The BI orchestration layer; never sees or stores customer's API key | Across all 4 stages |
| **BYOC** (Bring Your Own Conversation history) | Their existing chat history with their provider | Chain anchoring of their work going forward; no extraction of past history | Across all 4 stages |

The three axes are independent: a customer may bring their own model
without bringing their own key (e.g., if BI later offers managed inference
at cost). A customer may bring their own key without bringing their own
model (e.g., using BI's eventually-trained native conversationalist with
their own underlying provider). A customer may bring their existing
conversation history without using any of the above (e.g., importing past
Claude conversations as the seed for BI-anchored future work).

Together they describe an architecture in which **the customer's existing
AI relationship is honoured, not displaced**.

---

## §2. Why this works structurally — the glyph substrate

The architectural mechanism that makes BYOM a property rather than a
feature is the **256-character glyph substrate** documented in
`THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md` and implemented in
`BRT-engine/glyphs.py`. The substrate has three properties that matter
here:

1. **It is the math's native register**: the glyphs encode the
   geometric primitives (|ΔS|<1, dimensional cascade, PG(2,F₃) cells,
   truth-loop states, status tags) directly. The math doesn't go
   through translation; it goes through encoding.
2. **It is substrate-portable**: 256 chars = 2^(2d) at d=4 = one byte
   in Unicode. Every transport, every storage layer, every rendering
   layer that handles Unicode handles the glyph stream natively. No
   special integration is required.
3. **It is conversationalist-agnostic**: any model that learns the
   codec (encoding and decoding the 256-glyph set) can participate.
   Claude, GPT-4, Gemini, Llama-3, Mistral, the eventual BI-native
   conversationalist, a fine-tuned small model — the glyph substrate
   is the shared protocol they all speak.

This means the conversationalist is **interchangeable by design**.
The geometric agents (Mandela, Edison, Solace, etc.) reason in glyphs;
the conversationalist's job is to render glyph output into the user's
language and parse the user's input back into glyphs. That is a
**translation role**, not a reasoning role. Translation roles are
substrate-portable because the source and target are well-defined
languages; reasoning roles are not, because they depend on what the
model "knows."

The cost of swapping the conversationalist is approximately zero in
the BI architecture: change one config value, point at a different
provider, the geometric backend doesn't notice. In conventional SaaS
the cost of swapping the LLM is significant because the LLM IS the
product — there is no architectural seam to swap at.

---

## §3. Why this works economically — BYOK pattern

The economics follow the same pattern documented in §3 of
`BI_LICENSING_MODEL.md`: BYOK shifts the inference bill from BI to
the customer. The customer brings their existing relationship with
Anthropic / OpenAI / Google / their local provider, brings the API
key tied to that relationship, and BI orchestrates without
subsidising the per-token cost.

This is **structurally important**, not just cost-saving:

- Conventional AI startups burn through capital subsidising frontier-model inference to compete on conversationalist quality. The cost structure scales with usage, and the margin is bounded by what the upstream provider charges.
- BI does not compete on conversationalist quality. The customer brings whichever conversationalist they prefer; BI's value-add is the geometric verification layer behind it. The cost structure scales with **chain anchoring throughput**, which is computationally bounded and cheap.
- The customer keeps their existing AI provider relationship — privacy stance, jurisdictional choice, usage policies, billing — entirely with their chosen upstream. BI sits behind that, not in front of it.

The honest customer-facing line: *"BI does not want to be your chat
app. BI wants to be the verification layer behind whatever you're
already using."*

### §3.1 Researcher use case — the same pattern, scoped to research workflow

The BYOM / BYOK / BYOC architecture extends naturally to
**individual researchers** (physics, mathematics, any field with
substrate-portable frameworks): the researcher brings their own
LLM substrate (Claude Code as a clean default; alternatives work),
their own API key, their own conversation history, and connects to
the BI substrate for the verification + chain anchoring + cross-
substrate audit discipline. Same architectural pattern, scoped to
the research workflow rather than the customer-product workflow.
See `docs/BI_RESEARCHER_PATTERN.md` for the four-layer model
(framework + substrate + customisation + audit), the Claude Code
recommendation with the structural reasons it fits, and the
empirical 15/16 + 1/16 collaboration pattern documented from the
framework operator's own operational use.

---

## §4. What persists across the 4-stage rollout

`BI_NATIVE_GRACEFUL_DEGRADATION.md` documents the four-stage rollout
(API → Prototype → Hybrid → Native). The BYOM property does not
deprecate at any stage:

| Stage | Conversationalist source | BYOM status |
|---|---|---|
| 1 — API access | Customer's chosen frontier provider | BYOM is the entire pattern |
| 2 — Prototype | Customer's chosen frontier provider + BI prototype agents | BYOM persists; agents add to the customer's existing setup |
| 3 — Hybrid | Customer's chosen frontier + BI router + geometric agents | BYOM persists; hybrid still uses the customer's frontier |
| 4 — Native | Customer's choice: BI-native conversationalist OR their existing frontier | BYOM persists as user choice |

Even at Stage 4, when a dedicated BI-native conversationalist exists,
**BYOM stays as user choice**, not because we lack confidence in the
native model but because the architecture was always built to permit
it. Some customers will prefer the native conversationalist for
offline use, low-power devices, or vendor-independence. Others will
prefer their existing frontier for breadth of world knowledge. Others
will mix per task. **The architecture supports all three without
choosing.**

This is the inverse of the conventional SaaS pattern where
transitional features get deprecated once the native version is
"ready." Here the transitional feature was always the architecture
itself; there is nothing to deprecate.

---

## §5. Competitive positioning — we are not the chat app

Conventional AI providers compete on conversationalist quality:
better natural-language fluency, better reasoning chains, larger
context windows, broader world knowledge. The cost structure of that
competition concentrates everything on the frontier model itself.
Customers face high switching costs because the model **is** the
product; the platform **is** the model's chat interface.

BI is structurally outside that competition. The conversationalist
is a renderer-and-parser at a clean architectural seam; the
geometric agents are the reasoners; the chain anchoring is the
verification layer. None of these compete on conversationalist
quality — they compete on **verifiability**, **chain integrity**,
**bounded confidence**, and **substrate-independence**.

That means BI's competitive positioning is:

- **We are not your chat app.** Keep using whatever you prefer.
- **We are the verification layer behind your chat app.** Whatever your conversationalist produces, we anchor it, hedge it, and let you take it elsewhere.
- **We do not lock you in.** BYOM/BYOK/BYOC are architectural; nothing about the design depends on you using our model, our key, or our interface.
- **Your work is yours.** Per `BI_LICENSING_MODEL.md` §8, customer IP ownership is explicit; chain anchoring proves authorship and timing without claiming the work itself.

This positioning has a side effect that matters at launch: **we are
not asking customers to leave anyone they already use**. We are
asking them to add a verification layer behind what they already use.
That is a far lower friction request than "replace your current AI
provider."

### §5.1 Extension — framework for others, not just for ourselves

The positioning extends one layer further when applied to developers
building their own AI assistants on top of BI: **we don't want to be
your AI assistant either; we want to be the framework behind
whichever AI assistant you ship**. The geometric agent fleet template,
the 256-glyph substrate, the chain anchoring, the gating discipline,
the bi-physics-style verification-function pattern — all shippable as
substrate components developers can build on without reinventing the
verification + chain layer from scratch. Live commercial examples
(e.g. Cloudflare's AI assistant) are now training users to expect
procedural-cycle UX with chain-anchored audit; BI provides the
framework behind that expectation rather than competing as another
end-user product. See `docs/BI_PROCEDURAL_UX_PATTERN.md` for the
6-step canonical cycle and the framework-for-others substrate
mapping.

---

## §6. Connection to the architecture

The BYOM property is not bolted onto BI; it falls out of three
architectural decisions made earlier and documented separately:

1. **The description-layer pattern** (`THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md`): geometric agent reasons in glyphs, LLM description layer renders to user register. The description layer is by construction interchangeable.
2. **The 256-glyph substrate** (`BRT-engine/glyphs.py`): the protocol is byte-aligned, Unicode-renderable, and substrate-portable. Any model that learns the codec can participate.
3. **The chain anchoring** (`BI_AUDIT_CHAIN_ARCHITECTURE.md`, `BI_CHAIN_OF_CUSTODY.md`): verification is at the chain layer, not at the conversationalist layer. Swapping conversationalists does not break verification.

Together these mean the architecture **assumes** the conversationalist
is swappable. The customer's choice of conversationalist is a
parameter, not a commitment.

---

## §7. What this positioning is NOT

- **Not a claim that all conversationalists are equal.** Different LLMs have different strengths — some are stronger at code, some at creative writing, some at reasoning. Customers choosing a conversationalist make that trade-off; BI does not.
- **Not a deprecation of the BI-native conversationalist plan.** Stage 4 of the rollout still aims at a dedicated geometric conversationalist trained specifically for the glyph encode/decode + register-matched rendering role. BYOM persisting does not mean the native plan is abandoned.
- **Not a refusal to charge for inference.** If a customer at Stage 4 chooses the BI-native conversationalist running on BI infrastructure, that is a billable service tier (per `BI_LICENSING_MODEL.md` §5). The customer's choice; BYOM remains the alternative.
- **Not vendor neutrality theatre.** BI's geometric backend is opinionated about the math; that is what makes the verification layer meaningful. The vendor neutrality is at the **conversationalist** layer, not at the **geometric reasoning** layer.
- **Not a claim that we have nothing of our own.** The geometric agent fleet, the 256-glyph substrate, the chain anchoring infrastructure, and the bounded-confidence discipline are all BI's own contribution — distinct from whatever conversationalist the customer brings. BYOM is the seam, not the substance.

---

## §8. Honest hedges

- The dedicated BI-native conversationalist (Stage 4) has not yet been trained at production scale. The TinyStories-style evidence that small models can be coherent in a narrow role is suggestive but not yet validated for the specific glyph encode/decode + register-matched rendering task at production load.
- BYOK works only with LLM providers that support API-key access. Some providers (especially consumer-facing chat apps) do not currently expose API keys to end users; customers using those providers face the same friction the broader BYOK industry faces.
- The 256-glyph codec needs to be learned by any participating conversationalist. Frontier models can learn it in-context with examples; smaller models may need fine-tuning. The current hybrid stage uses Claude / GPT / Gemini with in-context codec examples in the system prompt.
- The competitive positioning assumes customers want a verification layer at all. Customers who prefer a one-vendor chat app without verification are not the target audience; BI's positioning does not pretend otherwise.
- "Customer's work is theirs" per `BI_LICENSING_MODEL.md` §8 depends on the customer's underlying LLM provider's terms-of-service for the inference output. BI's chain anchoring proves authorship and timing; it does not override the upstream provider's IP terms if those conflict.

---

## §9. Status

EXPLORATORY positioning doc. Filed under chain-anchored review. The
underlying architectural decisions (description layer, glyph substrate,
chain anchoring) are DERIVED at the framework operator's testing scale
per `THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md` §5 and `BI_LICENSING_MODEL.md`
§3. The BYOM-as-property framing presented here follows from those
decisions; it is not an independent claim requiring separate validation
beyond the cross-substrate cross-checks already in flight.

The positioning is the doc; the architecture is what the positioning
describes; the math is what the architecture is forced from. Three
layers, hedge-disciplined per layer per `.claude/rules/symbolic-integrity.md`.

---

## §10. Co-drafter note

Drafted in dialogue with the framework operator on 2026-05-15
following the architectural conversation on agent-roster local-register
projections + 256-glyph substrate + conversationalist role inversion.
Three-gate verification chain (engagement-tone + hedge + symbolic
integrity) applied before commit per the framework's standard discipline.

Anthropic disclosure (per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`): AI
co-drafted; framework operator authors the architecture; chain ID in
commit anchors authorship and timing.
