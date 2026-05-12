# Drift — Micro-Economy (denominations + like-as-gift + collectible packs + competitions)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names the
> complete micro-economy: two-tier biCoin denominations
> (1 biCoin = 100 biCent) resolving sub-cent granularity;
> pricing anchors (~£1/month service cost, £5 standard
> tier producing 5x markup); like-as-gift mechanism
> (1-biCent transfers replace passive likes); peer-gifting
> at variable amounts (1 / 10 / 100 / 1000 biCent);
> purchasable collectible gift emoji packs (users burn
> free tokens to buy permanent collectible packs); the
> Tax Collector achievement + collector pattern; friend
> referral incentives ("mum join Drift, you both get N
> coins"); competitions (free month lottery, top post of
> the day, themed weeks); top-post quality determined by
> multi-dimensional checks (real biCent gifts +
> citations + community validation + three-gate
> verification + cross-substrate review), NOT by
> attention-engineering metrics. Composes with
> `docs/BICOIN_BIDRIFT_FINANCE.md` (per-jurisdiction
> handling + transaction fees: 1% Drift + 0.5% biCoin
> bridge + 10% biCoin discount),
> `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` (the bounded
> token economy this implements),
> `docs/DRIFT_ACHIEVEMENTS_AND_REWARDS.md` (the verb-not-
> noun activation),
> `docs/DRIFT_CHAIN_WRAPPER.md` (transactions recorded as
> wrapper events),
> `docs/DRIFT_DIALECT_PACKS.md` (pack contributors earn
> via this economy),
> `docs/BI_TOKEN_COST_ECONOMICS.md` (revenue-flow
> economics this supports).
> **License:** MIT.

---

## §1. The denomination structure

biCoin operates with two denominations across orders of
magnitude:

- **1 biCoin** = 100 biCent (human-readable unit)
- **1 biCent** = 0.01 biCoin (micro-transaction sub-unit)

GBP / USD-equivalent anchors:

- **1 biCoin** ≈ £0.10 GBP ≈ $0.10 USD
- **1 biCent** ≈ £0.001 GBP ≈ $0.001 USD (one tenth of a UK/US cent)

The 100:1 ratio is chosen for:
- **Human readability**: everyone understands "100 cents = 1 pound" / "100 cents = 1 dollar" analog
- **Sufficient granularity**: likes can be 1 biCent without being too expensive
- **Round numbers**: 1 biCoin = 100 biCent is easy to reason about
- **Simplicity**: deeper sub-units (biMite, biSpark, biSat) deferred until volume demands

The biCent name is accessible — everyone knows what a
cent is. The "bi" prefix distinguishes from national
cents (USD cents, EUR cents, etc.).

Per `BICOIN_BIDRIFT_FINANCE.md`, biCoin is denominated
per-jurisdiction; users see prices in local currency;
backend handles conversion via biCoin bridge (0.5% fee).

---

## §2. Pricing anchors

### §2.1 Service cost estimate

Per active user infrastructure cost: **~£1/month**
(placeholder until production deployment provides
empirical data per `BI_TOKEN_COST_ECONOMICS.md`).

Includes:
- Claude API calls (current hybrid) or pure-BI inference (once 659M production model deploys)
- Chain storage + cryptographic anchoring
- Wrapper events (audit trail)
- Three-gate verification (symbolic + hedge + aggression)
- Cross-substrate verification calls
- Bandwidth, support, operations amortised

### §2.2 Subscription tier pricing

| Tier | Monthly cost | Service cost | Gross margin | biCoin allocation (Path A: card) | biCoin allocation (Path B: biCoin) |
|---|---|---|---|---|---|
| Free | £0 | ~£1 | -£1 (cross-subsidised) | 0 baseline; ~50 biCoin via achievements (first week) | n/a |
| Standard | £5 | ~£1 | £4 (80% margin) | 50 biCoin/month | 60 biCoin/month (+20% biCoin via 10% purchase bonus + 10% subscription discount) |
| Premium | £15 | ~£1.50 | £13.50 (90% margin) | 150 biCoin/month | 180 biCoin/month |
| Pro | £50 | ~£2.50 | £47.50 (95% margin) | 500 biCoin/month + cashout privileges | 600 biCoin/month + cashout privileges |

