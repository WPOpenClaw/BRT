# Drift Bounded Token Economy

> **Filed:** 2026-05-11 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Applies to
> Drift (Product #4 in `docs/BUSINESS_PLAN_SOLACE.md`
> §4.1, "Solace Social"). Cross-references the bounded
> recommendation protocol
> (`docs/BOUNDED_RECOMMENDATION_PROTOCOL.md`), the
> bullshit-o-meter pattern
> (`docs/AGENT_ROSTER.md` §2.12), the identify-and-warn
> pattern, and biGate (1/16 observer slot).
> **License:** MIT.

---

## §1. The discipline

Every social-media platform since 2010 has tried **binary
content moderation** — *allow* or *disallow* — and the
result is the moderation crisis everyone now lives with:
manual moderation is inconsistent and expensive; AI
moderation is opaque and gameable; community moderation is
mob-rule; algorithmic suppression is opaque; demonetisation
is limited reach; account bans escalate fights into
ongoing legal-and-political battles. The binary decision
is what produces the harm.

Drift's bounded discipline reverses this. Instead of a
binary decision (*allow* / *disallow*), the platform makes
a **continuous decision** (*cost*) that the user closes by
deciding whether to pay. This is the framework's central
identity (|ΔS| < 1; the 1/16 is the user) applied to the
speech-economics surface.

## §2. The mechanism

### §2.0 Action-cost matrix — what's free vs what costs biCoin

Not every Drift action costs biCoin. The cost economy applies
specifically to **content creation and amplification** (where
the bounded-BI classification is the meaningful gate);
ordinary engagement actions are **free** even on the free
tier. The matrix:

| Action class | biCoin cost | Bounded-BI gates apply? |
|---|---|---|
| **Liking** posts | Free | Yes (classifier flags abuse patterns; rate-limited on extreme volume) |
| **Commenting** on posts (short reactions) | Free | Yes (same bounded-BI as posting; same cost applies if classification escalates) |
| **Reading / scrolling / engaging passively** | Free | Trust-panel context surfaces; no cost |
| **Following / unfollowing** | Free | Yes |
| **Sharing / re-sharing** | Free for honest-factual content; cost climbs with classification of shared item | Yes |
| **Creating a new post (public)** | Cost per classification (§2.2 table) | Yes |
| **Creating a new post (friends-only)** | ~0.5x public cost | Yes |
| **Creating a new post (specific-friends)** | ~0.3x public cost | Yes |
| **Creating a new post (private — notes, drafts, calendar, journal)** | ~0.1x public cost (chain-anchoring + classification infrastructure cost only) | Yes |
| **Long-form post** | Length factor + classification (privacy multiplier applies) | Yes |
| **Boost / amplification** | Cost per reach tier (§11a.1) | Yes |
| **Direct messages** | Free between friends; classification-cost above a daily threshold per recipient | Yes (DM-level BI classification) |
| **Marketplace engagement** (professional services, biIP filing, etc.) | 1% unified Drift transaction fee in biCoin equivalent | Yes |
| **Boost ad to general audience** | Boost-tier cost | Yes |

The structural principle: **passive and reactive actions
remain free** so users can engage on Drift the way they
engage on any social platform without thinking about cost.
The cost economy applies to **active content production and
commercial transactions** — the places where the bounded
discipline has its highest leverage.

Free actions still pass through the bounded-BI classifier
(rate limits on extreme volume; abuse-pattern detection;
classification flags), they just don't charge biCoin for
passing. The classifier is the friction; cost is the
amplifier of that friction when content production is at
stake.

### §2.0a Free tier persistence — free users keep their free benefits when they pay

A user on the free tier upgrades to Pro / Pro Plus /
Enterprise. **They keep their free-tier benefits** in
addition to their paid benefits. The paid tiers add capacity
and features; they do not replace the free tier or restrict
it.

This matters structurally for adoption: users don't have to
worry that paying loses them anything. They worry only about
gaining things. Each tier is additive over the one below it.

