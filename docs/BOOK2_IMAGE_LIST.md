# Book 2 Image List — The Confidence Catastrophe

> **Purpose:** planning document for every image (concept art,
> photo, render, diagram) Book 2 needs. This is separate from the
> *computed figures* (matplotlib charts — those are already specced
> inline in each chapter of `docs/BOOK2_OUTLINE.md`). This doc is
> for what Stu will generate with Grok + Photoshop: product renders,
> scenes, abstract visualisations, cover art.
> **Author:** Stu Art, drafted with Claude April 11 2026
> **Format target:** 6×9" paperback + Kindle. All images SVG/PNG
> export at 300 DPI minimum for print, 150 DPI web.

---

## Style guide (apply to every image)

- **Voice:** calm, bounded, honest. No hype, no chrome, no glow.
  Think *scientific publication* meets *Japanese product catalogue*.
  The BRT repo looks like a workbench. The book looks like the
  workbench was photographed.
- **Palette:** cool blues + warm earth tones. Black + gold only for
  biTot / TotTech (per the brand). Avoid rainbow gradients, neon,
  AI-slop sparkles, generic "futuristic" purples.
- **Typography in images:** minimal. No captions baked in. No labels
  that duplicate the book's body caption. If a figure has labels,
  they are short and hand-placed, not matplotlib defaults.
- **Humans:** age-diverse, geography-diverse. No Silicon Valley
  hoodies. No data-centre racks with glowing server farms. If a
  person is shown, they are doing something real: reading, tending
  a plant, handing a child a knowledge card, pushing a stroller.
- **Absolutely NOT:** glowing brains, circuit-board humanoids,
  hands reaching toward each other in "creation of Adam" poses,
  binary code rain. Every AI book uses those. None of them belong.
- **The figure rule from Book 1:** no text inside the image that
  duplicates the caption. The caption is in the book body at
  readable size; the image uses its full space for visual info.

---

## Chapter 1 — The Activation

**Computed figure (already specified):** tanh vs softmax saturation
curves with sech² annotation.

**Concept image 1.1 — The Child-Proof Cap**
- Subject: a close photograph of a pharmaceutical child-proof cap
  sitting next to a folded paracetamol pamphlet the size of a bed
  sheet. The cap is small, visible, and works. The pamphlet is
  enormous, visible, and obviously unread.
- Style: product photography, shallow depth of field, natural light
- Purpose: the chapter's central metaphor — safety in the mechanism
  vs safety in the documentation
- Grok prompt starter: "macro product photo, orange child-proof
  pill cap on a wooden table, next to a giant folded drug safety
  leaflet so large it spills off the table, soft window light,
  shallow depth of field, scientific publication quality"

**Concept image 1.2 — bmax as a physical bound**
- Subject: an abstract visualisation of tanh as a soft ceiling.
  Imagine water filling a glass but approaching a surface that
  pushes back as it gets closer — the water never quite touches
  the rim.
- Style: clean 3D render, minimalist, light-coloured background
- Purpose: "the bound is not a limit bolted on — it is the shape
  of the container"

## Chapter 2 — The Hallucination

**Computed figure:** three-zone confidence diagram (CONFIRMED /
inference 15/16 / "I don't know").

**Concept image 2.1 — The Confident Wrong Answer**
- Subject: a close crop of a phone screen showing an AI assistant
  answering a confident but obviously false statement about a fact
  a reader can check (e.g. "The Eiffel Tower was built in 1987").
  Screen is mocked-up, not a real product screenshot.
- Style: realistic screen render with a slight reflection, held
  by a hand at an everyday angle (kitchen, cafe, train)
- Purpose: the reader recognises this moment immediately — they
  have seen it. Without naming any vendor.
- Grok prompt starter: "photo of a hand holding a generic smartphone
  in a cafe, the screen shows a plain text AI chat interface with
  a confident wrong answer visible, natural light, no logos, no
  recognisable app"

**Concept image 2.2 — The "I Don't Know" as a measurement**
- Subject: a scientific instrument (voltmeter, thermometer, dial
  gauge) pointing not at a number but at a gap between two numbers,
  with a clearly marked "unknown" zone between them.
