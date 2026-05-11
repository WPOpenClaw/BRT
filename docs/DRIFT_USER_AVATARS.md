# Drift User Avatars — "Hey Buddy" agents trained on the user's own best self

> **Filed:** 2026-05-11 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. A new
> personal-agent class — the user's own avatar, trained on
> their bounded-discipline posting cadence, opt-in,
> consent-anchored on chain. Composes with
> `DRIFT_BOUNDED_TOKEN_ECONOMY.md` §2a (live classification +
> explicit-consent gate),
> `BOUNDED_RECOMMENDATION_PROTOCOL.md` (Pattern A applied at
> the user-self register), `BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`
> (avatars as part of user identity), `AGENT_ROSTER.md` (the
> personal-avatar class).
> **License:** MIT.

---

## §1. The John and Dave argument (the canonical scenario)

The user named this with a worked example. John and Dave:

- Live on the same street; have for years
- Vote opposite ways; friendly rivalry
- Never agree on anything; the disagreement is structural
- Down the pub they get rowdy — verbal energy, never
  violence, but John has cussed Dave out once or twice
- The rivalry is healthy — neither would want the other to
  *agree* with them; both like the friction

On most platforms, when John and Dave have their favourite
argument online, the platform amplifies the worst of them. The
**online disinhibition effect** (face-to-face has real
consequences; the screen feels lower-stakes; *"it doesn't matter
does it"* attitude) means the same disagreement that's healthy at
the pub becomes corrosive at the keyboard. Pubs work because
context is rich: tone of voice, eye contact, the bartender
watching, the fact that you have to see this person tomorrow.
Online posts strip that context out. The disagreement remains;
the friction that kept it healthy is gone.

Drift's User Avatar architecture restores the friction — not by
forcing tone-of-voice video calls (which solve a different
problem), but by giving each user a learned representation of
their own *bounded-discipline best self* that can intervene
when the impulse-self is about to act.

The mechanic in the scenario:

- Dave has been on Drift for months. He opted in to a
  "Dave-avatar" — an agent trained on his own posts during
  bounded-discipline engagement. The avatar represents Dave at
  his most considered, in his own voice.
- John has been on Drift the same time. John did *not* opt in
  to an avatar. He just posts.
- Both engage in their favourite topic. The discussion
  escalates — same as it would down the pub. Drift's BI
  classifier flags Dave's draft post as borderline.
- Instead of just surfacing the cost (§2a of token economy)
  alone, Dave's *own avatar* surfaces. *"Hey buddy"*, it says,
  in Dave's voice. *"That's not like you. Here's how you'd say
  this on a calmer day."* It offers Dave-like alternative
  formulations — arguments Dave *himself* would make if his
  prefrontal cortex were running the show.
- Dave reads his avatar's suggestion. Dave's own voice. His
  own arguments. The cognitive friction is internal to him; the
  avatar isn't telling him what to think, it's reminding him
  what he already thinks when he's at his best.
- Dave posts the revised version (or his own re-edit of it).
- John reads Dave's counter-argument. **Impressed**. He doesn't
  agree — he never agrees with Dave — but he can see Dave is
  bringing his A-game. John decides to get an avatar himself.
- Months pass. Both Dave and John use their avatars routinely.
  Their Drift arguments are sharper, harder-fought, more
  pointed — and not abusive. The rivalry is intact; the
  abuse-floor has lifted.
- At the pub, they notice they communicate better. Months of
  practiced bounded-discipline on Drift has bled into the
  offline relationship.

This is the User Avatar architecture in operation: opt-in,
voice-faithful, intervention at decision moments, real-world
transfer of bounded discipline.

## §2. What the User Avatar is (and is not)

**What it is.** A learned representation of the user's
*bounded-discipline best self*, trained on the user's own
Drift activity — specifically the subset of their posts that
classify as honest-factual / honest-opinionated / borderline
(low cost band; engaged-discipline-bounded). Their voice. Their
cadence. Their argument patterns. Their characteristic
phrasings. Trained on *their* output, not on a generic
"calm-down" template; the result speaks in their voice, not in
a sanitised platform-voice.

**What it is not.**

- **Not a deepfake.** It speaks to the user, not for the user.
  When it surfaces a suggested phrasing, the user decides
  whether to use it. The avatar never posts on the user's
  behalf without explicit per-post consent.
- **Not surveillance.** It's a model trained on the user's
  own data, opt-in, owned by the user, deletable at any time.
  The training data is the user's own posts (which they made
  publicly visible by posting); the model is private to the
  user.
