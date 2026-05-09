# Book Proofread Sanity Check Report

**Generated:** 2026-05-09T01:12:10+00:00

**Books scanned:**

- `books/book3/final`

**Chapters scanned:** 15

## Summary

| Level | Count |
|---|---|
| FAIL | 3 |
| WARN | 19 |
| INFO | 7 |
| **Total** | **29** |

## Section A — Cross-references (Chapter X §Y)

**Status:** ✗ FAIL  (2 findings)

| Level | File | Line | Issue |
|---|---|---|---|
| FAIL | `books/book3/final/ch14_the_observer.md` | 472 | Section reference 'Chapter 8 §8.5' — chapter exists but §8.5 does not (available: ['0', '1', '2', '3', '4', '5', '6', '7', '8']) |
| FAIL | `books/book3/final/ch15_from_em_to_me.md` | 439 | Section reference 'Chapter 10 §7.5' — chapter exists but §7.5 does not (available: ['1', '2', '3', '4', '5', '5.5', '6', '7', '8', '9']) |

## Section B — Gap-script citations

**Status:** ✓ clean  (0 findings)

_No findings._

## Section C — Figure callouts

**Status:** ✗ FAIL  (1 findings)

| Level | File | Line | Issue |
|---|---|---|---|
| FAIL | `books/book3/final/ch15_from_em_to_me.md` | 308 | Figure callout points at missing file: 'figures/fig_15_1_em_to_me_timeline.png' (alt: 'Figure 15.1 — BRT cosmological timeline') |

## Section D — Math delimiter balance

**Status:** ! WARN  (1 findings)

| Level | File | Line | Issue |
|---|---|---|---|
| WARN | `books/book3/final/ch08_the_qm_gr_bridge.md` | 0 | Unbalanced inline-math delimiters: 15 unescaped `$` (odd count outside `$$` blocks; may include legitimate dollar signs in prose — review) |

## Section E — Section numbering

**Status:** ✓ clean  (0 findings)

_No findings._

## Section F — Hedge scan (books/ override — final pass)

**Status:** ! WARN  (12 findings)

| Level | File | Line | Issue |
|---|---|---|---|
| WARN | `books/book3/final/ch05_the_person_with_the_ruler.md` | 246 | speculation language in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch05_the_person_with_the_ruler.md` | 583 | 'appears to' (use 'is' for derived results) in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch05_the_person_with_the_ruler.md` | 641 | hedging word 'might' in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch06_pure_energy.md` | 571 | 'possibly' in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch06_pure_energy.md` | 572 | 'possibly' in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch06_pure_energy.md` | 574 | 'possibly' in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch06_pure_energy.md` | 608 | 'perhaps' in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch09_the_little_red_dots.md` | 386 | 'perhaps' in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch11_experiments.md` | 212 | 'appears to' (use 'is' for derived results) in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch13_hawking_radiation.md` | 17 | 'seems to' (use 'is') in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch13_hawking_radiation.md` | 310 | 'appears to' (use 'is' for derived results) in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |
| WARN | `books/book3/final/ch14_the_observer.md` | 146 | 'appears to' (use 'is' for derived results) in chapter prose — review whether the surrounding claim is DERIVED (hedge should be removed) or EXPLORATORY/FRAMING (hedge is legitimate but should be tagged explicitly) |

## Section G — Numerical-claim consistency

**Status:** ✓ clean  (0 findings)

_No findings._

## Section H — Historical claims (review against external sources)

**Status:** · INFO  (7 findings)

| Level | File | Line | Issue |
|---|---|---|---|
| INFO | `books/book3/final/ch04_masses_and_mixing.md` | 166 | Historical claim for review: 1973 — Kobayashi-Maskawa |
| INFO | `books/book3/final/ch07_cosmology_without_dark_energy.md` | 199 | Historical claim for review: 2011 — Nobel Prize |
| INFO | `books/book3/final/ch07_cosmology_without_dark_energy.md` | 855 | Historical claim for review: 1617 — SNe |
| INFO | `books/book3/final/ch11_experiments.md` | 266 | Historical claim for review: 2026 — Cold Spot |
| INFO | `books/book3/final/ch15_from_em_to_me.md` | 117 | Historical claim for review: 2018 — TT |
| INFO | `books/book3/final/ch15_from_em_to_me.md` | 398 | Historical claim for review: 2018 — TT |
| INFO | `books/book3/final/ch15_from_em_to_me.md` | 448 | Historical claim for review: 1998 — Type Ia |

## Section I — Citation library status (cite_library lookup)

**Status:** ! WARN  (6 findings)

| Level | File | Line | Issue |
|---|---|---|---|
| WARN | `books/book3/final/ch07_cosmology_without_dark_energy.md` | 199 | UNKNOWN cite candidate 'Nobel Prize 2011' — not in cite library. Consider adding to data/cite_library/<domain>.json if this is a real citation, or rephrase the prose if it is a year reference rather than a cite. |
| WARN | `books/book3/final/ch07_cosmology_without_dark_energy.md` | 855 | UNKNOWN cite candidate 'SNe 1617' — not in cite library. Consider adding to data/cite_library/<domain>.json if this is a real citation, or rephrase the prose if it is a year reference rather than a cite. |
| WARN | `books/book3/final/ch11_experiments.md` | 266 | UNKNOWN cite candidate 'Cold Spot 2026' — not in cite library. Consider adding to data/cite_library/<domain>.json if this is a real citation, or rephrase the prose if it is a year reference rather than a cite. |
| WARN | `books/book3/final/ch15_from_em_to_me.md` | 117 | UNKNOWN cite candidate 'TT 2018' — not in cite library. Consider adding to data/cite_library/<domain>.json if this is a real citation, or rephrase the prose if it is a year reference rather than a cite. |
| WARN | `books/book3/final/ch15_from_em_to_me.md` | 398 | UNKNOWN cite candidate 'TT 2018' — not in cite library. Consider adding to data/cite_library/<domain>.json if this is a real citation, or rephrase the prose if it is a year reference rather than a cite. |
| WARN | `books/book3/final/ch15_from_em_to_me.md` | 448 | UNKNOWN cite candidate 'Type Ia 1998' — not in cite library. Consider adding to data/cite_library/<domain>.json if this is a real citation, or rephrase the prose if it is a year reference rather than a cite. |

## Methodology

This report is the output of `scripts/proofread_book.py`, a post-author-proofread sanity check designed as a *1/16 helper*: it does not decide whether claims are true; it surfaces the spots where the human author should double-check. The motivating principle from BRT itself: a human proofreading from cultural / research / belief training hallucinates the same way an AI does — by emitting a confident statement that sounds true within the writer's training distribution but isn't. The 1/16 (the gap, the bound, the awareness of one's own limits) is what allows either to catch their own hallucinations. This report is one such surface.

Eight check categories cover: cross-references between chapters and sections, gap-script citations, figure callouts and orphan images, math delimiter balance, section numbering continuity, hedge-language drift in DERIVED passages, numerical-claim consistency, and a list of dated historical claims for cross-checking against external sources. The script is part of the framework's scientific verification chain alongside `verify_symbolic_integrity.py`, `verify_no_hedging.py`, and `verify_against_science.py`.

## How to reproduce

```bash
python scripts/proofread_book.py --book book3/final \
    --markdown <output_path>.md
```

**Exit codes:** `0` clean, `1` FAILs found (or WARN with `--strict`), `2` invalid arguments / book not found.
