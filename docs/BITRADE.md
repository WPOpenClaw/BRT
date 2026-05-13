# biTrade — the commerce layer of the bi-* product family

**Status:** EXPLORATORY (framing-layer architecture proposal; commerce
brand surface, not a math claim)
**Date:** 2026-05-13
**Slot:** umbrella name for the marketplace / services / B2B-settlement
surface; `biLocal` mode named within.

---

## What biTrade is

biTrade is the **commerce layer** of the bi-* product family — a
single brand surface covering marketplace listings, service exchanges,
paid promotions, subscription billing, and B2B settlement between
biPi / biDrift / NullAPI instances. It is the layer where biCoin /
biCent move between accounts in exchange for goods, services, or
platform access.

biTrade is **not** a bank, broker, or regulated financial service. It
is a commerce layer above the existing payment rails (biPay verb,
biCoin / biCent units) — the same architectural slot that Etsy /
Fiverr / Gumroad occupy above Stripe / PayPal.

---

## The naming gift — three readings

The name carries three positive readings simultaneously:

1. **buy-trade** — the `bi → buy` phonetic pattern (consistent with
   biPay, biCoin, biCent). Spoken aloud, every product in the family
   reads as a commerce verb.
2. **by-trade** — the English idiom *"a carpenter by trade"* gives a
   craft / competence register. Reads as competence-based commerce,
   not gig-economy churn.
3. **bi-trade** — bilateral trade (the economics term for two-party
   exchange) aligns with the framework's bounded / two-party / |ΔS|<1
   structure. Trades on biTrade are bilateral by design.

The word "trade" ports as a brand name across markets (English uses
*trade*, German uses *Handel* natively but recognises *trade* in
tech / finance contexts, Spanish uses *comercio*, French uses
*commerce*). The English word stays as the brand surface, the same
way biCoin doesn't translate to biMünze.

---

## biLocal — the default geographic mode

**biLocal** is a mode (not a separate product) within biTrade — the
**default-on** geographic-proximity preference that surfaces local
sellers and service providers first.

The naming gift:

- **buy-local** — the `bi → buy` homophone delivers the globally
  recognised "buy local" consumer movement directly. *Buy local* is
  a meme across every market the platform will touch:

  | Market | Local-form of the meme |
  |--------|------------------------|
  | UK | "shop local" / "buy local" |
  | US / CA | "buy local" / "shop local" |
  | Germany | "regional kaufen" / *aus der Region* |
  | France | "produits locaux" / "consommer local" |
  | Spain | "consume local" |
  | NL | "lokaal kopen" |

- **bi-local** — bilateral + local. Trades that stay within a
  bounded radius. Aligns with the framework's d=4 bounded /
  finite-geometry positioning.

The architectural choice is **biLocal-on by default**: a biTrade
buyer sees nearby sellers first. The radius widens by user action,
not by platform default. This is a structural choice, not a
moral one — proximity reduces shipping cost, dispute-resolution
latency, and verification friction. The user can opt out to a
global search at any time.

Local-first by default is consistent with the framework's
Mittelstand alignment (small businesses serving regional customers)
and with the bounded ethic at the substrate layer.

---

## Regulatory calibration

The choice between "trade" and "bank" determines the regulatory
weight of the brand surface:

| Word | Weight | Compliance posture |
|------|--------|--------------------|
| bank | heavy | FCA / BaFin / FDIC / banking-licence territory |
| broker / exchange | moderate | FCA-MiFID / BaFin securities territory |
| **trade** | **light** | **Consumer protection only (Trading Standards / Verbraucherschutz)** |
| commerce / marketplace / shop | light | Same as trade |

biTrade sits at the **light** weight: consumer protection (returns,
refunds, descriptions match the goods), not financial-instrument
regulation. The platform never holds customer funds beyond the
time needed to clear a transaction; biCoin / biCent are utility
tokens (voucher framing — see `docs/BICOIN_BIDRIFT_FINANCE.md`
§UK voucher), not deposit liabilities.

Per-jurisdiction voucher classification (DE / EU-wide / US / others)
needs filing before launch in each market.

---

## Product family — clean slot allocation

The complete bi-* product family with biTrade and biLocal added:

| Slot | Name | What it is |
|------|------|------------|
| Hardware device | **biPi** | The physical / virtual user device |
| Payment verb | **biPay** | The action of paying / settling |
| Unit (headline) | **biCoin** | Tradeable round unit (1 biCoin = N biCent) |
| Unit (granular) | **biCent** | Per-transaction micro-unit (satoshi pattern) |
| Commerce layer | **biTrade** | Marketplace / services / B2B settlement umbrella |
| Geographic mode | **biLocal** | Default-on proximity preference within biTrade |
| Social layer | **biDrift** / Drift | Conversation, posts, engagement |
| Inference layer | **NullAPI** | Local-first AI inference (commercial brand) |
| Substrate | **BRT** | The framework itself (academic / verification) |

Each name fills one slot. None fight for the same job. biLocal is
explicitly a *mode* within biTrade rather than a separate brand,
which keeps the family surface count manageable while giving the
"buy local" meme its own first-class name.

---

## The umbrella benefit — what a business subscribes to

