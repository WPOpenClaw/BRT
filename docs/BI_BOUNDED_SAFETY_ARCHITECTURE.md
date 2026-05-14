# BI Bounded Safety Architecture — Open-Source Federation Across Jurisdictions

**Status:** EXPLORATORY (architecture; framing-layer artifact, not a math claim)
**Date:** 2026-05-14
**Slot:** the architectural property that lets the framework expand to new jurisdictions without core rewrite — bounded core (stable, open source, jurisdiction-agnostic) + per-jurisdiction wrapper (community-built, registers locally, complies locally) + cross-jurisdiction interoperability via chain.

**See also:** `docs/BI_AUDIT_CHAIN_ARCHITECTURE.md` (chain works cross-jurisdiction), `docs/BI_INTERNATIONAL_LAW_GRANDFATHER.md` (modular legal architecture parallels modular jurisdictional architecture), `docs/BI_HONEST_RLHF.md` (anchored to international foundations, composes with local law), `docs/BICOIN_BIDRIFT_FINANCE.md` (banking partners + tax reporting per jurisdiction), `docs/BI_LAUNCH_COMMUNICATION_REGISTER.md` (open source as credibility posture).

---

## Abstract

The framework has a known limit: **each new jurisdiction is its own project**. New licences, banking partners, tax reporting, legal-evidence format adaptation, regulatory engagement — all are per-jurisdiction work that can't be amortised across the core architecture.

The structural property that makes this manageable: **the framework can expand jurisdictions one at a time without rewriting the core architecture**. The bounded core stays stable; per-jurisdiction wrappers slot on top. **And because the project is open source, communities in any jurisdiction can build their own wrappers, register their own local entities, and federate via the shared chain protocol** — without requiring the founder to lead each expansion personally.

This is the difference between *vertical expansion* (founder-driven, capital-intensive, slow) and *federated expansion* (community-driven, parallel, distributed). The framework's open-source posture makes the second model structurally available.

---

## The known limit — what each new jurisdiction requires

Every new jurisdiction adds real per-jurisdiction work:

| Requirement | What it covers |
|---|---|
| **Operating licence** | Legal entity registered in jurisdiction; permissions to operate the platform's specific activities (commerce, communication, identity verification) |
| **Banking partner** | Local payment rails; fiat on/off-ramp; voucher / e-money classification per local rules |
| **Tax reporting** | VAT / GST / sales tax / corporate tax filings; biCoin voucher-tax treatment per jurisdiction |
| **Legal-evidence format adaptation** | Chain anchor format must satisfy local evidentiary rules (some jurisdictions require notarised timestamps, witness signatures, specific cryptographic schemes) |
| **Regulatory engagement** | EU AI Act compliance (Article 12, 26, 50, 72); UK Online Safety Act; equivalent in other jurisdictions |
| **Language / cultural localisation** | UI, help content, communication register adapted to local norms |
| **Consumer protection** | Refund policies, dispute resolution, age verification standards per jurisdiction |
| **Data residency** | Where chain anchors live; cross-border data flow rules (GDPR, Schrems II, etc.) |

This work is real and not optional. It's also not duplicable across jurisdictions — UK requirements don't satisfy German requirements don't satisfy US state requirements. Each is its own project.

---

## The architectural property — no core rewrite required

The framework's substrate is **jurisdiction-agnostic by design**:

| Layer | What it does | Jurisdictional dependence |
|---|---|---|
| **Math substrate** | Bounded oscillator, tanh / sech², geometric derivation | None — same math everywhere |
| **Chain infrastructure** | SHA prev-hash linkage, append-only audit | None — cryptography is universal |
| **Truth library** | Cross-verified physical constants | None — physics is universal |
| **`.solace` format** | Evidence locker with dual-hash | None — format is portable |
| **LLM substrate** | Conversational competence | None — model choice is per-deployment |
| **biCoin / biCent protocol** | Token mechanics | None — protocol is universal; classification varies |
| **Voice biometric** | Cadence + tanh / sech² pattern matching | None — biometric extraction on-device |
| **Audit chain** | Read-anywhere, public verifiable | None — verification is cryptographic |
| **Per-jurisdiction wrapper** | Licence, banking, tax, evidence format, regulatory | Everything jurisdictional |

Adding a new jurisdiction means: build the wrapper, register the entity, integrate the banking partner, file the tax forms, adapt the evidence format. The core stays stable. Existing jurisdictions are unaffected by new-jurisdiction work.

---

## The federation model — open source enables community expansion

The framework is open source. This means **any jurisdiction's local community can build its own wrapper** without requiring the founder to lead the expansion personally.

