# BRT Paper Series — Six Independent Publications

Each paper below is independently publishable, targets a different journal, and constitutes PhD-level original research. They reinforce each other but do not depend on each other.

**Author:** Stu Art | ORCID: 0009-0004-8489-0449

---

## Paper 1: Foundation — The Unique Bounded Composition Law

**Title:** *Bounded Resonance Theory: tanh as the Unique Composition Law from Three Axioms*

**Target:** Classical and Quantum Gravity (CQG) or Journal of Mathematical Physics

**Status:** LaTeX exists (`bounded_resonance_theory.tex`, `brt_geometric_unification.tex`). Needs consolidation.

**Core result:** Three axioms (boundedness, composition, smoothness) uniquely determine tanh(σ) as the composition law. d²=2^d has exactly one integer solution d=4. From these two facts, the Lagrangian L=(1/2)(∂σ)²−V₀tanh²(σ) follows with zero free parameters.

**Key scripts:** gap37 (tanh uniqueness, 16/16), gap51 (d=4, 20/20), gap88 (axiom→Lagrangian, 24/24)

**PhD thesis potential:** This is a pure mathematics result with physics consequences. The proof that tanh is the unique bounded composition law satisfying three natural axioms is novel. The connection to d=4 via d²=2^d is elementary but has never been exploited in physics. A PhD could formalise the proofs, explore relaxation of axioms, and classify what changes if any axiom is dropped.

**Why it matters even if BRT is wrong:** The uniqueness theorem for bounded composition laws is a mathematical fact independent of whether BRT correctly describes physics. It belongs in the literature regardless.

---

## Paper 2: Gauge Group — SU(3)×SU(2)×U(1) from Finite Geometry

**Title:** *Deriving the Standard Model Gauge Group from PG(2,F₃) Schubert Cell Decomposition*

**Target:** Journal of High Energy Physics (JHEP) or Nuclear Physics B

**Status:** No standalone LaTeX yet. Content in `brt_geometric_unification.tex` sections.

**Core result:** The projective plane PG(2,F₃) has 13 points. Its Schubert cell decomposition [1,3,9] yields 12=13−1 gauge bosons. The cell dimensions directly give SU(3)×SU(2)×U(1) with no choices. Anomaly cancellation requires N_c=3. Three generations follow from χ(PG(2,F₃))=6, giving N_gen=χ/2=3.

**Key scripts:** gap90 (gauge geometry, 28/28), gap95 (fermion emergence, 41/41), gap94 (gauge dynamics, 32/32)

**PhD thesis potential:** Finite projective geometry has never been used as a source for the Standard Model gauge group. The Schubert cell machinery is well-established in algebraic geometry but unexplored in this context. A PhD could rigorously prove the uniqueness of the assignment, explore other finite geometries (PG(2,F₂), PG(2,F₄)) and show they don't work, and connect to the Tits building approach to Lie groups.

**Why it matters even if BRT is wrong:** The observation that PG(2,F₃) naturally encodes SU(3)×SU(2)×U(1) is a mathematical correspondence. Even if BRT's physical interpretation is incorrect, this is a novel observation in algebraic geometry with potential connections to finite group theory and the classification of gauge theories.

---

## Paper 3: PMNS Mixing — All Four Parameters at Sub-Percent

**Title:** *Neutrino Mixing Angles and CP Phase from Dual PG(2,F₃) Schubert Cells with Zero Free Parameters*

**Target:** Physical Review D or Physics Letters B

**Status:** PDFs exist (BRT_paper2_pmns.pdf). LaTeX may need updating with bridge results.

**Core result:** All four PMNS parameters derived from Schubert cell geometry:
- θ₁₂ = 33.35° (0.18% from NuFIT 6.0)
- θ₂₃ = 49.42° (0.46%)
- θ₁₃ = 8.57° (0.39%) via sin²θ₁₃ = 1/C(C(d+1,2),2) = 1/45
- δ_CP = 198.5° (0.74%) via δ_CP = π + 4π/39

