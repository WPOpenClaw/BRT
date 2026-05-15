# BI Licensing Model — Framework, BYOK, Commercial Tiers

**Status:** EXPLORATORY (commercial / legal positioning; framing-layer artifact, not a math claim)
**Date:** 2026-05-15
**Slot:** the licensing model for the BI framework — how the MIT-licensed framework interacts with customer LLM accounts (bring-your-own-key), commercial subscription tiers, and the explicit no-LLM-resale posture.

**See also:** `/LICENSE` (MIT license file at repo root),
`docs/SUBSCRIPTION_TIER_REVIEW.md` (cross-product pricing tier review),
`docs/BI_BOUNDED_SAFETY_ARCHITECTURE.md` (three-tier open / proprietary / private architecture),
`docs/BI_FLEET_MODEL_SIZING.md` (multi-vendor LLM strategy),
`docs/BICOIN_BIDRIFT_FINANCE.md` (financial structure),
`docs/REPO_SEPARATION_PLAN.md` (BRT / badapi / nullapi org structure).

---

## Abstract

The BI framework's licensing model separates concerns cleanly across four customer-relationship layers, allowing the framework to operate commercially without reselling LLM access from any specific provider. The framework code is MIT-licensed; commercial tiers monetise the framework's value-add features and infrastructure; LLM access is **bring-your-own-key (BYOK)** from each customer's chosen provider; and the *"resell Claude"* (or any other LLM) question is sidestepped entirely by not needing to.

This model:
- Avoids vendor-lock-in for customers (use any LLM)
- Avoids resale licensing ambiguity for the framework (we sell framework, not LLM access)
- Aligns with industry-standard BYOK pattern (VS Code, Cursor, Continue.dev, LangChain, etc.)
- Composes with the framework's broader vendor-neutrality
- Eventually transitions to optional BI-native when the framework's own models are operational

---

## §1. The four-layer customer-relationship model

The framework's commercial operation has four distinct relationships:

| Layer | Who relates to whom | What's covered |
|---|---|---|
| **A. Developer with LLM provider** | The framework's developers (currently solo: Stu Art) with Anthropic (Claude Code Pro Max 20x) | Professional use for in-house development; produces work that may be commercial; does NOT resell Claude |
| **B. Framework code** | Framework MIT-licensed by Stu Art | Open source; anyone can use, fork, modify, sell derivative works; standard MIT permissions |
| **C. Customer with their LLM provider** | Framework's customers with their chosen LLM provider (Anthropic / OpenAI / Google / open-source via Together / Mistral / etc.) | Customer's own API key; their account; their billing; their provider's terms |
| **D. Customer with the framework** | Framework's customers subscribe to commercial tier | Pays for framework features, infrastructure, support, value-add capabilities; brings own LLM key |

Each layer is independent. No layer requires the framework to resell LLM capacity, intermediate billing, or absorb LLM provider terms for the customer.

---

## §2. MIT base license — what's open

The framework's open-source core is licensed under MIT (per `/LICENSE`):

> Copyright (c) 2024-2026 Stu Art (ORCID: 0009-0004-8489-0449)
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so...

MIT is the permissive choice — chosen deliberately because:

- **Maximum adoption** — no friction for academic, commercial, or hybrid use
- **No commercial restriction** — anyone can use the framework for commercial purposes including selling derivative works
- **No copyleft** — derivatives don't need to be open-source (allows proprietary product layer)
- **Patent-grant clarity** — MIT does not include explicit patent grants (consider Apache 2.0 if patent grants matter for specific use cases)
- **Industry-standard** — most permissively-licensed tools use MIT or Apache 2.0

What's covered by the MIT license:

| Component | License coverage |
|---|---|
| Gap scripts (gap1-300+) | MIT |
| Truth library (gap177/178) | MIT |
| Verification scripts | MIT |
| Chain anchoring infrastructure | MIT |
| .solace format specification | MIT |
| BRT-engine modules | MIT |
| Reference implementations | MIT |
| Tools used to build products | MIT |
| Documentation | MIT |
| Framework-level UI components | MIT |

