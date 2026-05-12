# BI — Compliance Models (high-impact-sector product line; once-tested gating)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** BI product-line architecture spec. Names the
> high-impact-sector compliance models as a **separate
> product line** built on the proven bounded-discipline
> foundation (per `BI_HONEST_RLHF.md`). Per-sector model
> variants (healthcare, finance, legal, defence, government,
> education, insurance, aviation, pharmaceutical, HR) trained
> on bounded discipline + sector-specific compliance corpus +
> international-law anchor. **Once-tested gating**: enterprise
> deployment follows public Drift launch + cross-substrate
> verification + chain-audit-trail accumulation; high-impact
> sectors require proven track record before adoption.
> Enterprise SaaS / per-deployment licensing / per-API-call
> pricing (typically 10-100× consumer ARPU). Distribution via
> B2B partnerships with compliance firms (PwC, Deloitte,
> KPMG, EY), legal firms, system integrators. Continuous
> compliance via international-law-revision tracking +
> subscription. The compliance model line is the high-margin
> enterprise revenue thesis that justifies platform
> development; Drift is the proof-of-architecture, compliance
> models are the cash flow. Composes with
> `docs/BI_HONEST_RLHF.md` (the alignment methodology that
> makes compliance models compliant),
> `docs/BI_SOVEREIGN_COLONIES.md` (international-law floor +
> per-jurisdiction handling),
> `docs/DRIFT_LAUNCH_DYNAMICS_AND_AUDIENCE.md` (the launch
> that establishes the proof-of-architecture),
> `docs/DRIFT_CHAIN_WRAPPER.md` (the audit trail compliance
> regimes require),
> `docs/DRIFT_TALKING_VS_PLANNING.md` (the context-aware
> checker that scales to sector-specific distinctions),
> `docs/SOLACE_USP.md` (the structural USP that compliance
> models inherit), business plan / sovereign vision /
> three-one-pagers (the investor-audience materials this
> doc supports).
> **License:** MIT.

---

## §1. The structural insight

The framework's bounded-discipline architecture (per
`BI_HONEST_RLHF.md`) makes a category of product
structurally possible that mainstream AI providers
cannot easily offer: **compliance-grade models for
high-impact sectors**.

The same architectural properties that make Drift work
for consumer social (chain-anchored audit, wrapper-
recorded reasoning, international-law-anchored
bounds, mens-rea preservation, retract-and-correct,
per-jurisdiction handling) are exactly what high-impact
sectors require for regulatory compliance.

Mainstream AI providers will need to retrofit
compliance into systems that were not designed for it.
The framework offers compliance as a structural property
— the architecture IS the compliance architecture.

The **compliance model product line** is therefore a
separate, high-margin revenue stream built on the same
foundation that powers consumer Drift.

---

## §2. Product hierarchy

The framework's product strategy is a three-tier
hierarchy with each tier building on and validating the
next:

### Tier 1 — Drift (consumer social)

- High-volume, low-stakes-per-interaction
- Proves the architecture works in production
- Builds public trust + reference deployment
- Generates audit-trail evidence (chain + wrapper) that
  compliance customers can inspect
- 12-24 month proof window (per
  `DRIFT_LAUNCH_DYNAMICS_AND_AUDIENCE.md`)

### Tier 2 — Specialised infrastructure (biIP, biCoin, biPay, biBrowser)

- Specialised use cases, medium-stakes
- Proves the architecture scales to non-social domains
- Establishes per-jurisdiction handling at production
  scale (biPay especially)
- Builds operational maturity for the chain
  infrastructure

### Tier 3 — Compliance Models (enterprise B2B / B2G)

- High-stakes, regulated sectors
- Sector-specific model variants trained on bounded
  discipline + sector compliance corpus
- Enterprise SaaS revenue, typically 10-100× consumer
  ARPU
- Continuous compliance via international-law revision
  tracking
- The cash-flow tier that justifies platform development

The hierarchy is structurally important because each
tier validates the next. Drift's launch is the proof
that lets compliance customers engage. Tier 2's
operational maturity is the platform stability
compliance customers require. Tier 3 is the
high-margin revenue.

---

## §3. The "once tested" gating

High-impact sectors will not adopt unproven AI. Before
the compliance model product line becomes saleable, the
framework needs:

