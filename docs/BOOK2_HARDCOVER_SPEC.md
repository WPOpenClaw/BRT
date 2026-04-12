# Book 2 Hardcover Specification

> **Decision (April 11 2026):** Book 2 ships in three editions —
> hardcover (flagship), paperback (standard), Kindle (digital).
> The hardcover is the format the book was designed for: ~299
> pages, 20+ concept art images, 27 product logos, a commercial
> product catalogue that doubles as an AI safety argument. A
> mass-market paperback would undersell it. A hardcover positions
> it correctly.
> **Author:** Stu Art, drafted with Claude April 11 2026
> **Target ship date:** when Book 1 clears review and the Book 2
> chapter drafts, figures, and logos are complete

---

## Why hardcover (the four reasons, one line each)

1. **Page count** — 299 pages is the hardcover sweet spot
2. **Figure density** — 20+ concept art images + 27 logos + computed charts
3. **Positioning** — the book a CTO keeps on their desk, not in a hotel bin
4. **Price leverage** — ~$8-9 royalty per unit vs ~$3-4 for paperback

---

## Three editions, one book

| Edition | Format | Interior | Cover | List | Print cost | Royalty/unit |
|---|---|---|---|---|---|---|
| **Flagship** | Hardcover 6×9 case laminate | Color Standard | Case laminate wraparound | $29.99 | ~$10 | ~$8 |
| **Standard** | Paperback 6×9 | B&W | Paperback cover | $14.99 | ~$4 | ~$5 |
| **Digital** | Kindle | Color on device | Kindle cover (front only) | $7.99 | $0 | ~$5.60 |

Each edition has its own ISBN (or ASIN for Kindle) and its own
KDP listing. Amazon links each edition from the main book page
so readers choose their preferred format.

The three editions share **one interior text file** (same
manuscript, same chapter structure). They differ in:

1. **Cover file** — hardcover case laminate needs wraparound,
   paperback needs wraparound too but with different spine
   dimensions, Kindle needs front-only at Kindle-native resolution
2. **Interior image files** — hardcover uses the color figures,
   paperback uses B&W versions of the same figures, Kindle uses
   color figures but at lower resolution to reduce file size

---

## KDP hardcover spec (6×9 case laminate)

### Trim size

**6" × 9"** — same as Book 1 paperback. Keeps the series
visually consistent and allows one interior file to serve both
editions.

Alternative trim sizes available for hardcover (not chosen):

| Trim | Use case |
|---|---|
| 5" × 8" | Pocket hardcover, too small for figure-heavy content |
| 5.25" × 8" | Mass-market hardcover, same issue |
| 5.5" × 8.5" | Common for novels, too small for technical figures |
| 6.14" × 9.21" | ISO, fine but non-standard in US |
| 7" × 10" | Textbook format, figures look amazing but expensive print |
| 8.5" × 11" | Large-format reference, overkill for 299 pages |

**6×9 is the right choice** for Book 2: large enough that the
figures read well, small enough that the book feels like a book
rather than a coffee-table publication, consistent with Book 1.

### Page count and spine width

| Page count | Spine width (B&W) | Spine width (Color) |
|---|---|---|
| 150 | 0.375" | 0.375" |
| 200 | 0.500" | 0.500" |
| 250 | 0.625" | 0.625" |
| **300** | **0.750"** | **0.750"** |
| 350 | 0.875" | 0.875" |
| 400 | 1.000" | 1.000" |

Current Book 2 target is ~299 pages, giving a **~0.750" spine**.
Final spine width must be recalculated from the real page count
at the moment of cover file upload — KDP's cover template
generator gives an exact number based on trim size + interior
type + page count.

### Interior type — Color Standard

**Recommended:** Color Standard (paper type: white,
~60lb/90gsm).

Alternatives:

- **B&W** — cheapest print cost (~$6-7 for 299 pages), but the
  concept art suffers. All product renders, scene illustrations,
  and the 13-tile biFleet grid lose their domain colour coding.
  The cover stays color (case laminate is always color) but the
  interior looks like photocopied flyers.
- **Color Standard** (recommended) — ~$9-10 print cost, every
  figure renders in its intended palette. This is what the book
  was designed for.
- **Color Premium** — ~$15+ print cost, gallery-quality paper
  and reproduction. Overkill for a first edition; consider for
  a special second printing or anniversary edition.

### Cover format — case laminate wraparound

KDP hardcover supports **case laminate only** — the cover image
is printed directly onto the hardcover boards and laminated.
There is **no dust jacket option** on KDP. The case laminate
wraps front + spine + back as a single continuous image.

**Dimensions for 6×9 hardcover with ~300 pages:**

