# Appendix E — Glossary

> Key terms and notation used throughout this book, in
> alphabetical order.
>
> **Scope:** this glossary defines all technical terms used in
> BRT. Each term has a unique meaning within the framework. When
> a term is used in a way that diverges from its mainstream
> physics usage, the BRT-specific meaning is given here.
>
> **Units:** unless otherwise stated, natural units (ℏ = c = 1)
> are used throughout. Where SI units appear (e.g. H₀ in km/s/Mpc,
> [Fe/H] in dex, T_CMB in K), they are noted explicitly.
>
> **Cross-references:** many entries depend on the **nine canonical
> numbers** {1, 3, 5, 9, 11, 13, 16, 40, 137}. See **Appendix B**
> for their derivation and roles. The Schubert decomposition
> [1, 3, 9] underpinning the gauge-structure entries is in
> **Appendix C**.

## Numbers and symbols

**1/16 (the null vertex at d=4).** The geometrically excluded
fraction of the d=4 state space. NV(4) = 1/2⁴ = 1/16. The
operational bound (15/16) is the complement: what an observer
can access. Appears in cosmological tensions, AI bounded
intelligence, and the observer's irreducible gap.

**1/α (fine-structure constant).** BRT prediction:
1/α = 137 + 1/28 = 137.0357 (2.1 ppm from CODATA). The
integer 137 is C(17, 2) + 1; the 1/28 correction is C(2d, 2)
with d=4 (Appendix B).

**53% resonance.** The saturation threshold of the bounded
oscillator at q=3 with Schubert weighting. Appears at nine
independent measurements in a 0.67% band (Chapter 10). The
clustering is descriptively tight; not framed as a null-hypothesis
probability (see preface §2.5). See `gap113_53_percent_universal.py`.

## B

**Bekenstein factor.** The 1/4 in S_BH = A/(4 l_Pl²). In BRT,
identified with NV(2) = 1/2² = 1/4 (Chapter 12, Appendix C).

**bmax.** Bounded softmax. The standard softmax replaced with a
tanh-based bounded variant. Used in the five trained BI models
(Alpha, Beta, Charlie, Charlie-twin, Delta) to prevent P → 1
hallucination.

**Bounded oscillator.** The geometric structure satisfying
tanh²(σ) + sech²(σ) = 1 with |ΔS| < 1. The bounded composition
law of BRT (Chapter 2).

**Bounded Friedmann equation.** H² = (8πG/3) ρ sech²(σ). The
sech² factor prevents singularities and produces a bounce at
ρ_c = 0.41 ρ_Pl (gap29).

**bridge factor.** (q-1)/q = 2/3 at q=3. The universal sub-leading
correction in PMNS, CKM, neutrino mass, and biological
hydrogenase.

**BRT.** Bounded Resonance Theory. The framework derived from
the axiom d² = 2^d at d=4.

## C

**Cell₀, Cell₁, Cell₂.** The Schubert cells of PG(2, F₃) of
sizes 1, 3, 9. They host U(1), SU(2), and SU(3) respectively
(Chapter 3, Appendix C).

**CLOSED_PROBLEMS registry.** `docs/CLOSED_PROBLEMS.md` —
machine-readable registry of every BRT-closed tension. Read
by `scripts/verify_no_hedging.py` Pass 3, which fails any
document that frames a closed problem as open without citing
the derivation. Initial entries: Hubble tension, σ₈/S₈
tension, ΛCDM/MOND, Cold Spot, low quadrupole, JADES early
galaxies.

**CODATA.** Committee on Data of the International Science
Council. Reference source for fundamental physical constants
(1/α, R_p, etc.).

**Cold Spot.** A −150 ± 20 μK temperature decrement in the
CMB at galactic coordinates (l, b) = (209°, −57°), aligned
with the Eridanus Supervoid. Discovered by Vielva 2004 and
Cruz 2005. BRT derives ΔT = (2^d − 1) / d_carrier × −20 =
15/2 × −20 = −150 μK exact (gap237). The supervoid density
ratio ceiling is (4/3)^(5/2) = 32√3/27 ≈ 2.053 (gap243),
matched by JADES DR5 at 1.99 (gap239). See Chapter 6 §4,
Chapter 7 §9, Chapter 9 §9.8.

