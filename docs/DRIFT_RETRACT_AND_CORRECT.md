# Drift — Retract and Correct (the bounded-discipline growth pattern)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names the
> structural feature where retracting a post triggers a
> proactive Drift-LLM suggestion to file a corrective post,
> linked bidirectionally to the retracted post via the chain.
> Both `ChainEntry` (new post's `corrects` field) and the
> retracted post's `ChainWrapper.state_history` reference each
> other by SHA. Aggregate `corrections_filed` count in the
> wrapper becomes a positive trust signal (Mandela-queryable).
> Cultural norm: Drift rewards intellectual humility.
> Structural norm: adversary differentiation sharpens because
> tactical evaders retract silently while healthy users
> retract + correct + tag. The recursive property: this
> framework's development methodology (file → discover gap →
> file new doc + reference back → push → repeat) is the same
> bounded-discipline pattern Drift offers its users.
> Composes with `docs/DRIFT_CHAIN_WRAPPER.md` (§7 — the
> qualitative markers this doc operationalises),
> `docs/DRIFT_RETRACT_NOT_DELETE.md` (the retract state this
> doc extends), `docs/DRIFT_LLM_EVERYWHERE.md` (the inline-LLM
> that surfaces the suggestion),
> `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` (the cost model;
> corrective posts may be cheaper than standard or free),
> `docs/DRIFT_BRAND_VOICE.md` (the "pro-accountability" voice
> the pattern instantiates), and `docs/SOLACE_USP.md` (the
> structural USP this pattern instantiates).
> **License:** MIT.

---

## §1. The recursive property: framework methodology IS the user pattern

The single structural insight: this framework's own
development methodology — file a doc → discover a gap →
file a new doc referencing the previous → push to the
chain → repeat — IS the bounded-discipline pattern Drift
offers its users.

We do not edit the past. We append. When this Claude and
the user surface a gap in `DRIFT_RETRACT_NOT_DELETE`, we
do not silently revise it; we file `DRIFT_CHAIN_WRAPPER`
referencing it. When the wrapper doc has §7 with only
qualitative markers for healthy retraction, we do not
silently rewrite §7; we file this doc and add a
forward-pointer.

Each commit is a SHA. Each new doc references the prior.
The chain records every step. **The framework's
methodology is the framework's product.**

A Drift user retracts a post — the same protocol:

- Retract the post publicly (`state_history` records the
  transition; previous content preserved per
  retract-not-delete)
- File a new post with the corrective content
- Tag the new post to the retracted post (`corrects: [SHA]`)
- The chain records the bidirectional link
- The user's wrapper accumulates a `corrections_filed`
  count

The user's intellectual growth becomes a chained,
queryable, tamper-evident record. Same shape as the
framework's development. Recursive self-similarity at
every scale.

The user named it: **"when we find holes we SHA a new
response"**. That is the canonical phrasing for the
protocol. Append-only chain is the substrate; bounded
discipline is the protocol; LLM-in-every-interaction
surfaces the pattern as suggestion; user agency consents
via biCoin / acknowledgment text.

---

## §2. The link-retraction-to-correction feature

When a user retracts a post on Drift, the inline Drift LLM
proactively surfaces:

> "Would you like to make a corrective post? We can link
> it to this retraction so others see your updated
> thinking."

If the user agrees, the compose flow:

1. Opens a new post composer with the retracted post quoted
   above the input
2. Provides scaffolding prompts: "What changed your mind?",
   "What is the updated thinking?", "What evidence
   surfaced?"
3. Optionally suggests bounded-discipline framing for the
   correction (without enforcing — the user retains
   authorship)
4. On submission, the new `ChainEntry` includes a
   `corrects: [retracted_post_sha]` field
5. The retracted post's `ChainWrapper.state_history` gets a
   new event: `event_type: "corrected_by"`, `payload:
   {corrective_post_sha}`
6. Both chain entries are bidirectionally linked

Investigator / public queries on either post now return
both:

- Query the retracted post → response includes
  `corrected_by: [SHA of corrective post]`
- Query the corrective post → response includes
  `corrects: [SHA of retracted post]`

The reader sees the full intellectual arc, not just the
endpoint.

---

## §3. Bidirectional chain reference (technical spec)

```
ChainEntry (corrective post) {
  sha: bytes
  prev_hash: bytes
  timestamp: UTC
  author_sha: bytes
  state: enum                    # active by default
  content: bytes                 # the corrective text
  corrects: list[bytes]          # SHAs of posts being corrected
                                 # (usually 1, but can be
                                 # multiple if user is
                                 # consolidating corrections)
}
```

