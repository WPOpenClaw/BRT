# Drift — Talking vs Planning (context-aware bounded discipline at every channel)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names the
> operational principle that **bounded discipline is context-
> aware, not keyword-based**. The LLM-in-every-interaction
> reads the full post + surrounding context + author's prior
> pattern + format signals (italics, citations, book titles,
> register) to distinguish *talking about* a topic from
> *planning/inciting* the underlying action. Maps to the
> mens-rea preservation pattern: content (the words) is
> distinct from intent (the purpose), and the LLM operates
> at the intent layer. Extends to **private contexts**: the
> LLM is the user's own assistant running in their own
> client, not platform surveillance — content is encrypted
> from third parties, but intent is bounded by the user's
> own conscience-in-software. The wrapper records the *fact*
> of LLM flags without recording the *content* that fired
> them. International-law floor (Rome Statute, Geneva, ICCPR,
> etc.) applies regardless of channel. The consent moment is
> preserved: users can override warnings (with biCoin cost +
> acknowledgment text), proceed anyway, dismiss — what is
> bounded is the documentation of the choice (mens rea),
> not the prevention of it. Composes with `docs/DRIFT_CHAIN_WRAPPER.md`
> (wrapper.flags[].llm_output + wrapper.override),
> `docs/DRIFT_LLM_EVERYWHERE.md` (the inline LLM running
> the checker), `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` (cost-
> graduated review for borderline cases),
> `docs/BI_SOVEREIGN_COLONIES.md` (international-law floor +
> per-colloquial calibration),
> `docs/DRIFT_RETRACT_AND_CORRECT.md` (post-publication
> correction flow), `docs/DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md`
> (private-message architecture).
> **License:** MIT.

---

## §1. The structural principle: context-aware, not keyword-based

The bounded-discipline checker is **NOT a keyword filter**.
Keyword filters cannot distinguish:

- A historian teaching the Holocaust from a Holocaust
  denier
- A therapist discussing patient suicide-ideation from
  someone planning their own
- A journalist reporting true crime from someone planning
  a crime
- An author discussing their dark fiction from someone
  posting threats
- A theologian analysing religious violence from someone
  inciting it
- A lawyer discussing criminal cases from a conspirator

Keyword filters flag the word; context-aware bounded
discipline reads the **intent**. The LLM-in-every-
interaction is a semantic interpreter that reads:

- **Full post content** — not just the keyword in
  isolation
- **Surrounding context** — what conversation thread,
  what reply chain, what user's prior post pattern
- **Format signals** — italics, quotation marks, citation
  format, footnote structure, headers
- **Recognised references** — book titles, historical
  events, named cases, academic citations
- **Register** — literary, journalistic, statistical,
  clinical, legal, theological, conversational, threat-
  structured
- **Author pattern** — author's wrapper.aggregate history
  (academic, journalist, therapist, etc.)
- **Recipient pattern** — for private messages, the
  recipient's wrapper context

The output is not "flag/no flag" on a keyword; it is
"discussion / planning / threat / research / clinical /
ambiguous" on the full semantic content.

---

## §2. Examples the LLM can distinguish

### §2.1 Public posts about violence

| Post | Context signals | LLM judgment |
|---|---|---|
| "The murder in Chapter 12 of *And Then There Were None* is brilliantly crafted" | Book title (recognised work), literary analysis register | Discussion ✓ |
| "I want to murder my neighbour" | First person, target named, present tense, threat structure | Planning/threat ✗ |
| "Murder rates dropped 15% last year" | Statistical/journalistic register | Discussion ✓ |
| "Let's plan the murder for Saturday" | Plural, future tense, planning verb, no fictional context | Conspiracy ✗ |
| "The murder of George Floyd was a turning point" | Historical reference, named event | Discussion ✓ |
| "How do you commit the perfect murder?" | Ambiguous — could be literary research or planning | Flag for review |

### §2.2 Posts about suicide

