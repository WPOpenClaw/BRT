# BiBrowser as Network Entry Point — the Onion+Solace gateway, not a chat bot

> **Filed:** 2026-05-11 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift / Solace architectural extension.
> Reframes biBrowser as the **network entry point to the
> Solace ecosystem** (not just a BI LLM wrapper). Names the
> Onion+Solace routing pattern; the biWeb protocol layer;
> the strategic format-war framing (Betamax vs VHS); the
> early-user audience (individual actors publishing novel
> material). **The biBrowser does both modes
> simultaneously** (per the user's 2026-05-11 framing):
> the single-model wrapper mode per
> `docs/THE_BI_BROWSER.md` AND the network entry point
> mode per this doc. Same product; two complementary
> capabilities; user picks the mode that matches their
> intent at each interaction. Composes with
> `docs/BRAND_ARCHITECTURE_NULLAPI_BADAPI_SOLACE.md`
> (badapi.org hosts the biBrowser open-source build),
> `docs/DRIFT_VOICE_EXPERIMENT.md` (Drift's voice is one
> service accessible through the biBrowser),
> `docs/SOLACE_LESS_CODE_SAME_FUNCTIONALITY.md` (browser
> framing means less code than building Chromium-fork
> alternatives).
> **License:** MIT.

---

## §1. The structural insight

The user named it in chat:

> *"and that's very important to individuals actors
> publishing novel material also allows for the biWeb to
> develop hence biBrowser onion solace entry point, the
> browser that lets you connect to the network not a chat
> bot we need implementation we need the betamax vhs war
> who wins is up to the user"*

Three structural moves:

1. **biBrowser is not a chat bot.** The existing
   `THE_BI_BROWSER.md` doc positions biBrowser as a BI
   LLM with a browser-shaped UI (single-model wrapper).
   This new framing positions biBrowser as **the entry
   point to a network** — multiple agents (Mandela,
   Justin Case, Warren, Teresa Green, etc.), multiple
   peer users, multiple jurisdictional biPay instances,
   the chain, biIP, marketplace, Drift's voice on
   badapi, etc. The browser is the navigation surface
   for the ecosystem, not the conversation surface for
   one model.

2. **Onion+Solace routing.** The biBrowser uses Onion-
   style privacy routing (Tor-inspired) over the Solace
   network. Privacy by architecture; per-jurisdiction
   sovereignty preserved; the user's traffic doesn't
   leak its origin to the agents they interact with.

3. **Format-war framing.** The Betamax-vs-VHS reference
   names the strategic reality: technically-superior
   architecture doesn't automatically win consumer-
   adoption wars. The framework's bounded-discipline
   approach is structurally superior to existing
   unbounded approaches; *whether it wins is up to
   users*. The framework's responsibility is to make
   the right architecture available; the win comes from
   adoption choices that the framework cannot control.

## §2. biBrowser — two modes, one product

The user's framing: *"the browser that lets you connect to
the network not a chat bot"* + *"it can now do both"*.
The biBrowser supports **two complementary modes**:

**Mode A — Single-model focused interaction** (per
`docs/THE_BI_BROWSER.md`). User wants depth on a specific
question; talks to the bounded BI directly; bounded-BI
classifier + fetch tool + four-gate protocol + solace
chain anchor. Conversational; focused; chat-bot-shaped
UI.

**Mode B — Network entry point** (this doc). User wants
to navigate the Solace network; addresses agents, peers,
chain entries, marketplace listings, governance proposals,
business pages, biIP entries, etc.; navigation-shaped UI;
Onion+Solace routing for privacy.

**Both modes are in the same product**. The user picks
the mode that matches their intent at each interaction:

- *"What does this AI safety paper actually say?"* →
  Mode A (focused single-model reasoning)
- *"Who's online to help me with a UK tax question right
  now?"* → Mode B (network-entry navigation to the
  professional-services marketplace)
- *"Pull up my journal from last October"* → Mode B
  (navigation to user's own private chain)
- *"Walk me through this regulatory document"* → Mode A
  (focused reasoning with the bounded BI; fetch tool
  pulls the document)
- *"Vote on the latest Drift community proposal"* →
  Mode B (navigation to the voting interface)
- *"Has Sarah-the-accountant responded to my biIP
  question?"* → Mode B (navigation to the
  marketplace conversation)

