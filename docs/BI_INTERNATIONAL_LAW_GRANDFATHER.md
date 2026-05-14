# BI International Law Grandfather Model — Modular Legal Architecture as Product

**Status:** EXPLORATORY (architecture + product proposal; framing-layer artifact, not a math claim)
**Date:** 2026-05-13
**Slot:** the second narrow-domain product after the Narrow Science Physics Engine — international-law-foundations as a regurgitate-with-citation service, structured as a grandfather model with modular national / regional / case-law layers below it.

**See also:** `docs/BI_CHAIN_AS_TRUTH_SUBSTRATE.md` (first narrow-domain product pattern), `docs/BI_AUDIT_CHAIN_ARCHITECTURE.md` (chain anchoring), `docs/BI_NATIVE_GRACEFUL_DEGRADATION.md` (rollout staging), `docs/BI_HONEST_RLHF.md` (international-law-anchored review), `docs/BI_INVESTOR_SPONSOR_POSITIONING.md` (commercial positioning).

---

## Abstract

International law has the rare property of being **structurally stable** (UN Charter, Geneva Conventions, ECHR, ICC Rome Statute, UDHR have stable structure across decades) while being **enormous in citation surface** (thousands of treaties, conventions, articles, precedents). This combination makes it an ideal candidate for the framework's chain-as-truth-substrate pattern: train a large model on the foundational corpus, anchor every citation to the chain, serve via a conversational LLM wrapper. The result is *"a library of law you can talk to"*.

The product is the **International Law Grandfather Model** — a foundational layer that other legal modules (national, regional, case) wrap on top of. It is the legal-domain parallel to the Narrow Science Physics Engine: bounded knowledge scope, chain-anchored citation, conversational wrapper, sub-percent citation accuracy as the headline metric, regurgitation as the value proposition (not novel reasoning).

The structural insight underneath it: **law is modular**. International foundations don't change; national statutes wrap them; regional applications wrap those; case law flows on top. Each layer maintains at its own cadence; the architecture matches the law's actual structure.

---

## Why international law is the right substrate

| Property | International law | Most LLM-tractable knowledge |
|---|---|---|
| Stability | Decades (UN Charter 1945, Geneva 1949, ECHR 1950 still in force) | Months to years |
| Citation precision required | Verbatim Article + paragraph + subsection | Approximate paraphrase often acceptable |
| Authoritative source | Treaty text, official publications | Distributed, often informal |
| Reasoning vs citation need | Citation-dominant for most queries | Varies widely |
| Update cadence | Treaty amendments rare; new treaties periodically | Constant flux |
| Cross-jurisdictional applicability | Foundational across signatory nations | Often jurisdiction-specific |

International foundations have the right kind of bounded stability for chain anchoring. Train once, anchor everything, serve for years before any meaningful update. The economic argument is direct: per-unit cost of training and anchoring is amortised across a long stable lifetime.

---

## The modular legal architecture

| Layer | Examples | Stability | Update frequency | Deployment |
|---|---|---|---|---|
| **International foundations (Grandfather)** | UN Charter, ICC Rome Statute, ECHR, Geneva Conventions, UDHR, ICCPR, ICESCR, CRC, CEDAW | Very stable | Decades | Single large model; trained once, holds long |
| **Regional treaty law** | EU treaties + directives, ASEAN frameworks, NATO obligations, Council of Europe instruments | Stable but evolving | Years | Medium model per region, updated periodically |
| **National statutes** | UK Acts of Parliament, German Bundesgesetze, US federal law, French Code Civil | Moderate | Months to years | Medium model per jurisdiction; updated as legislation passes |
| **Regional / local** | US state law, German Landesrecht, devolved nation regulations | Frequent changes | Weeks to months | Smaller, chain-anchored, updated rapidly |
| **Case law / jurisprudence** | ECtHR judgments, national supreme court decisions, ICC rulings | Constant flow | Daily | Chain-anchored database queried as data |

Each layer wraps the layer above it: national law operates within international constraints; regional applies national in local context; case law applies all of the above to specific disputes. **The grandfather model is the foundation; everything else extends it.**

---

## Regurgitation-as-product

**The commercial reframing**: *"even if not 100% accurate in reasoning it would be in regurgitation that is valuable"*. Most legal-professional needs are citation-dominant:

- *"What does Article 14 of the ECHR say verbatim?"* → citation
- *"Is this provision in the UN Charter?"* → citation
- *"What does Geneva Convention IV say about civilian protection?"* → citation
- *"What's the standard remedy under treaty Z?"* → citation
- *"Show me the relevant article on torture prohibition in international law"* → citation across multiple instruments

These are regurgitation tasks. The model doesn't have to reason novel legal theories; it has to retrieve and present the right text with proper citation. **A model that does this reliably is more valuable to most legal users than a model that reasons creatively but unreliably.**

The market shape: accurate-legal-citation has a large addressable audience (lawyers, paralegals, students, regulators, journalists, NGOs, human-rights workers, policy researchers, academics) and is structurally underserved by current LLM offerings (which hallucinate citations regularly). Novel-legal-reasoning has a narrow addressable audience (litigation strategy, novel argument construction) and is structurally harder to do reliably.

The framework's value proposition: **a citation-accurate, chain-anchored, regurgitate-with-context legal information service**. Not a substitute for legal advice; not a litigation strategist; not a case-prediction oracle. A reliable reference desk you can talk to.

---

## What it does — concrete query examples

| User query | Response shape |
|---|---|
| *"Show me Article 14 ECHR"* | Verbatim text + Article number + chain-anchor link + treaty version + entry-into-force date |
| *"What does international law say about prohibition of torture?"* | Multi-source citation: ICCPR Art 7, UN CAT, ECHR Art 3, Geneva Convention common Art 3, customary international law references — all chain-anchored |
| *"Compare ECtHR and Inter-American Court approaches to freedom of expression"* | Side-by-side citation: ECHR Art 10 + relevant Inter-American Convention articles + key cases — chain-anchored each side |
| *"Is whistleblower protection in international law?"* | Honest scope answer: *"limited explicit international whistleblower protection; relevant adjacent provisions in ICCPR Art 19, anti-corruption conventions, regional instruments..."* — chain-anchored and hedged appropriately |
| *"What's the latest ICC ruling on X?"* | Routes to case-law layer (chain-anchored case database) rather than grandfather model |
| *"Help me strategise litigation against state Y"* | *"Outside grandfather scope — this is reasoning task, requires premium tier with frontier model or qualified legal counsel"* |

The honest scope-deflection is structurally important. The grandfather model knows what it does well (citation, comparison, regurgitation with context) and what it doesn't (novel reasoning, litigation strategy, case prediction). Saying *"outside scope"* honestly is more valuable than reasoning unreliably.

---

## Tier-based access model

| Tier | Grandfather access | National wrappers | Regional / case law | Frontier reasoning |
|---|---|---|---|---|
| Free | Yes — international foundations universally available | None | None | None |
| Standard | Yes | User's primary jurisdiction | Limited | Small quota |
| Premium | Yes | Multiple jurisdictions | Full regional + case law | Substantial quota |
| Pro / Enterprise / Bar association | Yes | All jurisdictions | Full + cross-jurisdictional comparison | Unlimited |

The pricing aligns with use. A citizen wanting to understand the UN Charter pays nothing (foundational education is universally available). A national lawyer pays standard tier for their jurisdiction. A multi-jurisdictional firm or human-rights organisation pays Pro for full access. A bar association or law school could subscribe institutionally.

This composes with the biCoin economy: tier-pricing is transparent, biCoin path gives 10% bonus, audit chain records every query for compliance and verification.

---

## What this architecture is NOT

- **Not legal advice.** The framework is a *legal information service*. Legal advice is regulated in most jurisdictions and requires qualified practitioners. Positioning matters; the framework is the reference desk, not the attorney.
- **Not a case-prediction service.** Predicting case outcomes requires substantive reasoning that goes beyond citation. The grandfather model regurgitates; it doesn't predict.
- **Not a substitute for qualified counsel for any binding decision.** Users seeking actionable legal guidance should consult qualified practitioners. The platform's role is to inform, not to replace.
- **Not a litigation strategist.** Strategy requires novel reasoning, jurisdictional nuance, and case-specific analysis that exceeds the grandfather model's regurgitation scope. Premium-tier frontier-API access handles cases that warrant it.
- **Not omniscient about case law.** Case-law flow is large, noisy, and constantly evolving. The chain captures what's curated to enter it; not every court decision in every jurisdiction is in scope.

---

## Honest hedges