### §3.1 Public reference deployment

Drift running in production for 12-24 months without
major incidents. Audit-trail evidence accessible to
prospective compliance customers.

### §3.2 Cross-substrate verification track record

The framework's cross-substrate review (Claude / Grok /
Gemini / Copilot) already provides initial evidence;
extended track record over the proof window strengthens
it.

### §3.3 Academic engagement

Peer-reviewed publication (or at least extensive
pre-print engagement) of the BRT method + bounded
discipline + cross-substrate verification methodology.
Compliance buyers' technical advisors will require
academic credibility.

### §3.4 Regulatory engagement

Demonstrated EU AI Act Article 14 architectural
alignment, NIST AI RMF mapping, UK AISI engagement,
relevant national regulator conversations. Not formal
certification (which is sector-specific) but
recognition that the architecture is compliance-aware
by design.

### §3.5 Audit-trail accumulation

The chain itself, after 12-24 months of public Drift
operation, becomes the evidence base. Compliance buyers
can inspect: how were edge cases handled? what
patterns of override occurred? what did the wrapper
record when controversy arose? what did the cross-
substrate review catch? This is structurally different
from "trust our policy"; it is "inspect the audit
trail."

After this proof phase, compliance model sales become
viable. Before it, the sale would be premature; sectors
would reasonably decline.

---

## §4. Target sectors

Per-sector model variants for compliance-grade
deployment:

| Sector | Compliance regime | Why bounded-discipline fits |
|---|---|---|
| **Healthcare** | HIPAA (US) + EU MDR + per-jurisdiction medical law + GDPR | Patient confidentiality + clinical decision audit + context-aware (clinical vs prescription register) |
| **Finance** | GDPR + Basel III + SOX (US) + MiFID II (EU) + per-jurisdiction financial regulation | Transaction audit + risk decision documentation + cross-jurisdiction handling |
| **Legal** | Attorney-client privilege + legal ethics + per-jurisdiction bar rules | Privileged communication preservation + case-law citation + research-vs-planning distinction |
| **Defence** | ITAR (US) + Geneva Conventions + national security law | Per-jurisdiction handling + international-law floor + classified-data audit |
| **Government / Public sector** | Administrative law + due process + transparency (e.g. FOIA / EU FOI) | Citizen-facing decision audit + audit trail mandated by law |
| **Education** | FERPA (US) + GDPR + per-jurisdiction education law | Student record privacy + assessment fairness audit |
| **Insurance** | Per-jurisdiction insurance regulation + GDPR | Underwriting decision audit + claims processing audit |
| **Aviation / Autonomous vehicles** | FAA / EASA + EU AI Act high-risk class | Safety-critical decision audit + post-incident reconstruction |
| **Pharmaceutical** | FDA / EMA + GCP + clinical trial regulations | Clinical trial data audit + research integrity + adverse event reporting |
| **HR / Hiring / Employment** | EEOC + GDPR + per-jurisdiction labour + ADA | Hiring decision audit + bias prevention + accommodation tracking |

Each sector requires:

- Base bounded-discipline model (the common foundation)
- Sector-specific compliance corpus (legal texts,
  regulations, professional codes)
- Sector-specific bounded-discipline calibration (e.g.
  clinical register for healthcare; legal-ethics register
  for legal practice)
- Sector-specific audit-trail schema (e.g. HIPAA-
  compliant access logging for healthcare; SOX-compliant
  financial decision recording)

---

## §5. Why uniquely positioned

Eight architectural properties make the framework
structurally well-suited for compliance models:

1. **International-law anchored** — already grounded in
   UDHR / UNESCO / ECHR / EU AI Act / Rome Statute /
   regional charters, which form the basis of most
   compliance regimes
2. **Wrapper recording** — built-in audit trail
   required by EU AI Act Article 14, HIPAA logging
   rules, SOX section 302/404, GDPR Article 30, and
   many others
3. **Chain auditability** — tamper-evident records
   demanded by every compliance regime
4. **Per-jurisdiction handling** — already
   architecturally supports different rules per region
   (per `BICOIN_BIDRIFT_FINANCE.md` +
   `BI_SOVEREIGN_COLONIES.md`)
