# Drift — User-Facing Simplification (biCoin = tokens; minimize compliance surface)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform strategic-presentation spec.
> Names the user-facing simplification strategy: biCoin
> presented as platform tokens / credits at the user
> layer, with the underlying crypto-asset architecture
> kept as implementation detail for users who need it
> (Pro tier cashout, market trading). The framework's
> name **biCoin** is retained as the unit name (this is
> NOT a rebrand to "tokens"); the conceptual presentation
> is "biCoin = tokens = credits = same thing on surface".
> This minimizes regulatory complexity (looks like
> platform credits to regulators in Phase 0), simplifies
> user onboarding (no crypto education required), and
> preserves the crypto features for advanced users who
> opt-in. Two subscription payment paths reinforce the
> incentive structure: paying via card gives smaller
> biCoin allocation; paying via biCoin first (with 10%
> bonus on purchase + 10% discount on subscription) gives
> larger biCoin allocation. Composes with
> `docs/DRIFT_MICRO_ECONOMY.md` (the underlying economy),
> `docs/DRIFT_BICOIN_MARKET_LISTING.md` (the crypto-asset
> architecture), `docs/DRIFT_ACHIEVEMENTS_AND_REWARDS.md`
> (onboarding language), `docs/BICOIN_BIDRIFT_FINANCE.md`
> (per-jurisdiction handling),
> `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` (the 10% biCoin
> discount applies broadly including subscriptions),
> `docs/BI_REGULATORY_NATIVE.md` (compliance positioning),
> `docs/DRIFT_BRAND_VOICE.md` (consistent user-facing
> language).
> **License:** MIT.

---

## §1. The structural insight

biCoin operates simultaneously at two presentation layers:

| Layer | What users see | What it actually is |
|---|---|---|
| User-facing | "biCoin" / "tokens" / "credits" (interchangeable) | Platform-issued utility token |
| Underlying | Same biCoin, but with crypto-asset properties | ERC-20 on L2; chain-anchored; market-listable; cashout-able |

The presentation is unified: **biCoin** is the name used
throughout; users see balances, transactions, gifts in
biCoin / biCent terms. The crypto-asset nature is
implementation detail that surfaces only when relevant
(advanced features, cashout, market trading).

This is the **biCoin = tokens** principle: users don't
need to learn "what is cryptocurrency" to use Drift.
biCoin is their platform token. That it happens to be
on a blockchain underneath is technical context most
users never need.

---

## §2. Why the simplification matters

### §2.1 Regulatory complexity reduction

Phase 0 (pre-public-launch; per `DRIFT_BICOIN_MARKET_LISTING.md`
§6.1):

- biCoin used internally as platform discount / interaction medium
- No fiat conversion happening
- No external market trading
- Regulatory profile: minimal — equivalent to platform with internal credits
- Compliance burden: comparable to Steam Wallet, V-Bucks, Patreon balances (not regulated as money)

If biCoin were positioned as "cryptocurrency from day one":
- Regulators look at it differently (potentially as security or commodity)
- KYC requirements may apply earlier
- Marketing language may trigger securities-investment concerns
- Per-jurisdiction crypto-asset rules engage sooner

By positioning as "platform tokens":
- Looks like normal platform credits (regulatory-familiar pattern)
- Crypto-asset rules engage only at market-listing (Phase 1+)
- Compliance burden grows gradually with phase progression

### §2.2 User onboarding simplification

Mainstream users have varying comfort with cryptocurrency:
- Many users find crypto confusing or off-putting
- "Blockchain", "tokens", "smart contracts" can feel alienating
- The mainstream user just wants the service to work

By presenting biCoin as platform tokens:
- New users see familiar pattern (balance, transactions, top-up)
- No crypto education required at onboarding
- Service value is immediately obvious
- Advanced crypto features are discoverable later, not enforced upfront

This mirrors how:
- **Apple Pay** uses tokenisation under the hood; users just see "Apple Pay"
- **Stripe** complex payment processing; merchants see "payments"
- **PayPal** complex international fund transfers; users see "send/receive"
- **Steam Wallet** internal currency; users see "credits"

