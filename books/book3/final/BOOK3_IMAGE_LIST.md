# Book 3 Image List — Little Red Dots

> **Purpose:** planning document for every image (concept art,
> diagram, render, plot) Book 3 needs for the typeset edition.
> Computed figures (matplotlib/gap-script outputs) are noted
> where they exist; concept images are described for SuperGrok
> rendering. Each entry has a description, purpose, and
> SuperGrok prompt starter.
>
> **Author:** Stu Art + Claude, drafted May 3 2026
> **Format target:** 6×9" paperback + Kindle. All images
> SVG/PNG at 300 DPI minimum for print.
> **Rendering tool:** SuperGrok Imagine (xAI image generation)
> for concept art; matplotlib/gap scripts for computed figures.

---

## Style guide (Book 3 specific)

- **Voice:** scientific publication meets cosmic photography.
  Clean, precise, awe-appropriate. The universe is the
  subject; the geometry is the caption.
- **Palette:** deep space blacks + warm reds (the LRDs) +
  cool blues (CMB / holographic boundary) + gold accents
  (Fe/Ni binding peak). White backgrounds for diagrams.
- **Typography in images:** minimal. Axis labels only where
  essential. No captions baked in — the book body carries
  the caption at readable size.
- **Equations in images:** avoid. Equations belong in the
  text. If a figure must show an equation, it is the ONE
  equation the figure is about (e.g. tanh²+sech²=1 on the
  bounded oscillator figure), large and centred.
- **The figure rule from Book 1:** no text inside the image
  that duplicates the caption. The image uses its full space
  for visual information.
- **Absolutely NOT:** generic "space background with random
  galaxies," AI-slop nebulae, glowing brain imagery,
  circuit-board patterns, "creation of Adam" hands. Every
  physics book uses those. None belong here.

---

## Preface

**No figures.** The preface is prose. The first visual impact
is Chapter 1.

---

## Chapter 1 — The Axiom

**Figure 1.1 — The d² = 2^d uniqueness plot**
- Subject: a simple plot of y = d² (parabola) and y = 2^d
  (exponential) for d = 1 to 8, with the single intersection
  at d = 4 highlighted. The near-miss at d = 3 (9 vs 8,
  one unit of excess = colour confinement) should be visually
  annotated.
- Style: clean mathematical plot, white background, two
  curves in contrasting colours (blue parabola, red
  exponential), intersection marked with a gold dot.
- Computed: yes — can be generated from `gap184` output.
- Purpose: the reader sees immediately that d = 4 is unique.

**Figure 1.2 — The dimensional ladder**
- Subject: a vertical ladder diagram showing the four rungs:
  d=2 (boundary), d=4 (spacetime), d=7 (observer), d=11
  (authority), summing to 24 = |S₄|. Each rung labelled
  with its null-vertex fraction (1/4, 1/16, 1/128, 1/2048).
- Style: clean schematic, vertical orientation, rungs evenly
  spaced, colour-coded (blue/green/amber/red from bottom to
  top).
- Computed: no — concept render.
- SuperGrok prompt: "clean vertical ladder diagram, four
  rungs labelled d=2, d=4, d=7, d=11, each with a fraction
  (1/4, 1/16, 1/128, 1/2048), total 24 at the top,
  scientific publication style, white background, minimal"

**Figure 1.3 — The nine canonical numbers**
- Subject: a circular arrangement of the nine numbers
  {1, 3, 5, 9, 11, 13, 16, 40, 137} with lines connecting
  numbers that appear together in key formulas (e.g. 3/13 =
  sin²θ_W, 11/16 = Ω_Λ, 137+1/28 = 1/α).
- Style: network diagram, clean nodes, thin connecting lines,
  formula annotations along edges.
- Computed: no — concept render.
- SuperGrok prompt: "minimal network diagram, nine numbered
  nodes arranged in a circle {1,3,5,9,11,13,16,40,137},
  thin lines connecting related pairs, small equation labels
  on edges, white background, scientific publication"