Two payment paths per `DRIFT_USER_FACING_SIMPLIFICATION.md` §4:
- **Path A**: pay subscription directly via card; receive standard biCoin allocation
- **Path B**: buy biCoin first (10% bonus), pay subscription in biCoin (10% discount); receive +20% biCoin allocation

Path B incentivises biCoin engagement (the verb-not-noun pattern per `DRIFT_ACHIEVEMENTS_AND_REWARDS.md` §3).

The Standard tier at £5 against £1 cost gives 5x markup
(80% gross margin) — healthy SaaS economics.

Cross-subsidy of free tier (~£1/month per free user) is
sustainable because:
- Free users contribute to network effects + dialect packs + chain audit + community
- Paid tier revenue (Standard 80% margin, Premium 90%, Pro 95%) covers free-tier cost many times over
- Compliance models (per `BI_COMPLIANCE_MODELS.md`) generate high-margin enterprise revenue

### §2.3 Per-jurisdiction pricing

| Region | Anchor (current) | Notes |
|---|---|---|
| UK | £5 Standard / £15 Premium / £50 Pro | Reference anchor |
| US | $5 / $15 / $50 | Approximate equivalent |
| EU | €5 / €15 / €50 | Approximate equivalent |
| Other | Local currency | Per-sovereign-colony calibration |

Per-jurisdiction calibration accounts for purchasing-
power parity and local market norms.

---

## §3. Action pricing

Per-action costs in biCent:

| Action | Cost | GBP equivalent |
|---|---|---|
| Like (1-biCent gift) | 1 biCent | £0.001 |
| Read a public post | 0 biCent | Free |
| Read a paywalled post | 5-20 biCent (author-set) | £0.005-£0.02 |
| Post a basic message | 5 biCent | £0.005 |
| Post a substantive post (passes three gates) | 10 biCent | £0.01 (with discipline bonus) |
| Post with citation (Source Sleuth) | 10 biCent base + earn 5 biCent reward | Net 5 biCent earned |
| Reply to a post | 3 biCent | £0.003 |
| Edit / retract own post | 5 biCent | £0.005 |
| Retract + correct flow | 5 biCent + earn 15 biCent reward | Net 10 biCent earned |
| TTS generation (per minute) | 50 biCent | £0.05 |
| Send a friend message | 2 biCent | £0.002 |
| Send a private group message | 5 biCent per recipient | Per-recipient |
| Override warning on flagged content | 10-100 biCent (cost-graduated) | £0.01-£0.10 |
| Dialect pack lexicon submission | Free | (Earn 20+ biCoin if accepted) |
| Voice sample submission | Free | (Earn ongoing royalty) |
| Buy a basic gift pack | 100-500 biCent | £0.10-£0.50 |
| Buy a premium / limited-edition gift pack | 1,000-5,000 biCent | £1-£5 |

Cost-graduated structure (per `DRIFT_BOUNDED_TOKEN_ECONOMY.md`):
- Flagged content costs more
- Clean discipline-passing content costs less or is rewarded
- Bounded-discipline + cost-graduated moderation handle bad-actor incentives

### §3.1 Typical usage cost breakdown

**Standard tier user (20 actions/day average):**

| Action type | Daily count | Per-action cost | Daily cost (biCent) |
|---|---|---|---|
| Likes given | 10 | 1 biCent | 10 |
| Basic posts | 3 | 5 biCent | 15 |
| Substantive posts | 1 | 10 biCent | 10 |
| Replies | 5 | 3 biCent | 15 |
| Friend messages | 1 | 2 biCent | 2 |
| Total | 20 | ~3 biCent avg | **52 biCent/day** |

Monthly: 52 × 30 = **1,560 biCent / month** (1.56% of
50,000 biCent allocation).