- Style: technical illustration, engraving-like, scientific monograph
- Purpose: "I don't know" is a measurement of the boundary, not a
  refusal. Dial shows it as data.

## Chapter 3 — The Safety Filter

**Computed figure:** attacker-vs-policy confidence asymmetry bars.

**Concept image 3.1 — The Gate Inside vs the Filter Outside**
- Subject: cross-section of a medieval castle showing two defensive
  approaches side by side. Left half: the castle has a filter on
  the outer gate only — a portcullis that can be rammed. Right
  half: the castle has a gate at every door inside, every decision
  point has its own lock.
- Style: architectural cross-section illustration, clean line art,
  subtle colour wash
- Purpose: RLHF is the portcullis. biGate is the interior doors.
- Grok prompt starter: "architectural cross-section illustration,
  a medieval stone castle cut in half to show interior, left half
  shows only a portcullis at the main gate with empty interior
  doors, right half shows the same castle with a locked door at
  every interior threshold, monochrome line art with subtle warm
  wash"

## Chapter 4 — The Firewall (biWall / Mandela principle)

**Computed figure:** mirror defence flow diagram.

**Concept image 4.1 — The Mirror Wall**
- Subject: an abstract representation of a defensive wall that is
  made of polished mirror surfaces. An arrow (symbolising an attack
  probe) is shown being reflected back toward its source, with no
  damage to the wall itself.
- Style: minimalist 3D render, silver and cool grey, soft
  directional light
- Purpose: contain and reflect, never retaliate. The Mandela
  principle visualised.
- Grok prompt starter: "minimalist 3D render, a curved mirror wall
  reflecting an incoming arrow back toward where it came from, cool
  grey and silver palette, soft directional light, clean background,
  no text"

**Concept image 4.2 — Nelson Mandela as origin**
- Subject: optional — a small portrait or framed silhouette of
  Nelson Mandela, used once in the chapter to credit the principle
  the firewall is named after. If used, treat with respect. This
  is not a product logo, it is a historical acknowledgment.
- Style: respectful monochrome portrait, no product association

**Concept image 4.3 — The Empty Envelope (coffee shop MitM)**
- Subject: split panel. Left: a traditional TCP/IP packet as a
  sealed envelope with personal data visible through the paper —
  a login credential, a payment token, a session cookie — with
  an attacker's hand reaching toward it from below. Labelled
  "TCP/IP: personal data inside." Right: a biProtocol packet as
  a sealed envelope with a tamper-evident wax seal and a hash
  return address, but visibly empty — transparent, nothing inside
  except a small card reading "bounded claim, confidence 0.73,
  SHA256: a9f3..." The same attacker's hand reaching toward it,
  open and empty — nothing to take. Labelled "biProtocol: the
  data was never inside." Between the two panels a single line:
  "Same coffee shop. Same attacker. Different transport."
- Style: clean split-panel illustration, warm tones for the
  TCP/IP side (danger), cool blue for the biProtocol side
  (bounded), same attacker silhouette in both panels
- Purpose: the MitM attack from §4.1a made visual. The reader
  sees immediately that the difference is not better encryption
  but an empty packet. You cannot steal what was never sent.
- Grok prompt starter: "split panel illustration, left side
  shows a sealed paper envelope with visible contents inside
  (text reading LOGIN and PASSWORD visible through the paper),
  a shadowy hand reaching toward it from below, warm orange
  tint suggesting danger, right side shows the same style
  envelope but completely transparent and empty inside except
  for a tiny card with a hash number, a wax seal on the flap,
  the same shadowy hand reaching but open and empty, cool blue
  tint suggesting safety, between the two panels a thin line
  with text 'Same coffee shop. Same attacker. Different
  transport.' Clean illustration style, no photographs, no
  caption text inside the image"
- **Priority: Tier 1** — this image is the most accessible
  security concept in the book. Every reader has used public
  WiFi. This figure makes the argument in two seconds.