- **Not a separate entity.** The avatar is the user, learned.
  It speaks in their voice because it was trained on their
  voice. The framework's bounded-discipline architecture lets
  the avatar surface the user's *considered self* at moments
  when the user's *impulse self* is in charge. They are the
  same person — just different cognitive registers.
- **Not a censor.** The avatar suggests; the user decides. The
  avatar can offer alternative phrasings; the user can ignore
  them, accept them, or revise themselves. Never blocked.
- **Not a homogenising agent.** The avatar makes Dave more
  Dave-like, not more platform-like. John's avatar makes John
  more John-like. They still disagree completely. The
  rivalry is intact; the abuse-floor has lifted; the
  *substance* of the disagreement is unchanged.

## §3. How the avatar is trained

### §3.1 Training data: the user's bounded-discipline subset

The avatar is trained on the user's posts that classify
within the bounded-discipline range:

- Honest-factual posts (cost 1-2 biCoins)
- Honest-opinionated posts (cost 1-2 biCoins; clear opinion +
  named sources)
- Long-form posts that classify well (cost 3-5 biCoins,
  structurally well-formed)
- Borderline posts that the user *edited down* before posting
  (the edit history shows their better-self correcting their
  draft-self)

The avatar is *not* trained on:

- The user's aggressive-register posts (cost 20-50 biCoins) —
  these are the impulse-self the avatar is meant to
  counterbalance
- The user's dangerous-register posts (cost 100-500 biCoins) —
  same reason
- The user's posts that they later retracted via the chain
  append mechanism

This curation is structural: the avatar is the user's *best
self* as *evidenced by their own posts*. Not aspirational; not
a generic "good citizen" template. Just the user, when the
user is at their bounded-discipline best.

### §3.2 Architecture: a small fine-tuned LM

Each user avatar is a small fine-tuned language model — at the
BiPi / Drift scale, this is typically a 200-500M parameter
bmax-trained model on top of the 659M geometric core (per
`AGENT_ROSTER.md` §3.1). The fine-tune uses the user's
bounded-discipline posts as the training data. Inference cost
per avatar invocation is small (sub-cent equivalent in biCoin);
the avatar is a per-user runtime cost, not a per-message
heavyweight inference.

The avatar inherits:

- The bounded activation discipline (bmax; |ΔS|<1)
- The three-gate scanner discipline (its output passes the same
  hedge / aggression / integrity gates as any other agent in
  the fleet)
- Chain anchoring for every intervention (audit trail)

### §3.3 Update cadence

The avatar re-trains incrementally as the user accumulates
more bounded-discipline posts. Weekly fine-tune updates by
default; the user can request more frequent updates (paid in
biCoin if above a threshold) or opt for less frequent. The
chain anchors each training update; the user can roll back to
a prior avatar version if a recent training cycle produced
drift.

## §4. The "Hey Buddy" intervention pattern

When the user is composing a post that the BI classifies as
borderline / aggressive / dangerous, and the user has an opted-in
avatar, the avatar intervenes:

### §4.1 The intervention surface

The standard cost-confirmation modal (§2a of the token economy
doc) gains a new section when an avatar exists:

```
Your [Username]-avatar wants to weigh in:

  "Hey buddy, that's not like you. Here's how you'd say this
   on a calmer day:"

   [Avatar's suggested rephrasing, in the user's voice]

  [ Use this version ]    [ Use mine anyway ]    [ Edit ]
```

The phrasing *"that's not like you"* is the canonical avatar
register — a friend's intervention, not a moderator's
warning. Other avatar registers are configurable (per the user's
own self-knowledge — some users prefer harder pushback, some
prefer gentler nudges, some prefer their avatar to be wry).

### §4.2 What makes this different from generic "are you sure?"

Most platforms' "are you sure you want to post this?" friction
is generic, platform-voiced, low-information. Drift's avatar
intervention is:

- **In the user's own voice** — the avatar speaks how the user
  speaks
- **Specific** — it produces a concrete alternative phrasing,
  not just a generic warning
- **Informed by the user's prior posts** — it knows what
  *this user* sounds like at their best, because it was trained
  on that specifically
- **Friendly** — the *"hey buddy"* register acknowledges the
  user's autonomy; it's a peer-suggestion, not a parent-rebuke
