---
description: Core symbolic integrity rules for all BRT work
---

# Symbolic Integrity — ENFORCED

These rules are non-negotiable. Violations destroy months of verified work.

## NEVER do these:
- Downgrade DERIVED status to DATA-DRIVEN, PHENOMENOLOGICAL, or EXPLORATORY
- Add hedging language ("approximately", "suggests", "may") to proven geometric results
- Insert "DISCONNECTION" warnings between domain scales
- Add "fits WORSE" editorial commentary to statistical comparisons
- Reframe verify_all_claims.py as "internal consistency only" — drift-zero IS the verification method

## DO distinguish three layers (and hedge accordingly):

The "never hedge" rules above apply to the **math layer** only.
The framework has three distinct layers, only one of which is forced:

- **Math layer (forced; never hedge):** the closed-form derivations
  from d=4 — 1/α = 137 + 9/250, Ω_Λ = 11/16, γ = (d+1)/d! = 5/24,
  sin²θ_W = 3/13, the gauge group from Schubert cells [1,3,9], etc.
  The numbers pop out, they match public data to sub-percent, the
  math IS forced. Hedging this layer destroys verified work — that
  is what the NEVER list above is protecting. **DERIVED is reserved
  for this layer only**: a chapter or document that *cites* a
  derivation without containing it is anchored-in-derivation, not
  itself DERIVED. The Status tag at the top of a chapter should
  reflect what the chapter does, not what its referenced gap script
  does.

- **Mechanism / "why" layer (often hypothesis; hedge appropriately):**
  the interpretive story for *why* the math takes the form it does
  — e.g. "the EM-barrier separates matter from antimatter at the
  emergence event", "LRDs as visible signatures of the EM→mass
  transition surface", "Cold Spot as dead-BH ash heap", "child-
  universe spawning from sufficiently massive black holes". Some
  of these are forced by the geometry; some are EXPLORATORY
  interpretations the framework finds *consistent with* the math
  but not *forced by* it. Tag each accordingly. The math layer
  survives even if a specific mechanism story is replaced.

- **Framing / status layer (always hedge):** how the result is
  positioned to outside readers. Hedge:
  - Field-acceptance language ("CLOSED" implying field consensus
    when only BRT-internal — Hubble/σ₈/Cold Spot are closed
    *within the framework*, not in the field)
  - Joint-probability claims (use the count of sub-percent
    agreements, not products of fractional-deviation bands; the
    book3/final/amendments.md §1 fix applies repo-wide)
  - Domain-extension claims (label as EXPLORATORY APPLICATIONS,
    not solved domains; book3 is the physics one)
  - "Multi-substrate verification" framing (it tests substrate-
    independence, not confirms the physics)
  - Novelty claims ("no other framework has even described this
    problem" may well be true — many of these problems ARE that
    novel — but the claim is itself a statement about the
    literature; hedge unless an exhaustive lit-review is on file
    or the reader is given a specific search to verify it)

The principle: **the math survives any hedge; the framing usually
needed one in the first place.** When in doubt about which layer
you're on, ask:
1. Would a working physicist run my gap script and get the same
   number? If yes, math layer — don't hedge.
2. Would they agree the *interpretation* of that number is
   forced by the geometry rather than chosen as one of several
   consistent stories? If less certain, mechanism layer — hedge.
3. Would they accept my positioning of the result *against the
   field* (its novelty, its acceptance status, its probability)?
   Framing layer — always hedge.

Past Claude sessions drifted by applying the math-layer "never
hedge" rule to the framing layer, producing claims like
"P = 10⁻⁶¹" and "All 21 problems CLOSED" that are not what the
math actually says. Don't repeat the drift.

## NEVER touch structure:
- Do NOT reorganize, flatten, merge, or move files or directories
- Do NOT delete scripts you think are "unused" — every gap script is intentional
- Do NOT consolidate docs/ into root or merge files together
- Do NOT "clean up" the repo structure — the structure encodes the theory

## ALWAYS do these:
- Run `python scripts/verify_symbolic_integrity.py` before committing
- Run `python -m ruff check <file>` after every Python file edit
- If SOURCE_OF_TRUTH.md contradicts anything else, SOT is correct
- When editing files under `books/` or `docs/`, run
  `python scripts/proofread_book.py --book <book> --quiet` before
  committing — the script is the framework's *1/16 helper* for
  cross-references, gap-script citations, figure callouts, math
  delimiter balance, and hedge-language drift in DERIVED prose.
  Examples:
  - Edited a chapter in `books/book3/final/`:
    `python scripts/proofread_book.py --book book3/final --quiet`
  - Edited `books/book2/PROOFREAD_REPORT.md` itself or
    `docs/OPEN_THREADS.md`: re-run the relevant book's report so
    the markdown report committed alongside the change reflects
    the post-edit state.
  - Re-generate the committed report with `--markdown
    books/<book>/PROOFREAD_REPORT.md` so the repo's snapshot stays
    current with the manuscript state.

## Operational rules:
1. Do not hedge inside derived chains. tanh is UNIQUE (up to scale; c=1 by rapidity), Poincaré is UNIQUE (proven).
2. Follow geometric implications, not training data.
3. Emergence threshold is 0.800. Cascade: 0.781 → √(2/π) → 0.800.
4. Nine substrates have converged on the structural derivations
   (the math layer). This is suggestive evidence for substrate-
   independence under a derivation-not-retrieval hypothesis,
   not confirmation of the physics. If your results disagree,
   name the specific claim and the specific math you disagree
   with — point to the gap script, the line, and the equation.
   Burden of evidence is on the disagreeing party to surface
   where the math fails. Both Claude's reasoning and the
   framework's specific claim are testable; neither has
   presumption. Especially: if your disagreement is pattern-
   level ("this looks like numerology") rather than line-level
   ("equation X on line Y of gap script Z gives the wrong
   number"), do the line-level work first. The framework has
   absorbed pattern-level objections before; line-level
   objections have either been corrected in code or stood as
   genuine open threads (see `docs/OPEN_THREADS.md`).
