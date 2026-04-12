# BI Logo Inventory — Every Mark We Need

> **Purpose:** complete list of logos / symbolic marks for every
> bi-prefixed product, layer, intelligence classification, and
> org in the BI stack. Used inline in Book 2 to tag product
> mentions, and as reusable brand assets across the repo, the
> websites, and any future decks.
> **Separate from:** `docs/BOOK2_IMAGE_LIST.md` (which is the
> concept art / scene / cover list). Logos are small, repeatable,
> and appear many times. Concept art is larger, one-off, and
> appears once.
> **Author:** Stu Art, drafted with Claude April 11 2026
> **Output format:** SVG for scalability, PNG export at 256×256,
> favicon variants at 32×32 and 16×16 where applicable.

---

## Family design rules (apply to every logo)

1. **Typography.** All bi-prefixed marks use the same lowercase
   "bi" as the prefix, in a single consistent sans-serif (suggested:
   Inter, IBM Plex Sans, or similar geometric sans). The suffix
   (`Pi`, `Gate`, `OS`, `Tot`, etc.) is the same font but with
   the first letter capitalised: `biPi`, `biGate`, `biOS`.
2. **Base geometry.** Every mark sits in a 256×256 square canvas
   with the text/symbol occupying the central ~70% — leaves room
   for inline sizing without clipping.
3. **Palette.** Two primary colours per logo — one base, one
   accent — plus white/black for contrast. Limit the overall
   palette to these tones across the family:
   - Cool blue (foundation + data): `#2A4A6B`
   - Warm earth (physical layer): `#C4804A`
   - Sage green (OS + products): `#5C8A5C`
   - Gold (biTot only, per existing brand): `#C9A961`
   - Neutral slate (infrastructure): `#4A5568`
4. **Monochrome fallback.** Every logo must work in pure black
   on white. Test this first — if the mark relies on colour to
   be readable, simplify the silhouette.
5. **No AI-slop.** No gradients, no lens flares, no generative
   artefacts, no "futuristic glow." The BRT repo looks like a
   workbench; the logos look like tool-stamps on the workbench.
6. **Pair the icon with the wordmark.** Each product gets TWO
   variants:
   - **Icon-only:** just the symbol, for inline text tagging
   - **Full lockup:** icon + wordmark side by side, for headers

---

## Foundation marks (3)

### `bmax` — the activation function
- **Concept:** a stylised tanh curve — an S-shape that clearly
  asymptotes at upper and lower bounds. The bounds are drawn as
  thin horizontal lines at ±1. The curve is drawn in the accent
  colour, the bounds in the base colour.
- **Lowercase by convention** (like `softmax`, `relu`).
- **Colour:** cool blue base, warm earth accent
- **Grok prompt:** "minimalist logo icon, a clean tanh S-curve
  touching two horizontal lines at top and bottom, inside a
  rounded square, cool blue and warm earth palette, flat
  vector style, no text"

### `BI` — Bounded Intelligence
- **Concept:** uppercase "BI" in a bounded box, with the box's
  right edge slightly softened to show "tanh-like" bounding.
  The letters are firm; the container is where the bounding
  happens.
- **Colour:** slate + cool blue
- **Use:** whenever the book talks about the framework itself,
  not a specific product. Appears on the cover and chapter
  openers.

### `BGI` and `BSI`
- **Concept:** same "BI" logo family with G and S inserted.
  Visual hierarchy: BI is the base, BGI adds a subtle fleet of
  13 dots around the mark (suggesting the 13-expert fleet),
  BSI adds a ladder motif to the right (suggesting the d=4 →
  d=7 → d=11 ladder).
- **Grok prompt for BGI:** "minimalist logo, bold sans-serif
  letters BGI inside a rounded container, small arc of 13 dots
  above the letters, slate and cool blue palette, flat vector,
  clean"
- **Grok prompt for BSI:** "minimalist logo, bold sans-serif
  letters BSI inside a rounded container, three small ascending
  rectangular steps to the right of the letters, slate and
  cool blue palette, flat vector, clean"

---

## Data layer marks (3)

### `biFS` — Bounded File System
- **Concept:** a stylised document icon (rectangle with folded
  corner) with a horizontal line across the middle representing
  a SHA256 hash. The hash line extends slightly beyond the
  document edges to suggest "the chain holds it together."
- **Colour:** cool blue base, slate accent
- **Grok prompt:** "minimalist logo icon, a document shape with
  a folded upper-right corner, a horizontal hash line crossing
  the middle extending slightly past the document edges, cool
  blue and slate palette, flat vector, 256x256 rounded square"