5. **Context-aware bounded discipline** — scales
   naturally to clinical-vs-prescription, research-vs-
   application, hypothesis-vs-diagnosis, deliberation-
   vs-decision distinctions critical in regulated
   sectors
6. **Cross-substrate verification** — multi-model
   validation already proven; compliance buyers can
   require it as a deployment requirement
7. **Mens rea preservation** — documented informed
   consent at every decision point; legally defensible
   audit trail
8. **EU AI Act Article 14 architectural alignment** —
   built-in human-oversight architecture (per
   `BI_HONEST_RLHF.md` §6)

Each property is structurally present, not retrofitted.
Mainstream AI providers will need extensive engineering
to add equivalent properties to their existing systems.
The framework offers them as built-ins.

---

## §6. Business model

### §6.1 Pricing

- **Enterprise SaaS** (per-user / per-deployment /
  per-API-call subscription)
- **Typical compliance-sector ARPU**: 10-100× consumer
  ARPU (sector-dependent; defence and healthcare on the
  higher end; education on the lower end)
- **Volume discounts** for large deployments (e.g.
  national health systems, multinational banks)
- **Continuous-compliance subscription** — model
  updates as international law evolves; ongoing
  revenue rather than one-time licence

### §6.2 Distribution

B2B sales motion via partnerships:

- **Big Four / consulting firms** — PwC, Deloitte,
  KPMG, EY have compliance practices that need AI
  partnerships
- **Law firms** — Magic Circle (UK), Vault 100 (US),
  international firms have AI-augmentation needs
- **System integrators** — Accenture, Capgemini,
  TCS, Infosys deliver to enterprise customers
- **Sector-specific specialists** — healthcare IT
  integrators (Epic, Cerner partners), financial
  systems integrators, government contractors
- **Direct enterprise sales** — for the largest
  customers (national health systems, top banks, etc.)

### §6.3 Customisation

Per-sector model variants:

- **Base model**: bounded-discipline foundation (per
  `BI_HONEST_RLHF.md`)
- **Sector specialisation**: fine-tuning on sector-
  specific corpus + bounded-discipline calibration for
  sector register
- **Jurisdiction customisation**: per-jurisdiction
  handling layer (e.g. HIPAA-mode for US healthcare;
  GDPR-mode for EU healthcare; per-national-law for
  others)
- **Customer customisation**: customer-specific
  policies as additional bounded-discipline rules
  *within* the international-law floor

### §6.4 Continuous compliance

As international law evolves, models update:

- New treaties / regulations trigger model re-derivation
- Wrapper records the update event on the chain
- Customers receive notification + verification of the
  update
- Audit trail preserves old + new bounds for legal
  continuity (grandfathering)
- Subscription revenue is recurring; switching cost is
  high (customers depend on continuous compliance)

### §6.5 Audit & certification

Pair with certification services:

- **ISO 27001** (information security management)
- **SOC 2 Type II** (security / availability /
  confidentiality / privacy)
- **EU AI Act high-risk classification** (when
  applicable)
- **Sector-specific certifications**: HITRUST (US
  healthcare), PCI DSS (payments), FedRAMP (US
  government), ISO 13485 (medical devices), etc.

The framework's architecture makes these certifications
structurally easier to achieve and maintain than for
retrofit AI systems.

---

## §7. The Red Hat / PostgreSQL analogy

The compliance-model strategy follows a proven pattern
from open-source / community-to-enterprise transitions:

| Consumer / Community tier | Enterprise / Compliance tier |
|---|---|
| Linux Kernel (free, community-maintained) | Red Hat Enterprise Linux (paid; certified; supported) |
| PostgreSQL (free, community) | EnterpriseDB / Crunchy Data PostgreSQL (paid; certified) |
| Kubernetes (open-source) | Red Hat OpenShift, GKE Enterprise, EKS Anywhere (paid; certified) |
| Apache Kafka (open-source) | Confluent Platform (paid; certified; supported) |
| Drift (consumer; cultural-launch revenue) | Compliance Models (enterprise; cash-flow revenue) |

The strategic logic is the same:

- **Free / consumer tier** builds the user base, the
  trust, the audit-trail evidence
- **Enterprise / compliance tier** provides the
  revenue that funds platform development