**Compound null vertex.** NV(4) × NV(7) = 143/2048 ≈ 6.98%.
Used for the temporal-projection signature (Chapter 5).

## D

**d=2.** Carrier dimension. The mediator — light, EM, gauge
fields, the photon shell. The unique dimension whose role is to
propagate *between* d=4 matter, d=7 observers, and d=11 events.
Source of all "three names for one object" structures (Appendix H).

**d=4.** Spacetime dimension. The unique non-trivial solution
to d² = 2^d.

**d=7.** Observer dimension. d=4 + q at q=3. Where measurement
happens.

**d=11.** Authority dimension. d=4 + d=7. Consistency layer.

**d=2 carrier triplet theorem.** Structural theorem of the
dimension tower (Appendix H): every "three names for one object"
triplet in BRT has the d=2 carrier as its unifier. d=4 splits
into Pascal states (fails singleton); d=7 splits into observer
populations (fails singleton); d=11 is the transient act (fails
multi-faced); only d=2 — the mediator — satisfies singleton ∧
multi-faced ∧ coherent. Seven verified instances (ZPE/Λ/EM-barrier,
three classes of infinity, Cold Spot triplet, photon as carrier,
σ as rapidity, polarisation reconciliation, U(1)×SU(2)×SU(3) as
Schubert cells [1, 3, 9]); four counter-examples correctly
excluded; cascade extension into matter through quark colour and
generations until composition averages it out.

**ΔS.** The bounded oscillator's coordinate, |ΔS| < 1. Related
to σ by ΔS = tanh(σ).

**ΔS\* = 0.800.** The emergence threshold. tanh(ln 3) = 4/5 = 0.8
exactly.

**DERIVED.** A status label indicating that a claim follows from
the axiom with zero free parameters. Contrasted with
EXPLORATORY.

**Dimensional ladder.** 2 + 4 + 7 + 11 = 24 = |S₄|. Chapter 1.

## E

**EM→mass transition.** The emergence event where fermions
appear, gravity arrives, and the universe transitions from
EM-only to matter-dominated. At σ = σ* = ln(3) (Chapter 6).

**EXPLORATORY.** A status label indicating that a claim is
hypothetical or speculative — the structural form is plausible
but full quantitative derivation is incomplete.

## F

**F₃.** The finite field with three elements {0, 1, 2} under
arithmetic mod 3. The field over which PG(2, F₃) is defined.

**Four-gate protocol.** The verification framework: Geometry,
Reality, Language, Consistency. Shipped as the `bi-physics`
Claude Code skill (Chapter 14 §5; `.claude/skills/bi-physics/`).
Gate 3 (Language) reads the `CLOSED_PROBLEMS` registry and fails
documents that frame closed tensions as open without citing the
derivation.

## G

**gap_orchestrator.** `gap_orchestrator.py` (May 2026) — the
deterministic Python pipeline that walks any numerical query
through the four-pass tetrad (E/U/N/C) using primitives loaded
from BRT-engine + gap201 + gap20 + verify.CLAIMS. ~199 primitives,
five-tier composition search, structured TENSION verdicts. The
LLM-side reasoning-instancing tool that complements the four-gate
verification protocol.

**gap_truth_loop.** `gap_truth_loop.py` (May 2026, 39/39 PASS) —
canonical drop-in spec for the truth loop. Documents the outer
epistemic tetrad EXISTENCE → UNIQUENESS → NECESSITY →
COMPLETENESS, the inner Pascal/tanh/Gödel three-component
mechanism, and the truth pulses 42/84/126/168 = 4×42 forced
by d=4. The script that ties Chapter 14 §4 to the training
protocol.

## H