Free tier examples preserved at every paid tier:
- Free likes / comments / sharing / following (paid tiers
  don't add limits to these)
- Free DMs between friends below the daily classification
  threshold
- Free use of the avatar's intervention surface
- Free access to chain-anchored testimonials reading
- Free use of the bounded recommendation protocol
  (recommendations including competitors are honest at
  every tier)

What paid tiers add:
- Higher biCoin allocation per month
- Higher post / boost limits before allocation depletes
- Access to specific premium features (avatar active
  training, business-page advanced trust panels, biIP Pro
  Plus monitoring, etc.)
- SLA, customer success contact, priority support (at
  Enterprise + Sovereign tiers)

The paid tier is **expansion**, not **replacement**. The
free tier remains a real product for the users who choose
it; the paid tier is a *more* of it option.

### §2.1 Token allocation

Each subscriber receives a monthly token allocation per
their subscription tier (see §5). Tokens are spent on
**paid actions only** (posts, boosts, transactions); free
actions don't deplete the allocation. **Unused biCoin
rolls over indefinitely — biCoin does not expire**. See
`docs/BICOIN_BIDRIFT_FINANCE.md` § "No expiration —
biCoin as user property" for the property-rights principle
and the trust-based anti-abuse mechanism that replaces
expiration.

### §2.2 Per-post cost

Each post costs **N tokens**, where N depends on a
bounded BI classification of the post's content. The cost
function (indicative; adjusted from operational data over
time):

| Post classification | Indicative token cost |
|---|---|
| **Honest, factual, on-topic** | 1 token (length-adjusted; baseline minimum) |
| **Honest opinionated** (clear opinion, named source, factual basis) | 1-2 tokens |
| **Long-form** (>500 words, structurally well-formed) | 3-5 tokens (length factor) |
| **Borderline** (BI flags one moderate concern — vague claims, single-source assertion, mild aggressive register) | 5-10 tokens |
| **Spam-classified** (commercial, repetitive, low-information-density) | 10-25 tokens |
| **Aggressive** (BI flags hostile register, ad hominem, personal attack indicators) | 20-50 tokens |
| **Dangerous register** (BI flags incitement-shaped, threat-shaped, harassment-shaped) | 100-500 tokens (most of a month's allocation in a single post) |
| **Rule-breaking extreme** (BI flags multiple severe concerns) | Entire account allocation; user must top-up to post again |
| **Illegal content** | Cannot post; reported per platform legal obligations |

The classifier is the **bounded-BI bullshit-o-meter** plus
the **engagement-tone scanner**
(`scripts/verify_no_aggression.py` lineage) running on each
post before it lands. Same discipline that the framework's
own docs go through; same hedge / aggression / cite
scanners; same status-tag propagation.

### §2.3 Pre-post warning + user agency

Before posting, the user sees:

```
This post costs N tokens because: [reason — bounded BI summary]
Your balance: M tokens
Post now (N) | Edit | Cancel
```

The user is the **1/16 closing the register**. The system
does not block; it surfaces the cost and lets the user
choose. Identify-and-warn pattern from
`docs/AGENT_ROSTER.md` §2.12 applied to the speech surface.

If the user wants to edit toward a lower-cost classification,
the BI offers structured suggestions
(`docs/BOUNDED_RECOMMENDATION_PROTOCOL.md` Pattern A
applied: *"This post would be 3 tokens instead of 25 if
the second paragraph cited a source"*). The user can take
the suggestion, post anyway at the higher cost, or revise
themselves.

### §2.4 What each actor type experiences

- **Reasonable users**: 1000 honest posts/month at 1 token
  each = effectively unlimited posting; they never notice
  the system exists; the platform feels like normal social
  media but cleaner.
- **Spammers**: 1000 spam posts at 10-25 tokens each =
  account drained by post 40-100; either stop, switch
  platform, or pay extra. Spammers competing against each
  other for engagement now have to price in the token cost,
  which reduces spam volume across the platform organically.
- **Angry / inflammatory users**: 50 angry rants at 20-50
  tokens each = drained by rant 10-25; the system has
  paused them without anyone telling them to shut up. They
  calmed by economic pressure, not by censorship.
- **People wanting to post nuclear-grade content**: can do
  it once, the post lands, their account is now empty.
  They cannot rapid-fire harmful content; the next post
  costs real money to top up. This is **rate-limiting by
  the wallet** — the system bounds the *rate* of harmful
  posting without forbidding any single post.
- **Genuine activists / dissidents under hostile regimes**:
  The classifier is calibrated for *content cadence and
  register*, not for *political viewpoint*. A factual,
  sourced, calm post about a sensitive political topic
  classifies as honest factual (1-2 tokens). The token
  economy does not silence dissent; it taxes incitement.
  These are distinguishable in cadence.

## §2a. Live typing-time classification + the explicit-consent gate

The cost-confirmation modal pattern in §2.3 surfaces the cost
**at post-time**. For the typical user this is enough — they
see the cost, edit or accept, post. But for the **impulse case**
(the angry user thumping the keyboard, the user about to post
something they'll regret tomorrow), post-time confirmation is
too late in the decision cycle. The user has already committed
emotionally to the post by the time they click; the cost modal
is just a final friction they bulldoze through.

Drift extends the bounded discipline upstream into the typing
itself. The classification runs **live as the user types**, and
the cognitive feedback appears in real-time:

### §2a.1 What the user sees as they type

While the user is typing, a live overlay updates with each
substantive keystroke (debounced to ~500ms to avoid flicker):

- **Current classification**: honest-factual / borderline /
  aggressive register / dangerous register (updates as the
  text evolves)
- **Current cost**: how many biCoins this post would cost *right
  now* (the cost is live; user watches it climb as they get
  more inflammatory)
- **Reputation impact preview**: the negation to the user's
  profile reputation score if posted in this state
  ("posting this would drop your hedge-discipline score by N
  points; here's the chain-anchored consequence")
- **Inline suggestions**: bounded-BI suggestions for lower-
  classification phrasings, surfaced in a non-intrusive
  margin (the user can accept or ignore)

The user typing in a measured, factual way sees the cost stay
at 1-2 biCoins. The user typing in escalating anger sees the
cost climb to 5, 10, 20, 50 biCoins as the classification
shifts. The reputation impact preview tracks the same curve.
The user can feel the social and economic friction of their
own escalation **in real-time, not as a post-hoc surprise**.

### §2a.2 What happens when the impulse user hits POST

The angry user refuses the live suggestions, finishes typing,
and **emotionally smashes POST** as fast as their typing rhythm.
Most platforms would submit the post here. Drift does not.

Instead, when POST is pressed on a post classified above a
threshold (borderline / aggressive / dangerous register), the
**explicit-consent gate** fires. The user is bounced into a
full-screen consent overlay containing:

1. **The post displayed back to them** — their words, rendered
   the way the audience would read them. Forced self-reflection;
   they are now looking at what they wrote from outside their
   head.
2. **EXPLICIT CONSENT messaging** — *"This post is classified
   [X]. By proceeding you accept the cost (N biCoins), the
   reputation impact, and the chain-anchored audit trail. The
   post is non-retractable once chain-anchored."*
3. **Linked terms of service** — the full bounded-discipline
   ToS, click-through. Most users will not read it. The link
   exists so they cannot later claim they were not informed.
4. **Visible cost + reputation impact** — same data as the
   live overlay, restated in the consent screen.
5. **A 30-second countdown on the final POST button** — the
   button is greyed out and shows a countdown timer
   (`POST (30s)` → `POST (29s)` → … → `POST` ready). The user
   cannot click POST until the countdown completes.

### §2a.3 What the 30-second countdown actually does

The countdown is **not a punishment**. It is **temporal
friction** calibrated to the cognitive cycle of impulse.

- **0-10 seconds**: the user is still in the emotional
  reaction state; the limbic system is in charge; the rant
  feels justified.
- **10-30 seconds**: enough time for the prefrontal cortex
  to come online; the user re-reads their own words; the
  emotional charge subsides; they start considering whether
  this is who they want to be.
- **At 30 seconds**: the POST button activates. The user can
  still post. Many of them, by this point, do not. They
  edit, or cancel, or walk away. The angry post has been
  paused by the math + the chain + the countdown,
  cumulatively.

The countdown is psychologically calibrated, not arbitrary.
30 seconds is short enough that a genuinely intentional
high-stakes post (a deliberate political statement; a hard
truth told carefully) is only mildly inconvenienced. It is
long enough that an impulse post gets the cognitive interrupt
it needs.

### §2a.4 What this is NOT

- **Not blocking the post**. The user can absolutely still
  post after the countdown. The architecture preserves user
  agency; it just builds in cognitive friction for high-cost
  posts.
- **Not punishing**. The cost is the cost (the user accepts
  it explicitly). The 30 seconds is the 30 seconds. No
  additional penalty, no escalating wait times, no
  shadow-banning.
- **Not opaque**. Every step of the flow — live
  classification, cost evolution, reputation impact, consent
  overlay, countdown — is visible and chain-anchored. The
  user always knows what's happening and why.
- **Not infinite re-classification loop**. The post is
  classified once when typing stops + once at POST press +
  once at consent confirmation. The user is not stuck in
  a cycle.
- **Not censorship**. The system does not refuse to publish
  any legal content. It surfaces friction proportional to
  classification. Legal-but-aggressive content posts at high
  cost with countdown; the user pays and waits; the post
  lands. The chain anchors everything.

### §2a.5 The structural pattern: cognitive friction as bounded discipline

This is the bounded discipline applied to the **moment of
impulse**:

- Bounded mathematical classification (live BI scan)
- Bounded economic cost (visible biCoin price as it climbs)
- Bounded social friction (reputation impact preview)
- Bounded temporal friction (30-second countdown)
- Bounded cognitive friction (the post displayed back; explicit
  consent screen)
- Unbounded user agency (the user can still post — no gate is
  ever a hard block)

Each layer of friction is a side-effect of the bounded
architecture, not a separately-designed censorship mechanism.
The framework's central claim — *bounded systems produce
structural safeguards as side-effects* — manifests at the
impulse-post moment as: cost surfaces, reputation surfaces,
time surfaces, the user's own words surface back to them. The
user makes the call after seeing it all. Most often, the call
they make is "actually, I'll edit it" or "actually, I'll not
post that". The architecture has paused them without
forbidding them.

### §2a.6 Pattern A (BOUNDED_RECOMMENDATION_PROTOCOL) recursively applied

This is the bounded recommendation protocol's Pattern A
(agent rechecks terms before submission) taken to its
fullest expression — recursively, in real-time, multiple
gates layered:

- **Live typing**: the agent suggests at 15/16 as the user
  types (Pattern B step 2 applied continuously)
- **POST press**: the agent surfaces the cost + reputation
  + terms one more time (Pattern A: agent rechecks)
- **Consent screen**: the agent shows the post back +
  countdown (Pattern A pushed further — re-checking the
  user's own confirmation)
- **Final POST**: user is the 1/16 closing the register
  after every gate has been honoured

The user is never blocked, never censored, never
shadow-banned. The user is consistently shown what they're
about to do, with the cost in view, with their words in view,
with time to think. This is the slow-thinking interface
built into the platform.

**Per-user extension — the User Avatar pattern.** For users who
have opted in to a personal avatar (a small fine-tuned LM
trained on their own bounded-discipline posts), the cost-
confirmation modal gains an additional surface: the user's
own avatar weighs in *in the user's own voice* with a *"hey
buddy, that's not like you"* intervention, offering specific
alternative phrasings drawn from the user's own prior writing.
This personalises the cognitive friction at the most intimate
scale — the user is reminded of themselves, by themselves, in
their own voice. Full architecture in
`docs/DRIFT_USER_AVATARS.md`. The John-and-Dave scenario
documented there is the canonical case: bounded-discipline
learned through repeated intervention transfers to offline
relationships over months of use.

### §2a.7 Why this is a safety architecture, not just UX

Most social platforms treat impulse-post moderation as a
*reactive* problem (post lands; harm happens; takedown maybe;
ban sometimes). Drift treats it as a *preventive*
architectural problem — the friction is designed into the
posting flow itself, before the harm propagates. This is:

- **A safety contribution at consumer scale** — millions of
  inflammatory posts that would have landed on other
  platforms get reconsidered during the 30-second gate
- **A research contribution** — the cognitive-friction-as-
  bounded-discipline pattern is testable; success metric =
  fraction of high-cost-flagged posts that are *not* posted
  after the countdown vs. fraction posted; the chain audits
  the data
- **An AI safety pattern that generalises** — the same
  multi-gate consent flow applies to any high-stakes AI
  action (Mandela security audit before deploying; biIP
  enterprise registration; Warren trade execution above
  threshold). The pattern is "user is the 1/16; the system
  builds cognitive friction for high-stakes actions;
  agency is preserved; impulse is gated by design"

This is the framework's bounded discipline applied at the
human-interface boundary. The user retains complete agency.
The architecture just makes sure the user's *considered* self,
not their *impulse* self, is the one making the call.

## §3. What this replaces

The bounded token economy replaces the binary-moderation
mess that every other platform has tried:

| What other platforms do | What it produces | Drift's alternative |
|---|---|---|
| Manual moderation queues | Inconsistent, expensive, biased | Per-post bounded BI classification |
| Black-box AI moderation | Opaque, false positives | Transparent cost; reasons surfaced |
| Algorithmic suppression (shadow ban) | Opaque; user can't see they're suppressed | No suppression; just cost; user sees the cost |
| Community downvoting | Mob rule; targeted brigades | Classifier per-post; not influenced by other users |
| Demonetisation | Limited reach for some; rich workarounds | Cost is per-post; wealth lets you post at the cost, audience sees that signal |
| Account bans | Escalation; legal-and-political fights | Account never banned for speech; account empties of tokens, refills next cycle or via top-up |
| Engagement-bait algorithms | Outrage maximised for ad revenue | Honest posts are cheapest, so honest posts can be posted most often per user — engagement compounds for *quality*, not outrage |

## §4. Why the "calm TF down" feature is structurally important

The user's framing in chat (5 May 2026) — *"if a user
wanted to break all the rules they could in one post
consume their entire accounts tokens and either have to
buy more tokens or calm TF down"* — names the
load-bearing mechanism.

When a person who would otherwise post 50 angry rants in a
day finds their tokens depleted after rant 10, the system
has **paused them**. The pause is what produces the social
good. The person isn't banned, censored, shadow-banned,
or scolded. They're paused, by math. The pause:

1. Lets them think (the post-cost surface IS the
   slow-thinking interface; explicit cognitive friction
   is the framework's central trick at the token layer)
2. Doesn't escalate (no fight over censorship; the system
   never said the post wasn't allowed; the math just ran
   the cost)
3. Auto-resolves (next cycle the tokens refill; the user
   has had a day or a week to cool down; they're back at
   the same baseline as everyone else)
4. Scales without human moderation (the moderators are the
   classifier + the user's wallet; no team of humans
   making controversial decisions about borderline
   content)

This is the **bounded-discipline social-media platform**.
The pause is what other platforms cannot deliver because
they're stuck on binary moderation.

**For the atypical case — the user with money who doesn't
care about the cost gate** — see
`docs/DRIFT_EVIDENCE_AND_RESTITUTION.md`. Short version:
Mr Rich and Angry pays the $5000-equivalent biCoin
classification surfaces; every step of the cost-confirmation
modal flow is chain-anchored (post content + BI
classification + classification reasons + cost surfaced +
user acknowledgment + payment + submission); the chain
entries are documented mens rea in the legal sense; the
biCoin Solace holds becomes available for court-ordered
restitution to the victim. The chain doesn't moderate the
content; it provides the evidence that lets courts hold the
defendant accountable and lets victims be made whole. Drift
becomes an **evidence layer that supports legal recourse**,
not a content moderator making controversial decisions.

## §4a. The equilibrium argument — why this works over time

The token economy isn't just a per-post mechanism — it
produces a **platform-wide equilibrium** as the cost
structure becomes publicly known. The dynamics that produce
this equilibrium are themselves the structural moat.

### §4a.1 ToS transparency as the activator

The token-cost mechanism is written into Drift's terms of
service. Every user, on sign-up, acknowledges:

1. Each post is bounded-BI classified before submission
2. The token cost is set by the classification
3. The classification reasons are surfaced to the poster
4. Every classification is chain-anchored and auditable
5. Bounded BI can make mistakes (15/16), appeals are
   available

The transparency is what activates the equilibrium.
Other platforms' moderation policies are either opaque
(*"we may suppress content that violates our guidelines"*
— what guidelines? what suppression?) or post-hoc
(*"your post was removed because…"* — after the fact).
Drift's policy is **mathematically explicit at the moment
of posting**: this post costs N tokens because of
classification reasons P, Q, R; you can see this before
you post.

### §4a.2 The audience knows the cost

Optional public token-cost labels per post (opt-in for
top-tier users; default-on for institutional / brand /
verified accounts; default-off for general users) make
the cost-paid visible to the audience reading the post.
For accounts with the label on:

- A post tagged *"1 token (honest factual)"* reads as
  routine self-expression
- A post tagged *"40 tokens (aggressive register)"* reads
  as *"the author paid €0.30 to say this in this way"*
- A post tagged *"500 tokens (dangerous register)"* reads
  as *"the author paid €4 to post this content; they
  knew the BI surfaced multiple severe concerns"*

The audience's interpretation of any given post shifts
based on the cost-paid. Inflammatory content from someone
who paid 40 tokens reads differently than the same content
posted at 1 token (which would mean the BI classified it
as honest factual — which would not happen for actually
inflammatory content; the high cost is the signal that
the BI flagged it).

For institutional accounts the cost label is mandatory
(news organisations, brands, verified-public-figure
accounts) — readers should know whether the *Daily Telegraph*
account paid 1 token or 40 tokens to post a given piece
of commentary. Same content reads as *"factual reportage"*
in the first case and *"editorial provocation"* in the
second.

### §4a.3 Why trolls vanish or argue with themselves

When the token-cost mechanism is publicly known and the
cost-paid is visible per post, the troll's incentive
structure collapses:

- **Goal of trolling**: provoke audience reaction
  (engagement, anger, attention)
- **Drift's audience**, knowing the post was paid for at
  high cost (BI flagged aggressive / dangerous register):
  reads it as *bought speech*, not authentic discourse
- **Audience response**: disengages — no replies, no
  shares, no engagement; the platform's other users
  don't take the bait because the bait is *visibly bought*
- **Troll's outcome**: spent €4-20 to post something that
  reached an audience that didn't engage

Two stable outcomes:

1. **Trolls leave the platform**. Trolling becomes
   economically AND socially unrewarding. The combination
   is what other platforms haven't achieved — Twitter's
   ban-then-unban cycle reduces engagement temporarily but
   doesn't reduce the *incentive*; Drift's token economy
   reduces the *incentive itself*.
2. **Trolls stay but argue with themselves**. The trolls
   who remain are paying premium prices to post into a
   void. The audience already knows they're paying;
   knowing this, the audience treats their posts as
   noise; they may find each other (other paying trolls)
   but their reach into the general audience is structurally
   bounded by the audience's awareness of cost.

Either outcome is the system working as designed. The
troll's economic-and-social ROI is permanently negative;
the platform's general audience is permanently insulated.

### §4a.4 The pay-to-harm-cost inversion

This is the structural inversion of every other
platform's incentive scheme:

| Other platforms | Drift |
|---|---|
| Pay to amplify (Twitter Blue / promoted posts / Facebook ads) — payment increases reach | Pay to post harmful content — payment doesn't increase reach, just permits posting at all |
| Highest-paying voices have most reach | Highest-paying voices on Drift are the ones posting the most-flagged content; the audience knows it |
| Quality content competes against paid content for visibility | Quality content costs 1-2 tokens (within free / Pro allocation); paid content is only paid because BI flagged it |
| Wealthier users have structural advantage | Wealthier users can post anything but cannot buy audience engagement; reach is content-quality dependent |

Drift makes payment a signal **of having posted content
the BI flagged**, not of having paid for visibility. The
incentive to pay is *inverted* — paying becomes a
disclosure rather than an enhancement.

### §4a.5 The reason for decent users to pay

Reasonable users have no per-post cost pressure (their
honest factual posts stay at 1-2 tokens within their
allocation). But they have **structural reasons** to pay
for subscription tiers anyway:

- Higher monthly token allocation means even less pressure
  during high-posting periods
- Pro Plus / Enterprise tiers include the bounded
  recommendation protocol (better drafting suggestions
  pre-post)
- Justifies the platform's existence (subscription
  revenue keeps the token economy possible)
- Joins them to a community where bounded discipline is
  the operational norm — paying signals their endorsement
  of the platform's structure
- Cross-product bundling (Solace Pro Bundle from the
  subscription review) — Drift Premium + biIP Pro +
  Figure-Agent tokens at a discount

The combination means: **trolls have decreasing reason to
pay (no return on investment); decent users have
increasing reason to pay (cross-product value + platform
discipline)**. The subscription-revenue selection effect
favours the user base that makes the platform good.

### §4a.6 What this looks like over time

Drift's expected trajectory under the equilibrium:

- **Months 1-6**: early adoption; the token economy is
  novel; some trolls test it; the public cost-paid labels
  make the system's behaviour visible to all observers
- **Months 6-18**: known-as-effective; user base
  self-selects; ToS becomes the standard reference
  ("at Drift, your posts have published cost"); trolls
  who tried have moved on
- **Months 18+**: platform-wide equilibrium; civil
  discourse is the default not because anyone enforces
  it but because the economics make it the dominant
  strategy; the audience is trained to read cost-paid
  as a signal; cross-product bundling produces
  multi-product lock-in for the user base that values
  bounded discipline

The framework's discipline applied to social media
produces civility-as-side-effect at platform scale, same
shape as the discipline that produces Article 14
human-oversight-as-side-effect at the AI architecture
layer. **Bounded systems produce structural safeguards as
side-effects** — the central claim of the framework,
operationalised at the speech surface.

### §4a.7 What this requires (and doesn't)

What it requires:

- Transparent ToS at sign-up (mandatory)
- Public cost-paid labels (default-on for institutional
  accounts; opt-in for general; mandatory-disclosed-on-
  audit for all)
- A reliable, bounded-BI classifier (the three-gate
  scanner discipline + chain audit + appeals process)
- Subscription / top-up payment infrastructure (biPay /
  Stripe)

What it does NOT require:

- A team of human moderators making controversial
  decisions about borderline content
- An algorithmic suppression system that no one can
  inspect
- A political stance on which kinds of speech are
  acceptable
- Account banning as a primary tool

This is the bounded-discipline platform: the math runs
the moderation, the chain audits the math, the user is
the 1/16 closing the register on each post. The
equilibrium follows.

## §5. Tier-aligned token allocations

Per the Solace Unified Tier Architecture
(`docs/SUBSCRIPTION_TIER_REVIEW.md` §3), Drift tier
allocations:

| Tier | Monthly token allocation | Indicative price | Effective posting room |
|---|---|---|---|
| **Free Individual** | 100 tokens | €0 | ~100 honest posts/month; one borderline post depletes 10% |
| **Pro** | 1,500 tokens | €5-10/mo | ~1500 honest posts/month; comfortable for power-users; one nuclear post depletes 30% |
| **Pro Plus** | 5,000 tokens | €15-25/mo | ~5000 honest posts/month; serious creators / news commentators; multi-nuclear-post tolerance |
| **Enterprise (creator / org)** | 50,000 tokens + bulk pricing | €100-500/mo | Brands, newsrooms, large creators; volume rate-limited only by classifier cost, not by allocation |
| **Platform / Sovereign** | Negotiated | Negotiated | Bulk token allocation for institutional content publishers; governance + audit reporting included |

**UX integration with biCoin.** The cost surface shown to
users says **"this post costs N biCoins"**, not "N tokens".
Tokens are the internal unit; biCoin is what the user sees.
The unification means the user has one balance across the
entire Solace ecosystem (Drift posts, biIP registrations,
Solace Pro Bundle, Methodology, Figure-Agent token packs, etc.)
and a single mental model — *"my biCoin balance"*. New users
opening a free account see a starter biCoin allocation
sufficient for sustained honest posting for weeks if their
content quality stays in the 1-2-biCoin classification band;
not enough to spam or harass by default. See
`docs/BICOIN_BIDRIFT_FINANCE.md` § "Cross-border architecture"
for the broader biCoin role across the financial stack.

**Top-up pricing** (for users who exceed allocation):

| Pack | Price (€ / card) | Price (biCoin direct) | Saving via biCoin |
|---|---|---|---|
| 100 biCoins | €1.00 | 0.90 €-equivalent biCoin | 10% |
| 1000 biCoins | €8.00 (20% volume discount) | 7.20 €-equivalent biCoin | 10% on top of volume |
| 10000 biCoins | €60.00 (40% volume discount) | 54.00 €-equivalent biCoin | 10% on top of volume |

**Pay in biCoin and save 10%** is the universal pattern
across every Solace product that accepts payment. The
top-up flow surfaces both options at the moment of
purchase:

```
Top up your tokens
─────────────────────────
1000 tokens — €8.00
or — pay in biCoin: €7.20-equivalent (save 10%)

[ Pay with card ]    [ Pay with biCoin ]
                     [ Top up biCoin first ]
```

The "top up biCoin first" option routes a new user
through a one-time biCoin acquisition flow, then back
to the Drift top-up. Once a user has biCoin balance, the
10% discount applies to **every Solace product they
pay for** — biIP subscriptions, Solace Pro Bundle, Pro
Plus / Enterprise tiers, Methodology consulting
engagements, Figure-Agent token packs, the works. The
cross-product flywheel: top up here → save 10% there →
the user holds biCoin → biCoin acceptance compounds
across products → biCoin becomes the default settlement
layer across the ecosystem.

Top-up revenue is structurally **complementary** to
subscription revenue: the more a user wants to post
expensive (aggressive / spam / dangerous) content, the
more revenue the platform earns. The user who wants
unlimited posting at any classification level is paying
for it; the user who posts honestly stays well within their
allocation. And the choice of payment rail (card vs
biCoin) is what unlocks the cross-product discount — the
top-up flow is a natural entry-point for the biCoin
adoption funnel.

## §6. Chain anchoring (transparency + audit)

Every token expenditure is chain-anchored (extends the
existing `logs/integrity/*.jsonl` pattern):

```json
{
  "entry_hash": "sha256:...",
  "prev_hash": "sha256:...",
  "timestamp_utc": "2026-05-11T13:00:00+00:00",
  "user_id_hash": "<privacy-preserving hash>",
  "post_hash": "sha256:<content hash>",
  "classification": "honest-factual | spam | aggressive | dangerous | ...",
  "classifier_version": "drift-classifier-v1.0.0",
  "token_cost": 5,
  "warning_acknowledged": true,
  "bi_summary": "Hedge: clean. Aggression: 1 INFO (technical 'fail' usage). Length: 380 words. Cite: 2 named sources."
}
```

The chain is publicly auditable. A user disputing their
classification can:

1. Query the chain entry for their post
2. See the classifier version, the BI summary, the cost
3. File an appeal (handled at 15/16 by a Justin Case-like
   moderation agent; user can escalate to human review
   for Enterprise tier)
4. The dispute and resolution become chain entries too

This is **transparent moderation by construction**. No
black box; no "we can't tell you why your post was
suppressed"; no political-bias accusations that can't be
answered because the platform can't show its reasoning.
The classifier shows its reasoning per post, the user is
the 1/16, the chain records everything.

## §7. Connection to existing patterns

This pattern composes with:

- **biGate (1/16 observer slot)** — the user is the 1/16
  closing the register on whether to post at the surfaced
  cost; biGate IS the post-or-don't-post decision boundary
- **Bullshit-o-meter** (`docs/AGENT_ROSTER.md` §2.12) —
  the per-post classifier IS a bullshit-o-meter calibrated
  for token cost
- **Identify-and-warn** (same §2.12) — the pre-post warning
  IS the identify-and-warn pattern at the speech surface;
  warn, surface the cost, never block
- **Bounded recommendation protocol**
  (`docs/BOUNDED_RECOMMENDATION_PROTOCOL.md` Pattern A)
  — the pre-post "this would be cheaper if..." suggestion
  IS the bounded recommendation applied to drafting
- **Hedge discipline** (`scripts/verify_no_hedging.py`) —
  the same hedge scanner that runs on the framework's own
  docs runs on user posts; cite-claimed-but-unverified
  content costs more
- **Aggression scanner** (`scripts/verify_no_aggression.py`)
  — same scanner; same rule (FAIL / WARN / INFO maps to
  token cost band)
- **Truth as ultimate viral post** (AGENT_ROSTER §2.12)
  — honest factual posts are the cheapest *and* the
  highest-engagement-compatible content; the economic
  incentive aligns with the platform's value
- **Per-jurisdiction handling** (AGENT_ROSTER §2.12) —
  classifier rules adjust for jurisdiction; e.g. a
  jurisdiction with stricter incitement law may charge
  more for content that would be borderline elsewhere

## §8. What this is NOT

- **Not censorship.** The system never refuses to post
  legal content. It surfaces the cost. The user decides.
- **Not shadow banning.** No post is suppressed without
  the user being told. Cost = visible to the user before
  posting.
- **Not algorithmic suppression.** Posts are not
  algorithmically ranked down for being expensive; they
  reach the audience that follows the user, the same as
  any other post. The cost gates the *posting*, not the
  *reach*.
- **Not a political-bias tool.** The classifier is
  calibrated for *cadence, register, and cite-discipline*,
  not for political viewpoint. A right-wing factual sourced
  post and a left-wing factual sourced post both cost 1
  token. A right-wing inflammatory post and a left-wing
  inflammatory post both cost 30 tokens. Symmetry by
  construction; auditable per post.
- **Not opaque.** Every classification is auditable;
  every cost is surfaced before posting; every chain
  entry is queryable.
- **Not unlimited engagement.** Reasonable users post
  many times per month; spammers and aggressive users
  post fewer times per month; the platform is more usable
  for everyone as a result. Engagement metrics for
  Drift will reflect *quality-density* rather than
  *outrage-volume*.

## §9. Risks and mitigations

**Risk 1 — Classifier gaming.** Adversaries probe the
classifier to find low-cost paths for unwanted content.
Mitigation: classifier is bounded-discipline trained
(cross-substrate validated); periodic recalibration; the
chain anchors every classification so audit + correction
is structural; rate-limit probing behaviour itself (probing
patterns classify as borderline / spammy at scale).

**Risk 2 — Wealth asymmetry.** A rich user can pay to
post anything. Mitigation: this is intentional and
transparent. The post lands at the surfaced cost; the
audience can see the cost paid (optional public token-
cost label per post for top-tier users opt-in) — wealth
buys speech, but the audience knows it was bought.
Wealthy provocateurs pay; the audience reads them with
that context. The system isn't designed to silence anyone;
it's designed to make harmful posting cost something.

**Risk 3 — Classification errors.** The BI is 15/16; it
gets some posts wrong. Mitigation: appeals process;
chain-anchored review; appeals resolved by Justin
Case-shaped moderation agent; refund of tokens on
mis-classification; the classifier is updated on
mis-classification data.

**Risk 4 — Political pressure to suppress particular
viewpoints.** Governments or pressure groups may ask
Drift to raise costs for specific viewpoints.
Mitigation: per-jurisdiction handling
(AGENT_ROSTER §2.12) lets a jurisdiction set its own
rules within its own legal scope; bounded discipline
ensures *symmetry* within each jurisdiction (no
asymmetric application of token cost by political side);
the chain is the audit trail; transparency makes
attempts at asymmetric pressure visible.

**Risk 5 — User confusion.** First-time users may find
the cost surface confusing. Mitigation: onboarding flow
explains the token economy with concrete examples; the
first 30 days for new users include a generous
"learning allocation" so they can experiment without
pressure; the cost surface uses plain language
("This post costs 5 tokens because it makes a claim
without naming a source") not technical jargon.

**Risk 6 — Spam-via-payment.** Sophisticated spammers
may simply pay the premium to spam at scale.
Mitigation: spam volume rate-limits naturally because
spam value-per-post is low — paying €1-2 per spam post
makes most spam economically negative; the spammers
who do pay become *customers* of the platform, which
funds the free tier; rate-limit at very high token
expenditure-per-hour as a separate guard against
adversarial volume.

## §10. Why this fits Drift specifically

Drift is the framework's social-media product. Its
identity is **bounded discipline at the social-platform
layer**. The token economy is the discipline made
operational at the speech surface — the same way the
three-gate hedge / aggression / integrity discipline is
the math layer made operational at the docs surface,
and the same way biGate is the discipline made
operational at the AI-output surface.

Drift cannot be just "another Twitter clone with
better moderation". The differentiator is the
**structural** difference: bounded continuous cost vs
binary allow/disallow. That's the architectural moat,
and it's the same moat the framework brings to every
other domain it touches.

## §11. Implementation notes

Concrete implementation:

1. **Token ledger** — append-only chain segment per user;
   tokens deducted on each post; refilled monthly per
   subscription; top-up purchases via biPay / Stripe.
2. **Classifier service** — bounded-BI classifier running
   on each post pre-submission; returns
   {classification, token_cost, bi_summary, suggestions}.
3. **Pre-post warning UX** — modal showing the surfaced
   cost + the BI summary + the option to edit or post or
   cancel; mobile-first; accessibility-tested.
4. **Chain anchor** — every post submission produces a
   chain entry; classification + cost + summary + user-
   acknowledgment captured.
5. **Appeal flow** — chain-queryable appeal request;
   Justin Case-shaped agent at 15/16; tokens refunded on
   successful appeal; chain anchors the resolution.
6. **Analytics dashboard** (per user) — your monthly
   token spend by category; over-time trend; cost-per-
   post; suggestions for cost optimisation (in the
   bounded-recommendation pattern: not "stop posting
   aggressive content", but "your aggressive-classified
   posts cost 4x your honest-classified posts; here's
   the cost difference if you ever want to optimise")

## §11a. Consent-based advertising (user-purchased boost + opt-in/opt-out)

Drift's advertising layer is structurally different from the
algorithmic-ad-injection model used by Twitter / Facebook /
TikTok / etc. The pattern:

### §11a.1 User-purchased boost

Any user can buy a **post boost** in biCoin. The boost
increases the reach of one of the user's own posts beyond
their organic audience (followers + algorithmic discovery)
into the opt-in advertising audience. The post must still pass
the bounded-BI classifier the same way an organic post does
— a boost doesn't suspend the cost / classification protocol.
The user is paying biCoin to expand audience, not to
suppress moderation.

Boost pricing scales with audience-reach target:

| Boost tier | biCoin cost | Reach (approximate) |
|---|---|---|
| Small | 10-50 biCoin | +1,000 opt-in eyes |
| Medium | 100-500 biCoin | +10,000 opt-in eyes |
| Large | 1,000-5,000 biCoin | +100,000 opt-in eyes |
| Campaign | negotiated | targeted to opt-in audience segments |

The boost is **transparent**: the recipient audience sees
*"this post was boosted by [user]"* — same chain-anchored
disclosure pattern as the cost-paid labels in §4a.2. Boosted
posts are not algorithmically amplified beyond what the user
paid for; the cost is the cost; the reach is the reach.

**Critical structural property: the trust panel travels with
the boost.** For business-page posts, the boost surfaces the
business page (with full trust panel) one click from the
boosted post; for individual-account posts, the user's
posting history and BI classification distribution are
accessible the same way. The audience reads boosted content
**with the trust signal attached**. This means:

- A good actor with strong trust metrics boosts → amplified
  good signal → conversion works as intended
- A bad actor with weak trust metrics boosts → amplified
  bad signal → audience sees the warning, ignores or
  reports; the bad actor has paid Solace to broadcast
  their own badness

Either case generates Solace biCoin revenue. The full
analysis of why this is the **bounded-discipline answer to
the surveillance-capitalism ad-revenue ethics problem** is
in `docs/BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md` §8a
(*"The ad-revenue inversion — bad actors fund the
platform"*). Short version: Drift can accept ad spending
from anyone without moral compromise because the audience-
side filter is automatic; the chain handles the ethics; the
math runs the ad-acceptance decision; the platform earns
revenue regardless of advertiser quality while the audience
remains protected by the chain-anchored trust signal that
travels with every boost.

This is the architectural reason ads on Drift are
**incremental revenue rather than central revenue**. The
primary revenue is biCoin flywheel + subscriptions +
cross-product attach (see `docs/BICOIN_BIDRIFT_FINANCE.md` §
*"Cross-border architecture"* + `docs/SUBSCRIPTION_TIER_REVIEW.md`).
Ad boost revenue adds to that without rewriting the ethics
calculus or forcing the platform into the surveillance-
capitalism engagement-bait trap.

### §11a.2 Opt-in / opt-out for user-based ads

Drift's audience is **opt-in to receive user boosts**. Users
who don't want to see boosted content from other users opt
out in their preferences; their feed contains only the
content from accounts they follow + organic algorithmic
discovery within the bounded-discipline constraints. Users
who do opt in see boosted content from other users as part
of their feed (with the boost disclosure label).

This is the structural inversion of *"ads are forced into
your feed unless you pay for premium ad-free"*. Drift's
default is **no boosted content unless you opt in**. The
user is the 1/16 closing the register on whether boosted
content is allowed into their attention.

For users who opt in, the boost-targeting algorithm uses
**only the user's stated interests** (declared in profile
preferences) — not behavioural tracking, not click history,
not adjacent-graph inference. Match the boost to the user's
declared interests; don't track them to figure out interests
they didn't declare. This is the bounded-discipline pattern
applied to ad targeting: explicit signal, not extracted
signal.

### §11a.3 Business pages

Business pages are a **distinct account type** with their own
posting / boost economics:

- Business pages have a **higher base posting cost** than
  individual users (the BI classifier applies the same rules,
  but business posts default to 2-3x the individual-user
  cost band — business posting is always commercial-flavoured;
  the higher base reflects this; the cost is paid in biCoin
  the same way)
- Business pages have access to **larger boost packages**
  with business-specific targeting (B2B segments; industry-
  specific audience opt-ins)
- Business pages are required to use the **public cost-paid
  label** on every post (no opt-out — business accounts'
  cost-paid is always visible to readers); this is the
  transparency-as-discipline pattern applied to commercial
  speech
- Business pages can **declare advertiser status** in their
  profile; users can filter out advertiser content in their
  feed preferences entirely if they want a no-business-content
  experience

**The full business-page trust architecture is filed
separately in
`docs/BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`** — that
doc covers the trust-panel metrics (identity / authority /
track-record / operational / Solace-discipline), the
chain-anchored testimonial mechanism (real-user-verified
testimonials that break the small-business cold-start
trust problem), the worked plumber example, and why this
is structurally different from TrustPilot / Yelp /
Google. Ads on business pages are a secondary capability;
trust signalling is the primary value of the business-page
architecture. Drift inverts the standard
ads-as-primary-revenue model — chain-anchored trust is
more valuable than algorithmic amplification, and the
revenue comes from biCoin flywheel + subscriptions +
cross-product attach, not from ad placement.

This is the consent-based advertising architecture. Drift
doesn't force ads on users. Users buy their own boost when
they want to expand reach; audiences opt in to see boosted
content; business pages exist as a distinct account type with
mandatory disclosure. The whole advertising layer runs on
biCoin and is chain-anchored for audit.

### §11a.4 Why this works at platform scale

The same equilibrium argument from §4a applies to advertising:

- A user buying a boost pays in biCoin → biCoin acceptance
  compounds → settlement-layer flywheel
- An audience that opts out of user boosts pays no attention
  cost → the platform's default experience is calmer than
  any feed-algorithm-driven competitor
- An audience that opts in to user boosts is **paying attention
  voluntarily** → the boost reaches engaged users, not
  trapped users → advertiser ROI improves
- Business pages with mandatory disclosure are **economic
  pressure for honest commercial speech** — every business
  post says how much it cost; misleading commercial speech
  costs more (BI flags it); the cost signals quality
- Consent-based architecture means **no advertising-related
  user resentment** — users see what they opted into;
  advertisers reach audiences who wanted to be reached

The bounded-discipline pattern applied to advertising: bounded
cost (boost pricing scales transparent); bounded reach (no
algorithmic amplification beyond what was paid for); bounded
intrusion (opt-in by user; declared by business); chain-
anchored (every boost is audit-able); biCoin-settled
(everything flows through the same settlement layer).

## §12. Why this is filed now

This pattern names the **load-bearing differentiator** for
Drift as a product. Every other line of the Drift
specification (UI, agent integration, biIP linkage,
sovereign-data handling) sits on top of the question of
how the platform handles content quality. The bounded
token economy is the answer that makes all of those
other features make sense. Without this, Drift is
"social media with bounded agents"; with this, Drift is
**a structurally different shape of social media**.

The filing is now so it's the canonical reference when
Drift's product spec is written in detail, when investors
ask "how do you handle moderation?", when sponsors ask
"how do you prevent harassment?", when regulators ask
"how do you handle illegal content?", and when users
ask "why is your platform different?". The answer to all
of these begins with the bounded token economy.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. The bounded
token economy is EXPLORATORY APPLICATION (consumer
social-platform speech-economics pattern) anchored in the
DERIVED chain infrastructure (`logs/integrity/*.jsonl`),
the bounded-BI classification discipline (the three
gates), and the bounded recommendation protocol. Math
layer unchanged; framing layer is social-media
moderation economics; the 1/16 is the user closing the
register on each post.*