---

## Chapter 2 — The Bounded Oscillator

**Figure 2.1 — tanh²(σ) + sech²(σ) = 1**
- Subject: the identity plotted as a stacked area chart.
  X-axis: σ from 0 to 4. Lower area (red/warm): tanh²(σ)
  (the saturated part). Upper area (blue/cool): sech²(σ)
  (the gradient part). Together they fill to exactly 1 at
  every σ. The emergence threshold σ* = ln(3) ≈ 1.099
  marked with a vertical dashed line.
- Style: clean area plot, two complementary colours, the
  identity visually obvious as the two areas filling the
  unit square.
- Computed: yes — trivial matplotlib.
- Purpose: THE figure of the book. The reader sees
  saturation + gradient = whole, everywhere.

**Figure 2.2 — The Lagrangian derivation chain**
- Subject: a flowchart showing the seven-theorem chain from
  gap88: Axiom 1 (bounded) + Axiom 2 (associative) + Axiom 3
  (smooth) → Theorem 1 (tanh unique) → Theorems 2-7 →
  Lagrangian L.
- Style: horizontal flowchart, boxes and arrows, clean.
- Computed: no — concept render or clean diagram.
- SuperGrok prompt: "horizontal flowchart, three input boxes
  labelled Boundedness / Associativity / Smoothness merging
  into one box 'tanh unique', then branching to six more
  boxes ending in 'Lagrangian L', clean scientific style"

---

## Chapter 3 — The Gauge Structure

**Figure 3.1 — The [1, 3, 9] Schubert cell structure**
- Subject: the 13 points of PG(2, F₃) arranged as three
  nested groups: 1 point (Cell₀, U(1)), 3 points (Cell₁,
  SU(2)), 9 points (Cell₂, SU(3)). Colour-coded by cell.
  Total: 1 + 3 + 9 = 13 = |PG(2, F₃)|.
- Style: geometric diagram with dots, colour-coded groups,
  clean labels.
- Computed: no — concept render. ASCII version exists in
  Appendix C and Ch03.
- SuperGrok prompt: "geometric diagram, 13 dots arranged in
  three groups: 1 red dot at top, 3 blue dots in a line
  below, 9 green dots in a grid at bottom, labelled U(1)
  SU(2) SU(3), total 13, clean white background, scientific"

**Figure 3.2 — The incidence structure of PG(2, F₃)**
- Subject: the full 13-point, 13-line projective plane with
  all incidence lines drawn. Each line passes through exactly
  4 points; each point lies on exactly 4 lines.
- Style: geometric diagram, dots and lines, clean.
- Computed: no — concept render (this is a classical diagram
  from finite geometry).
- Purpose: the reader sees the structure from which the
  Standard Model gauge group emerges.

---

## Chapter 4 — Masses and Mixing

**Figure 4.1 — The fermion mass staircase**
- Subject: a log-scale bar chart of all 9 SM fermion masses
  (electron through top quark), with BRT predictions overlaid
  as markers. Each mass ratio annotated with its canonical-
  number expression (e.g. m_t/m_b = 40 = |PG(3,F₃)|).
- Style: log-scale horizontal bars, BRT markers as gold dots.
- Computed: yes — from gap72 / gap59 outputs.

**Figure 4.2 — PMNS mixing angles**
- Subject: a comparison bar chart showing BRT predictions vs
  NuFIT 6.1 values for sin²θ₁₂, sin²θ₂₃, sin²θ₁₃, with
  error bars from NuFIT. The sub-percent agreement visible.
- Computed: yes — from gap92 / gap121-122 outputs.

---

## Chapter 5 — The Person With The Ruler

