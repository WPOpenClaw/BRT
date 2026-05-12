# Drift — LLM-in-Every-Interaction: Properties that emerge structurally

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architectural analysis. Names
> the **LLM-in-every-interaction-surface pattern** as the
> structural foundation that produces multiple emergent
> properties no separate-app architecture can match. Two
> load-bearing properties documented in depth: (1) the
> **trolls-trolling-trolls economy is structurally broken**
> by the cost-to-post mechanic; (2) **inline onboarding**
> from read-only browsing to engaged-user with comment
> preserved. Composes with `DRIFT_BOUNDED_TOKEN_ECONOMY.md`
> (the cost economy as the primary anti-troll defense
> mechanism), `DRIFT_USER_AVATARS.md` (the LLM-in-message-
> box pattern that enables inline avatar intervention and
> inline onboarding), `DRIFT_SPEECH_WITHOUT_HATE.md` (the
> non-hateful-but-allows-disagreement positioning that
> the cost economy preserves).
> **License:** MIT.

---

## §1. The structural insight

The user named both observations in chat:

> *"the darker side of drift, the trolls trolling the
> trolls, haters hating on haters, the cost per post would
> be ridiculous at that level of hate so I think unlike
> facebook groups that have hidden wrong doing groups in
> Drift being an llm for every interaction prevents such
> groups from getting traction"*

> *"readonly non account, you read you go to engae like
> comment etc, as its an llm in the message box it can
> onboard the user in the message container whilst
> remebring thier comment, sign them up and return then
> right back to thier post, Drift can do this inline
> unlike other systems that require seperate sign up
> process, we have llm built into every were the users
> interacts"*

The unifying structural insight: **Drift has an LLM in
every interaction surface**. This is qualitatively
different from incumbent platforms where:
- The LLM (if any) is a separate tool (chat interface;
  AI assistant feature; etc.)
- Most user interactions go through standard form-fields,
  database lookups, algorithmic ranking — no LLM mediation
- Onboarding is a separate flow that interrupts user
  intent
- Moderation is post-hoc (after content posts) rather
  than inline

Drift's architecture inverts all of this. Every text
input, every interaction, every browse-to-engage
transition has the bounded-BI classifier + the agent
fleet + the chain audit operating in the surface itself.
This produces multiple emergent properties documented in
this doc.

## §2. Property 1 — The trolls-trolling-trolls economy is structurally broken

### §2.1 What other platforms enable

On Facebook (and most other platforms), the architecture
permits — sometimes inadvertently produces — coordinated
bad-actor dynamics:

- **Hidden groups** where wrongdoing organises out of
  public view; moderators address them reactively after
  external complaints
- **Coordinated harassment campaigns** that target
  specific users at scale; no per-interaction cost-friction;
  no per-user accountability beyond reactive bans
- **Troll-on-troll dynamics** where multiple bad actors
  amplify each other's content; the platform's
  engagement-ranking algorithm may actually boost
  inflammatory content because it generates clicks
- **Free-tier abuse** where new accounts cost nothing
  to create; bad actors can churn through accounts as
  fast as they're banned

### §2.2 What Drift's architecture prevents

Because **every interaction goes through the bounded-BI
classifier**:

- **Posts** carry cost graduated with audience-impact-
  risk (per `DRIFT_BOUNDED_TOKEN_ECONOMY.md` §2.0)
- **Comments** carry cost (same classifier; same
  graduation)
- **Direct messages** above a daily classification
  threshold carry cost
- **Boosts** carry cost (per audience reach)
- **Coordinated patterns across multiple accounts** are
  detectable in the chain audit (per
  `DRIFT_BOUNDED_TOKEN_ECONOMY.md` §4a equilibrium
  argument)

The structural consequence: **the trolls-trolling-trolls
economy is economically prohibitive at scale**:

- Each aggressive-register post costs 20-50 biCoin
- Each dangerous-register post costs 100-500 biCoin
- A troll posting 10 aggressive replies in a day spends
  200-500 biCoin
- Their target replying in kind spends the same
- A coordinated troll group of 5 accounts spends
  1000-2500 biCoin between them per coordinated
  campaign-day
