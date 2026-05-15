# BI / NGO Asylum Partnership Proposal — Chain-Anchored Evidence for Vulnerable Populations

**Status:** EXPLORATORY (NGO business-plan-format proposal; framing-layer artifact, not a math claim)
**Date:** 2026-05-15
**Slot:** the structured proposal document for engaging humanitarian NGOs in partnership around the framework's original-purpose use case: chain-anchored evidence preservation for asylum seekers, refugees, displaced persons, and other vulnerable populations whose evidence is at risk of loss, destruction, or non-acceptance during their journey to safety.

**See also:** `docs/BI_CHAIN_OF_CUSTODY.md` (the chain-of-custody architecture), `docs/BI_AUDIT_CHAIN_ARCHITECTURE.md` (audit infrastructure), `docs/WITNESS_MODE.md` (Witness Mode product spec), `docs/BI_BOUNDED_SAFETY_ARCHITECTURE.md` (federation model that supports per-NGO instances), `docs/BI_LICENSING_MODEL.md` (commercial terms; framework MIT base allows NGO-tier deployment), `docs/BI_LAUNCH_COMMUNICATION_REGISTER.md` (the communication register this proposal uses).

---

## Abstract

The BI framework provides cryptographic chain-of-custody for digital evidence at every scale. Its original design purpose was the asylum / refugee / vulnerable-population evidence-preservation use case, where physical documents are at high risk of loss, destruction, or non-acceptance during transit, and where claims often fail not because they lack merit but because the evidence supporting them could not be preserved.

This proposal outlines a structured partnership model for humanitarian NGOs (UNHCR offices, Amnesty International, Human Rights Watch, MSF, Refugee Council, JRS, IRAP, local refugee councils, legal aid bodies) to operate the framework's Witness Mode on behalf of the populations they serve.

The framework provides the infrastructure; NGOs provide the population trust and operational knowledge; vulnerable users gain cryptographic preservation of their evidence with multi-custodian distribution that survives the journey ahead.

The proposal is **structurally bounded**: the framework does not adjudicate claims, replace legal advocacy, or eliminate the need for government engagement. It preserves evidence so the people whose evidence it is have a stronger position in whatever process follows.

---

## §1. The problem

### §1.1 Current state for asylum / vulnerable-population evidence

| Stage | Current pattern | Risk to evidence |
|---|---|---|
| **Pre-departure** | Documents, witness statements, persecution records accumulated locally | Destruction by hostile actors; confiscation by border officials; loss in flight |
| **Transit** | Physical documents carried; sometimes digital copies on personal devices | Devices lost, destroyed, or confiscated; smugglers may demand documents as leverage |
| **Border arrival** | Claim made with whatever evidence survived | Many arrive with no evidence; credibility immediately challenged |
| **Initial determination** | Officials make first-instance decision based on available evidence | Cases dismissed for lack of substantiation; appeals process begins |
| **Appeals / advocacy** | Reconstruction of evidence from memory and supporting witnesses | Reconstructed evidence weighted lower than original; long delays |
| **Outcome** | Many genuine cases fail; some non-genuine cases succeed; uncertainty for years | Lives in limbo; family separations; mental health impact; possible refoulement |

### §1.2 The lives-lost dimension

The current pattern requires physical arrival to make a claim. This produces predictable, documented loss of life:

- **Mediterranean crossings**: thousands of recorded deaths per year over recent years
- **English Channel crossings**: regular fatalities from small-boat crossings
- **Darién Gap crossings**: hundreds of recorded deaths annually
- **US-Mexico border**: hundreds of recorded deaths annually
- **Saharan / Sahel crossings**: deaths often undocumented but estimated in thousands
- **Other regional crossings**: documented and undocumented losses across multiple continents

People die in these crossings not because their cases lacked merit but because the only path to making a claim required surviving the journey. Many who don't survive would have had successful claims if pre-clearance had been possible.

### §1.3 The evidence-preservation gap

Even when journeys are survived, the evidence often isn't:

| Loss mechanism | Why it matters |
|---|---|
| Physical documents destroyed by hostile actors | Original evidence cannot be retrieved |
| Devices confiscated by smugglers or officials | Digital evidence lost |
| Documents damaged in transit (water, fire, theft) | Evidence quality degraded |
| Translation issues | Evidence in source language not accepted; translation introduces errors |
| Witness statements not preserved | Corroborating accounts unavailable |
| Timeline uncertainty | Specific dates and locations harder to substantiate |
| Identity verification challenges | Without original ID, identity itself becomes contested |

The framework's chain-of-custody pattern addresses each of these by preserving evidence before the loss occurs, distributing it cryptographically to multiple custodians, and providing tamper-evident anchors that survive the journey.

---

## §2. The framework's specific offer to NGOs

### §2.1 Core capabilities

| Capability | What it provides |
|---|---|
| **Witness Mode** | Application for evidence intake; voice + text + image + document; chain-anchored at submission |
| **.solace format** | Plain-text, dual-hash, human-readable evidence format that survives format conversion |
| **Chain anchoring** | Cryptographic proof of submission date, content integrity, custody trail |
| **Multi-custodian distribution** | Evidence simultaneously held by submitter, NGO, UNHCR, legal aid, possibly receiving authority |
| **Verify-without-reveal** | Verification possible without exposing sensitive content |
| **Cross-substrate verification** | Multiple LLMs / parties can verify without trusting any single party |
| **Audit chain** | Every operation recorded; tamper-evident at every step |
| **Federation model** | Per-NGO instance; cross-NGO interoperability via shared chain protocol |
| **Vendor-neutral LLM integration** | NGOs can use whichever LLM they trust for translation, summary, classification |
| **Bounded discipline** | LLMs operate at 15/16 confidence; human judgement is preserved |

### §2.2 What the framework does not do

| What NGOs must continue to provide | Why |
|---|---|
| Legal advice and advocacy | Framework preserves evidence; doesn't replace counsel |
| Case-specific judgement | Framework provides infrastructure; humans assess credibility |
| Trauma-informed support | Framework is a tool; not a substitute for trained support staff |
| Translation when nuance matters | LLM translation acceptable for evidence preservation; human translation for legal use |
| Cultural mediation | Framework is jurisdiction-neutral; NGOs provide cultural and contextual sensitivity |
| Government liaison | Framework can submit; only NGO / legal teams negotiate with government |
| Final fraud / authenticity assessment | Framework makes tampering detectable; doesn't determine genuineness of original submission |

The framework is **structurally bounded**: it does what infrastructure does, leaving human judgement, advocacy, and care to the humans who know how to do them.

---

## §3. Why NGOs are the right partner

### §3.1 Trust infrastructure NGOs already have

NGOs working with vulnerable populations have:

- Existing trust relationships with the populations they serve
- Cultural and linguistic competence
- Trauma-informed staff and procedures
- Legal expertise per relevant jurisdictions
- Operational experience with sensitive case handling
- Networks across receiving countries and origin countries
- Funding pathways aligned with humanitarian work
- Mandate aligned with the framework's purpose

The framework needs all of these to operate; building them from scratch would take years and significant resources. NGO partnership leverages existing infrastructure rather than duplicating it.

### §3.2 What NGOs gain from framework partnership

| Benefit | What it means operationally |
|---|---|
| **Evidence preservation infrastructure** | Cryptographic chain-of-custody for cases NGOs already handle |
| **Reduced case-failure rates** | Genuine cases with stronger evidence base; better appeal outcomes |
| **Lives saved** | Pre-clearance pathway, where receiving authorities accept it, reduces dangerous-journey deaths |
| **Operational efficiency** | Less time reconstructing lost evidence; chain-anchored submissions reduce administrative back-and-forth |
| **Cross-NGO interoperability** | Federation model means evidence preserved at one NGO's intake is verifiable across the wider network |
| **Audit + accountability** | Chain-anchored audit trail for NGOs' own work; supports funding accountability |
| **Substrate independence** | NGOs not locked into single technology provider |
| **Privacy by design** | Framework's verify-without-reveal property aligns with NGOs' duty of care to populations |

### §3.3 What the framework gains from NGO partnership

