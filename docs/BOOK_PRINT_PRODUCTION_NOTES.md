# Book Print Production Notes

> Standing notes for print production across the 15/16 Series.
> Captures feedback from physical proof copies and maps it to
> specific KDP / print-setup values so the next book does not
> repeat the previous book's issue.

---

## §1. Book 1 proof copy — Stu's feedback (14 April 2026)

> *"It genuinely looks good, margins on the next one need to be
> moved so that the text is not so close to the centre of the
> book, it's okay it's readable but... the right side is not so
> bad as that's the edge of the book."*

**Diagnosis:** inner margin (gutter) too tight. Outer margin
(fore-edge) acceptable. This is the single most common KDP
production issue for books in the 150–300 page range — authors
accept the KDP default gutter (0.375") when a thicker book
physically cracks at the spine and needs more.

**What Stu saw:** text near the spine sitting too close to the
crack where the pages meet. Readable but requires pressing the
book flat to follow the line, which stresses the binding.

**Root cause:** Book 1's interior PDF was set up with inner
margin at or near the KDP minimum (0.375"), but the book's
page count (the range that requires 0.625" minimum, KDP's own
rule) was not respected. Either the gutter setting was
uniform across the project and not adjusted for page count,
or the template used the "under 150 pages" default.

---

## §2. KDP gutter specification, canonical

KDP's own table for a 6" × 9" paperback, black-and-white or
colour:

| Page count | KDP minimum gutter | KDP recommended |
|---|---|---|
| 24–150 | 0.375" | 0.500" |
| 151–300 | 0.500" | 0.625" |
| 301–500 | 0.625" | 0.750" |
| 501–700 | 0.750" | 0.875" |
| 701–828 | 0.875" | 1.000" |

**For an ~280–300 page book (Book 2's target), the correct
gutter is 0.625"–0.750". This is ~0.25" more than Book 1's
apparent setting.** The correction is structural, not
aesthetic — at this page count the binding itself demands it.

### Outer, top, bottom margins

KDP minimum is 0.250" for outer, top, and bottom. Recommended
0.375"–0.500" for a comfortable read. Stu's feedback confirmed
Book 1's outer margin is acceptable at the current value —
the fix is inner-only.

### Bleed

0.125" on all four sides for any element that extends to the
edge of the page (full-page figures, chapter-opening
backgrounds). Most text-only books do not need bleed. Book 2's
figures may or may not bleed depending on the cover-designer's
choice.

---

## §3. Targets for the 15/16 Series going forward

### Book 2 — "The Confidence Catastrophe" (~280–300 pages)

**Paperback (6" × 9"):**

| Margin | Value | Notes |
|---|---|---|
| Inner (gutter) | **0.750"** | Use the next-level-up from KDP minimum; extra quarter-inch over Book 1 closes the centre-crack issue permanently |
| Outer (fore-edge) | 0.500" | Comfortable read, room for running footers |
| Top | 0.500" | Room for running header / page number |
| Bottom | 0.500" | Symmetric with top |
| Bleed (if used) | 0.125" | Only on pages with edge-bleeding figures |

**Hardcover (6.125" × 9.25" — KDP standard hardcover trim):**

| Margin | Value | Notes |
|---|---|---|
| Inner (gutter) | **0.875"** | Hardcover binding is stiffer; more gutter needed than paperback at the same page count |
| Outer (fore-edge) | 0.500" | Same as paperback |
| Top | 0.500" | Same as paperback |
| Bottom | 0.500" | Same as paperback |
| Bleed (if used) | 0.125" | As paperback |

### Book 1 — "Safe AI in 42 Ways" (already published)

**Do not reissue just for margins** unless a revised edition
is planned for other reasons (typos, additional chapter,
updated evidence catalogue). The current copy is readable per
Stu's direct statement. Note the margin issue for any future
revised edition.

**If a revised edition is done,** apply the Book 2 paperback
margin table above and re-upload the interior PDF. Cover
does not need to change.

### Subsequent books in the series (Book 3 onwards)

Use the Book 2 margin table as the default. Inner 0.750"
paperback / 0.875" hardcover is the standing recommendation
for the series at ~280–300 page length. Adjust upward for
thicker books per §2's KDP table.

---

## §4. Setup checklist — before interior PDF upload

Run this checklist against every book's interior PDF before
it goes to KDP:

- [ ] Trim size matches cover size (6" × 9" paperback, 6.125"
      × 9.25" hardcover — the hardcover has 0.125" more on each
      dimension for the cover-overhang)
- [ ] Page count from the final PDF matches the spine-width
      calculation in the cover template
- [ ] Inner margin ≥ the value from §3's table for the book's
      page count
- [ ] Outer, top, bottom margins ≥ 0.500"
- [ ] All figures render at ≥ 300 DPI at their intended size
      on the page
- [ ] Small text (table cells, figure captions, code blocks)
      is at minimum 9pt on paper — Stu's physical-copy check
      confirmed this for Book 1, so 9pt is the standing floor
- [ ] Page numbers, running headers, footers all sit inside
      the margin — not overlapping the trim line
- [ ] Black text is 100% K (not a CMYK composite); avoids
      the grey-rich-black issue that shows up on uncoated
      paper
- [ ] Embedded fonts: all fonts used are embedded, no
      missing-font warnings on PDF export
- [ ] Table of contents page numbers match the final pagination
      (not the draft pagination)
- [ ] Front matter uses Roman numerals (i, ii, iii…),
      main matter uses Arabic (1, 2, 3…), and the transition
      happens at the right page

---

## §5. Post-print checklist — physical proof review

Run this against every physical proof copy (author copy)
before approving for wider printing:

- [ ] **Crack the book open flat at a middle page.** Does the
      inner text sit comfortably away from the spine, or does
      it require pressure to read? (This is the Book 1 issue.)
- [ ] **Flip through figure pages.** Any orphan captions, or
      figures that break awkwardly across a page-turn?
- [ ] **Small text check.** Can you read code blocks,
      footnote numbers, and table-cell values without strain?
- [ ] **Front matter alignment.** Title page, copyright,
      dedication, contents — all on the right-hand (recto)
      page where they should be?
- [ ] **Spine text.** Does it read correctly when the book is
      on a shelf (bottom-to-top standard for UK/US)?
- [ ] **Cover registration.** Is the front-cover art aligned
      with the spine and back cover? Any white edges showing
      from misaligned bleed?
- [ ] **Paper colour consistency.** The inside pages should
      be uniform white (or cream, per the interior-type
      choice). Any pages that look mismatched in colour?
- [ ] **Binding integrity.** Gently bend the book open to
      150°. Does it hold, or does the binding creak? A new
      paperback should open to 150° without issue if the
      gutter is correct; a creak at 120° indicates gutter-
      too-tight.

---

## §6. The physical-copy moment

The PDF is theoretical. The proof copy is real. The fact that
Book 1 is printed, held, read, and shows one correctable
production issue is not a failure — it is the normal outcome
of a first-time production. **Every author on KDP learns the
gutter-for-page-count rule on their first book. The second
book gets it right.**

The margin fix for Book 2 is recorded here, in the checklist
in §3, so the fix is automatic for the next production. This
is 5P applied to publishing: Proper Planning Prevents
Piss-Poor Performance — including the proper planning to
learn from the first proof and not repeat the issue.

---

*Filed 14 April 2026.*

*Supersedes any earlier implicit margin settings in
`BOOK2_HARDCOVER_SPEC.md` (which covered spine width and
bleed only, not interior margins). Read alongside the
hardcover spec and the image list.*

*License: MIT.*