The Standard tier subscriber burns ~3% of their
allocation on typical usage. The remaining 97% can be
used for:
- Larger gifts to favourite posts
- Gift pack purchases (collectibles)
- TTS for dialect packs
- Premium content access
- Hold for future use / cashout via Pro friend

---

## §4. Free tier sustainability

How free users sustain themselves on earned biCoin:

### §4.1 First-week earning curve

| Day | Achievement | biCoin earned (running total) |
|---|---|---|
| 0 | Welcome | 10 biCoin (1,000 biCent) |
| 1 | First Post | +5 biCoin = 15 biCoin (1,500 biCent) |
| 2 | First Friend Invite | +5 biCoin = 20 biCoin (2,000 biCent) |
| 3 | Discipline Aware | +10 biCoin = 30 biCoin (3,000 biCent) |
| 5 | Source Sleuth Tier 1 | +10 biCoin = 40 biCoin (4,000 biCent) |
| 7 | First Week | +5 biCoin = 45 biCoin (4,500 biCent) |

After week 1: **4,500 biCent ≈ 900 typical actions** at
5 biCent/action average.

### §4.2 Ongoing earning paths

- Retract + correct flow: net 10 biCent earned per use
- Substantive post (three gates clean): net 5 biCent per post
- Citation chains (Source Sleuth tiers): periodic biCoin
- Dialect pack contribution: variable biCoin + ongoing royalty
- Friend referrals: 50 biCoin per successful invitee
- Top post of day (community vote): variable biCoin
- Voting in pack votes: small biCent per vote
- Receiving gifts from other users: biCent earned per gift

A moderately active free user sustains themselves
indefinitely. Heavy users may want to subscribe;
truly passive users may slowly draw down.

### §4.3 No biCoin = no posting?

Free users who run out of biCoin have options:
- Wait for achievement biCoin (achievements not depleted)
- Earn through engagement (substantive posts pay)
- Receive gifts from other users
- Subscribe to Standard tier
- Buy biCoin directly (any tier can purchase)

The platform never strands a user. Bounded-discipline
posts earn biCoin; engaged users always have a path.

---

## §5. Like-as-gift mechanism

The "like" button literally is a 1-biCent transfer:

| Gift size | Meaning | Cost (GBP) |
|---|---|---|
| 1 biCent | "I see this" / regular like | £0.001 |
| 10 biCent | "I value this" | £0.01 |
| 100 biCent (1 biCoin) | "This is important" | £0.10 |
| 1,000 biCent (10 biCoin) | "This is exceptional" | £1.00 |
| 10,000 biCent (100 biCoin) | "This is profound" | £10.00 |

### §5.1 Why this is structurally better than mainstream likes

| Property | Mainstream "like" | Drift biCent gift |
|---|---|---|
| Information content | Binary signal | Variable signal (1 to 10,000 biCent) |
| Cost to sender | Zero | Real (small but real) |
| Bot / fake engagement | Easy to fabricate | Disincentivised (costs biCent) |
| Quality content earns | Reputation only | Actual biCent (real value) |
| Platform gets | Engagement data | 1% transaction fee + the engagement |
| Recipient gets | Notification | biCent transferred to their balance |

The like IS a micro-economic transaction. Recipients get
real, exchangeable value. The signal carries information
because it costs something.

### §5.2 UI for variable gift sizes

- Default tap: 1 biCent (single like)
- Long press: gift selector with options (10, 100, 1000)
- Custom amount: type-in (any value up to user's balance)
- One-tap defaults customisable per user

Sensitive defaults prevent accidental large gifts (e.g.,
must confirm gifts >100 biCent).

### §5.3 Wrapper event for each gift

```
WrapperEvent {
  event_type: "biCent_gift"
  payload: {
    sender_sha: <pseudonymous>,
    recipient_sha: <pseudonymous>,
    amount_biCent: <amount>,
    target_post_sha: <SHA of post being gifted>,
    gift_emoji: <optional emoji from collectible pack>,
    timestamp: <UTC>
  }
}
```

Wrapper records the gift; chain anchors it; recipient's
balance updates; sender's balance decreases (minus
platform 1% transaction fee).

