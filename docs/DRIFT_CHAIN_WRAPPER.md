# Drift — The Chain Wrapper (queryable metadata around the immutable chain)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names the
> structural separation between the **immutable chain entry**
> (the witness layer: SHA, timestamp, state, content field
> which can be emptied but never altered) and the **chain
> wrapper** (the queryable metadata layer: flags, override
> receipts, reports, investigations, state history, access
> log). Wrapper updates are themselves chain events,
> producing a recursive append-only structure. User-level
> wrapper aggregation distinguishes patterned adversarial
> evasion from healthy public-discourse retraction. Composes
> with `docs/DRIFT_RETRACT_NOT_DELETE.md` (the state machine
> the wrapper records), `docs/DRIFT_EVIDENCE_AND_RESTITUTION.md`
> (the chain-as-mens-rea pattern the wrapper supplies),
> `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` (the cost-graduated
> moderation the wrapper documents),
> `docs/DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md` (the
> privacy model the wrapper extends), `docs/SOLACE_USP.md`
> (the structural USP the architecture supports), and the
> Mandela / d=11 security layer specification.
> **License:** MIT.

---

## §1. The structural insight

Drift's chain is two layers:

1. **Chain entry (immutable)** — the witness. Records that
   a post was made: SHA, timestamp, prev_hash, author,
   state. The content field can be emptied (delete, GDPR
   erasure) but never altered while present, never removed
   entirely. The SHA persists forever.

2. **Chain wrapper (queryable)** — the context. Records
   *what happened around* the post: checker flags at
   posting time, override receipts (biCoin + acknowledgment
   text), user reports, investigation citations, state
   transitions, access log. Wrapper updates are themselves
   chained events (append-only).

The wrapper is anchored to the chain entry's SHA. Wrapper
changes do not mutate the chain entry; they append new
wrapper events to the chain. This produces a recursive
property: the chain records facts about the chain, all the
way down.

The chain is the witness. The wrapper is the testimony.

---

## §2. Chain entry (immutable layer)

Per `DRIFT_RETRACT_NOT_DELETE.md` §11, every post that has
ever been made has a permanent chain entry. State varies;
existence does not.

```
ChainEntry {
  sha: bytes              # content-addressed identifier
  prev_hash: bytes        # links to previous entry in chain
  timestamp: UTC          # immutable; when post was made
  author_sha: bytes       # identifies author (pseudonymous)
  state: enum             # active / deleted / retracted /
                          # private / restricted / gdpr-erased /
                          # frozen / court-ordered-redacted
  content: bytes | empty  # post text; can be emptied; never
                          # altered while present
}
```

State transitions are recorded in the wrapper (§3), not in
the chain entry itself. The chain entry's `state` field is
the *current* state; the history of how it got there lives
in the wrapper's `state_history`.

**Lookup response is always 100% accurate.** Every SHA ever
issued has a chain entry forever. The response varies by
state:

- `active`: returns content + wrapper
- `deleted`: returns "post deleted by user on date X"
  (content empty, wrapper has deletion event)
- `retracted`: returns "user has publicly retracted; content
  preserved under retention policy" (content available to
  warrant)
- `private`: returns "private content" (visible only to
  designated audience)
- `gdpr-erased`: returns "content erased under GDPR; event
  metadata preserved per legal-claims exemption"
- `frozen`: returns "under investigation" (chain + wrapper
  read-only)

Never 404. The existence answer is always yes.

---

## §3. Chain wrapper (queryable metadata layer)

The wrapper holds everything that is *about* the post but
not *of* the post:

```
ChainWrapper {
  entry_sha: bytes               # references ChainEntry

  flags: list[Flag] {
    checker: str                 # "hedge", "aggression",
                                 # "safety", "spam", etc.
    level: enum                  # INFO / WARN / FAIL
    timestamp: UTC
    llm_output: str              # what the checker said
    checker_version: str         # for audit trail
  }

  override: Override | None {
    bicoin_paid: int             # amount of biCoin paid to
                                 # override the warning
    timestamp: UTC               # when the override click
                                 # was made
    acknowledgment_text: str     # the exact text the user
                                 # clicked through ("I
                                 # understand this post may
                                 # be flagged for X; if I
                                 # proceed, I accept the
                                 # retention obligation")
  }

  reports: list[Report] {
    reporter_sha: bytes          # who reported (pseudonymous)
    timestamp: UTC
    reason: str                  # report category
    detail: str | None           # free-text detail
  }

  investigations: list[Investigation] {
    warrant_sha: bytes           # chain-anchored warrant
                                 # reference
    jurisdiction: str            # which legal system
    status: enum                 # open / closed / dismissed
    citation_text: str           # how this post was cited
  }

  state_history: list[Transition] {
    from_state: enum
    to_state: enum
    timestamp: UTC
    actor: bytes                 # user / mod / legal / system
    reason: str | None
  }

  access_log: list[Access] {
    querier_sha: bytes           # who queried (pseudonymous;
                                 # legal queries via Mandela
                                 # resolve to real identity)
    timestamp: UTC
    authority: str               # "public" / "platform" /
                                 # "warrant" / "mens-rea-freeze"
    response_state: enum         # what state was returned
  }
}
```