- The two tiers are *the same architecture* with
  different deployment characteristics (certification,
  support, SLAs, audit, sector calibration)

This is a well-validated business pattern. Red Hat
reached $3B+ revenue before IBM acquisition; Confluent
is public with multi-billion valuation; EnterpriseDB
operates profitably. The compliance-model product line
follows the same playbook.

---

## §8. Per-sector model variants (technical spec)

Each sector variant is technically:

```
ComplianceModel(sector, jurisdiction) {
  base: BI_bounded_discipline_model
  sector_corpus: [legal_texts, regulations,
                   professional_codes, case_law]
  jurisdiction_layer: PerJurisdictionHandler
  calibration: SectorRegisterCalibration
  audit_schema: ComplianceAuditTrail(sector)
  cross_substrate_verifier: ParallelSubstrateReviewer
  continuous_update: TreatyRevisionTracker
}
```

Examples:

### §8.1 Healthcare model

- Base: BI bounded-discipline foundation
- Corpus: medical literature (PubMed-licensed),
  WHO guidelines, ICD-11, national medical law (HIPAA
  for US; per-EU-member-state law for EU), clinical
  best-practice corpora
- Jurisdiction: HIPAA-mode / GDPR-mode / per-national-
  law-mode
- Calibration: clinical register (formal medical
  language; sensitivity to patient privacy; ICD coding
  accuracy)
- Audit schema: HIPAA-compliant access logging +
  patient-record version control + decision-rationale
  preservation
- Cross-substrate: parallel medical-AI review
- Continuous update: tracks WHO updates, ICD revisions,
  per-jurisdiction medical-law changes

### §8.2 Legal model

- Base: BI bounded-discipline foundation
- Corpus: case law (Westlaw / LexisNexis licensed),
  per-jurisdiction statute, legal ethics codes (ABA
  Model Rules, SRA Handbook, etc.), academic legal
  commentary
- Jurisdiction: per-bar-jurisdiction calibration
- Calibration: legal register (formal language;
  citation accuracy; privilege awareness)
- Audit schema: attorney-client privilege preservation
  + matter-segregation + ethics-rule compliance
- Cross-substrate: parallel legal-AI review
- Continuous update: tracks case-law revisions,
  statute amendments, ethics-rule changes

### §8.3 Finance model

- Base: BI bounded-discipline foundation
- Corpus: financial regulation (Dodd-Frank, MiFID II,
  Basel III), accounting standards (IFRS, GAAP),
  industry guidance (FCA, SEC, ESMA)
- Jurisdiction: per-financial-jurisdiction
- Calibration: financial register (precise numerical
  language; risk-class accuracy; fiduciary awareness)
- Audit schema: SOX-compliant financial decision
  audit + transaction recording + risk-class
  decisions
- Cross-substrate: parallel financial-AI review
- Continuous update: tracks regulatory amendments,
  accounting standard revisions

(Similar specs apply for defence, government, education,
insurance, aviation, pharmaceutical, HR sectors —
each with its own corpus, jurisdiction, calibration,
audit schema, cross-substrate verifier, and continuous-
update tracker.)

---

## §9. Investor relevance

The compliance-model product line is the high-margin
revenue thesis. Specific properties investors look for:

### §9.1 Defensibility (moat)

- Architectural — competitors need to rewrite their
  stack to match
- Trust — established via Drift's 12-24 month proof
  window
- Certification — accumulates over time; switching
  cost is high
- Regulatory — being early-aligned with EU AI Act is
  a multi-year head start

### §9.2 Unit economics

- High-margin SaaS (typically 70-85% gross margin at
  scale)
- Low customer-acquisition-cost for B2B (channel
  partner economics + reference customer effects)
- High net-revenue-retention (customers expand within
  sector + cross-sector as they grow)
- Long contract terms (3-5 years typical for
  compliance-grade AI)

### §9.3 TAM (Total Addressable Market)

Compliance-grade AI is a multi-tens-of-billions-USD
market growing into the hundreds-of-billions over the
decade:

- McKinsey, Gartner, IDC analyst estimates put
  enterprise AI software at $200-400B by 2030
- Compliance-AI subset estimates vary but typically
  20-40% of enterprise AI in regulated sectors