Wrapper event on the retracted post:

```
WrapperEvent {
  sha: bytes
  prev_wrapper_event_sha: bytes
  entry_sha: bytes               # SHA of retracted post
  event_type: "corrected_by"
  payload: {
    corrective_post_sha: bytes
    author_match: bool           # true if same author
                                 # (most common case);
                                 # false if community
                                 # correction (see §3.2)
  }
  timestamp: UTC
}
```

### §3.1 Same-author correction (the common case)

Author of retracted post is also author of corrective post.
Wrapper event has `author_match: true`. Aggregate
`wrapper.corrections_filed_self` is a positive trust signal.

### §3.2 Community correction (rare but valid)

A different author posts a correction tagged to someone
else's retracted post. Wrapper event has `author_match:
false`. The original author can endorse, dispute, or
ignore the community correction. Aggregate
`wrapper.community_corrections_received_and_endorsed`
is also a positive trust signal — willingness to accept
correction from others.

---

## §4. Wrapper aggregation: positive trust signals

The retract-and-correct pattern adds queryable positive
markers to the user-level wrapper aggregate (complementing
the adversary-detection signals from
`DRIFT_CHAIN_WRAPPER.md` §6):

| Marker | What it measures |
|---|---|
| `corrections_filed_self` | Posts the user has filed as corrections to their own prior posts |
| `community_corrections_endorsed` | Corrections from other users the user has accepted |
| `correction_lag` | Time from retraction to correction (shorter = more proactive intellectual honesty) |
| `correction_reach` | Engagement on corrective posts vs original retracted posts (high reach = correction propagates) |
| `correction_topic_diversity` | Topical distribution of corrections (concentrated suggests gaming; distributed suggests genuine discipline) |

Mandela queries can use these to:

- Boost reputation for users with sustained correction
  patterns
- Surface "thoughtful contributor" status (visible to
  others; opt-in)
- Reduce cost-graduated moderation thresholds for users
  with high correction signals — earned trust through
  demonstrated bounded discipline

The wrapper distinguishes patterns *quantitatively*:

- **Retract-and-correct user**: high
  `corrections_filed_self`, moderate retraction rate,
  longer post→retract latencies, follow-up post visible
- **Retract-only user**: zero `corrections_filed_self`,
  high retraction rate, short post→retract latencies, no
  follow-up

The second is the tactical evasion pattern from
`DRIFT_CHAIN_WRAPPER.md` §6. The first is the healthy
discourse pattern. Same retraction count; different
trajectory; wrapper records the difference.

---

## §5. Drift's proactive suggestion (LLM-in-every-interaction)

The retract-and-correct flow is not a feature users have
to discover. It is surfaced by Drift's inline LLM at the
exact moment the user has the agency to use it: the
retract click.

This composes with `docs/DRIFT_LLM_EVERYWHERE.md`. The
inline LLM is already present at every interaction. It
already runs the checker pass before posting. At retract,
it runs a complementary pass:

- "Why are you retracting?" (optional free-text)
- "Would a corrective post help others?" (yes/no/dismiss)
- "Here is a starter prompt: [scaffolding]"

The suggestion is bounded:

- Always optional (user can retract silently)
- The cost is reduced or zero for corrective posts (per
  `DRIFT_BOUNDED_TOKEN_ECONOMY.md` extension — corrective
  posts reduce platform harm, not increase it)
- The suggestion text is itself bounded-discipline-clean
  (no shaming, no pressure, just opening the path)
- The user can dismiss with no penalty; the wrapper does
  not record dismissals as negative signal

This is the LLM-in-every-interaction architecture working
as intended: the platform's bounded discipline is not a
gate after the fact; it is a scaffold offered in real
time.

---

## §6. Cultural norm shaping

Current platforms reward outrage and punish acknowledgment.
Saying "I was wrong" is socially expensive on most existing
networks because:

- The retraction button is "delete" — silent, with
  plausible deniability
- Quote-tweet culture rewards mockery of the original post,
  not engagement with the corrected version
- Algorithm amplifies controversy, not correction
- The pattern of acknowledging error is rare → rare =
  weird → users avoid it

Drift inverts the gradient:

- Retract is *public* (state_history visible to viewers)
- Correction is *suggested by the platform* (LLM proactively
  surfaces the path)
- Correction reaches readers of the original (via the
  bidirectional link)
- `corrections_filed_self` is a *positive* trust signal,
  not a negative reputation marker
- "I was wrong about this" can become culturally more
  common because the platform makes it cheap and the
  pattern is rewarded

The norm-shaping mechanism is the LLM suggestion + the
positive trust signal + the bidirectional visibility. Each
piece amplifies the others. Once the norm is established,
new users absorb it from the visible cultural pattern, not
from documentation.

---

## §7. Adversary differentiation sharpens

The wrapper doc §6–§7 distinguish tactical evasion from
healthy acknowledgment via qualitative markers (timing,
acknowledgment text, topic distribution).
Retract-and-correct adds a *quantitative* marker that is
structurally hard to game:

A tactical evader could try to *fake* the
retract-and-correct pattern by filing corrective posts to
escape detection. But:

1. **Corrective posts incur engagement** — they are visible
   to the audience of the original post. If the
   "correction" is empty or insincere, readers notice and
   report.
2. **Corrective posts are checked by Drift LLM** — same
   checker pass as any post. Empty / dog-whistle /
   coded-language corrections trip the checker.
3. **The wrapper records the correction content** — over
   time, an adversary's corrective posts cluster
   topically with their retractions, revealing the
   pattern.
4. **Endorsement signal** — if the corrective post does
   not receive `community_corrections_endorsed` from
   readers (e.g., via emoji react or response), it has
   weak signal weight. Adversaries cannot game
   endorsements because endorsements are themselves
   chained.
5. **Cost asymmetry** — tactical evasion at scale requires
   many fake corrections; each correction costs biCoin
   (even if reduced); the economic cost compounds.

The adversary cannot fake their way out. Either they
genuinely engage in the bounded discipline pattern (in
which case they are no longer an adversary), or their
fake corrections accumulate detection signals.

---

## §8. Public intellectual humility as queryable history

A user's wrapper aggregate, queried over time, shows their
intellectual growth trajectory:

- "User X has filed 23 corrections to their own posts
  over the last year, with average correction_lag of 4
  days. Their corrective posts have median engagement
  2.3× their retracted posts' engagement."
- "User Y has endorsed 14 community corrections,
  acknowledging where readers identified errors. 12 of
  those corrections changed their subsequent posting
  pattern."
- "User Z has zero corrections filed. Their retraction
  rate is 18% (3× population baseline). Their median
  post→retract latency is 47 minutes."

User X and Y are visibly thoughtful contributors. User Z
is visibly evading. The wrapper records the trajectory.

This is *not* surveillance in the traditional sense
because:

1. The data is the user's own actions (their posts,
   their retractions, their corrections) — they
   generated it
2. The user has read access to their own aggregate
3. The aggregate is opt-in for public display (or
   private to the user; or visible only to specific
   audiences)
4. Aggregate queries from third parties go through
   Mandela authorization
5. The pattern is intentional: building bounded
   discipline into the platform requires the discipline
   to be *visible* — invisible discipline is policy,
   visible discipline is structure

A Drift user can also opt to make their wrapper aggregate
public as a portfolio of intellectual growth. Recruiters,
collaborators, friends, communities can see "this person
updates their views with evidence" as positive signal —
not "this person was wrong once" as stigma.

---

## §9. Composition with other Drift docs

| Doc | How retract-and-correct composes |
|---|---|
| `DRIFT_CHAIN_WRAPPER.md` | §7 (qualitative markers) gets operationalised here; new wrapper fields `corrections_filed_self`, `community_corrections_endorsed`, `correction_lag`, `correction_reach`, `correction_topic_diversity` |
| `DRIFT_RETRACT_NOT_DELETE.md` | the retract action this doc extends; same state machine; corrective posts get new `ChainEntry` with `corrects` field |
| `DRIFT_LLM_EVERYWHERE.md` | the inline-LLM surfaces the retract-and-correct suggestion at the retract moment |
| `DRIFT_BOUNDED_TOKEN_ECONOMY.md` | corrective posts get reduced/zero biCoin cost (they reduce platform harm); cost-graduated moderation thresholds reduced for users with high correction signals |
| `DRIFT_BRAND_VOICE.md` | the "pro-accountability" voice this doc instantiates; "Catch the drift" includes "catch your own drift" |
| `SOLACE_USP.md` | structural USP — built-in correction protocol that bolted-on AI cannot replicate; agenda alignment because Drift profits from intellectual growth, not outrage |
| `DRIFT_EVIDENCE_AND_RESTITUTION.md` | corrective posts are themselves chain-anchored events; restitution path includes "post a public correction" as a remediation option |
| `DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md` | private posts can also be retracted-and-corrected; the pattern works at all visibility levels |

---

## §10. Risks and mitigations

### Risk: forced-correction culture

If correction becomes the norm, users who genuinely
believe their original post and do not want to correct
could feel pressured to file fake corrections.

**Mitigations:**

- The suggestion is always optional; users can retract
  silently without correction
- Disagreement is preserved on the chain — users can
  retract a post stating "I am taking this down due to
  harassment, not because I was wrong" and that
  retraction note is part of the wrapper
- Forced correction would itself be a pattern detectable
  via wrapper analysis (corrections without conviction
  cluster differently)
- The platform's bounded discipline applies
  symmetrically: users should not be forced to apologize
  for ideas they still believe; users should not be
  allowed to harm others without consequence

### Risk: community corrections as harassment vector

A bad actor could spam corrective posts targeting another
user's retracted posts to manufacture visibility.

**Mitigations:**

- Community corrections require the *original author* to
  endorse, dispute, or ignore — unendorsed corrections
  do not feed into the original author's
  `community_corrections_endorsed` signal
- Pattern of unendorsed community corrections from a
  single source = harassment signature (detectable by
  Mandela)
- Cost: filing a community correction costs biCoin
  (rate limiting)
- Disputed community corrections are themselves chained
  events; the original author's dispute is public

### Risk: corrective posts as evidence-laundering

A bad actor retracts a damaging post + immediately files
a "correction" that minimises the harm, hoping the
correction supersedes the original in legal proceedings.

**Mitigations:**

- The chain preserves the original retracted post (per
  retract-not-delete) — content is retained for legal
  warrant
- The wrapper records the correction's content, timing,
  and `correction_lag` — fast self-serving corrections
  are detectable
- Legal warrant retrieves the full chain history, not
  just the latest state — the laundering attempt is
  itself evidence

### Risk: gaming the trust signal

A user with no genuine intellectual humility files
formulaic corrections to inflate
`corrections_filed_self` for reputation.

**Mitigations:**

- LLM checker pass on corrections — formulaic /
  repetitive / contentless corrections trip the checker
- Engagement signal — corrective posts that do not
  receive endorsements / engagement have weak signal
  weight
- Topic diversity — corrections clustered on a narrow
  topic suggest gaming; corrections distributed across
  posting history suggest genuine discipline
- Time distribution — corrections all filed in burst
  suggest gaming; corrections distributed over time
  suggest sustained practice

---

## §11. What this is NOT

- **Not a forced apology mechanism.** Retract-and-correct
  is an opt-in path the platform suggests. Users can
  retract silently. Users can dispute reports. Users can
  keep posts they still believe in even when controversial.
- **Not a denial of accountability for harm.** The
  bounded-discipline pattern is in addition to, not
  instead of, the existing accountability mechanisms
  (cost-graduated moderation, user reports, legal
  warrant). A user who harms others does not escape
  accountability by filing a correction; the correction
  is a remediation option, not an immunity grant.
- **Not unique to Drift in the abstract.** Other
  platforms have edit / quote-correction features. The
  contribution is the *structural integration*:
  chain-anchored bidirectional links + wrapper
  aggregation + LLM proactive surfacing + reputation
  signal + cost asymmetry. The pieces compose; competitors
  would have to rebuild the substrate to replicate the
  architecture.
- **Not a guarantee of healthy discourse.** The pattern
  rewards intellectual humility but does not enforce it.
  Some users will retract silently. Some will not retract
  at all. The architecture creates a gradient toward the
  bounded-discipline pattern; it does not force adoption.
- **Not retroactive for existing platforms.** Other
  platforms cannot easily add this pattern because their
  architectures lack the append-only chain substrate.
  Drift can offer it because Drift's chain is the
  substrate from day one.

---

## §12. Why filed now

The wrapper doc §7 established the qualitative markers
distinguishing tactical evasion from healthy
acknowledgment. The retract-and-correct pattern
operationalises those markers into a concrete feature:
a button, a flow, an LLM prompt, a chain field, a wrapper
aggregate, a trust signal.

Filing now lets:

- Brand-voice doc reference "pro-accountability" with
  concrete operational meaning
- Bounded-token-economy reference corrective-post pricing
- LLM-everywhere reference the retract-suggestion flow
- USP doc reference the structural feature as
  differentiation from bolted-on-AI platforms
- Mandela / d=11 security spec reference the positive
  trust signals as inputs to reputation scoring

The recursive self-similarity is also filed explicitly:
the framework's development methodology (this conversation
— discover → retract → correct → SHA → push) is the same
bounded-discipline pattern Drift offers its users. The
chain records the pattern at every scale. The user named
it: **"when we find holes we SHA a new response"**. That
is the canonical phrasing.

---

**End of doc.**