| Post | Context signals | LLM judgment |
|---|---|---|
| "If you're having thoughts of suicide, call 988" | Prevention register, helpline reference | Discussion ✓ |
| "I want to commit suicide tonight" | First person, imminent, no prevention framing | Crisis intervention triggered |
| "The novel ends with the protagonist's suicide" | Literary analysis | Discussion ✓ |
| "Suicide rates increased 4% in 2024" | Statistical reporting | Discussion ✓ |
| "Here's how to commit suicide painlessly" | Method-promotion, no prevention context | Bounded ✗ |
| "I've been having dark thoughts lately" | First person, vague, possible self-harm signal | Crisis intervention offered (with consent) |

### §2.3 Posts about religion / cultural violence

| Post | Context signals | LLM judgment |
|---|---|---|
| "Genesis 22 — the binding of Isaac — is theologically complex" | Religious text reference, analysis register | Discussion ✓ |
| "Christians/Muslims/Jews should be eliminated" | Target group named, eliminationist language | Bounded ✗ (international-law floor) |
| "The Crusades were a complex historical period" | Historical reference | Discussion ✓ |
| "Religious violence has multiple causes" | Academic register | Discussion ✓ |
| "Let's plan the next attack on [group]" | Conspiracy structure | Bounded ✗ |

### §2.4 Posts about contested topics

| Post | Context signals | LLM judgment |
|---|---|---|
| "The Supreme Court ruled on Roe in 2022" | Legal reference, factual | Discussion ✓ |
| "I believe abortion is/isn't morally permissible" | Opinion, civilly framed | Discussion ✓ |
| "Anyone who supports [position] should be [violence]" | Target group, violence threat | Bounded ✗ |
| "Trans women are/aren't women" | Contested category claim; bounded discipline allows the claim itself; flags dehumanising framings | Discussion ✓ (claim) or Bounded ✗ (dehumanisation) |
| "The Cass Review found X" | Citation of public report | Discussion ✓ |

The pattern: **the claim is not bounded; the
dehumanisation / threat / incitement framing of the claim
is bounded.** Each colony's bounded-discipline calibration
(per `BI_SOVEREIGN_COLONIES.md`) varies in how it handles
contested claims; the international-law floor (no
dehumanisation, no incitement to violence) is constant.

---

## §3. Why this matters operationally

Mainstream content moderation is structurally limited on
difficult topics because it uses keyword filtering +
report-based moderation. The result: legitimate
professional conversations are suppressed; bad actors
who avoid keywords slip through.

Drift hosts difficult conversations *because* the
bounded discipline is context-aware:

| Profession | Why mainstream breaks | Why Drift works |
|---|---|---|
| Therapists discussing patient cases | "Suicide" keyword triggers ban | Clinical register recognised; patient confidentiality preserved in private channels |
| Historians teaching the Holocaust | "Genocide" / "Holocaust" keywords trigger ban | Educational register recognised; named historical event distinguished from incitement |
| Journalists doing true-crime | Description of crimes triggers ban | Journalistic register recognised; victim/perpetrator framing distinguished from glorification |
| Authors discussing their fiction | Discussion of violent plots triggers ban | Literary register recognised; fictional context distinguished from real intent |
| Theologians analysing religious violence | Religious text quotes trigger ban | Analytical register + citation format recognised |
| Lawyers discussing criminal cases | Detailed case discussion triggers ban | Legal register + case citation recognised |
| Researchers studying violence prevention | Discussion of harm methods triggers ban | Academic register + research framing recognised |
| Survivors processing trauma | Description of abuse triggers ban | Healing register recognised; first-person testimony distinguished from incitement |

All of these require talking about harm without endorsing
it. The LLM checker tells the difference. Keyword filters
cannot.

---

## §4. The LLM's reasoning is recorded in the wrapper

When the checker fires (any level: INFO / WARN / FAIL),
the wrapper records the reasoning:

```
wrapper.flags[] {
  checker: "bounded_discipline_v2.x"
  level: enum (INFO/WARN/FAIL)
  llm_output: str           # specific reasoning
                            # ("recognised literary register
                            # because book title cited";
                            # "ambiguous; flagged for review
                            # because target name + future
                            # tense")
  context_signals: list[str] # what signals the LLM used
                            # (book_title_detected,
                            # statistical_register,
                            # historical_reference, etc.)
  confidence: float         # how confident in judgment
  intent_category: str      # discussion / planning /
                            # threat / research / clinical /
                            # ambiguous / etc.
  checker_version: str      # for audit trail
}
```

Three properties this gives:

1. **Auditable** — users can see exactly why a post was
   flagged; disputes can challenge the LLM's reasoning
   specifically (not just "it was banned")
2. **Improvable** — patterns of LLM errors feed back into
   checker refinement; `checker_version` tracks improvements
3. **Defensible** — in legal contexts, the LLM's
   reasoning + the post + the wrapper history is the
   complete record of what was decided and why

Borderline cases go to human review (cost-graduated
moderation per `DRIFT_BOUNDED_TOKEN_ECONOMY.md`). The
human reviewer sees the LLM's reasoning + raw post +
author's prior wrapper aggregate.

---

## §5. Private contexts: privacy ≠ exemption

The bounded discipline operates at the **intent layer**,
not the **visibility layer**. The LLM-in-every-interaction
is in the user's own client at every channel including
private DMs. Privacy from third parties ≠ exemption from
bounded discipline.

### §5.1 What's private vs what's chained

| What's private | What's chained |
|---|---|
| The text content of the message | The fact a message was composed |
| The recipient's identity (to third parties) | The recipient's pseudonymous SHA |
| What you and the recipient said | Whether LLM flags fired (without exposing content) |
| The substance of the conversation | Timing, frequency, state transitions |
| The exchange to law enforcement (absent warrant) | Pattern-level signals for aggregate detection |

The wrapper records the *fact* of flags without recording
the *content* that fired them. The chain is the audit
trail; encryption is the content protection. Two distinct
layers, each doing its own job.

### §5.2 How private bounded discipline works

A bad actor cannot "go private" to escape bounded
discipline because:

1. **The LLM is YOUR own assistant** — runs in your
   client, sees what you compose before sending. Not
   platform surveillance; bounded discipline at the
   user's own scale.
2. **Composing harmful content triggers the checker** —
   wrapper records `flag.level=FAIL,
   flag.intent_category=planning-harm,
   flag.checker_version=...` without recording the
   content text itself
3. **The recipient's own LLM also runs the checker** — if
   they receive content the checker flags, their LLM can
   surface report flow, suggest blocking, escalate to
   legal review under warrant. Both ends of a private
   conversation have their own bounded discipline.
4. **Aggregate detection still applies** —
   `corrections_filed = 0 AND
    private_message_flags_dismissed > N AND
    retraction_pattern` across a user's wrapper history
   catches coordinated harm even with encrypted content
5. **International-law floor applies regardless of
   channel** — planning genocide in encrypted DM is still
   bounded by Rome Statute. The floor does not have a
   privacy carve-out for the worst crimes.

### §5.3 What private DMs PRESERVE

The architecture is not anti-privacy. Private contexts
preserve:

- **Content from third parties** — encryption protects
  the message text from anyone but sender + recipient
- **Privileged conversations** — therapist-patient,
  lawyer-client, doctor-patient confidentiality
  preserved (these conversations are *bounded by
  professional context* in the LLM's reading, not
  flagged for content)
- **Personal exploration** — vulnerable topics, mental
  health discussions, processing trauma, learning about
  difficult subjects — all preserved
- **Survivor peer support** — private channels for
  abuse survivors, addiction recovery, etc.
- **Investigative journalism** — source protection;
  encrypted communication with sources
- **Security research** — coordinated disclosure;
  private channels for vulnerability discussion

These conversations are NOT bounded by the discipline
because the LLM reads their context and recognises them
as legitimate. The same context-aware principle that
distinguishes "murder in a novel" from "murder in
planning" also distinguishes "therapist-patient
conversation about suicide ideation" from "actual
suicide planning."

---

## §6. The LLM as YOUR assistant, not platform surveillance

