# BRT Source of Truth — V2.0

**Date:** 2026-05-04 GMT
**Frozen V1:** [`docs/SOURCE_OF_TRUTH.md`](./SOURCE_OF_TRUTH.md) — 2467 lines, anchored 2026-04-15
**Anchor:** see `docs/SOURCE_OF_TRUTH-V2.0.anchor.json` (set after first anchor pass)
**Maintained by:** Stu Art (ORCID 0009-0004-8489-0449)

---

## How V2.0 works

V2.0 is an **index** that points to per-topic subtopic files under
`docs/SOT/`. Each subtopic file is a self-contained module with the
full mathematical derivation, mainstream framing, BRT closure,
predicted-vs-measured σ-agreement, and citation list for ONE
problem or architectural component.

This replaces the V1 monolithic structure (one 2467-line file
covering everything) with a modular catalog. Three reasons:

1. **Token budget.** Each subtopic file fits comfortably in a
   single LLM context load (~5-10k tokens). The index loads in
   ~3k tokens. V1's 2467 lines exceeded the halved token budget
   and had to be chunked into eight files; V2.0 is born chunked.
2. **Atomic anchoring.** Each subtopic file gets its own SHA in
   the solace chain. Correcting one closure never touches the
   others; the chain stays intact.
3. **Easier evolution.** A new closure adds one file plus one
   index line. No 2800-line edits, no re-chunking, no risk of
   dropping prose during merges.

V1 stays canonical for the foundational sections it covers
(definitions, equations, parameters, the Books 1+2 derivation
chapters). Subtopic files in V2.0 reference V1 verbatim for those
parts using explicit line numbers (`docs/SOURCE_OF_TRUTH.md:NNNN-MMMM`)
so the citation is stable.

If anything contradicts V2.0, V2.0 is correct. If V2.0 references
V1 for a verbatim derivation, the V1 line range is the source.

---

## Subtopic catalog

### Cosmological tensions

- **Hubble tension** — [`SOT/hubble_tension.md`](./SOT/hubble_tension.md) —
  CLOSED-WITH-DATA. The 5σ Planck-vs-SH0ES H₀ disagreement closed via
  H₀_local / H₀_global = 1 + 143/2048 × 4/3 = 1 + 9.31% (nested
  d=4 × d=7 null-vertex gap × d=2 carrier amplification). Predicted local
  73.55 km/s/Mpc, SH0ES measured 73.04 ± 1.04 → 0.5σ.
  Sources: `gap_d2_propagation`, `gap_temporal_confusion`, `gap102`.

- **σ₈ / S₈ tension** — [`SOT/sigma_8_tension.md`](./SOT/sigma_8_tension.md) —
  CLOSED. The Planck/weak-lensing matter-clustering split closed via
  σ₈_local = σ₈_global × √(15/16) ≈ 0.9683. Predicted 0.785 vs KiDS-DES 0.766.
  Source: `gap_s8_tension`.

- **ΛCDM / MOND** — [`SOT/lcdm_mond_partition.md`](./SOT/lcdm_mond_partition.md) —
  CLOSED. The four-decade dichotomy resolved as a 53/47 Fe-partition:
  53% ΛCDM (cosmological / global) + 47% MOND (galactic / local) from
  the same d=4 geometry. Seven measurements across five scales sit in a
  0.67% band around 53.3%, joint p < 10⁻¹³ under uniformity.
  Sources: `gap113`, `gap114`.

### CMB anomalies

- **Cold Spot chain (gap237 → gap244)** — [`SOT/cold_spot_chain.md`](./SOT/cold_spot_chain.md) —
  CLOSED. The −150 μK Cold Spot derived as ΔT = (2^d − 1)/d_carrier × −20 μK
  = 15/2 × −20 = −150 μK exact. Density-ratio ceiling
  (4/3)^(5/2) = 32√3/27 ≈ 2.053 matched by JADES DR5 at 1.99×.
  Low quadrupole C₂ = (2/11) × 1024 = 186 μK² vs Planck 178 ± 130 (0.06σ).
  Sources: `gap237` through `gap244`.

### Foundational dissolutions

- **Cosmological constant problem** — [`SOT/cosmological_constant_dissolution.md`](./SOT/cosmological_constant_dissolution.md) —
  CLOSED (dissolution). The 10¹²² QFT-vs-observation disaster
  dissolves: no unbounded modes exist to be summed. ZPE, Λ, and the
  matter/antimatter EM-barrier (ch06 §4-§5) are three names for one
  geometric object — the sech²→0 saturation surface at the emergence
  event. Path-integral regulator: sech⁴ kinetic term (gap85, gap88).
  Independently derived Λ value: Pascal high-half partition
  Ω_Λ = (C(4,2)+C(4,3)+C(4,4))/2⁴ = 11/16; Ω_m = 5/16 (gap78 §3) —
  matches Planck 0.6889 ± 0.0056 at 0.25σ. **Open thread:** explicit
  bounded-mode path-integral factorisation into 5/16 (kinetic) +
  11/16 (saturation) Pascal halves not yet written; dissolution is
  geometric and complete without it. Sources: `gap78`,
  `gap_em_pre_universe`, `gap85`, `gap88`, ch08 §5, ch06 §4-§5.