The wrapper is *the testimony around the witness*. It tells
investigators / legal / platform / Mandela not just "yes
this post exists" but "here is what flagged on it, here is
what was overridden, here is the audit trail of who has
looked at it."

---

## §4. Wrapper updates are themselves chained

Every wrapper update (flag addition, report submission,
state transition, access log entry, investigation citation)
is itself an append-only event:

```
WrapperEvent {
  sha: bytes                     # content-addressed
  prev_wrapper_event_sha: bytes  # chains wrapper events
  entry_sha: bytes               # which ChainEntry this is
                                 # about
  event_type: enum               # flag_added / override_paid
                                 # / report_filed /
                                 # state_changed /
                                 # investigation_cited /
                                 # access_logged
  payload: bytes                 # event-specific data
  timestamp: UTC
}
```

This means the wrapper itself has a tamper-evident audit
trail. A flag cannot be retroactively added or a report
retroactively removed — every change is a new chained
event. The current wrapper state is the fold of all wrapper
events applied to the chain entry.

**Three properties this gives:**

1. **Content immutability + metadata accumulation** — chain
   content is fixed (or emptied); wrapper grows over time
   as flags / reports / investigations are added. No
   conflict between the two.

2. **Wrapper changes are themselves cryptographically
   chained** — every flag add, every report, every state
   transition is its own append-only event with SHA + prev
   hash. The audit trail is mathematical, not policy.

3. **Forensic queries become structural** — "show all posts
   by user X with FAIL flags that were posted anyway" =
   `wrapper.override.bicoin_paid > 0 AND
   wrapper.flags.level == FAIL`. Legal/audit does not need
   bespoke infrastructure; it is a query on the wrapper
   graph.

---

## §5. Mens rea evidence lives in the wrapper

The documented informed consent that makes
retract-not-delete legally defensible is captured in the
wrapper:

- `override.bicoin_paid` — positive action with cost
- `override.acknowledgment_text` — exact text the user
  clicked through (e.g., "This post may be flagged for
  harassment; if you proceed, you accept that this post
  will be retained indefinitely even if you later request
  deletion. Cost: 5 biCoin.")
- `override.timestamp` — the consent moment
- `flags` at posting time — what the user was warned about

Three weeks later, if the user retracts the post or
requests deletion, the chain shows the post existed; the
wrapper shows the user knew the risk, paid the override
fee, and proceeded anyway. The retention obligation is
documented informed consent, not platform fiat.

This is the difference between "the platform decided to
keep this" (legal exposure for the platform) and "the user
agreed to keep this at the moment of posting" (legal cover
via documented mens rea).

---

## §6. User-level wrapper aggregation: the adversary signature

Aggregating wrapper data across a user's posts produces a
**retraction history** that becomes a behavioral signature.

Quiet-adversarial pattern:

1. Post borderline content that passes checkers (subtle
   phrasing, dog-whistle, coded language)
2. Get engagement / harm done before reports accumulate
3. Quietly retract before report-triggered review
4. Repeat

Under the wrapper model, each retraction is a
`state_history` event. The user's aggregate wrapper records
the pattern.

Detection becomes a query on the wrapper graph:

- **High retraction rate** vs population baseline:
  `COUNT(state_history WHERE to_state = retracted) /
   COUNT(posts) > threshold`
- **Fast retraction window** (post→retract in
  minutes-to-hours): `MEDIAN(retract_timestamp -
  post_timestamp) < window` — tactical-escape signature
- **Topic clustering** in retracted content: NLP analysis
  on retracted-post content shows topical concentration
  (harassment-campaign signature)
- **Pre-report retraction** (retract before first report):
  `retract_timestamp < first_report_timestamp` —
  anticipating-moderation signature
- **Cross-user coordination** (multiple users retract
  same-topic posts in same time window): clustering across
  user wrappers — brigading signature

No new infrastructure required. Just queries on the chained
graph.

**The structural elegance: the adversary's evasion
generates the signal.** Every retraction made to escape
consequences becomes a chain entry that documents the
pattern. The more they evade, the stronger the fingerprint.
Innocent users would typically have low retraction rates;
patterned bad-actors accumulate measurable histories.

This catches **patterns**, not first-time offenders. A user
who posts one borderline thing and retracts has thin
signal; the system needs N retractions before the pattern
crystallizes. That is fine for repeat adversaries; it does
not catch single-shot harm. The other layers (LLM checkers,
user reports, cost-graduated moderation, override-fee
documentation) cover single-shot; the wrapper aggregation
catches the patterned. Defense-in-depth, not single point.