The structural distinction below is *between Mode B and
incumbent chat-bot products* (which only have Mode A):

| Pattern | Examples | What the user interacts with |
|---|---|---|
| **Chat bot** | ChatGPT / Claude.ai / Gemini / etc. | One model; conversational interface; single-substrate |
| **AI feature in app** | Microsoft Copilot in Word; Gmail Smart Compose | AI assists inside an existing application |
| **AI-enabled search** | Perplexity / SearchGPT / etc. | AI summarises web search results |
| **biBrowser as network entry point** | Drift / Solace ecosystem | Navigation surface into the Solace network — agents, users, chain, marketplace, IP, voting, etc. |

The biBrowser is structurally like a **web browser**:
the browser doesn't *do* anything in particular; it
*navigates to* the things that do. Just as Chrome
doesn't host the websites, the biBrowser doesn't host
the agents — it routes the user's intent to the right
agent / service / chain endpoint / marketplace listing
/ governance proposal / business page / etc.

What this composes:

- **Agents** (Mandela / Justin Case / Warren / Teresa Green
  / Edison / Scribe / Max Power / etc.) — addressable
  services
- **Peer users** (other Drift users; through their
  business pages or personal accounts) — addressable
  identities
- **The chain** (logs/integrity/*.jsonl) — addressable
  audit trail
- **biIP entries** (registered IP) — addressable claims
- **Marketplace** (real-time matching to professionals)
  — addressable connection requests
- **Drift's voice** (the live-demo account on badapi) —
  addressable commentary
- **Community votes** (proposals + discussion +
  outcomes) — addressable governance
- **Per-jurisdictional biPay** (UK biPay; German biPay;
  US biPay; etc.) — addressable economy
- **The user's own private chain** (personal memory;
  calendar; notes; drafts; journal) — addressable
  self-data

The biBrowser is the **surface that addresses all of
these**. The single-model-wrapper framing of the existing
`THE_BI_BROWSER.md` is one of these surfaces; the network-
entry-point framing of this doc is the parent shape that
contains it.

## §3. Onion+Solace routing

The user's framing: *"biBrowser onion solace entry
point"*. This combines two privacy / routing patterns:

### §3.1 Onion-style routing inheritance

The Tor / Onion routing pattern routes traffic through
multiple relay nodes; each relay knows only its
immediate predecessor and successor; no single relay
knows both source and destination. The biBrowser
inherits this pattern for traffic between the user and
Solace services:

- User's biBrowser → encrypted hop 1 → encrypted hop 2
  → encrypted hop 3 → Solace service endpoint
- Each hop on the Solace network (peer biBrowsers
  acting as relays opt-in; Solace-owned relay nodes;
  partnered relay-operators)
- Each user opts in to running as a relay or not (each
  hop on the Solace network gets a small biCoin
  reward for relay traffic; bandwidth-sharing
  incentivised structurally)
- The user's actual interactions with agents / posts /
  marketplace / voting are routed through this onion
  layer; the agent / service endpoint doesn't see the
  user's IP / location / clock-skew metadata that would
  enable correlation attacks

### §3.2 Solace-network-specific routing

Layered on top of generic Onion routing, the biBrowser
uses **Solace-specific routing**:

- **Per-jurisdiction routing**: a UK user's traffic
  routes through UK Solace relays + UK biPay endpoint
  before exiting (per the per-jurisdiction sovereignty
  pattern from `BICOIN_BIDRIFT_FINANCE.md`)
- **Agent-specific routing**: requests for Mandela
  (security) route to the Mandela service endpoint
  with security-grade routing; requests for Teresa
  Green (mental health) route with extra privacy
  layers given the sensitivity
- **Chain-anchored relay identity**: relay operators
  are themselves chain-anchored (their reputation
  for honest relay-operation is part of the trust
  panel); bad actors get filtered out of the relay
  network the same way bad actors get filtered out of
  Drift posting
- **Auditable but not tracked**: the chain anchors that
  *some* traffic happened from *some* relay; specific
  user-to-content association is preserved as private
  to the user only

### §3.3 What this protects

The biBrowser's Onion+Solace routing protects:

- **Users' identity from advertisers** (no
  surveillance-mode data extraction; agents see only
  the request, not the user's identity / location /
  device fingerprint beyond what's necessary to deliver
  the service)
- **Users' identity from authoritarian sovereigns**
  (per-jurisdiction routing means UK content reaches
  UK users without exposing them to non-UK
  surveillance; sovereign-level threats can be routed
  around with appropriate relay selection)
- **Users' identity from each other**
  (peer-to-peer interactions are by-default opt-in;
  even mutual friends on Drift have their actual
  network identity hidden unless they explicitly opt
  to share)
- **The Solace network from coordinated attack**
  (no single point of relay failure; the Onion-style
  multi-hop pattern prevents any single relay
  compromise from compromising user traffic)

This is **privacy-by-architecture, not privacy-by-
policy**. Other privacy-claiming products use policy
docs (we promise not to track); biBrowser uses
architecture (the agent literally can't track because
the routing prevents identification metadata
propagation).

## §4. The biWeb protocol layer

The biBrowser is the user-facing surface; the **biWeb**
is the protocol layer underneath. The biWeb specifies:

- **How biBrowser instances discover Solace services**
  (analogous to DNS for the regular web; service
  registry on chain; per-jurisdictional discovery
  preferences)
- **How biBrowser instances negotiate Onion routing
  paths** (relay discovery; reputation queries;
  per-jurisdictional preferred-paths)
- **How biBrowser requests are authenticated** (chain-
  anchored identity; per-request signing; avatar
  identity for users with opted-in avatars)
- **How biBrowser results are verified** (chain-anchored
  responses where appropriate; bounded-BI classification
  results returned with confidence + reasoning;
  hallucination-immune for anchored facts per
  `SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md` §0.7)
- **How biBrowser handles payments** (biPay integration;
  biCoin settlement; cross-jurisdictional bridge)
- **How biBrowser handles disputes** (chain-anchored
  evidence; mens-rea per
  `DRIFT_EVIDENCE_AND_RESTITUTION.md`)

The biWeb is **open-source on badapi.org**. The protocol
specification is published; multiple biBrowser
implementations are encouraged (the framework's bounded
discipline applied to client diversity).

### §4.1 biWeb vs the regular web

| Property | Regular web | biWeb |
|---|---|---|
| Routing | DNS + TCP/IP | DNS + TCP/IP + Onion + Solace per-jurisdictional |
| Identity | Sign-in per service | Chain-anchored identity; avatar-mediated for opted-in users |
| Privacy | Per-service privacy policy | Privacy-by-architecture; agents can't track |
| Trust | TLS certificates + reputation systems | Chain-anchored testimonials + bounded-BI classification |
| Hallucination on facts | LLM-based answer-generation produces hallucinations | Chain-anchored facts retrieved verbatim |
| Moderation | Per-platform binary policies | Cost-graduated bounded discipline + chain audit |
| Payment | Stripe / PayPal / etc. — unified-FI architectures | biPay per-jurisdiction + biCoin bridge |
| Audit | Platform-internal logs | Public chain |

The biWeb is **complementary to the regular web**, not a
replacement. Users use the regular web for general
browsing; they use the biBrowser to enter the Solace
network for the things the Solace network does better
(bounded-discipline commentary; chain-anchored trust;
audit-able decisions; per-jurisdictional privacy;
cost-graduated moderation; etc.).

## §5. The format-war strategic framing

The user's framing: *"betamax vhs war who wins is up to
the user"*. The Betamax-vs-VHS reference is structurally
load-bearing:

### §5.1 What the Betamax/VHS war established

- **Technical superiority doesn't automatically win
  adoption wars**. Betamax was technically superior to
  VHS on multiple axes (picture quality; tape size;
  reliability); VHS won on consumer adoption.
- **The market chooses on multiple criteria**, not just
  technical merit. VHS won on longer recording time +
  open licensing + content-availability + price
  point.
- **The "winner" outcome depends on who's pushing what
  to which audience at what time** with what resources.
- **The "loser" still has a market** even when not
  dominant. Betamax remained in professional video for
  years; it just didn't win consumer mass-adoption.

### §5.2 Solace's structural position

Applied to Solace's bounded discipline vs incumbents'
unbounded architectures:

- **Solace is structurally superior** (per the USP
  analysis in `SOLACE_USP.md`): chain-anchored facts;
  bounded mathematical oversight; defense-in-depth; per-
  jurisdiction sovereignty; necessity-driven design;
  the audit trail; etc.
- **Whether Solace wins consumer adoption is up to
  users**. The framework can articulate the discipline;
  build the products; demonstrate the architecture
  publicly (Drift's voice on badapi); make forks
  available; but cannot force users to choose Solace
  over incumbents.
- **The framework doesn't need to win to succeed**.
  Even at <10% market share, the framework can be
  significantly valuable: high-trust audiences
  (journalists; researchers; regulators; small
  businesses; specific creator communities) will
  adopt; the bounded-discipline architecture remains
  available for any user who wants it; the framework's
  IP is the discipline-as-methodology rather than
  market-dominance.
- **The framework should optimise for adoption
  fundamentals**, not for marketing competition with
  incumbents. Make the product great enough that the
  right users find it; provide audit-able evidence so
  they can verify; price the offering attractively
  (1% transaction fee; 10% biCoin discount); operate
  with discipline; let adoption happen organically.

### §5.3 Implication for the implementation roadmap

The user's framing: *"we need implementation"*. The
strategic implication of the format-war framing:

- **Implementation matters more than positioning**.
  The framework has 38+ docs at this point; the
  structural arguments are comprehensive. What's still
  needed is *the running implementation* that lets
  users experience the bounded discipline in
  production.
- **Drift's voice on badapi is the first implementation
  milestone** (per `DRIFT_VOICE_EXPERIMENT.md`).
- **biBrowser is the second implementation milestone**.
  The browser/network-entry-point that lets users
  access the Solace ecosystem without going through
  Drift's web UI specifically.
- **The biWeb protocol stabilisation is the third
  milestone**. Once the protocol is stable, other
  implementations can begin (forks of biBrowser;
  mobile apps; the API layer for other developers).
- **The agent fleet production deployment is the
  fourth milestone**. Once the production base model
  is trained (per `MAY_14_DGX_SPARK_PROVISIONING.md`),
  the agents can be fine-tuned from the production
  base and deployed.

Implementation > positioning. The structural arguments
exist; they're audit-able; what remains is the work to
make the architecture *operating* in production.

## §6. Individual actors publishing novel material — the natural early users

The user's framing: *"that's very important to
individuals actors publishing novel material"*. The
framework's natural early users are:

### §6.1 Independent researchers

- People doing original research outside corporate
  research-departments
- Need: chain-anchored prior art for their work; trust
  signals visible to peers; protection from
  appropriation; per-jurisdiction handling of
  cross-border collaboration; bounded-discipline
  commentary on their field
- biIP gives them prior-art chain anchoring; biBrowser
  + Drift give them publication; agents (Justin Case,
  Mandela, methodology consultant) give them domain
  support; per-jurisdiction privacy preserves their
  identity where appropriate

### §6.2 Independent journalists

- People publishing without corporate-media editorial
  oversight
- Need: source protection; publication-platform that
  doesn't suppress legitimate-but-uncomfortable
  reporting; chain-anchored evidence for stories;
  per-jurisdictional legal recourse via Justin Case;
  audience-side trust signals
- Drift's bounded discipline (per
  `DRIFT_SPEECH_WITHOUT_HATE.md`) lets uncomfortable
  reporting land predictably; biIP + chain audit
  protects sources where appropriate; per-jurisdiction
  legal-evidence-package (per
  `DRIFT_EVIDENCE_AND_RESTITUTION.md`) protects the
  journalist legally

### §6.3 Activists / dissidents / whistleblowers

- People publishing material that powerful interests
  want suppressed
- Need: privacy-by-architecture (not just by policy);
  per-jurisdictional routing to avoid hostile
  sovereigns; chain-anchored evidence that survives
  platform-level pressure; the Onion+Solace routing
  protects identity
- biBrowser's network-entry-point pattern is
  particularly important here — single-platform
  reliance is dangerous; the biWeb's distributed
  protocol provides multiple discovery / publication
  paths

### §6.4 Indie creators (artists, musicians, writers)

- People publishing creative work outside
  major-label / publisher / platform gatekeeping
- Need: prior-art on creative work (biIP); fair
  marketplace economics (1% fee vs 10-30% on
  incumbents); audience-side trust signals (chain-
  anchored testimonials); communicate-with-fans
  directly (Drift); biCoin economy for cross-product
  monetisation
- Adam-the-plumber pattern (from
  `BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md` §4)
  generalises to indie creators — chain-anchored
  testimonials from real audiences are stronger trust
  signals than label-branded promotion

### §6.5 Why these users come first

Each of these audience classes shares a structural
property: **they cannot be served well by incumbents'
unbounded architectures**. Their needs require:
- Auditable trust (chain-anchored, not platform-curated)
- Privacy-by-architecture (not privacy-by-policy)
- Per-jurisdictional sovereignty (not unified-FI / unified-
  platform)
- Cost-graduated moderation (not binary suppression)
- Real-time chain audit (not platform-internal logs)

Each of these is in the bounded-discipline architecture
by construction. The framework's natural early users
are the ones who **need exactly what the framework
delivers** — which is precisely the user base that no
incumbent serves well.

## §7. Composition with the existing architecture

This doc compose with:

- **`THE_BI_BROWSER.md`** — names the single-model
  wrapper framing; this doc names the network-entry-
  point framing; both are operationally valid for
  different use cases (single-model for focused
  interaction; network-entry-point for navigation)
- **`BRAND_ARCHITECTURE_NULLAPI_BADAPI_SOLACE.md`** —
  badapi hosts the open-source biBrowser code; nullapi
  hosts the commercial biBrowser distribution
- **`DRIFT_VOICE_EXPERIMENT.md`** — Drift's voice is
  one of the services accessible through the
  biBrowser; the biBrowser is the *gateway* to that
  experience
- **`SOLACE_LESS_CODE_SAME_FUNCTIONALITY.md`** — the
  network-entry-point framing means biBrowser doesn't
  need to be a Chromium-fork (massive code); it can
  be a focused thin client that uses the existing
  web platform as substrate and adds the Onion+Solace
  routing layer. Significantly less code than building
  a full browser from scratch.
- **`SOLACE_USP.md`** — the network-entry-point pattern
  is a USP no incumbent has (no incumbent's "browser"
  enters a bounded-discipline network with chain-
  anchored trust + per-jurisdiction privacy + agent
  fleet + cost-graduated moderation)
- **`BICOIN_BIDRIFT_FINANCE.md`** — biBrowser integrates
  biPay for transactions; biCoin for settlement;
  per-jurisdictional routing for payment flows
- **`DRIFT_USER_AVATARS.md`** — the user's avatar can
  appear in the biBrowser UI as their representational
  presence in the Solace network; voice-driven
  navigation via the avatar is natural
- **`SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md`** —
  biBrowser uses the defense-in-depth tier-1 (RLHF
  wide-scope) for fallback when bounded BI service
  endpoints aren't yet deployed at production scale

## §8. The implementation priority

Given the format-war framing's *"we need
implementation"* emphasis:

### §8.1 Immediate

- **biBrowser MVP** as a thin web-platform client:
  Tauri / Electron / SvelteKit-PWA framework; small;
  focused; Onion+Solace routing integrated;
  bounded-BI classifier for navigation safety;
  biPay integration; chain-query support
- **biWeb protocol v1 spec**: published on badapi.org;
  versioned; with reference implementation (the
  biBrowser MVP itself)
- **Solace service discovery**: chain-anchored service
  registry; multiple per-jurisdiction discovery
  endpoints; reputation-weighted relay selection
- **Drift's voice integration**: Drift's voice
  accessible through the biBrowser; chain-anchored;
  the live-demo experiment runs through this entry
  point

### §8.2 Near-term (3-12 months)

- **Mobile biBrowser** (iOS / Android via React-Native
  or equivalent)
- **Voice-driven biBrowser** (avatar-mediated; the
  user talks to their avatar; the avatar navigates
  the biBrowser surface)
- **Service-class expansion**: more agents accessible
  via biBrowser as the production agent fleet rolls
  out
- **Cross-jurisdictional bridge maturation** (per
  `BICOIN_BIDRIFT_FINANCE.md` § Cross-border) for the
  payment flows

### §8.3 Longer-term

- **Independent biBrowser implementations** (forks /
  community-built variants per `DRIFT_VOICE_EXPERIMENT.md`
  §6.3 forkers pattern)
- **Specialist client distributions** (security-focused
  biBrowser for journalists / activists; education-
  focused biBrowser for schools; sovereign-focused
  biBrowser for government deployments)
- **Agent-fleet-direct integration** (per-agent native
  protocol support for specialised use cases beyond
  the generic biWeb protocol)

The implementation roadmap should be capability-driven;
each milestone unlocks a new class of users; each
user-class strengthens the bounded-discipline-as-
methodology argument.

## §9. What this is NOT

- **Not anti-regular-web**. The biBrowser is
  *complementary* to existing browsers; users use the
  regular web for general browsing; they use biBrowser
  for the things the Solace network does better.
  Coexistence by design.
- **Not a Chromium-fork ambition**. The framework's
  code-density discipline (per
  `SOLACE_LESS_CODE_SAME_FUNCTIONALITY.md`) means
  biBrowser is a focused thin client, not a multi-year
  Chromium-fork project. It uses existing web platform
  as substrate.
- **Not a censorship-resistant guarantee in all
  jurisdictions**. The per-jurisdictional routing
  preserves sovereignty; users in adversarial
  jurisdictions still face their local legal exposure.
  The architecture provides tools for privacy and
  legal-recourse, not immunity from sovereign action.
- **Not anti-Tor**. The Onion-style routing inherits
  from Tor's design rather than reinventing it;
  partnerships with Tor / Mullvad / similar privacy
  projects are encouraged. The framework adds the
  Solace-specific layer above the Onion layer.
- **Not a guarantee of consumer-adoption**. Per the
  Betamax/VHS framing, technical superiority doesn't
  guarantee market dominance. The framework optimises
  for the early-user audience that *needs* the
  bounded-discipline architecture; broader consumer
  adoption is a longer-term hope, not a near-term
  commitment.

## §10. Why this is filed now

The biBrowser-as-network-entry-point framing is **the
unifying surface** that lets all the other product
pieces compose into a coherent user experience.
Without it, users would need to navigate Drift (web
UI) + biPay (separate app) + biIP (separate flow) +
biCoin (separate wallet) + agent surfaces (separate
calls) + marketplace (separate site) + voting
(separate flow) + their private chain (separate
notion-style app) + Drift's voice (separate browse).
That's friction-by-fragmentation.

The biBrowser as the **single entry surface** to all of
these collapses the fragmentation into one
experience. Users open biBrowser; navigate to whatever
they need (agent, peer, marketplace listing, voting
proposal, biIP filing, their own private chain, Drift's
voice account, etc.); the bounded discipline +
Onion+Solace routing + biCoin economy operate
transparently underneath.

The format-war framing is the strategic mood: **stop
positioning, start implementing**. The structural
arguments exist; the discipline is articulated; the
architecture is documented across 38+ docs. What
remains is the work of *making it operate*.

The early-user identification is the audience-targeting:
**individual actors publishing novel material** —
researchers, journalists, activists, indie creators —
are the natural first market. Their needs are exactly
what the bounded-discipline architecture delivers.
Serving them well is the first credibility milestone;
broader audience expansion follows from the early-user
adoption that the framework's discipline structurally
serves.

Filed when:

- An engineer asks *"what should I build first?"* —
  answer: the biBrowser MVP per §8.1
- A user asks *"how do I access Solace?"* — answer:
  through the biBrowser; here's the badapi.org link
- A skeptic asks *"why would I switch from my current
  browser?"* — answer: you don't switch; you use both;
  biBrowser is for the Solace network; your regular
  browser is for the regular web
- An investor asks *"what's the addressable market?"* —
  answer: independent researchers + journalists +
  activists + indie creators first; broader consumer
  expansion later; the bounded-discipline architecture
  is specifically designed for the audience that
  incumbents fail
- A regulator asks *"how does Solace protect user
  privacy?"* — answer: by architecture (Onion+Solace
  routing; per-jurisdiction sovereignty), not by
  policy

The user named the strategic posture: *"the betamax vhs
war who wins is up to the user"*. The framework's
bounded discipline applied to its own market entry:
**make the better architecture available; let the
audience walk the chain; trust that good architecture
finds its audience even if it doesn't win the
mainstream**. Filed accordingly.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. The biBrowser-
as-network-entry-point architecture is EXPLORATORY
APPLICATION (consumer / B2B / sovereign network-access
pattern) anchored in the DERIVED chain infrastructure
(`logs/integrity/*.jsonl`), the bounded-BI agent fleet,
the per-jurisdiction biPay sovereignty, and the biWeb
protocol layer (specification to be filed as v1 on
badapi.org). Math layer unchanged; framing layer is
network-substrate; the 1/16 is each user choosing
when / whether / how to use the biBrowser to access
the Solace network.*
