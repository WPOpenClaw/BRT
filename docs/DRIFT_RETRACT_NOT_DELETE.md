# Drift — Retract, Don't Delete (chain integrity + investigator-side experience)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names the
> structural decision that **Drift does not have a
> traditional 'delete' button** — instead, users can
> *retract* posts (publicly distance themselves from the
> content) or *make-private* posts (restrict visibility);
> the chain entry persists; the SHA remains searchable;
> investigators see access-state rather than 404. Plus
> the malicious-retraction-protection pattern (bad actors
> cannot use deletion to escape consequences) and the
> GDPR Article 17 compliance path (content-level erasure
> when legally required; chain-anchored event-level
> metadata persists). Composes with
> `docs/DRIFT_EVIDENCE_AND_RESTITUTION.md` (the chain-as-
> mens-rea pattern), `docs/DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md`
> (the post privacy model the retract/private flow
> extends), `docs/DRIFT_BOUNDED_TOKEN_ECONOMY.md` (the
> chain-anchored post infrastructure), `docs/BICOIN_BIDRIFT_FINANCE.md`
> (the per-jurisdiction handling that GDPR compliance
> uses).
> **License:** MIT.

---

## §1. The structural insight

The user named it in chat (2026-05-12):

> *"handling deleted posts that may themselves be
> evidence in some form, so instead of deleting posts
> with a traditional delete button, we have a retract
> button, or make private, if someone maliciously
> retracts or makes private, instead of the investigator
> public or corporate or legal getting, 404 they get
> that the user has made this document private or it
> has been redacted, the sha searched for exists on the
> chain. legal access with warrents etc the normal flow
> allows law enforcement to investigate that users
> chain"*

Three structural moves in one observation:

1. **Drift has no traditional delete button**. The
   chain's integrity guarantee requires that posts
   anchored to the chain persist; deletion would
   undermine the audit trail that every other property
   in the framework depends on (mens-rea evidence;
   restitution; legal recourse; trust panels; etc.).

2. **Users get *retract* and *make-private* as their
   primary controls**. These are user-intent gestures
   that manage public presence without destroying the
   historical record.

3. **Investigators see access-state, not 404**. When
   someone (an investigator, a lawyer, a regulator, a
   journalist, a user) searches by SHA and finds a
   retracted or private post, they get *"this post
   exists; it has been retracted/made-private by the
   author"* — not *"this post does not exist"*. The
   chain remembers; legal access via warrant unlocks
   the content; the audit trail is preserved.

This is the framework's bounded discipline applied to
post-lifecycle management — the chain audit doesn't
become a lie just because a user wants to revise their
public history.

## §2. The post state machine

Every post on Drift exists in one of these states.
Transitions between states are chain-anchored:

| State | Visibility | Searchable by SHA? | Who can read content? |
|---|---|---|---|
| **Active** | Per the post's original privacy setting (per `DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md` §3) | Yes | Per the original privacy setting (public; specific-friends; friends-only; private) |
| **Retracted** | Removed from public view; replaced by a "retracted by author" placeholder | Yes (the SHA is queryable; the placeholder confirms the post existed) | Original author + audit / legal access |
| **Private** (moved from public) | Visible only to the original author | Yes (placeholder confirms a non-public post exists at this SHA) | Original author + audit / legal access |
| **Specific-friends-restricted** (moved from public/friends-only) | Visible only to a curated list | Yes (placeholder confirms restricted-access post exists) | Author + curated list + audit / legal access |
| **GDPR-erased** | Content removed per GDPR Article 17 (or equivalent jurisdictional law) | Yes (placeholder confirms the post existed at this SHA + the erasure event); content irretrievable | None (content is gone; chain only carries event metadata) |
| **Court-ordered redaction** | Content removed per court order | Yes (placeholder shows the redaction order + the issuing court) | Author + court / legal-process access |
| **Mens-rea-flagged** (per `DRIFT_EVIDENCE_AND_RESTITUTION.md`) | Subject to active legal process; cannot be retracted until process completes | Yes (placeholder explains the legal-process freeze) | Legal counsel + court + author |

### §2.1 The state machine transitions

Each transition is a separate chain entry:

```
Active → Retracted          (user action; user retracted on date X)
Active → Private            (user action; user privatised on date Y)
Active → Specific-friends   (user action; user restricted to friends list F on date Z)
Active / Retracted / Private → GDPR-erased  (user GDPR request fulfilled on date G)
Active / Retracted / Private → Court-ordered redaction  (court order received on date C)
Any state → Mens-rea-frozen  (legal process initiated; state freeze on date M)
```

Critically: **the chain entry that records the
transition is itself permanent**. The user can retract;
the retraction event is anchored on chain. The user can
later un-retract (publish again); that's another chain
event. The user can GDPR-erase; the erasure event is on
chain. The lifecycle is fully audit-able even when
content visibility changes.

### §2.2 Why the chain entry can't be deleted (even by GDPR)

GDPR Article 17 governs **personal data**. The chain's
event metadata (timestamp; SHA hash; classification;
cost paid; account_id_hash; state-transition events)
typically does **not constitute personal data under
GDPR** — these are platform-internal audit records that
don't identify the user beyond a pseudonymous hash.

The post **content** can be GDPR-erased (the user has
the right to have their data removed). The framework
implements this by:
1. Receiving the GDPR Article 17 request
2. Validating the request (per
   `BICOIN_BIDRIFT_FINANCE.md` § Cross-border per-
   jurisdiction handling for legal validation)
3. Performing content erasure (the original SHA's
   content is destroyed in the user-owned encrypted
   storage)
4. Chain-anchoring the erasure event (date; jurisdiction;
   evidence-of-validation)
5. Replacing the post with the `GDPR-erased` placeholder
6. Notifying the user the erasure is complete

The chain's audit trail records that:
- A post existed at this SHA
- It was GDPR-erased on this date
- Per this jurisdiction's law (UK GDPR / EU GDPR /
  equivalent)

The audit trail itself is preserved; the user's
personal content is gone. Both are honoured.

## §3. The user-side experience

When a user wants to change a post's visibility, they
see three options (instead of one "delete" button):

### §3.1 Retract

Use case: the user wants to publicly distance themselves
from a previous post. Maybe they changed their mind;
maybe a fact they cited turned out to be wrong; maybe
they realised the post was wrong in hindsight.

UI: a "Retract this post" button. Clicking opens a
brief modal:
- *"Retracting this post will replace it with a
  'retracted by author' notice for public viewers.
  The post will still appear in your private chain.
  The retraction event is chain-anchored. You can
  un-retract later if you change your mind. Continue?"*
- Buttons: [Retract] / [Cancel] / [Add note about why I'm retracting]

The optional "add note about why" is part of the
framework's hedge / retraction discipline (per
`.claude/rules/symbolic-integrity.md`'s retraction-as-
hole pattern). The audit trail records both the
retraction and the user's stated reason.

### §3.2 Make Private

Use case: the user wants to keep the post but remove it
from the audience that originally saw it.

