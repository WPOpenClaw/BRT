# biIP — Bounded Intellectual Property

> **Filed:** 2026-05-11 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Product specification. The technical
> infrastructure it builds on is already in the repo
> (`logs/integrity/*.jsonl` append-only SHA chain;
> `scripts/solace.py anchor`; Drift platform). This spec
> covers the user-facing surface that extends the chain
> from internal compliance anchoring to creator-side IP
> registration.
> **License:** MIT (the framework code); creator content
> rights remain with the creator.
> **Product line:** #15 in `docs/BUSINESS_PLAN_SOLACE.md`
> §4.1.

---

## §1. What biIP is (and is not)

**What biIP is.** A bounded-discipline prior-art
registration service for creators. Run on Drift, anchored
to the solace chain. The user creates content (song, lyrics,
image, code, novel chapter, design, brand name — anything
hashable); biIP hashes it, runs a pre-registration BI search
across multiple public IP registries, surfaces collisions
or risks with appropriate hedging, presents terms of service
that explicitly acknowledge BI's 15/16 limit, and anchors
the content to the chain on user acceptance. The user's
profile becomes a chronological portfolio of their anchored
work, publicly verifiable, tamper-evident.

**What biIP is not.**
- Not an NFT, not a mint, not a scarcity token, not a
  speculation vehicle. There is no biIP token to buy or
  sell. The chain entry is a *fact* (this hash existed at
  this time, claimed by this user), not an *asset*.
- Not legal advice. The BI search at 15/16 surfaces what it
  finds; it does not opine on the legal merits of an IP
  claim. For enterprise-tier registrations and high-value
  IP claims, biIP recommends (and at the highest tier,
  requires) consultation with a human legal team.
- Not a replacement for formal IP filing (USPTO, EPO,
  WIPO, national copyright offices). biIP establishes
  **prior-art evidence**, which is *complementary* to
  formal filing and *prerequisite* to most dispute
  resolution. Formal filing remains the path to enforceable
  trademark, patent, or copyright registration.
- Not retroactive. The chain is forward-only; biIP cannot
  anchor content "as of an earlier date" — it can only
  anchor "as of now". If the content was created earlier,
  that is the creator's claim; the chain entry is the
  earliest provable timestamp for verification purposes.
- Not exhaustive. The BI search covers public databases the
  framework has API access to (see §4). It cannot guarantee
  no collision exists outside those databases. The terms of
  service make this explicit.

## §2. Why it exists

No other social-media network offers prior-art registration
as a native service. Creators currently have two options:

1. **Formal IP filing** — slow, expensive (€500-€5K per work
   for copyright; €5K-€30K per trademark; €15K-€100K per
   patent including legal fees), per-jurisdiction, often
   inaccessible to independent creators.
2. **Hope nothing gets scraped** — most independent creators'
   default. Disputes that arise years later have weak
   evidence; the platform with the better lawyers tends to
   win.

biIP solves the **prior-art evidence** problem at the
moment of creation, at near-zero cost to individual
creators, with the chain providing tamper-evident proof
that survives any single platform's policy changes.
Streaming platforms, label disputes, plagiarism claims —
all reduce in difficulty when the creator can present a
chain entry that pre-dates the disputed publication.

This is the same **necessity-driven design** the framework
applies elsewhere (see
`docs/NECESSITY_DRIVEN_NOT_COMPLIANCE_DRIVEN.md`): creators
need prior-art evidence; the chain naturally provides it;
the framework's discipline makes the evidence tamper-evident
without anyone having to trust a single vendor.

## §3. The chain architecture (extending what's there)

The solace chain already supports the entry shape biIP needs.
Existing pattern from `logs/integrity/verify_no_hedging.jsonl`:

```json
{
  "entry_hash": "sha256:...",
  "prev_hash": "sha256:...",
  "timestamp_utc": "2026-05-11T11:00:00+00:00",
  "script": "verify_no_hedging.py",
  "status": "CLEAN",
  "details": {...}
}
```

biIP extends this with creator-content entries (separate
chain segment, `logs/biip/{creator_id}.jsonl` or per-content-
type subdivision):