| Benefit | What it means for the framework |
|---|---|
| **Operational deployment in the original use case** | The asylum context the framework was designed for |
| **Trusted intermediary with the population** | NGOs bridge the trust gap the framework can't build directly |
| **Operational learning** | Real-world case feedback improves framework design |
| **Credibility through partnership** | NGO endorsement carries weight with regulators, governments, donors |
| **Mission alignment** | The framework's deepest purpose operationalised |
| **Sustainable revenue** | Grant funding for asylum context vs commercial subscription elsewhere |
| **Path to government engagement** | NGO partnerships often lead to government conversations over time |

---

## §4. What NGO partnership looks like operationally

### §4.1 The partnership structure

| Component | NGO role | Framework role |
|---|---|---|
| **Application deployment** | Operates Witness Mode instance for NGO's intake | Provides software, infrastructure support, hosting options |
| **Intake training** | Trains NGO staff on framework + Witness Mode | Provides training materials, documentation, support |
| **Case management** | Operates per-case workflows | Provides case-management features in framework |
| **Chain anchoring** | Submits cases to framework's chain | Maintains chain integrity, verification infrastructure |
| **Multi-custodian distribution** | Designates custodians per case (UNHCR, legal aid, etc.) | Provides distribution mechanisms |
| **Cross-NGO sharing** | Coordinates with other partner NGOs | Provides federation interoperability |
| **Evidence preservation** | Owns the evidence on behalf of submitter | Provides cryptographic guarantees |
| **Legal advocacy** | Conducts as currently | Provides chain-anchored evidence for advocacy |
| **Government engagement** | Negotiates per case / per jurisdiction | Provides pre-cleared submission formats where governments accept |
| **Funding** | Pursues grants for asylum work | Provides cost-efficient infrastructure |

### §4.2 The data-flow pattern

```
Submitter (asylum seeker / refugee / displaced person)
    |
    | Voice / text / image / document
    | (via NGO-trusted Witness Mode interface)
    v
NGO Intake Worker (verifies submission, applies trauma-informed protocols)
    |
    | Chain-anchor the submission
    v
.solace evidence file (plain-text, chain ID, dual SHA, multi-custodian)
    |
    | Distribute to custodians per case plan
    v
NGO instance      UNHCR records      Submitter's lawyer      Submitter's copy
(operational)     (international)    (legal protection)      (personal record)
    |
    | (where supported) Pre-submission to receiving authority
    v
Receiving authority (BAMF, Home Office, USCIS, IRCC, etc.)
```

Each custodian holds a chain-anchored copy. Cross-comparison validates integrity. No single party can lose or destroy the evidence.

### §4.3 Privacy and consent

The framework's verify-without-reveal property aligns with NGO duty of care:

| Privacy property | How it operates |
|---|---|
| **Chain ID is opaque** | Doesn't reveal content; only proves something was submitted |
| **Hashes don't expose content** | Cryptographic verification works without disclosure |
| **Distribution is consent-based** | Submitter (with NGO assistance) chooses custodians |
| **Cross-NGO sharing requires consent** | Federation interoperability is opt-in |
| **Government submission is conditional** | Pre-clearance pathway only when submitter wants it |
| **Right to erasure compatible** | Off-chain content can be erased on request; chain hash remains as commitment but content recoverable only to authorised parties |
| **Multi-jurisdictional handling** | Per-jurisdiction GDPR / equivalent compliance |

---

## §5. Pilot proposal

### §5.1 Pilot structure

A structured pilot demonstrates the framework's operational value while keeping risks bounded:

| Phase | Duration | Scope |
|---|---|---|
| **Phase 1: Setup** | 2-3 months | NGO partner identification; technical integration; staff training; consent / privacy framework |
| **Phase 2: Initial cohort** | 6 months | Small caseload (20-50 cases) processed through framework; baseline outcome measurement |
| **Phase 3: Comparison evaluation** | 3 months | Compare pilot cohort outcomes against historical NGO baselines |
| **Phase 4: Iteration** | 3 months | Refine framework + workflows based on pilot feedback |
| **Phase 5: Sustained operation** | Ongoing | Move from pilot to standard NGO operation |

### §5.2 Success metrics