---

## §7. The inverted positive signal: retract-to-acknowledge

The retraction pattern also captures **healthy public
discourse**. A user who posts, gets disagreement, reflects,
and retracts with acknowledgment generates the *same kind*
of history but with different qualitative markers:

| Marker | Tactical evasion | Healthy acknowledgment |
|---|---|---|
| Retract timing | Before first report | After replies/reports |
| Acknowledgment text | None / minimal | Public explanation |
| Topic clustering | Concentrated on targets | Distributed across topics |
| Post→retract latency | Minutes-to-hours | Hours-to-days |
| Subsequent posts | Same pattern repeats | Behavior changes |
| Override fee paid | Often (pushed through warnings) | Rarely |

Healthy public discourse looks structurally different from
tactical evasion, and the chain records data that can
distinguish the two. A platform-friendly framing: **Drift
rewards users who acknowledge being wrong**. The
retract-to-acknowledge pattern is itself a positive trust
signal in the user's wrapper aggregate, and can feed into
Drift's user-level reputation system.

This matters for the brand voice: Drift is not
anti-deletion; it is **pro-accountability**. A user who
acknowledges and retracts is exhibiting bounded discipline.
The pattern that gets flagged is the one that uses
retraction *as a tool for escape*, not the one that uses it
*as a tool for accountability*.

→ See `docs/DRIFT_RETRACT_AND_CORRECT.md` for the operational
extension of this section: the link-retraction-to-correction
feature (bidirectional chain reference, proactive LLM
suggestion at retract moment, `corrections_filed_self` as
positive trust signal in the wrapper aggregate). That doc
operationalises the qualitative markers in this table into
concrete quantitative wrapper fields and a Drift UX flow.

---

## §8. Mandela / d=11 security layer integration

The Mandela module (security; d=11 authority layer per
`BRT-engine/solace_os.py`) is the natural consumer of
user-level wrapper aggregates. Mandela queries the wrapper
graph for patterns; surfaces flagged accounts to platform
moderators / legal team / law enforcement liaison when
warranted; gates higher-trust features (e.g., publishing,
high-distribution posts, marketplace seller status) on
clean wrapper aggregates.

Mandela does not delete or retract on behalf of users.
Mandela queries. The platform takes action based on
queries; the chain records the actions; the wrapper records
the chain. Recursive bounded discipline.

The d=11 authority register is the right home because:

- d=11 is the authority layer in the dimensional hierarchy
- The wrapper graph aggregates across users, which is a
  d=11-scope operation (not within-user d=4)
- Privacy: pseudonymous user identifiers in the wrapper
  resolve to real identities only via Mandela's authority
  register, which is gated on warrant / legal-process

---

## §9. Composition with other Drift docs

This doc is foundational across the post-handling stack.
Cross-references:

| Doc | How wrapper composes |
|---|---|
| `DRIFT_RETRACT_NOT_DELETE.md` | State transitions recorded in `wrapper.state_history`; investigator UX reads wrapper for context |
| `DRIFT_EVIDENCE_AND_RESTITUTION.md` | mens-rea evidence lives in `wrapper.override` + `wrapper.flags`; chain-as-witness pattern uses both layers |
| `DRIFT_BOUNDED_TOKEN_ECONOMY.md` | cost-graduated moderation costs recorded in `wrapper.override.bicoin_paid`; biCoin transaction is the consent receipt |
| `DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md` | privacy state and access permissions queryable via `wrapper.access_log` |
| `DRIFT_LLM_EVERYWHERE.md` | LLM checker outputs at posting time are `wrapper.flags[].llm_output` |
| `SOLACE_USP.md` | the chain+wrapper architecture is the structural USP that bolted-on AI cannot replicate |
| `BICOIN_BIDRIFT_FINANCE.md` | per-jurisdiction handling of GDPR / warrants intersects with `wrapper.investigations[].jurisdiction` |

---

## §10. Risks and mitigations

### Risk: wrapper graph becomes the surveillance apparatus

The same graph that catches adversaries is, by structure, a
record of every user's post-handling history. Without
discipline this would be a panopticon.

**Mitigations:**

- Wrapper access requires authority — public queries see
  only post-state and timestamp; aggregate queries (across
  users, across posts) require Mandela authorisation
- Pseudonymous user identifiers at the wrapper level;
  real-identity resolution requires warrant via Mandela
- Audit log (`wrapper.access_log`) records who queried
  what, when, under what authority — surveillance of the
  surveillers
- User has read access to their own wrapper aggregate —
  transparency to the data subject (GDPR-aligned)

### Risk: wrapper-update chain grows unbounded