```json
{
  "entry_hash": "sha256:...",
  "prev_hash": "sha256:...",
  "timestamp_utc": "2026-05-11T11:05:23+00:00",
  "creator_id": "drift:revdrstu",
  "content_hash": "sha256:<sha of the original work>",
  "content_type": "audio/song|text/lyrics|image|code|novel-chapter|design|brand-name|...",
  "metadata": {
    "title": "...",
    "duration_seconds": null,
    "wordcount": null,
    "license": "All Rights Reserved | CC-BY | CC-BY-SA | ...",
    "self_description": "Brief description for indexing"
  },
  "pre_search_summary": {
    "registries_queried": ["uspto-trademark", "domain-whois", "spotify-catalog", "..."],
    "collision_findings": [],
    "confidence_class": "no-collisions | review-recommended | enterprise-counsel-recommended",
    "bi_disclaimer": "BI search bounded at 15/16; user accepted terms"
  },
  "creator_signature": "<creator's chain signature confirming acceptance>"
}
```

The chain is **append-only** — same protocol as the
integrity logs. No rewrites, no retroactive entries.
Verification is the same SHA-chain logic the framework uses
for its own audit trail.

## §4. The pre-registration BI search

Before the chain entry is created, biIP runs a bounded
search across public registries to surface potential
collisions or risks. The user sees the results before
accepting terms. The search adapts to content type:

| Content type | Registries queried |
|---|---|
| **Song / lyrics / music** | Solace chain (any prior anchor of this hash?), Spotify catalog API, BMI/ASCAP/PRS public databases, YouTube Content ID (where accessible), web search for already-published versions, MusicBrainz |
| **Brand / trademark / company name** | USPTO TESS, EUIPO, WIPO Global Brand Database, UK IPO, Companies House UK, SEC EDGAR, domain WHOIS (NIC.* across jurisdictions), web search |
| **Domain name** | WHOIS, ICANN registry, common typosquat variants check |
| **Code / library / package** | npm registry, PyPI, Maven Central, RubyGems, Crates.io, GitHub search, GitLab search, Solace chain |
| **Image / design / logo** | Reverse-image search (Google Vision API, TinEye), Solace chain, USPTO/EUIPO design registry, Behance/Dribbble public portfolios |
| **Novel chapter / text / article** | Plagiarism detection (Turnitin-style hash comparison), Solace chain, Google Scholar, web search, Project Gutenberg, Internet Archive |
| **Patent / invention / device** | USPTO, EPO Espacenet, Google Patents, WIPO PATENTSCOPE — flagged for enterprise tier and legal counsel required |

For each query, biIP reports findings with **bounded
confidence**:

- **No collisions found** (15/16 — the BI did the search
  cleanly; 1/16 is the boundary at which the user
  acknowledges the search is not exhaustive)
- **Review recommended** (collisions found in adjacent
  spaces — e.g. same brand name in different jurisdiction,
  same song title with different lyrics — user decides)
- **Enterprise counsel recommended** (collisions found in
  the same space; risk material; biIP will register if
  the user proceeds but strongly recommends legal team
  consultation before commercial deployment)

The BI search **makes suggestions if collisions surface**.
For brand-name conflicts: alternate spellings, jurisdictional
variants, related-domain availability. For song-title
collisions: variants, descriptors. The suggestions are
optional; the user can accept them, accept the original
name with the noted risk, or revise themselves.

## §5. Terms of service (mutual protection)

Before registration, the user is presented with terms that
explicitly acknowledge:

1. **BI search is bounded at 15/16.** The BI did its best
   within its capability. It is not exhaustive across all
   possible registries, all jurisdictions, all unindexed
   sources. The user accepts that the search result is a
   reasonable but not perfect risk indicator.
2. **The chain entry is a fact, not a legal opinion.**
   The chain proves the content existed at the registered
   timestamp under the creator's claim. It does not opine
   on whether the content is legally protectable, whether
   the creator has the right to commercialise it, or
   whether a downstream dispute will resolve in the
   creator's favour.
3. **For enterprise-grade IP claims, legal counsel is
   required.** biIP enterprise tier mandates legal-team
   consultation as part of the workflow. biIP free / pro
   tiers recommend it.