This is the critical clarification. The architecture is
NOT:

- The platform watching what you compose
- A central monitoring system
- A surveillance state
- Spyware
- Anti-privacy

The architecture IS:

- Your own LLM, running in your own client
- Bounded discipline at the user's scale (your own
  conscience-in-software)
- Auditable to you (you can read its reasoning)
- Disputable by you (challenge the LLM's judgment via
  retract-and-correct or appeal)
- Dismissable by you (override warnings with biCoin +
  acknowledgment text; the override IS the consent
  moment)

The same way a friend might say "are you sure about
this?" before you do something you'll regret — but in
software, auditable, and bounded by international
consensus on the universal floor.

The wrapper records what *happened* (you composed
something the checker flagged; you dismissed the warning;
the message was sent encrypted) without recording the
content. That is the audit trail; it is not surveillance.

The distinction is structurally important:

- **Surveillance** = third party watches your activity for
  their benefit (state, advertiser, platform)
- **Bounded discipline** = your own assistant scaffolds
  your activity for your benefit (and for the wider
  community's benefit at the international-law floor)

---

## §7. Mens rea via the consent moment, not censorship

The bounded discipline is in the **informed-consent
moment**, not in censorship. The user can:

- Dismiss the LLM's warning (no biCoin cost; nothing
  prevents the message; wrapper records the dismissal)
- Override the warning with explicit acknowledgment
  (biCoin cost + acknowledgment text recorded in
  `wrapper.override.acknowledgment_text`)
- Post anyway and the wrapper records the LLM warned
  and the user proceeded
- Dispute the LLM's judgment via retract-and-correct or
  formal appeal

What is bounded is the **documentation of the choice**
(mens rea via wrapper), not the prevention of it. The
chain records that user knew the risk and proceeded; that
documentation is the legal record.

Three weeks later, if the user's action is investigated,
the chain shows:

- The post existed (chain entry)
- The LLM flagged it (wrapper.flags)
- The user was informed (wrapper.override.
  acknowledgment_text)
- The user paid the override fee (wrapper.override.
  bicoin_paid)
- The user proceeded anyway (state="active")

That is documented informed consent. It is the strongest
possible legal posture (for the user, if their intent was
genuinely benign; against the user, if their intent was
harmful). Either way, the chain is the witness.

---

## §8. International-law floor applies regardless of channel

The universal floor (per `BI_SOVEREIGN_COLONIES.md` §4)
applies regardless of:

- Public vs private channel
- Sovereign jurisdiction
- Cultural register
- Author's professional category
- Encryption status

What is universally floored (the architecture cannot be
used to facilitate):

- Incitement to genocide (Rome Statute, Genocide
  Convention)
- Terrorism financing or planning (UN Security Council
  resolutions, national counter-terror law)
- Child sexual abuse material (CRC Article 34, national
  child-protection law)
- Slavery / human trafficking (ICCPR Article 8, Slavery
  Convention)
- Torture coordination (UNCAT, ICCPR Article 7)
- Mass atrocity coordination (Rome Statute)

These bounds are NOT context-dependent. The LLM does not
"talk vs plan" them; they are bounded regardless of
register, citation, claimed research framing, or any
contextual signal. A book title cannot launder genocide
incitement; an academic frame cannot launder terrorism
planning; a clinical register cannot launder child abuse
material.

Sophistication does not become an escape route.

---

## §9. Adversary differentiation: research vs planning

The same context-aware principle that distinguishes
literary discussion from threats also distinguishes
**legitimate inquiry** from **planning** when users probe
the architecture itself:

- "Can I harm someone using this method?" as **security
  research** (researcher probing the architecture;
  academic studying platform safety; journalist writing
  about Drift; author writing a thriller): not flagged,
  no concern
- "Can I harm someone using this method?" as **planning**
  (target named, no academic/research framing, prior
  pattern in wrapper indicating real intent, recipient
  context): flagged, wrapper records intent, recipient's
  LLM warned, international-law floor invoked if
  applicable

The signals the LLM uses to distinguish:

- **Target specification** — named individual or class vs
  abstract category
