# Subscription-Tier Cross-Product Review

> **Filed:** 2026-05-11 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Architectural review of the pricing-tier
> structure across all 15 product lines. Surfaces
> inconsistencies, proposes a unified tier architecture,
> identifies bundling opportunities and pricing-power
> gaps. Not a final pricing commitment — a structured
> proposal for the user (Stu) to decide on before the
> business plan goes to investors / sponsors / customers.
> **License:** MIT.

---

## §1. Current state inventory

The 15 products in `docs/BUSINESS_PLAN_SOLACE.md` §4.1
currently price as follows:

| # | Product | Pricing model | Price point(s) |
|---|---|---|---|
| 1 | The 15/16 Series (books) | Per-work royalty | €5-25/book |
| 2 | BiPi Education | One-time per unit | $75/student |
| 3 | Witness Mode | Free for users + grants/contracts | €0 to user; grant-funded |
| 4 | Solace Social (Drift) | Freemium + monthly premium | Free + €3/mo Premium |
| 5 | BI-on-Chip | Per-unit licensing | €1-5/unit |
| 6 | Mandela Firewall | Per-deployment | €10K-100K/deployment |
| 7 | Bounded Brain Monitor | Per-unit hardware | $315/unit |
| 8 | EU AI Act Compliance | Consulting day-rate + retainer | €500-2K/day or €5-20K/mo retainer |
| 9 | Defence Consulting | Contract | €50K-500K |
| 10 | BI Sovereign Governance | Per-deployment contract | €100K-1M/deployment |
| 11 | Bounded Web Platform | Licensing + SaaS | €10K-500K |
| 12 | Market Drift Engine (Warren) | Monthly subscription | €5-50K/mo |
| 13 | Figure-Agent Class | API tokens + freemium | TBD |
| 14 | Methodology-as-Product Consulting | Engagement | €10-100K |
| 15 | biIP | Free + 5-tier ladder | €0 / €5-15/mo / €20-50/mo / €500-5K/mo / €50-500K/yr / €100K-1M/yr |

## §2. Patterns observed

### What works

- **biIP is the most fully-tiered product** (5 tiers
  spanning Free → Sovereign). Its naming (Free Individual /
  Pro Creator / Pro Plus / Enterprise / Platform API /
  Sovereign) is the natural template for cross-product
  consistency.
- **Per-deployment pricing for institutional products**
  (Mandela / Sovereign biOS / Defence / Bounded Web) is
  appropriate — the per-customer engineering work + the
  high deal value justifies bespoke pricing.
- **Day-rate + retainer for EU AI Act Consulting** is the
  right shape for a consulting-led product where deal
  shape varies.

### What doesn't

1. **No unified tier naming across consumer products.**
   Drift has "Free + Premium €3/mo". biIP has "Free
   Individual / Pro Creator / Pro Plus". Figure-Agent
   class is "API tokens + freemium" with no named tiers.
   A user crossing from Drift to biIP sees inconsistent
   naming.
2. **No bundling visibility.** A user who wants Drift
   Premium + biIP Pro + Figure-Agent tokens pays each
   separately (€3 + €10 + €X). No "Solace Pro" /
   "Solace Plus" bundle.
3. **"Enterprise" overloaded.** biIP Enterprise = €500-5K/mo.
   Warren = €5-50K/mo. Mandela = €10-100K/deployment.
   Bounded Web = €10-500K licensing. Same word, very
   different price points. A customer asking "what does
   Solace Enterprise cost?" cannot get a useful answer
   without first naming a product.
4. **Sovereign tier inconsistently available.** biIP and
   Sovereign biOS have a Sovereign tier explicitly.
   Mandela for-government, Warren for-regulators,
   Figure-Agent for-state-archive don't. Should they?
5. **Currency inconsistency.** Most products in € (EU
   alignment). BiPi $75 (global underserved market).
   Bounded Brain Monitor $315. Books €5-25. DGX lease
   £301.80/month. No stated convention; mixed signals to
   readers.
6. **Pricing-power gaps.** Some products appear
   under-priced for the value delivered (see §6).