What's not covered by MIT (commercial / proprietary layer):

| Component | Status |
|---|---|
| Specific commercial products (Drift, biTrade, etc.) | Proprietary (per three-tier architecture, `BI_BOUNDED_SAFETY_ARCHITECTURE.md`) |
| Optimised versions of framework code | Proprietary |
| Customer-facing UX details for commercial products | Proprietary |
| Specific training datasets / fine-tuned models | Proprietary |
| Specific business logic for commercial products | Proprietary |

The line: **framework + tools = open**; **specific commercial product implementations = proprietary**. Same pattern as Linux (kernel open; distributions proprietary), PostgreSQL (database open; enterprise features proprietary), etc.

---

## §3. Bring-your-own-key (BYOK) — the LLM access pattern

The framework operates as **vendor-neutral** at the LLM layer. Customers bring their own LLM access.

### §3.1 Why BYOK

| Reason | Effect |
|---|---|
| **No LLM resale licensing ambiguity** | Framework doesn't sell Anthropic / OpenAI / Google capacity; sidesteps resale terms |
| **Customer chooses their LLM** | No vendor lock-in; customer agency preserved |
| **Customer pays LLM provider directly** | Framework doesn't bear LLM costs; transparent billing |
| **Compliance / privacy at customer's provider** | Customer's chosen terms apply; framework doesn't intermediate sensitive data |
| **Framework value clear** | Framework charges for framework features, not for LLM resale margin |
| **Vendor failover natural** | If customer's LLM provider has issues, customer swaps providers themselves |

### §3.2 Industry-standard pattern

BYOK is the standard pattern for AI development tools and integrations:

| Platform | BYOK approach |
|---|---|
| VS Code | Bring GitHub Copilot / OpenAI / Anthropic / etc. credentials |
| Cursor | Bring API keys for various providers |
| Continue.dev | BYOK for OpenAI, Anthropic, Ollama, local models |
| LangChain / LlamaIndex | BYOK for whatever LLM the app uses |
| OpenWebUI | BYOK for any OpenAI-compatible API |
| Most enterprise AI integrations | OAuth or API token from customer's account |

The framework follows this pattern; nothing novel in the BYOK choice itself, which is good — established legal / compliance practice across the industry.

### §3.3 Supported LLM providers (at launch)

The framework's vendor-neutral architecture supports:

| Provider | Use case |
|---|---|
| **Anthropic Claude** | Frontier reasoning; long context; safety discipline |
| **OpenAI GPT** | Frontier reasoning; tool use; broad capability |
| **Google Gemini** | Long context; multi-modal |
| **Mistral** | Open-source frontier; European compliance |
| **Llama (Meta) via Together / Replicate / etc.** | Open-source frontier; on-premises option |
| **Qwen (Alibaba) via various hosts** | Open-source frontier; multi-lingual strength |
| **DeepSeek** | Open-source frontier; reasoning-optimised |
| **Local models via Ollama / vLLM / etc.** | On-premises; full control; no API cost |
| **BI native (eventually)** | Framework's own bounded-substrate models when operational |

Customers configure their preferred provider(s) via UI; multiple providers can be configured simultaneously for failover.

### §3.4 OAuth where supported

Where providers offer OAuth (cleaner than raw API key management), the framework prefers OAuth:

- OAuth tokens auto-rotate
- Permissions are scoped
- Revocation is provider-managed
- Customer doesn't expose raw API keys to framework

Where OAuth is unavailable, raw API keys are accepted with appropriate encryption-at-rest on customer device or framework infrastructure per customer's choice.

### §3.5 BYOM — bring your own model (architectural property)

BYOK pairs with **BYOM** (bring your own model) and **BYOC** (bring your own conversation history) as the three "Bring Your Own" axes. The customer brings whichever LLM they prefer (Claude / GPT / Gemini / Llama / a local model), brings the API key for that provider's relationship, and can import their existing conversation history. The geometric agent fleet sits behind whatever the customer chooses — the conversationalist is the renderer-and-parser at a clean architectural seam; the geometric agents are the reasoners.

