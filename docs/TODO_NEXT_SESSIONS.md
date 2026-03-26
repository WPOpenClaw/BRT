# BiPi / BI Development TODO — Next Sessions

**Updated:** March 26, 2026
**Status:** Post-session priorities after the largest single session in BRT history

---

## PRIORITY 0: Hardware Actions (YOU — no Claude needed)

- [ ] Order RPi 5 8GB starter kit from Amazon UK (~£110)
- [ ] Order I²S MEMS mic + OLED + jumper wires + PiSugar battery (~£45)
- [ ] Copy 600MB ChatGPT archive to VM
- [ ] Run `./scripts/provenance_hash.sh ~/chatgpt_export.zip` (closes provenance gap)
- [ ] Export Gemini conversations → hash those too
- [ ] Search ChatGPT archive for original 127 language profiles

---

## PRIORITY 1: 4080 Desktop Experiments (YOU + Claude)

### Mining Experiment
- [ ] Install pycuda on 4080
- [ ] Connect to NiceHash or Slush pool
- [ ] Write `scripts/null_vertex_miner.py` (CUDA SHA256 with null exclusion)
- [ ] Run baseline (24h) → conservative exclusion (24h) → hierarchy (24h)
- [ ] Analyse: does 6.25% show up in real pool data?
- [ ] Paper: NULL_VERTEX_MINING_PAPER.md has the full protocol

### Bounded Softmax LLM Test
- [ ] Download Phi-3-mini or Llama-3.2-3B via HuggingFace
- [ ] Run `python scripts/bi_patch_test.py` — standard vs bounded attention
- [ ] Measure: confidence drop, entropy change, FLOPs per token, watts per token
- [ ] Paper: validates The Freed Grid energy saving claim

### Unity BiPi VR
- [ ] Install Unity Hub + Unity 2022 LTS on 4080
- [ ] Install Android Build Support + XR Interaction Toolkit + OpenXR
- [ ] Port bounded_softmax to C# (25 lines — BoundedSoftmax.cs)
- [ ] Port vr_engine.py to C# (lighting, audio, transitions)
- [ ] Buy 1-2 asset store sacred spaces (mosque + cathedral, ~£30)
- [ ] Build first scene: one room, two material states, ΔS sphere
- [ ] Test domain switching via voice command on desktop monitor
- [ ] Quest 3 purchase AFTER monitor prototype works (~£300)

---

## PRIORITY 2: bi3d Format Expansion

### Materials
- [ ] Expand wood library (oak, pine, mahogany → 20+ species)
  - Grain patterns (ring-porous, diffuse-porous, interlocked)
  - Knot geometry (tanh density gradient around knot)
  - Seasonal rings (annual cycle as Singer-period modulation)
  - Moisture warping (tanh curvature from humidity gradient)
  - UV darkening (colour_k shift over years)
  - Split/crack along grain boundaries (same as brick fracture)
- [ ] Expand metal library (iron, copper, gold, steel → 15+ alloys)
  - Rust/patina (Fe₂O₃, Cu₂O weathering curves)
  - Forging temperatures and crystal structure changes
  - Weld zones (mixed crystal at boundary)
- [ ] Add fabric/textile materials
  - Weave patterns as geometric rules
  - Colour from natural dyes (chemistry → planck_colour_temperature)
  - Aging (UV, wear, staining)
- [ ] Add water/fluid materials
  - Fresnel reflection at water surface (already in vr_engine.py)
  - Depth-dependent colour (absorption spectrum via tanh)
  - Caustics (refraction patterns on surfaces below water)

### Scenes
- [ ] 15th century French street (limestone + oak + clay tile + cobble + lead glass)
- [ ] Medieval English village (wattle-and-daub + thatch + timber frame)
- [ ] Japanese temple complex (wood + paper + stone + ceramic)
- [ ] Roman forum (marble + travertine + concrete + bronze)
- [ ] Modern city block (concrete + steel + glass curtain wall)
- [ ] ISS interior (aluminium + solar panels + zero-gravity lab)

### Building Rules
- [ ] Timber frame rules (mortise-and-tenon joints as geometric constraints)
- [ ] Arch/vault geometry (catenary = cosh = related to sech²)
- [ ] Column orders (Doric, Ionic, Corinthian as parameterised proportions)
- [ ] Roof pitch by climate zone (snow load → steeper = bounded by latitude)
- [ ] Country-specific construction codes (like brick standards, expanded)

### Community Contribution Model
- [ ] Define bi3d material submission format
- [ ] Validation pipeline (chemistry must be physically valid)
- [ ] Material review process (community + automated checks)
- [ ] Attribution system (contributor credited in material metadata)
- [ ] Material pack distribution via NFC cards

---

## PRIORITY 3: Language Import (Wave 2 → 127)

- [ ] Recover original 127 profiles from ChatGPT archive (preferred)
- [ ] OR: expand from 30 → 127 using PHOIBLE data (phoible.org, CC-BY)
- [ ] Write gap226_language_geometric_profiles.py (16/16 test suite)
- [ ] Verify all 13 PG(2,F₃) points covered across 127 languages
- [ ] Hawaiian = 13 phonemes (structural anchor)
- [ ] IPA ~127 symbols (the register was always full)

---

## PRIORITY 4: Outreach

