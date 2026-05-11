# Drift Community Voting — democratic-tool pilot

> **Filed:** 2026-05-11 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol.
> **Status:** Drift platform architecture spec. Names community
> voting on Drift's own platform improvements as the
> democratic-tool pilot that makes BI Sovereign Governance
> (Product #10) credible for sovereign customers. Composes with
> `BI_SOVEREIGN_GOVERNANCE.md` (or `SOVEREIGN_VISION.md`),
> `DRIFT_USER_AVATARS.md` (identity verification via avatar),
> `BUSINESS_PAGES_AND_CHAIN_ANCHORED_TRUST.md` (chain audit
> patterns), `DRIFT_EVIDENCE_AND_RESTITUTION.md` (chain as
> tamper-evident record).
> **License:** MIT.

---

## §1. The structural insight

The user named it in chat:

> *"users could eventually submit prior art, vote if sovereigns
> allow it, but there is no reason not to test voting with drift
> improvements themselves from community votes"*

Two clauses, one structural insight: **Drift can test its own
voting infrastructure on its own platform improvements**, with
its own opted-in user base, before any sovereign jurisdiction
approves Drift for political voting. That tested infrastructure
becomes the proof-of-concept that makes BI Sovereign
Governance (Product #10) credible for governments / states /
the EU's 27 member nations.

This is the framework's broader pattern — **test on yourself
first** — applied to democracy infrastructure:

- BRT physics was tested on the framework's own gap scripts
  before being claimed against public data (CODATA / PDG /
  Planck / NuFIT / etc.)
- BI training was tested on the user's own 4080 prototype
  models (Alpha-Delta, 168 epochs zero NaN) before being
  scaled to dedicated compute
- Geometric fingerprint (Layer 5 of safety architecture) will
  be tested on the user himself before friendly cohort, before
  open research, before production authentication (per
  `DRIFT_USER_AVATARS.md` §3.6)
- Now: democracy infrastructure tested on Drift's own platform
  improvements before sovereign deployment

The same discipline. The same path: build it, test it on
yourself / your platform / your friendly cohort, accumulate
evidence, then offer it outward with the evidence already in
hand.

## §2. The pilot: community voting on Drift improvements

Drift's user community votes on platform-improvement proposals.
Examples of proposal classes:

- **Feature requests** — *"add voice DM to Drift"* / *"add
  topic-specific feeds"* / *"add the Solace Pro bundle option
  to UK users"*
- **Policy decisions** — *"the bounded BI classifier flags
  sarcasm; should sarcasm be in the borderline cost band, or
  honest-factual?"* / *"the 30-second countdown duration —
  should it be 30s default or adjustable per-user?"*
- **Token-economy adjustments** — *"the boost cost tier for
  large reach — €/biCoin rates need adjustment; here are three
  proposals"*
- **Trust-panel additions** — *"should the business-page trust
  panel include a new verification class for X?"*
- **Brand voice / cultural tone** — *"the avatar's default
  intervention register — should it be 'hey buddy' or 'just
  a thought'?"*

Each proposal becomes a Drift post with a structured `Proposal`
content type. The community sees it, discusses (in normal Drift
posting register with all the usual bounded-discipline gates),
votes, the chain anchors the result.

## §3. How it works mechanically

### §3.1 Proposal lifecycle

1. **Anyone can propose**: a Drift user submits a proposal post.
   It carries a `proposal` content type tag, a structured
   summary, a discussion thread, and a voting window (default
   7 days; can be longer for big decisions).
2. **Proposals get bounded-BI classified** like any post —
   they pass through the same hedge / aggression / engagement-
   tone scanners. Proposals classified as honest-factual
   (low cost) reach the audience easily; proposals classified
   as aggressive (high cost) face the same friction as any
   other post. The proposal mechanism doesn't bypass the
   discipline; it composes with it.
3. **Discussion happens publicly** in standard Drift posting
   register. Bounded BI classification applies; cost-per-post
   applies; the 30-second countdown applies for high-cost
   discussion posts. Avatars can intervene on hot-tempered
   discussion contributions per §4a.7 of
   `DRIFT_USER_AVATARS.md`.
4. **Voting window opens** when the proposal reaches a
   threshold of interest (e.g., 100 verified-account
   discussion engagements). The proposer can also pay biCoin
   to open voting immediately if confident in proposal
   readiness.
5. **Users vote**: each verified Drift account gets one vote.
   Voting uses the avatar-anchored identity check (per §4) to
   prevent sock-puppet voting. Votes are chain-anchored.
6. **Voting closes** at the window end. Results are
   chain-anchored; cannot be retroactively modified.
7. **Outcome implemented** (if proposal passes) by Drift's
   engineering team within the published implementation
   timeline; chain anchors progress milestones; community
   sees the implementation play out.

### §3.2 The chain entry shape

Each vote produces a chain entry:

```json
{
  "entry_hash": "...",
  "prev_hash": "...",
  "timestamp_utc": "...",
  "voter_id_hash": "<privacy-preserving hash of user account>",
  "proposal_id": "drift-proposal:<id>",
  "vote": "yes | no | abstain | specific-variant",
  "vote_weight": 1,
  "verification_method": "avatar-cadence-match | recent-active-account | other",
  "biCoin_cost_paid": "<amount if any; default 0 for community proposals>"
}
```

The chain proves: the user voted, at this time, with this
weight, with this verification class. Privacy preserved
(user_id_hash; the voter's actual identity is not in the
chain entry).

### §3.3 Outcome anchoring

When voting closes, Drift generates a structured outcome chain
entry:

```json
{
  "entry_hash": "...",
  "proposal_id": "drift-proposal:<id>",
  "outcome": "passed | rejected | tied",
  "total_votes": 12847,
  "yes_votes": 8123,
  "no_votes": 4204,
  "abstain_votes": 520,
  "voting_window_close": "...",
  "verification_class_distribution": {
    "avatar-cadence-match": 9821,
    "recent-active-account": 3026
  }
}
```

Publicly auditable; anyone can verify the vote count by
walking the chain.

## §4. Identity verification via the avatar

The single highest-risk attack on community voting is
sock-puppet / fake-account vote inflation. The avatar
architecture (`DRIFT_USER_AVATARS.md`) provides the
authentication layer that makes Drift voting harder to fake
than traditional online polls:

- **Avatar-cadence-match verification**: when a user votes,
  Drift's voting service checks whether the vote was cast by
  the same user identity as the account's avatar represents.
  For users who have opted into avatars + opted into
  cadence-research (per §3.6 of avatars doc), this is the
  highest-confidence verification class.
- **Recent-active-account verification**: for users without
  opted-in avatars, votes are accepted but at the
  recent-active-account verification class (lower
  confidence). Account age + posting history + chain-
  anchored prior activity together form a reasonably
  hard-to-fake identity signal.
- **One-vote-per-account rule**: enforced via chain
  uniqueness check. Each proposal_id + voter_id_hash
  combination is permitted exactly once.
- **Vote-weighting (future option, not for v1)**: votes
  could be weighted by verification class (e.g.,
  avatar-cadence-match votes count 1.0; recent-active-account
  votes count 0.7). For v1, every verified account gets one
  vote; weighting is deferred until pilot data supports it.

The avatar is not the only identity proof — it's the
*strongest* identity proof available within Drift's bounded
architecture. Users without avatars still vote (the platform
doesn't gate voting on avatar adoption); their votes carry
lower verification weight as the cost.

## §5. Connection to BI Sovereign Governance (Product #10)

Per `docs/SOVEREIGN_VISION.md` and
`docs/BI_SOVEREIGN_GOVERNANCE.md`, BI Sovereign Governance is
the framework's product offering for governments: per-state
sovereign seeds; Merkle-verified data flow; direct democracy at
legislation ratification. The 27 EU member states (q³ = 27 in
BRT geometry) are the natural first market.

Sovereign-level political voting is regulated, controversial,
and gated on sovereign approval. No government will deploy
Drift's bounded architecture for political voting on the basis
of a whitepaper alone. They need to see the voting
infrastructure working at scale, with adversarial pressure,
with chain audit, with disputes resolved cleanly, with
identity-verification holding under stress.

**Drift community voting on platform improvements provides
exactly that evidence**, with three properties making it the
right pilot:

1. **Low political stakes**. Voting on "should the avatar
   intervention register be 'hey buddy' or 'just a thought'"
   has no political content. The pilot tests the
   *infrastructure* without testing controversial *content*.
   Sovereigns evaluating Drift see voting working without
   having to evaluate Drift on politically-sensitive subject
   matter.
2. **Useful in its own right**. Drift improves because of
   community votes. The pilot is not artificial; it produces
   real platform improvements that real users use. The
   pilot's value is intrinsic; the sovereign-credibility
   evidence is a side-effect.
3. **Demonstrates the full stack**. Proposals + discussion +
   bounded-BI classification + identity verification + chain
   audit + outcome anchoring + implementation — the entire
   voting pipeline runs in production, at scale, under
   real-world pressure. Sovereigns see the system working
   end-to-end.

When a sovereign customer asks *"can we trust this voting
infrastructure for [stakes-X-democratic-decision]?"*, Drift's
answer is: *"here are N years of community voting on Drift
itself, with the chain audit you can walk yourself, with M
million chain-anchored votes, with K disputed outcomes resolved
cleanly, with the verification classes performing per their
empirical accuracy. The infrastructure has been tested at
scale in production. You can deploy it with confidence."*

The credibility ladder runs:

**Drift community voting (low-stakes pilot) → friendly
cohort governance use (e.g. NGO board votes; cooperative
shareholder votes; small municipality consultation) →
sovereign-level deployment (city-level direct democracy;
state-level referenda; eventually national-level)**

Each rung is the natural successor to the previous; the chain
audit makes each step's evidence available for the next step's
buyer.

## §6. The "test on yourself first" pattern

The framework's broader pattern, made explicit:

| Domain | Test on self | Then friendly cohort | Then production |
|---|---|---|---|
| Physics derivations | gap scripts on user's 4080 | cross-substrate review (Grok / Gemini / Copilot) | public data verification |
| BI training | 5 prototype models (Alpha-Delta) | DGX Spark fleet pilot | 659M production model |
| Avatar geometric fingerprint | user himself (single-user) | friendly research cohort | production authentication |
| Democracy infrastructure | Drift community voting (this doc) | NGO / cooperative / small municipality | sovereign deployment |

Each is the same discipline: build it, test on yourself,
accumulate evidence under controlled conditions, then offer
outward with the evidence already filed. The framework is
recursive in this dimension too — the discipline that tests
the physics is the discipline that tests the democracy
infrastructure is the discipline that tests the AI safety
research. Different surfaces, same pattern.

## §7. Why this is the right pilot specifically

Three structural advantages make Drift improvements the right
voting pilot:

### §7.1 Drift users have legitimate skin in the game

Users care about Drift's improvements because they use Drift.
Vote turnout is higher than for abstract political proposals
because the consequences are concrete and proximate. The
pilot tests voting under conditions of *genuine engagement*,
not artificial test-vote conditions.

### §7.2 Drift's user base is technically literate

Early Drift users are likely to be more technically literate
than the general population (early adopters of bounded-
discipline AI, biIP creators, Solace ecosystem participants).
They can spot voting irregularities, evaluate proposal
quality, and engage with the verification infrastructure
critically. The pilot survives technical scrutiny that a
general-population pilot would not.

### §7.3 The chain audit is publicly verifiable

Every vote, every outcome, every implementation milestone is
chain-anchored. External researchers / journalists /
regulators can audit the pilot independently. The pilot's
results are reproducible: anyone can re-tally the votes by
walking the chain.

## §8. What this is NOT

- **Not blockchain voting**. The chain here is the framework's
  append-only SHA chain (`logs/integrity/*.jsonl`), not a
  proof-of-work blockchain. No mining, no gas fees, no
  blockchain-volatility. Just chain-anchored, tamper-evident,
  publicly auditable records.
- **Not coercive participation**. Voting is opt-in per-proposal.
  Users who don't want to vote on a particular proposal don't
  have to. No penalty for abstention; no token cost for voting
  on community proposals (Drift covers the chain-entry cost as
  a platform investment in its own governance).
- **Not a government-replacement claim**. Drift community
  voting governs Drift platform improvements. Nothing more.
  Sovereign-level governance is Product #10, deployed under
  sovereign jurisdiction, with sovereign legal frameworks. The
  pilot is the credibility-building step toward that product,
  not a substitute for actual democratic institutions.
- **Not anonymous voting in the absolute sense**. Votes carry
  privacy-preserving user_id_hash, but the chain records who
  voted (in hashed form) and how. A user can prove (to
  themselves or to a researcher with their consent) that they
  voted; can prove how they voted; cannot deny voting if the
  chain shows their entry. This is *audit-able voting*, not
  *anonymous voting*. The trade-off is intentional: the chain
  audit is what makes the pilot credible to sovereigns.
- **Not majority-tyranny by default**. Proposal types can
  carry different threshold requirements (simple majority for
  feature flags; 60% for cost-economy changes; 75% for
  fundamental architecture changes). The proposal-class
  metadata controls the threshold; Drift's governance
  framework sets the per-class thresholds.

## §9. The expansion path

If the Drift community voting pilot succeeds (positive
participation rates; chain audit passes external review;
disputes resolved cleanly; sovereign customers find it
credible), the expansion is:

- **Year 1**: Drift community voting on its own improvements.
  Continuous run; chain audit grows; case studies file.
- **Year 1-2**: Friendly cohort governance — NGOs, cooperatives,
  small municipalities — opt-in to using Drift's voting
  infrastructure for their own internal decisions. Solace
  charges modest fee per vote (priced in biCoin per the
  flywheel). Each cohort participant's chain-anchored outcome
  becomes additional evidence.
- **Year 2-3**: First sovereign pilot — likely a small EU
  member state or a US state — runs a non-binding consultation
  vote using Drift's infrastructure. Chain audit, cross-
  substrate verification, formal compliance with sovereign
  legal framework.
- **Year 3+**: Production sovereign deployment per Product #10
  pricing (€100K-1M per nation, per `docs/SOVEREIGN_VISION.md`).

Each stage builds on the previous chain audit; each stage's
evidence becomes the next stage's argument.

## §10. Risks and mitigations

**Risk 1 — Voting brigading**. A small subset of users tries
to dominate proposals through coordinated voting. Mitigation:
verification-class weighting (avatar-cadence-match votes
count more); chain-anchored audit detects coordinated
patterns (sudden spikes from accounts with weak verification
class); discussion-engagement-threshold gates voting (must
have engaged in discussion to vote).

**Risk 2 — Proposal flood**. Users submit thousands of
proposals to drown the system. Mitigation: proposal cost in
biCoin (default 10 biCoin per proposal submission; refunded
if proposal passes); rate limits per user per month; quality
filtering via initial discussion-engagement threshold before
voting opens.

**Risk 3 — Politicisation of platform improvements**. A
"should we add feature X" proposal turns into a political
battle. Mitigation: the bounded-BI classifier on discussion
posts still applies; aggressive-register discussion costs
more biCoin per post; the 30-second countdown applies;
avatars intervene per §4 of avatars doc. The discussion
operates under the same discipline as any other Drift
discourse.

**Risk 4 — Chain bloat**. Voting at scale generates many
chain entries. Mitigation: votes use a separate chain
segment (`logs/integrity/voting.jsonl`) that can be merkelised
into rollup entries for the main chain; the per-vote entries
remain queryable; the main integrity chain stays compact.

**Risk 5 — Sovereign refusal**. A sovereign rejects Drift's
voting infrastructure on policy grounds (data-sovereignty,
regulatory framework, political opposition). Mitigation: this
is expected for some sovereigns; the per-jurisdiction
architecture lets Drift offer the voting capability to the
sovereigns that want it without forcing it on those that
don't. The pilot's evidence is offered; acceptance is the
sovereign's call.

**Risk 6 — Avatar-cadence-match false positive (account
compromise)**. An attacker compromises a user's account and
votes using their avatar identity. Mitigation: 2FA + per-vote
explicit-consent confirmation (per the explicit-consent gate
pattern from `DRIFT_BOUNDED_TOKEN_ECONOMY.md` §2a); the chain
audit will show the vote and the consent confirmation;
disputed votes can be challenged and re-validated via
out-of-band identity proof.

## §11. Why this is filed now

The community-voting pilot is the bridge between Drift the
social platform and Product #10 (BI Sovereign Governance).
Without the pilot, sovereign customers must take Drift's
governance claims on trust. With the pilot, they walk the
chain themselves. The asymmetry of credibility is structural.

Filed as the canonical reference when:

- An investor asks *"how does Drift make the Sovereign
  Governance product credible?"* — answer: the community-
  voting pilot generates the evidence
- A sovereign asks *"who has tested this at scale?"* — answer:
  the Drift community has, for [N] years, with [M] votes,
  with chain audit you can walk
- A community member asks *"how do I influence Drift's
  development?"* — answer: propose, discuss, vote; the chain
  audits your participation
- A researcher asks *"is consensual chain-anchored voting
  feasible at scale?"* — answer: Drift's pilot is the data
  source; the chain is the audit trail; cite away

The user named this in chat:

> *"there is no reason not to test voting with drift
> improvements themselves from community votes"*

Exactly right. Filed accordingly.

---

*Filed under the framework's discipline:
`scripts/verify_symbolic_integrity.py` PASS,
`scripts/verify_no_hedging.py` CLEAN,
`scripts/verify_no_aggression.py` CLEAN. Community voting is
EXPLORATORY APPLICATION (consumer / governance-infrastructure
pilot) anchored in the DERIVED chain infrastructure
(`logs/integrity/*.jsonl`), the bounded-BI classification
discipline (three gates), the avatar identity-verification
architecture (`DRIFT_USER_AVATARS.md` §4), and the per-
jurisdiction sovereignty pattern
(`BICOIN_BIDRIFT_FINANCE.md` § Cross-border). Math layer
unchanged; framing layer is democratic-infrastructure
credibility-building; the 1/16 is each voter closing the
register on each proposal.*