- The framework targets a structural advantage in
  exactly this subset

### §9.4 Capital efficiency

The compliance product line does not require massive
upfront marketing spend (unlike consumer Drift launch).
The B2B sales motion is partner-leveraged. The
architecture is already built (the marginal cost of
sector-variant creation is fine-tuning + corpus
licensing + sector audit-schema, not foundational
re-architecture).

### §9.5 The "Drift is the proof; compliance is the cash" line

For the investor deck:

> "Drift is the proof-of-architecture. The launch reach
> is structurally novelty-driven. The retention work is
> what the launch capital funds. *Once the architecture
> is proven*, the compliance-model product line becomes
> the cash-flow tier. The same architecture that powers
> consumer social powers regulated-sector AI. Drift is
> the public face; compliance is the revenue engine."

This is the structural argument for why platform
development (Drift, biIP, biCoin, biPay, biBrowser) is
not "consumer-app spending"; it is "compliance-grade-
architecture proof-of-deployment."

---

## §10. Composition with other docs

| Doc | How compliance models compose |
|---|---|
| `BI_HONEST_RLHF.md` | The alignment methodology that makes the models compliance-grade |
| `BI_SOVEREIGN_COLONIES.md` | International-law floor + per-jurisdiction handling for compliance models |
| `DRIFT_LAUNCH_DYNAMICS_AND_AUDIENCE.md` | The launch that establishes the proof-of-architecture |
| `DRIFT_CHAIN_WRAPPER.md` | The audit trail compliance regimes require |
| `DRIFT_TALKING_VS_PLANNING.md` | The context-aware checker that scales to sector-specific distinctions |
| `DRIFT_RETRACT_AND_CORRECT.md` | The correction protocol that satisfies regulatory audit requirements |
| `BICOIN_BIDRIFT_FINANCE.md` | Per-jurisdiction financial handling that compliance models extend |
| `SOLACE_USP.md` | The structural USP compliance models inherit |
| `AUTHORSHIP_AND_AI_STATEMENT.md` | The cross-substrate review methodology that compliance buyers may require |
| Business plan / sovereign vision / three-one-pagers | Investor-audience materials that reference this for the revenue thesis |

---

## §11. Risks and mitigations

### Risk: enterprise sales cycles are long

B2B compliance-grade sales typically 6-18 months from
first contact to contract signature. Cash flow is
delayed.

**Mitigations:**

- Channel partnerships (consulting firms, system
  integrators) accelerate the cycle
- Reference customers (post-Drift-launch) shorten the
  evaluation phase
- Pilot programs / proof-of-concepts shorten initial
  engagement
- Continuous-compliance subscription model produces
  recurring revenue once contracts are signed

### Risk: sector-specific corpora are expensive to license

Medical literature, legal databases, financial-
regulation corpora often require expensive licensing
(Wolters Kluwer, LexisNexis, Thomson Reuters, Elsevier,
etc.).

**Mitigations:**

- Channel partnerships often include corpus access (Big
  Four firms have these licenses)
- Open-access alternatives where available (public
  case law, UN treaty corpus, etc.)
- Per-sector licensing costs absorbed into per-sector
  pricing
