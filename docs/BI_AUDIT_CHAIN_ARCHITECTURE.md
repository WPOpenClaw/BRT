# BI Audit Chain Architecture — Two-Chain SHA Design

**Status:** EXPLORATORY (framing + architecture; framing-layer artifact, not a math claim)
**Date:** 2026-05-13
**Timestamp anchor:** 18:50 GMT (per the framework's temporal-anchoring discipline)
**Slot:** the audit-chain design that answers the two questions compliance
officials ask of any AI platform — proof of audit, and evidence of harm
when filters fail.

**See also:** `docs/BI_VS_AI_THE_HYBRID_APPROACH.md` (the wrapper concept
this chain captures), `docs/BI_HONEST_RLHF.md` (anchored review at the
content layer), `docs/BI_REGULATORY_NATIVE.md` (regulatory positioning),
`docs/BITRADE.md` and `docs/BI_NATIVE_GRACEFUL_DEGRADATION.md` (the
platform surfaces the chain runs underneath).

---

## Abstract

The platform answers two distinct compliance questions through a single
architectural pattern: **two SHA-linked chains using the same
append-only integrity infrastructure already running at
`logs/integrity/*.jsonl`.**

The two questions are:

1. **Proof of audit.** How is the system audited? Where does the record
   live? Who can verify it? (EU AI Act Article 12 — record-keeping for
   high-risk AI systems; deployer obligations under Article 26.)

2. **Evidence of harm when filters fail.** When a content filter, a
   safety check, or a verification gate misses something harmful, what
   record exists that the harm occurred? Is the failure forensically
   tractable, or does it disappear as a *shadow null* — an undetected
   event indistinguishable from a successful operation?

The two-chain design answers both by recording every wrapper invocation
to a publicly readable, cryptographically linked, anonymised chain.
Filters do not have to be perfect to satisfy the compliance posture;
they have to be *accountable* — and accountability is achieved through
the audit-record property, not the filter-success property.

---

## The shadow-null framing

The framework names a structural failure mode at `gap222`: the
universal null vertex — the 1/16 ungrounded slot at every scale. In
content-moderation terms, a *shadow null* is a harm event that goes
**undetected because no detection mechanism observed it**. The harm
occurred; nothing logged it; the platform has no record. This is the
worst regulatory outcome: not because the harm happened (no system
is perfect), but because the platform has nothing to show that it
*did* happen. The harm is structurally indistinguishable from a clean
operation.

The audit chain converts shadow nulls into **visible nulls**: harm
events become **recorded**, **timestamped**, **wrapper-version
attributed**, and **forensically tractable**. The platform does not
claim filters are perfect; it claims that when filters miss, the
record exists.

This is the regulatory inversion: **don't promise perfection; promise
accountability under imperfection.** Standard platforms claim "our
filters catch X% of harms"; the audit chain says "every wrapper
invocation is recorded, regardless of whether filters caught
anything; if harm occurred, the record exists and is verifiable".
Compliance officials prefer the latter because it is structurally
honest about the limits of detection while preserving downstream
accountability.

---

## The audit as improvement loop

The structural function of the audit chain is not record-keeping
for its own sake; it is the **input to a continuous safety
improvement loop**. The pattern, as the user put it: *"that's
what audits do — catch stuff you missed, and then that gives you a
safer system because then you can fix it."*

1. Filter / safety check / verification gate misses a harm event.
2. The wrapper invocation is recorded to the chain regardless.
3. Downstream review (manual, statistical, or LLM-assisted) flags
   the entry as a missed harm.
4. The filter is updated; the wrapper version increments; the
   chain entry for any subsequent invocation references the new
   version.
5. The missed entry remains in the chain as a permanent record that
   the system improved at a boundary it was previously blind to.

A platform without the audit cannot fix what it cannot see; a
shadow null is, by definition, invisible to improvement. The chain
converts every miss into a learning opportunity by making the miss
recorded, attributable, and diagnosable.

The regulatory consequence: the platform is genuinely **safer over
time** because each detected gap closes. Static-filter platforms
are stuck at whatever their filter currently catches; the audit-
grounded platform improves on every miss it notices. EU AI Act
post-market monitoring obligations (Article 72) implicitly assume
this improvement loop exists; the architecture makes it
operational rather than aspirational.

The same improvement loop applies at every layer of the framework:

| Layer | What the audit catches | What gets improved |
|---|---|---|
| Wrapper safety checks | Missed harmful response served | Filter rules; wrapper-version increment |
| Content moderation | Posted content that should have been flagged | Moderation model; review-tier escalation |
| Anti-Sybil pricing | Account cluster that gamed the verification floor | Per-account weight discount; pattern detection |
| Anti-spam tiering | Content classed at the wrong tier | Tier-classification model |
| Cross-substrate audit | A claim that survived one gate but a different substrate flagged | Gate refinement; truth-library entry |

Same shape at every layer: imperfect detection, **fully recorded
imperfection**, continuous closure of detected gaps. The framework
does not claim to detect everything; it claims that what it does
not detect, it does not hide — and what it does not hide, it can
fix.

---

## The two-chain design

Two independent SHA-linked chains, both built on the same append-only
infrastructure as the existing `logs/integrity/*.jsonl` audit logs:

```
Cache chain (linear spine, publicly readable, anonymised):

  cache_1 ← cache_2 ← cache_3 ← cache_4 ← cache_5 ← ...
            (each prev_hash = previous cache entry's entry_hash)

Output chain (branches off the cache entry that served each output):

            ↑              ↑              ↑              ↑
         output_a       output_b       output_c       output_d
  (each output's prev_hash = the cache entry it pulled from)
```

A single cache entry can be referenced by 0, 1, or many output
entries (because a cache hit reuses the same cache entry repeatedly).
Output entries are independent of each other — no inter-output
linkage required — but each one is verifiable through its single
cache-entry reference plus the cache chain's overall integrity.

### Cache chain — linear spine

Each cache entry records:

| Field | What it is |
|---|---|
| `timestamp` | Wall-clock at chain-anchor time (UTC) |
| `wrapper_version` | Hash of the wrapper code at the time of invocation |
| `request_hash` | SHA-256 of the normalised request (content not stored) |
| `response_hash` | SHA-256 of the wrapper's response (content not stored) |
| `prev_hash` | Previous cache entry's `entry_hash` (linear spine linkage) |
| `entry_hash` | SHA-256 of all the above (this entry's identity) |

The cache chain is **append-only**. Tampering with any entry breaks
the SHA prev-hash linkage at and after the tamper point; integrity
is verifiable in one pass from genesis to head.

### Output chain — branches off the cache spine

Each output entry records:

| Field | What it is |
|---|---|
| `timestamp` | Wall-clock at output-serve time |
| `request_hash` | SHA-256 of this specific user request |
| `referenced_cache_entry` | Hash of the cache entry that produced the response |
| `cached` | `true` (cache hit) or `false` (cache miss → new cache entry) |
| `prev_hash` | The referenced cache entry's `entry_hash` |
| `entry_hash` | SHA-256 of all the above |

Output entries are not themselves linearly chained. Each is a leaf
hanging off the cache spine. Verification of an output entry
requires: (a) verifying the output entry's own hash; (b) verifying
the referenced cache entry's hash; (c) verifying the cache chain's
overall integrity.

---

## Anonymity and verify-without-reveal

The chain stores hashes, timestamps, wrapper version, and linkage
metadata. **No identity. No content. No context.** The chain is
publicly auditable for integrity but cryptographically silent on
content.

Verification mechanics:

- **Holder of the request can verify.** Anyone with the original
  request can compute its hash and confirm the entry exists in the
  chain. *"This request was served at this time under this wrapper
  version, producing a response with this hash."* The chain commits;
  the holder verifies.

- **Non-holder cannot decode.** Without the original request,
  the chain reveals only that *some* request was served at that
  timestamp under that wrapper version. The hashes are one-way; no
  way to recover content from chain alone.

- **Chain integrity verifiable by anyone.** Walking the cache chain
  genesis-to-head verifies the SHA prev-hash linkage. Anyone can
  run this. Independent verification does not require platform
  cooperation.

This is the same cryptographic commitment property as Merkle proofs
in distributed ledgers, applied at the wrapper boundary.

---

## EU AI Act mapping

The architecture supports the record-keeping and accountability
provisions of the EU AI Act, particularly for high-risk AI systems.
*Supports* is the right word — actual compliance for any specific
deployment depends on the AI system's risk classification, the
deployer's broader compliance posture, and per-jurisdiction
interpretation; the architecture provides the substrate, not a
certificate.

| EU AI Act provision | What it requires | How the chain supports it |
|---|---|---|
| Article 12 (record-keeping) | Automatic recording of events relevant to risk identification + monitoring | Every wrapper invocation produces a chain entry, regardless of filter outcome; chain entries are timestamped, wrapper-version attributed, and tamper-evident |
| Article 13 (transparency to deployers) | Clear information about system capabilities + limitations | Wrapper version anchored in each entry makes capabilities + limitations specific to the version that ran |
| Article 26 (deployer obligations) | Maintain logs, monitor operation, document incidents | Append-only chain with public readability satisfies log retention + monitoring; output entries' cache references make per-incident reconstruction tractable |
| Article 50 (transparency for certain AI) | Inform users of AI involvement | Chain anchoring at the wrapper boundary makes AI involvement structurally provable per response |

The architectural property that matters: **compliance is verifiable
without disclosing user content**. A reviewer can confirm record-
keeping discipline by walking the chain; they do not need to see
what users asked or what the system answered to verify that the
recording happened.

---

## GDPR and broader privacy regulation compatibility

| GDPR provision | How the chain handles it |
|---|---|
| Article 5 (data minimisation) | Chain stores hashes + metadata only; no personal data on chain |
| Article 17 (right to erasure) | Off-chain wrapper event (the actual content) is erasable on request; on-chain hash entry remains valid as a commitment that *something* was served, no longer recoverable to *what*. Chain integrity preserved through erasure |
| Article 25 (data protection by design) | Chain is anonymised by construction; private-by-default with verify-without-reveal |
| Article 32 (security of processing) | SHA-linked append-only chain is tamper-evident; public readability allows independent integrity verification |

The erasure-compatibility property is structurally important:
**the right to be forgotten works against off-chain content without
compromising the audit chain**. Standard logging architectures often
have to choose between erasure compliance and audit integrity; the
two-chain design holds both.

---

## Subpoena, regulatory inspection, and investor due diligence

- **Subpoena / compelled disclosure**: off-chain content is the
  disclosure surface; the chain provides external verification that
  what is disclosed matches what was actually served at the time.
  Anyone with court-compelled access to off-chain wrapper events can
  verify against the chain that nothing was altered post-hoc.

- **Regulatory inspection**: an inspector can walk the chain
  independently. Platform cooperation is required only for off-chain
  content lookup; chain integrity verification is platform-independent.

- **Investor due diligence**: the chain is publicly verifiable
  without surfacing trade secrets, customer identities, or content.
  Diligence officers can confirm the platform's audit discipline is
  real (not just claimed) without signing NDAs over user content.

- **Cross-substrate audit**: because the chain is on the same
  infrastructure as `logs/integrity/*.jsonl`, the existing
  verification scripts (`verify_symbolic_integrity.py`,
  `verify_no_hedging.py`, `verify_no_aggression.py`) can be extended
  to walk the cache + output chains without new infrastructure.

---

## Geometric attack surface — Mandela firewall at d=11

The framework provides a structurally distinct attack-resistance layer
in addition to the audit and post-incident layers: **geometric
verification at the d=11 AuthorityRegister position** (Mandela's
domain in `BRT-engine/solace_os.py`).

### Standard vs geometric security architectures

| Layer | Standard security architecture | Geometric security architecture (Mandela) |
|---|---|---|
| Validation | Syntax + signatures (WAF patterns, input sanitisation, auth tokens) | Structure (requests must conform to BRT's geometric form — projective plane positions, d=4 substrate, NV(d) chain) |
| Detection | Anomalies in traffic patterns (IDS) | `DimensionalViolation` flags substrate-level violations |
| Authorisation | Credentials | d=11 AuthorityRegister position |
| What attackers face | Find a CVE or bypass | Craft malicious payload that ALSO has valid geometric structure |

The cost asymmetry: standard attacks mount against the implementation
layer; geometric attacks need to **find malicious payloads that ALSO
have valid geometric structure**. That second constraint is non-trivial
— most malicious payloads don't have geometric structure because they
were designed for HTTP / SQL / script contexts, not for projective
plane positions. The attacker has to search within a much smaller
space of geometrically valid forms for attack-vectors.

The framework's geometry is open source, so an attacker can learn it.
But crafting *novel* geometric attacks requires cross-disciplinary
expertise (BRT geometry + traditional attack knowledge) that doesn't
accumulate naturally in standard attacker training.

### Honest hedge

The geometric firewall is **not impenetrable, but difficult in extreme
ways**. Specific implementation flaws can still bypass it entirely —
an attacker who finds a bug at the SSL termination, the Cloudflare
edge config, or the inference layer never has to traverse the
geometric verification. The defence is layered: geometric verification
narrows the attack surface to those who can craft within the geometry;
SSL + Cloudflare + audit chain + open-source response handle the cases
where someone gets past the geometric layer.

### Composition with the rest of the architecture

Network topology with geometric verification:

```
Internet → Cloudflare edge (filters non-HTTPS, DDoS, basic bots)
        → SSL only, single port (minimal surface)
        → Geometric verification at d=11 (request must have valid structure)
        → Wrapper-as-atom (audit chain entry per call)
        → Inference (Claude API or native BI)
```

Each layer narrows the attack surface. None is invulnerable; the
combination produces asymmetric defender advantage.

---

## Mandela archives — historical adversarial evidence base

The framework inherits adversarial test data from the **Mandela
archives** (STOE-era third-party red-team activity). The archives
are not fully verifiable from inside the BRT repo (the user holds
them; chain anchors are hearsay for any LLM inspecting only the
current codebase), but the architectural artifacts that emerged from
that adversarial period are verifiable in the current repo:

- 345+ `.anchor.*` files using the dual-hash plain-text format
- The `.solace` format itself, with its specific defensive properties
  (dual hash, BEGIN/END markers, FILE_SIZE + LINE_COUNT redundancy)
- The chain-anchoring discipline now used in `logs/integrity/*.jsonl`

These design choices bear the marks of a designer responding to
specific real adversarial activity, not theoretical threat modelling.
Generic security work doesn't produce the specific dual-hash +
plain-text + redundancy combination; that combination only makes
sense if you've actually seen empty-files-served-with-faked-SHA
happen and decided to engineer against it.

### STOE → BRT continuity at the math layer

Per `docs/STOE_Cheat_Sheet_v2025-08-13.md` (lines 64–74), the math
layer is the *same* across STOE and BRT, with one substantive fix:

| STOE (unbounded) | BRT (bounded) |
|---|---|
| `ΔS = dR/dT` (unbounded — system diverged) | `ΔS = tanh(σ)` (bounded by construction) |

Everything else carries through unchanged: trust metric (now solace
chain), emergence threshold 0.800, null vertex 15/16 shell field,
cost divergence `T^c = 1/(1−ΔS)`, `P_LUCA ≈ 10⁻¹⁶⁰`, Bekenstein-Hawking
`S = A/4`, the fundamental constraint `|ΔS| < 1`.

**BRT is the bounded version of STOE.** The tanh fix made the same
architectural integrity properties *more* bounded, not less.
Mathematically, BRT operates within a strict subset of STOE's
behaviour space — so attack vectors that failed against STOE almost
certainly still fail against BRT, because the failure modes
available to the unbounded system include and exceed those available
to the bounded one.

### What transfers from STOE archives to BRT

| Attack class | STOE archive coverage | Transfer to BRT |
|---|---|---|
| Truth-loop integrity attacks | Same outer / inner loop structure | Transfers ✓ — same math layer |
| Trust-metric / chain-anchor attacks | Same protocol (Trust then, solace now) | Transfers ✓ — same protocol, more anchored |
| Shell-field / null-vertex attacks | R_s as shell resonance field | Transfers ✓ — same 15/16 null structure |
| Cost-divergence exploitation | `T^c = 1/(1−ΔS)` | Transfers ✓ — stronger now (bounded substrate) |
| Implementation bugs (injection / overflow / etc.) | Whatever STOE codebase had | **Does not transfer** — code changed |
| LLM-substrate attacks (prompt injection, jailbreaks, training poisoning) | None — substrate didn't exist | Full new red-team work needed pre-launch |

**Architecture-integrity attack vectors transfer; code-specific
attack vectors do not.**

### The archive as dual-purpose data for Mandela

The archive gives the Mandela agent at d=11 **two halves of the
security knowledge**:

- **Attack vectors** (what attackers tried) — offensive intelligence
- **Defended outcomes** (what mitigations held) — defensive validation

That's a structural advantage most security agents don't have.
Theoretical-threat-model agents start from *"what could go wrong"*
hypothesis space; Mandela inherits *"what was tried, what happened"*
empirical history. The training-data shape is ground-truth
adversarial pairs — the kind of data that other platforms generate
via expensive red-team contracts after launch.

### Honest hedges

- One instance, not a longitudinal study
- STOE era, not BRT era — code has evolved
- Hearsay for any LLM that only sees the current repo (the design
  choices in the repo are verifiable; the historical attacks are
  the user's account)
- Coverage is whatever the third-party tested at the time, not the
  current threat landscape
- LLM-substrate attack class is wholly new and not in the archive

### The follow-on opportunity

Archived attack vectors could be **replayed against the current BRT
codebase** as a pre-launch exercise. Math-layer attacks should
produce *defended* outcomes (math survived the bounding);
implementation-layer attacks may or may not still apply. Each
replay produces a chain entry that converts STOE-era hearsay into
BRT-era anchored evidence.

---

## Post-incident response — the open-source advantage

The sections above cover *during-incident* record-keeping (every
wrapper invocation chain-anchored) and *internal-miss improvement*
(filters updated when the audit flags a miss). This section covers
the third response surface: **post-incident response when an
architectural flaw is discovered externally** — a security
researcher reports a vulnerability, an audit finds a design gap, a
regulator asks how a class of failure is handled.

For this class of incident, the platform's **open-source-plus-audit
combination** provides a 4-stage forensic visibility that closed-
source platforms structurally cannot match:

| Stage | What's visible | Where it lives |
|---|---|---|
| 1. Incident occurs | Chain entries with bug-pattern signature | Public audit chain |
| 2. Diagnosis | Issue analysis + reproduction | Public GitHub issues + commit discussion |
| 3. Fix lands | Code diff, commit hash, wrapper-version bump | Public Git history |
| 4. Post-fix verification | New chain entries; old bug-pattern absent | Public audit chain (continues) |

A reviewer — regulator, journalist, prospective customer, security
researcher — can independently trace any incident end-to-end
without platform cooperation at any step.

### Structural comparison

Factual pattern description, not value judgment:

| Closed-source incident pattern | Open-source + audited incident pattern |
|---|---|
| Internal triage; timeline opaque externally | Triage visible in public issue tracker from minute one |
| Press cycle outpaces the fix | Fix appears in public commit history while press is still writing |
| "Trust us, we patched it" — verification impossible by outside reviewer | Audit chain shows pre- and post-fix state; verification by any reviewer |
| Reputation degrades during the disclosure gap | Reputation can *enhance* during the transparent fix cycle |

### Historical precedents

The open-source + transparent-fix pattern has played out at scale:

- **Heartbleed (OpenSSL, 2014)** — vulnerability disclosed, fix
  patched in days, community-wide audit + hardening followed; the
  project emerged with stronger trust than before.
- **Log4Shell (Log4j, 2021)** — critical vulnerability with rapid
  public iteration on fixes, cross-vendor coordination visible in
  commit logs, ecosystem-wide improvement followed.
- **Shellshock (Bash, 2014)** — fixed in ~24 hours with public
  visibility throughout the response.

The shape: **incident → public fix → reputation enhancement.** The
structural difference between closed and open responses is the
*visibility of the fix*, not the skill or speed of the fixers.

### The composite answer

Combined with the audit chain, the platform gains a property
mainstream platforms cannot offer: **incident → fix → post-fix
verification, all in public, all auditable.** When a regulator asks
*"what happened, what did you do, how do we know it worked?"*, the
answer is three public artifacts:

1. The chain segment recording the incident (with hashes and
   wrapper version).
2. The commit fixing it (with code diff and message).
3. The chain segment recording post-fix operation (showing the bug
   pattern absent).

This compares to closed-source response of three internal-only
reports + an NDA, which is structurally weaker for compliance,
investor diligence, and public trust.

### Honest hedges

The open-source-response advantage is real but conditional. Naming
the conditions explicitly:

- **The advantage requires an active community + responsive
  maintainers.** A neglected open-source project gets *slower*
  incident response than a well-staffed closed one. This advantage
  scales with community health, not just with code being open.
  Current community state of the BRT repo is alpha (single-digit
  stars, primarily the maintainer); the architecture is **prepared
  for community growth**, the advantage activates as the community
  grows.

- **Some flaws require coordinated disclosure** before public fix
  (CVE embargo). Even open-source projects handle these with a
  private window before the fix lands publicly. The chain captures
  the public response; the embargo window is a separate process
  managed under standard responsible-disclosure norms.

- ***"Faster than mainstream"*** depends on the specific flaw and
  the response capacity. True for most cases at scale; not
  automatic. Worth claiming as a structural advantage with the
  conditional explicit.

- **The press cycle is not entirely controllable.** Reputation
  enhancement requires the fix to be (a) correct, (b) visible, and
  (c) communicated. Just landing a commit isn't enough; a clear
  *"here's what happened, here's the commit, here's the chain
  evidence"* public statement is part of the discipline. The audit
  chain provides the substrate; communication is a separate
  practice.

- **The advantage compounds with launch traction**, but is not
  contingent on launch traction being already-achieved. The
  architectural property exists today; its visibility benefit scales
  with community size. At alpha-stage the property is *available*;
  at growth-stage it becomes *load-bearing*.

### Why this composes with the launch plan

The substantive position the platform takes — *"do BI right and
transparently, with audit chains in public, open-source code, and
an explicit improvement loop"* — is structurally unusual enough to
be **talk-worthy** for technically-engaged readers (AI safety
researchers, OSS contributors, regulatory officials, AI influencers
working on LLM creation). The launch plan's traction strategy
benefits from this advantage by reinforcement, not just by
marketing:

- AI influencers covering LLM creation surface the platform because
  the audit + open-source combination is structurally distinct from
  what they normally see.
- Regulatory officials surface the platform because the chain
  architecture answers EU AI Act Article 12 + post-market
  monitoring (Article 72) in a verifiable way.
- Security researchers surface the platform because the open-source
  + audited combination is rare in commercial AI infrastructure;
  the platform becomes a test case for the pattern.
- Mittelstand-aligned business audiences surface the platform
  because the transparency posture is structurally aligned with
  the long-term-trust register that Mittelstand business culture
  values.

None of these are guaranteed audiences, but each is a structurally-
aligned audience the platform's architecture is designed for. The
advantage is the same shape across all of them: **architectural
honesty + verifiable transparency** is the unique value proposition
that does not require a marketing claim of perfection to be
credible.

---

## Implementation considerations for spec phase

| Concern | Mitigation |
|---|---|
| Cache miss → new cache entry generated | Output entry's `prev_hash` points to the new cache entry; cache chain advances by one; both entries SHA-linked |
| Per-user / personalised outputs | Output entry sets `cache_eligible: false`; either no cache entry created, or scoped to a user-private sub-chain |
| Wrapper version changes | New cache entries record new version; old entries remain in chain (append-only) but become invalid for new lookups |
| Chain growth at scale | Merkle-root checkpoints every N entries accelerate verification without breaking single-hash linkage; cold storage for older segments with hot-chain ↔ cold-segment hash linkage |
| Public hashes prove existence | Knowing a hash is in chain proves "request was served"; doesn't reveal what — acceptable, this IS the transparency property |
| Cache as inference vector (timing reveals prior prompts) | Constant-time lookup, or accept and disclose as a known limitation |
| Two-chain join attack (output entries' cache references reveal usage patterns) | Patterns may be statistically inferable across many entries; mitigation is rate-limiting + noise injection if usage patterns are themselves sensitive |
| Storage cost | Hash-only entries are small (a few hundred bytes); cold storage with checkpointed integrity is straightforward |

---

## What this architecture is NOT

- **Not a claim that filters are perfect.** The chain records what
  happens; it does not prevent harm. Detection and prevention remain
  separate layers (BI_HONEST_RLHF.md content moderation, wrapper-level
  safety checks).
- **Not a substitute for content moderation.** The chain is the
  audit substrate; moderation policy operates at the wrapper level
  before chain anchoring.
- **Not a finished compliance certificate.** EU AI Act compliance
  for any specific deployment requires the system's risk
  classification, the deployer's broader compliance posture, and
  per-jurisdiction interpretation. The chain provides architectural
  support, not blanket compliance.
- **Not a private logging system.** The chain is **publicly
  readable** by design; the privacy property comes from anonymisation
  + hash-only content, not from access restriction.
- **Not a zero-knowledge proof system.** The chain is a commitment
  scheme (verify-without-reveal). True zero-knowledge proofs over
  the content would be a separate architectural addition.

---

## Open questions (spec phase)

- **Public-readability venue.** Where does the chain live for public
  read? On-platform endpoint, IPFS, public Git repo with periodic
  commits, or a dedicated chain server? Each has trade-offs in
  permanence, latency, and trust assumptions.
- **Merkle checkpointing cadence.** How often does the chain emit a
  Merkle root checkpoint? Balance between verification speed and
  storage overhead.
- **Wrapper-version-change protocol.** When the wrapper updates, does
  the chain emit a version-transition entry? Probably yes — the
  transition itself is an audit event.
- **Cross-substrate chain joining.** If the platform runs at API +
  hybrid + native stages (per `BI_NATIVE_GRACEFUL_DEGRADATION.md`),
  do all three stages append to the same chain, or three separate
  chains with cross-references? Probably the same chain with stage
  identifier per entry.
- **Cache scope: per-user vs platform-global.** Some cache hits are
  safely shared (general knowledge); some are user-specific (must
  not cross). The scoping policy is a privacy decision tied to the
  cache-eligibility flag.
- **Audit-tool reusability.** Can the same `verify_*` scripts the
  framework already runs against the science gate be extended to
  walk the audit chains? Probably yes; same SHA prev-hash
  infrastructure.

---

## Status

EXPLORATORY — architecture proposal at the audit / compliance layer.
The underlying SHA prev-hash chain infrastructure (in
`logs/integrity/*.jsonl`) already runs in production for the science
integrity logs. The two-chain extension to wrapper events + output
serving is the proposed addition; it reuses the same infrastructure
rather than introducing new substrate.

The math layer is untouched; the framework's integrity gates
(`verify_symbolic_integrity.py`, `verify_no_hedging.py`,
`verify_no_aggression.py`) continue to run independently and produce
their own chain entries in the existing logs.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud
session on 2026-05-13. The two-chain design (cache spine + output
branches), the "shadow null" framing for undetected harm, the
verify-without-reveal property, and the regulatory-positioning
choice (don't promise perfection; promise accountability under
imperfection) were named by the user; the LLM contribution was
structuring the chain-entry schemas, mapping to specific EU AI Act
articles + GDPR provisions, the implementation-considerations table,
and the open-questions list.

Per `.claude/rules/symbolic-integrity.md` and
`.claude/rules/no-aggression.md`: framing-layer artifact, not a math
derivation. The EU AI Act and GDPR mappings describe architectural
*support* for the provisions; actual compliance for any specific
deployment depends on system risk classification + deployer posture
+ per-jurisdiction interpretation. LLM co-drafting disclosed per
`docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the
user's.