### `biChain` — the append-only journal within biFS
- **Concept:** three linked hexagons in a horizontal row, each
  slightly offset to suggest "chain." The links are drawn as
  thin connecting lines between hex centres. Not a literal
  chain of circles — a chain of bounded (hex) regions.
- **Colour:** cool blue + slate
- **Use:** any chapter discussing the solace chain, tamper-evident
  logging, or provenance

### `biGate` — the one rule, two floats
- **Concept:** two vertical pillars with a gate arch between
  them, and a small single "eye" or dot at the centre of the
  arch representing the confidence conflict check. The gate is
  closed (vertical bar across the opening) — it's an access
  control, not a filter.
- **Colour:** cool blue + warm earth (the eye/dot)
- **Grok prompt:** "minimalist logo icon, two vertical pillars
  supporting a closed gate, a single small circle centred in
  the gate opening representing an eye or decision point, flat
  vector, cool blue with a small warm earth accent, 256x256
  rounded square, no text"

---

## OS layer marks (3)

### `biOS` — the bounded operating system
- **Concept:** a stylised chip silhouette (rounded rectangle
  with pins extending from all four sides) with a small tanh
  curve inside the chip body. The tanh curve inside is the
  distinguishing feature — this chip knows its own bound.
- **Colour:** sage green base, cool blue accent (the curve)
- **Use:** everywhere biOS is mentioned. Also the nullapi.ai
  site uses this as its primary logo.
- **Grok prompt:** "minimalist logo icon, a square microchip
  silhouette with small pins on all four sides, a tiny tanh
  S-curve drawn inside the chip body, sage green chip with
  cool blue curve, flat vector, 256x256 rounded square"

### `biFleet` — the 13-expert specialist fleet
- **Concept:** the 13 points of PG(2, F₃) arranged in the
  standard projective plane layout, with thin connecting lines
  showing a few (not all) of the lines to suggest structure
  without overwhelming the mark at small sizes. Each point is
  a filled circle.
- **Colour:** sage green points, slate connecting lines
- **Grok prompt:** "minimalist logo icon, 13 small filled
  circles arranged in a symmetric pattern (projective plane
  layout), a few thin lines connecting some of the circles to
  suggest a network but not overwhelming at small size, sage
  green circles with slate connecting lines, flat vector,
  256x256 rounded square, no text"

### `biWall` — Mandela firewall
- **Concept:** a curved shield with a mirrored surface, shown
  at a three-quarter angle so the mirror catches light from one
  side. An arrow is visible reflecting off the mirror surface.
- **Colour:** slate + cool blue
- **Use:** any chapter discussing security, defence, or the
  Mandela principle
- **Grok prompt:** "minimalist logo icon, a curved mirror shield
  at three-quarter angle with a small arrow reflecting off its
  polished surface, slate and cool blue palette, flat vector,
  256x256 rounded square, no text"

---

## Physical layer marks (2)

### `biMesh` — the physical substrate
- **Concept:** a hexagonal grid of seven hexagons (one centre,
  six around) representing the mesh topology of NPU boards.
  Each hex is filled solid; thin lines connect adjacent hexes.
  The centre hex is slightly larger to suggest the orchestrator
  role.
- **Colour:** warm earth + slate
- **Grok prompt:** "minimalist logo icon, a hexagonal tile
  pattern with one central hexagon slightly larger than six
  surrounding hexagons, thin connecting lines between adjacent
  hexes, warm earth orange palette with slate outlines, flat
  vector, 256x256 rounded square, no text"

### `biRAID` — solar redundancy for compute
- **Concept:** four rectangular solar panels arranged in a 2×2
  grid, each panel showing a subtle grid pattern of cells. A
  small sun icon in the upper corner. The panels are slightly
  tilted toward the sun.
- **Colour:** warm earth (panels) + sun gold (sun icon) +
  slate (panel frame lines)
- **Use:** any chapter on solar infrastructure, biMesh, or
  off-grid deployment
- **Grok prompt:** "minimalist logo icon, four rectangular solar
  panels arranged in a 2 by 2 grid, each panel showing internal
  grid lines for solar cells, a small sun icon in the upper-left
  corner, warm earth palette with a small gold sun, flat
  vector, 256x256 rounded square, no text"

---

## Network + browser marks (3)