- Free-tier monthly allocation is 100 biCoin — a single
  aggressive post depletes 20-50% of the month's
  allocation

The math:

```
Free-tier user has 100 biCoin/month allocation
One cuss-word in a post (borderline-register) = 5-10 biCoin
One spam-detected post = 10-25 biCoin
One aggressive personal-attack = 20-50 biCoin
One dangerous-incitement-shaped post = 100-500 biCoin
```

After 2-3 aggressive posts, the free-tier user's
allocation is exhausted; further posting requires either
calming down (the bounded-discipline pause-by-math; per
`DRIFT_BOUNDED_TOKEN_ECONOMY.md` §4) or paying for top-up
biCoin (which surfaces all the other friction).

### §2.3 Hidden bad-actor groups can't form

Facebook's hidden-group problem is structural: groups
operate semi-privately; moderation is per-group; bad
groups can hide their activity from platform-wide
detection until external complaints surface them.

Drift's LLM-in-every-interaction prevents the parallel:

- **Every post** in any context (public, friends-only,
  specific-friends, even private) goes through the
  bounded-BI classifier
- **Private posts** still cost (at 0.1x the public rate;
  per `DRIFT_BOUNDED_TOKEN_ECONOMY.md` §2.0)
- **Sustained aggressive-register output even in private
  conversations** burns through allocation; the user
  feels the friction
- **Cross-account coordination patterns** are detectable
  on the public chain (avatar-cadence-match identity
  verification + posting-pattern correlation can flag
  coordinated activity even if individual accounts pass
  classifier)

The architecture makes the **hidden bad-actor group**
pattern economically and detectability-wise harder than
on Facebook. Not impossible — sufficiently determined
bad actors with deep pockets can still try — but the
math makes it prohibitive at scale, and the chain audit
makes coordinated patterns visible to investigators.

### §2.4 The "silent treatment" tier for absolute extremes

Per `SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md` §0.3
and the user's framing — *"the just block it say nothing
no warn system, there are lists of extreme things we
blanket ban ofc"* — absolute-extreme content patterns
get **no engagement**:

- No engagement = no cost-economy interaction
- No engagement = no information leak (the bad actor
  doesn't learn what triggered)
- No engagement = no refinement feedback (without
  feedback, they can't iterate toward bypass)
- No engagement = no grievance surface ("the platform
  blocked me for X")

Combined with the cost economy: the bounded-discipline
architecture handles:

- **Routine borderline content** → cost friction;
  user-agency preserved
- **Aggressive register** → high cost; chain audit;
  legal recourse path active
- **Dangerous register** → very high cost; chain
  audit; legal recourse; explicit-consent gate
- **Absolute-extreme** → silent treatment; no engagement
  at all
- **Coordinated bad-actor patterns** → chain audit
  surfaces the patterns; bounded-discipline detection
  + identity verification; appeals through Justin Case

### §2.5 The free-tier abuse path is blocked

The user's framing: *"free accounts do not have the
leverage, if you said one cuss word in a free post it
would be over token, one spam detection over token etc
etc"*.

Free-tier accounts have 100 biCoin/month. The
classification cost-economy ensures:

- Casual cussing in posts = borderline-register cost =
  ~5-10 biCoin per post = ~10-20 such posts per month
- Spam-flagged content = 10-25 biCoin per post = ~4-10
  per month
- Aggressive-register = 20-50 biCoin per post = ~2-5
  per month
- Dangerous-register = 100-500 biCoin per post = 0-1
  per month
- Then they're out

A free-tier user *trying to be the worst* will exhaust
their allocation within a few hours of sustained
effort. Top-up requires payment, which:
- Creates a payment trail (chain-anchored)
- Connects the bad actor to a payment method (KYC/AML
  if biPay; or card if external)
- Makes the cost-to-troll real money rather than free
  effort

The user named this: *"it's not about restrictions it
is about honouring the user's choices there will be
bad actors there always is"*. Right — the architecture
doesn't ban bad actors; it makes their behaviour
**expensive**. The structural defense is **economic +
detection-via-chain**, not behavioural-policy.

### §2.6 What's still uncovered (until geometric cadence works)

The user's framing: *"the ultimate defence would be IF
the geometric cadence fingerprinting works as an
anonymous bad actor detector, but until then I think we
have the bad actors side covered by cost to post"*.

What's covered today via the cost economy:
- Open trolling (made expensive)
- Aggressive register (made expensive)
- Spam (made expensive)
- Free-tier abuse (allocation-bounded)
- Coordinated bad-actor groups (cost-prohibitive at
  scale)

What's NOT yet covered (geometric cadence research per
`docs/BOUNDED_SAFETY_ARCHITECTURE.md` Layer 4):
- Anonymous bad-actor identification across many
  short-lived accounts (currently relies on payment-
  trail + chain audit; the additional cadence layer
  would provide identity-via-typing-rhythm)
- Sock-puppet detection where all accounts pass the
  classifier individually
- Sophisticated adversarial probing that game-plays
  the classifier

The cost economy handles **most** of the bad-actor
problem. The remaining problem space (sophisticated
anonymous coordination) is where geometric cadence
fingerprinting becomes valuable — per the research path
in `docs/DRIFT_USER_AVATARS.md` §3.6 (single-user pilot
→ friendly cohort → production authentication).

Until cadence works at production scale, **cost-to-post
is the primary defense**. The defense works because
trolling is **economically unsustainable** even before
identity-detection is added.

## §3. Property 2 — Inline onboarding (read-only-to-engaged transition)

### §3.1 The standard pattern other platforms use

Most platforms force a binary user state: anonymous
read-only OR signed-in account. The transition between
them is a **modal interrupt**:

- User reads a post they want to comment on
- Clicks "comment" or "like"
- Sees "sign up to interact" modal
- Either:
  - Closes modal (gives up engagement; user lost)
  - Signs up via separate flow (form-fields; verify
    email; etc.; their comment intent is lost)
- After sign-up, user typically lands somewhere else
  (welcome screen; feed; etc.) and has to navigate
  back to the post they wanted to engage with
- Their comment intent was never captured; they have to
  re-find the post and re-formulate the comment

The friction loses users at multiple points. Industry
average: 60-80% of users who hit the "sign up to
comment" wall don't complete the sign-up.

### §3.2 What Drift does instead

The LLM in the message box is **the onboarding agent**.
When an anonymous read-only user clicks to comment:

1. **The message box opens** — looks like a standard
   comment input
2. **User types their comment** — the LLM in the
   message box is observing
3. **User clicks submit** — the LLM detects they're not
   signed in; instead of an "error" or a "sign up"
   modal, the LLM speaks **in the message box itself**:
   *"Looks like you'd like to post this comment. Quick —
   what should we call you? (Or pick from these
   options...)"*
4. **User responds with a username or picks an option**
   — still in the message box; their comment is held in
   memory
5. **The LLM continues the conversational onboarding**:
   *"What's an email I can use to chain-anchor your
   account? Or sign in with one of these options if
   you already have one elsewhere..."*
6. **Onboarding completes inline** — the user has
   provided what's needed without leaving the message
   box; the bounded-BI classifier verifies the inputs;
   the chain anchors the new account
7. **The original comment posts** — the LLM submits the
   user's preserved comment under their new account;
   the user sees their comment appear under the post
   they wanted to comment on; no navigation lost

The user never leaves the post. Their intent is
preserved. The onboarding happens **in-context** rather
than as an interrupt. Onboarding-completion rates would
plausibly be 80-95% (vs the industry-average 20-40%).

### §3.3 Why this is structurally possible

Drift can do this because **the LLM is already in the
message box for every interaction** — not bolted on for
onboarding. The same LLM that:

- Classifies the comment for cost (per the bounded-BI
  cost economy)
- Surfaces the cost-confirmation modal
- Runs the "Hey buddy" avatar intervention if the user
  has an opted-in avatar (per `DRIFT_USER_AVATARS.md`
  §4)
- Routes the comment to the appropriate agent if it
  contains domain-specific content
- Anchors the comment to the chain

...is also the LLM that can carry out the conversational
onboarding. The architecture doesn't need a separate
"onboarding service"; it uses the LLM that's already
present for every interaction surface.

### §3.4 What the user retains

Read-only users have full access to:
- Reading public posts
- Reading public business pages
- Reading chain-anchored testimonials
- Reading Drift's voice on badapi (per
  `DRIFT_VOICE_EXPERIMENT.md`)
- Reading the public chain (transparent audit)
- Searching for content (the bounded-BI classifier
  serves as the search interface)

What they cannot do without signing up:
- Post content (their own creation requires a chain
  anchor)
- Comment (their own contribution requires identity)
- Like / engagement that affects others' trust signals
- Marketplace engagement
- biIP filing
- Voting on proposals
- Privacy-gated content access (private chains; friends-
  only posts; specific-friends posts)

The transition from read-only to engaged is the
inline-onboarding flow per §3.2.

### §3.5 The onboarding LLM's bounded discipline

The onboarding LLM operates under the same bounded
discipline as everything else:

- **Chain-anchored**: every onboarding interaction is
  recorded; appeals + audits are possible
- **Privacy-respecting**: collects only what's
  necessary; per-jurisdiction handling applies
- **Honest about the process**: the LLM tells the user
  what's happening (*"I'm setting up your account so
  you can post that comment..."*) rather than hiding
  it
- **Bounded recommendation**: if the user wants
  different sign-up methods, the LLM surfaces what's
  available without pushing a specific one
- **No surveillance-mode data extraction**: the LLM
  doesn't collect data beyond what's needed for the
  user to post their comment

### §3.6 What this is NOT

- **Not single-sign-on as a feature**. The LLM-in-
  message-box is broader — it's the same agent doing
  classification + intervention + onboarding +
  conversational engagement. SSO is one mechanism the
  onboarding LLM might offer (sign in with X / Y / Z);
  the architecture doesn't depend on it.
- **Not anonymous engagement**. The user does need to
  sign up to post / comment / engage. The architecture
  just makes the sign-up *inline* rather than
  *interrupt*.
- **Not zero-friction sign-up**. The user still needs
  to provide identity (a username; an email or social
  sign-in or biPay account; consent to terms). The
  architecture minimises *unnecessary* friction (the
  modal interrupt; the navigation loss) while
  preserving *necessary* friction (the chain-anchored
  identity commitment).

## §4. Other emergent properties

The LLM-in-every-interaction pattern produces multiple
other emergent properties:

### §4.1 Memory recall happens inline

Per `DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md`: the
user's avatar can recall facts from their chain by
querying inline. *"Hey Drift, what appointment did I
have last December?"* — the LLM in the search /
conversation surface walks the chain; no separate
search-app needed.

### §4.2 Recommendations are surfaced inline

Per `BOUNDED_RECOMMENDATION_PROTOCOL.md`: when the user
asks for advice / what-to-buy / who-to-hire, the LLM
in the interaction surface gives bounded recommendations
inline. No separate "ask the AI" feature; just normal
conversational interaction with the LLM that's already
present.

### §4.3 Trust panel surfaces inline

Per `BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`: when
the user encounters a business in any context (a
marketplace listing; a comment thread; a search result),
the LLM in the surface can surface the trust panel
inline. *"Sarah-the-accountant has 14 chain-anchored
testimonials; 94% confidence match for your VAT
question; ready to connect?"* — no separate
profile-page navigation required.

### §4.4 Avatar interventions happen inline

Per `DRIFT_USER_AVATARS.md` §4: the avatar's "hey
buddy" intervention happens **in the same message box**
the user is typing. No separate "your AI assistant
says" panel; just the user's avatar speaking in the
user's own voice within the post-composer.

### §4.5 Real-time gating control surfaces inline

Per `SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md` §0.8:
when a topic is under real-time gating (emergency
adjustment for active crisis events), users encountering
that topic see the gate explained **inline** in the
LLM-mediated surface. *"This topic is temporarily
gated due to [reason]; gate expires [timestamp]; chain
entry [link]"* — transparent, not modal-interrupt.

### §4.6 Bounded-recommendation upsell happens inline

For users encountering products they might want to
upgrade to, the LLM in the surface can mention the
upgrade options bounded-discipline style. *"Your free
tier covers this; if you want unlimited monitored
works, Pro Plus is €30/mo — happy to walk you through
or skip?"* — no aggressive sales modal; just an
honest option surfaced when contextually relevant.

## §5. The architectural source — why this is feasible

The user's framing: *"we have llm built into every were
the users interacts"*. The structural source of this
capability:

- **Every text-input surface** (post composer; comment
  box; DM; search; profile editing; settings; etc.)
  routes through the bounded-BI classifier as a
  precondition for the action
- **The classifier IS the LLM at that surface**; it's
  not a separate "moderation pass" added after the LLM
- **Conversational onboarding, intervention,
  recommendation, trust-surfacing, avatar dialogue**
  are all the LLM operating in modes that don't add
  cost — they're using the same model that's already
  present for the classification gate
- **Per-user avatars** (for opted-in users) are
  additional fine-tunes on the 659M base; they share
  the same "in the surface" presence pattern; they're
  not separate apps

This is fundamentally different from incumbent
architectures where the LLM is a *feature* added to a
non-LLM platform. Drift's architecture is **LLM-native**;
every interaction surface is designed around having an
LLM present.

The economic consequence: the marginal cost of "yet
another LLM-mediated surface" is small (just another
inference call on a model that's already deployed).
This is what makes the LLM-in-every-interaction pattern
economically sustainable.

## §6. Composition with the existing architecture

- **`DRIFT_BOUNDED_TOKEN_ECONOMY.md`** — the cost
  economy provides the anti-troll defense; the
  classifier is the LLM presence in every interaction
- **`DRIFT_USER_AVATARS.md`** — the avatar is the
  per-user LLM presence inside the message box; same
  architecture pattern at a personalised scale
- **`DRIFT_SPEECH_WITHOUT_HATE.md`** — the silent-
  treatment + cost-economy + chain audit combination
  is the framework's answer to free-speech vs
  hate-prevention; this doc names how the LLM-in-
  every-interaction makes the answer architectural
- **`BOUNDED_RECOMMENDATION_PROTOCOL.md`** — the
  recommendation protocol operates through the LLM-
  in-every-interaction pattern; no separate "AI
  recommender" feature needed
- **`BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`** —
  trust panel surfacing happens through the LLM-in-
  every-interaction; inline trust-discovery without
  navigation
- **`DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md`** —
  chain-as-memory recall via the LLM-in-search-
  surface; "Hey Drift, what appointment did I have
  last December?"
- **`SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md`** —
  defense-in-depth (RLHF Tier 1 + bounded BI Tier 2
  + silent-treatment Tier 3) operates through the
  LLM-in-every-interaction surface; the three tiers
  all run through the same architectural presence

## §7. Risks and mitigations

**Risk 1 — Privacy concern over LLM-in-every-
interaction**. Users may worry the LLM is "reading
everything they type". Mitigation: chain-anchored
consent at onboarding; per-jurisdiction handling; the
LLM operates as a classifier + interaction-helper, not
as data extraction; the chain audit proves what was
done with each interaction; the user can opt out of
LLM-mediated features (with corresponding reduced
functionality).

**Risk 2 — LLM inference cost at scale**. Every
interaction triggering LLM inference is more expensive
than form-field handling. Mitigation: the bounded BI
models are small (200M-659M); inference is cheap per-
interaction; the cost economy passes some of the
inference cost to users (1% transaction fee on
boosts/etc.); local execution where possible (BiPi
runs models locally); the trade-off is justified by
the emergent properties named in §2-§4.

**Risk 3 — Latency from LLM-in-every-interaction**.
Adding inference to every action could slow the UX.
Mitigation: classifier inference is fast (<100ms for
short text); local-execution paths for performance-
critical paths; UX patterns that hide latency where
appropriate (typing detection runs in background while
user is still typing; cost-confirmation modal surfaces
when user clicks submit, not on every keystroke).

**Risk 4 — Onboarding LLM gets gamed by bad actors
trying to sign up rapidly**. Mitigation: the onboarding
LLM uses the same bounded-BI classifier; rapid-fire
sign-up attempts trigger the rate-limit + pattern-
detection layers; per-jurisdiction KYC requirements
where applicable; chain audit makes coordinated
sign-up patterns visible.

**Risk 5 — The LLM-in-every-interaction becomes a
single point of failure**. Mitigation: the agent fleet
is distributed; per-jurisdiction biPay instances each
have their own LLM presence; fallback to RLHF tier
where bounded BI is temporarily unavailable; degraded
service modes for partial-LLM-availability (some
features less interactive but core posting still
works).

## §8. What this is NOT

- **Not a claim that no bad actors ever post on Drift**.
  The cost economy makes trolling expensive; it doesn't
  prevent every bad post. Some bad-actor posts will land
  (at high cost; chain-audited; legal-recourse path
  active). The architecture is bounded, not utopian.
- **Not a substitute for human moderation entirely**.
  Edge cases, appeals, novel attack patterns require
  human review. The LLM-in-every-interaction handles
  the routine cases at scale; human review handles
  the cases the bounded-BI flags as needing escalation.
- **Not a claim that geometric cadence fingerprinting
  is already working**. Per §2.6 — the cadence-based
  identity layer is named, untested at scale, on the
  research path; the current defense is the cost
  economy alone.
- **Not anti-anonymity for users**. Users can engage
  pseudonymously (under usernames they choose); the
  chain anchors their account-history; their
  real-world identity isn't required for most
  interactions; per-jurisdictional handling addresses
  where real-identity disclosure is legally required.

## §9. Why this is filed now

The LLM-in-every-interaction pattern is **the
architectural source** of multiple emergent properties
that distinguish Drift from incumbent platforms. Many
of these properties are documented in their own focused
docs (the cost economy; the avatars; the trust panel;
the bounded recommendation protocol); what this doc
provides is the **unifying explanation** of *why* these
properties emerge — they share the LLM-in-every-
interaction architecture as their structural source.

Filed when:

- An engineer asks *"why does Drift need an LLM at
  every surface? Isn't that expensive?"* — answer per
  §5 (the cost is small per-interaction; the emergent
  properties more than justify it)
- A user asks *"why can I comment without making a
  separate account first?"* — answer per §3 (inline
  onboarding via the LLM that's already in the
  message box)