Crucially, BYOM is **not a transitional feature**: it persists across all four stages of the `BI_NATIVE_GRACEFUL_DEGRADATION.md` rollout, including Stage 4 when a dedicated BI-native conversationalist exists. Customers can use the native model, their existing frontier, or mix per task. The architecture was always built to permit this.

The structural reason: the 256-glyph substrate (2^(2d) at d=4, byte-aligned, Unicode-renderable) makes the conversationalist swappable by design. Any model that learns the codec can participate. The geometric backend doesn't care which conversationalist is decoding glyphs for the user.

Full positioning: see `docs/BI_BRING_YOUR_OWN.md`.

---

## §4. The "we don't resell Claude" stance — explicit

The framework explicitly does **not**:

| What we don't do | Why |
|---|---|
| Sell Claude API access to customers | That would require an Anthropic resale agreement which Pro Max 20x doesn't include |
| Intermediate billing for Claude API | Avoids resale licensing ambiguity |
| Operate as a multi-tenant Claude proxy | Per-user-account framing keeps each customer's relationship direct |
| Resell OpenAI / Google / any other LLM | Same principle applied universally |
| Embed Claude / GPT capacity in product pricing | Framework pricing covers framework value-add; LLM cost stays with customer |

What we **do**:

| What we do | Scope |
|---|---|
| Use Anthropic Pro Max 20x for our own in-house development | Standard professional subscription use; produces work product (framework code, documentation, models) which is sold under MIT or commercial terms |
| Integrate with customer's chosen LLM via their API key / OAuth | BYOK pattern; customer's account; customer's terms |
| Charge customers for framework features and infrastructure | Pricing tier covers framework value, not LLM resale |
| Eventually offer BI native option | When framework's own LLM is operational, customer can pick "use framework's BI native" instead of external |

This stance:
- Stays within Anthropic Pro Max 20x terms (professional use)
- Avoids the resale-without-enterprise-agreement question
- Preserves customer agency on LLM choice
- Sidesteps legal ambiguity entirely

---

## §5. Commercial tier structure

Subscription tiers monetise framework value-add features. The detailed tier pricing is in `docs/SUBSCRIPTION_TIER_REVIEW.md`; this section gives the licensing structure:

| Tier | What's included | LLM access |
|---|---|---|
| **Free** | Open-source framework (no subscription required); reference implementations; documentation | None bundled; customer can configure BYOK or use local model |
| **Standard** | Framework + standard features + community support | BYOK |
| **Premium** | Framework + advanced features + priority support + chain-anchored audit + Q&A allowances | BYOK |
| **Pro** | Framework + all features + Pro audit + Pro compliance + Pro analytics + biCoin integration + biTrade premium | BYOK |
| **Enterprise** | Pro + SSO + RBAC + Custom training + Compliance certifications + Dedicated support + SLA | BYOK with bulk-API discounts where framework has commercial agreement with LLM provider |

The framework's pricing covers the framework. LLM access is the customer's separate cost.

---

## §6. Per-jurisdiction legal considerations

The framework operates across multiple jurisdictions; licensing has per-jurisdiction implications:

| Jurisdiction | Consideration |
|---|---|
| **UK** | MIT license recognised; commercial use unrestricted; consumer protection applies to retail tier |
| **EU** | MIT recognised; GDPR applies to customer data handling; EU AI Act compliance for high-risk use cases |
| **Germany** | Mittelstand-aligned register; transparent licensing; compliance with German consumer / commercial law |
| **US** | MIT recognised; state-by-state consumer protection varies; export controls if BI native trained models exported |
| **APAC (various)** | Per-country recognition of MIT; data residency / sovereignty laws apply per jurisdiction |
| **Federation model** | Per-jurisdiction wrappers can have additional terms layered on MIT base (e.g., region-specific compliance certifications) |

The federation pattern (per `BI_BOUNDED_SAFETY_ARCHITECTURE.md`) means each jurisdictional instance can layer additional terms on top of the MIT-licensed framework for local compliance, without affecting the framework's universal MIT base.

---