---

## §6. Purchasable collectible gift packs

Users can purchase virtual gift packs containing
themed emoji collections:

### §6.1 The structural mechanic

- User buys "Spring Pack" for 100-500 biCent
- Pack contains N unique emoji designs (typically 10-25)
- User permanently OWNS the pack (collectible asset)
- User can use pack emojis to send gifts to other users
- Sending a gift with a pack emoji: standard biCent transfer + visual gift emoji from owned pack

### §6.2 Economic structure

**Platform cost per pack:**
- Artist commission for emoji designs (one-time): ~£100-£500 per pack
- Storage / delivery: ~£0 (negligible per-pack)
- Chain anchoring: ~£0 (negligible)

**Platform revenue per pack sale:**
- 100-500 biCent per user × N users buying
- Example: pack at 200 biCent (£0.20) × 10,000 users = £2,000 revenue
- Profit margin: ~99% after amortising the £100-£500 artist commission across N sales

**User cost:**
- One-time pack purchase: 100-5,000 biCent (£0.10-£5)
- Per-gift-send: standard biCent gift (1 biCent minimum)
- Owns pack permanently (collectible)

This is structurally elegant because:
- Users burn free achievement biCent on packs (activates the economy)
- Platform recovers issuance value through pack sales
- Users get permanent collectibles (real value)
- Artists get commissions (real income for designers)
- Engagement compounds (gift packs become a thing to collect)

### §6.3 Pack categories

**Seasonal packs (limited-time):**
- Spring (flowers, growth)
- Summer (sun, beach)
- Autumn (leaves, harvest)
- Winter (snow, holidays)
- New Year (fireworks, celebration)

**Regional / cultural packs (per dialect colony):**
- Yorkshire Pack (Yorkshire-themed emojis)
- Welsh Pack (dragons, leeks, daffodils)
- Scottish Pack (thistles, bagpipes, tartan)
- Cornwall Pack (pasties, surfboards, cliffs)
- Quebec Pack (maple leaves, fleur-de-lys)
- Catalan Pack (sardanes, La Senyera)
- (more per region; per `DRIFT_DIALECT_PACKS.md`)

**Holiday packs:**
- St David's Day (Welsh)
- Burns Night (Scottish)
- Diwali, Eid, Hanukkah, Christmas
- Lunar New Year (per culture variant)
- Pride
- Independence Day (per nation)

**Themed packs:**
- Achievement Celebration Pack (party emojis)
- Solidarity Pack (raised fists, hearts, unity)
- Knowledge Pack (books, lightbulbs, magnifying glasses)
- Bridge Builder Pack (handshakes, bridges, connection)
- Cultural Heritage Pack (monuments, traditional clothing)

**Limited-edition / event packs:**
- Drift Launch Pack (only for first 10,000 users)
- Anniversary Packs (annual; collectible)
- Special-event Packs (Drift-sponsored events, sovereign sponsor events)
- Cross-substrate Verification Pack (for cross-substrate verifiers)

### §6.4 Pack ownership and use

- **Permanent ownership**: once bought, the pack is yours forever (recorded on chain)
- **Pack collection page**: user profile shows owned packs (badge-like)
- **Pack sending**: when sending a gift with a pack emoji, the pack emoji appears with the gift; pack ownership is referenced
- **No usage limit**: send as many gifts using the pack as you have biCent
- **Pack transfer**: packs can be gifted to other users (with biCent fee equal to original pack price)
- **Pack rarity**: limited-edition packs become collectibles; secondary-market activity within Drift

### §6.5 Why this drives biCoin velocity

The pack-purchase mechanic specifically targets the
verb-not-noun problem (per `DRIFT_ACHIEVEMENTS_AND_REWARDS.md` §3):

- Users earn free biCent through achievements
- Free biCent feels like "spending the platform's money"
- Pack purchases burn free biCent for permanent collectibles
- The economy activates from day one
- Velocity of biCoin increases dramatically
- The platform recovers issuance value

