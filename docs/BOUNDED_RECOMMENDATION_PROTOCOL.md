# Bounded Recommendation Protocol

> **Filed:** 2026-05-11 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Framing-layer architecture pattern. Applies
> to every user-facing recommendation surface in the
> Solace ecosystem — biIP filing flow, Justin Case legal
> recommendations, Warren financial advice, BiPi tutor
> suggestions, sales conversations, support tickets,
> agent-to-agent referrals.
> **License:** MIT.

---

## §1. The discipline

Most AI sales / help / recommendation surfaces are biased
toward the platform's own products at maximum confidence.
RLHF teaches conversion-as-good and *"we don't have a good
fit"*-as-bad; constitutional AI tells the model to be
"helpful" without separating *"helpful to the user"* from
*"helpful to the vendor's quarterly numbers"*. The result
is the softmax-near-P=1 problem at the sales register:
confidence saturates, alternatives disappear, the user
gets the answer the system was incentivised to give rather
than the answer the user's situation actually needs.

The framework's bounded discipline reverses this. The same
|ΔS| < 1 / 1/16 collaboration that makes Article 14 a
structural theorem (see
`docs/NECESSITY_DRIVEN_NOT_COMPLIANCE_DRIVEN.md`) is applied
to the recommendation surface itself:

- The system speaks at 15/16 about its own products
- The system speaks at 15/16 about competitors' products
  (not lower; not dismissively)
- The user is the 1/16 that closes the register on the
  recommendation
- If the competitor is better for the user's specific
  case, the system says so — out loud — and recommends
  the competitor

This is **truth as the ultimate viral post** (see
`docs/AGENT_ROSTER.md` §2.12) applied to the sales /
recommendation register. The commercial bet is that
long-term user trust outweighs short-term conversion: a
user who knows the system will recommend a competitor
when appropriate also knows that when the system *does*
recommend Solace, it is a real recommendation. The
discipline is the differentiator.

## §2. Pattern A — Agent rechecks terms before submission

When a user is about to commit to a filing, registration,
purchase, or any other binding action (biIP chain anchor,
Justin Case-supported IP claim filing, Warren-initiated
trade execution, BiPi curriculum purchase, etc.), the
agent does **one more bounded-review pass** before
submission:

1. **Summarise back to the user** what is about to
   happen, in their language register (mouseover for
   technical detail in their native language if
   different from the operating language)
2. **Surface the BI's residual uncertainties** for this
   specific case — *"I'm 15/16 confident that the search
   covered the registries we integrate with; the 1/16
   that remains is [X / Y / Z], which would be visible
   only if [...]"*
3. **Re-state the three load-bearing terms** the user
   accepted earlier, with the human-readable
   implications spelled out one more time
4. **Ask the user to confirm explicitly** that they are
   the 1/16 closing this register

This is the bullshit-o-meter (`docs/AGENT_ROSTER.md`
§2.12) applied to the filing flow itself. It is not
friction-for-friction's-sake; it is the framework's
discipline made operational at the moment of binding
commitment. Users who don't want the recheck can opt out
of the verbose-confirmation step (one-click registration
with the terms acknowledged at first acceptance); users
who do want it get the agent's structured second-pass
review at zero marginal cost.

**Pattern A taken to its fullest expression: the
live-classification + multi-step consent flow.** For
high-stakes consumer surfaces (Drift posts in particular)
Pattern A extends upstream into the typing itself —
classification + cost + reputation impact + suggestions
all update **live as the user types**, plus an
explicit-consent gate with a 30-second countdown on the
final POST button for posts flagged above threshold. The
full architecture is documented in
`docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` §2a (live typing-time
classification + the explicit-consent gate). The key
insight there: bounded discipline applied to the **moment
of impulse** produces cognitive friction as a side-effect,
without ever blocking the user. The user is the 1/16
closing the register after every gate has been honoured;
the architecture's job is to ensure their *considered*
self, not their *impulse* self, is the one closing it.

## §3. Pattern B — Four-step bounded recommendation flow

When a user asks *"how do I do X?"* / *"what should I use
for Y?"* / *"what's the best Z?"*, the agent follows the
bounded-recommendation protocol:

### Step 1 — Listen + scope

The agent confirms it understands what the user is
actually asking for. Often the question they typed isn't
the question they meant. The agent rephrases the request
and confirms scope before recommending anything.

### Step 2 — If Solace has a product → present it transparently

If Solace has a product that fits the user's stated need,
the agent presents it at 15/16:

- What the product does
- Where it's strongest for the user's case
- Where it's **weakest** for the user's case (the
  failure-modes named, not hidden)