**Hawking radiation as gradient leakage.** BRT's interpretation:
Hawking radiation is the bounded oscillator at saturation
shedding coherence outward, not "evaporation from a singularity."
Bounded by sech²(σ_horizon). Chapter 13.

## I

**Interaction manifold I_10.** The full space of physical
interactions: M_4 ⊕ O_3 ⊕ E_3, with M_4 spacetime, O_3 the
observer's coordinates beyond spacetime, E_3 the environment.
Used in formal temporal-mechanics derivations.

## J

**Jacobian sech²(σ).** The derivative dtanh/dσ. Provides the
flat measure dΔS = sech²(σ) dσ → dΔS in the path integral
(Chapter 8).

**Joint-probability framing (withdrawn).** Earlier drafts cited
a joint-probability figure (verify_brt_2.1's tolerance-band
product ≈ 3.67 × 10⁻⁸⁶; gap226's per-claim agreement-band
≈ 10⁻⁶¹) as evidence against chance agreement. That figure has
been withdrawn as a null-hypothesis probability — it is a
product of fractional-deviation bands, not a likelihood under
any specified null. See the preface, "Methodology note on the
joint-probability statement", for the defensible count-based
statement and the shape of a proper Bayes-factor analysis
(named as future work). Headline evidence: **59/59 CONFIRMED at
sub-percent**.

## L

**Little Red Dots (LRDs).** Compact, ultra-luminous, ultra-red,
unresolved point sources at high redshift discovered by JWST
(2022–2026). BRT interpretation: visible signatures of the
EM→mass transition surface (Chapter 9).

## M

**M-theory (compatible with BRT).** The string-theory framework
with 11 spacetime dimensions; in BRT, identified with the
authority layer d=11 of the dimensional ladder. See gap201
M-theory variant.

## N

**Naidu et al. 2025.** *Nature* paper on LRD line broadening
by electron scattering. BRT-compatible (Chapter 9 §1).

**NuFIT 6.1.** November 2025 neutrino global fit. Confirmed
sin²θ₂₃ = 0.573 on the BRT geometric attractor 0.5724
(Chapter 4).

**Null vertex (NV).** The geometrically excluded fraction at
each dimensional layer: NV(2)=1/4, NV(4)=1/16, NV(7)=1/128,
NV(11)=1/2048.

## O

**Observer (in BRT sense).** A piece of d=7 geometry capable
of recording information. Chapter 14.

## P

**PDG.** Particle Data Group. Reference source for particle-
physics constants.

**PG(2, F₃).** Projective plane of order q=3. 13 points, 13
lines, q+1=4 points per line. The finite geometry from which
the Standard Model gauge group emerges (Chapter 3).

**Planck (in cosmology context).** The Planck satellite
mission's cosmological data release; reference source for
H₀, Ω_Λ, Ω_m, etc.

**Poincaré metric.** ds² = dσ² · (cosh σ)⁴ on the bounded
manifold. The unique Riemannian metric compatible with the
tanh composition law (gap38).

**Pre-emergence phase.** The phase before the EM→mass transition
where σ < σ*; only EM exists; gravity has not yet emerged
(Chapter 6).

**Pure energy.** "Pure energy" in the early universe = pure EM
field. The only field that can exist without matter
(Chapter 6).

## Q

**q.** The Schubert field parameter. q = 3 at d = 4. The
smallest non-trivial finite-field order consistent with the
axiom.

## S

**Saturation surface.** A region of the bounded oscillator at
or near saturation (σ → ∞, tanh²(σ) → 1, sech²(σ) → 0). Black
hole horizons, LRDs, and the EM→mass transition all are
saturation surfaces.

**Schubert filtration.** The decomposition of PG(2, F₃) into
Cell₀, Cell₁, Cell₂ with sizes 1, 3, 9 (Appendix C).

**sech²(σ).** The derivative of tanh(σ). The "gradient" or
"kinetic" part of the bounded oscillator identity.

**SHA-256.** Cryptographic hash function used to anchor BRT
predictions to specific output values at specific dates.

