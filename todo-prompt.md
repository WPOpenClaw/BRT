Context
The current manuscript (bounded_resonance_theory.tex, 1040 lines) presents BRT as a grand unified framework spanning cosmology, atomic physics, nuclear physics, particle physics, biology, and emergence. The user wants to extract a focused, referee-grade cosmology paper targeting CQG (Classical and Quantum Gravity), while preserving all existing work in a supplementary file for future companion papers.
Core narrative: "An LQC-motivated integrated correction with an IR scale near H_0 gives O(1-10%) effects at high z while being invisible at low z."
Two conceptual entities: "BRT the framework" (future papers) vs. "BRT the cosmology result" (this paper).

Files to Create/Modify
FileActionbounded_resonance_theory.texRestructure into CQG-focused cosmology paperbrt_supplementary.texNEW: All trimmed content preserved here (nothing lost)SOURCE_OF_TRUTH.mdNo changes needed

Step 1: Create brt_supplementary.tex (preservation file)
Before any trimming, copy all content that will be removed into a supplementary file. This ensures nothing is lost. Contents:

Full Primitives Framework (R, C, ΔS definitions, emergent mass, shell density, C_e, Φ_hybrid) - lines 68-87
Full Notation Table with all symbols - lines 88-119
Coherence-Sector Mass & C_e Threshold (+ figure) - lines 306-358
Contextual Realizations of ΔS table (all domains) - lines 360-393
Definition of σ Across Domains - lines 459-461
Micro-dynamics of R and C from LQG - lines 462-463
Effective Metric g_μν derivation - lines 465-472
Atomic Physics section (NIST, worked examples) - lines 638-660
Nuclear Physics section (AME 2020, worked examples) - lines 662-677
Planck-Scale Regularization - lines 882-883
Full Predictions Table (including atomic/emergence) - lines 895-911
Full Model Status by Domain Table - lines 913-933
NICER M-R Figure + Worked Example - lines 789-853
Cluster Offsets Bar Chart Figure - lines 732-768

Header note: "Supplementary material for future companion papers. See companion app at github.com/WPOpenClaw/BRT for interactive explorations."

Step 2: Restructure bounded_resonance_theory.tex
New Paper Structure (~770 lines, ~16 pages)
Title (EDIT)

Current: "Bounded Resonance Theory: A Minimal Wave-Based Framework for Physics, Cosmology, and Emergence"
New: "Integrated LQC Holonomy Corrections as an Effective Cosmological IR Scale: Constraints from H(z) and JWST High-Redshift Data"
Update arXiv metadata: drop hep-th, keep gr-qc + astro-ph.CO
Update comments line to match new scope

Abstract (REWRITE ~12 lines)
Focus exclusively on:

LQC Friedmann equation → sech²σ = 1 - ρ/ρ_c identification
Integrated rapidity σ(z) with IR scale M* ≈ 5.8 ℏH_0
Padé[1,1] mapping, constrained by 34 H(z) measurements (Δχ² = -0.04)
d_L deviations < 0.02% at z < 2; 5% corrections at z > 10 (JWST)
Phenomenological bridging to galactic/cluster scales (γ = 0.14)
Black hole singularity regularization via ΔS < 1

Remove: All references to R, C, emergence, coherence threshold, companion app
Section 1: Introduction (REWRITE ~45 lines)

Open with LQC context (holonomy corrections, quantum bounce)
The amplitude problem (single-point correction ~10⁻⁶¹ too small)
Integrated accumulation along photon geodesic → effective IR scale
What this paper does (derivation, constraints, extensions)
Brief roadmap

Remove: "Modern physics is highly successful yet fragmented", all R/C/emergence language
Section 2: Theoretical Framework (~230 lines)

2.1 LQC Holonomy Identification (KEEP, ~50 lines)

Core identity: sech²σ = 1 - ρ/ρ_c → ΔS = tanh(σ)
Theory flow figure (KEEP)
Trimmed notation table (only cosmological symbols: σ, ΔS, M*, A, α, β, E(z), Ωm, ΩΛ, δ, γ, z_form)
Remove: Primitives subsection (R, C), emergent mass, shell density, C_e, Φ_hybrid


2.2 Integrated Rapidity and IR Scale (KEEP AS-IS, ~140 lines) — the crown jewel

Amplitude problem (3 accumulation scenarios)
σ(z) integral (Eq. sigma_integral)
M* ≈ 5.8 ℏH_0 (Eq. M_star)
Padé mapping + Taylor matching
ΔS(z) comparison figure (KEEP)
Remaining open problem paragraph


2.3 Physical Interpretation of Bounded Drift (KEEP, move from 2.6, ~15 lines)

What ΔS means physically
T^c and m_κ² as derived quantities
Edit: Remove "different physical domains populate..." → focus on cosmological regime


2.4 Time Compression and Singularity Regularization (TRIM, ~25 lines)

T^c = 1/(1-ΔS), finiteness
Time compression figure with annotated regimes (KEEP)
Remove: coherence-sector mass discussion



Section 3: Observational Constraints (~120 lines)

3.1 Data and Methodology (REWRITE ~8 lines)

Only: CC H(z), BAO, Pantheon+ bound, JWST
Remove: NIST, AME 2020, PDG, QGP, DNA/LUCA


3.2 H(z) Constraint Analysis (KEEP AS-IS, ~110 lines) — referee-grade

Explicit likelihood, grid search, Δχ² = -0.04
d_L deviation table (KEEP)
Parameter constraint figure (KEEP)
JWST mass correction
Key finding paragraph