The framework follows this pattern: **simple surface,
robust underneath**.

### §2.3 Compliance positioning

For regulator engagement (per `BI_REGULATORY_NATIVE.md`):

The framework can describe biCoin honestly to regulators:
- "Utility token used for platform services"
- "Optional crypto-asset features for advanced users (Pro tier)"
- "Phase 0 minimal regulatory profile; Phase 1+ per-jurisdiction crypto-asset registration"

While simultaneously to users:
- "biCoin is your platform currency"
- "Earn through achievements; spend on services; gift to friends"
- "Premium features include cashout to your favourite exchange"

Both descriptions are accurate. Different audiences, same
underlying architecture, appropriate framing for each.

---

## §3. The terminology convention

### §3.1 Default user-facing language

In Drift's UI, marketing materials, blog posts, social
media:
- **biCoin**: the standard term (the name)
- **biCent**: the sub-unit (100 biCent = 1 biCoin)
- **Tokens / credits**: interchangeable with biCoin (especially in casual context)
- **Balance**: the user's biCoin holdings
- **Transactions**: biCoin transfers

What is NOT used in default user-facing language:
- "Cryptocurrency" (only used when discussing advanced features)
- "Blockchain" (technical context only)
- "Smart contract" (technical context only)
- "Crypto-asset" (regulatory context only)
- "ERC-20" (developer / advanced context only)

### §3.2 When crypto terminology surfaces

The crypto-asset nature is surfaced explicitly in:

1. **Pro tier signup**: "Pro tier includes cashout to your favourite exchange" (mentions exchange = signals crypto context)
2. **Cashout flow**: explicit walkthrough of transferring to exchange wallet (full crypto context)
3. **Advanced settings**: optional crypto features for power users (multi-sig, hardware wallet integration, etc.)
4. **Developer documentation**: full technical detail (ERC-20, smart contract addresses, etc.)
5. **Regulatory communications**: full compliance language
6. **Investor / partner materials**: full technical positioning

For 90-95% of users, none of this surfaces. They just see
"biCoin" as their platform currency.

### §3.3 The opt-in advanced features

Advanced features are discoverable but not pushed:

| Feature | Default surface | Discoverable via |
|---|---|---|
| Basic biCoin usage (gifts, services) | Always visible | Standard UX |
| Achievement biCoin earning | Always visible | Standard UX |
| Pack purchases | Always visible | Standard UX |
| biCoin transfers between users | Always visible | Standard UX |
| Subscription via biCoin | Visible in subscription page | Subscription UX |
| **Cashout to external exchange** | Hidden by default | Pro tier signup OR Advanced settings |
| Market price tracking | Hidden by default | Optional widget |
| Smart contract addresses | Hidden by default | Developer settings |
| Multi-sig wallet | Hidden by default | Advanced security settings |
| Cross-chain bridges | Hidden by default | Developer / partner settings |

Users naturally encounter crypto features when they need
them. They never see complexity they don't need.

---

## §4. The two subscription payment paths

Subscriptions can be paid two ways, with different biCoin
implications:

### §4.1 Path A — Pay via card (cash)

- User pays £5/month via card directly
- No biCoin bonus on subscription payment
- Receives standard subscription biCoin allocation (e.g., 50 biCoin for Standard tier)
- Subscription unlock active

### §4.2 Path B — Pay via biCoin (cheaper)

Two combined discounts:
1. **10% bonus on biCoin purchase**: User buys £5 worth of biCoin → receives 55 biCoin (10% bonus per `DRIFT_MICRO_ECONOMY.md` §3)
2. **10% discount on subscription**: Subscription costs 45 biCoin when paid in biCoin (instead of 50 biCoin face-value)

Net effect:
- User pays £5 cash
- Receives 55 biCoin (from purchase)
- Spends 45 biCoin on subscription
- Has 10 biCoin left over
- AND receives standard subscription biCoin allocation
- Subscription unlock active

So Path B:
- Same £5 cash outlay
- 10 biCoin more in user's account
- Subscription unlocked just like Path A
- Better outcome for the user

### §4.3 Why this incentivises biCoin engagement