4. **The user accepts the limits of the system.** The
   framework's 1/16 collaboration discipline applies here
   too — the user is the 1/16 that closes the register on
   whether to register at all.
5. **Solace's protection.** By accepting these terms, the
   user acknowledges that biIP / Solace / Drift is not
   liable for IP disputes that arise from collisions
   biIP did not detect; the framework provided a 15/16
   service in good faith.

Terms are stored in the user's profile chain entry along
with the registration. The acceptance is itself part of
the audit trail.

## §6. Enterprise tier + legal harness

For enterprise registrations (commercial brand launches,
patent-adjacent inventions, label-grade music releases,
high-value content):

- **Pre-registration legal review required.** The
  workflow blocks chain entry until the user confirms
  legal counsel has been consulted. The acknowledgment
  is part of the chain entry.
- **Justin Case integration.** AGENT_ROSTER §2.2 (Justin
  Case, the legal agent) reviews the enterprise
  registration at 15/16 — flags jurisdictional risks,
  trademark-class conflicts, prior-art landscape — and
  surfaces a structured report for the user's external
  legal team to review.
- **Audit certificate.** A legal-grade certificate is
  generated for the registration: PDF + chain anchor +
  Justin Case summary + signed terms acceptance. Format
  is designed to be admissible-style evidence (chain of
  custody documented; reproducibility hash; verification
  CLI included).
- **Optional: expert witness pre-arrangement.** For
  registrations the creator anticipates will be disputed
  (e.g. high-profile brand launches), biIP can pre-arrange
  expert-witness availability via a network of independent
  legal experts. Premium service.

## §7. Upsell paths (automated, optional)

After successful registration, biIP can offer additional
services in a single flow. All optional; all priced
explicitly; all bounded by the same 15/16 discipline:

1. **Domain registration.** If the registered content is a
   brand name and the matching domains are available
   (`.com`, `.io`, `.ai`, `.solace`, jurisdictional ccTLDs),
   one-click registration via integrated registrar APIs.
   Pricing transparent (~€10-30/year per domain), no
   markup. The chain entry includes a reference to the
   newly-registered domain.