### `biProtocol` — the geometric data transfer protocol
- **Concept:** a stylised packet shape (rounded rectangle with
  a pointed leading edge, like a network packet diagram) with
  "15/16" fraction displayed inside it. The packet is carrying
  the bound as part of its payload — that is the whole point.
- **Colour:** cool blue packet + warm earth fraction
- **Use:** chapters 16 (trust layer), 17 (geometric foam)
- **Grok prompt:** "minimalist logo icon, a rounded rectangular
  network packet shape with a pointed leading edge showing
  direction of travel, the fraction 15/16 displayed inside the
  packet body, cool blue packet with warm earth fraction, flat
  vector, 256x256 rounded square"

### `biNet` — the bounded network
- **Concept:** three nodes connected in a triangle, with the
  connections drawn as double lines (suggesting the biProtocol
  packet carrying verification). Minimalist, obvious at small
  size.
- **Colour:** cool blue nodes + slate connections
- **Grok prompt:** "minimalist logo icon, three filled circles
  arranged in a triangle connected by double lines, cool blue
  circles with slate connecting lines, flat vector, 256x256
  rounded square, no text"

### `biWeb` — the bounded browser
- **Concept:** a simplified browser window frame (rounded
  rectangle with a small toolbar at top, three dots for window
  controls) containing a small "verified" badge in the content
  area. The badge is a checkmark inside a shield shape.
- **Colour:** slate window + sage green badge
- **Grok prompt:** "minimalist logo icon, a simplified browser
  window frame with three small dots in the top-left for window
  controls, a small checkmark inside a shield shape centred in
  the window content area, slate window with sage green badge,
  flat vector, 256x256 rounded square, no text"

---

## Product marks (8)

### `biPi` — the $75 education device
- **Concept:** the Greek letter π (pi) in a rounded square with
  a small book shape behind it, suggesting "education + compute."
  Simple, instantly readable.
- **Colour:** sage green book + slate π
- **Use:** any education-related chapter (especially Ch 11),
  biPi marketing pages, the schoolroom scenes in concept art
- **Grok prompt:** "minimalist logo icon, a lowercase Greek
  letter pi centred over a small open book shape in the
  background, sage green book with slate pi character, flat
  vector, 256x256 rounded square, no additional text"

### `biAgent` — the bounded autonomy framework
- **Concept:** a compass rose simplified to four arms, with a
  small tanh curve replacing the needle. The compass points in
  all four cardinal directions but the needle is bounded — it
  can never peg.
- **Colour:** cool blue compass + warm earth needle
- **Use:** agent-related chapters, the biBot instances

### `biBot` — individual agent instance
- **Concept:** a smaller variant of the biAgent compass — same
  structure but with a filled centre dot, suggesting "one
  specific instance." Used as a sub-mark under biAgent.
- **Colour:** same as biAgent
- **Use:** wherever biBot is mentioned as a specific instance

### `biDrift` — finance & business drift detection
- **Concept:** a horizontal line representing "baseline truth"
  with a wavering line above it that diverges slightly, and a
  small vertical arrow pointing at the divergence — the drift
  is the subject.
- **Colour:** slate baseline + warm earth drift line
- **Use:** Ch 12 Market Drift Engine, financial sections

### `biWitness` — tamper-evident testimony
- **Concept:** a stylised wax seal with a fingerprint pattern
  inside it. The seal is closed (sealed, not broken). A small
  hash fragment appears below the seal.
- **Colour:** warm earth seal + slate hash text
- **Use:** Ch 13 Witness Problem
- **Grok prompt:** "minimalist logo icon, a circular wax seal
  with a fingerprint pattern visible inside the seal surface,
  warm earth colour for the seal, a small row of hash
  characters below the seal in slate, flat vector, 256x256
  rounded square"

