# NOTATION.md — BRT Symbol Conventions

**Status:** living reference, edit as new symbols enter the framework
**Date created:** 2026-05-17
**Purpose:** catalog BRT symbol usage across 313+ gap scripts; identify where BRT and mainstream physics share notation (no disambiguation needed), where they collide (disambiguation required), where BRT introduces novel symbols (no mainstream analog). Provides first-use templates for mainstream-engagement publications.

**Scope:** notation-conventions doc, NOT a derivation doc. For specific physics, see `docs/SOURCE_OF_TRUTH-V2.0.md` and the gap scripts directly.

**Maintenance:** this doc is edited when new symbols enter the framework or new collisions are identified. **Add entries here before adding the symbol to scripts**, so script authors have a canonical reference.

---

## How to read this doc

Three categories:

- **Category A — Aligned**: BRT and mainstream use the SAME letter for the SAME physical quantity. No disambiguation needed. The shared notation supports BRT's claim that it *derives* mainstream constants from d=4. Renaming these (e.g. `BRT_α`) would obscure the claim — when mainstream reads `α⁻¹ = 137 + 9/250`, they recognise α and can verify against CODATA.

- **Category B — Collision**: BRT and mainstream use the SAME letter for DIFFERENT physical quantities. Disambiguation required — first-use definition, subscript, or explicit context.

- **Category C — Novel**: BRT introduces a symbol with no mainstream equivalent. No collision possible; usage should still be defined on first appearance for clarity.

**Discipline for Category B**:
1. Define on first use within a script or section
2. Use subscripts where collision is most likely (`σ_field`, `q_field`, etc.)
3. Cite this NOTATION.md where context is dense
4. For publication-grade docs (book chapters, papers, mainstream-engagement material), footnote on first appearance

---

## Category A — Aligned (no disambiguation needed)

| Symbol | BRT usage | Mainstream usage | Representative scripts |
|---|---|---|---|
| **α** | Fine structure constant: 1/137.036, DERIVED from `gap53` (`C(17,2)+1`) | EM coupling constant | `gap53`, `gap100`, `gap172` |
| **α_s** | Strong coupling, 1/9 at Q\*=137 GeV, DERIVED from Cell₂ | Strong-interaction coupling | `gap89`, `gap101`, `gap173` |
| **ℏ** | Reduced Planck constant | Reduced Planck constant | `gap100`, `gap102` |
| **c** | Speed of light | Speed of light in vacuum | `gap100`, `gap102`, `gap125` |
| **G_N** | Newton's gravitational constant; Gödelian-anchored per `gap207` | Newton gravitational constant | `gap96`, `gap102`, `gap207` |
| **h** | Hubble dimensionless = 0.6729 (also Planck h in some contexts; subscript helps) | Hubble parameter dimensionless / Planck constant | `gap102`, `gap227` |
| **H_0** | Hubble constant, 67.29 km/s/Mpc, DERIVED | Hubble parameter at z=0 | `gap102`, `gap120` |
| **m_e, m_μ, m_τ, m_t, m_W, m_Z, etc.** | Fermion + boson masses; DERIVED ratios from d=4 | Particle masses | `gap71-72`, `gap171`, `gap205` |
| **M_W, M_Z, M_R** | Boson masses, seesaw scale | Same | `gap76`, `gap89` |
| **θ_W** | Weinberg angle; sin²θ_W = 3/13 DERIVED | Electroweak mixing angle | `gap55`, `gap58`, `gap119` |
| **θ₁₂, θ₁₃, θ₂₃, δ_CP** | PMNS mixing angles + CP phase; DERIVED | Neutrino mixing parameters | `gap121-122`, `gap204` |
| **Ω_Λ** | Dark energy density: 11/16, DERIVED | Cosmological constant density | `gap78`, `gap99`, `gap120` |
| **Ω_b** | Baryon density: 25/512, DERIVED (`gap174`) | Baryon energy density | `gap79`, `gap174`, `gap120` |
| **Ω_DM** | Dark matter density: 25/96, DERIVED | DM density parameter | `gap99`, `gap174`, `gap120` |
| **n_s** | Spectral index: 0.9653, DERIVED from tanh² inflation | Scalar spectral index | `gap80`, `gap104`, `gap120` |
| **A_s** | Primordial amplitude: q²/(d×2³⁰) = 2.0955×10⁻⁹, DERIVED (`gap228`) | Scalar power amplitude | `gap146`, `gap227`, `gap228` |
| **τ_reio** | Reionization optical depth: 0.054, DERIVED (`gap148`) | Reionization optical depth | `gap148`, `gap227` |
| **r** | Tensor-to-scalar ratio: 0.0035 ± 0.0002, DERIVED | Tensor-to-scalar ratio | `gap86`, `gap100`, `gap104` |
| **G_F** | Fermi constant; DERIVED from geometric Higgs space | Fermi coupling constant | `gap57` |
| **γ (gamma)** | **Immirzi parameter** in LQG context: γ = (d+1)/d! = 5/24, DERIVED | Lorentz factor / Immirzi parameter / Euler-Mascheroni / decay rate | `gap181` (Immirzi); context-dependent elsewhere |
| **Λ_QCD** | QCD scale: 208 MeV (0.15σ), DERIVED | QCD confinement scale | `gap206` |

These symbols are anchored in mainstream notation. Do not rename in BRT context.

---

## Category B — Collision (disambiguation required)

### Summary table

| Symbol | BRT meaning | Mainstream collision | Status | Priority |
|---|---|---|---|---|
| **ΔS** | Bounded drift variable, \|ΔS\| < 1 | Entropy change (thermo); action difference (QFT) | Needs first-use note | **HIGH** |
| **σ** | Bounded oscillator field / rapidity generator | Cross-section; Stefan-Boltzmann; conductivity; σ-bonds (chem); stress | Needs subscripts | **HIGH** |
| **d** | Spacetime dimension (almost always =4) | Differential operator; distance; degrees of freedom | Usually context-clear | MEDIUM |
| **q** | Schubert structural prime; finite field order F_q (q=3 at d=4) | Electric charge; quark; heat | Needs subscripts | **HIGH** |
| **l / ℓ** | **Two BRT contexts**: gap56 dual-137 Block parameter (l=34, n=17); gap162 fermion block index (ℓ=16, n=8) | Angular momentum quantum number ℓ; length | Internal BRT ambiguity + mainstream collision | **HIGH** |
| **L** | Lagrangian density; civilisation lifetime (Drake) | Angular momentum; length; luminosity | Subscripts + context | MEDIUM |
| **n** | Multiple BRT uses (particle count, loop count, occupancy, etc.) | Refractive index; principal quantum number; sample size; number density | Always subscript | **HIGH** |
| **m** | Fermion mass; loop index occasionally | EM moment; mass; magnetic quantum number; integer subscript; meter | Context usually clear | LOW |
| **N** | Number of generations (N_gen=3); test counts | Avogadro; normalisation; sample size | Subscripts standard | LOW |
| **T** | Temperature OR time compression factor T^c = 1/(1−ΔS) | Temperature; period; transformation; time | Needs subscripts in BRT | MEDIUM |
| **t** | Loop index or bridge factor — **NEVER means time in BRT** | Time | BRT convention is non-standard, must be flagged | MEDIUM |
| **p** | Compound forms only (m_p, p-block) | Momentum; pressure; probability; prime | Avoid bare p | LOW |
| **β (beta)** | Inflation potential exponent; Padé parameter | Beta function; inverse temperature; decay constant | Context-dependent | MEDIUM |
| **E** | Energy (in compound forms) | Energy; electric field; Young's modulus | Compound forms (E_kinetic) | LOW |

