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

<!-- CHUNK 3 END -->
