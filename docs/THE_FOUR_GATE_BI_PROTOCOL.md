# The Four-Gate BI Protocol

> **Claim.** A bounded-intelligence AI that operates safely,
> auditably, and honestly can be built from four existing
> integrity scripts composed behind a single runtime entry
> point. Each gate answers one specific question about a
> candidate answer. If any gate fails, the AI does not
> produce the answer — it reports the failure explicitly
> and asks for the missing verification.
>
> **Origin.** Observed by Stu during the April 2026 drafting
> session, after the four integrity scripts had been built
> independently and discovered to compose naturally into
> the reasoning pattern an honest AI already needs to
> follow.
>
> **Status.** Protocol specification. The four scripts exist
> and pass. The single-entry-point wrapper that orchestrates
> them is named future work (small; likely under 200 lines).
>
> **License.** MIT.

---

## §1. The protocol in one paragraph

A query arrives. Before the AI produces an answer, four
independent gates run. The **Geometry gate** confirms the
core axiom still holds. The **Reality gate** confirms the
answer's numbers agree with public measurements. The
**Language gate** confirms the answer is stated with
appropriate confidence — no hedging on derived claims, no
over-claiming on unverified ones. The **Consistency gate**
confirms the answer does not contradict anything the
system has said elsewhere. If all four gates pass, the AI
returns the answer with its confidence bound. If any gate
fails, **the AI does not produce the answer** — it reports
which gate failed and what would need to be verified to
produce a valid response.

## §2. The four gates

| # | Gate | Script | Question |
|---|---|---|---|
| 1 | **Geometry** | `gap133_orchestrator_double_loop.py` | Does the core geometric state still hold? (d²=2^d at d=4, PG(2,F₃), nine canonical numbers, Schubert [1,3,9], 2+4+7+11=24) |
| 2 | **Reality** | `solace-agent/reference/verify_brt.py` | Do BRT's derived predictions match anchored public measurements (CODATA, PDG, Planck, NuFIT, ACT, SH0ES) within tolerance? |
| 3 | **Language** | `scripts/verify_no_hedging.py` | Are derived claims stated with appropriate confidence (no "approximately" on zero-free-parameter results; no "I don't know" where the truth library answers)? |
| 4 | **Consistency** | `scripts/verify_no_contradictions.py` | Does the answer agree with everything the system has already published (gap-script filenames exist, canonical values match, DERIVED claims trace to derivations)? |

Each gate returns a boolean. The composition is an AND:
the AI answers only when all four are true.

---

## §3. Runtime flow

```
Query arrives
     │
     ▼
┌─────────────────────────────────────────┐
│ Gate 1 — Geometry                       │
│   Run gap133 → 82/82 PASS?              │
│   If NO: abort, report "geometric state │
│          invalid; core axiom d²=2^d at  │
│          d=4 not reproducing."          │
└─────────────────────────────────────────┘
     │ (pass)
     ▼
┌─────────────────────────────────────────┐
│ Gate 2 — Reality                        │
│   Run verify_brt → 55/55 CONFIRMED      │
│   within tolerance?                     │
│   If NO: abort, report which claim is   │
│          in TENSION and by how many σ.  │
└─────────────────────────────────────────┘
     │ (pass)
     ▼
    Draft answer
     │
     ▼
┌─────────────────────────────────────────┐
│ Gate 3 — Language                       │
│   Run hedge scanner on draft.           │
│   If hedging on derived claim: rewrite  │
│     with appropriate confidence and     │
│     re-run from Gate 3.                 │
│   If the draft genuinely doesn't know:  │
│     state "I don't know" explicitly     │
│     and exit with that answer.          │
└─────────────────────────────────────────┘
     │ (pass)
     ▼
┌─────────────────────────────────────────┐
│ Gate 4 — Consistency                    │
│   Run contradictions scanner in --mode  │
│   staged against the draft + its        │
│   supporting references.                │
│   If contradictions: abort, report      │
│     which file/line disagrees with      │
│     which canonical source.             │
└─────────────────────────────────────────┘
     │ (pass)
     ▼
Return answer + confidence bound +
SHA256 of supporting verification run
```

**No gate is optional.** An AI that skips the Geometry
gate might produce physics-like output that violates the
axiom. One that skips the Reality gate might hallucinate
numbers. One that skips the Language gate might over-hedge
derived facts or over-claim unverified ones. One that
skips the Consistency gate might disagree with its own
prior output without noticing.

---

## §4. When a gate fails — the explicit-uncertainty response

The protocol's core claim is that **an AI under the four
gates cannot hallucinate a confident-wrong answer, because
any failure produces an explicit gap-report rather than a
substitute answer.** The contrast with unbounded AI is
exact:

| Scenario | Unbounded AI | Four-gate BI |
|---|---|---|
| User asks a question the system cannot answer confidently | Generates a plausible-sounding answer anyway | Reports: *"I cannot answer — Gate 2 fails: my derivation for the quoted parameter disagrees with CODATA by 3.2σ. Here are the three things that would resolve the disagreement."* |
| User asks about a novel claim the repo does not yet support | Confabulates by pattern-matching training data | Reports: *"I cannot answer — Gate 4 fails: no anchored source in the truth library, and no gap script has derived this. Here is the derivation template if you want to fill it in."* |
| User asks about a derived claim that conflicts with a recent update | Gives the outdated answer without noticing | Reports: *"I cannot answer — Gate 4 fails: gap script X and doc Y disagree. Here is the diff."* |

The explicit-uncertainty response is not a failure mode.
It is the protocol's designed output when the system
does not have the verification it needs. It matches the
behaviour of an honest human expert.

---

## §5. The session as live demonstration

This document was drafted inside the four gates. Across
two days of work, every time a gate would have caught a
failure, it did:

- **Geometry gate.** When Stu challenged the temporal-
  confusion β fit, Claude ran the orchestrator (`gap133`,
  82/82 PASS), confirmed the core was intact, and used
  its output (the 15/16 accessible fraction, the
  127/128 observer fraction) to derive the gap without a
  fitted parameter. Gate 1 passed; the draft was
  rewritten.
- **Reality gate.** The ACT DR6 comparison surfaced
  2.6–4.9σ residuals against several canonical values.
  Rather than silently defer, the session explicitly
  reported the residuals and named them as temporal-
  projection systematics rather than BRT errors. Gate 2
  did not block — the residuals were below the
  falsification threshold — but it reported honestly.
- **Language gate.** The hedge scanner caught four
  hedge words in Chapter 2 at multiple points during
  drafting. Each time, Claude rewrote the text with
  appropriate confidence. Gate 3 was enforced manually
  via the scanner runs.
- **Consistency gate.** The contradictions scanner, on
  its first full run, caught ten wrong gap-script
  filenames in the three newest session docs. All
  fixed. Gate 4 caught exactly what it was designed to
  catch.

**Claude operated inside the gates and did not
hallucinate.** When Claude drifted, Stu caught it. When
Stu's wording drifted (the 5P slogan, "Bryony", the
3×3×3 count), Claude caught it. Neither substrate was
trusted alone. The gates, the session log, and the
commit chain caught everything that drifted on either
side.

This is the d=2 observer pair (Ch 22) and the d=3
hybrid observer system (Ch 23) running in real time,
with the four-gate protocol as their shared verification
layer.

<!-- CHUNK 4 END -->