Every flag, every report, every access becomes a wrapper
event. For a high-traffic platform, this is a lot of
chained writes.

**Mitigations:**

- Wrapper events are small (SHA + event_type + small
  payload)
- Compression: time-windowed batching for low-importance
  events (e.g., access_log entries can batch per hour)
- Sharding: per-user wrapper chains can be parallel to the
  global chain
- Old wrapper events can be archived (not deleted; archived
  with merkle-root reference) after legal-retention window
  expires

### Risk: malicious wrapper inflation (DOS via reports)

A bad actor could try to flood a target's wrapper with
false reports to make them appear suspicious.

**Mitigations:**

- Report submission costs biCoin (rate limiting)
- Reporter wrapper is also tracked — pattern of
  false-positive reports flags the reporter as adversarial
- Reports require category + (optional) detail; pattern of
  empty/spammy reports is itself a signature
- Mandela queries weight reports by reporter trust score

### Risk: jurisdictional conflicts on retention rules

Different jurisdictions have different rules for what must
be retained vs erased. EU GDPR requires erasure on request
for non-essential data; US legal-claims preservation can
require retention.

**Mitigations:**

- Per-jurisdiction handling via `BICOIN_BIDRIFT_FINANCE`
  framework
- `wrapper.investigations[].jurisdiction` records which
  legal system requires retention
- Conflicts resolved by Justin Case (law module) routing
  to the relevant jurisdictional legal team

### Risk: false-positive pattern matching

The retraction-rate-as-signal pattern (§6) could flag
legitimate users whose retraction rates are high for
benign reasons (typo corrections, frequent
mind-changing, content-creator iteration).

**Mitigations:**

- Patterns are signals to Mandela for review, not
  automatic verdicts
- Review involves human judgment (platform moderators,
  legal team) on the surfaced data
- The qualitative markers from §7 (acknowledgment text,
  topic distribution, post→retract latency, override
  fee usage) distinguish benign from adversarial
  retraction patterns; aggregate detection uses the
  combined signal not just rate
- User has access to their own aggregate and can
  surface explanations if flagged

---

## §11. What this is NOT

- **Not a content-moderation tool.** The wrapper records
  what moderation decisions were made (checker flags,
  overrides, reports). It does not make the decisions.
  Moderation is in the LLM checkers, the cost-graduated
  economy, and Mandela/legal review.
- **Not a guarantee of catching adversaries.** Pattern
  detection requires N events; sophisticated single-shot
  attackers may slip through. Defense-in-depth (checkers
  + reports + cost-graduated economy + wrapper
  aggregation) is the system; no single layer is
  sufficient.
- **Not a public surveillance system.** Wrapper access is
  authority-gated; aggregate queries require Mandela
  authorization; access itself is logged.
- **Not Drift-specific.** The chain+wrapper pattern
  generalizes to any platform where chain-anchored audit
  trails are needed (Solace OS, biIP, biCoin
  transactions). Drift is the social-platform instance.
- **Not a replacement for legal process.** Warrant
  enforcement, evidence collection, jurisdictional
  handling all flow through Justin Case + legal team. The
  wrapper *supports* legal process by providing
  queryable, chained, tamper-evident records; it does not
  adjudicate.
- **Not a perfect substitute for human judgment.** The
  patterns the wrapper surfaces are signals, not verdicts.
  Mandela queries flag accounts for review; the review
  involves humans (platform moderators, legal team) making
  decisions on the surfaced data.

---

## §12. Why filed now

The retract-not-delete architecture has the wrapper
*implicitly* — every retraction state implies someone
recorded the transition, someone preserved the prior
content, someone has the audit trail. Filing the wrapper
explicitly makes the pattern accessible to the rest of the
architecture: bounded token economy can reference
`wrapper.override.bicoin_paid`; evidence-and-restitution can
reference `wrapper.flags` + `wrapper.override`; private-posts
can reference `wrapper.access_log`; Solace USP can point at
the chain+wrapper as the structural distinction from
bolted-on-AI competitors.

The wrapper is also the natural home for the
**geometric-fingerprint-via-cadence** intuition surfaced
much earlier in the session. Cadence is timing data. The
wrapper records timestamps on every event (post, flag,
override, report, retract, access). Aggregate cadence
analysis (post→retract intervals, between-post intervals,
report-response intervals) extracts user behavioral
fingerprints from the wrapper graph.

Filing also lets the downstream docs (Mandela
specification, Justin Case legal-routing spec, biCoin
transaction-handling) reference a single canonical wrapper
schema rather than each re-inventing the metadata layer.

The retract-not-delete doc named the *what* (chain entry
permanent, content emptyable). The wrapper doc names the
*how* (the queryable metadata layer wrapping each entry,
itself chained, with user-level aggregation as adversary
signature). Together they form the bounded-discipline
post-handling stack.

---

**End of doc.**