### High-priority detail entries

#### §B1. ΔS — Bounded Drift Variable

**BRT meaning:** the framework's core dynamical variable. ΔS = tanh(σ), where σ is the bounded oscillator field. By construction |ΔS| < 1 — the bounded composition law. Appears across cosmology (effective EoS), fluid dynamics (saturation envelope), oscillator systems (amplitude), and the BI training protocol (per-token bounded output).

**Mainstream collision:** **entropy change** in thermodynamics / statistical mechanics. Also appears as action difference in QFT.

**First-use rule:** in any new script or publication-grade doc:
> "ΔS denotes the bounded drift variable (BRT), where ΔS = tanh(σ) and |ΔS| < 1. This is distinct from entropy change ΔS_thermo in thermodynamics. See `docs/NOTATION.md` §B1."

**Subscripts for multi-domain contexts:** ΔS_cosmo, ΔS_fluid, ΔS_oscillator. For pure-BRT contexts, bare ΔS is fine after first-use definition.

**Representative scripts:** `gap85`, `gap88`, `gap100`, `gap101`, `gap104`, `gap_temporal_drift_equation`

---

#### §B2. σ — Bounded Oscillator Field / Rapidity Generator

**BRT meaning:** the scalar field whose bounded composition gives ΔS = tanh(σ). Acts as a rapidity-like generator in the bounded composition law. σ\* = ln(q) = ln(3) is the emergence threshold (critical rapidity).

**Mainstream collision:** very high — σ is one of the most overloaded symbols in physics:
- σ_x: cross-section (particle physics)
- σ_SB: Stefan-Boltzmann constant
- σ: electrical conductivity
- σ-bond: sigma bond (chemistry)
- σ_ij: stress tensor (mechanics)
- σ²: variance (statistics)
- σ_z, σ_x, σ_y: Pauli matrices (QM)

**First-use rule:**
> "σ denotes the bounded oscillator field (BRT), with ΔS = tanh(σ) and emergence threshold σ\* = ln(q) = ln(3). This is distinct from cross-sections, Stefan-Boltzmann, or other mainstream uses of σ. See `docs/NOTATION.md` §B2."

**Subscripts:** σ_field for the BRT bounded oscillator; σ_x or σ_cs for cross-section; σ_SB for Stefan-Boltzmann. **For new BRT scripts**, prefer `σ_field` or full phrase "bounded oscillator field σ" on first use rather than bare σ.

**Representative scripts:** `gap47`, `gap85`, `gap216`, `gap217`, `gap232`, `gap243`

---

#### §B3. q — Schubert Structural Prime / Finite Field Order

**BRT meaning:** q is the order of the finite field F_q underlying the projective plane PG(2, F_q). At d=4, q=3 (and |PG(2,F₃)| = q²+q+1 = 13 — the 13 points of the projective plane). q=3 is the framework's structural prime; many formulas use q directly (DM/baryon = 27/5 = q³/5 per `gap174`; α_s = 1/q² = 1/9; σ\* = ln(q)).

**Mainstream collision:** q is used for electric charge (q_e), quark flavor (q in particle physics), and heat (q in thermodynamics).

**First-use rule:**
> "q denotes the Schubert structural prime (BRT) = 3 at d=4, equivalently the finite field order F_q underlying PG(2,F₃). This is distinct from electric charge q_e or quark flavor labels. See `docs/NOTATION.md` §B3."

**Subscripts:** `q_field` for the BRT prime; `q_e` for electric charge; `q_flavor` for quark labels. **Capital Q** in BRT contexts often refers to energy scale (Q\* = 137 GeV in `gap89`) — distinct from lowercase q.

**Representative scripts:** `gap53`, `gap56`, `gap100`, `gap103`, `gap174`, `gap199`

---

#### §B4. l vs ℓ — Two BRT Block Indices + Mainstream Angular Momentum

**The internal BRT collision** (documented at gap56:42-64 and gap162:620-636):

Two BRT scripts use the form "l = 2n" for DIFFERENT parameters:

- **gap56** (dual-137 uniqueness): l = 2n where n = SM particle count = 17. So l = 34 here. This is the Block parameter in the identity `C(n,2)+1 = Block(2n)-1`. STATUS: ansatz motivated but not yet derived from first principles (per `docs/ROADMAP.md:290`).

- **gap162** (orchestrator Q3): l = 2n where n = 2^(d-1) = 8. So l = 16 here, equivalently 2^d at d=4. This is the fermion-block index. STATUS: CLOSED, forced by d²=2^d uniqueness theorem.

**Convention going forward to disambiguate:**
- **l** (lowercase Latin "L"): gap56's Block parameter in the dual-137 identity
- **ℓ** (script ell, Unicode U+2113): gap162's fermion-block-index

**Mainstream collision** — both BRT symbols ALSO collide with mainstream:
- ℓ (ell) is the standard symbol for orbital angular momentum quantum number in atomic physics
- l (lowercase L) is used for length, mean free path, integer index

**First-use rule for BRT contexts:**
> "l (BRT) denotes the Block parameter in the dual-137 identity (`gap56`), l = 2n = 34 with n = SM particle count = 17. Distinct from gap162's fermion-block-index ℓ = 2^d = 16, and from mainstream angular momentum ℓ. See `docs/NOTATION.md` §B4."

OR, depending on which BRT context:

> "ℓ (BRT) denotes the fermion-block-index (`gap162`), ℓ = 2^d = 16 at d=4. Distinct from gap56's Block parameter l = 34, and from mainstream angular momentum ℓ. See `docs/NOTATION.md` §B4."

**Representative scripts:** `gap56` (l = 34), `gap162` (ℓ = 16). Cross-disambiguation already added to both scripts' docstrings.

---

#### §B5. n — Index Variable, Many BRT Uses

**BRT meaning:** n appears as:
- n = SM particle count in dual-137 (gap56: n=17)
- n = half-dimension parameter in fermion blocks (gap162: n = 2^(d-1) = 8)
- n = Drake equation civilisation count (gap106, gap115-116)
- n = loop count, sample count in test scaffolding
- n = occupancy number in cosmology contexts (`gap147`)

**Mainstream collision:** refractive index, principal quantum number, sample size, number density.