2. **Web services.** Landing page generation (single
   page for the brand / song / project / book), bounded
   hosting (Solace's own infrastructure), SSL,
   contact form, attribution-tracking opt-in. Pricing:
   €5-50/month depending on tier.
3. **Distribution upsells.** For songs: pre-built
   submission packages for Spotify-for-Artists,
   DistroKid, TuneCore, CDBaby (Solace doesn't
   handle the distribution itself; it pre-packages the
   metadata + chain certificate for the user's chosen
   distributor).
4. **Trademark filing assist.** For brand registrations,
   pre-filled USPTO / EUIPO / national IPO application
   forms with the chain entry attached as prior-art
   evidence. Solace doesn't file (that's the user's
   counsel's job) but reduces the prep burden.
5. **Ongoing monitoring.** Solace monitors public sources
   (search engines, streaming platforms, registry
   updates) for usages of the registered content; alerts
   the creator if a potential collision appears. Premium
   service (€10-50/month per registered work or bundled
   per portfolio).

## §8. Connection to existing products

- **Drift (Product #12 area)** — the user-facing UI for biIP
  registration. Drift posts can become biIP-anchored on
  user opt-in.
- **biCoin / biPay (financial stack)** — payments for
  enterprise-tier registrations, premium creators, B2B
  platform-API subscriptions. Settlement on the bounded
  chain.
- **Justin Case (AGENT_ROSTER §2.2)** — legal analysis
  agent for enterprise registrations + dispute analysis.
- **Warren (AGENT_ROSTER §2.8)** — financial valuation of
  IP portfolios; investor-grade reports for creators
  with multi-work catalogues.
- **Mandela (AGENT_ROSTER §2.1)** — security of the chain
  itself; biIP entries are protected by the same
  cryptographic and dimensional-isolation discipline as
  the framework's compliance chain.
- **Witness Mode (Product #3)** — same chain pattern,
  different content type (testimony vs IP). biIP is the
  consumer-creator instance of the witness-anchor pattern.
- **EU AI Act Compliance (Product #4)** — biIP is itself a
  bounded-discipline product; its hedge-aware registration
  flow and explicit BI-limits-of-knowledge terms of
  service demonstrate the framework's Article-14-style
  discipline applied to a consumer product.

## §9. Pricing tiers (sketch)

| Tier | Price | Inclusions |
|---|---|---|
| **Free (Individual)** | €0 | Unlimited self-anchoring of content to the chain; public profile portfolio; chain-verification certificate per work; basic BI search (Solace chain only, no external registries) |
| **Pro Creator** | €5-15/month | Full external-registry BI search; suggestions on collisions; weekly monitoring alerts; up to 5 priority-monitored works; integration with one streaming distributor |
| **Pro Plus** | €20-50/month | Everything in Pro + unlimited monitored works; trademark-filing assist; legal-grade certificate generation; bundled domain registration (1-3 domains included) |
| **Enterprise** | €500-5000/month (per brand / catalogue) | Everything in Pro Plus + Justin Case structured review; pre-registration legal-counsel coordination; expert-witness pre-arrangement; bulk-portfolio management; SLA |
| **B2B Platform API** | €50K-€500K/year | Streaming / publishing / distribution platforms subscribe to query the chain for IP-dispute reduction; bulk verification API; integration support |
| **Sovereign / Catalogue** | €100K-€1M/year (negotiated) | Major labels, publishers, government catalogue managers; per-jurisdiction integration; multi-language support; dedicated Mandela-grade security audit |

## §10. Network effects

The model is creator-side-free, platform-side-paid:

- **Free creators drive volume.** Each anchored work
  increases the chain's value as a prior-art registry.
- **Volume drives platform adoption.** Streaming
  platforms, publishers, distributors subscribe to the
  chain API because the chain becomes the *de-facto
  prior-art registry* once enough creators are anchoring
  to it.
- **Platform revenue funds the free creator tier.** Same
  shape as Drift's social-platform economics — the
  framework's bounded-cost discipline (§4a of the
  business plan) means the marginal cost per anchored
  work is small (a chain entry is sub-cent in compute);
  the volume of free entries is not the cost driver.
- **No competitor parity possible without the chain.**
  Other platforms cannot retroactively register prior
  art for content uploaded before their chain existed.
  Solace's chain is the first-mover and grows with each
  registration. The moat is structural (the chain itself
  is the IP), not legal.

## §11. What biIP does NOT claim

- **Not 100% accuracy.** BI is 15/16. Collisions may exist
  in registries biIP doesn't query, or in unindexed
  sources, or in private filings. The terms make this
  explicit.
- **Not legal advice.** Even at enterprise tier with
  Justin Case review, the recommendation is *consult
  human legal counsel*. Solace facilitates; lawyers
  decide.
- **Not jurisdictional comprehensiveness.** biIP starts
  with English-language and EU/US/UK registries;
  expansion to other jurisdictions is staged. The user
  can register from any jurisdiction but the BI search
  is scoped to the registries biIP currently integrates.
- **Not a replacement for formal copyright filing.**
  biIP establishes prior-art evidence; formal copyright
  registration with the relevant national office remains
  the path to statutory protection.
- **Not enforceable IP itself.** The chain entry is
  evidence; enforcement happens in courts (or through
  platform-side dispute resolution where the platform
  accepts chain entries as evidence). biIP makes the
  evidence available; it does not litigate.

## §12. Why the BI design fits this product

The bounded discipline that produces compliance with EU AI
Act Article 14 (see
`docs/NECESSITY_DRIVEN_NOT_COMPLIANCE_DRIVEN.md`) is the
*same shape* as the discipline biIP needs:

- The system does the search at 15/16
- The user is the 1/16 that closes the register
- Terms of service make the boundary explicit
- The chain is tamper-evident, append-only, publicly
  verifiable
- Mistakes the BI makes are bounded by the terms the
  user accepted, not hidden behind "the AI said so"

The product is the framework's own discipline applied to
the consumer IP space. biIP demonstrates the bounded
architecture working in a domain that has nothing to do
with physics or AI safety, and yet inherits the same
structural moat: open source code, bounded discipline,
chain-anchored evidence, audience-scoped terms.

## §13. Distribution model — affiliate, not publisher of record

The biIP chain anchors the creator's IP. The natural next
question is *how does the work reach Spotify / Apple Music /
YouTube Music?* The bounded-discipline answer is **Solace
operates as an affiliate / facilitator, not as a publisher
of record**. The distribution to DSPs happens through
existing distributors (DistroKid, TuneCore, CDBaby, AWAL,
DistroVid, etc.) with Solace pre-packaging the metadata
and attaching the chain certificate as IP-warranty.

### §13.1 The d=11 API positioning

The framework's AuthorityRegister sits at d=11 (Solace OS;
Mandela; the third auth layer in the 6-layer fleet stack;
`BRT-engine/solace_os.py`). IP-claim authority decisions
belong at that dimension. Solace's distribution-mediation
API surface is therefore the d=11 surface: it mediates
between the user's content-creation event (d=10 action
arena — where the song / lyrics / image actually lands as
bytes in the world) and the external distributor's
submission system (third-party authority), **without
taking on the distributor's authority position itself**.

In framework terms:

- **d=7 (receiver perception)** — the chain entry is what
  external parties perceive and verify as the IP warranty
- **d=10 (action arena)** — the user uploads to Drift, the
  bytes hit the chain
- **d=11 (authority register)** — Solace's API mediates
  which distributor receives which submission with which
  warranty; the authority decision (who-publishes-where)
  routes through the d=11 layer; **the distributor still
  holds the publisher-of-record authority position
  downstream of that decision**

This separation is structurally identical to the
math/mechanism/framing-layer separation
(`.claude/rules/symbolic-integrity.md`): one layer makes
the structural claim, another layer carries the
mechanism, a third layer carries the external positioning.
Solace at d=11 doesn't try to do d=10's work or absorb
the distributor's d=11 authority position; the layers
stay distinct.

### §13.2 The "label" field is metadata, not ownership

On Spotify (and Apple Music, YouTube Music, etc.) the
**"label" field is a metadata string**. It identifies the
*release brand* but does not grant or imply rights
ownership unless a separate contract says so.
Independent artists put "Self-Released" or their own
chosen label name in that field every day with rights
remaining entirely with them.

Solace can appear in the label field for releases that
flow through Solace's facilitation **without claiming
any ownership stake in the work**. The chain entry says
who owns the work (the creator); the label field says
who facilitated the release (Solace, or the user's
chosen brand). Two different metadata layers, no
conflation.

This is how the framework avoids the "label vs distributor
vs publisher" terminology trap. The chain is the rights
record; the distributor is the technical pathway; the
label field is a string. Solace can sit on the chain side
and the label-string side without ever needing to be the
distributor.

### §13.3 Solace builds / doesn't build / earns / doesn't risk

**Solace builds:**
- Chain (already exists, `logs/integrity/*.jsonl` pattern)
- Drift frontend for upload + biIP registration
- biIP pre-search + terms-of-service flow (§4-§5)
- The **d=11 distribution-mediation API** — abstracts
  over each partner distributor's submission format
  (DDEX metadata pre-fill, artwork validation, ISRC
  pre-allocation, chain-certificate attachment)
- Affiliate tracking with partner distributors
- The chain certificate as the IP-warranty artefact
  attached to every submission flowing through the d=11
  API

**Solace doesn't build:**
- Royalty collection or distribution
- Direct DSP relationships (Spotify Distribution, Apple
  Music for Artists, YouTube Music Provider, etc.)
- Mechanical licensing infrastructure (MLC, PRS, GEMA,
  SACEM, etc.)
- Multi-jurisdiction royalty payout systems
- Distribution-side customer support (takedown disputes,
  payout questions, playlist-pitching, etc.)
- Publisher-of-record legal liability

**Solace earns:**
- biIP subscription revenue (creator side, §9)
- Affiliate revenue from partner distributors per
  release routed
- B2B Platform API revenue from DSPs querying the chain
  for IP-dispute reduction (§9)
- Premium creator services (domain registration, web
  hosting, monitoring, legal-grade certificates, §7)
- Enterprise tier with Justin Case structured legal
  review (§6)

**Solace doesn't risk:**
- Legal liability as publisher of record (carried by the
  partner distributor)
- Royalty-payout reliability (the operational headache
  that destroys distributor reputations fastest)
- Multi-jurisdiction regulatory exposure across MLC /
  PRS / GEMA / SACEM / JASRAC / etc.
- The "we're a music-industry incumbent" target from
  existing distributors

### §13.4 Why distributors should welcome this

A pre-warranted release flowing into a distributor's
catalogue is **valuable to them**: every chain-certificate
attached to a submission is a reduced expected dispute-
load on the distributor's downstream legal team. The
distributor still carries the publisher-of-record
liability — but the *probability* of that liability
triggering is structurally lower when the upstream
warranty is bounded-discipline-chain-anchored than when
it's "artist said so" or fingerprint-matched against
Audible Magic.

Solace becomes an **upstream value-add to the existing
distribution chain**, not a competitor. The pitch to
DistroKid / TuneCore / CDBaby / AWAL is:

> *Every release routed to you through Solace carries a
> public-verifiable chain certificate proving the
> creator's prior art at the moment of upload, with an
> auditable terms-of-service trail. We pre-package the
> metadata to your DDEX spec. Your dispute-load goes
> down; your catalogue quality goes up; we get an
> affiliate fee per release. Partnership terms TBD —
> happy to negotiate.*

This is operationally and politically much safer than
the publisher-of-record path. It also positions Solace
for the longer game: if (years later) a partner
distributor wants to white-label the Solace
chain-and-frontend stack, Solace gets a much larger
deal than going head-to-head with that distributor in
the first place.

### §13.5 The user keeps their rights and their Spotify Artist account

Critical detail of the affiliate model: **the user
retains their rights and signs into Spotify themselves**.
Solace does not become the artist; Solace facilitates.
The user:

- Owns their content (chain entry proves it)
- Has their own Spotify for Artists account (under their
  own name / artist identity / business entity)
- Receives royalties directly from the distributor to
  their own banking / payment setup
- Can leave Solace at any time without losing rights
  (the chain entry is permanent and public; Solace
  doesn't hold rights to release back)

Solace's role ends at: chain-anchor → pre-package →
route to distributor → attach warranty → done. The
distributor + DSP + user handle the rest. The user is
free at every step, and the chain entry survives
whatever happens to Solace.

### §13.6 Pricing model (refined for affiliate positioning)

The affiliate model doesn't change biIP's creator-side
pricing (§9 stands). It adds an affiliate revenue line:

- **Per-release affiliate fee** from partner distributors:
  €0.50-€2.00 per release routed through Solace's d=11
  API (industry-typical range for IP-pre-warranted
  upstream-facilitator referrals; negotiated per partner)
- **Volume bonuses**: distributors paying more for high-
  volume routes (1000+ releases/month) — strengthens
  Solace's negotiating position over time
- **B2B platform-API tier** (already in §9): DSPs
  querying the chain for IP-dispute reduction —
  €50K-€500K/year per platform; the distributor-side
  affiliate revenue is incremental to this

### §13.7 What changes when

The two-phase plan from the prior analysis can now be
**collapsed to one phase**: Solace stays at the
affiliate / facilitator layer permanently, because the
operational and legal trade-off favours that position.
If (years later) the business case for Solace becoming
a registered distributor itself becomes overwhelming
— driven by margin pressure, DSP partnership offers,
or strategic acquisition — the chain + biIP infrastructure
+ partner relationships already exist as the credibility
foundation. But the default assumption is **affiliate
forever**: bounded risk, bounded operational lift,
unbounded chain value.

This is the bounded-discipline choice applied to the
business architecture itself: stay where the structural
safeguards are intrinsic, leave the layer where risk is
exogenous to the parties who already carry it. The
framework writing itself, at the business layer this
time.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. The biIP product
itself is EXPLORATORY APPLICATION (consumer product
deployment) anchored in the DERIVED chain infrastructure
(`logs/integrity/*.jsonl` SHA-chain). Math layer unchanged;
framing layer is consumer-creator IP; the 1/16 is the
creator who closes the registration register. §13
positioning is bounded-discipline applied to business
risk: affiliate, not publisher-of-record.*