**Figure 5.1 — ΔT(z) — the temporal projection function**
- Subject: a plot of ΔT(z) from z = 0 to z = 15. The curve
  starts at ΔT = 0 at z = 0 (local NOW), rises monotonically,
  and asymptotes at 143/2048 ≈ 6.98% (the compound NV
  exclusion). The z ≈ 0.3 "becomes measurable" point and the
  z ≈ 1 "bulk of asymptote reached" point are marked.
- Style: clean curve on white, the asymptote as a horizontal
  dashed line labelled "143/2048 ≈ 6.98%".
- Computed: yes — from gap_temporal_drift_equation output.
- Purpose: THE centrepiece figure of this chapter.

**Figure 5.2 — Newton's two birthdays**
- Subject: a simple timeline showing Newton's birth date in
  Julian (Dec 25, 1642) and Gregorian (Jan 4, 1643) with the
  11-day gap visually marked. Below: a parallel showing
  H₀(local) = 73.6 vs H₀(CMB) = 67.4 with the 9.3% gap.
- Style: timeline diagram, two rows, parallel visual.
- Computed: no — concept render.
- Purpose: the calendar-reform analogy for the Hubble tension.

---

## Chapter 6 — Pure Energy

**Figure 6.1 — The pre-emergence phase diagram**
- Subject: a diagram showing the bounded oscillator before
  and after σ* = ln(3). Left side: only EM exists (no
  fermions, no mass, no gravity). Right side: matter emerges,
  gravity switches on, the bounded Friedmann equation
  governs expansion. The emergence threshold at σ* = ln(3)
  as a vertical boundary.
- Style: two-panel diagram, left in pure blue (EM only),
  right in warm colours (matter + gravity).
- Computed: no — concept render.
- SuperGrok prompt: "two-panel physics diagram, left panel
  labelled 'Pure EM' in cool blue with wave patterns, right
  panel labelled 'Matter + Gravity' in warm red-gold with
  particle symbols, vertical boundary between them labelled
  'σ* = ln(3) = emergence', scientific publication style"

---

## Chapter 7 — Cosmology Without Dark Energy

**Figure 7.1 — The bounded Friedmann equation**
- Subject: H²(ρ) for standard Friedmann (unbounded,
  diverging at ρ → ∞) vs bounded Friedmann
  H² = (8πG/3) ρ sech²(σ) (finite bounce at ρ_c = 0.41 ρ_Pl).
  Two curves on the same axes; the standard one diverges
  upward; the bounded one peaks and comes back.
- Computed: yes — from gap29 output.

**Figure 7.2 — The cosmological parameter pie chart**
- Subject: the standard Planck pie (Ω_Λ, Ω_DM, Ω_b) next
  to the BRT pie (Ω_Λ = 11/16, Ω_DM = 135/512, Ω_b = 25/512).
  Same data, same colours, the agreement visible.
- Computed: yes — trivial matplotlib.

---

## Chapter 8 — The QM→GR Bridge

**Figure 8.1 — Gravity from Poincaré curvature**
- Subject: the Poincaré disk model of the bounded
  composition law on (-1, 1), with geodesics curving toward
  the boundary. The curvature of the geodesics IS gravity.
  At the centre (σ = 0): flat, no curvature. Toward the
  boundary (σ → ∞): extreme curvature.
- Style: Poincaré disk with geodesic lines, colour gradient
  from centre (flat/light) to edge (curved/dark).
- Computed: no — concept render.
- SuperGrok prompt: "Poincaré disk model, geodesic lines
  curving toward the boundary, colour gradient from white
  centre (flat spacetime) to dark blue edge (extreme
  curvature), labels 'σ=0 flat' at centre and 'σ→∞
  curvature' at edge, scientific publication style"

**Figure 8.2 — PG(2,F₃) EPRL incidence diagram**
- Subject: the 13 points and 13 lines of PG(2,F₃) with
  Schubert cells colour-coded: 1 point (Cell₀, red), 3
  points (Cell₁, blue), 9 points (Cell₂, green). The EPRL
  vertex amplitude lives on the 169 = 13×13 incidence
  structure. Highlight one vertex with its four incident
  lines to show the q+1=4 incidence property.