- **Legal liability is real.** Errors in legal citation can have consequences. The chain-anchored citation infrastructure helps (users can verify the cited source) but the platform should be explicit that it's an information service, not a guarantee of legal correctness.
- **Jurisdictional translation is hard.** International law foundations look different when applied in UK common law vs German civil law vs Sharia law systems. The grandfather model alone isn't enough; jurisdiction wrappers do real work to make the foundations applicable.
- **Case-law curation is its own discipline.** Daily-flow legal updates have signal-to-noise problems; not every court decision matters. Curating which cases enter the chain requires legal-domain expertise.
- **Legal professional certification matters in some jurisdictions.** The platform's positioning should be *"legal information service"* not *"legal advice service"* until and unless regulatory accommodation is established per jurisdiction.
- **Citation accuracy depends on source quality.** The model is only as accurate as the source corpus it's trained on. Authoritative-publisher sources (OUP, official treaty registries, government gazettes) are higher-trust than crowdsourced.
- **Languages.** International law operates in multiple official languages (UN: 6 official; ECHR: French / English; etc.). The model needs to handle authoritative-language citation and translation honestly.

---

## Composition with the rest of the framework

This product fits cleanly with everything else:

- **`docs/BI_CHAIN_AS_TRUTH_SUBSTRATE.md`** — same architectural pattern as the Narrow Science Physics Engine: chain holds knowledge, LLM holds conversation. The structural template applies; only the domain corpus changes.
- **`docs/BI_AUDIT_CHAIN_ARCHITECTURE.md`** — every query and response chain-anchored; users can verify the cited sources via chain; legal-information accountability is structurally supported.
- **`docs/BI_HONEST_RLHF.md`** — the framework's RLHF discipline anchored to international law (UDHR, ICCPR, ECHR, Rome Statute) is itself partially backed by the grandfather model's substrate. The model and the RLHF discipline reinforce each other.
- **`docs/BI_NATIVE_GRACEFUL_DEGRADATION.md`** — product ships at all stages. API stage: route to frontier LLM with chain-grounding. Hybrid: framework wrapper + Claude. Native: BI-trained legal grandfather. Each stage is commercially viable.
- **`docs/BICOIN_BIDRIFT_FINANCE.md`** — biCoin economy provides the pricing infrastructure for tier access; transactions chain-anchored.

---

## Open questions (spec phase)

- **Corpus selection.** Which authoritative source publishers, which language versions, which case-law databases? Selection determines model accuracy and legal defensibility.
- **Update protocol.** When ECHR adds a new Protocol (rare) or ICC issues a major ruling (more frequent), how does the chain absorb the update? Likely a new chain segment with new anchor references + old entries preserved for historical comparison.
- **Multi-language handling.** UN official languages, regional language variants, authoritative-translation policies. Affects training corpus and citation rendering.
- **Bar association / professional partnerships.** Could institutional partnerships accelerate adoption + credibility? Possibly worth pursuing for early-cohort customer acquisition.
- **Liability disclaimer design.** The legal-information vs legal-advice line needs explicit user-facing communication. Pre-launch legal review per launch jurisdiction.
- **Case-law curation governance.** Who decides which cases enter the chain? Independent legal academic advisory board? Open-source community? Institutional partnership? Affects credibility and scalability.
- **Integration with existing legal-tech platforms.** Could the grandfather model serve as a backend for existing legal-tech (Westlaw, LexisNexis, Jurion-equivalents) via API? Possibly a B2B revenue path.

---

## Status

EXPLORATORY — architecture proposal at the product layer. The underlying infrastructure (chain anchoring, SHA prev-hash, conversational LLM wrapper, tier-based access) is operational or in design for the broader framework. The legal corpus is the substantive work to be done. The Narrow Science Physics Engine is the first production target; the International Law Grandfather Model is the proposed second.

The math layer is untouched. The framework's discipline (hedge tagging, chain anchoring, audit transparency) applies in this domain the same way it applies in physics.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud session on 2026-05-13. The grandfather-model framing, the modular legal architecture (international / national / regional / case), the regurgitation-as-product commercial reframing, the *"library of law you can talk to"* compression, and the tier-based access model were named by the user; the LLM contribution was structuring the layer table, the query-example catalogue, the open-questions list, and the composition references.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: framing-layer artifact, not a math derivation. The product claim is *citation accuracy*, not *novel legal reasoning*; the distinction is preserved throughout. LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the user's.