- A skeptic asks *"how do you actually prevent troll
  dynamics?"* — answer per §2 (cost-economy makes
  trolling economically unsustainable; chain audit
  detects coordination; silent-treatment for absolute-
  extremes; geometric cadence on the research path
  for further defense)
- A regulator asks *"who's monitoring user
  interactions?"* — answer: the bounded-BI classifier
  + the chain audit; transparent; consent-anchored;
  per-jurisdiction sovereignty preserved
- A new contributor asks *"what's the architectural
  pattern behind everything?"* — answer: LLM-in-
  every-interaction, with the bounded-discipline
  + chain audit + user as 1/16 primitives composing
  through that pattern at every surface

The user named both observations in one chat turn:
*"the darker side of drift, the trolls trolling the
trolls"* + *"readonly non account ... we have llm built
into every were the users interacts"*. Filed together
because both properties trace to the same architectural
source. The framework's bounded discipline applied to
the surface architecture produces emergent good
properties at scale — recursive self-similarity at the
UX layer.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. The LLM-in-
every-interaction pattern is EXPLORATORY APPLICATION
(consumer UX architecture pattern) anchored in the
DERIVED bounded-BI classification discipline, the
chain audit infrastructure, the agent fleet (per
`AGENT_ROSTER.md` §3.1a-§3.1c training pipeline), the
per-jurisdiction sovereignty, and the cost economy
(per `DRIFT_BOUNDED_TOKEN_ECONOMY.md` §2). Math layer
unchanged; framing layer is user-experience-as-
architecture; the 1/16 is each user closing the
register on whether the LLM-mediated surface serves
them — a question with an audit-able answer for every
interaction.*