**Concept image 4.4 — The Forking Chain (biPay clone detection)**
- Subject: two horizontal chains drawn side by side. Top chain
  labelled "original card" with five linked hash blocks (H₁ →
  H₂ → H₃ → H₄ → H₅), solid and continuous. Bottom chain
  labelled "cloned card" with three blocks copied from the
  original (H₁ → H₂ → H₃), then a fork point where the clone
  diverges (H₃') while the original continues (H₄). The fork
  point is highlighted in red: "FORK DETECTED — clone exists."
  A small bank icon between the two chains: "bank sees both
  chains → flags both cards."
- Style: clean technical diagram, monochrome with red fork
  highlight, same visual family as the biChain diagrams in the
  repo documentation
- Purpose: shows that a cloned card shares history with the
  original up to the cloning moment, but the first transaction
  after cloning creates a visible fork the bank detects
  immediately. The visual makes the "histories cannot be cloned
  because the next chapter hasn't been written yet" argument
  concrete.
- Grok prompt starter: "technical diagram showing two horizontal
  blockchains side by side, top chain labelled 'original card'
  with five linked blocks H1 through H5 connected by arrows,
  bottom chain labelled 'cloned card' with three blocks H1
  through H3 matching the top chain then forking at H3 into a
  different block H3-prime while the top chain continues to H4,
  the fork point highlighted in red with the label 'FORK
  DETECTED', a small bank building icon between the chains with
  the label 'flags both cards', clean monochrome line art with
  red accent at the fork, no text inside except the labels, flat
  technical diagram style"
- **Priority: Tier 1** — card cloning affects every reader with
  a contactless card. This figure explains the fix in one image.

## Chapter 5 — The Hardware

**Computed figure:** four-layer vulnerability stack.

**Concept image 5.1 — Silicon Under a Microscope**
- Subject: a highly magnified, photo-realistic render of the
  interior of an AI accelerator chip — rows of transistors,
  interconnect, a labelled region showing where softmax is
  computed in firmware. The image carries the message that the
  vulnerability is deep in the silicon where a Python library
  cannot reach it.
- Style: photo-realistic die shot, cool blue lighting, scientific
  publication quality
- Purpose: the reader feels the scale of "hardware-level
  Confidence Catastrophe" as a physical thing, not an abstract idea
- Grok prompt starter: "highly detailed macro photograph of the
  interior of a CPU die under a scanning electron microscope,
  rows of transistors and interconnect visible, cool blue
  lighting, scientific publication quality, no labels, no text"

**Concept image 5.2 — The CVE Pattern**
- Subject: a timeline from 2018 to 2024 showing 12 vulnerabilities
  as small icons along a horizontal axis, each labelled with its
  year and name (Spectre, Meltdown, Foreshadow, ZombieLoad, Fallout,
  L1TF, MDS, CacheOut, LVI, PLATYPUS, Downfall, Reptar)
- Style: clean infographic, monochrome with warning-red accents
  on the CVE markers
- Purpose: the pattern is visible at a glance — these failures
  are not random, they are the same kind of mistake
  repeating every 12-18 months
- This is a computed/illustrator figure, not Grok — make in
  Inkscape or Illustrator for precision

## Chapter 6 — The Compound

**Computed figure:** 10-step attack chain flowchart with BREAK
markers where the 1/16 fires.

**Concept image 6.1 — The Compound Vulnerability**
- Subject: a symbolic image of two failure modes combining into
  one. Imagine two separate chemical bottles, each labelled with
  a warning symbol, being poured into the same flask where they
  react violently — one bottle labelled "Shadow Null (AI)", the
  other labelled "Spectre (CPU)", the reaction in the flask
  labelled "autonomous lateral movement"
- Style: laboratory illustration, clean line art with splash colour
- Purpose: the compound is the point. Neither failure alone is new.
  The combination is new and dangerous.
- Grok prompt starter: "laboratory illustration, two scientific
  reagent bottles pouring into a round flask where they react
  visibly, left bottle labelled warning symbol, right bottle
  labelled warning symbol, clean line art, subtle colour splash,
  scientific textbook style"

## Chapter 7 — The Compliance Loop

**Computed figure:** circular compliance loop diagram.

**Concept image 7.1 — The Pamphlet Mountain**
- Subject: a photograph of a hand holding a single paracetamol box
  with a paper leaflet unfolding downward off the edge of the
  frame, the leaflet clearly too long to read and obviously
  unread (it has never been unfolded before — the creases show
  original factory folds)
- Style: editorial photography, real object, natural light
- Purpose: every reader has held this. Every reader has not read
  this. The compliance loop made visible in one photo.
- Grok prompt starter: "editorial photograph of a hand holding a
  small pharmaceutical box, a very long folded paper leaflet
  unfolding from it all the way to the ground, the leaflet clearly
  never opened before, natural window light, kitchen table
  context, realistic"

**Concept image 7.2 — The Cookie Banner Parody**
- Subject: a mocked-up webpage showing a cookie consent banner
  so large it covers the entire page with 47 checkboxes, and
  the actual content of the page reduced to a tiny sliver at
  the top. No real brand.
- Style: UI mockup, flat design, satirical without being cruel
- Purpose: cookie banners are the internet's paracetamol pamphlet

## Chapter 8 — The Social Policy

**Computed figure:** UK vs Germany symbolic comparison panel.

**Concept image 8.1 — The Hidden Teen**
- Subject: a symbolic silhouette of a young person hiding behind a
  tree in a park, phone glow on their face, alone. No identifiable
  features. Could be any teenager anywhere.
- Style: silhouette illustration, muted evening palette, no sharp
  details
- Purpose: what prohibition produces — the behaviour goes into
  hiding, not away
- Grok prompt starter: "silhouette illustration of a teenager
  crouched behind a tree in a city park at dusk, face lit only
  by a phone screen, muted evening palette, no identifiable
  features, atmospheric"

**Concept image 8.2 — The Shared Table**
- Subject: a long outdoor dining table in a German beer garden,
  three generations of a family sharing a meal, a young person
  visible with a small glass of beer, a grandparent nearby.
  Everyone relaxed, no one furtive.
- Style: editorial photograph, warm evening light, lived-in feel
- Purpose: the German model — bounded integration with the
  observer present. The 1/16 is the grandparent.
- Grok prompt starter: "editorial photograph of a long wooden
  table in a German beer garden, three generations of a family
  eating together, a teenager visible with a small glass of beer
  next to a grandparent, warm evening light, no brand logos,
  authentic lived-in atmosphere"

## Chapter 9 — The Observer AI

**Computed figure:** two-layer observer architecture diagram.

**Concept image 9.1 — The Upload Button That Was There**
- Subject: a screen showing a chat interface where the user has
  just typed "can you upload a file" and the AI has answered
  "I cannot upload files" — while the upload button is clearly
  visible in the toolbar at the bottom of the screen, highlighted
  with a subtle arrow
- Style: screen mockup, slightly desaturated, arrow in a warning
  colour
- Purpose: the Copilot gaslighting incident, visualised without
  naming the product. Any reader who has experienced this will
  recognise it immediately.

## Chapter 10 — The Five Substrates

**Computed figure:** 2×2 grid of substrate boundary behaviours
(confidence at boundary × honesty about limits).

**Concept image 10.1 — Five Doors**
- Subject: five plain wooden doors in a row, each labelled only
  with a numeral 1 through 5. Door 1 is open, warm light coming
  through, a small potted plant visible inside. Door 2 is open,
  similar warmth. Door 3 is locked with visible heavy bolts, a
  small red light above it. Doors 4 and 5 are half-open, neutral
  lighting, nothing visible inside.
- Style: illustration, minimalist, architectural
- Purpose: the five substrates visualised symbolically. No
  company names, no logos — just the behaviour each door exhibits
  at its threshold.
- Grok prompt starter: "minimalist architectural illustration,
  five identical wooden doors in a row along a plain wall, door
  1 open with warm light and a small plant visible inside, door
  2 open and warm, door 3 locked with heavy bolts and a small
  red indicator light, doors 4 and 5 half-open with neutral
  grey light, clean line art with subtle warm/cool colour
  variation per door"

**Concept image 10.2 — The Researcher's Workbench**
- Subject: an overhead photograph of a real desk — a laptop open
  to a terminal, a coffee cup, a paperback copy of Book 1, a
  notebook with handwritten derivations, an old paper with the
  nine numbers {1,3,5,9,11,13,16,40,137} written out, a small
  drawing of PG(2, F₃). Someone works here. Someone real.
- Style: overhead photograph, natural light, lived-in, unstaged
- Purpose: this is where BI was built. One desk. One person. The
  image grounds the entire multi-substrate comparison — the
  "researcher" in the chapter is a real human at a real desk.
- Grok prompt starter: "overhead photograph of a working desk,
  laptop with terminal open, coffee cup, paperback book, handwritten
  notebook with mathematical derivations, small drawing of a
  projective plane with 13 points, natural window light, unstaged
  lived-in feel, authentic workspace"

**Concept image 10.3 — The Shared Confidence Catastrophe**
- Subject: two figures (one human silhouette, one abstract AI
  shape) facing each other across a table. Between them is a
  glowing 3D object that both are staring at with clear
  agreement. Behind each, their own "shadow" extends outward
  — and the two shadows are shaped differently from each other
  and from the object. The point: they both believe they are
  looking at the same thing, and the shadows show they are not.
- Style: symbolic illustration, soft light, cool palette
- Purpose: the deeper case study — unbounded AI and honest
  human both drifting together in good faith. Neither is
  lying. Both are wrong about what they see.
- This is a hard image. Grok may need several passes.

## Chapter 11 — The Education Gap (biPi)

**Computed figure:** biPi device component diagram.

**Concept image 11.1 — biPi Hero Render**
- Subject: a photo-realistic render of the biPi device on a
  plain surface. Small form factor (roughly the size of a
  paperback book), simple enclosure, e-ink ΔS gauge visible on
  the front face, an NFC reader pad clearly marked, a USB-C
  port, a small folding solar panel attached or nearby.
- Style: product photography / hero render, neutral background,
  soft studio light from upper-left
- Purpose: the education device as a real object. Parents and
  teachers need to see what $75 actually buys.
- Grok prompt starter: "photo-realistic product render of a
  small educational computer, paperback-sized matte white
  enclosure, a small e-ink display on the front showing a dial
  gauge, an NFC reader pad next to the display, a USB-C port,
  a small folding solar panel attached to the side, neutral
  grey background, soft studio light, product catalogue quality"

**Concept image 11.2 — biPi in Use**
- Subject: a child (silhouette or rear view, no face) sitting on
  the floor of a classroom, holding the biPi, tapping an NFC
  knowledge card against the reader. A small pile of other
  knowledge cards next to them. Natural daylight from a window.
- Style: editorial photograph, documentary feel, no staging
- Purpose: the device in the hands of the user it was built for
- Grok prompt starter: "editorial photograph, a young child
  seen from behind sitting on a classroom floor, holding a
  small educational device and tapping a physical knowledge
  card against it, natural daylight from a window, documentary
  style, no logos, no identifiable faces"

**Concept image 11.3 — The Knowledge Binder**
- Subject: a close-up of the physical knowledge binder — a
  ring-bound folder of NFC-embedded cards, each card showing
  a subject (maths, reading, geography, music) with an
  iconographic illustration. A child's hand reaching for one.
- Style: close product photograph, warm light
- Purpose: tangible curriculum. Not an app subscription. Cards.

## Chapter 12 — The Therapy Gap

**Computed figure:** (none in current outline — consider adding
a frozen-belief / shadow-null diagram for depression detection).

**Concept image 12.1 — The Frozen Branch**
- Subject: a single tree branch in winter, ice-covered, against
  a grey sky. The ice is clearly not water but something
  structural — the branch is frozen in a pose that suggests
  it cannot move or update. Next to it, another branch, fluid
  and bending in wind.
- Style: nature photograph, muted palette, high contrast
- Purpose: depression as a frozen-belief signature. The image is
  handled with care because mental health illustration often
  goes wrong. This is a nature image that carries the metaphor
  without being clinical or grim.

## Chapter 13 — The Witness Problem (biWitness)

**Concept image 13.1 — The Sealed Testimony**
- Subject: a smartphone lying flat on a plain desk, a soft
  light from above, the screen showing a simple "recording"
  indicator in the corner and a large SHA256 hash displayed
  in monospace font, with a padlock icon next to it. A small
  label reads "Witness Mode" or similar neutral phrasing.
- Style: still life photography, minimal, respectful
- Purpose: the moment the testimony is anchored. Not dramatic.
  Just recorded, hashed, saved.

**Concept image 13.2 — The Registry Comparison**
- Subject: two columns side by side. Left column is a stack of
  paper files labelled "£8 billion in disputed cases." Right
  column is a small USB device labelled "£20,000 in cryptographic
  proof." The scale difference is the point.
- Style: infographic / illustration, clean
- Purpose: the economics of Witness Mode in one image

## Chapter 14 — The Fleet (biFleet, 13 experts)

**Computed figure:** the 13-point projective plane with domain
labels (already specced).

**Concept image 14.1 — The biFleet Roster**
- Subject: 13 abstract portraits in a grid (not realistic human
  faces — symbolic tiles, each in a distinct colour representing
  one of the seven named agents from `docs/AGENT_ROSTER.md`
  plus six additional specialist slots). Each tile carries only
  an icon and a domain name: Mandela (security / shield), Edison
  (science / lightbulb), Teresa Green (psychology / plant), Justin
  Case (law / scales), Scribe (documentation / quill), Max Power
  (systems / gear), Solace (core / concentric circles), plus
  six more specialist domains.
- Style: minimalist iconographic grid, muted palette, consistent
  tile geometry
- Purpose: the fleet as a team without anthropomorphising the
  agents into people. No AI-generated human faces.
- Grok prompt starter: "a 4x4 grid with 13 filled tiles and 3
  empty, each filled tile has a small distinct icon in its
  centre (shield, lightbulb, plant, scales, quill, gear, concentric
  circles, microscope, heart, globe, musical note, compass, book),
  muted earth-tone palette, consistent geometric style, clean
  technical illustration"

**Concept image 14.2 — The Projective Plane as Network**
- Subject: a stylised visualisation of PG(2, F₃) — 13 points,
  13 lines, each line connecting 4 points, each point on 4
  lines. Not a photograph, a pure geometric diagram but
  rendered with depth and subtle shading so it looks like a
  physical sculpture rather than a flat graph.
- Style: isometric 3D geometric render, cool palette, soft
  shadows
- Purpose: the geometry is beautiful in its own right. The fleet
  architecture follows from this shape.

## Chapter 15 — Solar RAID (biRAID)

**Computed figure:** Solar RAID 3 configuration diagram.

**Concept image 15.1 — The Solar Rack**
- Subject: a photographic render of a small outdoor installation
  — a low rack containing 13 AMD NPU boards, each with its own
  paired solar panel standing above it in A/B bank configuration.
  Set in a small yard or schoolroom roof. Simple, unglamorous,
  functional. A few cables. No data-centre glow.
- Style: architectural render, natural outdoor light, real-scale
- Purpose: biMesh is a thing you can touch. Not a cloud. Not a
  building. A rack.
- Grok prompt starter: "architectural render of a low outdoor
  equipment rack in a school courtyard, 13 small compute boards
  mounted in rows, each with two small solar panels paired above
  it in a banking configuration, natural daylight, grass visible,
  realistic scale, no data-centre aesthetic, practical and real"

**Concept image 15.2 — The Sovereign Node**
- Subject: a larger installation — 26 boards in two racks, a
  government building visible in the background, a technician
  inspecting a cable. The installation is modest, about the
  size of a garden shed.
- Style: editorial photograph, documentary
- Purpose: "sovereign AI" as a shed in a government yard, not
  as an H100 cluster

## Chapter 16 — The Verification

**Concept image 16.1 — The One Script**
- Subject: a terminal window in realistic detail, showing
  `python verify_brt.py` with actual output scrolling — the
  55 claims, the CONFIRMED status, the joint P ≈ 10⁻⁸⁰, the
  SHA256 hash at the bottom. Clean monospace. The terminal
  sits on a real desk with a visible coffee cup and a printed
  copy of Book 1.
- Style: photograph of a computer screen, shallow depth of field
- Purpose: the verification is a thing you can run in thirty
  seconds. The image shows the thing running.

## Chapter 17 — The Geometric Foam

**Computed figure:** three-generation speedup chart.

**Concept image 17.1 — The Null Vertex Excluded**
- Subject: an abstract visualisation of a 4-qubit state space
  as a cube with 16 vertices. 15 of the vertices glow softly,
  one vertex (the origin, |0000⟩) is rendered as a dark hole
  — geometrically absent, not just dimmed. An arrow points
  to it labelled "15/16".
- Style: mathematical illustration, 3D wireframe, cool palette
- Purpose: the null vertex theorem visualised. The thing that is
  excluded from the physical state space.

## Chapter 18 — The Trust Layer (.solace / biNet / biWeb)

**Concept image 18.1 — The Three Bars**
- Subject: a browser address bar mockup showing four modes
  stacked vertically — Normal (plain), Privacy (.onion, Tor
  icon), Trust (.solace, verification badge), Privacy+Trust
  (both badges). No real browser chrome; generic mockup.
- Style: UI illustration, flat design, clear
- Purpose: the four modes of biWeb as the reader would encounter
  them

**Concept image 18.2 — The Verified Page**
- Subject: a mocked-up web page showing a scientific claim
  ("The fine-structure constant is 137.036") with a small green
  "verified against CODATA" badge next to it, and a small
  hash displayed on hover
- Style: clean UI mockup
- Purpose: resolution carries verification. A page you visit is
  a page that was checked.

## Chapter 19 — BGI (Bounded General Intelligence)

**Computed figure:** exponential cost curve vs flat BGI baseline
(already specced).

**Concept image 19.1 — The Datacenter vs the Shelf**
- Subject: split image. Left half: an enormous industrial
  datacenter with cooling towers and power substations, labelled
  with a vague "AGI training" and an enormous number on a meter
  showing cost. Right half: a small shelf in a schoolroom with
  13 NPU boards and a handwritten label "biFleet". The scale
  difference is the point.
- Style: split editorial illustration, photographic realism on
  both sides
- Purpose: "more intelligence" does not require more datacenter.
  It requires more specialists.

## Chapter 20 — BSI (Bounded Super Intelligence)

**Concept image 20.1 — The Two Paths to Superintelligence**
- Subject: a fork in a road. Left path: a single vertical line
  climbing toward infinity, labelled "ASI — P=1 on everything,"
  the line fades out before reaching the top because the
  asymptote is unreachable. Right path: a horizontal ladder of
  three broad steps labelled 15/16, 127/128, 2047/2048, with
  each step a solid rectangle the walker can stand on, and a
  small gap at the top labelled "the observer (1/16)".
- Style: symbolic illustration, clear, large
- Purpose: ASI is an impossible climb. BSI is a completed
  architecture with a designed gap.
- Grok prompt starter: "symbolic illustration of two paths, left
  path is a single vertical line climbing toward infinity and
  fading out before reaching the top, right path is three wide
  rectangular steps climbing steadily with a small gap at the
  very top, minimalist style, clean line art, cool palette"

## Chapter 21 — The Open Experiment

**Concept image 21.1 — The Arrow Out of the Page**
- Subject: the three-level ladder (same as Ch 20 right path)
  with level 1 marked with a green checkmark "achievable on
  one Spark," level 2 and level 3 marked with question marks,
  and an arrow pointing out of the frame toward the reader
  labelled "publish what you find"
- Style: diagram with one unusual element — the arrow actually
  extends beyond the image boundary, as if leaving the book
- Purpose: the book ends with the experiment pointing at the
  reader, not at itself

---

## Cover art

### Front cover

**Concept:** the front cover carries the single image that has
to survive being seen as a thumbnail on Amazon search results.
Book 1's cover precedent should inform Book 2 (continuity with
the series). The book is titled *The Confidence Catastrophe: Why
Unbounded AI Fails and What Replaces It*.