Section 4: High-Redshift Predictions (KEEP+EXPAND, ~25 lines)

H_BRT(z) and d_L^BRT(z) derivation
JWST mass correction M_true = M_inferred × (1-ΔS)
Consolidate JWST data discussion from Section 3.2

Section 5: Phenomenological Extensions (~135 lines)
Opening paragraph: "The following extensions connect the cosmological correction to local astrophysical systems. The bridging formula is phenomenological: motivated by holonomy curvature dependence but not derived from first principles."

5.1 Curvature-Dependent Bridging (KEEP, ~60 lines)

σ_local = σ_cosmo × (1+δ)^γ, γ = 0.14
Physical motivation, predictions table, sensitivity
Status: Phenomenological


5.2 Galactic Dynamics (TRIM, ~25 lines)

V_BRT formula + SPARC figure
Status: Phenomenological (k free, ΔS bridged)


5.3 Cluster Mergers (TRIM, ~25 lines)

Bullet Cluster worked example (condensed)
Remove cluster offsets bar chart → supplementary
Status: Partially derived (ΔS from bridging, mechanism qualitative)


5.4 Black Holes (KEEP, ~15 lines)

BH interior figure with honest caption (KEEP)
Status: Partially derived (pending full interior ODE)


5.5 Neutron Stars (TRIM to ~10 lines)

Brief paragraph only, remove figure → supplementary
Status: Phenomenological (P free)



Section 6: Predictions (EDIT, ~20 lines)
Keep: JWST mass corrections, d_L at LSST precision, CMB low-ℓ suppression, GW echoes
Remove: "No stable Z > 118", coherence thresholds, non-thermal Hawking spectrum
Section 7: Comparison and Related Work (MERGE+EDIT, ~25 lines)

MOND: one paragraph (soften language, see below)
LQC cosmology literature: one paragraph (Ashtekar-Singh review, effective LQC)
UV/IR mixing: Cohen-Kaplan-Nelson reference
Emergent gravity: brief mention

Section 8: Limitations (EDIT, ~15 lines)
Focus on: M* not derived, γ not derived, k/P free, grid search only (no MCMC yet)
Section 9: Discussion & Future Work (EDIT, ~30 lines)

Three closed gaps (σ(z) derivation, data constraints, scale bridging)
Open problems: derive M*, derive γ, MCMC Pantheon+/DESI, CMB fitting
New "Outlook" subsection (~3 sentences): "Realizations of ΔS in atomic, nuclear, and other domains share the tanh(σ) bound but use independently fitted parameters. These applications will be developed in companion work."

Section 10: Conclusion (REWRITE, ~20 lines)
Focus: integrated rapidity → IR scale → constraints → invisible at low-z → 5% at high-z → bridging → open problems
Methods + Appendix + Bibliography (~55 lines)

Methods: trim to cosmological data sources only
Appendix A: keep (all 3 scripts are cosmological)
Bibliography: add LQC review papers, remove AME/bio references


Step 3: Language Changes
Soften dark matter claims

"BRT reproduces lensing offsets via differential coherence disruption" → "BRT offers an alternative effective description of lensing offsets"
"BRT matches observations using baryonic mass only" → "BRT rotation curve using baryonic mass with drift-enhanced effective potential"
"BRT matches or exceeds MOND" → "BRT provides an alternative effective description that connects galactic dynamics with cluster and cosmological scales"
"unifies galactic dynamics with cluster lensing, and strong-field gravity" → "provides a framework that connects galactic, cluster, and strong-field regimes through curvature-dependent drift"

Add honesty labels
Each phenomenological section gets an explicit status paragraph:

Sec 2.1-2.2: "Status: Derived" (from LQG Friedmann equation)
Sec 3.2: "Status: Data-constrained"
Sec 5.1: "Status: Phenomenological" (motivated by holonomy scaling)
Sec 5.2-5.3: "Status: Phenomenological / Partially bridged"
Sec 5.4: "Status: Partially derived" (pending ODE solution)

Remove grand-unification language

Remove/replace: "all physical systems can be described", "emergence occurs when", "BRT takes a different approach", "three primitives"
Replace "framework for understanding" → "effective modification of"
Minimize R, C language — the CQG paper is about σ, ΔS, M* and standard cosmological variables


Step 4: Implementation Sequence

Create brt_supplementary.tex — extract all content to be trimmed, with proper structure and cross-references
Copy current tex as backup — cp bounded_resonance_theory.tex bounded_resonance_theory_full.tex
Title + metadata — update title, arXiv comments, date
Abstract — complete rewrite
Introduction — complete rewrite
Section 2 — remove Primitives/C_e/metric/micro-dynamics, reorder remaining subsections, trim notation table
Section 3 — trim methodology, keep constraints as-is
Section 4 — promote high-z to full section
Section 5 — reorganize phenomenological extensions with honesty labels
Sections 6-10 — trim predictions, merge MOND/related work, edit limitations/discussion/conclusion
Methods + bibliography — trim, add LQC references
Language pass — soften DM claims, add status labels, remove R/C language
Consistency pass — renumber sections/equations/figures, update \ref and \cite
Compile and verify — pdflatex twice for TOC/references


Verification

pdflatex bounded_resonance_theory.tex compiles without errors (run twice)
All \ref{} and \cite{} resolve (no "??" in output)
Figures render correctly (ΔS(z), time compression, theory flow, constraint region, SPARC, BH interior)
The supplementary file compiles independently
The backup bounded_resonance_theory_full.tex preserves the original
No content is permanently deleted — everything trimmed is in supplementary
Read the final PDF end-to-end: does every section serve the cosmology narrative?