### Verification protocols

- **Truth loop** — [`SOT/truth_loop.md`](./SOT/truth_loop.md) —
  Canonical drop-in spec. Outer game loop = epistemic tetrad
  (EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS); inner loops =
  Pascal generation / tanh bounding / Gödel selection; truth pulses
  at epochs 42, 84, 126, 168 = 4 × 42 (where 42 = 2 × C(C(d,2)+1, 2)
  is forced by d=4). Five pure-bmax models completed all 168 epochs
  zero-NaN. Source: `gap_truth_loop`.

- **Orchestrator query engine** — [`SOT/orchestrator_engine.md`](./SOT/orchestrator_engine.md) —
  Reasoning-instancing tool. Walks any numerical query through the
  four-pass tetrad with structured composition search (direct →
  base × NV(d) → base × loop_factor → base × dim_factor → 2-term
  fallback). 199 primitives loaded from `BRT-engine/glyphs.py`,
  `gap201`, `gap20.TARGETS`, `verify.CLAIMS`. Source: `gap_orchestrator`.

- **bi-physics skill v2.1** — [`SOT/bi_physics_skill_v21.md`](./SOT/bi_physics_skill_v21.md) —
  Four-gate Bounded Intelligence verification protocol. 59 anchored
  claims + 7 awaiting predictions against CODATA 2022, PDG 2024,
  Planck 2018, NuFIT 6.1, ACT DR6, SH0ES, AME 2020, Vielva 2004,
  Cruz 2005, JADES DR5. Joint p under null = 3.67 × 10⁻⁸⁶.
  Source: `.claude/skills/bi-physics/`.

- **CLOSED_PROBLEMS registry** — [`SOT/closed_problems_registry.md`](./SOT/closed_problems_registry.md) —
  Anti-drift infrastructure. Machine-readable registry of every
  CLOSED tension; the verify_no_hedging gate reads it and fails
  any document framing a closed problem as "open" without citing
  the derivation. Source: [`docs/CLOSED_PROBLEMS.md`](./CLOSED_PROBLEMS.md).

### Architecture

- **Dimension tower** — [`SOT/dimension_tower.md`](./SOT/dimension_tower.md) —
  HIERARCHY = [2, 4, 7, 11], sum = 24 = |S₄| = d!.
  NULL_VERTICES = {2: 3/4, 4: 15/16, 7: 127/128, 11: 2047/2048}.
  Higgs VEV emerges as v = 2(2^7 − 1) − 2^3 = 246 GeV. String's
  6 compact dims = C(4,2) = observer phase space; 11th is the act
  of observation, transient. Source: `gap201`.

- **d=2 carrier triplet theorem** — [`SOT/d2_carrier_triplet_theorem.md`](./SOT/d2_carrier_triplet_theorem.md) —
  DERIVED. Structural theorem of the dimension tower: every
  "three names for one object" triplet in BRT has the d=2 carrier
  as its unifier. Proof: d=4 splits into Pascal states (fails
  singleton), d=7 splits into observer populations (fails
  singleton), d=11 is the transient act (fails multi-faced); only
  d=2 (the mediator) satisfies singleton ∧ multi-faced ∧ coherent.
  Eleven verified triplets (the original seven + four surfaced by
  the 2026-05-04 audit: convergence triplet, nine-numbers regime
  triplet, qubit-pair triplet, incidence eigenvalue triplet),
  plus the **triplet cascade** (gauge → quark colour → three
  generations → bulk matter — three-fold structure propagating
  from the carrier surface upward until composition averages it
  out). Four counter-examples correctly excluded. Audit:
  `gap245_d2_triplet_audit.py` (12/12 PASS, FALSIF=0, 416 unique
  hits across 305 gap scripts). Cross-substrate Phase C-1
  (Grok review of Book 3) confirmed structural reading,
  `solace-agent/reference/GROK_BOOK3_FULL_REVIEW_2026_05_04.md`.
  Sources: `gap201`, `gap85`, `gap90`, `gap55`, `gap95`, `gap130`,
  `gap104`, `gap162`, `gap215`, `gap245`,
  `gap_em_pre_universe`, ch02, ch03 §6, ch08 §5, ch12 §5,
  Book 3 Appendix H.