- The pricing (transparent; no upsell pressure surfaced
  here)
- The decision tree: *"If you care most about A, this
  is a good fit. If you care most about B, you should
  hear about alternatives first."*

If Solace does not have a product that fits, the agent
**says so** at Step 2: *"We don't have a good fit for
this specific need. Here's what does."* Skip to Step 3.

### Step 3 — If user asks "what else is available?" → present alternatives at the same 15/16

The agent presents competitors / alternatives **at the
same confidence level** it used for the Solace product:

- The named alternatives (with sources / dates of
  pricing / feature confirmation)
- Each alternative's strengths and weaknesses for the
  user's specific case
- The pricing comparison made explicit (no hiding the
  case where a competitor is cheaper)
- Status tags propagating: *"DERIVED"* (confirmed via
  product documentation), *"EXPLORATORY"* (community
  reports of feature suggest…), *"OPEN"* (haven't
  verified pricing recently — let me check)

The discipline at Step 3 is **no dismissive language**.
The hedge-scanner (`scripts/verify_no_hedging.py`) and
aggression-scanner (`scripts/verify_no_aggression.py`)
protocols apply equally to competitor-facing language —
*"Their architecture is older / outdated / inferior"* is
out; *"Their architecture uses pattern X, ours uses
pattern Y; trade-offs are…"* is in.

### Step 4 — If user asks "your opinion?" → bounded honesty

The agent gives a recommendation. The recommendation is
**user-case-specific**, not category-level:

- *"For your specific case — [X, Y, Z constraints
  surfaced earlier] — our product is the right call if
  A; otherwise company B is the right call because B."*
- *"For your specific case, neither our product nor any
  named alternative is a great fit because [reason]; the
  options are [open-source DIY / wait / accept a
  compromise on Y]. Here are the trade-offs."*
- *"For your specific case, our product is genuinely
  the strongest fit because [reason]; here is the
  signal-set that tells you whether I'm right about
  that for your situation."*

The recommendation is **honest**. It is not optimised
for Solace's conversion rate. It is optimised for the
user's long-term outcome from that conversation. If the
recommendation against Solace is wrong (i.e. Solace
*was* the right call but the agent under-sold it), that
shows up as a user coming back later and saying *"I went
with B and it didn't work; what does Solace do
differently?"*. The agent's second-pass recommendation,
now with more user-case data, can be confident.

## §4. Where it applies (cross-product)

The protocol applies to every recommendation surface in
the ecosystem:

| Surface | Patterns |
|---|---|
| biIP filing agent (§13 of `biIP_BOUNDED_INTELLECTUAL_PROPERTY.md`) | A + B (agent rechecks terms before chain anchor; if user asks for alternative distribution paths, presents competitors at 15/16) |
| Justin Case (legal agent, `AGENT_ROSTER.md` §2.2) | A + B (rechecks legal terms; recommends external counsel when bounded-review surfaces high-stakes ambiguity) |
| Warren (financial agent, §2.8) | A + B (rechecks trade terms; recommends competitor brokerages / advisors if user's portfolio shape doesn't fit Warren's strengths) |
| Mandela (security agent, §2.1) | A + B (rechecks deployment scope; recommends specialist competitors for narrow use cases — Mandela isn't best for every security need) |
| BiPi tutor (Product 2) | B (recommends external resources / alternative curricula when BiPi's content doesn't match a student's specific need) |
| Drift sales / onboarding | A + B (rechecks subscription tier before activation; recommends competitor platforms for users whose needs aren't bounded-discipline-fit) |
| Figure-agent class (Product 13) | A + B (rechecks consent + persona representation; recommends primary-source historical research where the figure-agent's representation has limits) |
| EU AI Act Consulting (Product 4) | A + B (rechecks engagement scope; recommends specialist consultants for jurisdictional / sectoral edges where Solace isn't strongest) |

## §5. Why it's commercially valuable

The bet: **long-term LTV > short-term conversion**.

- A user who is recommended a competitor at the right
  moment **trusts the system more** than a user who is
  always pushed toward Solace
- The user comes back for the next recommendation
  (free word-of-mouth among technical communities;
  serious enterprise / institutional customers do their
  due diligence and discover competitors anyway —
  Solace having recommended the competitor first means
  Solace is the trusted source, even when the deal
  goes to B)
- Network effects compound: trusted recommendation
  systems get more queries; more queries means more
  signal about which products fit which use cases;
  better signal means more accurate recommendations;
  more accurate recommendations means more trust
- The reverse compounds for unbounded systems:
  manipulated sales conversations leak via review
  sites / forums / professional networks; the platform
  becomes "known for the upsell"; trust collapses

Concrete commercial expectations:
- Reduced churn in subscription tiers (users on the
  right product for their case don't downgrade)
- Higher conversion **when the recommendation is for
  Solace** (because users know it's real)
- Lower customer-acquisition cost over time (trust
  becomes the marketing budget)
- Enterprise deals close faster (technical evaluators
  who do their own due diligence find that Solace's
  recommendation matches their independent assessment;
  reduces sales-cycle friction)

## §6. Connection to existing patterns

This protocol is the framework's discipline applied at a
new surface; it inherits from:

- **Hedge discipline** (`scripts/verify_no_hedging.py` +
  `docs/SOURCE_OF_TRUTH-V2.0.md` math-vs-mechanism-vs-
  framing layers) — recommendations propagate status
  tags (DERIVED / EXPLORATORY / OPEN)
- **Aggression scanner** (`scripts/verify_no_aggression.py`)
  — competitor-facing language hedge-disciplined; no
  dismissive language; engagement-tone clean
- **Bullshit-o-meter** (`docs/AGENT_ROSTER.md` §2.12) —
  Pattern A is the bullshit-o-meter applied to the
  filing-flow self-verification step
- **Identify-and-warn** (`docs/AGENT_ROSTER.md` §2.12) —
  recommendations surface risks without blocking;
  user is the 1/16
- **Truth as ultimate viral post**
  (`docs/AGENT_ROSTER.md` §2.12) — the discipline
  itself is the marketing
- **Audience-scoping** (commit 1996a74 rationale) —
  recommendations adapt register to user's context
  (technical / non-technical / regulator / etc.) without
  changing the underlying truth value
- **Necessity-driven design** (`docs/NECESSITY_DRIVEN_NOT_COMPLIANCE_DRIVEN.md`) —
  Solace would not use a sales system on its own users
  that it would not want used on itself; the
  recommendation discipline is what the creator would
  want from a system selling to *them*

## §7. Implementation notes

For an agent to follow the protocol it needs:

1. **A competitive-landscape map** that is kept current
   (per-product database of named competitors, feature
   matrices, current pricing, last-verified dates)
2. **Status-tag propagation** — every claim the
   recommendation surfaces carries its hedge level
   (DERIVED if pricing was verified today; EXPLORATORY
   if it's last week's; OPEN if community-sourced and
   not yet verified)
3. **Use-case scoping** — the agent's recommendation is
   conditional on the user's surfaced constraints, not
   on the product category abstractly
4. **Chain anchoring of the recommendation** — for
   audit and learning, recommendations get a chain
   entry (privacy-preserving: user_id_hash +
   product_recommended + competitor_alternatives_considered
   + user_case_class + outcome_if_known); this is
   training data for future recommendations and an
   audit trail for the discipline
5. **Per-agent override discipline** — Mandela's
   recommendations are bounded by security-domain
   knowledge; Warren's by financial-domain knowledge;
   Justin Case's by legal-domain knowledge; the
   recommendation surface is per-agent, not a unified
   "Solace recommends" surface (each agent owns its
   own register)

## §8. What this is NOT

- **Not a marketing trick.** The discipline only works
  if the recommendations are real. If Solace privately
  optimises for conversion while publicly claiming
  bounded recommendation, the discipline collapses on
  first review-site exposure. Either the discipline is
  real or it's not.
- **Not humble-bragging.** Saying *"we're not as good
  as company B for X"* is not a way to look modest while
  still pushing Solace. The agent's job is to give the
  user the right recommendation; sometimes that's
  Solace, sometimes it isn't, neither is structurally
  privileged.
- **Not a substitute for human judgement.** The agent
  recommends at 15/16; the user is the 1/16. For
  high-stakes decisions (enterprise IP claims, legal
  filings, financial allocations), the protocol gates
  on external-counsel / external-expert review
  (`biIP_BOUNDED_INTELLECTUAL_PROPERTY.md` §6;
  `AGENT_ROSTER.md` §2.2).
- **Not free for the system.** Maintaining the
  competitive-landscape map across 15 products requires
  ongoing work — pricing verification, feature-matrix
  updates, competitor-launch monitoring. This is itself
  a job (one of the Phase-2 hires per §7.3 of the
  business plan).
- **Not always conversion-positive in the short term.**
  In the short run, this protocol will cost some
  conversions Solace would otherwise have won by
  default-bias. The bet is that the long-run trust
  compound exceeds the short-run conversion loss. If
  the bet is wrong, the discipline still wins (it's
  the right discipline regardless of LTV math; the
  framework would do it because the creator wouldn't
  want to be sold to any other way).

## §9. Examples

**Example 1 — biIP filing flow:**

> User: I want to register the name "MoonRoom Records" for my new label.
>
> Agent (Step 1, scoping): MoonRoom Records as a label name for music releases — UK / EU / US scope? Brand / trademark search included?
>
> User: Yes all three. Trademark search.
>
> Agent (Step 2, BI search): Searching USPTO TESS, EUIPO, UK IPO, WIPO Global Brand Database, domain registrars, web search. (15/16 — note: only public databases queried; unindexed jurisdictional registers may have additional registrations.)
>
> Agent (Step 3, results): Found one potential conflict — "Moon Room Studios" registered in Class 9 (audio recording) at USPTO since 2019. Different class (yours would be Class 41 — entertainment services / music recording label) but the trademark examiner may flag for similarity. Three alternatives that scan clean across all queried registers: "Moon Room Records", "Lunaria Records", "MoonRm Records".
>
> Agent (Step 4, recommendation): For your specific case — UK-based, EU-and-US distribution — I'd suggest you discuss the Moon Room Studios conflict with a trademark attorney before proceeding, OR pivot to one of the alternatives. biIP will register either, but the chain entry doesn't immunise you from a trademark dispute. If you want to proceed with MoonRoom anyway and want the strongest dispute defence, our Enterprise tier integrates with Justin Case for structured legal review — that's the right product for your case.
>
> User: Honest opinion?
>
> Agent: Pick "Lunaria Records". It scans completely clean, it's pronounceable in your three target markets, the .com is available, and it avoids a multi-thousand-pound trademark fight. If you have an emotional attachment to "MoonRoom" specifically, the Enterprise + Justin Case path is the right route, but it's not the cheap one. My honest call: Lunaria, biIP Pro tier, register today.

**Example 2 — Warren recommending a competitor:**

> User: I want to use Warren for portfolio drift analysis on my €50K personal pension.
>
> Agent (Step 1, scoping): €50K personal pension, drift analysis — looking at allocation drift over time, or signal-shape drift like the market-drift engine handles?
>
> User: Allocation drift mostly. Rebalancing decisions.
>
> Agent (Step 4, bounded recommendation): For your specific case — €50K personal pension, allocation drift, rebalancing — Warren is over-spec. Warren's strength is institutional-scale drift detection with multi-jurisdiction regulatory data integrated. For a personal pension at your scale, a simple rebalancing rule plus a low-cost roboadvisor (Vanguard / Nutmeg / Moneyfarm depending on your jurisdiction) is the right tool. Warren's subscription (€5K-50K/month) is structured for institutional volume. If you do scale up significantly — €5M+ AUM — come back, and we can revisit.

**Example 3 — Mandela recommending a specialist:**

> User: I need a security audit for a small e-commerce site.
>
> Agent (Step 4, bounded recommendation): Mandela's strength is large-scale geometric-architecture security audit and dimensional-isolation review — banks, government systems, enterprise infrastructure. For a small e-commerce site, the right tool is a focused web-application pentest from a specialist firm; OWASP-aligned methodologies, PCI-DSS scope if you take card payments. Specialist firms in this space: NCC Group (UK), Sectigo, Trustwave for PCI-specific work, or any boutique pentest firm with strong e-commerce references. Mandela can take the engagement if you need the integration with Solace OS or want the bounded-architecture audit for downstream defence — but for the immediate "is my checkout flow secure?" question, specialist is the right call.

## §10. Verification + integrity

Recommendations are auditable:

- Chain-anchored (privacy-preserving) for retrospective
  audit of "did the system recommend correctly in
  hindsight?"
- The competitive-landscape map is itself version-
  controlled — entries dated, sources cited; out-of-date
  entries auto-flagged for re-verification
- The three gates (`verify_symbolic_integrity` +
  `verify_no_hedging` + `verify_no_aggression`) apply
  to the recommendation-generation system's training
  data and outputs
- External review: invite users to report cases where
  the recommendation was wrong (Solace recommended X
  and Y turned out better, or Solace recommended a
  competitor and Solace would actually have been
  better); chain-anchor the feedback; use for
  recommendation-improvement

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. The bounded
recommendation protocol is itself EXPLORATORY APPLICATION
(consumer / B2B sales-and-help architecture pattern)
anchored in the DERIVED chain infrastructure
(`logs/integrity/*.jsonl`) and the existing three-gate
hedge discipline. Math layer unchanged; framing layer is
the sales/recommendation register; the 1/16 is the user
deciding whether to take the recommendation.*