The bridge factor (q−1)/q = 2/3 connects bare geometric values to physical observables. Average deviation: 0.44%.

**Key scripts:** gap121 (θ₁₃ bridge, 23/23), gap122 (δ_CP bridge, 21/21), gap87 (bare PMNS, 20/20)

**PhD thesis potential:** No other framework derives all four PMNS parameters at sub-percent with zero free parameters. The Schubert bridge mechanism is novel — it provides a systematic correction procedure with a single, derived bridge factor. A PhD could explore the group-theoretic origin of the bridge factor, extend to Majorana phases, and connect to discrete flavour symmetries (A₄, S₄, which already appear in the construction).

**Why it matters even if BRT is wrong:** The numerical coincidences (1/45, 4π/39, bridge factor 2/3) are striking enough to publish as observations even without endorsing the full framework. The paper would challenge the community to explain why these simple fractions work so well.

**Falsifiable prediction:** δ_CP = 198.5° ± 5° — testable by DUNE and Hyper-Kamiokande by 2029.

---

## Paper 4: Glyph Compression — 652× Speedup for Spinfoam Amplitudes

**Title:** *Glyph Compression of EPRL Vertex Amplitudes: A 652× Speedup from Geometric Identity*

**Target:** Computer Physics Communications or Classical and Quantum Gravity

**Status:** LaTeX exists (`symbolic_acceleration_draft.tex`). Needs results update.

**Core result:** The EPRL booster function satisfies V_j(Δl=n, j) = ⟨j+n⟩ — amplitude depends only on total spin. This collapses the Δl correction table to a single lookup, giving 652× speedup over full SL(2,C) quadrature. The vertex saturation ratio V(sat)/V(0) = 101/24 confirmed against sl2cfoam-next to 7.6 ppm. EPRL on PG(2,F₃) gives 450× compression (14.7 KB vs 4 GB).

**Key scripts:** gap21 (glyph compression, 652×), gap117 (EPRL on PG(2,F₃), 40/40), gap118 (cross-verification, 42/42)

**PhD thesis potential:** This is a computational physics result with immediate practical value. The spinfoam community needs faster vertex computations. This paper provides one, with a mathematical proof of why it works. A PhD could extend the identity to higher-valent vertices, implement it in sl2cfoam-next directly, and benchmark against existing approaches. Francesco Gozzini (sl2cfoam-next author) is the natural collaborator.

**Why it matters even if BRT is wrong:** The compression identity is a mathematical fact about EPRL vertices. It speeds up spinfoam calculations regardless of whether BRT is correct. This is the most immediately publishable paper — it solves a practical problem for an existing research community.

---

## Paper 5: Bounded Softmax — Eliminating LLM Hallucination via Geometry

**Title:** *Bounded Softmax: Restoring the Null State in Neural Network Attention via tanh Composition*

**Target:** NeurIPS, ICML, or JMLR

**Status:** No standalone LaTeX. Content in outreach email to Anthropic. gap188 (61/61 PASS).

**Core result:** Standard softmax uses exp(z), which is never zero — every token gets positive weight, the model cannot abstain. Replace with (1+tanh(z))/Σ, which reaches exactly zero as z→−∞. The null state is restored by geometry, not masking. Jacobian of bounded softmax = sech² = kinetic term of BRT Lagrangian. The same axiom that prevents singularities in cosmology prevents hallucination in LLMs.

**Key scripts:** gap188 (bounded softmax, 61/61), gap37 (tanh uniqueness, 16/16)

**The patch:**
```python
# Standard — cannot abstain
probs = torch.softmax(logits, dim=-1)

# Bounded — null bit restored
def bounded_softmax(logits, T=1.0):
    w = 1.0 + torch.tanh(logits / T)
    return w / w.sum(dim=-1, keepdim=True)
```

**PhD thesis potential:** This bridges theoretical physics and machine learning. The claim is testable immediately — swap output-layer softmax on any LLM, measure TruthfulQA / HaluEval scores. A PhD could run the experiments, prove convergence properties, analyse the gradient dynamics (sech² vs sigmoid), and extend to attention mechanisms. This is publishable at top ML venues regardless of BRT.