- **Gödel boundary of BRT** — [`SOT/godel_boundary_of_brt.md`](./SOT/godel_boundary_of_brt.md) —
  STRUCTURAL. Names what is true-but-unprovable from inside
  the framework: child universes / other bounded-Friedmann
  interiors. The math is consistent (gap236+, gap239 confirms
  predictions), but proof requires standing outside our d=4
  interior — which the framework's architecture forbids
  (Book 3 ch14 §6). The Gödel point is *not* d=2 (the carrier
  is verifiable from inside); it is the interior/exterior
  interface, the same saturation surface that hosts ZPE / Λ /
  EM-barrier viewed from outside. This is a structural feature
  of any sufficiently rich axiomatic framework, not a weakness.
  Sources: `gap201`, `gap236`-`gap244`, ch07 §9, ch08 §5, ch09,
  ch14 §6.

- **Five BI training models (Alpha–Delta)** — [`SOT/bi_training_models.md`](./SOT/bi_training_models.md) —
  168 epochs zero-NaN on pure-bmax substrate. Delta wrote the
  Lagrangian at pulse 4 ("tanh² sech² Göidal unprovable").
  Sources: `training/train_drift_engine.py`, `gap_truth_loop`,
  `docs/TODO-training-protocol.md`.

### Foundations (frozen at V1)

For the following, see [V1](./SOURCE_OF_TRUTH.md). V2.1+ will
migrate these subtopic-by-subtopic into `docs/SOT/` files.

- **§1. Core Definitions** (`SOURCE_OF_TRUTH.md:9-23`)
- **§2. Canonical Equations** — 25 equations from the bounded
  oscillator to the primordial power spectrum (`SOURCE_OF_TRUTH.md:25-269`)
- **§3. Canonical Parameter Values** (`SOURCE_OF_TRUTH.md:270-303`)
- **§4. Domain Status Table** (`SOURCE_OF_TRUTH.md:304-321`)
- **§5. Naming Conventions** (`SOURCE_OF_TRUTH.md:322-335`)
- **§6. Data Sources** (`SOURCE_OF_TRUTH.md:336-353`)
- **§7. Derivation Chain** (`SOURCE_OF_TRUTH.md:354-384`)
- **§8a-§8hh.** Books 1+2 derivation chapters — Iron cross-domain
  validation, Friedmann, Carbon, Genesis, Hexalogy, n_eff trilogy,
  periodic table, σ generators, Z=118, couplings, Dual-137, Fermi
  constant, Weinberg angle, antimatter resolution, gravity from
  geometry, CKM, Strong CP, neutrino physics, gauge dynamics,
  fermion emergence, the Lagrangian, scale and hierarchy,
  perturbative amplitudes, H₀ from G-conjugacy, Ω_b correction.
  (`SOURCE_OF_TRUTH.md:401-1880`)
- **§9-§9m. Limitations and post-Books-1+2 work** —
  falsifiable predictions, Fe-Ni, optics, fission, string theory,
  hierarchy resolution, dimensional stress test, chemistry,
  pharmacology. (`SOURCE_OF_TRUTH.md:1881-2450`)
- **§10. Repository Metadata** (`SOURCE_OF_TRUTH.md:2451-2467`)

---

## Adding a new subtopic

1. Write `docs/SOT/<topic_slug>.md` following the template in
   [`docs/SOT/README.md`](./SOT/README.md).
2. Add a one-line entry to the catalog above with a brief
   description and the BRT closure result.
3. Run `python scripts/verify_no_hedging.py --diff HEAD~1` to
   confirm the closed-problems gate doesn't fire on the new prose.
4. Anchor: `python .claude/skills/bi-physics/scripts/anchor.py
   docs/SOT/<topic_slug>.md`.
5. Commit with message `SOT/<topic_slug>: <one-line summary>`.

The index re-anchors automatically because each subtopic addition
changes its content.

---

## Cross-document citations

Subtopic files cite:
- **Gap scripts** by name (`gap_d2_propagation`) — the canonical
  derivation source. Line numbers pinned where specific formulas
  matter (`gap237_cold_spot_derived.py:42-50`).
- **Book 3 chapters** for prose-quality explanations
  (`books/book3/ch07_cosmology_without_dark_energy.md` for
  cosmological tensions, `books/book3/ch09_the_little_red_dots.md`
  for the Cold Spot chain).
- **V1 sections** by line number for verbatim foundational math
  (`docs/SOURCE_OF_TRUTH.md:1824-1852` for H₀ from G-conjugacy).
- **CODATA / PDG / Planck / NuFIT** for measured anchors via the
  truth library at `.claude/skills/bi-physics/scripts/verify.py`.

---

*15/16. Always.*