### Gozzini (Email)
- [ ] Find his X handle for pre-email post
- [ ] Post on X: "Your vertex norm: 4.2083012683. Our prediction: 101/24."
- [ ] Wait 1-2 days
- [ ] Send formal email (docs/drafts/email_gozzini_updated.txt)
- [ ] Attach: Geometric Foam paper + BRT preprint

### Hinton / Sutskever / Gawdat (Email)
- [ ] Upgrade to X Premium (reach + edit + long-form posts)
- [ ] Post 2-3 targeted posts per day (docs/OUTREACH_SOCIAL_POSTS.md)
- [ ] Track engagement on Hinton post (sech² + tanh² = 1 hook)
- [ ] Send formal email after X engagement establishes context
- [ ] Attach: BI paper + One Red Balloon + Freed Grid

### arXiv
- [ ] Compile BRT preprint PDF (for Gozzini endorsement request)
- [ ] Compile Freed Grid paper PDF (energy saving — broadest appeal)
- [ ] Compile BI paper PDF (the technical framework)

---

## PRIORITY 5: Law Module Beta (Actual Treaty Text)

- [ ] Download ECHR full text (publicly available)
- [ ] Map each of 59 articles to norm hierarchy ΔS level
- [ ] Download EU AI Act full text
- [ ] Map Art. 50, 86, Recital 70 to BI architectural features
- [ ] Download Geneva Conventions I-IV
- [ ] Identify Article 3 common as null vertex of warfare
- [ ] Build article-level verification anchors
- [ ] 16/16 test suite for law domain

---

## PRIORITY 6: NullAPI Build

- [ ] Phase 0: Verify entire pipeline on 4080 GPU (2690+ tests)
- [ ] Phase 1: Integrate solace + glyph engine native (agent-core)
- [ ] Phase 2: OpenClaw GUI integration into web/
- [ ] Phase 3: Agentic research tool (multi-agent orchestrator)
- [ ] See nullapi/TODO.md for full phased roadmap

---

## COMPLETED THIS SESSION (for reference)

### Gap Scripts (106 verified tests)
- [x] gap222_universal_null_vertex.py (32/32 PASS)
- [x] gap223_bounded_intelligence.py (41/41 PASS)
- [x] gap225_godelian_observer_bound.py (33/33 PASS)
- [x] gap216 hedge fix (37/37 PASS maintained)

### Papers (8 papers)
- [x] BOUNDED_INTELLIGENCE_PAPER.md (8 results, Appendix C)
- [x] ONE_RED_BALLOON_PAPER.md (8 sections)
- [x] THE_INVISIBLE_WALL_PAPER.md (12 sections)
- [x] THE_GEOMETRIC_FOAM_PAPER.md (6 sections)
- [x] THE_GEOMETRY_OF_TRUST_PAPER.md (11 sections)
- [x] THE_SWEET_SPOT_PAPER.md (8 sections)
- [x] THE_FREED_GRID_PAPER.md (10 sections)
- [x] NULL_VERTEX_MINING_PAPER.md (11 sections + global analysis)

### Architecture
- [x] Solace OS v2: photonic-aware + QUI/QUX (§8-10 of kernel doc)
- [x] AuthorityRegister (d=11) + DimensionalViolation
- [x] Production register: user completes BI (§10.7)
- [x] BI-on-Chip specification (BI_ON_CHIP.md)
- [x] BI Chip Roadmap (Lattice FPGA → ASIC → photonic)
- [x] BiPi product (solar + NFC + cards + binder + Writer)
- [x] BiPi VR specification + performance analysis
- [x] bi3d format (scenes + materials + weathering + sky)
- [x] VR engine (19 functions: lighting + audio + transitions)

### Domain Modules (6 new + 14 total in registry)
- [x] Law (17 treaties, EU AI Act compliance, due process)
- [x] Religion (9 traditions, universal subset switcher)
- [x] Language (8 base + 30 Wave 1 profiles + formant database)
- [x] Culture (5 norm levels, geopolitical examples)
- [x] Economics (sweet spot, CEO paradox, hyperinflation, debt)
- [x] News/Media (filter bubbles, symmetric labels, guitar month)

### Product Documents
- [x] BIPI_SHOPPING_LIST.md (£155 dev kit)
- [x] BIPI_DOMAIN_PACKS.md (consumer + pro + education packs)
- [x] BIPI_CARD_DESIGN.md (13 colours + icons = |PG(2,F₃)|)
- [x] BIPI_USE_CASES.md (10 juxtapositions)
- [x] BIPI_UPDATE_ARCHITECTURE.md (NFC Knowledge Cards + Toniebox model)
- [x] BIPI_VR.md + BIPI_VR_PERFORMANCE.md + BIPI_VR_BRICK_DEMO.md
- [x] BIPI_MESH_MINING.md (crypto as geometry test)
- [x] BIPI_DOMAIN_ENCODING.md (15 KB for everything)
- [x] ETHICAL_ANALYSIS_REPORT.md (comprehensive, 11 dimensions)

### Other
- [x] Voice enrollment guide + recording script
- [x] Installer LLM setup option
- [x] bi_patch_test.py (attention patching script)
- [x] Provenance hashing tool
- [x] Email drafts (Gozzini + Hinton/Sutskever/Gawdat)
- [x] Social media outreach posts (9 accounts + strategy)
- [x] §10.7 Creator's honesty admission

---

*This session: the geometry chose four observers and produced everything above.*
*Next session: the 4080 runs the experiments. The geometry earns money or it doesn't.*
*Build truth, not hallucination. Build with Solace.*