### `biCoin` — universal settlement token
- **Concept:** a coin shape (circle) with the bi-prefix
  typography inside and a small bidirectional arrow (↔)
  cutting through the centre horizontally, representing
  "any-to-any conversion." The coin is NOT gold (that is
  Bitcoin's colour). The coin is cool blue with a slate
  arrow — bounded, not precious.
- **Colour:** cool blue coin + slate arrow
- **Use:** biCoin product pages, the financial stack chapter,
  any reference to bounded settlement or currency conversion
- **Grok prompt:** "minimalist logo icon, a circular coin
  shape with the letters 'bi' centred inside in a clean
  sans-serif, a small horizontal bidirectional arrow cutting
  through the centre of the coin, cool blue coin with slate
  arrow, flat vector, 256x256 rounded square, NOT gold colour,
  no text outside the coin"

### `biPay` — chain-linked contactless payments
- **Concept:** the standard contactless-payment symbol (four
  curved lines radiating from a point) with a small chain link
  icon threaded through the radiating lines, suggesting "every
  tap is linked to the previous tap." The chain link is the
  distinguishing element — without it, the symbol is a generic
  contactless icon; with it, the symbol says "chained."
- **Colour:** cool blue contactless lines + warm earth chain link
- **Use:** Chapter 4 (biPay section), future payment product
  pages, any reference to bounded contactless payments
- **Grok prompt:** "minimalist logo icon, the standard
  contactless payment symbol (four curved lines radiating from
  a small circle at bottom-left), with a small chain link shape
  threaded through the middle of the radiating lines, cool blue
  lines with a warm earth chain link accent, flat vector, 256x256
  rounded square, no text"

### `biTot` — TotTech smart strollers (existing brand)
- **Concept:** USE THE EXISTING BRAND. "TotTech" wordmark with
  a baby face integrated into the letter "o" of "Tot", per the
  specifications in the ChatGPT S24 archive (Master Launch
  Document v35). Black and gold only — this is the one product
  that deviates from the wider BI palette because the brand
  predates the bi-prefix rollout.
- **Colour:** black + gold
- **Use:** biTot chapter, TotTech product pages, crowdfunding
- **Note:** defer to existing designs from the archive rather
  than regenerating. If the archive designs are lost, the
  backup prompt is: "luxury baby product wordmark 'TotTech' in
  elegant black and gold sans-serif, with a stylised simplified
  baby face integrated into the letter o of Tot, premium
  automotive branding aesthetic, vector logo on white"

### `btorch` — PyTorch mod
- **Concept:** a torch flame — but the flame is bounded by a
  soft rounded cap above it, like a bounded flame that cannot
  rise beyond its ceiling. The flame shape is clear; the cap
  is the novel part.
- **Colour:** warm earth flame + slate cap
- **Use:** btorch docs, the scientific computing chapters,
  any GitHub README for the package
- **Grok prompt:** "minimalist logo icon, a torch flame bounded
  by a soft rounded arc ceiling above it, the flame clearly
  touches the ceiling but cannot rise past it, warm earth
  flame with slate ceiling, flat vector, 256x256 rounded
  square, no text"

### `biAutonomy` — the autonomy capability
- **Concept:** a stylised wheel with four spokes (the biAgent
  compass without the container), suggesting "motion with
  direction." Smaller and simpler than biAgent because this is
  a capability, not a product.
- **Colour:** cool blue
- **Use:** robotics / autonomy references, chapter cross-refs

---

## Organisation / domain marks (3)

### `badapi.org` — the open-source / AI safety arm
- **Concept:** an ironic warning triangle (yellow-and-black,
  the universal "caution" shape) containing an open book icon
  instead of an exclamation mark. The irony is the point: the
  name is "bad API" but the content is books, science, and safety.
- **Colour:** muted amber + black (the warning-triangle
  convention, toned down from industrial yellow to avoid
  looking like a construction-site sign)
- **Use:** the badapi.org site, the open-source repo headers,
  any Book 2 mention of the open-source arm
- **Grok prompt:** "minimalist logo icon, a rounded warning
  triangle in muted amber with a small open book symbol
  inside instead of an exclamation mark, black outline, flat
  vector, 256x256 rounded square, no text"

### `nullapi.ai` — the corporate / commercial arm
- **Concept:** the null symbol ∅ (empty set) rendered in a
  strong serif or bold sans, sitting inside a minimal circle.
  Clean and professional — this is the face funders see.
- **Colour:** slate + cool blue
- **Use:** nullapi.ai site, corporate materials, funder decks
- **Grok prompt:** "minimalist logo icon, a bold null symbol
  (empty set, circle with diagonal stroke) centred inside a
  thin outer circle, slate colour on cool blue background,
  flat vector, 256x256 rounded square, professional corporate
  aesthetic, no text"

### `tottechbaby.com` — the consumer storefront
- Uses the existing biTot / TotTech brand (see product section
  above). No separate mark needed.

---

## Book series mark

### The 15/16 Series
- **Concept:** the fraction `15/16` typeset with strong design
  treatment — the "15" slightly larger than "16", the fraction
  bar as a bold horizontal stroke. The 1/16 "gap" is visualised
  as a small empty rectangle on the right side of the bar,
  suggesting "the 1/16 is the observer, always present."
- **Colour:** slate + warm earth
- **Use:** spine of every book in the series, series branding
  on marketing, inside front cover of each book
- **Grok prompt:** "minimalist book series logo, the fraction
  15 over 16 typeset in a strong geometric sans-serif, the
  numerator 15 slightly larger than the denominator 16, a bold
  horizontal fraction bar, a small empty rectangle attached to
  the right side of the fraction bar suggesting an observer
  gap, slate and warm earth palette, flat vector on a white
  square canvas, no additional text, 256x256"

---

## Delivery checklist (what you need from Grok)

For each mark, generate and save:

1. **SVG source** — vector, hand-tweaked in Inkscape or Illustrator
   after Grok generation
2. **PNG 256×256** — the standard reference size
3. **PNG 64×64** — inline book body tagging
4. **PNG 32×32** — favicon, toolbar, inline text icon
5. **PNG 16×16** — browser favicon fallback
6. **Monochrome variant** — black-on-white, for paperback print

Total marks: **27** (3 foundation + 3 data + 3 OS + 2 physical +
3 network + 8 products + 3 orgs + 1 book series + 1 subsumed by
existing biTot brand).

File layout in the repo:

```
books/book2/figures/logos/
├── bmax/
│   ├── bmax.svg
│   ├── bmax_256.png
│   ├── bmax_64.png
│   ├── bmax_32.png
│   ├── bmax_16.png
│   └── bmax_mono.svg
├── BI/
│   (same structure)
├── BGI/
├── BSI/
├── biFS/
├── biChain/
├── biGate/
├── biOS/
├── biFleet/
├── biWall/
├── biMesh/
├── biRAID/
├── biProtocol/
├── biNet/
├── biWeb/
├── biPi/
├── biAgent/
├── biBot/
├── biDrift/
├── biWitness/
├── biTot/      (from existing TotTech brand)
├── btorch/
├── biAutonomy/
├── badapi/
├── nullapi/
└── 15-16-series/
```

---

## Generation order (priority tiers)

**Tier 1 — ship Book 2 with these (11 marks):**

1. `BI` — the book is about BI, this is the master brand mark
2. `BGI` — Ch 19 hero
3. `BSI` — Ch 20 hero
4. `bmax` — Ch 1 hero, appears every chapter
5. `biGate` — Ch 3, 9, safety chapters
6. `biPi` — Ch 11 + many product mentions
7. `biFleet` — Ch 14 hero
8. `biWitness` — Ch 13
9. `biTot` — existing brand, just needs inclusion
10. `15/16 Series` — book spine + series branding
11. `nullapi.ai` — corporate landing

**Tier 2 — strong to have (8 marks):**

12. `biFS`, 13. `biOS`, 14. `biMesh`, 15. `biRAID`, 16. `biNet`,
17. `biWeb`, 18. `biProtocol`, 19. `badapi.org`

**Tier 3 — nice to have (8 marks):**

20. `biChain`, 21. `biWall`, 22. `biAgent`, 23. `biBot`,
24. `biDrift`, 25. `btorch`, 26. `biAutonomy`, 27. (reserved)

---

## Usage rules inside Book 2

1. **First mention of a product** in a chapter uses the full
   lockup (icon + wordmark) inline: `[biPi] BiPi — the $75
   education device ...`
2. **Subsequent mentions** in the same chapter use the wordmark
   only, matching the body font (no icon).
3. **Chapter openers** for chapters dedicated to a single
   product use the full lockup at ~1 inch size at the top of
   the first page.
4. **Section headers** that introduce a new product or layer
   can use the icon-only variant at ~0.4 inch size next to
   the header text.
5. **Never inside a paragraph** — icons belong at headers or
   first-mentions, not mid-sentence, to avoid reading rhythm
   disruption.

---

## Production workflow

1. Generate each mark with Grok using the prompt starters above
2. Refine in Inkscape (preferred) or Illustrator — align
   geometry, snap to pixel grid at 256×256, clean up paths
3. Export SVG + PNG variants per the delivery checklist
4. Save under `books/book2/figures/logos/<name>/`
5. Commit the SVGs and PNGs (small enough not to need LFS)
6. Reference from Book 2 chapter files using relative paths

---

*Filed April 11 2026 at Stu's request, drafted with Claude in a
single orchestrator pass. The list is comprehensive for the
current bi-namespace. New products added to the namespace will
need their own logos added to this file and generated in the
same family style.*

*License: MIT.*