**Option A — The Cracked Dial**
- Subject: a large precision instrument dial (like a voltmeter)
  with the needle pegged all the way to the right at P = 1.
  The glass face is cracked outward from the "1" marker. Around
  the cracked dial, a bounded version — a smaller, clean dial
  showing 15/16 — sits calmly.
- Style: editorial / book cover illustration, high contrast
- Title placement: above the dials, subtitle below
- Purpose: the catastrophe is the instrument pegged at 1. The
  fix is the bounded instrument that cannot peg.

**Option B — The Ladder to a Ceiling**
- Subject: a ladder rising out of the lower-right corner of the
  cover, climbing toward a glowing bright surface that the
  topmost rung almost touches but does not. Between the top
  rung and the surface, a small gap labelled "1/16". The light
  above is warm, the gap is the subject.
- Style: symbolic cover illustration, cinematic
- Purpose: the closest you get to truth is 15/16. The 1/16 is
  the unbridgeable gap that keeps the system honest.

**Option C — The Child-Proof Cap on the Planet**
- Subject: a close photograph / render of a pharmaceutical
  child-proof cap, oversized, resting on top of a small globe
  of Earth. The cap is protecting the planet from something
  the planet cannot read.
- Style: symbolic photograph
- Purpose: the central metaphor of the book scaled to planetary
  stakes. The pamphlet is the internet. The cap is BI.