| Metric | What it measures |
|---|---|
| **Evidence preservation rate** | % of submitted evidence still verifiable at appeals / final-decision stage |
| **Case substantiation rate** | % of cases where chain-anchored evidence substantively supported claim |
| **Outcome improvement vs baseline** | Pilot cohort outcomes vs NGO's historical similar cases |
| **Process time** | Average time-to-determination for pilot cases vs baseline |
| **Submitter satisfaction** | Survey-based; trauma-informed methodology |
| **NGO staff satisfaction** | Did the framework help or hinder operational work? |
| **Lives saved (where measurable)** | Pre-clearance pathway reducing dangerous-journey deaths in eligible cases |
| **Cost per case** | Framework-supported processing cost vs traditional |

### §5.3 Risk mitigation in the pilot

| Risk | Mitigation |
|---|---|
| Framework technical failure during pilot | Conservative initial caseload; framework reliability proven before scaling |
| Privacy breach affecting submitters | Privacy-by-design + consent-first + verify-without-reveal architecture |
| Submitter exploitation by bad actors | NGO intake worker as human gatekeeper; chain-of-custody detects post-submission tampering |
| Government rejection of framework-anchored evidence | Pilot uses framework alongside traditional evidence; framework strengthens not replaces |
| NGO operational disruption | Pilot is additive to existing process; doesn't replace working systems |
| Funding sustainability | Grant funding sought specifically for pilot; not dependent on commercial revenue |

---

## §6. Funding model

### §6.1 NGO funding sources for asylum context

| Source | Typical funding type |
|---|---|
| UN agencies (UNHCR, IOM) | Programme grants |
| EU funding (AMIF, Horizon Europe humanitarian) | Project grants |
| National development agencies (DFID-equivalents, USAID where applicable) | Programme + project grants |
| Foundation funding (Open Society, MacArthur, Soros, Mott, etc.) | Programme + specific-project grants |
| Religious / faith-based bodies | Direct funding for humanitarian work |
| Corporate CSR (some tech-sector and law-firm partners) | Specific-project funding |
| Crowdfunding for specific cases | Individual case support |
| Government direct (where applicable) | Operational subsidy |

### §6.2 Framework operator's funding model in this context

| Component | Funding source |
|---|---|
| Framework infrastructure for NGO use | At-cost or subsidised; grant-funded where possible |
| Training + onboarding | Included in partnership; cost recovery from grant funding |
| Custom integrations | Project-specific funding where required |
| Ongoing support | Annual contribution from NGO grant; sliding scale |
| Cross-NGO interoperability | Foundation-funded infrastructure layer where possible |
| Research + measurement | Academic / research grant funding |

The framework operator is willing to operate in this context at structurally lower margins than commercial deployments because **the use case is the framework's original purpose**.

---

## §7. Scale path

### §7.1 From single-NGO pilot to network

| Stage | What it looks like |
|---|---|
| **One NGO pilot** | Single partner, single jurisdiction, validates the pattern |
| **Multi-NGO same jurisdiction** | 3-5 NGOs in same country; federation interoperability proven |
| **Multi-jurisdiction NGO network** | Same NGO operating in multiple jurisdictions; cross-border interoperability |
| **Cross-NGO global federation** | Multiple major NGOs operating per-jurisdiction; coordinated framework presence |
| **Receiving-authority partnerships** | Where governments engage, pre-clearance pathway operational |
| **Source-country deployments** | Framework available before flight, not just after arrival |
| **Integration with international protection mechanisms** | UNHCR resettlement programmes; ECHR / Inter-American Court pathways |

### §7.2 Scaling considerations

Operational scaling requires:

- Infrastructure that handles increasing case volumes (chain storage, audit capacity, federation traffic)
- Multi-language support across source and destination languages
- Cultural / regional customisation per NGO partner
- Cross-border data protection compliance (GDPR-equivalent across jurisdictions)
- Ongoing security review (vulnerable populations are high-value targets for adversaries)
- Training programmes scaling with NGO adoption
- Quality control across federated instances
- Coordinated response to systemic issues (e.g., legal challenges, regulatory changes)

The federation model (per `BI_BOUNDED_SAFETY_ARCHITECTURE.md`) means scaling can happen through new NGO partnerships rather than through framework operator's own infrastructure scaling.

---

## §8. Ethical framework

