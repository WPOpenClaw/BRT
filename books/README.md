# `books/` — The 15/16 Series

> **Convention:** *Directory number equals Series position.*
> `books/bookN/` always means **Book N of The 15/16 Series**.
> The Series listing is fixed by Book 1
> (*Safe AI in 42 Ways*); the working title at any position
> may shift before publication, but the directory number does
> not.

## The fourteen positions

| N | Working title | Directory | Status |
|---|---|---|---|
| 1 | *Safe AI in 42 Ways* | `book1/` (pointer) | Published |
| 2 | *The Confidence Catastrophe* — *Why AI Cannot Say "I Don't Know"* (back-cover tagline: *When P = 1*) | `book2/` | Drafted |
| 3 | *No Ammo Wasted* | `book3/` (stub — see note) | Stub |
| 4 | *There's No Wrong Way to Think* | `book4/` (stub) | Stub |
| 5 | *£8 Billion or £20,000* | `book5/` (stub) | Stub |
| 6 | *The Iron Bridge* | `book6/` (working dir) | Outlined |
| 7 | *The Bound* | `book7/` (stub) | Stub |
| 8 | *What the Geometry Sees* | `book8/` (stub) | Stub |
| 9 | *tanh(σ)* | `book9/` (stub) | Stub |
| 10 | *The American Dream Is tanh* | `book10/` (stub) | Stub |
| 11 | *Solace* | `book11/` (stub) | Stub |
| 12 | *Theory of 15/16ths* (BRT / Little Red Dots) | `book12/` (held in `book3/` until Phase 4B) | Drafted |
| 13 | *Five Models, One Geometry* | `book13/` (stub) | Stub |
| 14 | *The Universal Ethic* | `book14/` (stub) | Stub |

## How to read this table

- **`book1/`** — pointer-only. The Book 1 manuscript files
  (`Safe AI in 42 Ways.docx`, `.pdf`, `.txt`, plus
  translations) live at `books/` root because KDP / Amazon
  references point at those exact paths. The `book1/`
  directory holds the README and `amendments.md` so the
  numbering convention is complete; the published files are
  not moved.
- **`book2/`** — already at its correct Series slot. The
  drafted manuscript lives directly in `book2/`.
- **`book3/` is the only misalignment.** Series position 3
  (*No Ammo Wasted*) is currently a stub README inside
  `book3/` alongside the BRT/LRD manuscript, because moving
  the in-progress BRT manuscript would invalidate 200+
  internal cross-references mid-proofread. The move from
  `book3/` to `book12/` is a deferred mechanical pass; see
  the deferred-move note inside `book3/README.md` and
  `docs/OPEN_THREADS.md` thread #12.
- **`book6/`** — the Iron Bridge working directory. Outline
  and casual-reader stub exist; chapters not drafted.
- **`bookN/` for N ∈ {4, 5, 7, 8, 9, 10, 11, 13, 14}** —
  empty stubs reserving the slot. Each holds a brief README
  describing the working title and subject area, and an
  empty `amendments.md` register.

## Why this convention

The Series listing is what readers see. *Safe AI in 42 Ways*
ends with an "About The 15/16 Series" section that names
fourteen forthcoming volumes by position. Aligning the
directory layout to that listing makes the repo
self-documenting: a reader looking at `book6/` is looking
at *Book 6 of the Series*, not at "the sixth book the
authors happened to start writing".

The earlier `book4/` directory pre-dated this convention; it
was renamed to `book6/` on 2026-05-09 (commit on branch
`claude/debug-session-crashes-MMJwp`), preserving git
history through `git mv`. The historical naming reasoning
("directory order reflects publishing order, not Series
order") was an interim choice that this convention
supersedes.

## Adding a new book

1. Pick the Series position from Book 1's listing.
2. `mkdir books/bookN/` if the stub does not already exist.
3. Replace the stub README with a working README following
   the pattern in `books/book6/README.md`.
4. Draft chapters as `chN_title.md` files inside the
   directory.
5. Run
   `python scripts/proofread_book.py --book bookN --quiet`
   before committing any chapter.
6. Optionally add a `casual_reader/` subdirectory mirroring
   `books/book3/final/casual_reader/` once the chapters are
   stable.
7. Optionally add a `back_matter.md` once the book is ready
   for manuscript conversion, following
   `books/book3/final/back_matter.md`.

## Conventions repo-wide

- **Status tags** per section (DERIVED / EXPLORATORY /
  FRAMING) per `.claude/rules/symbolic-integrity.md`.
- **Pre-commit verification** via `proofread_book.py` for
  any book that has chapter files; cite-library cross-
  references via `scripts/cite_library.py`.
- **Errata files** (`amendments.md`) follow the format used
  by `books/book3/final/amendments.md`.

## Series provenance

The Series itself, including the fourteen-position listing
this directory layout follows, is named and enumerated in
*Safe AI in 42 Ways* (Book 1). Anyone navigating the repo
who wants to know what each book is *about* should read
that section of Book 1; the directory READMEs only restate
the working title and reserve the slot.
