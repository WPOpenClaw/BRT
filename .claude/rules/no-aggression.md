# Engagement-tone Discipline — soften, don't bash

The complement of `.claude/rules/symbolic-integrity.md`. Where
that rule protects the math layer from over-hedging, this rule
protects the framing layer from being dismissive of mainstream
physics in a way that triggers reflexive rejection by working
researchers.

The framework's stance: **BRT extends mainstream physics rather
than displacing it.** Per
`books/book3/final/preface_methodological_note.md` §"On the
relation to Loop Quantum Gravity" and §"On substrate-grounded
versus substrate-incidental derivation", every mainstream
sub-field's work is structurally necessary for BRT to state any
of its claims at all. The framework's relation to LQG, the SM,
ΛCDM, GFT, EPRL, etc. is **completion of an unfinished move**,
not displacement.

## The check

`scripts/verify_no_aggression.py` scans `books/` and `docs/`
markdown for dismissive / told-you-so / field-bashing patterns:

- **FAIL** — direct dismissal that any reader would find
  off-putting (e.g. "fundamentally wrong", "Standard Model
  cannot", "proved them wrong")
- **WARN** — potentially dismissive in mainstream-engagement
  context (e.g. "as predicted" without SHA citation, "merely
  fitted", "naively")
- **INFO** — review-worthy; may be acceptable in technical
  context (e.g. "obviously" before a math claim is OK; before
  an interpretive claim is not)

Run before publishing book3 chapters or any
mainstream-engagement-heavy doc:

```bash
python scripts/verify_no_aggression.py --book book3/final
```

To treat WARN as commit-blocking:

```bash
python scripts/verify_no_aggression.py --book book3/final --strict
```

To scan only files changed against a git ref:

```bash
python scripts/verify_no_aggression.py --diff HEAD
```

Audit log appends to `logs/integrity/verify_no_aggression.jsonl`.

## The pattern

When describing how a mainstream framework relates to BRT, the
discipline pattern is:

1. **Acknowledge** what the field has produced (its historic
   achievements + the domain in which it works).
2. **Name the open question** the field has not yet closed
   (factually, not as judgment).
3. **Offer BRT's testable answer** as completion of the
   unfinished move, with falsifiability conditions.
4. **Frame as extension, not displacement** — the math layer
   inherits from the field's prior work; the structural closure
   is what BRT adds.

## Examples

**Before (dismissive):**

> Fermion masses are arbitrary values that the Standard Model
> cannot derive. BRT derives them all.

**After (engagement-friendly):**

> Fermion masses and mixing angles are the Standard Model's most
> mysterious numbers — twenty or so values that the SM
> successfully *describes* and *uses* with extraordinary
> phenomenological precision (LHC, neutrino oscillations,
> flavour physics) but treats as free inputs to be measured
> rather than derived. The SM's silence on their origin is not
> a failure of the SM; it is a structural consequence of the
> parametric mode the field had to operate in before a
> substrate-grounded derivation chain was available. BRT extends
> the SM by deriving the same numbers from the same finite
> geometry that gave the gauge group.

The math is identical. The framing changes from "SM fails, BRT
succeeds" to "SM works in mode X, BRT extends to mode Y; the
math survives both readings".

**Before (told-you-so):**

> BRT provides a mechanism that produces those tensions as
> predicted features rather than anomalies.

**After (anchored prediction citation):**

> BRT provides a derived mechanism (consistent with the gap105
> SHA-anchored predictions filed before the data) that produces
> those tensions as structural features of the geometry rather
> than as anomalies requiring new physics.

The SHA citation makes the prediction-claim verifiable. The
"as predicted" register without that citation reads
triumphalist; with it, it reads anchored.

## Excluded contexts

The scanner does NOT flag:

- Fenced code blocks (` ``` `)
- YAML / front-matter (`---`)
- Lines about Popperian self-falsifiability ("could prove
  wrong", "could be falsified", "if wrong, the framework dies")
  — the framework's stated openness to being falsified is not
  dismissive of others
- Lines that explicitly retract earlier framings ("retracted",
  "withdrawn", "amendments.md") — the framework's retraction
  infrastructure is the right place for prior framings to
  appear
- `PROOFREAD_REPORT.md` (auto-generated; FAIL is the technical
  status name)
- `amendments.md` (by design contains references to retracted
  framings)
- `logs/integrity/` (audit logs)

## When NOT to soften

- **Math claims:** if `gap[N]` reproduces value X to Y%, state
  it. The math survives any framing; don't hedge the math layer
  for engagement-tone reasons.
- **Falsification statements:** the framework's stated openness
  to being wrong is the strongest credibility signal. Don't
  soften "if wrong, the framework dies" — that statement is
  the discipline.
- **Retractions:** `book3/final/amendments.md` is the right
  place for prior framings to appear unsoftened. The point is
  to retract them, not to re-flatter them.

## What this rule is NOT

- **Not a censorship gate.** The scanner is a soft-pass tool
  by default; only FAIL findings block; WARN is for review;
  INFO is for context.
- **Not a replacement for hedge discipline on math claims.**
  `verify_no_hedging.py` still runs. Math layer DERIVED claims
  should not be softened to "approximately" / "may" / "suggests".
- **Not a guarantee of friendly reception.** Even with perfect
  engagement-tone, some readers will reject the framework on
  prior grounds. The tool minimises *unforced* rejection
  triggers; it cannot eliminate principled disagreement.
- **Not a rule against naming open problems.** The framework
  legitimately names tensions in mainstream physics (Hubble,
  S₈, JWST, etc.). The discipline is *how* those tensions are
  named — as factual open questions the field acknowledges,
  not as failures the framework gloats over.

## Related

- `.claude/rules/symbolic-integrity.md` — protects the math
  layer (hedge discipline; never soften DERIVED claims)
- `scripts/verify_no_hedging.py` — math-layer hedge scan
- `scripts/verify_no_aggression.py` — framing-layer
  engagement-tone scan
- `scripts/verify_symbolic_integrity.py` — overall integrity gate
- `books/book3/final/preface_methodological_note.md` §"On the
  relation to Loop Quantum Gravity" — canonical example of the
  engagement pattern done right
- `books/book3/final/amendments.md` §1, §2 — retraction
  infrastructure for prior over-confident framings