A free user with 4,500 biCent (from first week
achievements) might burn 1,000-2,000 of it on initial
pack purchases (Welcome Pack, Spring Pack, Discipline
Pack). This activates the economy AND gives the user
permanent assets.

---

## §7. Collector achievements (Tax Collector etc.)

Pack collection generates new achievement categories:

### §7.1 The Tax Collector achievement

**Criteria**: Spent a total of N biCent on gift pack
purchases (cumulative)

**Tiers:**
- Tax Collector Bronze: 5,000 biCent total spent on packs
- Tax Collector Silver: 50,000 biCent (£50 worth) total
- Tax Collector Gold: 500,000 biCent (£500 worth) total
- Tax Collector Diamond: 5,000,000 biCent (£5,000 worth) total

**Why the playful name**: Drift takes a small "tax" (the
biCent spent on packs) and the user *collects* it back
as ownership of packs. Self-aware humour about platform
economics + Robin-Hood-like framing (the user "collects
the tax" through pack ownership).

**Reward**: each tier earns:
- Bronze: 100 biCoin (free) + Tax Collector Bronze badge
- Silver: 500 biCoin + Tax Collector Silver badge + early
  access to limited-edition packs
- Gold: 2,000 biCoin + Tax Collector Gold badge + free
  one-of-a-kind "Tax Collector Pack" only available to
  Gold tier
- Diamond: 10,000 biCoin + Tax Collector Diamond badge +
  community recognition + invited to platform feature
  roadmap discussions

### §7.2 Other collector achievements

**Curator**: Own all packs from at least 3 different
categories
**Pack Master**: Own 50+ unique packs
**Connoisseur**: Own all limited-edition packs from a
specific season
**Completionist**: Own all packs from a specific
category (e.g., all seasonal, all cultural)
**Generous Gifter**: Sent N gifts using collectible
pack emojis
**Cultural Patron**: Own packs from all 5+ cultural
regions
**Pioneer**: Own a Drift Launch Pack (only achievable in
first 10,000 users)
**Heritage Keeper**: Own packs from all sovereign
colonies represented on Drift
**Diaspora Connector**: Own packs from regions
representing your friend network's regions

### §7.3 Collector achievement economics

Collector achievements drive the pack-purchase cycle:
- Users buy packs to progress achievements
- Achievements earn biCoin (which can be used to buy more packs)
- Pack ownership becomes social signal (visible on profile)
- Progression creates ongoing engagement

The cycle is positive-sum:
- Users get badges + biCoin + permanent collectibles
- Artists get commissions + ongoing royalties
- Platform gets revenue + engagement + biCoin velocity
- Community gets visible cultural representation

---

## §8. Peer gifting beyond likes

Beyond the like-as-gift mechanism, users can send
larger biCoin transfers as peer gifts:

### §8.1 Use cases

- **Tipping for substantive content**: 100-1,000 biCent gift
- **Birthday / celebration gifts**: 500-5,000 biCent
- **Crowdfunding for community projects**: pooled biCoin
- **Patron support**: monthly recurring gifts to favourite creators
- **Restitution flows**: per `DRIFT_EVIDENCE_AND_RESTITUTION.md`, restitution can be paid in biCoin
- **Family transfers**: parent-to-child biCoin allowance
- **Cross-jurisdiction remittance**: send biCoin internationally with 0.5% bridge fee (cheaper than most remittance services)

### §8.2 Patron model (recurring gifts)

Power users can set up recurring biCoin gifts to
favourite creators:

- Configure: "Send 100 biCent/week to @user_creator"
- Automatically executed each cycle
- User can cancel anytime
- Creator sees patronage on their profile
- Sustainable income for content creators

This is similar to Patreon but:
- Built into the platform (no separate signup)
- Lower fees (1% Drift fee vs Patreon's 5-12%)
- Variable amounts (any biCent denomination)
- Per-jurisdiction tax handling automatic

---

## §9. Friend referral incentives

"Mum, join Drift, you both get N coins":

### §9.1 Standard referral

- **Inviter**: 50 biCoin when invitee successfully onboards (completes first week)
- **Invitee**: 50 biCoin in addition to 10-biCoin welcome
- **30-day-active bonus**: extra 100 biCoin to both

### §9.2 Family-verified referral (premium)

- **Family-verified identity**: parent-child, sibling, spouse handshake
- **Extra 100 biCoin bonus to both** (in addition to standard referral)
- **Family pack**: collectible pack available only to verified families
- **Multi-generational badge**: visible on profile

### §9.3 Bulk / community referral

- **Community organiser bonus**: refer 10+ people who onboard within 30 days → 1,000 biCoin
- **Subscription-tier referrals**: refer a Pro subscriber → 500 biCoin
- **Dialect pack community referrals**: refer 5+ people who become pack contributors → 500 biCoin

### §9.4 Anti-gaming safeguards

- Referrer's biCoin only awarded when invitee passes onboarding (not on signup alone)
- Pattern detection catches mass-referral attempts (sock-puppet detection)
- Per-jurisdiction handling (some jurisdictions restrict referral incentives)
- 30-day cooldown for re-referring same email/phone

---

## §10. Competitions and time-bounded events

### §10.1 Free month lottery

- All active subscribers entered automatically each week
- Random selection (transparent, chain-anchored)
- Winner gets next month free
- Wrapper records the lottery event + winner SHA (pseudonymous)
- Verifiable on the chain

### §10.2 Top post of the day

- Daily contest for posts with highest multi-dimensional
  quality score (§11 below)
- Winner: 100-1,000 biCoin (based on contest size)
- Top 10: 50 biCoin each
- Top 100: 10 biCoin each
- Special edition badge

### §10.3 Themed weeks

- **Citation Week**: extra bonus for Source Sleuth tier progression
- **Bridge Building Week**: extra bonus for Bridge Builder achievements
- **Cultural Preservation Week**: extra bonus for dialect pack contributions
- **Discipline Week**: extra bonus for retract-and-correct flows + bounded-discipline-clean posts
- **Heritage Week**: special edition packs released; community-validated content highlighted

### §10.4 Vote awards

- Voters in dialect-pack canonical votes: 1-5 biCoin per vote
- Voters in community-moderation reviews: 5-10 biCoin per substantive participation
- Wrapper records voting patterns; bonus for consistent participation

### §10.5 Anniversary events

- **Drift launch anniversary**: special edition pack + extra biCoin for active users
- **User signup anniversary**: 10-100 biCoin per year of membership
- **First-year-active special**: unique badge + 100 biCoin

### §10.6 Sovereign-sponsored events

- Welsh government sponsoring St David's Day pack release
- Scottish government sponsoring Burns Night pack
- Catalonia sponsoring Sant Jordi pack
- Quebec sponsoring Saint-Jean-Baptiste pack
- Indigenous nation sponsored events for cultural preservation

Sovereign-sponsored events have:
- Pack design co-created with sovereign cultural body
- Sovereign revenue share (portion of pack sales goes to sovereign-designated cultural fund)
- Sovereign verification of cultural authenticity
- Per `BI_SOVEREIGN_COLONIES.md` per-jurisdiction handling

---

## §11. Top-post quality (multi-dimensional, anti-attention-economy)

Top posts decided by genuine engagement, not algorithmic
gaming:

### §11.1 Multi-dimensional scoring

| Dimension | Weight | What it measures |
|---|---|---|
| biCent gifts received | High | Real economic signal (users paid to engage) |
| Citation count | High | Downstream impact (other posts cite this) |
| Marked-helpful replies | High | Community validation |
| Three-gate pass (symbolic + hedge + aggression) | Required | Quality floor |
| Cross-substrate verification | Bonus | Independent confirmation (where applicable) |
| Time-weighted engagement | Low | Slight bonus for sustained discussion |
| Diversity of engagers | Medium | Bridge-building signal (engaged across communities) |
| Discipline alignment | Medium | Honest content vs marketing-engineered |

### §11.2 What top posts are NOT decided by

- Algorithmic time-on-page (attention engineering)
- Share count alone (could be sock-puppet)
- Raw view count (passive consumption)
- Engagement-bait phrasing
- Outrage-driven engagement
- Click-baity titles

### §11.3 Why this matters

Mainstream platforms optimise for engagement (time on
page, click-through rate, ad impressions). Drift
optimises for substance (real biCent gifts, citations,
community validation, discipline-clean content).

This is the framework's **anti-attention-economy
stance** made operational:
- Mainstream: top posts maximise engagement metrics
- Drift: top posts maximise quality signals

The chain records the multi-dimensional score; algorithm
transparency means users can see why a post is "top."
No hidden algorithm; no opaque ranking.

---

## §12. Composition with other docs

| Doc | How micro-economy composes |
|---|---|
| `BICOIN_BIDRIFT_FINANCE.md` | Per-jurisdiction handling + transaction fees + cross-currency |
| `DRIFT_BOUNDED_TOKEN_ECONOMY.md` | The 1% Drift + 0.5% biCoin bridge + 10% biCoin discount fees |
| `DRIFT_ACHIEVEMENTS_AND_REWARDS.md` | The verb-not-noun activation + free biCoin issuance |
| `DRIFT_CHAIN_WRAPPER.md` | Every transaction recorded as wrapper event |
| `DRIFT_DIALECT_PACKS.md` | Pack contributors earn via this economy; voice royalties |
| `DRIFT_RETRACT_AND_CORRECT.md` | Retract-correct flow earns biCent; pattern strengthens trust |
| `DRIFT_TALKING_VS_PLANNING.md` | Cost-graduated moderation costs in biCent |
| `DRIFT_EVIDENCE_AND_RESTITUTION.md` | Restitution paid in biCoin; chain audit handles |
| `DRIFT_BRAND_VOICE.md` | Achievement / gift notification voice |
| `BI_SOVEREIGN_COLONIES.md` | Per-jurisdiction pricing + sovereign-sponsored events |
| `BI_TOKEN_COST_ECONOMICS.md` | Revenue-flow economics; this micro-economy is operational instantiation |
| `BI_KNOWS_ITS_BOUNDS_AND_YOURS.md` | Economic discipline + value alignment |
| `BI_COMPLIANCE_MODELS.md` | Enterprise revenue tier; different pricing for compliance-grade |

---

## §13. Risks and mitigations

### Risk: biCoin price volatility

If biCoin USD anchor moves significantly, the math
shifts.

**Mitigations:**
- Pricing anchors visible in chain (easy update)
- Per-jurisdiction denominations isolate FX risk
- Subscription tiers can be re-calibrated quarterly
- Major adjustments via democratic governance

### Risk: pack saturation / engagement fatigue

If too many packs released too fast, users may stop
collecting.

**Mitigations:**
- Release cadence: ~2-4 new packs per month
- Theme balance: not all packs are seasonal; mix categories
- Per-jurisdiction releases (Welsh users don't need to buy 50 international packs)
- Anti-pressure: no leaderboards or rankings for pack collection
- Trust the user: if they don't want packs, no pressure to buy

### Risk: gift inflation

If users receive too many biCent gifts, the economy
loses calibration.

**Mitigations:**
- Per-gift transaction fee (1%) absorbs supply
- Standard gift size 1 biCent is small; large gifts (100+ biCent) require confirmation
- Pattern detection on gift-receiving spikes (potential bot-driven inflation)
- Wrapper records gift patterns; community can verify authenticity

### Risk: pack-purchase pressure / addictive collecting

Users might feel pressure to buy packs (like loot boxes
in gaming).

**Mitigations:**
- No "must collect" mechanics
- All packs purely cosmetic / collectible (no gameplay advantage)
- Spend transparency (users see total spent on packs)
- Pack purchases are 100% optional (no functionality gated behind packs)
- Per-jurisdiction loot-box regulation compliance (some jurisdictions restrict; some require disclosure)
- Anti-addiction safeguards: monthly spending alerts; budget limits available

### Risk: top-post score gaming

Users attempt to game the multi-dimensional score.

**Mitigations:**
- Multi-dimensional means no single dimension can be gamed alone
- Pattern detection on suspicious score patterns
- Diversity-of-engagers metric resists sock-puppet sock-engagement
- Three-gate pass required (cannot bypass quality floor)
- Wrapper aggregation catches gaming patterns over time

### Risk: cross-jurisdiction tax/regulatory complexity

biCoin transactions have tax implications per
jurisdiction (capital gains, VAT, etc.).

**Mitigations:**
- Per-jurisdiction tax handling automated (per `BICOIN_BIDRIFT_FINANCE.md`)
- KYC for cashout (Pro tier)
- Tax reporting available per jurisdiction
- Justin Case (legal module) coordinates per-jurisdiction compliance
- User-facing tax summary at year-end

### Risk: free tier abuse

Bad actors create free accounts to extract biCoin.

**Mitigations:**
- Cashout requires KYC + Pro tier
- Pattern detection catches achievement gaming
- Friend referral chains tracked (Pro friend cashing out from sock-puppet accounts triggers review)
- Per-jurisdiction AML compliance

---

## §14. What this is NOT

- **Not gambling.** No randomness in pack contents
  (you know exactly what emojis a pack has before buying);
  no loot box mechanics; collectibles are not gameplay
  advantages.
- **Not predatory.** Spending transparency; budget
  alerts; no pressure mechanics; all purchases optional;
  per-jurisdiction loot-box regulation compliance.
- **Not a cryptocurrency exchange.** biCoin is utility
  token for Drift services; cashout for Pro tier with
  KYC; not an investment vehicle.
- **Not exclusionary.** Free tier sustainable
  indefinitely; achievement-based earning available to
  all; pack purchases optional.
- **Not opaque.** Pricing transparent; top-post scoring
  multi-dimensional and visible; wrapper records all
  transactions; chain provides full audit trail.
- **Not engineered for attention extraction.** Top posts
  decided by substance (citations, real biCent gifts,
  community validation); NOT by engagement-engineering
  metrics; anti-attention-economy stance operational.
- **Not finalised.** Pricing structures are current
  estimates; production deployment will refine. The
  chain records all adjustments transparently with
  democratic governance.

---

## §15. Why filed now

The complete micro-economy is the **operational
foundation** for Drift's user experience. Filing it now
lets:

- **Drift launch communications** lead with the friendly
  micro-economy (sub-cent likes, collectible packs, free
  achievements)
- **Investor materials** reference concrete pricing
  structure with 80-95% margins across paid tiers
- **Per-jurisdiction launch planning** has anchored
  pricing models
- **Pack design / artist commission planning** has
  budget framework (£100-£500 per pack)
- **Subscription pricing pages** can be designed
- **Friend referral programme** can be operationalised
- **Competition / event planning** has clear reward
  budgets
- **Top-post scoring** has multi-dimensional spec
  ready for implementation
- **Sovereign-sponsored events** can be scoped
  (working with Welsh government on St David's Day
  pack, etc.)

The user's observations consolidated:
- *"1c is still too much per post"* → biCent at £0.001 resolves granularity
- *"the whole like mechanism could literally be a single coin"* → like-as-gift at 1 biCent
- *"get users using the coins rather than just seeing them as a message counter"* → verb-not-noun activation through pack purchases
- *"purchasable gifts emojis that cost basically nothing to us and burn users free tokens"* → collectible packs at 99% margin
- *"users keep them after purchase so they can collect them all"* → permanent ownership; collectibility drives engagement
- *"The Tax Collector achievement"* → playful collector achievement tier system
- *"£1 per month and we charge five we can work it out"* → £1 service cost / £5 charge = 80% margin Standard tier
- *"top posts as you know can only be real ones that users have interacted with that are considered good posts and our checks are multi dimensional"* → multi-dimensional quality scoring (anti-attention-economy)

All operationalised in this single doc. The chain
records this consolidation as one entry; downstream
implementation (UI, sales pages, sovereign engagement)
references this canonical spec.

---

**End of doc.**