UI: "Make this post private" button (or "Restrict to
friends only" / "Restrict to specific friends").
Clicking opens a modal:
- *"This will change the post's audience setting. The
  post stays in your chain and is visible to you;
  audience changes propagate. Original audience members
  who already saw it will retain access to what they
  already saw (cached on their end), but new
  viewers will see the placeholder."*
- Buttons: [Make Private] / [Restrict to Friends] /
  [Restrict to Specific Friends] / [Cancel]

### §3.3 GDPR-Erase (or local-jurisdiction equivalent)

Use case: the user invokes their legal right to data
erasure.

UI: a "Request GDPR erasure" link (or jurisdictional
equivalent). Clicking opens a modal:
- *"You are requesting that this post's content be
  permanently erased under [your jurisdiction's] data-
  protection law. This action is irreversible — once
  erased, the content cannot be recovered. The chain
  audit trail (date, jurisdiction, erasure event) is
  preserved as legally required. Are you sure?"*
- Buttons: [Yes, Erase] / [Cancel]

If the user proceeds, the system:
1. Validates the request meets the jurisdiction's
   criteria (e.g., GDPR requires specific grounds)
2. Performs the erasure
3. Chain-anchors the event
4. Shows confirmation

### §3.4 What users do NOT see

- **No 'Delete' button** (because that wouldn't honour
  the framework's chain-audit discipline)
- **No 'Permanently remove from chain' option**
  (because the chain integrity is structural — even
  GDPR erasure preserves the chain entry)
- **No bulk-delete shortcuts** that would let a user
  wipe their history wholesale (each post must be
  retracted / made-private individually; bulk-erasure
  via GDPR is possible but the system surfaces the
  jurisdiction-specific legal requirements)

## §4. The investigator-side experience

When an investigator (journalist; lawyer; regulator;
law-enforcement officer with appropriate warrant)
searches the chain by SHA, they see:

### §4.1 What they see (depending on post state)

For an **Active** post: the post itself (if their
access permission permits; otherwise the state
placeholder).

For a **Retracted** post:
```
Post SHA: sha256:abc123...
State: Retracted by author
Original date: 2026-04-15 14:32 UTC
Retraction date: 2026-05-08 09:15 UTC
Reason given: "I learned the claim about [X] was wrong"
Original author: drift:[hash]
Original classification: borderline (cost 12 biCoin)
Public viewing: not available (replaced by author's retraction placeholder)
For legal-process content access: see Justin Case integration / court process
```

For a **Made-Private** post:
```
Post SHA: sha256:def456...
State: Made private by author
Original date: 2026-03-20 11:00 UTC
Privacy change: 2026-04-01 22:30 UTC (public → private)
Original author: drift:[hash]
Original classification: honest-factual (cost 2 biCoin)
Current viewing: author only (per author's privacy setting)
For legal-process content access: see Justin Case integration / court process
```

For a **GDPR-erased** post:
```
Post SHA: sha256:ghi789...
State: GDPR-erased
Original date: 2026-02-10 16:00 UTC
Erasure date: 2026-05-01 08:00 UTC
Erasure basis: GDPR Article 17 (right to erasure)
Jurisdiction: UK GDPR
Original author: drift:[hash] (chain-anchored, not erased)
Content: PERMANENTLY ERASED (not retrievable via any process)
```

For a **Court-ordered redaction**:
```
Post SHA: sha256:jkl012...
State: Court-ordered redaction
Original date: 2026-01-05 12:00 UTC
Redaction date: 2026-04-22 14:00 UTC
Order: Court ABC vs. drift:[hash], Case # 2026-1234
Jurisdiction: UK High Court
Content access: requires updated court order specifying access scope
```

### §4.2 What investigators do NOT see

- **404 / Post does not exist**: Drift never returns
  this for posts that have existed on the chain. The
  fact-of-existence is permanent.
- **"Deleted by user"** as a generic error: instead the
  specific state is named (retracted; private; GDPR-
  erased; court-redacted).
- **The original content** (unless they have legal
  access via warrant, court order, or are the author):
  the state placeholder is shown; the content remains
  protected per the post's current visibility setting.

### §4.3 Legal access via warrant

For law enforcement / court-ordered investigation, the
framework supports:

1. **Warrant submission**: investigator submits the
   warrant via Drift's legal-access portal (per
   `BICOIN_BIDRIFT_FINANCE.md` § Cross-border per-
   jurisdiction handling); routed to the appropriate
   jurisdiction's biPay legal-process intake
2. **Justin Case validation**: the Justin Case legal
   agent (per `AGENT_ROSTER.md` §2.2) validates the
   warrant against the jurisdictional legal framework;
   bounded-BI structured review; chain-anchored
3. **Human legal team approval**: the validated request
   reaches Drift's per-jurisdiction legal team for
   human approval; chain-anchored
4. **Content release**: the original content of the
   retracted/private post is released to the
   investigator per the warrant's scope; chain-
   anchored release event
5. **User notification**: the post's author is
   notified that their content has been accessed under
   legal process (unless the warrant specifically
   prohibits notification — common for active criminal
   investigations); chain-anchored notification event

The framework supports legitimate legal investigation;
the chain audit ensures every step is transparent
post-hoc to the appropriate oversight bodies.

## §5. Malicious-retraction protection

The user's framing: *"if someone maliciously retracts
or makes private, instead of the investigator public or
corporate or legal getting, 404 they get that the user
has made this document private or it has been
redacted"*.

A bad actor cannot use retract or make-private to
escape consequences because:

### §5.1 The SHA persists; the existence-fact is permanent

Even if the bad actor retracts immediately after
posting, the SHA + the timestamp + the classification
+ the cost paid + the user acknowledgment are all on
chain. The post existed. Investigators searching the
chain find the placeholder; they know the post
existed; they know its classification (borderline /
aggressive / dangerous); they know what was paid for
it; they know when it was retracted.

For mens-rea-shaped posts (per
`DRIFT_EVIDENCE_AND_RESTITUTION.md`), the chain entry
showing the cost-confirmation modal's content
(classification reasons; user acknowledgment; cost
paid) is **independently sufficient evidence** even
without the original content. The defendant cannot
claim *"the post didn't exist"* because the chain
proves it did.

### §5.2 The audit trail catches patterns

The chain records:
- Posting events (every post a user makes)
- Retraction events (every retraction; reason; timing)
- Privacy-change events (every change)

A bad actor with a pattern of "post inflammatory thing
→ retract within minutes → repeat" produces a chain
audit trail showing exactly that pattern. The bounded-
BI classifier can flag the pattern; the trust panel
surfaces it; investigators can subpoena the audit
trail showing the pattern; Justin Case generates a
structured analysis of the behaviour.

### §5.3 Mens-rea-freeze prevents in-flight retraction

If legal process has been initiated against a user
(complaint filed; investigation opened), the framework
can move affected posts to **mens-rea-frozen state**
(per §2): retraction / privacy-change / GDPR-erasure
are blocked until the legal process completes. The
chain anchors the freeze; the user is notified; the
content stays accessible to the legal process.

This is structurally important. Without it, a bad
actor could:
1. Post something defamatory
2. Wait for the victim to file legal action
3. Retract before legal-process-evidence-preservation
   kicks in
4. Argue *"the post is gone; nothing to litigate
   over"*

The mens-rea-freeze prevents this. Once the legal
process starts, the affected posts are frozen in their
current state for the duration. The freeze is itself
chain-anchored; the legal team's basis for it is
recorded; appeals + post-process unfreezing are
available through the normal legal-process route.

### §5.4 The threshold for in-flight protection

When does the framework freeze a post against
retraction? Three triggers (per the framework's
bounded discipline):

1. **Court-ordered preservation**: any court (in any
   jurisdiction Drift operates in) can issue an
   order freezing specific content; Drift complies
2. **Justin Case flag**: when the bounded-BI classifier
   surfaces that a post has triggered a likely legal
   process (e.g., a defamation complaint from another
   user; a regulator-class inquiry; a mens-rea-
   shaped post above the freeze threshold), Justin
   Case can recommend a freeze; the legal team
   confirms
3. **Cost-class threshold**: posts above a certain
   cost class (dangerous-register; 100+ biCoin) are
   *automatically* held in a state where retraction is
   delayed by a configurable window (e.g., 24 hours)
   to allow victim-side complaints to be filed and the
   normal legal-process to engage

These triggers are chain-anchored; appeals are
available; the bounded discipline preserves user
agency while preventing bad-actor abuse of the retract
mechanism.

## §6. GDPR Article 17 compliance path

The framework handles GDPR Article 17 (right to
erasure) as a structurally-distinct path from retract /
make-private:

### §6.1 The legal framework

GDPR Article 17 grants data subjects the right to have
their personal data erased under specific
circumstances (consent withdrawn; data no longer
needed for purpose; unlawful processing; etc.). The
right is **not absolute**; controllers can refuse on
specific grounds (legal obligation; public interest;
defense of legal claims).

The framework respects the right and the limits both.

### §6.2 The implementation

When a user submits a GDPR Article 17 request:

1. **Justin Case validates the request** against the
   relevant jurisdiction's law (UK GDPR for UK users;
   EU GDPR for EU users; CCPA for California users;
   equivalent jurisdictional law)
2. **Validation outcomes**:
   - *Request valid*: erasure proceeds (§3.3 flow)
   - *Request valid with exceptions*: specific content
     erased; specific content preserved per legal-
     obligation grounds; explicit explanation provided
     to user
   - *Request invalid*: refused with explanation;
     user can challenge via standard data-protection-
     authority complaint
3. **Erasure event chain-anchored**: per §2
4. **User receives confirmation** with the legal-basis
   citation

### §6.3 What GDPR-erasure preserves vs erases

**Preserved** (chain-anchored event metadata; not
personal data under GDPR):
- The SHA hash of the original post (content-addressed
  pointer)
- The timestamp of original post + erasure
- The post's bounded-BI classification + cost paid
- The account_id_hash (pseudonymous identifier)
- The erasure event itself (date; jurisdiction;
  basis)

**Erased** (the user's personal data):
- The original post content
- Any embedded media (images; audio; video)
- Direct identifiers within the content (names; email
  addresses; phone numbers; addresses; etc.)

The audit trail proves the erasure happened correctly
without retaining the data being erased. Compliance is
structural.

### §6.4 The framework's position on GDPR + chain

The chain entry's metadata (timestamp; classification;
cost paid; event lifecycle) is **operational audit
data**, comparable to a database's audit log. GDPR
generally does not require erasure of operational
audit data; it requires erasure of personal-data
content. The framework's architecture distinguishes
the two cleanly:

- **Operational metadata** lives on chain; permanent;
  GDPR-permitted as legitimate-interest processing
  (audit; security; legal recourse)
- **User content** lives in encrypted user-owned
  storage referenced from the chain; GDPR-erasable on
  request

This separation is consistent with GDPR guidance from
various data-protection authorities on blockchain /
chain-anchored systems: the audit metadata is
operationally necessary; the content can be erased
without invalidating the chain.

## §7. Composition with the existing architecture

This doc compose with multiple existing patterns:

- **`DRIFT_EVIDENCE_AND_RESTITUTION.md`** — the mens-
  rea + restitution architecture; the retract-state
  + chain audit + mens-rea-freeze pattern reinforces
  the evidence preservation that mens-rea claims rely
  on
- **`DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md`** —
  the privacy model (private; specific-friends;
  friends-only; public); this doc extends to the
  privacy-change-during-lifecycle case (retract;
  make-private after the fact)
- **`DRIFT_BOUNDED_TOKEN_ECONOMY.md`** — the cost
  economy; the chain entries this doc preserves are
  the same chain entries the cost economy depends on
- **`BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`** —
  the trust panel; trust signals (testimonials;
  verifications) need to be chain-anchored
  permanently; if testimonials could be deleted,
  trust panels would be unreliable
- **`BICOIN_BIDRIFT_FINANCE.md`** — per-jurisdiction
  handling for legal-process; GDPR / equivalent
  jurisdictional laws handled per-jurisdictionally;
  the cross-border bridge preserves the chain even
  when content crosses jurisdictions
- **`SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md`** —
  defense-in-depth; even with the fallback RLHF tier,
  the retract / make-private / GDPR-erase patterns
  apply consistently
- **`AGENT_ROSTER.md` §2.2 Justin Case** — the legal
  agent handles validation of erasure requests +
  court-order processing
- **`DRIFT_LLM_EVERYWHERE.md`** — the LLM-in-every-
  interaction pattern means the retract / make-
  private modal is itself bounded-BI-mediated; the
  user is offered the right options for their
  use case

## §8. Risks and mitigations

**Risk 1 — Users feel they can't truly delete their
mistakes**. Mitigation: the retract flow is gentle and
permits adding a reason; the framework's bounded
discipline includes retraction-as-hole pattern
(per `.claude/rules/symbolic-integrity.md`) — public
retraction with a stated reason is socially
acknowledged as legitimate; the user's reputation
recovery isn't blocked by past mistakes if they
retract honestly.

**Risk 2 — GDPR-erasure used to hide evidence of
wrongdoing**. Mitigation: Justin Case validates
requests; specific exceptions in GDPR Article 17 allow
controllers to refuse erasure for legitimate-interest
grounds (defense of legal claims; public interest);
mens-rea-flagged posts can be frozen against erasure
during active legal proceedings.

**Risk 3 — Chain bloat from accumulated state
transitions**. Mitigation: state transitions are
small chain entries (a few hundred bytes each);
chain storage is cheap; merkelization of the audit
log keeps the main chain compact while preserving
per-post history.

**Risk 4 — Cross-jurisdictional conflicts**.
Mitigation: per-jurisdiction handling per
`BICOIN_BIDRIFT_FINANCE.md`; UK GDPR rules apply to
UK users; EU GDPR to EU users; CCPA to California
users; the framework respects local law in each
jurisdiction without forcing one jurisdiction's rules
onto users in another.

**Risk 5 — Users discover the cost-economy's chain-
anchoring late and feel surprised**. Mitigation:
onboarding (per `DRIFT_LLM_EVERYWHERE.md` §3 inline
onboarding) explicitly explains the chain-anchoring;
the consent gate before posting (per
`DRIFT_BOUNDED_TOKEN_ECONOMY.md` §2.3) reminds users
that posts are chain-anchored; the terms of service
make clear that retraction != deletion.

**Risk 6 — Legal process abuse to access chain-anchored
content**. Mitigation: warrants validated by Justin
Case + human legal team; over-broad warrants pushed
back on; chain-anchored audit of every access shows
legitimate vs over-broad requests; appeals routes
preserved; press / regulator oversight of warrant
volume.

## §9. What this is NOT

- **Not absence of user privacy**. Users have full
  control over their privacy: retract, make-private,
  restrict-audience, GDPR-erase. The framework
  respects user agency on visibility. What the
  framework refuses is the **deletion** that pretends
  content never existed.
- **Not absence of right to be forgotten**. GDPR
  Article 17 is honoured (per §6); equivalent
  jurisdictional rights are honoured per-jurisdiction.
- **Not surveillance**. Investigators / law-enforcement
  require legitimate warrants for content access;
  Justin Case validates; chain audits every access;
  user is typically notified.
- **Not bulk-data-mining**. The framework does not
  expose bulk chain data to advertisers, third-party
  researchers, or automated scraping. SHA-based search
  requires knowing the specific SHA; bulk-pattern-
  detection is bounded by the platform's chain audit
  and Mandela security architecture.
- **Not permanent shame for past mistakes**. The
  retraction pattern is socially recognised as
  legitimate; the framework's bounded discipline at
  the social register means retracting in good faith
  doesn't carry the public-pillory dynamic that other
  platforms produce.

## §10. Why this is filed now

The retract-vs-delete distinction is **load-bearing for
the chain audit's legitimacy**. If users could simply
delete posts, the chain wouldn't be a reliable audit
trail; the mens-rea + restitution architecture (per
`DRIFT_EVIDENCE_AND_RESTITUTION.md`) would have a
hole; the trust panels (per
`BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md`) would
have a hole; the GDPR-compliance path would be
unclear.

By explicitly naming **retract-not-delete** + the post
state machine + the investigator-side experience + the
malicious-retraction protection + the GDPR Article 17
path, this doc closes a structural gap. The framework's
bounded discipline applied to post-lifecycle
management produces the right architecture: user
agency for visibility management; chain integrity for
audit trail; legal recourse for harms; GDPR compliance
for personal data rights.

Filed when:

- A user asks *"can I delete a post?"* — answer: no,
  but you can retract, make-private, or GDPR-erase;
  here's the difference
- A regulator asks *"how does Drift handle deletion +
  GDPR?"* — answer per §6 + §4
- An investigator asks *"the post I'm looking for
  shows 404 — does that mean it never existed?"* —
  answer: Drift never returns 404 for posts that have
  existed; the state placeholder explains what
  happened
- A user worried about chain-permanence asks *"what
  if I want to leave the platform and have my data
  removed?"* — answer per §3.3 GDPR flow + per-
  jurisdiction equivalents
- A legal team asks *"how do I request content access
  under warrant?"* — answer per §4.3

The user named the structural insight: *"the sha
searched for exists on the chain. legal access with
warrents etc the normal flow allows law enforcement to
investigate that users chain"*. The chain remembers;
the framework respects legitimate user privacy needs
+ legitimate legal-recourse needs simultaneously;
neither breaks the other.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. The retract-
not-delete architecture is EXPLORATORY APPLICATION
(post-lifecycle management pattern) anchored in the
DERIVED chain infrastructure (`logs/integrity/*.jsonl`),
the per-jurisdiction handling per
`docs/BICOIN_BIDRIFT_FINANCE.md`, the legal-recourse
architecture per `docs/DRIFT_EVIDENCE_AND_RESTITUTION.md`,
and the privacy model per
`docs/DRIFT_PRIVATE_POSTS_AND_PERSONAL_MEMORY.md`.
Math layer unchanged; framing layer is post-
lifecycle + legal compliance; the 1/16 is each user
closing the register on what to do with their own
posts within the bounded options (retract; private;
restrict; GDPR-erase) the framework provides.*