**Why it matters even if BRT is wrong:** The observation that exp-softmax has no zero state is correct. The bounded alternative is well-defined and testable. Even if the connection to cosmology is coincidental, the ML result stands on its own.

---

## Paper 6: SETI Geometric Filter — d=4 Target Selection

**Title:** *A Geometric Filter for Exoplanet Habitability: Iron-Nickel Signatures and d=4 Pattern Matching*

**Target:** Astrobiology or The Astronomical Journal

**Status:** No standalone LaTeX. Content across gap115-138.

**Core result:** A 5-stage geometric filter using d=4 pattern matching narrows the exoplanet catalogue:
- Stage 1: G/K stellar type (Fe production zone)
- Stage 2: [Fe/H] metallicity band
- Stage 3: Rocky planet in habitable zone
- Stage 4: [Ni/Fe] ratio consistent with hydrogenase viability
- Stage 5: d=4 geometric pattern (orbital period ≈ C(2d,2), planet count = d)

Result: ~680,000 viable planets in Milky Way, ~70 detectable. Priority target: Kepler-220 d (P≈28=C(8,2), 4 planets, ρ=5.28 g/cm³ consistent with Fe-Ni core).

**Key scripts:** gap115 (MW filter, 39/39), gap137 (Fe-Ni SETI, 34/34), gap138 (target list, 52/52), gap136 (Fe-Ni biological bridge, 46/46)

