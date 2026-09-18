Functional collapse occurs when an autonomous system remains operational but can no longer reliably fulfil its intended purpose because the reasoning process has become detached from reality.
"The system remains operational but can no longer reliably fulfil its intended purpose because its reasoning has detached from reality."

# Book 3 directory — TEMPORARY HOME for *Theory of 15/16ths*

> **Status:** Misaligned slot. This directory currently holds
> the **Series-position-12 manuscript** (*Theory of 15/16ths*
> — the BRT / Little Red Dots physics book), not the
> Series-position-3 manuscript (*No Ammo Wasted*). The
> realignment is deferred — see *Pending move* below.

## What this directory currently holds

The drafted Bounded Resonance Theory / Little Red Dots
manuscript:

- 14 chapters (`ch01_the_axiom.md` … `ch14_the_observer.md`)
- conclusion + preface + appendices A-G
- `final/` subdirectory with the proofread state, the
  `casual_reader/` companion, the back matter, and the
  amendments register
- `figures/` and supporting artefacts

This material is *Theory of 15/16ths*, which sits at
**position 12** of *About The 15/16 Series* in Book 1
(*Safe AI in 42 Ways*). Per the repo-wide convention (see
`books/README.md`), this manuscript belongs at
`books/book12/`, not `books/book3/`.

## Why it isn't already at `book12/`

The misalignment is historical: this was the third book
worked on after Book 1 (*Safe AI in 42 Ways*) and Book 2
(*The Confidence Catastrophe*), so it landed at the next
available numeric slot when the directory was created. The
directory-number-equals-Series-position convention was
filed afterwards.

The move is deferred rather than immediate because the
manuscript is in active proofread, with **221+ external
references** to `books/book3/` paths from:

- `data/cite_library/*.json` `cited_by` arrays (25 entries)
- `gap245_d2_triplet_audit.py` (6 hardcoded paths)
- `public/results/gap245-d2-triplet-audit.json` (29 paths)
- `solace-agent/reference/` review documents (100+ refs)
- `CLAUDE.md` (2-3 refs)
- assorted `docs/` references

Renaming mid-proofread would invalidate all of those at once
and impede the ongoing reading pass. The realignment is
therefore filed as a single mechanical pass, to be executed
once the manuscript reaches manuscript-conversion-ready state.

## Pending move

When the BRT/LRD manuscript is finalised (after the current
proofread + casual-reader companion are signed off), the
following atomic operation will run:

1. `git mv books/book3 books/book12`
2. Mechanical find-replace of `books/book3/` → `books/book12/`
   across the 221 external references listed above
3. Re-run verification chain (`proofread_book.py`,
   `verify_symbolic_integrity.py`, `verify_no_hedging.py`,
   `gap245`)
4. Commit as one move
5. Replace this directory with a Series-position-3 stub for
   the working title *No Ammo Wasted*

The deferred move is registered as **OPEN_THREADS thread
#12** in `docs/OPEN_THREADS.md`.

## Working with the manuscript today

While this README is in place, treat the directory as
*Theory of 15/16ths* for all reading and editing purposes.
The chapter files, the cite-library references, and the
proofread tooling all assume the current `books/book3/`
location. Only the directory-name itself is misaligned with
the Series position; the content is correct.

## Conventions

- See `books/README.md` for the top-level
  directory-number-equals-Series-position convention.
- Pre-commit verification:
  `python scripts/proofread_book.py --book book3/final --quiet`
- Errata lives in `books/book3/final/amendments.md` (active
  manuscript-level errata register).
- Status tags per
  `.claude/rules/symbolic-integrity.md`.