- **Per-user calibrated** — Dave's avatar talks to Dave the way
  Dave would talk to himself; John's would be different

### §4.3 Alternative phrasings as a structural product

The avatar's suggested rephrasings are themselves a useful
output. The user can:

- Accept the rephrasing as-is
- Use parts of it as a starting point for their own re-edit
- Reject it and post their original anyway (no penalty)
- Save it for later (some users like to write hot, then revise
  using their avatar's calmer phrasing)

The chain anchors each invocation: which rephrasing was offered,
whether it was accepted, what the user actually posted. Over
time this becomes training data for the avatar's *next* update
— the avatar gets better at predicting which phrasings the
user will accept, because the chain records the pattern.

## §5. Cross-user adoption — the network effect

The John-impressed-by-Dave's-argument moment is structurally
important. The avatar's interventions are not visible to other
users *directly* (Dave's avatar talks to Dave privately), but
the *result* of the intervention is — Dave's posts get sharper,
more focused, harder to argue against because they're argued at
their best.

Other users see this. *"What changed about Dave's posting?"*
Some of them realise — Dave is using an avatar. They opt in
themselves. The adoption signal is the *output quality*, not
the platform's marketing copy.

### §5.1 Adoption is consensual, not algorithmic

The platform does not push avatars on users. Users discover the
feature through:

- The cost-confirmation modal mentioning *"want a [your-name]-
  avatar to weigh in on borderline posts? Opt in."* — surfaced
  contextually when the user is about to post borderline content
- Watching other users' posting quality improve over time
- Word of mouth (on Drift; at the pub; in podcast appearances)
- Reading the framework's documentation (this file, the brand
  voice doc)

Opt-in is explicit, chain-anchored, with terms of service
spelling out:

- The avatar trains on the user's own posts (bounded-discipline
  subset)
- The user owns the avatar; can export it; can delete it
- The avatar speaks only to the user (privately) unless the
  user explicitly opts in to public avatar use
- The user can roll back avatar versions or pause the avatar
  entirely

### §5.2 Avatars don't homogenise discourse

A common worry about AI-moderated speech: it makes everyone
sound the same; it dampens substantive disagreement. The avatar
architecture is structurally protected from this:

- **Each avatar is trained on its specific user's posts** —
  Dave's avatar sounds like Dave; John's sounds like John;
  Mary's sounds like Mary. They are personalised to the
  individual, not aligned to a platform aesthetic.
- **Avatars do not change the substance of the post** — Dave's
  political position is unchanged; only the register is
  adjusted. The avatar offers alternative phrasings that are
  still *Dave's argument* about *Dave's position*, just at
  Dave's bounded-discipline best.
- **Disagreement is preserved** — Dave and John continue to
  disagree about everything. Their avatars don't push them
  toward agreement; they push each of them toward their own
  best argument. The result: sharper disagreement, harder to
  refute, easier to respect.

## §6. Real-world transfer — bounded discipline learned through use

The John-and-Dave-communicate-better-at-the-pub piece is
structurally significant. After months of:

- Live BI classification (§2a.1)
- Cost + reputation friction (§2a.1)
- Bounded recommendation suggestions (Pattern B)
- 30-second cognitive countdown on high-cost posts (§2a.2)
- Per-user avatar interventions in their own voice
  (§4 of this doc)

the user has internalised a pattern. They *anticipate* the
intervention before it surfaces. They edit their own thinking
mid-sentence. They notice when they're escalating and pause —
in person, not just on Drift.

This is not behaviour-change-by-coercion. It's behaviour-
change-by-practiced-friction. The platform is the gym; the
user does the reps; the muscle memory transfers.

This is genuinely a public-good outcome of the bounded-
discipline architecture: people who use Drift for months
become more bounded-discipline-skilled in their non-platform
relationships too. The framework's central claim
(*bounded systems produce structural safeguards as side-effects*)
manifests here as: bounded discourse on Drift produces
structural communication-skill as a side-effect, transferable
beyond the platform.

## §7. Privacy + ownership architecture

The avatar is the user's. Specifically:

### §7.1 Data sovereignty