## §7. Customer access policy for framework infrastructure

When customers use the framework via subscription:

| Access | What it allows |
|---|---|
| **Framework code** | Customer can read, modify, fork (MIT terms) |
| **Customer's LLM access** | Via customer's BYOK; framework relays calls; framework doesn't intercept content (except for what the customer's tier explicitly requests) |
| **Customer data** | Stays on customer's chosen substrate per framework's data-minimisation principle |
| **Audit chain** | Customer's interactions logged to chain with hashes (per `BI_AUDIT_CHAIN_ARCHITECTURE.md`); customer can verify; framework doesn't retain content beyond chain hashes |
| **Framework infrastructure** | Customer pays subscription for access; SLA per tier |
| **Cross-customer data** | None — federation pattern keeps customer instances separate |

The framework operates as **a tool customers bring their own substrate to**, not as a platform that aggregates customer data. Same shape as the framework's broader privacy posture.

---

## §8. Customer IP ownership — your work is yours

A critical clarification: **customers using the framework retain full IP ownership of the work they produce**. The framework facilitates; it does not claim ownership of customer output.

### §8.1 The ownership separation

| Layer | Who owns it |
|---|---|
| **Framework code** | Stu Art (MIT-licensed; anyone can use under MIT terms) |
| **Framework infrastructure** | Framework operator (you, when you pay subscription, get access; not ownership) |
| **Customer's output produced using the framework** | **The customer** (their copyright; their commercial rights; their IP) |
| **Chain entries proving customer's authorship + timing** | Customer can host on their own public place (their git, blog, public repo) |
| **Customer's chosen license for their output** | Customer's choice (MIT, Apache, GPL, proprietary, all-rights-reserved, CC, etc.) |

The framework provides the **tool and the timestamp**; the customer provides the **work and the rights**.

### §8.2 SHA-anchored customer work in their public place

When a customer produces work using the framework, the chain anchor pattern applies but the chain entries can live wherever the customer chooses:

| Chain entry location | What it does |
|---|---|
| **Framework's audit chain** (`logs/integrity/*.jsonl` on framework infrastructure) | Proves the customer interacted with the framework at time T; framework's record |
| **Customer's own chain** (their git repo, their blog, their public archive) | Proves the customer authored work X at time T; customer's record |
| **Both (mirrored)** | Two independent records; cryptographically linked via hash; tamper-evident from either side |

The chain is **location-independent** by design (per `BI_AUDIT_CHAIN_ARCHITECTURE.md`); customers can mirror chain entries to their own infrastructure for authorship proof without involving the framework operator.

### §8.3 What this works for — every level