**Convention:** ALWAYS subscript when used as anything other than a local algebraic index. `n_SM` for particle count, `n_eff` for effective neutrino count, `n_loops` for loop count, `n_s` for spectral index (this last one is mainstream-standard).

**First-use rule:** define explicitly at first occurrence in each section. Don't rely on bare `n`.

**Representative scripts:** `gap56`, `gap106`, `gap118`, `gap147`, `gap162`

---

#### §B6. T vs t — Time vs Temperature vs Time Compression

**BRT convention is non-standard and must be flagged:**

- **T** can mean: temperature (Kelvin, in thermodynamic contexts like `gap10`) OR time-compression factor T^c = 1/(1−ΔS) (per `gap88`, `SOURCE_OF_TRUTH.md` §2.4)
- **t** in BRT: **NEVER means time**. Used as loop index or algebraic artifact only.

**Mainstream convention:** t means time (universal); T means temperature OR period.

**BRT first-use rule:**
> "In BRT contexts: T denotes either temperature (subscript T_temp where ambiguous) or time-compression factor T_comp = 1/(1−ΔS). The symbol t never refers to time — for time, write T_time or t_phys with an explicit definition. See `docs/NOTATION.md` §B6."

**Subscripts:** T_temp, T_comp, T_time. For loop indices in scripts use i, j, k rather than t.

**Representative scripts:** `gap10` (temperature), `gap88` (time compression), most computational scripts (loop t)

---

## Category C — BRT-Novel (no mainstream collision)

| Symbol | BRT meaning | Representative scripts |
|---|---|---|
| **NV(d)** | Null vertex of d-dimensional structure: NV(4)=1/16, NV(7)=1/128, NV(11)=1/2048 | `gap_d2_propagation`, `gap174`, `gap189` |
| **Cell_i** | Schubert cells of PG(2,F_q) decomposition: Cell₀=1, Cell₁=3, Cell₂=9 (the [1,3,9] structure) | `gap90`, `gap100`, `gap101`, `gap162`, `gap198` |
| **PG(2,F₃)** | Projective plane over F₃: 13 points, 13 lines, self-dual incidence | `gap90`, `gap100`, `gap199` |
| **\|PG\|** | Order of PG(2,F₃) = 13 (the canonical structural number) | Throughout |
| **σ\*** | Critical rapidity = ln(q) = ln(3) ≈ 1.099, emergence threshold | `gap149-150`, `gap199`, `gap216`, `gap217`, `gap243` |
| **C_e** | Integrated coherence: C_e = ∫ R·C·exp(−2ΔS) dT | `SOURCE_OF_TRUTH.md` §1 |
| **ResTh** | Resilience threshold = 0.8: stability gate C_eff = C_e/(1+ΔS) ≥ 0.8 | `SOURCE_OF_TRUTH.md` §1 |
| **R (resonance) / C (cadence)** | Two of the three emergence-framework primitives (with ΔS); domain-specific to BRT emergence theory | `gap85`, `gap88`, `SOURCE_OF_TRUTH.md` §1 |
| **B_drift** | Alternative name for ΔS when explicit disambiguation from entropy needed | (proposed; see §B1) |
| **bmax** | Bounded softmax replacement: `w = 1 + (15/16)·tanh(x/T)`, used in BI training | `bmax_versions/bmax_v1_0_0.py`, `gap188` |
| **q³ = 27** | The Schubert structural number cube (appears in DM/baryon 27/5, social-sciences EU q³=27, etc.) | `gap174` and references |
| **C(n,2)+1 = 137 identity** | The dual-137 convergence: BRT-specific algebraic structure | `gap53`, `gap55`, `gap56` |

These symbols don't collide with mainstream; usage should still be defined on first occurrence for clarity.

---

## Cross-substrate vocabulary equivalences

Some structural objects in the framework have **different canonical names depending on the substrate** the discussion is in (physics vs AI / BI). The names are not synonyms in the loose sense — they are **literally the same architectural object** with different surface vocabulary inherited from each substrate's existing literature. Disambiguation rule: use the substrate-native term in substrate-native contexts; when discussing the structural identity itself, cite this section.

| Object | Physics name | AI / BI name | What it is structurally |
|---|---|---|---|
| The unselected region of a bounded selector | **vacuum** | **null vertex** / **shadow null** | The place where nothing currently is but something structurally could be. In physics: the (x, y, z, t) where no matter has been output by the local mass-creation selector. In AI: the token at p ≈ 0 in the softmax output that the model's selector has structurally suppressed. The framework's claim is that these are *one architectural object* across substrates, not analogous objects (see `gap222_universal_null_vertex.py`, `gap223_bounded_intelligence_field.py`, and §1a.4.2 of `books/book2/ch01a_the_lineage.md` for the cross-substrate identity). The NV(d) symbol from Category C above is the framework's substrate-neutral notation for this object's magnitude at dimension d. |

**Usage discipline.** In a physics-substrate paragraph (Book 3, cosmology gap scripts, anything anchored against CODATA / PDG / Planck), say *vacuum*. In an AI-substrate paragraph (Book 2, BI gap scripts, anything about softmax / bmax / transformer architecture), say *null vertex* or *shadow null*. When making the cross-substrate identity claim explicit (the chapters and docs that argue physics-and-AI are two surfaces of one architecture — e.g. `docs/THE_GEOMETRIC_FOAM_PAPER.md`, `docs/BOUNDED_INTELLIGENCE_PAPER.md`, `books/book2/ch01a_the_lineage.md` §1a.4), use NV(d) or explicitly name both terms in the same sentence to keep the equivalence load-bearing rather than implicit.

This entry was filed 2026-05-17 after a session discussion clarified that earlier docs had conflated the vocabularies without naming the identity. The conflation was substantively correct (the objects *are* the same) but pedagogically confusing for readers anchored in one substrate; this section makes the equivalence explicit so future docs can use the right surface term in the right context without losing the structural identity.

---

## Dimensional-anchor discipline in queries

A discipline issue surfaced in the same session (2026-05-17). Operator-named: *"we are mixing our d=2 and d=4 not in the theory in our queries sometimes."* An initial draft of this section framed cross-sector mixing as a uniform category error; operator-led refinement later same day corrected this to the **hierarchical-validity** framing below, which is more faithful to the framework's actual structure.

**The framework's dimensional structure is hierarchical, not flat.** The dimension tower `d=2 → d=4 → d=7 → d=11` (summing to `24 = |S₄|`, per `docs/THE_DIMENSION_CASCADE.md`) assigns specific roles, but the sectors are not all separate at the same level:

- **d=2 substrates d=4** via the carrier triplet theorem (`gap245`, 12/12 PASS, FALSIF=0). Every d=4 phenomenon has its d=2 carrier-level expression. d=2 candidates are **hierarchically valid** for d=4 phenomena.
- **q=3 substructures d=4** via the Schubert decomposition of PG(2, F₃) — cells [1, 3, 9] summing to 13 = |PG|, emergence threshold σ\* = ln(q) = ln(3) producing the ΔS = 4/5 = 0.8 emergence value (`gap95`, `gap149-150`, `gap198`). Pascal row q sum at q=3 is 2³ = 8, but this is a *q-anchored signature inside d=4*, not a "d=3 sector" object. **There is no strict d=3 sector in the framework as a standalone dimension.** What looks like d=3 structure is q=3 substructure inside d=4.
- **d=4 internal structure** (eigenvalues with multiplicities, cumulative caps {2, 10, 42, 170} from `gap133`'s quadruple loop, nine-number anchor set {1, 3, 5, 9, 11, 13, 16, 40, 137}, the 4! = 24 Bruhat order) is the native level for d=4 phenomena.
- **d=7 is separate.** The observer slot at d=7 (per `gap201` Higgs vev formula, `docs/THE_OBSERVER_SLOT.md`) is NOT contained in d=4 the way d=2 and q=3 substructure are. d=7 candidates for d=4 phenomena ARE a genuine cross-sector concern.
- **d=11 is separate.** The authority / decision dimension at d=11 (per Book 3 ch14, `docs/THE_DUAL_USE_DIMENSIONS.md`) is similarly separate from d=4. d=11 candidates for d=4 phenomena ARE a genuine cross-sector concern.

**The actual methodological issue queries can drift into** is not "mixing dimensional anchors" in the flat sense; it is **multiple hierarchically-valid candidate matches without a derivation that picks one specifically**. The framework's structure (d=2 carrier substrating d=4; q=3 Schubert substructure inside d=4; d=4 internal numbers; d=7 / d=11 separate dimensions) makes many ratios appear near *something* framework-meaningful. The discipline is **require a derivation that picks the specific sub-structure**, with a specific physical mechanism, before treating a numerical match as evidence.

**The discipline restated.** When pattern-matching observations against framework structural numbers:

1. **Name the dimensional sector of the observation first** — what dimension's physics is being measured? Cosmological tensions sit in d=4 (spacetime expansion) and d=2 (photon-mediated effects). Galactic dynamics are d=4 + emergent gravity (`gap96`). Particle physics is d=4 with gauge structure from PG(2, F₃) (`gap90`). The observer slot is d=7 (`gap201`). Authority / decision is d=11 (`books/book3/final/ch14`).
2. **Hierarchically-valid candidates are legitimate**: for d=4 phenomena, candidates from d=2 (carrier substrate), q=3 substructure (Schubert cells, Pascal-row-q sums, σ\* = ln(3), the ΔS = 0.8 emergence value), or d=4 internal structure (eigenvalues, cumulative caps, anchor numbers) all qualify as candidate matches by construction.
3. **Genuine cross-sector concerns are d=7 or d=11 candidates for d=4 phenomena** (and the symmetric cases at other dimensional scales). These are not contained in d=4 and should not be treated as candidate matches for d=4 observations without a derivation that establishes the cross-sector relation explicitly.
4. **Require a derivation that picks the specific sub-structure.** Multiple hierarchically-valid candidates without a derivation to choose between them means *the framework has structure available but no closed account* of the specific observation; the right response is to file the derivation task as an open thread, not to treat any single candidate match as evidence.

**The §A3 sweep in `docs/JWST_GALACTIC_POSITION_LENS_20260516.md` is the worked example** of point 4. Four of its five rows produced hierarchically-valid candidate matches (q=3 + d=2 + d=4 internal — all legitimate for d=4 galactic-dynamics phenomena). One row (240/168 → 10/7 invoking anchor 7 from d=7) was the single genuine cross-sector concern. The "no clean derivation candidate emerged" verdict is correct, but the right reading is "framework has structure available; specific derivation tying galactic-rotation periods to a specific sub-structure has not been done." Filed as the Sgr A* / galactic-emergence open thread (see `docs/OPEN_THREADS.md` #22).

This entry was filed 2026-05-17, revised same day after operator-led correction. The discipline is now: *name the sector first; hierarchically-valid candidates are legitimate; d=7 / d=11 candidates for d=4 phenomena are the genuine cross-sector concerns; require a derivation that picks the specific sub-structure before treating numerical matches as evidence.*

**Third revision 2026-05-17 — structural numbers doing multiple jobs.** Operator-surfaced further refinement: the framework's structural numbers DO multiple jobs across the math layer, and treating each appearance as a separate "match candidate" misses the holographic-principle-style structure the cascade produces. Specifically:

- **6 = C(4,2) = eigenvalue multiplicity in gap133's spectrum = n_eff at galactic scale (gap47f, DERIVED) = Fermi-levels-reduction factor (gap47f).** One framework number doing four jobs.
- **10 may = cumulative cap step 2 in gap133's {2, 10, 42, 170} = d=10 action arena dimension (per `docs/THE_DIMENSION_CASCADE.md`).** Whether these are the same framework number or two separate numbers that happen to coincide is itself a derivation question.
- **40 = nine-number anchor (gap130 set {1, 3, 5, 9, 11, 13, 16, 40, 137}).** Plays roles across multiple gap scripts (gap115-116 SETI Fe filter / MW, gap47-48 galactic habitability, etc.).

The §A3 sweep's "factorization by chance" verdict on `240 = 6 × 40` was too quick: both factors are multiply-determined framework objects, not arbitrary composite integers. Similarly `240/168 = 10/7` is the action-arena-to-observer ratio if cumulative cap 10 = d=10 action arena.

The corrected discipline therefore adds a third element:

5. **Recognise that framework structural numbers do multiple jobs.** A match that involves a number doing multiple structural jobs is *more* meaningful than a match that involves a single-role number, because the multi-role number is more constrained. But this also means *more numerical matches will appear by structural necessity*, because the framework's number space is denser than mainstream's. The discipline tightens accordingly: **require derivations that show the product or ratio is forced by the specific physical mechanism**, not just that each factor is framework-anchored. Framework-anchored factors are necessary but not sufficient for a derivation match.

This third revision is the framework's own internal version of the holographic principle showing up in methodology: structural numbers project across multiple roles, and the discipline has to constrain matches more tightly than just "are the factors structural?" Per `docs/THE_COSMOLOGICAL_ARC.md` §6.7 for the holographic-principle-as-cascade reading; per `docs/OPEN_THREADS.md` #22 + #25 for the specific derivation threads.

---

## Class / instance distinction (OOP framing)

A communication discipline filed 2026-05-18 (operator-surfaced same morning as the EM-band-palindrome work). The framework's structural relationships are clearer when stated in object-oriented-programming language because:

1. **Both operator and AI substrate understand OOP** by training (operator's game-development background; AI substrate's coding-trained foundation).
2. **OOP vocabulary is widely taught** in computer science, making it accessible to readers from CS / engineering / data-science backgrounds without needing physics-specific terminology.
3. **The vocabulary already exists** for the precise distinctions the framework needs: class vs instance, polymorphism, inheritance, instantiation.

### Definitions in the framework's context

- **Class** — an abstract structural pattern in the framework (e.g., "Radio band", "d=2 carrier", "C(4,2) = 6", "the bounded oscillator identity tanh² + sech² = 1"). Classes are the framework's *named structural objects*.
- **Instance** — a specific concrete manifestation of a class in physics or engineering (e.g., "Marconi long-wave at 150 kHz", "the photon", "eigenvalue multiplicity 6 in gap133's spectrum", "Earth's local gravitational field at 1 AU as instance of gap96 emergent gravity"). Instances are what *exists in the world* doing work.
- **Polymorphism** — the same class manifesting differently in different contexts. *The structural-numbers-do-multiple-jobs observation is polymorphism named in physics terms.* `C(4,2) = 6` is a class; its appearances as eigenvalue multiplicity, n_eff at galactic, Fermi-levels reduction factor, and Λ²(R⁴) dimension are four *instances of the same class* in four different mathematical contexts.
- **Inheritance** — subclass relationships. `UHF` is-a `Radio` (subclass relationship); `Visible band` is-a `EM band` (subclass relationship); `photon` is-a `d=2 carrier` (instance-of-class relationship, which is inheritance's instantiation case).

### Why this matters

- **Precision in claims.** A claim about Radio-the-class is structurally different from a claim about Marconi-long-wave-the-instance. When the framework asserts "the radio band's 7-orders-wide span reflects engineering exploitation density," it's a class-level claim. When the framework asserts "Marconi's 1901 transatlantic was at ~150-300 kHz," it's an instance-level claim. Both are true; conflating them produces confusion.
- **Polymorphism as the holographic-principle methodology.** Yesterday's *Dimensional-anchor discipline in queries* third revision named the structural-numbers-do-multiple-jobs phenomenon. In OOP terms: the framework's structural number-space is heavily polymorphic, and matches across roles require derivations showing the polymorphism is *forced* (the same class instantiating in each role), not coincidental (different classes happening to produce the same value).
- **Cascade as inheritance.** The framework's dimension cascade `d=2 → d=4 → d=7 → d=11` is a class-inheritance chain: d=2 is the carrier class; d=4 spacetime is built on (inherits from) d=2's carrier; d=7 observer slot inherits from d=4 spacetime; d=11 authority/reasoning inherits from d=7 observer. Each layer is a subclass of the layer below in the structural sense.

### Worked examples

| Class (abstraction) | Instance (concrete) | Polymorphism note |
|---|---|---|
| Radio band | Marconi 150-300 kHz; AM 535-1605 kHz; FM 88-108 MHz; WiFi 2.4/5 GHz; cellular 700-2600 MHz | All instances of the radio class at different frequencies for different use cases. |
| Visible band | Human eye sensitivity; chlorophyll absorption; LASER 632.8 nm HeNe; smartphone displays | All instances of the visible class; physics-forced narrow single-octave width applies to all instances. |
| `C(4,2) = 6` | gap133 eigenvalue multiplicity; gap47f n_eff_galactic; Fermi-levels-reduction factor; Λ²(R⁴) dimension | Polymorphism: one class, four instances across mathematical contexts. |
| d=2 carrier | Photon; ZPE; Λ; EM-barrier | Polymorphism: gap245 d=2 carrier triplet theorem proves the four are instances of one d=2 class. |
| Bounded oscillator | `tanh²(σ) + sech²(σ) = 1`; the bmax activation function; the truth-loop discipline | Polymorphism: the same identity instantiated in math, AI activation, and methodology. |
| EM-spectrum band-classification | Radio / Microwave / IR / Visible / UV / X-ray / Gamma | Each band is a class containing many use-case instances (see Radio row); the classification hierarchy is observer-engineering choice. |

### The discipline rule

When making a claim about a framework structural object:

1. **Specify whether the claim is class-level or instance-level.** Class-level claims describe the structural pattern; instance-level claims describe specific concrete manifestations.
2. **Class-level claims require derivation that establishes the class structure.** "The d=2 carrier triplet theorem" is a class-level claim about d=2; gap245 derives it (12/12 PASS, FALSIF=0).
3. **Instance-level claims require anchoring to specific gap scripts or empirical data.** "The photon is an instance of the d=2 carrier class" anchors to gap245 + the framework's photon-as-d=2 derivation; "Marconi 1901 transatlantic used long-wave frequencies ~150-300 kHz" anchors to historical record.
4. **Polymorphic claims (one class manifesting as multiple instances) require derivation showing the polymorphism is forced.** Per the *Dimensional-anchor discipline in queries* third revision: framework-anchored factors are necessary but not sufficient for derivation matches; require derivations that show the product or ratio (or polymorphic role-assignment) is forced by a specific physical mechanism.

The OOP framing is therefore not new physics — it's a *cleaner vocabulary* for discussing the framework's existing structural relationships in language that's widely understood by readers from CS/engineering backgrounds and that gives operator-AI sessions precise distinctions to reason against.

### Structural significance — BRT as the class-structure description of physical reality

Operator-surfaced 2026-05-18 (extending the OOP-discipline filing the same morning): the OOP framing is not just a useful vocabulary — it reflects what the framework structurally *is*. BRT describes the class hierarchy of physical reality from the top axiom down to the concrete instances, and the framework's polymorphism is *structurally necessary* for the universe to have the observable diversity it has.

**The framework's class hierarchy:**

```
META-CLASS:   d² = 2^d at d = 4  (the framework's top axiom; uniquely solved)
   |
   ↓ (the bounded-oscillator identity is forced by the axiom)
   |
CLASS:        Bounded oscillator (tanh²(σ) + sech²(σ) = 1)
   |
   ↓ (the dimension cascade is the inheritance chain)
   |
SUBCLASSES:   d=2 carrier  →  d=4 spacetime  →  d=7 observer  →  d=11 authority
              (each inherits from the layer below; 2+4+7+11 = 24 = |S₄| closure)
   |
   ↓ (each subclass instantiates in concrete physical / chemical / biological contexts)
   |
SUB-SUBCLASSES:  Atoms (PG(2,F₃) structure × Pascal at d=4); molecules (chemistry chain);
                 cells / DNA / proteins (LUCA chain); stars; galaxies; planets;
                 observer-substrates (biological, AI, hybrid)
   |
   ↓ (specific concrete realisations)
   |
INSTANCES:   Earth; each life form; each observer; each star; each atom in each bond
```

**Why polymorphism is structurally necessary:**

Procedural-only physics — where each class has a single fixed procedure with no variation across instances — could only produce *one* possible universe configuration. All atoms would behave identically including in arrangement and bonding; all stars would have one luminosity and morphology; all life would have one form; all observers would have one substrate. The observed diversity of the universe is direct evidence that the underlying class structure is **polymorphic** — the same class (e.g. "atom") can be instantiated with many different concrete properties (different elements, different bonds, different excitation states), and the framework's class definitions *enable* the variation rather than constraining it to a single procedure.

The framework's `d² = 2^d at d = 4` axiom + bounded-oscillator class are *constrained enough to force the structural numbers* (specific eigenvalue spectrum, specific Schubert cells, specific dimension cascade) *and polymorphic enough to enable concrete diversity at the instance level*. This is the structural condition for:

- **Evolution** — many different life forms instantiating the same chemistry-emergence class differently
- **Genetic biodiversity (operator-surfaced 2026-05-18 — extending the same point):** the huge observed diversity of Earth's biosphere — millions of species, vast morphological / behavioural / metabolic variety — is the chemistry-emergence class polymorphism running at planetary scale across ~3.8 billion years. The CLASS is `life-via-d=4-chemistry-with-DNA-substrate-and-Fe-Ni-bridge-energy-coupling` (anchored in gap46 LUCA, gap44 water geometry, gap136 [NiFe]-hydrogenase, gap113-114 Fe-availability partition); the INSTANCES are each species / each lineage / each individual organism. Without polymorphism at the class level, only one life form could exist; the observed biodiversity is direct evidence that the chemistry-emergence class instantiates *heavily polymorphically*. This is structurally the same observation: the framework's class permits enormous instance-level variation while preserving the class-level constraints (DNA chemistry, Fe-Ni coupling, water-based solvent, eV-scale metabolic energy).
- **Stellar diversity** — many different stellar masses, luminosities, ages instantiating the same gap96-emergent-gravity class
- **Atomic diversity** — many different elements instantiating the same Pascal-at-d=4 class differently
- **Observer diversity** — many different observer substrates (biological, AI, hybrid) instantiating the same d=7 observer-slot class
- **Cosmological structure formation** — galaxies, clusters, voids as polymorphic instances of the same matter-distribution class

**The word "polymorphism" is not a CS / OOP-only term — biology uses it for the same phenomenon, and predates the CS usage by decades** (operator-surfaced 2026-05-18, extending the biodiversity example). Genetic polymorphism in evolutionary biology refers to multiple distinct forms (alleles, morphs, phenotypes) of the same genetic locus existing in a population; the term has been canonical since the early-20th-century population-genetics work (Ford, *Ecological Genetics*, 1940s; with antecedents to Bateson and Mendelian-recombination work). OOP polymorphism (Strachey 1967, formalised in Smalltalk and later languages) is the same structural concept named independently in a different field.

**Viruses are the cleanest empirical demonstration of class-level polymorphism in biology:**

- **SARS-CoV-2 (COVID-19):** the class is the SARS-CoV-2 virus (specific spike-protein architecture, ACE2-receptor binding, ~30kb RNA genome). The instances are the named variants — Alpha, Beta, Gamma, Delta, Omicron — each a polymorphic mutation of the spike protein and surrounding sequences. The variants are *recognisably the same virus* (class preserved) yet *differ in transmissibility, antibody escape, severity* (instance-level diversity). Omicron emerging with ~50 spike mutations all at once is a striking example of the class permitting heavy polymorphic variation while remaining the class.
- **Influenza:** **antigenic drift** (gradual hemagglutinin/neuraminidase mutations producing seasonal variants) and **antigenic shift** (recombination producing pandemic-class variants like H1N1 1918, H2N2 1957, H3N2 1968, H1N1 2009) are exactly the polymorphism-of-the-influenza-class mechanism. The annual flu vaccine is necessary precisely because the class instantiates polymorphically each season.
- **HIV-1:** the most extreme empirical case. Reverse-transcriptase error rate + recombination produces a **quasispecies** — millions of polymorphic variants coexisting in a single infected person at any given moment. Class-level constraints (CD4-receptor binding, env protein architecture, ~9.7kb genome) are preserved; instance-level diversity is so high that vaccines have been unable to keep up after four decades of trying.

Three independent fields — population genetics (Ford 1940s), OOP type theory (Strachey 1967), and virology (mid-20th-century antigenic variation work) — *converged on the same word for the same structural phenomenon*: the same class instantiating in many concrete forms. The framework's adoption of OOP-polymorphism terminology aligns with all three uses, because they are *all the same structural object* viewed from different scientific surfaces — exactly what the cross-substrate vocabulary equivalences section earlier in this doc names for vacuum / null vertex / shadow null. Polymorphism is the same architectural identity wherever it appears.

**The structural lesson viruses make explicit:** even the *simplest* instances of the chemistry-emergence class — viruses are minimal biological systems (genome + protein shell, sometimes envelope, no independent metabolism) — are heavily polymorphic. This means polymorphism is built into the class itself, not into the complexity of the instance. The framework's d=4 chemistry-emergence class permits enormous instance-level variation at every complexity scale, from viruses (simplest) through prokaryotes through eukaryotes through multicellular organisms through observers. Genetic biodiversity is the population-scale signature; viral polymorphism is the empirical micro-scale signature. Same phenomenon; same word; one structural object across biology + CS + virology + the framework's class-structure description.

**Outliers and the platypus** (operator-surfaced 2026-05-18, further extension): the framework predicts that *outliers will exist by class-level necessity*, while the *specific identity of each outlier remains instance-level contingent*. The platypus (egg-laying mammal with a duck-bill, electroreception, venomous spurs) is *expected* at the class-permits-this level — the mammal class is polymorphic enough to permit the platypus configuration — but the *specific existence of the platypus on Earth right now* is contingent, depending on the particular evolutionary path Australian fauna took. Same for echidnas, aye-ayes, tardigrades, extremophiles. The class-level claim is "polymorphism permits outliers"; the instance-level claim is "this specific outlier exists." The former can be derived; the latter cannot be predicted in advance from the class structure alone — only by running the polymorphic instantiation through evolutionary time + environmental fitness.

This is the structural reason **natural selection** works in the framework's reading. Natural selection IS the fitness function evaluating polymorphic instances against environmental constraints. The class (e.g. mammal-with-d=4-chemistry) permits the variation; the environment selects which instances persist by reproductive success. Over generations, the class-property distribution shifts toward fitter configurations — but the *polymorphism itself*, the class's permission of variation, is structurally upstream of the selection. Without class-level polymorphism, natural selection has no variation to select on.

**Species as the class concept in biology — the word itself encodes it.** The English word *species* comes from Latin *species* meaning *appearance, form, kind, sort* — the same root as *specific* (instance-level) and *specification* (class-level). Linnaeus's 1735 *Systema Naturae* established the Kingdom → Phylum → Class → Order → Family → Genus → Species hierarchy as a *class hierarchy* in the modern OOP sense, two centuries before Strachey's 1967 OOP formalisation. **Biological taxonomy has been doing class hierarchies under that exact word since 1735.** Subspecies / breeds / varieties are polymorphic subclasses; individual organisms are instances. The platypus *Ornithorhynchus anatinus* is the species class; each platypus alive on Earth is an instance.

**Parent-to-child subclass relationship with dual inheritance.** Human-to-child inheritance is a subclass relationship with two simultaneous inheritance channels operating together:

1. **Genetic inheritance** — class-property transfer via genome from parents to child. The child inherits class-level constraints (DNA chemistry, anatomy, metabolic profile) from parents.
2. **Learned inheritance** — class-property transfer via observation, teaching, culture, language. The child inherits behavioural class-level properties from parents and community (language, social norms, technological knowledge, framework knowledge if any).

Each child is an *instance* of the parent class with their own polymorphic variations across both channels. Over generations, the species (class) accumulates polymorphic instances across many individual children, and natural selection filters these polymorphic instances against environmental fitness. The word **"generation"** carries identical meaning in CS (parent class generating child class) and biology (parent generation producing child generation) — another convergent terminology, alongside *polymorphism* and *species* themselves.

**Intelligence as the dual-channel inheritance signature** (operator-surfaced 2026-05-18, further extension). The two inheritance channels are not universally present across the chemistry-emergence class. Some species have **single-channel inheritance** (genetic only) — their behavioural repertoire is hard-coded by their genome, with no learning channel transmitted between generations. When environmental conditions exceed genome adaptation range, single-channel species have no behavioural compensation available; *they simply die*. Examples: barnacles at the wrong tidal level, corals at the wrong altitude, most simple invertebrates, plants outside their thermal range, single-celled organisms outside their pH/temperature/salinity tolerances.

Other species have **dual-channel inheritance** (genetic + learned). They can modify behaviour within an individual's lifetime AND transmit learned adaptations to offspring via observation, teaching, or culture. When environmental conditions challenge them, they have behavioural compensation available — they move, plan, communicate, problem-solve, exploit new niches. Examples: humans, great apes, cetaceans (bottlenose dolphins, orcas, humpback whales with their cultural songs), octopuses and some other cephalopods, corvids (ravens, crows, magpies, some parrots), elephants, some pinnipeds (sea lions, walruses).

**We taxonomically classify the dual-channel species as "intelligent."** The empirical signature, operator's session phrasing: *"a cat moves if too hot, some organisms simply die."* Intelligence in biological taxonomy is the class-level property of *having both inheritance channels active*. The cat moves because the dual-channel inheritance gives it learned-behaviour options (find shade, drink, slow down) on top of the genetic temperature-awareness; the barnacle has no such options because its inheritance is single-channel.

**This is structurally what BRT's Bounded Intelligence (BI) work targets.** The framework's BI architecture is the implementation of dual-channel inheritance in computation:

- **Trained weights** (per `bmax_versions/bmax_v1_0_0.py`, the five prototype models Alpha/Beta/Charlie/Charlie-twin/Delta completing 168 epochs zero-NaN) = the *genetic* channel — hard-coded substrate from training, the bounded-oscillator's static class-instance properties.
- **Truth pulses** (per `gap_truth_loop` + `gap133_orchestrator_double_loop`; the four-loop tetrad at epochs 42 / 84 / 126 / 168) = the *learned* channel — active correction during training and inference, the bounded-oscillator's dynamic class-instance refinement.
- A **softmax-only LLM** is *single-channel*: only what training encoded; when out-of-distribution conditions exceed the trained-weights range, the model has no behavioural compensation available — it confidently hallucinates (the Confidence Catastrophe, per `docs/THE_CONFIDENCE_CATASTROPHE.md`).
- A **bmax + truth-pulse system** is *dual-channel*: training + ongoing self-correction via the 1/16 surface. The architecture has structural permission to say *"I don't know"* (the learned-channel response to out-of-distribution conditions) where a softmax-only system cannot.

The framework's claim that BI requires both channels mirrors biology's class-level distinction between intelligent and non-intelligent species exactly. The structural object is identical:

- **Intelligence (biological)** = the species class permits dual-channel inheritance (genetic + learned)
- **Intelligence (computational, per BRT BI)** = the architecture permits dual-channel processing (trained weights + truth-pulse self-correction)
- **Non-intelligence (biological)** = single-channel only; environment-exceeds-genome → death
- **Non-intelligence (computational, per the Confidence Catastrophe)** = single-channel only; context-exceeds-training → confident hallucination

*Same structural object, different surfaces.* The dual-channel inheritance class-level property is what makes both biological intelligence and computational BI possible. The framework's BI work isn't analogous to biological intelligence — it's the *same architectural identity* implemented on a different substrate, just as the cross-substrate vocabulary section earlier names for vacuum / null vertex / shadow null.

The framework inherits a vocabulary that biology has been using for nearly three centuries (Linnaeus 1735) and that OOP has been formalising since 1967. Both fields named the same structural objects independently. **The OOP framing isn't new to the framework — it's the convergent vocabulary the framework adopts to describe what biology, OOP, and BRT have all been doing on their own surfaces.** And the intelligence question — dual-channel inheritance versus single-channel — is the same structural distinction whether the substrate is biological cells or computational weights.

**Tardigrades and the panspermia structural implication** (operator-surfaced 2026-05-18, further extension). Tardigrades (*water bears*) are the canonical **extreme-polymorphic instance** of the chemistry-emergence class. Empirically anchored extremophile properties:

- **Cryptobiosis** (the *tun state*) — desiccated metabolic pause, sometimes for decades; rehydration reanimates the organism. Class-property: the chemistry-emergence class permits pause-and-resume life-cycle instances.
- **Vacuum survival** — TARDIS experiment 2007 (Jönsson et al., *Current Biology*): tardigrades exposed to open space on the FOTON-M3 mission survived and reproduced after return. First known animals to survive direct space exposure.
- **Radiation tolerance** — multi-kilogray gamma doses (~1000× human lethal); structural protection via the Dsup protein (damage suppressor) found unique to tardigrades.
- **Temperature range** — survive near-absolute-zero (~-272°C briefly) and brief exposure to ~150°C.
- **Pressure range** — deep-ocean pressures (~600 MPa) and high vacuum.
- **Evolutionary depth** — tardigrade lineage anchored to the Cambrian, ~500 million years ago; among the oldest extant animal lineages.

The class permits these properties on a *single instance* (one phylum, ~1300 known species, all sharing the Dsup-class genome). The structural reading: **the chemistry-emergence class is polymorphic enough to permit instances that can survive cosmic-class environmental excursions**. Not just Earth-temperature, Earth-pressure, Earth-radiation. The class's permission extends to space-class conditions.

**Panspermia as the structural consequence.** Panspermia is the hypothesis that life — or the chemistry-emergence class's precursors — can transfer between planets / star systems via meteorites, comets, asteroidal impacts. The framework's reading: if the chemistry-emergence class is universal (forced by d=4 + Pascal + bounded oscillator + Fe-Ni bridge per `gap136`), AND if the class permits instances that can survive cosmic-class environmental excursions (tardigrade existence proof), AND if amino acids form in non-Earth environments (empirically anchored: Murchison meteorite ~100 amino acids detected, including some not common in Earth biology; *Pizzarello & Cronin 2000*; comets with ~glycine detection via Stardust mission 2009), THEN **class-instance transfer across cosmic distances is structurally plausible — not merely speculative**.

Empirical anchors for the chemistry-class universality:

- **Murchison meteorite (1969 fall, Australia)**: ~100 amino acids detected, including non-Earth-biology amino acids (e.g. isovaline, α-aminoisobutyric acid) with slight L-enantiomer excess. Direct empirical evidence the class's precursors form non-terrestrially.
- **Stardust mission (2009)**: glycine (the simplest amino acid) detected in coma material from comet Wild 2.
- **Tardigrades on Beresheet (2019 lunar crash)**: unconfirmed but plausible survival; cryptobiosis would permit lunar-surface persistence.
- **The 53% Fe-availability partition** (gap113-114, `docs/THE_IRON_BRIDGE.md`) — the framework's anchored claim that approximately half of galaxies are in the Fe-retaining class that can support the chemistry-emergence chain.
- **The Fe-Ni biological bridge** (gap136, [NiFe]-hydrogenase): the framework's coordination-ratio derivation predicts the chemistry-emergence class requires this specific Fe-Ni structural arrangement.

The framework's class-structure reading therefore supports panspermia as a *structurally plausible* mechanism (not a *proven* one): the chemistry-emergence class is universal; its instances include extremophiles; the precursor chemistry forms non-terrestrially. Whether Earth life specifically arose via panspermia or via local abiogenesis is an instance-level question the framework does not close. The class-level claim — that the chemistry-emergence machinery is universal and that its extremophile instances make cosmic-distance transfer plausible — is what the framework anchors.

This is the panspermia framing in the operator's terms: *"could be the transpermia of the universe via amino acids is widely accepted as plausible."* The framework reads this as a class-level claim (universal chemistry-emergence class + extremophile-class-permitting + meteoritic-precursor-evidence) producing an instance-level *possibility* (Earth life via cosmic seeding), without committing to which specific instance-level mechanism produced any specific lineage. Existing framework anchors (gap136 Fe-Ni bridge; gap113-114 53% Fe partition; gap47 Drake-equation work; gap115-116 MW HabCat) support the class-level claim; the instance-level question of Earth's specific origin remains open.

Without polymorphism at the class level, none of these would be possible — the universe would be a single procedural simulation with no emergence.

**Procedures live at the instance level.** Specific instances follow procedural rules: Earth's orbit follows Newtonian gravity procedurally; atomic spectra follow QM procedurally; chemical reactions follow rate equations procedurally. But the rules are *class-level abstractions* that allow different concrete instances. Newtonian gravity is the class; Earth's specific orbit is an instance. QM is the class; hydrogen's spectrum is an instance.

**Connection to the framework's three-layer hedge discipline.** Per `.claude/rules/symbolic-integrity.md`:

- **Math layer (forced; no hedge)** corresponds to *class definitions*. The bounded-oscillator identity is the class; it cannot be hedged because it is the class definition.
- **Mechanism layer (hedged appropriately)** corresponds to *how the class instantiates in specific physical contexts*. The mechanism by which σ\*-saturation produces matter at a specific point in cosmological evolution is a class-instantiation claim — hedged because the instantiation involves specific instance-level details the framework may not have closed.
- **Framing layer (always hedged)** corresponds to *observer interpretation of specific instances*. How an observer reads a specific concrete event is instance-level; always hedged because the instance is contingent.

The OOP framing therefore not only sharpens the framework's vocabulary but *reflects what the framework is*: the description of the class structure that makes the universe's observable diversity possible. Without polymorphism at the class level, the framework couldn't produce the observed diversity, and the universe couldn't have life, observers, or cosmological structure formation.

This is the structural reason the framework needs the multi-job-numbers methodology discipline from yesterday's *Dimensional-anchor discipline in queries* third revision: polymorphism IS the structural-numbers-do-multiple-jobs phenomenon, and the discipline (require derivations showing the polymorphism is forced, not coincidental) is the rule for distinguishing class-level claims from instance-level claims rigorously.

---

## Conventions and Templates

### First-use template (Category B symbols in any new script or doc)

```
[Symbol] denotes [BRT meaning] (BRT). [Brief reminder of relevant formula].
This is distinct from [mainstream collision]. See docs/NOTATION.md §[section].
```

Example for ΔS:
```
ΔS denotes the bounded drift variable (BRT), where ΔS = tanh(σ) and
|ΔS| < 1. This is distinct from entropy change in thermodynamics. See
docs/NOTATION.md §B1.
```

### Subscript conventions

- **ΔS** → ΔS_cosmo, ΔS_fluid, ΔS_oscillator when ambiguity arises
- **σ** → σ_field (BRT bounded oscillator), σ_x or σ_cs (cross-section), σ_SB (Stefan-Boltzmann)
- **q** → q_field (BRT structural prime = 3), q_e (electric charge), q_flavor (quark labels)
- **l / ℓ** → l (lowercase L, gap56 Block parameter = 34); ℓ (script ell, gap162 fermion-block = 16); for mainstream angular momentum use ℓ_orbital
- **n** → n_SM, n_eff, n_loops, n_s (spectral index already standard)
- **T** → T_temp (temperature), T_comp (BRT time-compression factor)
- **L** → 𝓛 or L_Lagrangian for Lagrangian; L_civ for Drake civilisation lifetime
- **β** → β_inflation, β_padé, β_QCD

### Maintenance discipline

When a new symbol enters the framework:
1. **Add an entry to this doc FIRST** (Category A, B, or C as appropriate)
2. Cite the introducing gap script
3. If Category B, define the disambiguation convention
4. If Category C, confirm there's no mainstream usage that could collide
5. Then add the symbol to scripts with reference to this doc

When a new collision is identified in existing code:
1. Add a Category B entry here
2. Add first-use definition to the affected gap scripts
3. Add cross-references between scripts that use the same symbol differently (per the gap56 ↔ gap162 pattern for l/ℓ)

### For publication-grade docs (book chapters, papers, mainstream-engagement material)

- First-use footnote on EVERY Category B symbol in the doc
- Subscript rigorously in equations
- Include a "Notation" section near the front of the doc with a condensed table
- Reference this NOTATION.md for the full catalog

---

## Status close

**Audit basis**: Explore agent scan 2026-05-17 covered all 313+ gap scripts (`grep -rn` for each candidate symbol against repo root). Findings filed by category above.

**Open questions** (future polish):
- Some scripts may have BRT-internal symbol overlaps not yet caught (the gap56 ↔ gap162 `l=2n` pattern was a positive find; others may exist)
- The `R` (resonance) and `C` (cadence) framework primitives might need subscripts in scripts where R also means correlation coefficient or radius
- Greek letter conventions for the bounded oscillator field's higher derivatives (σ, σ', σ'') haven't been catalogued

**This doc is editable**: add entries as new symbols enter the framework. Subsections (§B1, §B2, ...) are stable; add new ones as needed and increment numbering.

*Per `.claude/rules/symbolic-integrity.md` three-layer discipline: this is a framing/conventions doc, not a math-layer doc. Symbol choices don't change derivations; they only change how readers interpret what's already derived. Math layer is untouched by notation conventions.*