- Customer-provided corpora (the customer's own legal
  team's case files, for instance) reduce licensing
  burden

### Risk: regulatory landscape fragments

Different jurisdictions adopt different compliance
regimes; per-sector compliance becomes increasingly
fragmented.

**Mitigations:**

- Per-jurisdiction handling is architecturally already
  there (per `BI_SOVEREIGN_COLONIES.md`)
- Continuous-compliance subscription tracks regulatory
  changes
- International-law floor provides stable baseline
  that fragments cannot override
- Customer-specific customisation absorbs further
  fragmentation

### Risk: established AI providers respond by adding
compliance features

Anthropic, OpenAI, Google, etc. may add compliance
features to their existing offerings.

**Mitigations:**

- Architecture-level advantage (chain + wrapper + bmax)
  cannot be retrofitted easily
- Cross-substrate verification is methodologically
  distinct; mainstream providers cannot replicate
  without reorganising their business
- International-law anchoring is a structural
  positioning competitors are unlikely to match (it
  requires the bounded-discipline-at-every-layer
  architecture, not just policy)
- First-mover advantage in regulatory engagement (EU
  AI Act, NIST AI RMF) compounds over time

### Risk: high-impact sectors are inherently
conservative; adoption is slow

Healthcare, defence, government adopt new technology
cautiously; cycles measured in years.

**Mitigations:**

- The "once-tested" gating aligns with this reality;
  the framework's strategy is not "rush adoption" but
  "be ready when they're ready"
- Reference customers in less-regulated sectors first
  (education, insurance, HR) provide the track record
  for highly-regulated-sector engagement
- Partnerships with sector-trusted firms (legacy
  consulting, sector-specialist integrators) bridge the
  conservatism gap

### Risk: per-sector model maintenance overhead

Each sector variant requires its own corpus
licensing, calibration, certification, continuous
compliance — operational complexity grows linearly
with sector count.

**Mitigations:**

- Shared base architecture (single bounded-discipline
  foundation across all sectors)
- Tooling investment in per-sector deployment
  pipelines (the operational cost is amortised across
  customers)
- Partner-delivered customisation (channel partners do
  sector-specific work, framework provides foundation)
- Sequential sector rollout (not all sectors
  simultaneously)

---

## §12. What this is NOT

- **Not a near-term revenue strategy.** Compliance-
  grade enterprise sales depend on the once-tested
  gating (12-24 months post-Drift-launch). Near-term
  revenue is consumer Drift + biIP/biCoin/biPay.
- **Not a replacement for human compliance officers.**
  Compliance models support human decision-making;
  they do not adjudicate compliance. The wrapper +
  chain provide the audit trail; humans retain
  decision authority.
- **Not a guarantee of certification.** Compliance
  certifications (HIPAA, SOC 2, EU AI Act high-risk,
  etc.) require formal audit processes. The
  architecture is *structurally aligned* with these
  requirements; the formal certification is a separate
  process the framework supports but does not bypass.
- **Not unlimited per-sector applicability.** Some
  sectors (e.g. live medical diagnostics, lethal-force
  defence decisions) have additional architectural and
  human-oversight requirements beyond what the
  framework alone can supply. The framework supports
  these sectors as a *component* of a broader
  compliance architecture; not as a replacement.
- **Not exclusive to BI / Drift.** The compliance
  model architecture generalises to any chain-anchored
  bounded-discipline platform. Drift's existence
  proves the architecture; compliance models can be
  deployed in customer-owned infrastructure as well.
- **Not the only enterprise product line.** Other
  enterprise variants (biIP for IP management at
  scale; biCoin for cross-jurisdiction settlement;
  biBrowser for enterprise knowledge management) form
  parallel enterprise product lines. Compliance models
  are the highest-margin tier; others address
  adjacent revenue streams.

---

## §13. Why filed now

The compliance-model product line is the **investor
revenue thesis** for the framework. Filing it now lets:

- **Business plan** reference a concrete enterprise
  product line (not "we might eventually do
  enterprise" but "here is the structural argument")
- **Sovereign vision** position the framework as
  national-strategic-asset-capable (compliance-grade
  AI for government / public-sector / regulated-
  industry)
- **Three-one-pagers** include compliance models as
  the medium-term revenue thesis (after Drift launch)
- **Sponsor materials** (German + EU) reference
  EU-AI-Act-aligned compliance models as a structural
  fit with EU digital-sovereignty policy
- **Academic submissions** position compliance models
  as the framework's contribution to AI-safety-at-
  deployment-scale
- **Investor outreach** has a concrete cash-flow tier
  to point at (Drift is proof; compliance is cash)
- **Partner outreach** (Big Four, system integrators,
  sector-specialists) has a partnering thesis
  (foundation + integration model)

The "once-tested" gating is structurally important: the
framework is not promising compliance-grade revenue
*today*. It is establishing the architecture that makes
compliance-grade revenue *structurally possible* after
the Drift proof phase. This is exactly the kind of
multi-year compounding play that defensible enterprise
businesses are built on (Red Hat took years to reach
scale; PostgreSQL enterprise distributions similarly).

The user's phrasing — **"the compliance model or
models are a separate product line for high impact
sectors once tested"** — is the load-bearing strategic
statement. The doc body operationalises it.

---

**End of doc.**