The load-bearing claim of biTrade as a brand: **a business signs
up once and gets the full commerce stack instantly**, instead of
assembling Stripe + Etsy + Fiverr + Mailchimp + Linktree + ID
verification + analytics piece by piece.

A single biTrade business subscription includes:

| Slot | Feature | What it does |
|------|---------|--------------|
| a | **Marketplace listings** | List goods (photos + descriptions + price in biCoin or local fiat), search-indexed across biTrade |
| b | **Service offerings** | List services (consulting, freelance, craft, gigs), with calendar / availability when needed |
| c | **Subscription billing** | Sell access tiers to own content / community, recurring billing in biCoin or card |
| d | **biCoin / biCent acceptance** | Accept Path-B payments natively (10% bonus path); card-path goes via existing rails |
| e | **Promotional placement** | Boost listings via paid placement; price scales with content-type tier handled at the platform layer |
| f | **B2B settlement** | Pay other biTrade businesses for inputs / services; biCoin-to-biCoin between business accounts, escrow optional |
| g | **Verification badge** | One-time business identity verification (see verification system in `docs/`); badge displayed on listings + storefront |
| h | **Analytics dashboard** | Listings performance, conversion, repeat-customer rate, biCoin float on account |
| i | **biLocal default** | Listings surface first to proximate buyers; opt-out to global at the seller's choice |

**Instantly** means at subscription activation — no per-feature
add-ons, no upgrade gates, no à-la-carte pricing. The business
pays the subscription, and the full stack opens.

The architectural reason this consolidates is that all features sit
on the **same** underlying payment rail (biCoin / biCent + biPay)
and the **same** identity layer (one-time verification, layered
display vs legal name). The platform builds on its own substrate
rather than integrating eight third-party APIs.

A small business running on the mainstream pattern today typically
operates ~8 separate services (payments / marketplace / services /
email / links / ID verification / analytics / dispute handling) with
~8 bills, ~8 identity submissions, and ~8 sets of terms of service.
biTrade consolidates that stack to one subscription with one
identity verification. The comparison is factual (count of
integrations), not evaluative.

---

## What biTrade is NOT (out of scope)

- **Not a bank.** No interest-bearing deposits, no lending, no
  fractional-reserve activity. biCoin / biCent on a user account are
  pre-paid utility credits (voucher), not deposit liabilities.
- **Not an investment platform.** biCoin is a utility token; biTrade
  is not a venue for regulated financial instruments.
- **Not an exchange.** biTrade does not list third-party currencies
  or securities. biCoin on-/off-ramp pricing is handled by external
  exchanges (Coinbase / Binance / Kraken at the platform level), not
  by biTrade.
- **Not a money-services business** (MSB / E-Money Institution) under
  most jurisdictions, by virtue of the voucher framing. Per-market
  legal review is still required before any specific launch.
- **Not a global-by-default marketplace.** biLocal is on by default;
  global reach is opt-in. This is a structural choice tied to the
  framework's bounded ethic.

---

## Open questions (named, deferred)

- **Per-jurisdiction voucher classification.** UK voucher VAT is
  covered in `docs/BICOIN_BIDRIFT_FINANCE.md` §UK voucher. Germany /
  EU-wide / US need similar per-jurisdiction filings before launch.
- **Verification provider integration.** One-time verification
  (Yoti / Onfido / Persona at the API level, billed once at
  business onboarding) needs provider selection + integration spec.
- **Cross-border settlement.** A UK biTrade business selling to a
  German biTrade buyer — biCoin movement is seamless, but VAT /
  Mehrwertsteuer / customs (for physical goods) needs a documented
  handler.
- **Dispute / chargeback handling.** Card-rail chargebacks are
  well-understood; biCoin-rail disputes need a defined process
  (escrow at the platform layer, multi-sig, or arbitration).
- **biLocal radius default.** What proximity radius is the default
  (postcode / county / Bundesland / 100km / 250km)? Likely
  per-category: groceries small, services medium, manufactured
  goods large. Spec needed.
- **biTrade subscription pricing.** This doc names the feature set,
  not the tier prices. Tier definition is a separate decision.

---

## Status

EXPLORATORY — architecture proposal at the brand / naming layer. The
underlying components (biCoin / biCent / biPay, verification, billing,
marketplace logic) are each at varying stages of implementation
across the docs in this folder. biTrade names the **commerce-layer
umbrella** that unifies them into one business-subscription surface.
biLocal names the **default geographic mode** of that surface.

The math layer is untouched. biCoin / biCent economics (per
`docs/DRIFT_MICRO_ECONOMY.md`) and the verification model (per
session-recorded design) are referenced, not re-quoted.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud
session on 2026-05-13. The naming choices (biTrade, biLocal), the
three readings (buy-trade / by-trade / bi-trade), the regulatory-
weight positioning, the umbrella-benefit list (a–i), and the
biLocal-default-on architectural choice were named by the user;
the LLM contribution was structuring the slot taxonomy, the
international-meme survey, and the out-of-scope list.

Per `.claude/rules/symbolic-integrity.md` and
`.claude/rules/no-aggression.md`: this is a framing-layer artifact
(commerce architecture), not a math-layer derivation. The
umbrella-benefit claim is EXPLORATORY, contingent on the underlying
components being implemented as specified in their respective docs.
LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`;
substantive direction is the user's.