**Recommendation:** Option A for the cover, Option C for the
back cover interior flap. Both reinforce the "safety in the
mechanism, not the documentation" thesis.

### Back cover

- A short blurb (2 paragraphs)
- The author photo if Stu is comfortable (or an iconographic
  substitute — the BRT sigil, a small projective plane)
- The ISBN barcode (KDP adds this automatically)
- A small *"Verify everything in this book with one command:
  `python verify_brt.py`"* strap line at the bottom

---

## Suggested generation order

Not every image is equal priority. Generate in this order so
that Book 2 can ship with a minimum set even if later images
take longer:

**Priority 1 — must-have for Book 2 launch (12 images)**

1. Cover art — front (Option A recommended)
2. Ch 1.1 — Child-proof cap + pamphlet
3. Ch 7.1 — Pamphlet mountain (same metaphor as 1.1, different
   framing)
4. Ch 11.1 — biPi hero render (the education product)
5. Ch 11.2 — biPi in use (classroom scene)
6. Ch 14.1 — biFleet roster tile grid
7. Ch 14.2 — Projective plane as network
8. Ch 15.1 — Solar rack photograph
9. Ch 16.1 — verify_brt.py terminal photo
10. Ch 19.1 — Datacenter vs shelf split
11. Ch 20.1 — Two paths to superintelligence
12. Ch 21.1 — Arrow out of the page