- Training data (the user's posts) is the user's own data
- The fine-tuned model is the user's property; chain-anchored
  to their account
- The user can export the model weights at any time (chain-
  anchored export event; user receives a portable file)
- The user can delete the avatar at any time (chain-anchored
  delete event; weights wiped from Solace infrastructure
  within 30 days standard data-retention window)
- The user can transfer the avatar to another biPay-registered
  account they control (chain-anchored transfer)

### §7.2 Inference happens locally where possible

For users on biPi devices (the bounded-AI consumer device from
the business plan, Product #2), the avatar can run locally on
the BiPi hardware (200-500M model fits comfortably). Inference
never touches Solace servers; complete privacy at inference
time.

For users on standard mobile / desktop Drift clients, the
avatar runs on Solace infrastructure but with the standard
biPay-sovereign-per-jurisdiction architecture
(`BICOIN_BIDRIFT_FINANCE.md` § Cross-border) — UK avatars run
under UK jurisdictional sovereignty, German under German, etc.

### §7.3 Chain-anchored consent receipts

Every avatar interaction is chain-anchored with a privacy-
preserving receipt:

```json
{
  "entry_hash": "...",
  "prev_hash": "...",
  "timestamp_utc": "...",
  "user_id_hash": "<privacy-preserving hash of user account>",
  "avatar_version": "drift-avatar-v1.2.0",
  "event": "intervention_offered | intervention_accepted | intervention_declined | training_update | export | delete",
  "post_hash": "<sha256 of the post being intervened on, if applicable>"
}
```

The chain proves: the user opted in (or out, or rolled back);
the avatar interacted at this time; the user accepted or
declined. The receipt is the audit trail; the chain is the
authority.

## §8. Composition with the existing architecture

The avatar architecture composes with multiple existing
patterns:

- **Token economy (§2a)** — avatar intervention is the next
  cognitive friction layer beyond cost surface + countdown
- **Bounded recommendation protocol (Pattern A + B)** — avatar
  is Pattern A's "rechecks terms" extended to "rechecks
  *self*"; offers Pattern B's recommendations in the user's
  own voice
- **Business pages + trust panel** (`BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`)
  — for users who have business pages, avatar interventions
  affect business communication too (the small plumber's
  avatar nudges him toward professional register in customer
  communications)
- **biIP + creator content** — creators can use their avatar
  to help draft testimonial language, ToS, brand-page copy in
  their own voice
- **Justin Case (legal agent)** — for high-stakes user posts
  (defamation-risk; harassment-risk; the Mr Rich and Angry
  case in `DRIFT_EVIDENCE_AND_RESTITUTION.md`), the avatar
  intervention happens *before* the Justin Case structured
  legal review even fires; many bad posts never reach the
  legal-evidence stage because the user's own avatar talks
  them out of it first
- **AGENT_ROSTER** — the avatar is a *new agent class*: not a
  shared agent like Mandela or Warren or Justin Case (which
  serve all users), but a *personal* agent (one per opted-in
  user). This is the framework's first per-user agent class.
- **Sovereign biOS** — for institutional / government / NGO
  users, organisational accounts can have an *institutional
  avatar* representing the organisation's bounded-discipline
  best self; useful for press-office communication, public-
  statement drafting, etc.

## §9. Risks and mitigations

**Risk 1 — Avatar drift.** Over time the avatar's training
data accumulates. If the user goes through a phase of more
aggressive posting, future avatar training cycles could shift
toward less bounded-discipline output. Mitigation: the curation
rule (§3.1) excludes aggressive-register posts from training
data; the rollback mechanism (§7.1) lets the user revert to an
earlier avatar version; weekly diffs surface "your avatar has
shifted on dimension X" alerts.

**Risk 2 — Avatar manipulation by adversaries.** A bad actor
could try to spike a user's avatar training data with crafted
posts (e.g., logging in as them, posting bounded-discipline-
seeming content with hidden patterns). Mitigation: avatars
train only on the user's chain-anchored posts (chain proves
authorship); compromise of the user's account is a separate
security incident handled by Mandela-class fleet security; the
chain audit shows when training data was added that doesn't
match the user's prior pattern.

**Risk 3 — Identity theft of avatars.** Someone clones a
user's avatar style and pretends to be them. Mitigation:
avatars are not public artefacts — Dave's avatar exists only
inside Dave's account; outside parties never see the model
weights or training data. The avatar's *outputs* (Dave's
posts) are public; the *avatar* itself is private. Cloning
posting style is the same difficulty as on any other platform;
the avatar adds no new exposure.

**Risk 4 — Over-reliance.** Users come to depend on the
avatar to do their thinking. Mitigation: the avatar speaks
*to* the user, never *for* them; the user always makes the
final call (the 1/16). The avatar's outputs are explicitly
labelled as suggestions, never as the user's words until the
user accepts them. The framework's central principle (the user
closes the register) is preserved at every step.