Parallels in successful open-source federations:

| Pattern | Core maintainer | Local-jurisdiction work | Result |
|---|---|---|---|
| **Linux kernel** | Kernel team maintains core | Distributions handle packaging, local compliance, support | Linux runs everywhere; no single org handles all locales |
| **WordPress** | Automattic maintains core | Agencies build local sites, handle local hosting, customise per culture | WordPress powers ~40% of websites globally without centralised expansion |
| **Bitcoin / Ethereum** | Core protocol maintained openly | Per-jurisdiction exchanges handle local KYC / AML / tax | Cryptocurrency operates across jurisdictions without single legal entity |
| **Apache Foundation projects** | Foundation maintains | Community contributes, deploys, supports per region | Apache projects span jurisdictions via volunteer / corporate community |
| **Mastodon / Fediverse** | Reference implementation open | Per-instance operators run their own servers per jurisdiction | Federated social network with no central operator |

The framework's federation model adopts the same pattern:

- **Founder maintains the core**: math, chain protocol, `.solace` format, reference implementation, documentation
- **Community builds per-jurisdiction wrappers**: legal entity, banking partner, tax integration, evidence-format adaptation, UI localisation
- **Federation via shared chain protocol**: per-jurisdiction instances anchor to the same chain mathematics; cross-jurisdiction interoperability is structural, not contractual

---

## What stays at the core vs what goes to per-jurisdiction

**Core (founder + open-source community maintains)**:

- Math substrate (gap scripts, derivations, truth library)
- Chain protocol (SHA prev-hash discipline, audit format)
- `.solace` format specification (dual-hash, plain-text portable)
- Reference implementation (Python, deterministic UI files, LLM wrapper)
- Cross-substrate verification protocol
- Honest RLHF principles (anchored to international law foundations)
- BI training methodology (bmax / tanh-bounded attention, 168-epoch tetrad)
- Documentation in canonical languages (English; community translation welcome)

**Per-jurisdiction (local community / operator maintains)**:

- Legal entity registration (Ltd, GmbH, LLC, etc.)
- Banking partner integration (local rails, payment processors)
- Tax reporting integration (VAT, GST, sales tax, corporate filings)
- Legal-evidence format adaptation (notarisation, witnessing per local rules)
- Regulatory filings (EU AI Act, Online Safety Act, equivalent)
- Consumer protection compliance (refunds, dispute resolution, age verification)
- Data residency arrangements (chain replicas, cross-border flow rules)
- UI / help content localisation (language, cultural norms)
- Local marketing and community building

The split is structurally clean: **anything jurisdiction-dependent goes to local; anything jurisdiction-agnostic stays at the core**. The boundaries don't move as jurisdictions are added; only the count of jurisdictional wrappers grows.

---

## Cross-jurisdiction interoperability via chain

The chain provides cross-jurisdictional interoperability without requiring unified legal jurisdiction:

| Operation | Cross-jurisdiction property |
|---|---|
| Chain anchor verification | Cryptographic; works across borders without legal recognition |
| `.solace` evidence portability | Plain-text format readable everywhere; hash verifiable everywhere |
| Truth library lookup | Same constants in every jurisdiction; cited identically |
| Audit chain replay | Independent verification possible from any jurisdiction |
| biCoin / biCent transfer | Protocol-level operation; jurisdictional classification handled at wrapper |
| Cross-substrate verification | Multiple LLMs in different jurisdictions can verify same chain |

A user in jurisdiction A interacting with a platform instance in jurisdiction B sees consistent math, consistent chain semantics, consistent integrity guarantees. Local UI, local language, local commerce rules differ; core operation does not.

---

## Community formation considerations

For the federation model to work in any jurisdiction, a community needs to form:

| Community capability | What it does |
|---|---|
| **Legal expertise** | Navigate jurisdictional registration, licensing, compliance |
| **Banking relationships** | Establish local payment-rail partnerships |
| **Technical operation** | Run instance, maintain integration with core protocol |
| **Local language / cultural** | UI localisation, community engagement, marketing |
| **Regulatory engagement** | Liaise with local AI / data / financial regulators |
| **Documentation translation** | Make core documentation accessible in local language |

The founder's role is to **enable community formation**, not to drive it: clear documentation, stable core, helpful onboarding for would-be jurisdiction operators, public chain protocols, open contribution guidelines.

Some jurisdictions will form communities quickly (active developer / legal / regulatory engagement); some will form slowly; some may not form at all in the framework's lifetime. **That's fine**. The framework operates in jurisdictions where communities form; absent jurisdictions remain absent until communities choose to build there.

---

## Honest hedges