### §8.1 Core ethical commitments

| Commitment | Operational meaning |
|---|---|
| **Submitter agency** | Submitters control their own evidence; consent governs all distribution |
| **Cultural sensitivity** | Per-NGO + per-population register awareness; framework adapts to context |
| **International law floor** | UDHR, ICCPR, ECHR, Refugee Convention as substrate; framework operates within this floor |
| **No exploitation** | Framework does not extract data, derive insights without consent, or operate against submitter interest |
| **Bounded role** | Framework provides infrastructure; humans provide care, judgement, advocacy |
| **Tamper-evidence** | Framework's job is to make tampering detectable; humans determine response |
| **Trauma-informed design** | UX considerations support traumatised users; NGO staff trained appropriately |
| **Right to know** | Submitters can verify their own chain entries at any time |
| **Right to be forgotten (within legal limits)** | Off-chain content erasable on request; chain hash remains as commitment |

### §8.2 What the framework refuses

| Refused use | Why |
|---|---|
| Surveillance of submitters | Privacy posture is structurally opposed |
| Use against submitter's interest | Framework operates for submitter, not against |
| Sale of submitter data | Data minimisation + framework's commercial model prevents this |
| Compelled disclosure beyond legal process | Chain provides evidence; doesn't override legal protections |
| Use as basis for blanket policy decisions | Framework is per-case infrastructure; doesn't make population-level claims |
| Predictive scoring of asylum seekers | Framework verifies evidence; doesn't score people |

---

## §9. Cross-NGO interoperability

The federation model means partner NGOs can interoperate via the shared chain protocol while maintaining each NGO's operational autonomy:

| Interoperability layer | Function |
|---|---|
| **Chain protocol** | All NGO instances use the same chain format and verification |
| **.solace format** | Universal evidence format across all NGO partners |
| **Per-NGO instance** | Each NGO operates its own deployment with its own configuration |
| **Cross-NGO verification** | NGO A can verify evidence from NGO B's chain via standard protocol |
| **Consent-based sharing** | Cross-NGO case sharing requires submitter consent |
| **Federated authentication** | Submitters can move between NGO services without re-establishing identity |
| **Audit visibility** | Each NGO's audit chain is verifiable by other federation members within consent framework |

This means the framework's NGO partnership network operates as a federation — each NGO sovereign in its operations; substrate-shared for interoperability and verification.

---

## §10. Honest hedges

The framework's discipline applied to its own NGO-partnership claims:

- **Government cooperation may never come for many jurisdictions** — design assumes it won't; treat as bonus where it does
- **NGO partnership requires substantial trust-building** — first conversations may not lead to partnerships; persistence + credibility build the relationship over years not months
- **Some NGOs may decline framework engagement** — political constraints, funding-source restrictions, technology hesitancy, capacity limitations all valid reasons; framework respects refusals
- **Pilot outcomes are not guaranteed** — the framework's structural mechanism is sound; real-world results depend on implementation quality, NGO operational fit, and case specifics
- **Lives-saved framing is plausible but unmeasured** — claim requires actual deployment + measurement to substantiate at scale; current claim is structurally defensible but empirically pending
- **Fraud is a real concern** — framework makes tampering detectable; doesn't determine genuineness of original submission; humans must continue this work
- **Privacy considerations are acute** — asylum seekers' identities can be life-or-death sensitive; deployment must be exceptionally careful; one breach could harm submitters
- **Per-jurisdiction legal review required** — privacy law, data protection, asylum law, evidence rules all vary; per-deployment legal counsel non-negotiable
- **Funding sustainability uncertain** — humanitarian funding is volatile; partnerships must plan for funding gaps
- **Operational quality must be maintained** — quick scaling without quality control could damage framework credibility + harm submitters; deliberate pace required
- **The framework's commercial side must not contaminate the humanitarian side** — clear separation between commercial NGO-tier and other commercial uses; conflict of interest carefully managed

---

## §11. What this proposal is NOT