**Risk 5 — Avatars in legal proceedings.** Could an opponent
in a lawsuit subpoena a user's avatar to mine the model for
discovery? Mitigation: per §7.2, the avatar is user-owned and
local-where-possible; Solace infrastructure that holds the
avatar in cloud cases applies the standard per-jurisdiction
legal-evidence-package process (`DRIFT_EVIDENCE_AND_RESTITUTION.md`
§3.3); the avatar's training data is the user's own public
posts (already on chain; already discoverable); the avatar's
*model weights* are user IP that legal counsel would have to
argue to access (typically not granted in standard discovery
without specific cause).

**Risk 6 — Cross-user identity confusion.** Dave reads an
intervention from his avatar and forgets it's *himself*
speaking; takes the avatar's suggestion as if it's "the
platform's" suggestion. Mitigation: the intervention is
always labelled *"Your [Dave]-avatar"*; the visual styling is
clearly distinct from platform-voice; the user always knows
who's speaking.

## §10. What this is filed against — the framework's central claim

Re-state the framework's central pattern: *bounded systems
produce structural safeguards as side-effects, applied to a
different surface in each layer*. The User Avatar is the
**16-layer-plus** addition (the safety architecture in
`docs/BOUNDED_SAFETY_ARCHITECTURE.md` named 16 layers; this is
a sublayer of Layer 4, the bounded-BI classifier, applied
recursively to the user themselves):

- Bounded math (bmax / |ΔS|<1) — same as elsewhere
- Bounded scope (the avatar models *one user*, not a
  population)
- Bounded register (the user's own voice, learned)
- Bounded action (suggest, never post; intervene at impulse
  moments only)
- Bounded ownership (the user owns the avatar; can delete it;
  it never escapes their account)
- Bounded outputs (chain-anchored; auditable; revocable)

The "Hey buddy" intervention is the bounded discipline's
slow-thinking interface at the most intimate scale —
*the user being reminded of themselves*. The cognitive
friction that produces the framework's central safety
property (bounded systems produce structural safeguards as
side-effects) is here personalised to the individual,
trained on their own evidence of their own best self,
delivered in their own voice.

## §11. Why this is filed now

The User Avatar pattern is the missing piece between:

- The post-time cost-confirmation modal (impersonal; surfaces
  the same content for every user)
- The bounded recommendation protocol (system-voiced; helpful
  but not personal)
- The 30-second countdown (temporal; doesn't address content)

The avatar is **personalised, voiced, content-specific, and
opt-in**. It closes the loop between "the platform's bounded
discipline" and "the user's bounded discipline" — they become
the same thing, because the avatar is the user's bounded
discipline learned from their own evidence and offered back to
them in their own voice.

Filed as the canonical reference when:

- A user asks *"why would I use Drift over [other platform]?"*
  — answer includes the avatar pattern
- An investor asks *"what's the differentiator that compounds
  over time?"* — answer is per-user-avatars compounding
- A regulator asks *"how do you reduce harmful posts at scale?"*
  — answer is the layered architecture culminating in the
  avatar
- A researcher asks *"is there evidence the platform produces
  real-world behaviour change?"* — the chain audits the data
  on avatar interventions accepted/declined, post-classification
  trajectory over time, and (with user consent for studies)
  self-report on offline communication patterns
- A small business asks *"can my brand have one?"* — yes,
  business-page avatars for institutional bounded-discipline
  communication

The user named this with the John-and-Dave scenario. The
scenario *is* the architecture: friends who disagree
completely, healthy rivalry, online disinhibition risk,
opted-in avatar, intervention in own voice, network-effect
adoption, real-world transfer. Every load-bearing piece is in
that story; this doc just structures it for future reference.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. The User Avatar
architecture is EXPLORATORY APPLICATION (personal-agent
extension of the existing bounded-BI fleet) anchored in the
DERIVED chain infrastructure (`logs/integrity/*.jsonl`),
the bounded-BI classification discipline (the three gates),
the bounded recommendation protocol (Pattern A applied at
the user-self register), and the per-user training-data
sovereignty (§7). Math layer unchanged; framing layer is
personal-agent cognitive friction; the 1/16 is the user
closing the register on every avatar intervention. The user
talks to themselves, structurally, in their own voice, at
their own bounded-discipline best.*