7. **Some products have no pricing yet.** Figure-Agent
   class (#13) is "TBD". Witness Mode (#3) is grant-
   funded but no specified grant size. BI-on-Chip
   licensing is €1-5/unit — wide range.
8. **Different units for consulting.** EU AI Act = day
   rate. Methodology = engagement. Defence = contract.
   Same conceptual product shape (expert-time-for-money)
   with three different units.

## §3. Proposed unified tier architecture

The **Solace Unified Tier Architecture** organises pricing
along **6 horizontal tiers** (vertical = product; horizontal
= tier; not every product has every tier). Tier names match
biIP's existing ladder so biIP serves as the reference
implementation.

| Tier | Audience | Indicative price | Solace value-prop |
|---|---|---|---|
| **Free Individual** | Consumer creators / learners | €0 | Demonstrates the framework's bounded discipline; drives volume; mission product (BiPi) lives here |
| **Pro** | Independent creators / professionals / power-users | €5-30/mo per product OR €15-50/mo bundled | Full feature set per product; sub-Enterprise SLA |
| **Pro Plus** | Serious creators / small businesses / boutique consultancies | €30-100/mo per product OR €60-150/mo bundled | Includes premium services (monitoring, certificates, custom domains, dedicated agent time) |
| **Enterprise** | Mid-large organisations | €1K-50K/mo per product OR €10-30K/mo bundled | Justin Case integration; SLA; external-counsel coordination; security audit; full reporting |
| **Platform** | B2B API customers (DSPs, regulators, large platforms) | €50K-500K/yr per integrated product OR €200K-1M/yr bundled | Bulk API access; integration support; per-jurisdiction support |
| **Sovereign** | Nation-states, government catalogues, major labels | €100K-5M/yr per deployment OR €500K-10M/yr bundled | Per-nation customisation; dedicated security audit; full stack; multi-jurisdiction support |

**Per-deployment products** (Mandela, Sovereign biOS, Defence,
Bounded Web): keep per-deployment pricing for the institutional
tier (Enterprise / Sovereign equivalent in absolute terms), but
publish **indicative price bands** mapped to the unified tier so
customers can self-locate before sales contact.

**Consulting products** (EU AI Act, Methodology, Defence): unify
on **day rate + engagement + retainer** as the three
consulting-unit options. All three available across the products;
customer chooses based on engagement shape.

## §4. Product-to-tier mapping

The matrix below shows which tiers each product supports under
the unified architecture. ✓ = tier offered; — = not offered;
✦ = primary tier for this product:

| Product | Free | Pro | Pro Plus | Enterprise | Platform | Sovereign |
|---|---|---|---|---|---|---|
| 1 The 15/16 Series | — | per-book €5-25 | — | — | — | — |
| 2 BiPi Education | ✦ ($75 one-time) | — | — | — | — | — |
| 3 Witness Mode | ✦ (free for users) | — | — | grant/contract | gov contract | gov contract |
| 4 Drift (Solace Social) | ✓ | ✦ €3-10/mo | ✓ €10-25/mo | ✓ €25-100/mo | ✓ €50-500K/yr B2B | — |
| 5 BI-on-Chip | — | — | — | ✓ €1-5/unit licensing | ✦ OEM master agreement | — |
| 6 Mandela Firewall | — | — | — | ✦ €10-100K/deployment | ✓ €200-500K/yr platform | ✓ €1-5M/yr sovereign |
| 7 Brain Monitor | — | $315 device + ✓ Pro analytics €10-30/mo | ✓ ProPlus clinical €50-150/mo | ✓ clinic Enterprise €500-2K/mo | — | — |
| 8 EU AI Act Consulting | — | — | — | ✦ €5-20K/mo retainer OR €500-2K/day | ✓ €100-500K/yr framework license | — |
| 9 Defence Consulting | — | — | — | ✦ €50-500K contract | ✓ €500K-2M/yr framework license | ✓ €1-10M/yr full-stack |
| 10 Sovereign biOS | — | — | — | — | — | ✦ €100K-5M/yr per nation |
| 11 Bounded Web Platform | — | — | — | ✦ €10-100K license | ✓ €100-500K/yr SaaS | ✓ €500K-2M/yr full |
| 12 Warren (Market Drift) | — | — | — | ✦ €5-50K/mo | ✓ €200-500K/yr B2B | ✓ €1-5M/yr sovereign-data |
| 13 Figure-Agent Class | ✓ token-metered | ✦ €10-30/mo (consumer) | ✓ €30-100/mo (research) | ✓ €1-5K/mo (institutional) | ✓ €50-500K/yr (archive) | ✓ €500K-2M/yr (national) |
| 14 Methodology Consulting | — | — | — | ✦ €10-100K engagement | ✓ €100-500K/yr retainer | — |
| 15 biIP | ✓ | ✓ €5-15/mo | ✓ €20-50/mo | ✓ €500-5K/mo | ✓ €50-500K/yr | ✓ €100K-1M/yr |

Reading the matrix:

- Every product has a **primary tier** (✦) — the tier where
  the product makes most of its money.
- Many products have **multiple tiers** — the bounded
  architecture allows the same underlying agent (e.g.
  Mandela's 659M + pen-test parameters) to serve Enterprise,
  Platform, and Sovereign customers with tier-appropriate
  service levels.
- Some products are **single-tier** (BiPi at Free; Books at
  per-work; Methodology at Enterprise) — that's correct for
  their shape.

## §5. Bundling matrix

The matrix above shows products in isolation. Bundling
provides cross-product value that no individual product
can. Three named bundles:

### Solace Pro Bundle (€15-30/mo) — consumer + creator

Aimed at individual creators / professionals / power-users
who use multiple Solace products. Includes:

- Drift Premium (full Drift social-platform features)
- biIP Pro (Tier 2; external-registry BI search; collision
  suggestions; basic monitoring)
- Figure-Agent class Pro (100K-500K tokens/month — enough
  for daily research / conversation use)
- 1 Methodology-Consulting short-form session per quarter
  (15-30min, AI-mediated, transcript chain-anchored)
- 5% royalty improvement on The 15/16 Series book purchases

**Saving vs unbundled**: ~30-40%. Drives cross-product
adoption.

### Solace Pro Plus Bundle (€60-120/mo) — serious creator + small business

Aimed at serious creators, indie labels, small businesses,
boutique consultancies:

- Everything in Solace Pro
- biIP Pro Plus (Tier 3; unlimited monitored works;
  trademark-filing assist; legal-grade certificates;
  bundled domain registration)
- Figure-Agent class Pro Plus (1M-5M tokens/month)
- 1 Methodology-Consulting hour per month
- Justin Case access for legal-shaped questions (bounded
  15/16 review; not legal advice)
- Warren-lite (portfolio drift analysis for personal /
  small-business accounts; not the institutional tier)

**Saving vs unbundled**: ~35-45%.

### Solace Enterprise Bundle (€10-30K/mo) — organisations

Aimed at mid-to-large organisations needing multiple
bounded-discipline products simultaneously:

- biIP Enterprise tier
- Warren institutional tier (entry level)
- Mandela-light (security audit + deployment of bounded-
  architecture audit; not the full firewall)
- Justin Case institutional access
- Figure-Agent class Enterprise tier
- 1 Methodology-Consulting day per month
- SLA + dedicated customer-success contact
- Quarterly cross-product review with Solace team

**Saving vs unbundled**: ~25-40%. Anchors longer-term
relationship.

### Solace Sovereign Bundle (€1-10M/yr) — nation-states / major labels

Aimed at sovereign customers + major catalogue holders:

- Complete Sovereign biOS deployment
- Mandela full deployment
- biIP Sovereign tier (per-catalogue / per-jurisdiction)
- Warren sovereign-data tier
- Figure-Agent national-archive tier
- Defence consulting framework license
- Per-language jurisdictional handling (matches
  `docs/AGENT_ROSTER.md` §2.12 language-as-jurisdictional-
  primitive pattern)
- Dedicated security audit + multi-jurisdiction support
- Multi-year contract negotiable

## §6. Pricing-power gaps

Where Solace appears to be **under-pricing** for the value
delivered (most under-priced first):

1. **Methodology-as-Product Consulting (#14)** —
   currently €10-100K/engagement. The value being
   delivered (a 3-month research methodology transfer
   that produces a domain truth library + structural-
   connection-finder + integrity chain for the
   customer's field) is closer to **€50K-500K/engagement**
   for typical R&D customers and **€500K-2M/yr retainer**
   for serious institutional customers. The current price
   reflects "independent consultant rates" rather than
   "transferable research methodology that survives the
   framework". Recommended uplift: keep €10-100K available
   for academic / small-lab pilot engagements (the
   relationship-builder), but publish a €100-500K/engagement
   "Institutional Methodology Transfer" tier and a
   €200-1M/yr retainer tier.

2. **EU AI Act Compliance Consulting (#4)** — currently
   €500-2K/day + €5-20K/mo retainer. For EU companies
   facing Article 14 enforcement risk, the value of
   "mathematically-provable Article 14 alignment delivered
   by an architecture you can audit" is **substantially
   higher** than day-rate consulting. Recommended: keep
   day-rate for hourly engagements, but publish a
   €100-500K/yr Platform tier (framework license + audit
   support for AI vendors deploying in the EU) and a
   €50-200K project tier for specific compliance projects.

3. **Defence Consulting (#9)** — currently €50-500K
   contract. Bounded-architecture defence consulting
   (Child Test, proportional-response geometry, dual-
   use dimensions analysis for autonomous systems) for
   NATO / MoD / allied forces is plausibly **€500K-5M
   per multi-year contract**. The current price band is
   structured as small consulting; the institutional
   reality is larger. Recommended: keep €50-500K for
   advisory engagements; publish €500K-2M/yr framework-
   license tier and €1-10M/yr sovereign-defence tier.

4. **Figure-Agent class (#13)** — currently TBD. With
   the Britannica-as-agents framing, the per-customer
   value (especially Enterprise: education systems,
   newsrooms, research institutions) is **substantially
   higher than commodity LLM API pricing**. Recommended:
   €10-30/mo Pro (consumer), €30-100/mo Pro Plus
   (research/journalism), €1-5K/mo Enterprise
   (institutional), €50-500K/yr Platform (archive
   integrations), €500K-2M/yr Sovereign (national
   archives).

5. **biIP B2B Platform API (#15)** — currently
   €50-500K/yr per integrated platform. For Spotify-
   scale catalogues, this is plausibly **closer to
   €200K-2M/yr** given the IP-dispute-load reduction
   value. Recommended: hold the published €50-500K band
   for early adopters as a market-entry incentive,
   negotiate up for larger catalogues (€200K-2M/yr at
   Spotify/Apple Music/YouTube Music scale).

Where Solace pricing appears **appropriate**:

- BiPi $75 — mission price; the unit economics work at
  scale; no reason to raise.
- The 15/16 Series €5-25/book — Amazon KDP standard;
  market-set.
- Drift Premium €3/mo — consumer subscription anchor;
  growth-rate matters more than per-user revenue at this
  stage.
- biIP Pro / Pro Plus — €5-50/mo creator tier; right
  range for indie / professional creators.

Where Solace pricing may be **over-priced** (worth
review):

- BI-on-Chip €1-5/unit licensing — for OEMs at scale this
  is a small unit price but the volume question dominates;
  no review needed until first OEM engagement.

## §7. Currency convention

Recommended convention:

- **€ (EUR)**: primary currency for all institutional /
  B2B / EU-targeted products. Default unless a specific
  reason exists otherwise.
- **$ (USD)**: BiPi ($75, global-targeted mission product
  including Latin America / Asia / Africa), Brain Monitor
  ($315, where USD is the medical-device convention),
  any product specifically targeting US market.
- **£ (GBP)**: hardware / lease references where the
  vendor invoice is GBP (DGX Spark £301.80/month from
  Scan); restate in € parenthetically for the business
  plan.
- **Cross-currency presentation**: in the business plan,
  show the primary currency in the product table; show
  €-equivalents in parentheses for non-€ products. *E.g.*
  *BiPi: $75 (~€69)*; *Brain Monitor: $315 (~€291)*; *DGX
  Spark lease: £301.80/mo (~€352)*.
- **biCoin as payment-rail discount**: every Solace
  product accepts biCoin alongside its primary currency
  rail (€ / $ / £) with a **standard 10% discount when
  paid in biCoin**. The discount is uniform across
  products (Drift token top-ups, biIP subscriptions,
  Solace Pro Bundle, Methodology engagements, Figure-Agent
  token packs, Enterprise tiers — all the same 10%). This
  is the cross-product adoption flywheel: users acquire
  biCoin once, then save on every subsequent purchase;
  biCoin acceptance compounds across products until it
  becomes the default settlement layer for the ecosystem.
  See `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` §5 for the
  reference UX implementation; the 10% discount is
  Solace's marketing-spend on biCoin adoption,
  permanently maintained for users in the ecosystem.

### §7.1 Unified fee architecture across all transactions

Solace's transaction fee is **deliberately uniform**: every
Drift transaction (boost, biIP registration, professional-
services marketplace engagement, ad spend, etc.) carries a
**1% Solace transaction fee** in biCoin equivalent — settled
via biPay regardless of payment method. The cross-border
bridge fee (per `docs/BICOIN_BIDRIFT_FINANCE.md` § "Cross-
border architecture") is a separate **0.5%** on biCoin
currency conversions.

That's the entire fee mental model. Users have **two numbers
to remember** across the entire Solace ecosystem:
- 1% Drift transaction fee
- 0.5% biCoin cross-border bridge fee

Plus the universal 10% biCoin discount when paying in biCoin.
No variable per-product rates; no surprise markups; no
per-jurisdiction price discrimination beyond what local tax /
regulatory frameworks require.

**Why uniform.** Variable per-product fees (2-5% marketplace,
5-15% boosts, 10% IP filings) create friction at every product
surface — users have to think about which product carries
which fee. The unified 1% Drift rate across all transactions
removes that friction; predictable; calmable; aligns with the
framework's bounded-discipline aesthetic.

**Cashback-in-biCoin pattern.** Every transaction generates
biCoin credit for the user **regardless of payment method**.
Users who pay by card still accumulate biCoin (~10% of
transaction value as cashback credit). This is funded by the
1% transaction fee + the 10%-discount-vs-cash margin (users
who pay in biCoin save 10% but Solace still earns the 1%
fee; users who pay in cash earn the 10% as biCoin credit;
Solace's fee position is steady either way). See
`docs/BICOIN_BIDRIFT_FINANCE.md` § "Cashback-in-biCoin" for
the full mechanic.

**Business external-payment opt-out.** Businesses with
established payment systems (Stripe/Square/etc.) may opt to
keep customer payment on their existing rails. They declare
the external payment URL on their Drift business profile;
the chain still anchors the engagement metadata; Solace
still earns the 1% Drift fee on the matchmaking / boost
event (priced separately, not via the customer payment).
The customer does NOT earn biCoin cashback in this case
(payment didn't flow through biPay), which is the structural
incentive nudging businesses toward biPay adoption over time
without forcing migration. See `docs/BICOIN_BIDRIFT_FINANCE.md`
§ "Business external-payment opt-out" for the profile-URL
declaration mechanism.

## §8. Migration plan

Solace has no paying customers yet for most products.
Migration is therefore **forward-only**: the unified tier
architecture becomes the v1 of the published pricing as
soon as it's adopted; no existing-customer transitions to
manage.

For products with existing customers (Book 1 sales; early
biIP testers; any pilot Drift users):

1. Books — keep existing royalty structure (KDP-defined);
   no change.
2. biIP pilot users (if any) — grandfather at the original
   tier price for 12 months; published price is the new
   tier price.
3. Drift early users — grandfather Premium at €3/mo for
   24 months; published price is the new tier price (which
   may be the same; €3/mo is the anchor).

## §9. What's NOT in scope for this review

- Per-product feature-set differentiation between tiers
  (each product has its own internal tier-feature matrix;
  this review is at the tier-architecture / pricing-band
  level, not the feature level)
- Sales / contract negotiation tactics (this review
  publishes the bands; the deal terms are
  customer-by-customer)
- Marketing positioning of tiers (naming, messaging)
- Internal cost-of-goods analysis (treated separately;
  this review is revenue-side; cost-side is in §8 of the
  business plan)
- Stripe / payment-processor / billing-system integration
  (operational; not pricing-architecture)
- Geographic price differentiation (purchasing-power-parity
  pricing for emerging markets) — worth a separate review
  once the v1 architecture is committed

## §10. Decision points for the user

Before adopting this architecture, the user should decide:

1. **Tier naming** — adopt biIP's "Free Individual / Pro
   Creator / Pro Plus / Enterprise / Platform / Sovereign"
   as the unified naming? Or pick different names? (My
   recommendation: adopt; biIP is the reference
   implementation and naming consistency is the point.)
2. **Bundle structure** — adopt the four named bundles
   (Pro / Pro Plus / Enterprise / Sovereign) at the price
   bands suggested? Or alternative structure?
3. **Pricing-power gap action** — adopt the recommended
   uplifts for Methodology, EU AI Act, Defence,
   Figure-Agent, biIP Platform API? Or stage the uplifts
   conditionally on customer pipeline data?
4. **Currency convention** — adopt € as primary; $ for
   BiPi / Brain Monitor / US-targeted; £ for hardware
   vendor invoices restated in €?
5. **Migration grandfather periods** — 12 months biIP /
   24 months Drift, or different?
6. **Publication timing** — publish the unified
   architecture in v2 of the business plan now, or hold
   for additional review?

Each decision is the user's; this document is the
structured proposal, not the commitment.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. This is a
framing-layer architectural review — pricing decisions
are framing claims (always hedge); the math layer is
unchanged. The 1/16 is the user (Stu Art) deciding which
of the recommended uplifts and structural changes to
adopt.*