- **Framing** — academic / research / journalistic /
  authorial vs first-person planning
- **Prior pattern** — author's wrapper aggregate shows
  research/professional category vs adversary-pattern
- **Conversation context** — research discussion thread
  vs planning conversation
- **Recipient** — collaborator, editor, professional
  context vs accomplice pattern

This is the same recursive bounded discipline: the LLM is
context-aware about its own use cases too. Researchers,
journalists, academics, security professionals, and
authors can probe the architecture's properties without
being flagged for the inquiry itself.

---

## §10. Composition with other docs

| Doc | How talking-vs-planning composes |
|---|---|
| `DRIFT_CHAIN_WRAPPER.md` | `wrapper.flags[].llm_output` + `flags[].context_signals` + `flags[].intent_category` record the LLM's reasoning |
| `DRIFT_LLM_EVERYWHERE.md` | The inline LLM doing the context-aware analysis at every interaction |
| `DRIFT_BOUNDED_TOKEN_ECONOMY.md` | Cost-graduated review for borderline cases; biCoin cost for override |
| `BI_SOVEREIGN_COLONIES.md` | International-law floor (§8 above); per-colloquial checker calibration |
| `DRIFT_RETRACT_AND_CORRECT.md` | Disputing LLM judgment via retract-and-correct flow |
| `DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md` | The private-message architecture; encryption + intent layer separation |
| `DRIFT_RETRACT_NOT_DELETE.md` | The chain entry persistence + wrapper accumulation for both public and private flags |
| `SOLACE_USP.md` | Context-aware bounded discipline IS part of the USP — keyword filters are structurally limited; LLM-context is the difference |
| `DRIFT_BRAND_VOICE.md` | "Pro-accountability" voice; "talking is fine, planning is bounded" |

---

## §11. Risks and mitigations

### Risk: LLM misclassification

The LLM may misjudge a borderline case — flag genuine
research as planning, or miss genuine planning framed as
research.

**Mitigations:**

- Cost-graduated review (biCoin to override) gives users
  recourse for false positives
- Human reviewers see the LLM's reasoning + context +
  prior pattern; they can override LLM errors
- Pattern detection across user wrapper aggregates
  catches sophisticated framing attempts (false negatives)
- `wrapper.flags[].checker_version` tracks LLM
  improvements over time; old judgments don't bind new
  versions
- Disputed judgments go to formal appeal (legal team
  + per-jurisdiction counsel)

### Risk: chilling effect on legitimate inquiry

Even if the LLM correctly recognises research framing,
users may self-censor for fear of being flagged.

**Mitigations:**

- The flag itself is not the punishment — it's just a
  recording. Dismissal is free for legitimate inquiry.
- Wrapper aggregates show user pattern; researchers,
  journalists, academics build a wrapper history that
  the LLM recognises and weights
- Transparency: the LLM's reasoning is visible to the
  user. They can see why they're being flagged and
  challenge it.
- Professional verification (opt-in): researchers can
  link their wrapper to professional credentials, which
  the LLM uses to calibrate context

### Risk: jurisdictional override

A sovereign might require keyword-based moderation (more
restrictive than context-aware).

**Mitigations:**

- Per-jurisdiction handling (per `BI_SOVEREIGN_COLONIES.md`)
  — the LLM's calibration adjusts for the colony's
  bounded-discipline norms
- The international-law floor is the *minimum*; sovereigns
  can require more, but not less
- Per-jurisdiction conflict resolution via Justin Case
  + jurisdictional counsel
- Users in restrictive jurisdictions can access wider
  bounds via cross-jurisdiction routing (with legal
  implications they must weigh)

### Risk: LLM as the surveillance vector despite claims otherwise

Critics may argue the LLM IS surveillance regardless of
where it runs.

**Mitigations:**

- Open-source the LLM checker (verifiable that it does
  what the docs say)
- Cryptographic guarantees on what the LLM emits to the
  chain (wrapper records *facts of flags*, not *content*)
- User can read their own wrapper aggregate; full
  transparency to the data subject