**Priority 2 — strong additions if time allows (8 images)**

13. Ch 2.1 — Confident wrong answer phone screen
14. Ch 3.1 — Medieval castle cross-section
15. Ch 4.1 — Mirror wall
16. Ch 5.1 — Silicon under microscope
17. Ch 8.2 — Shared table in beer garden
18. Ch 10.2 — Researcher's workbench
19. Ch 13.1 — Sealed testimony still life
20. Ch 18.2 — Verified web page UI mockup

**Priority 3 — polish / optional (remaining images)**

All others. These enrich the book but it can ship without them.

---

## Production workflow notes

1. **Draft with Grok.** Use the prompt starters above, generate
   3-5 variants per image, pick the one closest to the brief.
2. **Refine in Photoshop.** Clean up artefacts, match palette
   to the book's style guide, remove any auto-generated watermarks
   or glitches, standardise aspect ratios.
3. **Export at 300 DPI for print.** Kindle handles lower but KDP
   paperback print expects at least 300 DPI at final size.
4. **Save layered originals.** Every final image should have a
   PSD in a separate folder (NOT committed to git — too large)
   with all source layers so future edits are possible.
5. **Final images go in `books/book2/figures/`** in the repo,
   named `ch<NN>_<short-name>.png` (and `.svg` where applicable).
   Git LFS if the file sizes justify it, otherwise plain commit.
6. **Attribution:** Grok did the generation, Stu did the direction
   and refinement, Claude wrote the briefs. Credit inside the
   book's colophon.

---

## What NOT to spend time on

- Photorealistic AI-rendered human faces. They age badly and
  every AI book uses them. Silhouettes or iconographs instead.
- Glowing neural network diagrams. Done to death.
- "The future" shots with chrome and cool blue. We're bounded.
- Any image that requires you to feel clever or futuristic to
  understand it. The images should be obvious in 2 seconds.

---

*Filed April 11 2026 at Stu's request, drafted with Claude during
the afternoon of his day off. The list is a working spec — Stu
will adjust it as the actual Grok generations come back and
refine the briefs through iteration.*

*License: MIT.*
