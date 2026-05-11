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

### §3.4 Onboarding: "Would you like to be remembered?"

The opt-in question at account creation is framed not as a
technical-feature pitch but as a **legacy-preservation
invitation** (matching the consent UX pattern in
`AGENT_ROSTER.md` §2.12). The canonical wording:

> *"Would you like Drift to learn how you communicate over
> time? Your avatar — trained on your own bounded-discipline
> posts, in your own voice — can help you write at your best
> on hard days, and (if you choose) be remembered the way you
> wrote when you were here. Opt-in is reversible at any time;
> your data stays yours."*

This is the same legacy-preservation framing as the historical-
figure agent class (the Britannica-as-agents pattern, Product
#13). The user is invited to author *themselves* on the chain
— their bounded-discipline best self, preserved as a model
they own, in their own voice, deletable but not silently
modifiable. The framing matters: people opt in to *being
known* more readily than they opt in to *being analysed*.

Concrete onboarding flow:

1. New user creates Drift account (any tier)
2. Standard onboarding completes (profile, privacy preferences,
   biCoin allocation)
3. **Opt-in screen** appears (skippable; default-off):
   the legacy-preservation invitation, the consent terms (chain-
   anchored), the privacy notes (model is yours; deletable;
   transferable), the explicit Yes/No/Maybe-later buttons
4. If Yes: avatar training begins as the user accumulates
   posts. First avatar version becomes available at ~20-30
   bounded-discipline posts (enough signal for a non-trivial
   model).
5. If No or Maybe-later: opt-in surface reappears periodically
   in non-intrusive form (e.g., in the cost-confirmation modal
   when the user has had a few borderline posts: *"want a
   [name]-avatar to weigh in?"*)

The chain anchors the opt-in / opt-out event as a consent
receipt the user can later cite.

### §3.5 Active training option — progress bar + direct dialogue

Users who want their avatar to develop faster can engage
actively rather than waiting for passive learning to
accumulate. The active-training surface offers:

- **Progress bar**: visualises avatar maturity on dimensions
  the user cares about (voice match: 38% → 62% → 81%; argument
  pattern recognition: ...; intervention accuracy: ...). The
  bar is calibrated against the user's own validation set —
  the user can rate sample avatar outputs as "sounds like me" /
  "doesn't sound like me" / "needs more like this".
- **Direct dialogue**: a chat interface where the user talks
  to their avatar, gives feedback on its responses, and
  effectively teaches it (or rather: provides more bounded-
  discipline samples in conversational register). Optional;
  some users prefer passive learning.
- **Sample reviews**: weekly digest of the avatar's most
  interesting suggested interventions; user marks helpful /
  not-helpful / would-have-said-it-differently. Each mark
  becomes training signal for the next cycle.
- **Specific scenario training**: the user can prime the
  avatar on specific topics where their voice matters most
  (their professional domain, their political positions on
  named issues, their family-context register). Optional.

Each interaction is chain-anchored (per §7.3) and contributes
to the next training cycle. The chain audit shows how the
avatar matured — useful both for the user (rollback decisions)
and for the eventual research path (§3.6).

### §3.6 The geometric-fingerprint research bridge

The User Avatar architecture is — among other things — the
**data and consent infrastructure** needed to make Layer 5 of
the safety architecture (geometric fingerprint via cadence) a
testable research path rather than a theoretical hope.

Per `docs/BOUNDED_SAFETY_ARCHITECTURE.md`, Layer 5 is listed
as *"untested entirely"*: the conjecture that a user's
typing-and-posting cadence produces a forensically reliable
fingerprint distinguishable from impersonation. The conjecture
is plausible — Claude and other frontier models can already
discriminate authorship from samples ("with enough samples of
my text Claude could easily tell if it was me or not", per
the user) — but the framework had no consent-anchored data
infrastructure to test the conjecture at scale without
violating privacy norms.

The User Avatar provides exactly that infrastructure:

- **The opted-in user has explicitly consented** to their
  bounded-discipline posts being used to train a model of
  their patterns
- **The training data is curated** (the bounded-discipline
  subset) — a clean, well-labelled corpus per user
- **The chain audits** every interaction, every training
  cycle, every avatar version
- **The user owns the data** — they can withdraw at any
  time, with chain-anchored proof of the withdrawal

This means the geometric-fingerprint research can proceed
ethically:

1. **Single-user pilot** (the user noted *"I can test that
   on me a single user and will in the future"*). Test
   whether the avatar's training corpus is sufficient to
   distinguish the user's authentic posts from synthesized
   imitation. Single subject; informed consent (the user is
   the researcher); zero privacy impact.
2. **Friendly cohort** (researchers, framework collaborators,
   the cross-substrate review participants) — opt-in cohort
   for the next-stage pilot. Each consents explicitly to
   their avatar data being used for fingerprint research
   beyond their own avatar's own intervention use.
3. **Open research deployment** — once technique is validated
   on the pilot cohort, broader deployment with opt-in
   per-user research-participation flag in the onboarding
   surface (separate from the avatar opt-in itself).
4. **Production fingerprint authentication** — only after
   research validates the technique at confidence levels
   comparable to or better than existing biometric
   authentication. Then offered as an opt-in account
   security feature: *"want Drift to confirm posts are
   actually you, based on cadence?"*

The forensic strength of typing cadence is well-established
in adjacent fields (forensic linguistics, stylometry); the
contribution of this architecture is **the consent-anchored
data infrastructure** that makes the research ethical at
scale. The framework's bounded-discipline pattern is the
research enabler: people who would refuse blanket-surveillance
biometrics will opt in to a *consented, owned, deletable,
chain-anchored* model of themselves that they get something
out of (the avatar's interventions) regardless of the research
output.

**Voice cadence as future extension**. The user noted *"voice
cadence is much more reliable than typing but typing is also
very forensic"*. When Drift adds voice posts (a future
product), the avatar architecture extends naturally to voice:
the avatar can be trained on the user's voice patterns,
intonation cadence, sentence structure under various emotional
registers. Voice fingerprinting is structurally stronger than
text fingerprinting at the cost of more invasive data
collection; the same consent-anchored architecture handles
both. Voice cadence is not part of Drift v1; the data
infrastructure for it is in place via the avatar pattern
should the framework decide to extend.

**Single-user pilot status (the user's note)**. The user
intends to run the first pilot on themselves, comparing their
own authenticated posts against synthesized imitation under
controlled conditions. This is the standard self-experimentation
research path (per the framework's broader pattern of "the
researcher tests on themselves first"); chain-anchored;
publishable as a single-subject case study once data
accumulates. Filed here as the canonical first step toward
Layer 5 closure.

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

## §4a. Voice-first interaction and the personal-assistant evolution

The avatar described in §1-§4 is text-mode: it surfaces
suggested phrasings in the cost-confirmation modal, the user
reads them, accepts or rejects. That's the entry mode. Over
months, the relationship between the user and their avatar
deepens, and the avatar's role evolves — not as a deliberate
feature-flip, but as the natural consequence of repeated
useful interaction.

### §4a.1 Voice as primary interaction mode

When Drift adds voice (Phase 2+ of the platform; voice STT/TTS
models per `docs/TODO-deployment-architecture.md` Models 6+7
exist in the architecture roadmap), the avatar gains a voice
interface. The user can speak to their avatar and the avatar
speaks back. The text-mode intervention surface still exists,
but voice becomes the *primary* interaction for most uses.

This matters structurally. Voice interaction is:
- **Lower-friction** — less effort than typing, especially for
  exploratory queries ("hey, did I sound off about X earlier?")
- **More natural for self-conversation** — talking to your
  avatar feels more like thinking out loud than reading suggested
  text
- **Faster** — for short interactions the voice round-trip is
  quicker than typing-and-reading
- **Mobile-friendly** — works while walking, driving (passenger
  mode), in the kitchen, on a run

The avatar's voice can be:
- **The user's own learned voice** — sampled from the user's
  voice posts (when voice is added to Drift) or from explicit
  voice samples the user provides. Speaking *in their own
  voice*. The "your considered self speaking to you in your
  voice" pattern made literal.
- **A chosen voice** — for users who find their own voice
  uncomfortable to listen to (a common enough experience),
  the avatar can use a chosen voice from a library or a
  cloned voice the user owns rights to. Same model, different
  TTS layer.
- **A shifted voice** — the user's own voice but pitched /
  paced / register-shifted for clarity (older listeners; ESL
  users; specific contexts). User-controlled.

### §4a.2 Personality customization (humor, register, formality)

The avatar's *output content* is calibrated to the user's
bounded-discipline best self (§3.1). The avatar's *delivery
register* is separately customizable. Users can tune:

- **Humor**: dry / witty / earnest / no-humor — the avatar
  uses the user's humor patterns from their posts as the
  training base, but the dial controls how much humor surfaces
  in interventions vs. quick-PA tasks
- **Formality**: matches the channel — more formal for
  business-page contexts, more casual for personal posts
- **Directness**: how blunt the "hey buddy" interventions
  should be (some users want hard pushback; others want
  gentle nudges)
- **Verbosity**: short responses vs. expansive ones
- **Cadence**: when to interject (proactive) vs. respond-only
  (reactive)

Each setting is opt-in, persistent per-user, chain-anchored.
Settings can be changed any time; the avatar adapts without
re-training (these are inference-time parameters, not weight
adjustments).

### §4a.3 The personal-assistant maturity arc

The avatar's role evolves over the user's tenure on Drift:

- **Month 1 — Intervention tool**: avatar surfaces in cost-
  confirmation modal at impulse moments only. User mostly
  ignores it.
- **Month 3 — Drafting helper**: user starts using avatar
  proactively for drafting hard-to-phrase posts. Avatar is
  trusted-enough-to-consult.
- **Month 6 — Conversational companion**: user talks to
  avatar conversationally — quick questions, sanity-checks,
  "how would I phrase this?", "what's my pattern on topic
  X?". Voice interaction becomes primary. **Chain-as-
  memory recall surfaces here** — the user can ask *"what
  appointment did I have last December?"*, *"pull up my
  song from last summer"*, *"what was the chain certificate
  for my brand registration?"*; the avatar queries the
  user's chain segment (private + public posts; biIP
  entries; marketplace history; everything anchored) and
  returns the answer. The "calendar isn't an app, it's
  already built in" insight made operational. See
  `docs/DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md` §6 for
  the full memory-interface flow.
- **Month 12 — Personal assistant**: avatar handles
  scheduling adjacent to Drift conversations, drafts
  responses for the user's approval, summarises threads,
  surfaces patterns ("you've been engaging more with topic
  Y; want me to alert you when new posts on Y appear?").
  Routes legal-shaped questions to Justin Case
  (`AGENT_ROSTER.md` §2.2) with structured handoff;
  routes accounting / financial questions to Warren
  (§2.8); helps draft documents and worksheets in the
  user's voice; helps submit prior-art entries on biIP
  (`biIP_BOUNDED_INTELLECTUAL_PROPERTY.md`); assists with
  community-vote participation on Drift platform
  improvements (`DRIFT_COMMUNITY_VOTING.md`) — *"there's
  a proposal in your interest area; want me to summarise
  the discussion before you vote?"*. When the question
  is too case-specific for a bounded agent (Warren /
  Justin Case / Teresa Green / etc.), the avatar routes
  to the **professional-services marketplace**
  (`DRIFT_PROFESSIONAL_SERVICES_MARKETPLACE.md`) —
  surfaces verified Drift-using professionals who are
  online now, with chain-anchored trust metrics and %
  confidence per match, in the user's voice with honest
  opinion attached.
- **Year 2+ — Embedded personal-thinking partner**: the
  avatar is woven into the user's daily decision-making,
  always opt-in per-interaction, always at the user's pace.

The user doesn't wake up one day and decide *"I'm now using
an AI personal assistant"* — that commitment-framing is
exactly what makes most AI assistant products feel
intimidating to adopt. Drift's avatar *grows into the role*
by being repeatedly useful for one more thing at a time. The
PA isn't a feature you turn on; it's a relationship you
develop. The user looks back at month 12 and realises *they
have one*, because of how much they're using it.

### §4a.4 "Becomes you without noticing" — the gradual transition pattern

The user's framing: *"your virtual you becomes you as a
personal assistant without the user even noticing"*. This is
structurally elegant for three reasons:

1. **Adoption friction is zero at each step**. No moment of
   "now I'm committing to AI assistant adoption" — each
   incremental use is a small natural step from the previous
   one. The user opts in to one more thing at a time.
2. **Voice fidelity compounds**. Each interaction adds to
   the avatar's training corpus (per §3.3 update cadence).
   By the time the avatar is in PA mode, it has months of
   the user's bounded-discipline output to draw on. The
   voice match is high not because the architecture
   demanded it but because the data accumulated to it.
3. **The user retains agency at every step**. Each new use
   case is opt-in via the same consent UX as the original
   avatar opt-in (per §3.4). The user can pause the avatar,
   roll back versions, delete it entirely. The PA is not an
   irrevocable commitment.

This is the framework's bounded discipline applied to the
*temporal* dimension: bounded growth in the user-avatar
relationship, where each step preserves user agency and
demonstrates value before the next step is offered. The
emergent PA is a side-effect of the bounded-discipline
architecture, not a separately-designed product line.

### §4a.5 Local-first execution (privacy + the BiPi pathway)

Voice interaction at PA scale generates more data than text-
only avatars (audio bandwidth >> text bandwidth). The
framework's per-jurisdiction handling
(`BICOIN_BIDRIFT_FINANCE.md` § Cross-border) addresses the
regulatory side, but the privacy story is strengthened by
**local-first execution**:

- **BiPi (Product #2, $75 bounded-AI consumer device)** runs
  the 200-500M avatar locally. Voice STT/TTS run on-device
  (small models; per
  `docs/TODO-deployment-architecture.md` Models 6/7 ~0.4 GB
  each). Audio never leaves the device unless the user
  explicitly posts a voice message to Drift.
- **Mobile/desktop Drift clients** can run the avatar in
  cloud mode by default with explicit option to download
  the model to local-only-mode for users who prefer
  zero-cloud-execution.
- **Voice-clone protection**: the user's voice samples used
  for avatar voice training never leave their device (BiPi
  mode) or are encrypted in transit to a per-jurisdiction
  inference endpoint and deleted after avatar training
  (cloud mode). The model weights — which encode the voice
  — are user-owned and exportable; the *training audio* is
  destroyed after use.
- **Voice-cloning misuse protection** (next section): the
  avatar's voice output is chain-anchored with cryptographic
  watermarking so that any malicious recapture-and-use of
  the avatar's voice is detectable.

The structural point: Drift's avatar architecture is the
first widely-deployable personal assistant where the user's
voice and voice-derived data stays on their own hardware by
default. BiPi is the hardware that makes this possible at
$75 BOM. The framework's pieces — bounded BI architecture +
small fine-tuned models + BiPi consumer device + biCoin
settlement layer — compose into a privacy-by-default PA in
a way no current incumbent has.

### §4a.6 Voice-cloning misuse protection

If the avatar speaks in the user's voice, voice cloning is
a meaningful attack surface. Mitigations:

- **Cryptographic watermarking**: avatar voice outputs carry
  an inaudible watermark per the chain entry. The
  watermark is recoverable from any sufficiently long audio
  sample. Anyone can verify "did this audio come from a
  Drift avatar?" against the chain.
- **Voice-clone detection cooperative**: Drift cooperates
  with voice-deepfake detection initiatives (industry
  groups, regulators) by exposing a query API: *"is this
  voice sample a Drift avatar output?"* with chain entry
  reference. Watermarked Drift voice → known. Cloned voice
  without watermark → known unknown. Authentic non-Drift
  user voice → also known unknown. The architecture supports
  the wider deepfake-detection ecosystem.
- **User-side detection**: the user can listen to a sample
  and Drift queries the chain on their behalf: *"is this
  me? If yes, when did I record it?"*
- **Chain-anchored revocation**: if a user discovers
  unauthorized voice use, the chain entry showing original
  authorized use becomes legal evidence (per
  `DRIFT_EVIDENCE_AND_RESTITUTION.md` for the chain-as-
  evidence pattern).

The avatar's voice is the user's IP; the chain authenticates
it; misuse is detectable and provable.

### §4a.7 Cross-user PA interactions — the "Hey Dave" worked example

When the avatar is in PA mode (Month 6+ of the maturity arc),
the user's queries routinely cross into the friends-graph.
Privacy preservation here is structural, not bolted on — each
user's profile data lives behind their own privacy settings;
the avatar acts on behalf of its user *within that user's
permissions*, not as a privacy-piercing tool.

A worked example (the user's framing in chat):

> Dave (to his avatar): *"Hey Dave, what's John's phone
> number?"*
>
> Avatar: *"One sec Dave. John has it listed on his profile
> for friends only ;) — it's [number]."*

What's happening structurally:

1. **The avatar uses Dave's own name** — *"One sec Dave"*. The
   user-talking-to-themselves pattern in literal form. The
   wink ";)" captures Dave's own casual register, learned
   from his bounded-discipline post corpus (§4a.2 personality
   customization made operational).
2. **The friends-graph is queried subject to John's privacy
   settings** — John has marked his phone number
   *friends-only-visible*. Dave is in John's friends list. The
   number is therefore retrievable by Dave's avatar acting on
   Dave's behalf. If Dave were not in John's friends, the
   avatar would say *"John has his number set friends-only and
   you're not in his friends list; want me to ask if he'd
   share?"*.
3. **The privacy gate is structural** — Drift profile data
   has per-field privacy settings (public / friends-only /
   specific-friends / private). The avatar respects them by
   construction; it does not have a privileged path that
   bypasses user privacy.
4. **The avatar does not phone John on Dave's behalf without
   confirmation** — it surfaces the number; Dave decides
   whether to call.

Async messaging when target is offline:

> Dave: *"Hey, call Dave."*
> (referring to another user named Dave; the avatar
> disambiguates from context or asks)
>
> Avatar: *"Dave is offline right now. I'll leave him a
> message to call you. Anything specific, or should I say
> call?"*

Three patterns operating here:

1. **Async cross-avatar messaging**: Dave's avatar can leave
   a message in other-Dave's notification queue (or
   directly with other-Dave's avatar if other-Dave has opted
   in to cross-avatar comms). The message is chain-anchored.
   Other-Dave gets it when he comes online.
2. **Default-with-confirmation pattern**: avatar suggests the
   most likely action (*"or should I say call?"*) but doesn't
   commit. User confirms or specifies. This is Pattern A
   (BOUNDED_RECOMMENDATION_PROTOCOL agent rechecks terms)
   recursively applied to the PA register.
3. **User's casual register preserved**: *"I'll leave him a
   message to call you"* — natural conversational tone,
   learned from Dave's own posting cadence. Not
   business-formal, not robotic-helper, just Dave-talking-to-
   Dave register.

### §4a.7.1 Why the privacy architecture works here

The avatar's privacy preservation across users is structural
because:

- **Each user owns their profile data**: per `BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`,
  profile fields have user-controlled privacy settings.
- **The avatar acts under user identity**: Dave's avatar has
  exactly Dave's permissions, no more, no less.
- **The friends-graph is the access-control layer**: John's
  *friends-only* fields are visible to Dave's avatar because
  Dave is in John's friends; visible to Mary's avatar only if
  Mary is also in John's friends.
- **The chain audits every cross-user query**: if Dave's
  avatar queries John's profile, that query is chain-anchored
  (privacy-preserving: user_id_hash + field_class +
  privacy_gate_passed/not). John can see who's queried his
  data in his audit log.
- **Consent at the field level, not the user level**: John
  controls per-field who sees what. Phone number to friends;
  political views to specific-friends; address to private.
  The avatar respects this granularity.

This is the structural-trust architecture (per
`BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`) applied to PA
interactions: trust is configured per field per user; avatars
operate within that configuration; the chain audits. No
piercing-privacy fast paths; no surveillance-mode override;
no platform-level access to user data the user hasn't opted
to share.

### §4a.7.2 The compositional pattern

The "Hey Dave" example shows the avatar acting as:

- **Per-user PA** (the avatar is Dave's, not the platform's)
- **Privacy-respecting query agent** (queries other users'
  data only within their privacy permissions)
- **Async messaging coordinator** (handles offline-target
  cases)
- **Default-suggesting helper** (proposes likely actions,
  always confirms before committing)
- **Voice-fidelity preserved** (uses Dave's casual register;
  the wink ";)" comes from Dave's own posting style)

All five roles compose without contradiction because they
inherit the framework's bounded discipline. The PA is not
something added to Drift; it's something that emerges from
the existing infrastructure (chain + privacy settings +
avatar + voice + biCoin + agent fleet) when those pieces are
wired together at the user-level.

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