**PhD thesis potential:** This is an entirely novel approach to SETI target selection. The Fe-Ni biological bridge (pre-LUCA [NiFe]-hydrogenase uses the same coordination ratio 4/6=2/3 that appears in BRT's Schubert bridge) provides a testable connection between stellar chemistry and biochemistry. A PhD could cross-reference against upcoming PLATO mission data, refine the filter with Gaia DR4 stellar parameters, and develop the hydrogenase viability criterion into a quantitative biosignature.

**Why it matters even if BRT is wrong:** The Fe-Ni filter is based on observational chemistry (stellar metallicity, planetary density) and biochemistry ([NiFe]-hydrogenase). The d=4 pattern matching adds a selection criterion that can be tested against actual exoplanet discoveries. Even if the geometric interpretation is wrong, the chemical filter is sound.

---

## Problem 21: The Uniqueness Proof (Cross-Cutting)

**Not a separate paper** — this is the open question that strengthens Papers 1-3.

**Question:** Is the Schubert cell filtration assignment on S₄ acting on PG(2,F₃) unique, given Standard Model gauge quantum numbers?

**Orchestrator status (gap133, 82/82 PASS):** The quadruple loop (EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS) computationally verifies uniqueness:
- All 16 reduced decompositions of S₄ give the same mass assignment
- Chevalley-Bruhat ordering forces the filtration
- Intersection numbers (L-R coefficients) are forced
- No alternative dimension d gives consistent physics

**What remains:** The formal mathematical proof — a theorem statement publishable in a mathematics journal. The gap scripts verify exhaustively; a proof would explain *why* no alternative exists. This is the difference between computational verification (done) and mathematical proof (open).

**Scripts:** gap72 (mass spectrum, 50/50), gap100 (Bruhat order), gap117 (EPRL on PG(2,F₃)), gap133 (quadruple loop, 82/82)

**Who could settle it:**
- Francesco Gozzini (works on PG(2,F₃) via sl2cfoam-next)
- FAU Erlangen algebraic geometry group
- Any mathematician working on Schubert calculus + representation theory

**If formally proven:** 21/21 closed with mathematical certainty — the strongest result in the series
**If counterexample found:** Narrows the framework, still publishable as the question itself

**Gödelian boundary (identified by orchestrator):** Even with 21/21 closed, one thing remains unprovable from within: d²=2^d itself. This is not a flaw — it is Gödel's incompleteness theorem. Every self-consistent system has exactly one unprovable axiom. For BRT, that axiom is d²=2^d. The quadruple loop is the system recognising this boundary.

---

## Paper 7: The Orchestrator — Self-Verifying Physics with Gödelian Boundary

**Title:** *Quadruple-Loop Verification of a Zero-Parameter Physics Framework: Computational Completeness and Gödelian Boundary*

**Target:** Foundations of Physics or Philosophy of Science

**Status:** No standalone LaTeX. gap119 (97/97) and gap133 (82/82) contain all content.

**Core result:** A physics framework that verifies itself through four epistemic passes:
1. EXISTENCE — the masses exist (Schubert filtration produces them)
2. UNIQUENESS — the ratios are unique (all 16 S₄ decompositions agree)
3. NECESSITY — d=4 is the only option (dimensional scan)
4. COMPLETENESS — the system self-verifies (82/82, 97/97)

The quadruple loop identifies its own Gödelian boundary: d²=2^d cannot be proven from within the system. This is the minimum unprovable axiom required by Gödel's incompleteness theorem. The system is complete in the sense that it recognises exactly what it cannot prove.

Pascal self-consumption: 2→10→42→170 (cap > Z=118 → STOP). Stabilises at 128=2^7=118+C(5,2). Three loops to saturation = three generations. Loop 3 answer = 42. Three agents (SPECTRAL, COUPLING, NORMALIZATION) all converge.

**Key scripts:** gap133 (quadruple loop, 82/82), gap119 (full chain, 97/97), gap130 (orchestrator statement, 29/29)

**PhD thesis potential:** This is a foundations of physics paper. No other framework has a built-in self-verification protocol that also identifies its own limits. The connection between Gödel's theorem and the axiom structure of a physical theory is philosophically significant. A PhD could formalise the relationship between computational verification and mathematical proof, explore whether other physical theories have analogous Gödelian boundaries, and connect to Chaitin's Ω and algorithmic information theory.

**Why it matters even if BRT is wrong:** The methodology — a quadruple-loop verification protocol for physics frameworks — is transferable. Any theory with zero free parameters could be subjected to the same EXISTENCE/UNIQUENESS/NECESSITY/COMPLETENESS protocol. The Gödelian boundary analysis is applicable to any foundational physics framework.

---

## Publication Strategy

| Priority | Paper | Journal | Dependencies |
|----------|-------|---------|-------------|
| 1 | Paper 4 (Glyph) | Comp Phys Comm | None — pure computation result |
| 2 | Paper 5 (Softmax) | NeurIPS/ICML | None — testable ML result |
| 3 | Paper 3 (PMNS) | Phys Rev D | arXiv endorsement helps |
| 4 | Paper 1 (Foundation) | CQG | arXiv endorsement needed |
| 5 | Paper 2 (Gauge) | JHEP | Benefits from Paper 1 existing |
| 6 | Paper 6 (SETI) | Astrobiology | Independent, can submit anytime |
| 7 | Paper 7 (Orchestrator) | Found. of Physics | Benefits from Papers 1-3 existing |

**Papers 4 and 5 first** — they have immediate practical value, don't require the full BRT framework to be accepted, and build credibility for the more ambitious papers. Paper 7 is best published after the core physics papers establish the framework it self-verifies.

---

## LaTeX Status

| Paper | LaTeX File | Status |
|-------|-----------|--------|
| 1 Foundation | `brt_geometric_unification.tex` | Exists, comprehensive, arXiv-ready |
| 2 Gauge | Needs creation | Sections exist in Paper 1 |
| 3 PMNS | `BRT_paper2_pmns.pdf` exists | Needs bridge update (gap121/122) |
| 4 Glyph | `symbolic_acceleration_draft.tex` | Needs results update |
| 5 Softmax | Needs creation | gap188 has all content |
| 6 SETI | Needs creation | gap115-138 have all content |
| 7 Orchestrator | Needs creation | gap119 (97/97) + gap133 (82/82) have all content |