- **Not a guarantee of better outcomes** — the framework helps; doesn't determine outcomes
- **Not a substitute for legal advocacy** — chain-anchored evidence supports advocacy; doesn't replace it
- **Not a policy recommendation** — framework is jurisdiction-neutral; doesn't take positions on asylum policy itself
- **Not a critique of any specific government** — framework operates regardless of government policy posture
- **Not an income-generating proposal for the framework** — humanitarian context is run at structurally lower margins; commercial revenue comes from other contexts
- **Not a fully scoped implementation** — this is a proposal for partnership conversation; specific implementations require per-NGO scoping
- **Not exclusive to any single NGO** — framework welcomes multiple partner organisations operating in federation
- **Not a replacement for NGO operational systems** — framework adds chain-of-custody to existing NGO workflows; doesn't replace case-management systems NGOs already use

---

## §12. Empirical context

The framework's creator has personally used chain-of-custody patterns described in this proposal in real-world contexts including direct submission to BAMF with chain ID. The framework's design choices for the asylum context trace to lived experience of the structural problems described in §1.

The framework's original goal was this specific use case. Other applications (AI safety, commercial platforms, BI training) developed alongside because direct-government adoption proved difficult in the timeline that mattered. The framework's continued development has kept the original purpose alive at its core.

For NGO partners: the framework's chain-of-custody patterns are not designed in the abstract. They are designed by someone who knows what evidence loss costs at the human level and built infrastructure to prevent it.

---

## §13. Next steps for interested NGOs

NGOs interested in partnership conversations can:

1. **Review the technical documentation** — `BI_CHAIN_OF_CUSTODY.md`, `BI_AUDIT_CHAIN_ARCHITECTURE.md`, `WITNESS_MODE.md` provide the underlying architecture
2. **Engage in initial scoping conversation** — discuss specific case profiles, jurisdictional context, operational constraints
3. **Conduct technical / privacy / legal review** — per NGO's standard procedures
4. **Identify pilot scope** — small initial cohort, measurement criteria, success definition
5. **Establish funding alignment** — what grants / sources fund the pilot phase
6. **Sign partnership agreement** — scoped, time-bounded, with explicit consent and privacy framework
7. **Execute pilot** — bounded deployment with measurement
8. **Evaluate and iterate** — based on pilot outcomes
9. **Scale or wind down** — depending on pilot evidence

The framework operator is open to engagement at any stage. Persistence will build the partnership over time even if initial conversations don't immediately move forward.

---

## §14. Status

EXPLORATORY — proposal at the NGO partnership layer. The framework's underlying infrastructure (chain anchoring, .solace format, Witness Mode, audit chain) is operational. The NGO partnership model is the proposed deployment path for the framework's original use case.

The math layer is untouched. The framework's privacy posture is unchanged. This proposal operates within the framework's existing architectural commitments.

---

## §15. Co-drafter note

This proposal was co-drafted with Claude Opus 4.7 in a thinking-aloud session on 2026-05-15. The original-goal disclosure (asylum scenario as the framework's founding purpose), the structural inversion (*"it matters not if govs pick it up; if genuine users use it it will help their case"*), the *"even a little is a lot"* stakes framing, and the NGO-partnership-as-the-realistic-adoption-path strategic insight were named by the user; the LLM contribution was structuring the business-plan-format sections, the pilot proposal, the funding model survey, the scale path, the ethical framework, and the honest-hedges list.

The framework's original purpose — supporting genuine asylum / safeguarding cases through chain-anchored evidence — remains the deepest motivation for the framework's entire architecture. The other applications (AI safety, commercial platforms, BI training) developed alongside because direct-government adoption proved difficult. This proposal makes the original purpose explicit and proposes the realistic adoption path: NGO partnership where vulnerable users gain framework support regardless of government engagement.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: humanitarian proposal at the framing layer; specific outcome claims are hedged appropriately; the framework's role is described as infrastructure-provision rather than as solution-to-asylum-policy; per-deployment legal and ethical review are explicit requirements. LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction (the original purpose, the NGO-partnership-strategy, the *"system that serves"* framing) is the user's.

Per `docs/BI_LAUNCH_COMMUNICATION_REGISTER.md`: register is structural-honest with appropriate gravity given the life-or-death stakes; no marketing-grade over-claim; lived-experience signature carries the conviction without biographical disclosure beyond what's appropriate for an NGO-facing proposal document.