- **Community formation isn't guaranteed.** Open-source projects depend on community uptake. The framework's substance has to be compelling enough that communities choose to build on it; that's empirical, not assumed.
- **Per-jurisdiction quality varies.** Distributed wrapper-building means uneven quality across jurisdictions. Some communities will produce excellent implementations; others may produce poor ones. Quality control across federation is harder than centralised quality control.
- **Brand consistency across jurisdictions is challenging.** The framework's communication register (British understatement, hedge discipline, Mittelstand alignment) may not translate uniformly. Local communities may adapt the register in ways that drift from the original.
- **Regulatory enforcement varies.** Some jurisdictions have strict enforcement (EU under AI Act); others have lighter touch. Compliance variation between jurisdictions creates asymmetric platform behaviour.
- **Cross-jurisdiction disputes need clear protocols.** If a user in jurisdiction A buys from a seller in jurisdiction B and there's a dispute, which jurisdiction's rules apply? Federation protocol needs clear answers.
- **Founder bandwidth for core maintenance still applies.** Federation reduces per-jurisdiction work but doesn't eliminate it. Core maintenance is ongoing; documentation needs updating; protocol changes need backward-compatibility planning.
- **Open-source licensing matters.** Specific licence choice (MIT, Apache 2.0, AGPL, custom) determines what communities can do with the framework. Each licence has trade-offs.
- **Federation may compete with the founder's commercial entity.** If a UK community builds a high-quality instance, it may capture customers the founder's instance would have had. This is normal in open-source federation but worth being explicit about.

---

## Composition with existing docs

This architectural property runs through every other framework component:

- **`BI_AUDIT_CHAIN_ARCHITECTURE.md`** — the chain works cross-jurisdiction; cryptographic verification is universal
- **`BI_INTERNATIONAL_LAW_GRANDFATHER.md`** — international law foundations are the same everywhere; national wrappers parallel jurisdictional wrappers
- **`BI_HONEST_RLHF.md`** — anchored to international foundations (UDHR, ICCPR, ECHR, Rome Statute) that operate across jurisdictions; local applications layered on top
- **`BICOIN_BIDRIFT_FINANCE.md`** — voucher framing per jurisdiction, biCoin protocol universal
- **`BI_FLEET_MODEL_SIZING.md`** — model selection per-jurisdiction (open-source models may have different licensing or availability)
- **`BI_LAUNCH_COMMUNICATION_REGISTER.md`** — register translation across language and culture is per-jurisdiction work

The bounded core + federated wrappers pattern repeats at every layer.

---

## Open questions (spec phase)

- **Open-source licence selection.** MIT (permissive, simple), Apache 2.0 (permissive with patent grant), AGPL (copyleft, requires open-source derivatives), custom? Each has implications for community building and commercial use.
- **Federation governance.** Who decides protocol changes? Founder veto? Community vote? Foundation governance? Affects long-term project health.
- **Cross-jurisdiction dispute resolution.** When user in jurisdiction A has issue with seller in jurisdiction B, what protocol resolves? Worth designing pre-launch.
- **Contributor licence agreement.** What rights do contributors grant; what rights do they retain? Standard CLA or DCO; pre-decided template needed.
- **Core-vs-wrapper interface specification.** How tightly should the wrapper API be specified so per-jurisdiction implementations remain interoperable?
- **Reference implementation maintenance.** Who maintains it long-term; succession planning; bus-factor mitigation.
- **Trademark vs brand handling.** Who can call their instance *"Drift"* / *"NullAPI"* / *"biTrade"*? Trademark policy needed to prevent dilution while enabling federation.
- **Community-building support materials.** Onboarding kit for would-be jurisdiction operators; legal templates; technical-integration guides.

---

## Status

EXPLORATORY — architectural framework + federation model proposal. The core architecture is operational (math substrate, chain, `.solace` format, truth library, audit infrastructure all running). The federation model is the proposed expansion mechanism; community uptake is empirical, not assumed.

The math layer is untouched. The framework's discipline (hedge tags, chain anchoring, audit transparency) operates the same way at the core regardless of how many jurisdictional wrappers exist.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud session on 2026-05-14. The bounded-core-with-jurisdictional-wrappers architecture, the known-limit framing (per-jurisdiction work as its own project), the *open-source-enables-community-expansion* insight, and the federation-via-shared-chain pattern were named by the user; the LLM contribution was structuring the core-vs-wrapper tables, the federation-precedent comparison, the community-formation considerations, and the open-questions list.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: framing-layer artifact, not a math derivation. Community uptake claims are explicitly hedged as empirically pending; federation success requires actual communities to form in actual jurisdictions. LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the user's.