Path B encourages users to:
- Engage with biCoin as currency (not just receive)
- Buy biCoin in advance (creates working balance)
- Use biCoin for ongoing actions (uses up the extra biCoin)
- The flywheel: more engagement → more biCoin received from achievements → more discount opportunities

This creates positive feedback for the verb-not-noun
pattern (per `DRIFT_ACHIEVEMENTS_AND_REWARDS.md` §3 — biCoin
as verb not noun).

### §4.4 The math by tier

| Tier | Path A (card) cost | Path B (biCoin) cost | Path B advantage |
|---|---|---|---|
| Standard (£5/mo) | £5/month | £4.50/month equivalent | £0.50 saved or extra biCoin |
| Premium (£15/mo) | £15/month | £13.50/month equivalent | £1.50 saved or extra biCoin |
| Pro (£50/mo) | £50/month | £45/month equivalent | £5 saved or extra biCoin |

Annual savings:
- Standard: £6/year via Path B
- Premium: £18/year via Path B
- Pro: £60/year via Path B

These are meaningful incentives without being so large that
they distort behavior.

### §4.5 The cash payment "loss"

Path A users don't "lose" — they get the standard
subscription which is good value at £5/month. They just
don't get the additional biCoin engagement bonus.

This is consistent with how:
- Steam: users can buy games via card or via Steam Wallet (slight benefits to Steam Wallet)
- Apple Pay: users can pay direct via card or via Apple Pay (slight benefits to Apple Pay)
- Most platforms: in-app purchase discounts for using platform currency

Path A is the default for new users (familiar payment).
Path B is the discovered savings for engaged users
(rewards engagement).

---

## §5. The biCoin allocation per tier

Subscription tiers receive biCoin allocation as part of
the subscription benefit:

| Tier | Cash cost | biCoin allocation per month | Effective rate |
|---|---|---|---|
| Free | £0 | 0 baseline (earn via achievements: ~10-50 biCoin/month typical) | n/a |
| Standard | £5 | Path A: 50 biCoin (= £5 face value) | Match |
| Standard | £5 | Path B: 60 biCoin (50 base + 10 from 10% bonus less subscription discount) | +20% biCoin |
| Premium | £15 | Path A: 150 biCoin | Match |
| Premium | £15 | Path B: 180 biCoin | +20% biCoin |
| Pro | £50 | Path A: 500 biCoin | Match |
| Pro | £50 | Path B: 600 biCoin | +20% biCoin |

Notes:
- "Path A" = pay via card; standard allocation
- "Path B" = buy biCoin first, pay subscription in biCoin; bonus allocation
- biCoin face value: £0.10/coin (per `DRIFT_BICOIN_MARKET_LISTING.md` §5)
- 10% biCoin purchase bonus (per `DRIFT_MICRO_ECONOMY.md`)
- 10% biCoin subscription discount (per `DRIFT_BOUNDED_TOKEN_ECONOMY.md`)

This corrects earlier inconsistencies in the per-tier
allocation across docs. Updated values are:
- Standard: 50 biCoin/month (not 500 — that was incorrect math)
- Premium: 150 biCoin/month
- Pro: 500 biCoin/month

The previous larger numbers (500/2000/10000 biCoin in
`DRIFT_MICRO_ECONOMY.md`) were inconsistent with biCoin
face value of £0.10/coin. The smaller numbers reflect
actual face-value-equivalent allocation. (`DRIFT_MICRO_ECONOMY.md`
needs minor update to reflect this; flagged for editing.)

---

## §6. Composition with other docs

| Doc | How this composes |
|---|---|
| `DRIFT_MICRO_ECONOMY.md` | The underlying economy; needs update to per-tier allocation numbers |
| `DRIFT_BICOIN_MARKET_LISTING.md` | The crypto-asset architecture; user-facing simplification keeps it hidden by default |
| `DRIFT_ACHIEVEMENTS_AND_REWARDS.md` | Onboarding language uses "biCoin" / "tokens" consistently |
| `BICOIN_BIDRIFT_FINANCE.md` | Per-jurisdiction handling respects user-facing simplification |
| `DRIFT_BOUNDED_TOKEN_ECONOMY.md` | The 10% biCoin discount applies to subscriptions (Path B) |
| `BI_REGULATORY_NATIVE.md` | Compliance positioning leverages the simplification |
| `DRIFT_BRAND_VOICE.md` | Voice convention: biCoin / tokens / credits interchangeable |
| `DRIFT_DIALECT_PACKS.md` | Voice / pack contributors earn biCoin (presented as their platform currency) |
| `DRIFT_ARTIST_MARKETPLACE.md` | Artists earn biCoin royalties (their platform currency) |
| Any user-facing comm | Defaults to "biCoin" terminology; crypto language only when relevant |