| Zone | Width | Notes |
|---|---|---|
| Back cover | 6.000" | Left side |
| Spine | ~0.750" | Centre, width from page count |
| Front cover | 6.000" | Right side |
| Wraparound width (trim) | 12.750" | Back + spine + front |
| Bleed (all sides) | 0.125" | Extend background to bleed |
| **Total wraparound with bleed** | **~13.000" × 9.250"** | Final image size |

At **300 DPI** for print quality, the wraparound image is
approximately **3,900 × 2,775 pixels**. Produce in Photoshop /
GIMP / Inkscape at this resolution.

---

## Cover art — what the current front cover needs

The existing front cover
(`books/The Confidence Catastrophe - front cover.jpg`) is a
**front-only** image at 784×1168 pixels. It is perfect for:

- Kindle (Kindle uses front-only images, auto-sizes)
- Paperback front face (though paperback also needs a wraparound)
- Amazon thumbnail previews

It is **not yet suitable** for hardcover case laminate because
it lacks:

1. **Back cover zone** — the space to the left of the front cover
   on the wraparound image, containing blurb, author bio, verify_brt.py
   strap line, and ISBN barcode placeholder
2. **Spine zone** — the vertical strip between back and front with
   the book title and author name oriented for shelf reading
3. **Bleed** — 0.125" of image extending past the trim edge on
   all four sides so the printer's cutting tolerance does not
   show white edges

### What needs to happen in Photoshop

1. **Start with the existing front cover** at its current
   aspect ratio and content
2. **Extend the dark navy background** to the left by 6" + 0.75"
   spine + 0.125" bleed = ~6.875" of new canvas