- Style: geometric diagram, dots and lines, colour-coded
  cells, one vertex highlighted in gold.
- Computed: no — concept render.
- SuperGrok prompt: "geometric incidence diagram, 13 points
  and 13 lines of projective plane PG(2,F3), three colour
  groups: 1 red point, 3 blue points, 9 green points, all
  lines drawn showing 4 points per line, one vertex
  highlighted in gold with its 4 lines emphasised, clean
  white background, scientific publication"

**Figure 8.3 — EPRL compression: infinite vs finite**
- Subject: a before/after split diagram. Left: a dense mesh
  of integration points representing continuous SL(2,C)
  (thousands of dots, overwhelming, labelled "~75,000
  states, ~10 s, ~4 GB"). Right: the clean 13×13 PG(2,F₃)
  incidence structure (169 dots, orderly, labelled "169
  incidences, 0.116 ms, 14.7 KB"). Same vertex norm
  101/24 = 7.6 ppm both sides.
- Style: two-panel comparison, left dense/chaotic, right
  clean/ordered. Same result at the bottom of both panels.
- Computed: no — concept render.
- SuperGrok prompt: "two panel comparison diagram, left
  panel: dense cloud of thousands of random dots labelled
  'SL(2,C) brute force: 10s, 4GB', right panel: orderly
  grid of 169 dots in a 13x13 structure labelled 'PG(2,F3):
  0.116ms, 14.7KB', both panels showing '101/24 = 7.6 ppm'
  at bottom, scientific publication style"

---

## Chapter 9 — The Little Red Dots

**Figure 9.1 — JWST LRD composite image**
- Subject: a representative JWST NIRCam image showing LRDs
  as compact red point sources against the deep-field
  background. Annotate 2-3 LRDs with arrows and redshift
  labels (e.g. "z = 9.288, CAPERS-LRD-z9").
- Style: actual JWST public-domain imagery if available;
  otherwise a faithful artist's impression.
- Source: NASA/ESA/CSA JWST public data (check STScI archive
  for Creative Commons LRD images from JADES / CEERS /
  CAPERS surveys).
- Purpose: the reader sees what the dots actually look like.

**Figure 9.2 — The bimodal SED**
- Subject: a schematic spectral energy distribution showing
  the characteristic LRD shape: blue in rest-frame UV, red
  in rest-frame optical, with the Balmer break marked.
- Computed: yes — schematic from gap_little_red_dots output
  or hand-drawn.

**Figure 9.3 — The eleven-match table (visual version)**
- Subject: the table from §9.3 turned into a visual
  checklist: 11 observational features on the left, 11 BRT
  structural signatures on the right, all connected by
  checkmark lines.
- Style: two-column comparison with connecting lines, clean.
- Computed: no — concept render.

**Figure 9.4 — LRD population timeline**
- Subject: a plot of LRD number density vs cosmic time
  (or redshift), showing the peak at ~600 Myr (z ≈ 7-9)
  and decline by ~1.5 Gyr (z ≈ 4), with the BRT prediction
  (bounce era + emergence surface) overlaid.
- Computed: yes — from gap_little_red_dots or schematic.

---

## Chapter 10 — Iron, Nickel, and Life

**Figure 10.1 — The binding energy curve**
- Subject: the classic nuclear binding energy per nucleon
  curve (B/A vs Z), with Fe-56 at the peak (Z = 26 =
  2|PG(2, F₃)|) and Ni-62 nearby (Z = 28 = C(8, 2)).
  The BRT structural identifications annotated.
- Computed: yes — from gap135 / AME data.

**Figure 10.2 — The 53% resonance**
- Subject: a dot plot showing the nine independent
  measurements that cluster at 53% ± 0.67%. X-axis: the
  nine measurement domains. Y-axis: the measured value.
  The 53% band highlighted. P ≈ 10⁻¹⁴ annotation.
- Computed: yes — from gap113 output.

**Figure 10.3 — The [NiFe]-hydrogenase active site**
- Subject: a molecular structure diagram of the
  [NiFe]-hydrogenase active site showing the 4/6 = 2/3
  bridge factor geometry. The Ni and Fe atoms at the
  centre, the cysteine ligands, the diatomic ligands.
- Style: molecular diagram (ball-and-stick or ribbon).
- Source: PDB structure or schematic based on published
  crystallography.
- SuperGrok prompt: "molecular biology diagram of
  NiFe-hydrogenase active site, ball and stick model,
  nickel and iron atoms highlighted in gold, cysteine
  ligands visible, clean scientific illustration style"

---

## Chapter 11 — Experiments

**Figure 11.1 — The twelve predictions timeline**
- Subject: a Gantt-style timeline chart from 2026 to 2035
  showing the twelve predictions from Appendix D, each as
  a horizontal bar spanning its expected measurement window
  (NuFIT 7 = 2026-2027, LiteBIRD = late 2020s, CMB-S4 =
  mid-2030s, etc.). Already-confirmed predictions in solid
  green; pending in amber.
- Computed: no — concept render or clean diagram.

---

## Chapter 12 — The Holographic Boundary

**Figure 12.1 — The d=2 holographic screen**
- Subject: a cross-section showing the d=4 spacetime bulk
  enclosed by the d=2 holographic boundary. The boundary is
  the EM-wavefront surface; the bulk emerges at σ* = ln(3).
  Pre-emergence (2D EM wavefronts on boundary) vs
  post-emergence (3D projected bulk).
- Style: cross-section diagram, two regions colour-coded.
- SuperGrok prompt: "physics cross-section diagram, a thin
  glowing 2D surface (holographic boundary) enclosing a 3D
  volume (spacetime bulk), the surface labelled 'd=2 EM
  boundary', the volume labelled 'd=4 spacetime', clean
  scientific publication style, dark background"

**Figure 12.2 — Bekenstein factor 1/4 = NV(2)**
- Subject: a simple diagram showing S_BH = A / (4 l_Pl²)
  with the 1/4 identified as NV(2) = 1/2² from the carrier-
  dimension null vertex. The identification as a visual
  equation.
- Style: equation diagram with annotation arrows.
- Computed: no — simple visual.

---

## Chapter 13 — Hawking Radiation

**Figure 13.1 — P ∝ sech²(σ_H): bounded vs unbounded evaporation**
- Subject: two curves on the same axes. X-axis: black hole
  mass (decreasing, left to right = evaporation). Y-axis:
  radiation power. Standard Hawking: P ∝ 1/M² (diverging as
  M → 0, the runaway). Bounded BRT: P ∝ sech²(σ_H) (rising
  to a finite maximum at sech²(0) = 1, then the BH is no
  longer saturated enough to radiate). The "no Planck-scale
  explosion" contrast.
- Computed: yes — from gap201 output or schematic.

**Figure 13.2 — The regular interior**
- Subject: the Schwarzschild metric g_tt vs radius for
  standard GR (crosses zero at horizon, goes to -∞ at
  singularity) vs BRT (g_tt = 1 - tanh(σ) > 0 everywhere,
  no singularity). Two curves, same axes.
- Computed: yes — from gap201 output.

---

## Chapter 14 — The Observer

**Figure 14.1 — The d=7 observer projection**
- Subject: a diagram showing the d=7 observer (who can see
  d=4 spacetime + the q=3 additional measurement dimensions)
  projecting a measurement result into d=4. The observer
  "sees" both the d=4 physics and the d=2 holographic
  boundary, but reports results in the d=4 frame.
- Style: dimensional projection diagram, nested layers.
- SuperGrok prompt: "nested dimensional diagram, outer layer
  labelled d=7 (observer), middle layer labelled d=4
  (spacetime), inner layer labelled d=2 (boundary),
  projection arrows from d=7 into d=4, clean scientific,
  white background"

---

## Chapter 15 — From EM to Me

**Figure 15.1 — BRT cosmological timeline (t=0 to observer)**
- Subject: a horizontal timeline showing σ-coordinate evolution
  from σ=0 (the bounce, t=0) at far left to σ ≈ saturation-
  plateau (today, the d=7 observer) at far right. Eight key
  events marked along the timeline: (1) Bounce (ρ_c =
  0.41 ρ_Pl), (2) Pre-emergence pure-EM phase on the d=2
  holographic boundary, (3) σ* = ln(3) emergence event with
  four simultaneous births (fermions, mass, gravity, photon-
  baryon fluid), (4) EM barrier separating matter from
  antimatter, (5) Bounce nucleosynthesis to Fe-26 + Ni-28
  binding peak, (6) Recombination at z=1090 freezing the
  sound horizon at r_s ≈ 147 Mpc, (7) Cold Spot direction
  (Eridanus supervoid) — the thinnest line of sight to σ=0,
  (8) Today — the d=7 observer at the saturation plateau.
  Above the timeline, the bounded oscillator curve (tanh² +
  sech² complementary arcs) drawn as a smooth tanh², with σ*
  marked as a vertical dashed line. Below the timeline, a
  parallel ΛCDM timeline in muted greys (singularity →
  inflation cone → radiation era → matter era → dark energy
  era → today) for direct juxtaposition.
- Style: clean scientific infographic. Deep space blacks
  matching the **book cover** (which is a deep-space accretion-
  disk-like spiral with red dots scattered through it); warm
  reds for the EM-dominated and saturation phases (visually
  echoes the cover's red dots); cool blues for the post-
  emergence cosmic-web era; gold accents for the Fe binding-
  peak event; soft yellow for the "observer today" point.
  Minimal text on figure (event labels only); detailed
  captions live in the book body. **Figure 15.1 is the clean
  infographic timeline; the cover is the impressionistic
  single-frame poster** — together they bookend the chapter
  (the cover poses "EM?"; this figure walks the answer).
- Computed: No (concept render). Mathematical layout is
  computed from gap29_bounded_friedmann (bounce density),
  gap_explosion_birth (α=1.012 sech² profile), gap95
  (σ* = ln(3) emergence), gap227 (CMB at z=1090), gap239b
  (Cold Spot direction), but rendering is artistic.
- SuperGrok prompt: "Cosmological timeline diagram, deep
  space palette (rich blacks, warm ambers, cool blues, gold
  accents). Horizontal layout: from far left BOUNCE
  (ρ_c = 0.41 ρ_Pl) → PURE EM PHASE (2D wavefronts on
  holographic boundary) → EMERGENCE σ* = ln(3) (fermions +
  mass + gravity + photon-baryon fluid simultaneously) →
  EM BARRIER (matter and antimatter sectors separate) →
  BOUNCE NUCLEOSYNTHESIS (Fe-26 + Ni-28 binding-peak
  endpoint) → RECOMBINATION z=1090 (sound horizon 147 Mpc
  frozen) → COLD SPOT (Eridanus first-ignition fossil) →
  TODAY (d=7 observer at saturation plateau). Above the
  timeline, the bounded oscillator curve (smooth tanh² +
  sech² complementary arcs) drawn in luminous gold, with
  σ* = ln(3) marked as a vertical dashed line and the
  saturation plateau at the right edge. Below the timeline,
  a parallel ΛCDM timeline in muted greys (singularity →
  inflation cone → radiation era → matter era → dark energy
  era → today) for juxtaposition. Style: clean scientific
  infographic, not sci-fi; legible at small print size; no
  equations on the figure (only event labels); thin diagram
  lines, large clean type. 16:9 aspect ratio. Subject of the
  figure is the timeline itself, not a dramatic scene."

---

## Conclusion

**Figure C.1 — The finite child-universe tree**
- Subject: a tree diagram showing the parent universe
  containing our universe (U₀), which contains daughter
  universes (U₁, U₂) inside its most massive black holes.
  Each node has the same d=4 / q=3 / PG(2, F₃) structure.
  Finite at every node, structurally self-similar.
- Style: tree diagram, nested boxes or circles.
- Note: ASCII version already exists in §8.7 of the
  conclusion; this is the rendered version.

---

## Appendix C — The Schubert Cell Decomposition

**Figure C.1 — The Schubert filtration (full visual)**
- Subject: the 13 points of PG(2, F₃) shown as nested
  projective subspaces. Cell₀ (1 point) as a single dot.
  Cell₁ (3 points) as a line through it. Cell₂ (9 points)
  as the affine plane that closes to 13 total. Gauge-group
  assignments colour-coded.
- Note: placeholder already exists in appendix_c_schubert.md
  (lines 63-70). This is the rendered version.
- SuperGrok prompt: "mathematical diagram, projective plane
  PG(2,F3), 13 points in three colour-coded groups: 1 red
  point (U(1)), 3 blue points on a line (SU(2)), 9 green
  points filling the plane (SU(3)), connecting lines showing
  4 points per line, clean geometric style, white background"

---

## Summary — total figure count

| Location | Computed | Concept render | Total |
|---|---|---|---|
| Ch01 | 1 | 2 | 3 |
| Ch02 | 1 | 1 | 2 |
| Ch03 | 0 | 2 | 2 |
| Ch04 | 2 | 0 | 2 |
| Ch05 | 1 | 1 | 2 |
| Ch06 | 0 | 1 | 1 |
| Ch07 | 2 | 0 | 2 |
| Ch08 | 0 | 3 | 3 |
| Ch09 | 2 | 2 | 4 |
| Ch10 | 2 | 1 | 3 |
| Ch11 | 0 | 1 | 1 |
| Ch12 | 0 | 2 | 2 |
| Ch13 | 2 | 0 | 2 |
| Ch14 | 0 | 1 | 1 |
| Ch15 | 0 | 1 | 1 |
| Conclusion | 0 | 1 | 1 |
| Appendix C | 0 | 1 | 1 |
| **Total** | **13** | **20** | **33** |

13 computed figures (gap scripts / matplotlib).
20 concept renders (SuperGrok Imagine).
33 total figures for the typeset edition.

---

## Rendering priority

### Tier 1 — render first (the figures the reader remembers)

1. **Fig 15.1** — BRT cosmological timeline (t=0 to observer) —
   the chapter that answers the cover's "EM?" question; cite-able
   single-frame summary of the entire genesis walk
2. **Fig 2.1** — tanh²+sech²=1 stacked area (THE identity)
3. **Fig 5.1** — ΔT(z) temporal projection curve
4. **Fig 9.1** — JWST LRD composite (the "hero" image)
5. **Fig 1.2** — dimensional ladder
6. **Fig 13.1** — bounded vs unbounded Hawking evaporation

### Tier 2 — render second (the structural diagrams)

6. **Fig 1.1** — d²=2^d uniqueness plot
7. **Fig 3.1** — [1, 3, 9] Schubert cells
8. **Fig 7.1** — bounded vs unbounded Friedmann
9. **Fig 10.1** — binding energy curve with Fe/Ni
10. **Fig C.1** — full PG(2, F₃) Schubert filtration

### Tier 3 — render last (supporting figures)

11-30: remaining figures in chapter order.

---

*33 figures. 13 computed. 20 rendered. One geometry visualised.*
*The figure rule: no caption text inside the image. The image
uses its full space for visual information.*