---

## §7. Risks and mitigations

### Risk: regulatory ambiguity about platform tokens vs crypto

Some jurisdictions may probe whether biCoin should be
classified as crypto even in Phase 0.

**Mitigations:**
- Per-jurisdiction legal review (Justin Case) confirms classification per region
- The framework's regulatory-native architecture handles per-jurisdiction variance
- The simplification is the user-presentation choice, not a denial of the underlying technology
- If a jurisdiction requires crypto-classification from day one, the framework adapts (per-jurisdiction)

### Risk: users confused when discovering crypto features

Pro tier user discovers cashout option and finds it unfamiliar.

**Mitigations:**
- Cashout flow includes clear walkthrough (per `DRIFT_BICOIN_MARKET_LISTING.md` §8.5)
- User must opt-in explicitly to crypto features
- Support resources available
- No user is forced into crypto context

### Risk: critics argue the simplification is "hiding the truth"

Crypto-skeptical critics may argue Drift is concealing the
cryptocurrency nature.

**Mitigations:**
- Transparency: the underlying technology is publicly documented
- Honest communication: when crypto context is relevant, it's surfaced
- Regulator communication: full disclosure to regulators
- User-facing language is *simpler*, not *deceptive*
- Similar to Apple Pay, Stripe, Steam — these are not "concealing" complexity, just simplifying presentation

### Risk: marketing inconsistency

Different communications use different terminology, confusing users.

**Mitigations:**
- This doc as canonical reference for terminology
- `DRIFT_BRAND_VOICE.md` updated to reflect convention
- Marketing materials reviewed for consistency
- User-facing UI standardised on biCoin / tokens / credits

---

## §8. What this is NOT

- **Not a rebrand.** biCoin remains the name. The simplification is conceptual presentation, not name change.
- **Not concealment of the underlying technology.** The crypto-asset architecture is publicly documented; users can discover it; regulators are fully informed.
- **Not a denial of the crypto features.** Pro tier cashout, market trading, exchange integration are all real features available to advanced users.
- **Not a regulatory evasion.** The framework complies with applicable per-jurisdiction crypto-asset law (per `BI_REGULATORY_NATIVE.md`). The simplification is presentation, not avoidance.
- **Not finalised UI guidance.** Specific UI copy will be refined; this doc names the principle, not the final text.
- **Not exclusion of crypto-native users.** Crypto-native users have full access to advanced features; they're just not pushed at default users.

---

## §9. Why filed now

The user-facing simplification principle is foundational
for:

- **Marketing communications** can use consistent language
- **UI design** can default to user-friendly framing
- **Investor / partner outreach** can reference the principle
- **Regulator engagement** has clear architectural / presentation distinction
- **Per-jurisdiction launch** can apply the principle uniformly
- **User onboarding** reduces complexity friction

User's observation consolidated:
- *"I do not want huge compliance hurdles"* → user-facing simplification reduces regulatory triggers
- *"tokens biCoin same thing at first on the surface"* → conceptual unification at user layer
- *"I am still calling them biCoin on platform"* → name retained; presentation simplified
- *"your account is awarded biCoin per subscription tier for usage on the platform"* → subscription biCoin allocation
- *"you just choose to get less and pay more"* → two payment paths with different outcomes
- *"even monthly subs get the 10% if you subscribe to buy biCoin and then use that to pay your subscription"* → 10% discount on subscriptions when paid in biCoin

All operationalised. The chain records this decision;
downstream UI / marketing / regulator-facing materials
reference this canonical principle.

---

**End of doc.**