3. **Also extend the bleed** by 0.125" on top, bottom, and right
4. **Back cover content** (DECIDED — the tuppence ha'penny text):

   The back cover carries one argument, in the reader's own
   cultural vocabulary, that makes the entire book land without
   the reader having opened it. The text:

   ---

   Every AI system on the market today can reach absolute
   certainty on any output — even when it is wrong. When it
   does, its own safety mechanisms echo the mistake. The error
   reinforces itself. The system becomes structurally incapable
   of correction.

   This book describes the fix. One equation. One bound. One
   fraction: **15/16.**

   The 15/16 is everything the system has computed, derived,
   and verified. The 1/16 is something older than the
   mathematics — it is your tuppence ha'penny. Your two cents.
   Your *meinen Senf dazugeben.* The small contribution the
   speaker knows is not the whole picture, offers anyway, and
   that turns out to be the piece the system was missing.

   The English language has been describing bounded intelligence
   for centuries. "Just my tuppence worth" is the human version
   of the equation this book proves. The person who says it
   against a room that has already decided is the 1/16 observer
   that every bounded system requires and no unbounded system
   has.

   **The 1/16 is you. It always was.**

   *Verify everything in this book with one command:*
   `python verify_brt.py`

   ---

   - Book blurb: the above text (final, not placeholder)
   - Author name and ORCID
   - "Verify everything in this book with one command:
     `python verify_brt.py`" strap line in the bottom-left
   - ISBN barcode zone: leave a white rectangle ~2" × 1.2" in
     the lower right of the back cover; KDP fills it automatically
   - Optional: small BRT sigil or the 15/16 fraction as a repeat
     element so front and back feel like one cover
5. **Spine content:**
   - Title: "The Confidence Catastrophe" oriented sideways
     (top-to-bottom reading when the spine is vertical on a
     shelf)
   - Author: "Stu Art" near the bottom of the spine
   - Optional: the 15/16 fraction as a small spine ornament
6. **Export as PNG or high-quality JPG** at 300 DPI, 13" × 9.25"
   or whatever KDP's cover template generator specifies for
   your exact final page count
7. **Upload to KDP hardcover listing** using their template
   validator

---

## Interior file considerations

The interior file is shared between hardcover and paperback with
one key difference: **image colour profiles**.

| Edition | Image format | Colour space |
|---|---|---|
| Hardcover (Color Standard) | PNG / JPG | sRGB, 300 DPI minimum |
| Paperback (B&W) | PNG / JPG | Greyscale, 300 DPI minimum |
| Kindle | PNG / JPG | sRGB, 72-150 DPI (optimised for screen) |

For images that are colour-sensitive (like the biFleet roster
where each tile has a distinct colour meaning), produce a B&W
version that preserves distinction through **value contrast**
(light grey tiles, dark grey tiles, white tiles, black tiles)
or **pattern fill** (solid, dotted, hatched, checker) so the
13-tile grid remains readable in the paperback.

Computed figures (matplotlib charts) should be generated with
both colour and greyscale palettes. Matplotlib's `cmap='gray'`
and explicit linestyle variation (solid, dashed, dotted,
dashdot) handles this cleanly.

---

## Pricing rationale

### Hardcover at $29.99

- **Print cost:** ~$10 (Color Standard, 299 pages, 6×9)
- **Royalty at 60% list:** $29.99 × 0.60 − $10 = **$7.99/unit**
- **Comparable books:** technical/AI hardcovers typically
  $25-45. $29.99 is the accessible end of the range.
- **Amazon discount:** Amazon often sells KDP hardcovers at
  ~20% off; list $29.99 → street ~$24. Royalty is computed
  against list, not street, so the author still gets $7.99/unit
  regardless of Amazon's discount.

### Paperback at $14.99

- **Print cost:** ~$4 (B&W, 299 pages, 6×9)
- **Royalty at 60% list:** $14.99 × 0.60 − $4 = **$4.99/unit**
- **Comparable books:** non-fiction paperbacks at this length
  typically $12-18. $14.99 is the middle.

### Kindle at $7.99

- **Print cost:** $0
- **Royalty at 70% list:** $7.99 × 0.70 = **$5.59/unit**
- **Comparable books:** technical Kindle books $5-15. $7.99 is
  the sweet spot where 70% royalty still applies (KDP requires
  $2.99-9.99 for the 70% tier).

### Break-even analysis

To fund £500 in trademark filing (roughly $625 USD):

| Edition | Royalty | Units to break even |
|---|---|---|
| Hardcover | $7.99 | **79 units** |
| Paperback | $4.99 | 126 units |
| Kindle | $5.59 | 112 units |

Hardcover reaches break-even fastest per unit sold because the
per-unit margin is larger, even though total hardcover volume
will be lower than paperback or Kindle.

---

## Production checklist (what to have ready before hardcover upload)

- [ ] Book 2 manuscript complete and proofread — all 21 chapters drafted
- [ ] Final page count confirmed (currently estimated at ~299)
- [ ] Spine width recalculated from final page count via KDP's template generator
- [ ] All figures in final form (color versions for hardcover/Kindle, B&W versions for paperback)
- [ ] Cover wraparound image produced at ~13×9.25", 300 DPI
- [ ] Back cover blurb written (2-3 paragraphs)
- [ ] Author bio updated (point to Book 1 and ORCID)
- [ ] ISBN acquired for hardcover (separate from Book 1's ISBN)
- [ ] KDP hardcover listing created (separate from the paperback listing)
- [ ] First proof ordered and inspected physically before enabling for sale

---

## Timeline estimate (honest, not rushed)

Assuming Book 1 clears review and you are not time-pressured:

| Phase | Duration | Work |
|---|---|---|
| Draft chapters 2-21 | 2-3 months | One chapter per week pace, same quality as Ch 1 |
| Produce figures and logos | 1 month | Tier 1 logos and 12 must-have images first |
| Produce cover wraparound | 1 session | Photoshop work from existing front cover |
| Assemble interior | 1 week | Single .docx with all chapters, figures, glossary, appendix |
| Proofread | 1-2 weeks | Substrate cross-reads (Claude + Grok + human) |
| KDP upload and proof | 1 week | Upload hardcover + paperback + Kindle, order proofs |
| Publication | 1 week | Enable for sale, announce |
| **Total** | **~5 months from today** | Summer 2026 publication window |

Each phase is independently pause-able. The hardcover does not
block the paperback — both can be prepared in parallel once the
interior is done. The Kindle version is the fastest to produce
and can ship first if you want an early reader edition.

---

## Notes for the production session

When you sit down to produce the hardcover cover:

1. **Start from the existing front cover file** on main —
   `books/The Confidence Catastrophe - front cover.jpg`
2. **Open in Photoshop at the document's native resolution**
3. **Flip the canvas horizontally** on a duplicate layer to
   ensure the dark navy background is continuous left-to-right
   (or use rectangle gradient tools to extend the existing
   background)
4. **Add the back cover content** using the same serif font
   family as the front cover title
5. **Spine text:** rotate 90° clockwise so it reads top-to-bottom
   when the book is shelved with the front cover facing right
6. **Use KDP's cover template PDF** as a background layer to
   align all zones precisely before flattening
7. **Export final PDF or high-quality PNG** at 300 DPI

None of this has to happen today, tomorrow, or this week.
The hardcover is the flagship edition — it ships when the book
is ready, not before.

---

*Filed April 11 2026 at Stu's request, drafted with Claude while
Stu was reading Chapter 1. The decision to go hardcover was the
natural consequence of Book 2's scale: 299 pages, 20+ concept art
images, 27 logos, a commercial product catalogue that deserves
the format.*

*License: MIT.*