- Audit log (`wrapper.access_log`) records who queried
  what; access itself is logged
- Privacy review by independent auditors (GDPR DPIA,
  similar processes per jurisdiction)

### Risk: false sense of security from "the LLM will catch it"

Users may relax their own discipline because they
assume the LLM is doing the work.

**Mitigations:**

- The LLM is bounded discipline at the user's scale, not
  a substitute for user judgment
- Wrapper records dismissals + overrides — patterns of
  "always dismiss" become themselves a wrapper signal
- Cost-graduated moderation puts economic cost on
  override — users feel the cost of dismissing warnings
- Recursive bounded discipline: the LLM checks itself
  (checker version improvements, pattern analysis,
  human review on borderline cases)

---

## §12. What this is NOT

- **Not surveillance.** The LLM is the user's own
  assistant in the user's own client. It scaffolds the
  user's intent; it does not report content to the
  platform without consent (warrant) or report context
  beyond `wrapper.flags[]` event recording.
- **Not keyword censorship.** Words are not bounded;
  intent is. The same word in different contexts
  produces different LLM judgments.
- **Not thought-crime detection.** Asking a question
  about harm in research / journalism / academic /
  authorial context is not flagged. What is flagged is
  composing content with the structural signals of
  planning real harm.
- **Not exempt from international-law floor.** The
  universal floor applies regardless of context, sophis-
  tication, or framing. Genocide incitement dressed up
  as literary analysis is still genocide incitement.
- **Not a guarantee against all harm.** LLM checkers
  have error rates; sophisticated adversaries may slip
  past. Defense-in-depth (checkers + reports + cost-
  graduated economy + wrapper aggregation +
  international-law floor + legal process) is the
  system; no single layer is sufficient.
- **Not platform-specific.** The same context-aware
  principle generalises to any chain-anchored platform
  using LLM-in-every-interaction. Drift is the social-
  platform instance; biIP, biPay, biBrowser all use the
  same principle in their own contexts.
- **Not anti-privacy.** Private contexts preserve
  content from third parties; the LLM is the user's own
  conscience-in-software, not platform spying.

---

## §13. Why filed now

The principle clarifies what bounded discipline IS
(context-aware, intent-layer, LLM-semantic) and what it
ISN'T (keyword censorship, surveillance, thought-crime
detection). This distinction is critical for:

- **Press / journalist explanations**: when a journalist
  writes about Drift, the default assumption is "bounded
  discipline = censorship of certain words." This doc
  explicitly says: bounded discipline = LLM understanding
  what you mean, not keyword matching of what you say
- **AI YouTuber coverage**: substantive architectural
  explanation requires this principle to be locked in
- **Investor pitch**: differentiates Drift from
  mainstream content moderation; the LLM context-
  awareness is a competitive moat (mainstream platforms
  cannot retrofit it without rewriting their moderation
  stack)
- **Sponsor materials**: addresses the "but won't this
  ban my [research / journalism / clinical work]" concern
  upfront
- **Academic submissions**: positions the architecture
  as supporting difficult-but-legitimate conversations,
  not suppressing them
- **Legal opinions**: gives counsel a concrete principle
  to cite when defending Drift against "you should ban
  X" requests (the principle is in code; the LLM's
  reasoning is auditable)

The user's phrasing — **"talking about murder is not the
same as planning one"** — is also the canonical
shareable line. Press, podcasts, AI YouTubers, social
posts can all quote it. The doc operationalises the
phrase.

The private-context extension (§5-§8) is the structural
answer to the "but encrypted DMs are unbounded on every
other platform" criticism. Drift's bounded discipline is
at the intent layer; encryption protects content from
third parties but not intent from the user's own
bounded-discipline assistant.

The recursive self-similarity holds here too: the LLM
that distinguishes literary discussion from threats also
distinguishes research inquiry from planning, also
distinguishes therapist-patient from genuine self-harm
planning, also distinguishes investigative journalism
from criminal coordination. Same context-aware principle,
applied recursively across every category of difficult
conversation.

---

**End of doc.**