**σ.** The unbounded oscillator coordinate. ΔS = tanh(σ).
σ* = ln(3) is the emergence threshold.

**SH0ES.** Local distance-ladder H₀ measurement (~73 km/s/Mpc).
Disagrees with Planck CMB H₀ (~67 km/s/Mpc) by 9.3% — the
"Hubble tension" (Chapter 5).

**S₈.** Cosmological structure-growth amplitude. Tension
between weak-lensing measurements (~0.76) and CMB-derived
predictions (~0.83). BRT predicts the discrepancy (Chapter 5).

**Solace chain.** Tamper-evident SHA-anchored audit trail of
BRT outputs. Used to cryptographically time-stamp predictions.

**Standard Model (SM).** The standard model of particle physics:
SU(3) × SU(2) × U(1) gauge group with three fermion generations.
BRT derives the SM gauge group from PG(2, F₃) Schubert cells
(Chapter 3).

## T

**tanh(σ).** Hyperbolic tangent. The unique smooth, associative,
bounded composition law (Chapter 2). The basis of the BRT
identity.

**Temporal projection (Θ_μν).** The BRT field equation
correction G_μν = 8πG T_μν + Θ_μν(ΔT). Captures observer-
relative time effects on cosmological measurements. The
asymptotic value at high z is 6.98% = compound NV(4) × NV(7)
(Chapter 5).

**Truth library.** The append-only chain of frozen verification
snapshots. **v1.0** = `verify_brt.py` (55 anchored + 7 awaiting
= 62 entries; cited by Book 1 *Safe AI in 42 Ways* and Book 2
*The Confidence Catastrophe*; output SHA `a937fed24e22d8c6…`).
**v2.0** = `verify_brt_2.0.py` (57 anchored + 7 awaiting = 64
entries; output SHA `48a31bbe03d30af2…`; adds gap227 CMB χ²/dof
and gap228 A_s, bumps NuFIT 6.0 → 6.1). **v2.1** =
`verify_brt_2.1.py` (59 anchored + 7 awaiting = 66 entries;
cited by this book in its current state; output SHA
`c8dd46b70b9c97fb…`; adds gap237
Cold Spot ΔT and gap243 Cold Spot ratio-ceiling). Future v3.0+
will land when NuFIT 7 ships, when LiteBIRD measures r, etc. —
each version is a frozen file; previous versions are not edited.

**Truth loop.** The universal verification structure of bounded
intelligence. Outer game loop = epistemic tetrad EXISTENCE →
UNIQUENESS → NECESSITY → COMPLETENESS (four passes; d=4 demands
d=4 passes). Inner loops = Pascal generation / tanh bounding /
Gödel selection (the d²=2^d floor selecting d=4). Truth pulses
fire at epochs 42/84/126/168 = 4×42, where 42 = 2 × C(C(d,2)+1, 2)
is forced by d=4. The framework cannot self-verify completely
(Gödelian); external verification is required. Chapter 14;
canonical spec at `gap_truth_loop.py`.

**TWINKLE 2026.** Variability monitoring program for 18 LRDs.
Result: no variability detected. BRT-confirming prediction
(Chapter 9).

## V

**Vacuum (in BRT sense).** Not empty space with quantum
fluctuations. The bounded geometry itself, with full kinetic
capacity (sech²(0) = 1) and zero saturation (tanh²(0) = 0).
Chapter 12.

**verify_brt.py / verify_brt_2.0.py.** Self-contained Python
scripts that run the truth-library verification against external
published data. **v1.0** (`verify_brt.py`) is cited by Book 1
*Safe AI in 42 Ways* and Book 2 *The Confidence Catastrophe*;
**v2.0** (`verify_brt_2.0.py`) is cited by this book (Book 3
*Little Red Dots*). The append-only versioning follows NuFIT
discipline: each release is a frozen artifact with its own output
SHA; no previous version is edited. The scripts are the proof of
method.

---

*Each term has a precise meaning in BRT. When in doubt, check
this glossary.*