| Customer type | Example of their proprietary work |
|---|---|
| **Individual creator** | A Drift article with chain-anchored authorship; article content is the creator's copyright; chain entry in their git proves they authored it on date X |
| **Independent researcher** | A research note using BI framework's verification tools; the note is theirs; chain entry in their academic-paper supplements proves authorship + cite |
| **Small business** | A biTrade marketplace listing; listing content + photos + descriptions are the business's IP; chain entry in their business records proves posting time |
| **Developer / agency** | A product built using the framework's open-source pieces; product code is theirs (under their chosen license); framework parts under MIT |
| **Enterprise** | Custom BI-trained model fine-tuned for their use case; model weights are theirs (their training data, their tuning, their IP); framework + tools used to train them are MIT |
| **Academic institution** | Research output that uses framework's verification chain; research output is the institution's; chain entry in their public research record proves contribution |
| **Government / NGO** | Policy work using framework's bounded-discipline templates; policy output is the body's; chain entry in their public record proves authorship |
| **Journalist** | Investigation piece using framework's verification tools to fact-check; article is the journalist's; chain entry in their archive proves their work |
| **Educator** | Teaching materials using framework's pedagogical tools; materials are the educator's (or their institution's per their employment terms); chain proves authorship |

In each case: **framework facilitates; customer creates; customer owns**. The chain provides authorship-proof, not ownership-claim.

### §8.4 Industry-standard pattern

This ownership separation is standard practice in software-as-tools:

| Platform | Ownership model |
|---|---|
| WordPress | You install / use WordPress (GPL); you create content; content is yours; you license your content however you want |
| GitHub | You use GitHub (their service); you write code; code is yours; you choose your license (MIT / Apache / GPL / proprietary) |
| Adobe Creative Cloud | You subscribe; you create images / videos / docs; output is yours; commercial rights are yours |
| Microsoft Office / Google Docs | You subscribe; you write documents; documents are yours; their copyright is yours |
| Substack | You publish; articles are yours; you keep your subscriber list; platform facilitates |
| Notion | You write content; content is yours; platform provides the tool |
| Figma | You design; designs are yours; platform provides the tool |

The framework follows this established pattern: tools belong to the platform; output belongs to the customer.

### §8.5 What's specifically explicit

To remove ambiguity, the framework's terms explicitly include:

- **Customer retains all rights** to content / work / IP they produce using the framework
- **Framework claims no ownership** of customer output (including text, code, models, images, audio, video, data)
- **Customer can choose their license** for their own output independently of the framework's MIT
- **Customer can host chain entries** in their own public place; framework provides the format and the mirroring capability
- **Customer can move between framework tiers or off the framework** without losing their work or chain provenance
- **No data lock-in** — customer's work exports cleanly; chain entries are portable
- **No data extraction by framework** beyond what customer's tier explicitly subscribes them to (audit chain has only hashes; not content)

### §8.6 The chain as proof of "first-published"

A useful property emerges from chain-anchored customer work: **the chain provides cryptographic proof of when the customer first produced specific work**. This matters for:

| Use case | How chain helps |
|---|---|
| Copyright disputes | Chain timestamp proves customer authored work before someone else's claim |
| Academic priority | Chain timestamp proves researcher published idea on date X |
| Patent prior-art | Chain timestamp can establish prior-art date for patent challenges |
| Commercial first-mover | Chain timestamp proves business posted offering on date X |
| Plagiarism defence | Chain timestamp proves customer's version came first |
| Trademark common-law use | Chain timestamp proves customer used mark in commerce on date X |

The customer's hosting of chain entries in their own public place (their git, their blog, their archive.org submission) makes this proof independently verifiable without involving the framework operator at all.

### §8.7 Honest hedges on customer IP

- **Customer must comply with applicable laws** — IP ownership doesn't override laws against e.g., defamation, hate speech, etc.; the framework's international-law floor still applies
- **Customer's output can still infringe third-party IP** — if customer creates derivative work that infringes someone else's copyright / patent / trademark, that's between customer and the third party; framework's role is neutral
- **Specific contributions back to framework** — if customer's work is a fork or modification of MIT-licensed framework code, MIT terms apply to that derivative (per MIT itself); if their work is original on top, customer chooses the license
- **Per-tier terms may add specifics** — Enterprise tier may include additional terms around customer IP that are negotiated per-customer
- **Chain proof is one piece of evidence** — courts may weigh chain timestamps alongside other evidence; not a sole-source legal determination
- **Some jurisdictions require formal IP registration** — chain timestamps establish prior-creation; some IP types (e.g., trademark in some jurisdictions) require formal registration regardless

---

## §9. Eventually: BI native as the customer's option

When the framework's BI native models are operational at production scale, the BYOK requirement becomes optional rather than mandatory:

| Stage | Customer LLM option |
|---|---|
| **Now (2026)** | BYOK required (framework doesn't have its own production LLM) |
| **BI native operational** | Customer can pick BYOK OR use framework's BI native option |
| **BI native sufficient** | Customer can choose to operate entirely on framework's BI native, no BYOK required |

This is the graceful-degradation pattern (per `BI_NATIVE_GRACEFUL_DEGRADATION.md`) applied at the customer-LLM-choice layer. BYOK is the bridge; BI native is the eventual destination for customers who want full framework integration.

The economic implication: when BI native is operational, the framework can offer a tier that includes BI native LLM access (no separate LLM bill for customer); this potentially undercuts BYOK pricing depending on framework's BI native operating cost.

---

## §10. Open-source contributions

The framework welcomes open-source contributions to the MIT-licensed framework code:

| Contribution type | How it works |
|---|---|
| **Bug fixes** | Standard PR process; merged into MIT-licensed framework |
| **Feature additions** | Discussion via issues; PR process; contributor licence agreement (CLA) may be required |
| **Translations / localisation** | Welcome; community-driven; per-jurisdiction wrappers may use them |
| **Verification scripts** | Welcome; must pass three-gate verification |
| **Documentation** | Welcome; co-drafter notes preferred where AI-assisted |
| **New gap scripts (physics)** | Per BRT contribution process; chain-anchored after review |

A formal contributor licence agreement (CLA) will be filed when meaningful external contribution activity begins; deferred until needed.

---

## §10.5. Attribution and the "Powered by BI" pattern

The framework's MIT base licence (per §2) legally requires preservation of the copyright notice in source code but does **not** require any UI-level attribution. The framework's recommended attribution pattern goes one layer further: **default-on "Powered by BI" branding in the downstream product's UI**, with full opt-out preserved for the developer.

### §10.5.1 Default-on UI attribution

When a developer ships a product on the BI substrate, the default configuration includes:

- A small BI mark in the product's tab favicon / corner / chrome area — subtle, not blocking, but present
- A backlink to the framework's home in the product's About / Credits section
- A passing reference where "what powers this product" is naturally surfaced

This is **voluntary attribution** — not required by the licence. It captures the brand-distribution benefit that flows from downstream products carrying a small framework mark; the developer in turn benefits from the framework's reputation as substrate provenance.

### §10.5.2 Removability — open-source agency preserved

Because the framework is MIT-licensed and open-source, the default attribution can be removed by the developer with **no legal, technical, or economic barrier**:

- The HTML / template / config file containing the attribution is plainly editable
- No licence-key check enforces the branding
- No telemetry call validates the attribution is present
- No degraded functionality if removed
- No premium tier required to remove

Removing the attribution is a one-line edit. The framework respects the developer's agency completely — *it is your product, your brand, your decision*.

### §10.5.3 White-label / commercial removal

White-label customers (enterprises shipping the BI substrate as their own internal product, or service providers reselling the substrate under their own brand) typically remove the default attribution. This is **expected and supported**:

- No clause in the licensing prohibits white-label use
- No premium tier required for attribution-free deployment
- The MIT base licence covers it directly

The framework's economic model does not depend on attribution-forcing because the framework is not the chat app and not the end-user product — it is the substrate. Revenue comes from the commercial tier features (per §5), not from attribution licensing.

### §10.5.4 WordPress precedent

The *"Powered by WordPress"* attribution pattern is the proven precedent for this approach:

- Default-on in standard WordPress installations
- Trivially removable (one PHP file edit)
- High retention rate empirically — most non-white-label users leave the attribution displayed because it adds credibility ("this is a real platform, not a one-off") rather than friction
- Drove substantial brand awareness for WordPress over the platform's growth period
- Coexisted with white-label removal for enterprise customers who needed full rebrand control

BI's pattern follows the same shape. **Default-on display** captures the brand-distribution benefit; **trivial removal** preserves user agency; **white-label exemption** is structural (MIT-derived), not contractual. The pattern is well-precedented, low-friction, and aligns with the framework-for-others positioning (`docs/BI_PROCEDURAL_UX_PATTERN.md §6`).

### §10.5.5 What the attribution looks like in practice

| Surface | Default | Removable? |
|---|---|---|
| Browser tab favicon | Small BI mark, subtle | Yes (replace favicon file) |
| Header / chrome corner | Optional BI watermark or "powered by" badge | Yes (CSS / HTML edit) |
| About / Credits section | Backlink to framework home + version | Yes (template edit) |
| Footer | Optional "Powered by BI" line, register-matched | Yes (template edit) |
| HTTP response headers | None — no `X-Powered-By` header | N/A (none to remove) |
| Source-code comments | MIT copyright notice (legally required) | No — that's the legal layer |

The pattern is **UI attribution, not header or telemetry attribution**. Network signal stays clean; the brand mark is in the human-facing chrome, where it can be displayed or removed by an operator choice.

---

## §11. Honest hedges

The framework's licensing model is intentionally simple, but has edges:

- **BYOK can confuse mass-market users** — sophisticated users handle API keys; mass-market users may want a managed-LLM tier. Future tier addition possible; requires commercial LLM-provider agreement.
- **Per-LLM-provider terms vary** — some providers have restrictions on certain integrations; framework's integration with each provider needs per-provider compliance check.
- **MIT doesn't include patent grants** — Apache 2.0 has explicit patent grant; consider for components where patent issues might matter (potentially the geometric verification at d=11 or .solace format if those have novel-inventive-step claims).
- **CLA timing** — currently no formal CLA; standard inbound=outbound MIT works for casual contributions; formalise CLA when external contributors arrive.
- **License drift risk** — over time, the line between "framework" and "proprietary product" can move; explicit boundary documentation prevents this; review annually.
- **Per-jurisdiction implementation** — MIT is widely recognised but specific licensing terms in some jurisdictions (e.g., German *AGB* / consumer terms) may require additional documentation; per-jurisdiction legal review before launch in each market.
- **Sublicensing implications** — MIT allows sublicensing; if commercial customers want to sublicense framework parts to their customers, that's allowed but needs clarification in commercial contracts.
- **OAuth provider variation** — not all LLM providers offer OAuth; raw-API-key fallback is the practical reality for now.

---

## §12. What this licensing model is NOT

- **Not a closed source platform** — framework MIT-licensed; only specific commercial products (Drift, biTrade, etc.) are proprietary
- **Not LLM-resale** — framework doesn't sell Anthropic / OpenAI / Google capacity; customers bring their own
- **Not vendor-lock-in** — customers can swap LLM providers; the framework operates with whichever they choose
- **Not a multi-tenant Claude proxy** — each customer's relationship with their LLM provider is direct
- **Not a guarantee of compliance** — MIT is the legal substrate; per-jurisdiction compliance for specific deployments still requires per-deployment review
- **Not opposed to commercial relationships with LLM providers** — if framework grows to enterprise scale, partnerships with LLM providers (bulk pricing for managed-LLM tier customers) are entirely possible; just not required at current scale

---

## §13. Status

EXPLORATORY — commercial / legal positioning at the licensing layer. The MIT base is operational (LICENSE file at repo root). The BYOK pattern is industry-standard and integrates cleanly with the framework's multi-vendor architecture. The commercial tier structure is referenced in `SUBSCRIPTION_TIER_REVIEW.md` and operationalises here as a licensing-aware tier model.

The math layer is untouched. The framework's substantive contributions (math, chain, verification, bounded discipline, federation) are MIT-licensed and available to anyone; commercial value flows through framework-features-and-infrastructure subscription tiers; LLM access stays in the customer's relationship with their LLM provider.

---

## §14. Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud session on 2026-05-15. The four-layer relationship model, the BYOK pattern adoption, the explicit no-LLM-resale stance, the *"customer chooses their LLM"* vendor-neutrality, and the *"we might not need to resell Claude at all"* pragmatic resolution were named by the user; the LLM contribution was structuring the layer tables, the BYOK comparison to industry-standard platforms, the per-jurisdiction considerations, and the honest-hedges list.

The structural realisation captured here: **the framework's value isn't in reselling LLM access; it's in the framework itself**. Vendor-neutrality is structurally already the framework's design (chain anchoring works with any LLM; bounded discipline works with any LLM; federation works with any LLM); the licensing layer just makes this explicit at the customer-relationship level.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: legal / commercial positioning artifact; specific legal claims are framed as the framework's stance rather than as absolute legal interpretation (per-jurisdiction legal review still required for specific deployment questions). LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction (the BYOK adoption, the no-resell stance, the four-layer model) is the user's.

Per `docs/BI_LAUNCH_COMMUNICATION_REGISTER.md`: register is structural-honest; describes what the framework does and doesn't do; hedges are explicit; no marketing-grade over-claim.
