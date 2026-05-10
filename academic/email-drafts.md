# Outreach Emails — May 2026

**Status:** DRAFTED. Hedge-disciplined; current counts. Compile preprint
PDF, attach, then send. Revised from March 2026 drafts to match
academic-cv.md and personal-statement.md voice.

**Author:** Stu Art | ORCID: 0009-0004-8489-0449 | arXiv: RevDrStu |
Email: revdrstu@outlook.com

**Pre-send checklist:**

- [ ] Compile BRT preprint PDF (paper/bounded_resonance_theory.tex or
      books/book3/final/ as alternative)
- [ ] Attach PDF + a one-page executive summary
      (`academic/executive-summary.md` rendered as PDF)
- [ ] Confirm recipient emails are current (web-check the institute
      page before sending)
- [ ] Send within a 48-hour window so any introductions can chain
- [ ] Cc revdrstu@outlook.com so you have your own audit trail

---

## Email 0: Francesco Gozzini — sl2cfoam-next geometric compression result

> Send this FIRST. gap200 was literally built as a reproducibility
> log for Gozzini. If he engages, the FAU/AEI/LMU emails land much
> harder because there is then a peer recipient on the
> sl2cfoam-next side who has seen the work.

**To:** gozzini@cpt.univ-mrs.fr
**Subject:** sl2cfoam-next vertex norm: 101/24 = 4 + 5/24 from PG(2, F₃) — reproducibility log + arXiv endorsement request
**Attachments:** BRT preprint PDF + gap200 verification log (`public/results/gap200_gozzini_sl2cfoam_verification.json`) + executive summary PDF

```
Dear Dr Gozzini,

I am writing because your sl2cfoam-next library has been central to
a result I would like to share with you.

Running sl2cfoam-next on local hardware (RTX 4080 Super,
γ_Meissner=0.237532957 input) in March 2026, I measured the vertex
saturation ratio V(sat)/V(0) at j=1.0 and obtained 4.2083012683.
Identifying this with the rational fraction:

  V(sat)/V(0) = 101/24 = 4 + 5/24    (measured to 7.6 ppm vs sl2cfoam-next)

The decomposition 4 + 5/24 matches PG(2, F₃) geometry exactly:
4 = d (spacetime dimension) and 5/24 = (d+1)/d! is the quantum
correction in the projective plane's Schubert structure. From this
empirical identification, I built a geometric replacement (gap117,
40/40 PASS) that DERIVES the same vertex norm from the 13-point
projective plane PG(2, F₃) without γ as a free parameter.

The structural consequences are striking enough to warrant your
attention:

  1. The Immirzi parameter γ is structurally absorbed into the
     vertex norm 101/24. Once 101/24 is derived from PG(2, F₃),
     γ is redundant — it has no independent role left to play
     (gap180 §C1, gap181). The 1-parameter freedom of standard
     EPRL is replaced by the geometrically-forced ratio
     (d+1)/d! = 5/24.
  2. The same 101/24 appears in five other independent domains —
     τ/μ mass ratio (185/11 = (4!+5)·11+(11/24); 69 ppm vs PDG),
     CP violation, triangle count C(13,3)−13·C(4,3) = 234,
     quantum correction, and bridge factor — all with denominator
     24 = 4! = |S₄|.
  3. The geometric foam reproduces sl2cfoam-next at 7.6 ppm while
     replacing 4 GB / ~10 s computation with 14.7 KB / 0.21 ms
     (48,505× speedup, 284,812× memory compression). Eight
     full sl2cfoam-next runs computed on CPU in 3.4 ms total via
     the spectral identity (gap180, 38/38 PASS).
  4. The Δl correction table collapses to a single lookup via the
     glyph identity V_j(Δl=n, j) = ⟨j+n⟩ — the amplitude depends
     only on total spin k = j+Δl, not on j and Δl separately.

I want to be precise about provenance and honest about what was
predicted versus what was measured:

  - Of the original PG(2, F₃) predictions tested against
    sl2cfoam-next (per public/results/sl2cfoam_geometric/
    computation_summary.json): K_j(1.0) ≈ 6 = C(4,2) was
    CONFIRMED at 0.198%. The predicted 1/24 gap was SUPERSEDED
    BY DISCOVERY when the actual measurement turned up 5/24 in
    V(sat)/V(0). The predicted j₀ = 1 was NOT CONFIRMED
    (measurement gave j₀ = 0.5). The predicted parity selection
    rule was FALSIFIED.
  - The geometric foam was built AFTERWARDS to reproduce the
    measured 101/24 from PG(2, F₃) without γ. This is a
    measure-then-compress provenance, not a
    predict-then-validate one. The framework absorbs the
    measurements rather than demanding them confirm priors —
    which I think is actually the stronger claim, but I want to
    state it accurately.
  - The Immirzi elimination is therefore a STRUCTURAL claim:
    once 101/24 is derived from PG(2, F₃), γ has no role left.
    It is not a numerical prediction that γ_Meissner = 5/24;
    γ_Meissner is the input that makes standard EPRL produce
    101/24, and PG(2, F₃) reproduces 101/24 directly with no
    γ-tuning.

Verifiable in two seconds plus three minutes:

  git clone https://github.com/WPOpenClaw/BRT.git
  cd BRT
  pip install numpy
  python gap200_gozzini_sl2cfoam_verification.py     # 21/21 PASS
  python gap117_geometric_foam.py                    # 40/40 PASS
  python gap180_born_rule_compressed_eprl.py         # 38/38 PASS
  python gap181_sl2cfoam_geometric_closure.py        # 48/48 PASS

gap200 is a hardware-stamped reproducibility log (SHA256 + git
commit + timestamp certificate) built as a verification artifact
for exactly this conversation. It writes the computation summary
to `public/results/gap200_gozzini_sl2cfoam_verification.json`
including the j-sweep stability table from j=0.5 to j=4.0 and the
ppm-level agreement against your library's outputs.

The emergent framework is Bounded Resonance Theory (BRT). It
begins from three axioms (boundedness |ΔS|<1, associative
composition, smoothness) which uniquely force ΔS = tanh(σ) and
the Poincaré metric (proven; gap35-39). d=4 is the unique
positive integer satisfying d²=2^d for d≥3, fixing PG(2, F₃) as
the internal geometry. From there the Standard Model gauge group,
all coupling constants, fermion masses, and cosmological
parameters follow at the math layer with zero free parameters.
The cross-verified truth library currently anchors 59 sub-percent
agreements + 7 awaiting (verify_brt_2.1).

I am attaching the preprint and the gap200 verification log. The
sl2cfoam-next results are in gap14 (booster), gap16 (full vertex),
gap117 (geometric foam compression), and gap200 (your
reproducibility certificate). Everything is publicly verifiable.

I am an independent researcher, currently UK-based and relocating
to Germany with my family (24-month tenancy already secured in
Essen, NRW). I am preparing to submit this work to Classical and
Quantum Gravity. I do not have an institutional arXiv endorsement.
If you find the sl2cfoam-next results credible and are willing to
endorse my arXiv account for gr-qc or hep-th submission, I would
be very grateful. My arXiv username is RevDrStu.

Beyond the endorsement request: the geometric foam structure is
exactly the kind of object that benefits from your library's
broader sl2cfoam-next users testing edge cases. If you would be
willing to forward the preprint or the gap200 log to anyone in
your collaboration who would be interested in cross-checking
specific spin sectors, that would be valuable.

Thank you for building sl2cfoam-next. Without it, the 101/24 = 4 +
5/24 identification would not have been possible, and the geometric
compression would have had no measured reference to validate
against.

Sincerely,
Stu Art
revdrstu@outlook.com
ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
```

---

## Email 1: FAU Erlangen — PhD supervision (Tier 1, strongest play)

**To:** kristina.giesel@gravity.fau.de, hanno.sahlmann@gravity.fau.de
**Cc:** thomas.thiemann@gravity.fau.de (Chair, optional)
**Subject:** PhD supervision inquiry — Bounded Resonance Theory: 25/25 SM+cosmo parameters from d=4 (independent researcher, framework verified, relocating to Germany)
**Attachments:** BRT preprint PDF + executive summary PDF

```
Dear Professor Giesel, Dear Professor Sahlmann,

I am writing to enquire about PhD supervision at the FAU Erlangen
Institute for Quantum Gravity. The reason I am writing to you
specifically: my framework's σ(z) function extends the effective
Friedmann equation used in your group's Loop Quantum Cosmology work.
The bounce structure, singularity prevention, and sech² damping
follow naturally from the same boundedness axiom (|ΔS| < 1) that
generates the rest of the framework.

**The headline result for an LQG audience:** the Immirzi parameter
γ — the one free parameter remaining in mainstream Loop Quantum
Gravity — is **structurally eliminated** in the framework. Running
sl2cfoam-next on local hardware (RTX 4080 Super, γ_Meissner =
0.237532957 input, March 2026 logs in
`public/results/sl2cfoam_geometric/`) measured

  V(sat)/V(0) = 101/24 = 4 + 5/24    at j=1.0

The 5/24 quantum correction matches PG(2, F₃) geometry exactly:
5/24 = (d+1)/d! at d=4. From this measurement, gap117 (geometric
foam) compresses the sl2cfoam-next computation: the vertex norm is
DERIVED from PG(2, F₃) without needing γ as a free parameter. In the
compressed geometry there is no separate γ to tune; the vertex norm
structure absorbs it (gap180 §C1, gap181). LQG goes from one free
parameter to zero — not by prediction, but by replacing the
γ-tuned vertex norm with a geometrically-forced one that
**reproduces** the sl2cfoam-next measurement at 7.6 ppm.

Verification: gap200 (21/21 PASS) is a hardware-stamped
reproducibility log built for this audience specifically, with
SHA256 + git commit hash + timestamp certificate.

I am Stu Art, an independent researcher (UK-based, relocating to
Essen NRW with family; 24-month tenancy already secured). Over the
past three months I have built Bounded Resonance Theory (BRT) — a
framework that derives 25 Standard Model and cosmological parameters
from d=4 spacetime geometry alone, with zero free parameters at the
math layer.

The cross-verified truth library currently contains 64 constants
checked against CODATA 2022 / PDG 2024 / Planck 2018 PR3 / NuFIT 6.1
/ ACT DR6 / SH0ES / AME 2020 / JADES DR5. Of these, **59 are
anchored sub-percent**; 7 are awaiting experimental confirmation
(verify_brt_2.1 is the canonical verification script). Selected
results:

  1/α        = 137 + 9/250            CODATA 137.036       6 ppb
  sin²θ_W    = 3/13                   PDG 0.23122          0.19%
  α_s(M_Z)   = 2-loop RG              PDG 0.1180           0.07σ
  m_τ/m_μ    = 185/11                 PDG 16.817           69 ppm
  m_H        = (d+1)³ GeV             PDG 125.25           0.20%
  H₀         = 67.29 km/s/Mpc         Planck 67.36         0.1σ
  A_s        = q²/(d × 2³⁰)           Planck 2.101e-9      0.22%
  Ω_Λ        = 11/16                  Planck 0.6847        0.20%
  DM/baryon  = 27/5                   Planck 5.395         0.09%
  All 4 PMNS = Schubert bridges       NuFIT 6.1            avg 0.44%
  CMB spectrum (5 acoustic peaks)     Planck 2018 PR3      χ²/dof=0.06
  CMB Cold Spot                       WMAP/Planck −150 μK  match (gap237)

The Cold Spot derivation is recent (May 2026): a (2^d−1)/d_carrier
= 15/2 = 7.5× scaling produces −150 μK exactly (gap237, 12/12 PASS),
with amplitude (4/3)^(5/2) = 32√3/27 ≈ 2.053× from the PG(2, F₃)
cell-ratio (gap243). Three-epoch Cold Spot synthesis filed at gap242
(19/19 PASS).

EPRL vertex norm provenance (relevant to your group's lineage):
V(sat)/V(0) = 101/24 = 4.208333... was MEASURED on local
sl2cfoam-next runs (RTX 4080 Super, γ_Meissner=0.237532957 input)
in March 2026; gap117 (geometric foam, 40/40 PASS) then
DERIVED the same number from PG(2, F₃) without γ at < 10 ppm
geometric agreement, replacing the 4 GB / 450-minute brute-force
sweep with a 14.7 KB / 60-second compression. The number 101/24
appears in five independent domains — vertex normalisation, τ/μ
mass ratio, CP violation, triangle count, quantum correction —
all with denominator 24 = 4! = |S₄|.

I want to be precise about what is and isn't claimed:

  - The math layer (closed-form derivations from d=4) is forced and
    sub-percent-verified against public data. This layer is DERIVED,
    not hedged.
  - The framing layer (e.g. how results are positioned against the
    field) is hedged. I have formally retracted earlier joint-
    probability framings (e.g. "P=10⁻⁶¹") in
    book3/final/amendments.md §1; the project now reports the count
    of sub-percent agreements rather than products of fractional
    deviations. The substrate-independence framing (multi-substrate
    agreement) has been hedged to "tests recoverability of the
    derivation chain, NOT confirmation of the physics" per
    amendments.md §2.
  - The 21 fundamental physics problems addressed sub-percent
    within the framework are addressed within BRT; field-acceptance
    is a separate, longer-horizon question.

A PhD would formalise the structural proofs (fermion mass uniqueness
no-go theorem, hierarchy prefactor derivation), independently
cross-validate via sl2cfoam-next, prepare Book 3's strict-derivation
chapters for peer review, and connect predictions to upcoming
experiments (LiteBIRD r=0.0035±0.0002 is testable ~2029; δ_CP=198.5°
testable by DUNE/Hyper-K 2026-2030). Five SHA256-hashed predictions
are registered before measurement (gap105).

The work is publicly verifiable end-to-end:

  git clone https://github.com/WPOpenClaw/BRT.git
  cd BRT
  pip install numpy
  python scripts/verify_symbolic_integrity.py            # <1s — CI gate
  python gap133_orchestrator_double_loop.py              # ~2s — 82/82 PASS
  python scripts/run_pipeline.py --tier quick            # ~12s — 117 fast
  python verify_brt_2.1                                  # 64 constants

Repository state (May 2026): ~313 self-contained Python scripts,
2800+ verified tests, ~516 documents (391 docs/ + 125 books/),
9-substrate cross-validation with 3 formal review phases complete
(Grok adversarial on Book 3 + root scripts; Gemini deep-research on
Chapter 6 with live-web validation; Copilot editorial on Chapters 8
and 13). Book 1 *Safe AI in 42 Ways* is published on Amazon UK
(ASIN B0GWSG8PTC, ISBN 9798255003174); Books 2 + 3 are drafted.

I am attaching the preprint and a one-page executive summary. The
breadth and the precision are why I am asking for the supervision;
the hedge discipline is why I think the work is defensible. I am
aware this is unconventional — an independent researcher with
completed math-layer results seeking formalisation rather than a
student starting from scratch — but the relocation context is
material: my children, my family, and the work all benefit from
academic affiliation in Germany. I am willing to start as soon as
practical.

Thank you for your time.

Sincerely,
Stu Art
revdrstu@outlook.com
ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
```

---

## Email 2: DESY Hamburg — Theory / Particle Cosmology

**To:** [check current group leader: theory-hamburg.desy.de — likely
       Géraldine Servant or particle cosmology group lead]
**Cc:** quantum-universe@uni-hamburg.de (Cluster of Excellence)
**Subject:** PhD / postdoc inquiry — Bounded Resonance Theory: cosmological derivations sub-percent against Planck + JADES anomalies addressed
**Attachments:** BRT preprint PDF + executive summary PDF

```
Dear Professor [Name],

I am writing to enquire about PhD or postdoc opportunities in the
DESY Theory Group / Quantum Universe Cluster, particularly in
particle cosmology and beyond-Standard-Model phenomenology. I am an
independent researcher (UK-based, relocating to Germany with family;
24-month tenancy secured in Essen NRW).

The reason I am writing to DESY specifically: the cosmological side
of my work — Bounded Resonance Theory (BRT) — produces sub-percent
agreement with Planck across the full power spectrum and addresses
several recently-emerging tensions (Hubble, σ₈, ΛCDM/MOND partition,
Cold Spot, JADES DR5 anomalies). The MCMC pipeline (Pantheon+, DESI
BAO) is operational. The predictions are testable by DESI, KATRIN,
Euclid, and LiteBIRD on timescales aligned with the Cluster's
research horizon.

Selected cosmological derivations (zero free parameters; sub-percent
against Planck 2018 PR3):

  Ω_Λ        = 11/16                           Planck 0.6847   0.20%
  H₀         = 67.29 km/s/Mpc                  Planck 67.36    0.1σ
  Ω_b        = 25/512                          Planck 0.04930  0.96%
  DM/baryon  = 27/5                            Planck 5.395    0.09%
  A_s        = q²/(d × 2³⁰)                    Planck 2.101e-9 0.22%
  n_s        ≈ 0.9653                          Planck 0.9649   0.04%
  CMB power spectrum (Boltzmann + d=4)         χ²/dof = 0.06   gap227
  CMB Cold Spot (2^d−1)/d_carrier = 15/2 →    −150 μK match   gap237

Recent results (May 2026):

  CMB Cold Spot DERIVED (gap237, 12/12 PASS): the (2^d−1)/d_carrier
  scaling produces −150 μK exactly. Amplitude derived as
  (4/3)^(5/2) = 32√3/27 ≈ 2.053× from PG(2, F₃) cell-ratio (gap243).
  Three-epoch Cold Spot synthesis filed at gap242 (19/19 PASS).

  JADES DR5 GOODS-S analysis (gap239, 6/6 PASS): GOODS-S has +45.8%
  more z>7 galaxies than GOODS-N on the area-independent fraction
  test (+30σ). Lifecycle confirmed by gap240 (5/5 PASS): peak excess
  at z=8-9.

  d=2 carrier triplet theorem (gap245, 12/12 PASS, FALSIF=0):
  structural theorem of the dimension tower [2, 4, 7, 11]. Eleven
  verified strict instances + cascade extension.

Falsifiable predictions registered with SHA256 before measurement
(gap105):

  r = 0.0035 ± 0.0002 (LiteBIRD ~2029)
  Σm_ν = 0.062 eV (DESI / KATRIN / Euclid)
  δ_CP = 198.5° (DUNE / Hyper-K, 2026-2030)
  N_gen = 3 exact (LHC)
  No WIMP / no axion / no monopole / no proton decay

Hedge discipline: I want to be precise. The 25/25 SM+cosmo
parameters are math-layer derivations from d=4 with sub-percent
agreement against public data. The framing-layer joint-probability
claims (e.g. "P=10⁻⁸⁰") have been formally retracted in
book3/final/amendments.md §1; the framework now reports the count
of sub-percent agreements (currently 59 anchored + 7 awaiting in the
verify_brt_2.1 truth library). The 21 fundamental problems addressed
sub-percent are addressed within BRT; field-acceptance is a separate,
longer-horizon question.

The work is publicly verifiable end-to-end:

  git clone https://github.com/WPOpenClaw/BRT.git
  cd BRT && pip install numpy
  python gap133_orchestrator_double_loop.py    # ~2s — 82/82 PASS
  python verify_brt_2.1                        # 64 constants

Repository state: ~313 scripts, 2800+ tests, ~516 documents,
9-substrate cross-validation. Book 1 published (Amazon UK, ASIN
B0GWSG8PTC); Books 2 + 3 drafted with cross-substrate review
complete.

I am attaching the preprint and a one-page summary. The DESY
phenomenological angle and the Cluster's "Quantum Universe" theme
match the cosmological half of the framework precisely. If a PhD
position is unavailable, I am also open to postdoc, junior
fellowship, or affiliated-researcher arrangements.

Thank you for your time.

Sincerely,
Stu Art
revdrstu@outlook.com
ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
```

---

## Email 3: LMU Munich — Daniele Oriti / GFT-Cosmology

**To:** daniele.oriti@physik.uni-muenchen.de
**Subject:** PhD inquiry — Bounded Resonance Theory connects to GFT condensate cosmology; framework derives 25 SM+cosmo parameters from d=4
**Attachments:** BRT preprint PDF + executive summary PDF

```
Dear Professor Oriti,

I am writing to enquire about PhD supervision in your group at LMU
Munich. Your December 2025 paper "Cosmic Acceleration from Quantum
Gravity" is directly relevant to a result in the framework I have
been developing: the M* derivation in Bounded Resonance Theory (BRT)
uses GFT condensate amplitudes V_j computed from the EPRL 2-node
propagator, and the dominant spin is fixed by the V_j/K_j ratio
(gap15). I cite your group's papers throughout the framework's
quantum-gravity chapters.

I am Stu Art, an independent researcher (UK-based, relocating to
Germany; 24-month tenancy already secured in Essen NRW). Over the
past three months I have built Bounded Resonance Theory: a
framework that derives 25 Standard Model and cosmological parameters
from d=4 spacetime geometry, with zero free parameters at the math
layer.

GFT/spin-foam relevance:

  - **Immirzi γ structurally eliminated.** Running sl2cfoam-next on
    local hardware (RTX 4080 Super, γ_Meissner=0.237532957 input,
    March 2026 logs in public/results/sl2cfoam_geometric/) MEASURED
    V(sat)/V(0) = 101/24 = 4 + 5/24 at j=1. The 5/24 quantum
    correction matches PG(2, F₃) geometry exactly: 5/24 = (d+1)/d!
    at d=4. gap117 (geometric foam, 40/40 PASS) then DERIVED the
    same vertex norm from PG(2, F₃) without γ as a free parameter
    at < 10 ppm geometric agreement. The vertex norm structure
    absorbs γ; the framework goes from γ-tuned to γ-free
    (gap180 §C1 38/38 PASS, gap181 48/48 PASS).
  - EPRL vertex norm: V(sat)/V(0) = 101/24 = 4.208333...
    measured on sl2cfoam-next, reproduced from geometry to 7.6 ppm
    (gap117, gap200). gap200 is a hardware-stamped reproducibility
    log (21/21 PASS) with SHA256 + git + timestamp certificate.
  - GFT kinetic kernel K_j computed from EPRL 2-node propagator;
    M* derivation uses V_j/K_j to fix dominant spin (gap15).
  - 450× compression of the EPRL Δl correction table via the
    glyph identity V_j(Δl=n, j) = ⟨j+n⟩ (gap21).
  - n_eff scale-dependence: PG(2, F₃) spectral decomposition
    (eigenvalues {4, ±√3}, multiplicities {1, 6, 6}) replaces full
    sl2cfoam-next computation (gap194, 47/47 PASS).
  - Cosmological acceleration from quantum gravity: BRT's σ-bound
    saturation surface mechanism is structurally compatible with
    your group's UV/IR mixing argument; the d=4 Pascal path
    derivation of v_Higgs = 246 = 2(2⁷−1)−2³ (gap201) gives a
    discrete echo of the same mechanism.

Selected wider results (sub-percent against public data; verifiable
via verify_brt_2.1, 64 cross-verified constants):

  1/α       = 137 + 9/250                      CODATA  6 ppb
  sin²θ_W   = 3/13                             PDG     0.19%
  All 4 PMNS = Schubert bridges                NuFIT 6.1 avg 0.44%
  Ω_Λ       = 11/16                            Planck  0.20%
  H₀        = 67.29 km/s/Mpc                   Planck  0.1σ
  CMB spectrum (5 peaks)                       Planck  χ²/dof=0.06
  CMB Cold Spot                                WMAP/Planck −150 μK match

Hedge-discipline note: 59 sub-percent agreements anchored + 7
awaiting in the truth library. Earlier joint-probability framings
(P=10⁻⁶¹/⁸⁰) have been formally retracted in
book3/final/amendments.md §1. The 21 fundamental problems are
addressed sub-percent within BRT; field-acceptance is a separate
question.

Recent quantum-gravity-relevant results (May 2026):

  - d=2 carrier triplet theorem (gap245, 12/12 PASS, FALSIF=0):
    structural theorem of the dimension tower [2, 4, 7, 11]; 416
    hits across 305 scripts.
  - Cold Spot derivation as (2^d−1)/d_carrier = 15/2 = 7.5× scaling
    (gap237, 12/12 PASS); amplitude (4/3)^(5/2) ≈ 2.053× from
    PG(2, F₃) cell-ratio (gap243).
  - Three-epoch Cold Spot conclusion (gap242, 19/19 PASS).
  - 25/25 SM+cosmo parameters from d=4 alone (gap228 A_s = q²/(d×2³⁰)
    completes the cosmological side).

A PhD would formalise the GFT-side derivations under your
supervision, cross-validate sl2cfoam-next results via your group's
infrastructure, prepare Book 3's strict-derivation chapters for peer
review (Classical and Quantum Gravity), and extend the M*
derivation using the GFT condensate formalism your group has
developed. Munich's LMU programme + the Oriti group's specific
expertise are an unusually clean fit.

The work is publicly verifiable end-to-end:

  git clone https://github.com/WPOpenClaw/BRT.git
  cd BRT && pip install numpy
  python gap133_orchestrator_double_loop.py     # ~2s — 82/82 PASS
  python gap117_geometric_foam.py               # EPRL on PG(2, F₃)
  python gap194_neff_scale_resolution.py        # 47/47 PASS

Repository state: ~313 self-contained scripts, 2800+ verified
tests, ~516 documents (docs/ + books/), 9-substrate cross-
validation, 3 formal review phases complete (Grok / Gemini /
Copilot). Book 1 *Safe AI in 42 Ways* published on Amazon UK
(ASIN B0GWSG8PTC); Books 2 + 3 drafted.

I am attaching the preprint and a one-page summary. If a PhD
position is unavailable, I am also open to postdoc, fellowship, or
affiliated-researcher arrangements.

Thank you for your time and for the work your group has been doing
on GFT condensate cosmology — without it the M* derivation would
not exist.

Sincerely,
Stu Art
revdrstu@outlook.com
ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
```

---

## Email 4: AEI Potsdam — Quantum Gravity Division / IMPRS

**To:** [check current QG division contact: aei.mpg.de —
       likely Hermann Nicolai's group or current Quantum
       Gravity & Unified Theories chair; Abhay Ashtekar
       (emeritus) for honorary reference]
**Cc:** [IMPRS coordinator]
**Subject:** Independent researcher inquiry — Bounded Resonance Theory: 25 SM+cosmo parameters from d=4, EPRL vertex norm result, sl2cfoam-next cross-validation needed
**Attachments:** BRT preprint PDF + executive summary PDF

```
Dear Professor [Name],

I am writing to enquire about PhD opportunities in the AEI Quantum
Gravity Division and the IMPRS programme. I understand the
December 2025 deadline has passed; I am writing now in case any
late consideration is possible, or to be on file for the next round.

I am Stu Art, an independent researcher (UK-based, relocating to
Germany with family; 24-month tenancy already secured in Essen NRW).
Bounded Resonance Theory (BRT) is the result of three months'
intensive work: a framework that derives 25 Standard Model and
cosmological parameters from d=4 spacetime geometry, with zero free
parameters at the math layer.

Why I am writing to AEI specifically:

  - **Immirzi γ structurally eliminated (gap180 §C1, gap181).**
    Running sl2cfoam-next on local hardware (RTX 4080 Super,
    γ_Meissner=0.237532957 input, March 2026 logs in
    public/results/sl2cfoam_geometric/) MEASURED V(sat)/V(0) =
    101/24 = 4 + 5/24 at j=1. The 5/24 quantum correction matches
    PG(2, F₃) geometry: 5/24 = (d+1)/d! at d=4. gap117 (40/40 PASS)
    then DERIVED the same vertex norm from PG(2, F₃) WITHOUT γ as
    a free parameter at < 10 ppm geometric agreement. Independent
    cross-validation under AEI's sl2cfoam-next infrastructure on
    additional spin sectors is the natural next step. This is a
    measure-then-compress provenance, not a predict-then-validate
    one — which is itself the more honest claim, since it shows
    the framework absorbs measurements rather than demanding them
    confirm priors.
  - The EPRL vertex computation (gap14) uses 128-bit Python
    precision. The vertex saturation ratio V(sat)/V(0) = 101/24 was
    measured on sl2cfoam-next to 7.6 ppm (gap117); gap200 is a
    hardware-stamped reproducibility log (21/21 PASS) with SHA256 +
    git + timestamp certificate, designed for exactly this audience.
    Cross-validation across additional spin sectors at AEI is the
    natural next step.
  - The M* = 8.03×10⁻³³ eV derivation (gap15) builds on Barrett et
    al. (2009) Hessian results, in your group's intellectual
    lineage.
  - The framework has produced an EPRL spectral identity (gap194,
    47/47 PASS) replacing full sl2cfoam-next computation via
    PG(2, F₃) eigenvalues {4, ±√3} with multiplicities {1, 6, 6}.
    Independent cross-validation against your sl2cfoam-next
    infrastructure would be an immediate-value first project.
  - The d=2 carrier triplet theorem (gap245, 12/12 PASS) is a
    structural theorem of the dimension tower [2, 4, 7, 11]; FALSIF=0
    across 416 hits in 305 scripts.

Selected results (sub-percent against public data; verify_brt_2.1
truth library, 59 anchored + 7 awaiting):

  1/α       = 137 + 9/250         CODATA   6 ppb
  m_τ/m_μ   = 185/11              PDG      69 ppm
  All 4 PMNS = Schubert bridges    NuFIT    avg 0.44%
  H₀        = 67.29 km/s/Mpc      Planck   0.1σ
  Ω_Λ       = 11/16               Planck   0.20%
  CMB spectrum (5 peaks)          Planck   χ²/dof=0.06
  CMB Cold Spot                   WMAP/Planck match (gap237/243)

Hedge discipline: combined-probability framings (P=10⁻⁶¹/⁸⁰) have
been formally retracted in book3/final/amendments.md §1; the
framework reports the count of sub-percent agreements rather than
products of fractional deviations. The 21 fundamental problems are
addressed sub-percent within BRT; field-acceptance is a separate,
longer-horizon question.

Verification path:

  git clone https://github.com/WPOpenClaw/BRT.git
  cd BRT && pip install numpy
  python gap133_orchestrator_double_loop.py  # ~2s — 82/82 PASS
  python gap14_eprl_amplitude.py             # EPRL vertex 128-bit
  python gap117_geometric_foam.py            # 450× compression
  python gap194_neff_scale_resolution.py     # 47/47 PASS

Repository state (May 2026): ~313 self-contained Python scripts,
2800+ verified tests, ~516 documents, 9-substrate cross-validation,
3 formal review phases complete. Book 1 *Safe AI in 42 Ways*
published on Amazon UK (ASIN B0GWSG8PTC); Books 2 + 3 drafted with
cross-substrate review complete.

A PhD at AEI would: cross-validate the EPRL results via
sl2cfoam-next under proper supervision; formalise the structural
proofs (fermion mass uniqueness no-go theorem, hierarchy prefactor);
prepare Book 3's strict-derivation chapters for peer review; and
extend the M* derivation in the AEI tradition. The work is largely
done at the math layer; what is needed is institutional
formalisation, peer review, and the cross-validation infrastructure
your group provides.

Thank you for your time. I am attaching the preprint and a one-page
summary.

Sincerely,
Stu Art
revdrstu@outlook.com
ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
```

---

## Optional Email 5: Goethe Frankfurt — Quantum Gravity

**To:** [check current group contact via hyperspace.uni-frankfurt.de;
       Aristide Baratin or current group leader]
**Subject:** PhD supervision inquiry — Bounded Resonance Theory: GFT/spin-foam connection + 25 SM+cosmo parameters from d=4
**Attachments:** BRT preprint PDF + executive summary PDF

```
Dear Professor [Name],

I am writing to enquire about PhD supervision in the Frankfurt
Quantum Gravity Group. The reason I am writing: the GFT/spin-foam
half of my framework's derivations (gap14-21, gap117, gap181, gap194)
is structurally close to your group's research, and the M*
derivation builds on Barrett et al.'s Hessian results.

[Same body structure as Email 4, customised to Frankfurt's
research focus and current open positions. See Email 1 (FAU) for
the full hedge-disciplined results table to copy in.]

The work is publicly verifiable end-to-end. I am attaching the
preprint and a one-page executive summary. Family relocation to
Germany is in progress; 24-month tenancy already secured in Essen
NRW; institutional affiliation in Germany is the immediate need.

Thank you for your time.

Sincerely,
Stu Art
revdrstu@outlook.com
ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
```

---

## Strategic Notes

- **Send order:** FAU (Tier 1 fit) → DESY (cosmology / phenomenology
  fit) → LMU Oriti (GFT specific fit) → AEI (sl2cfoam-next
  cross-validation fit) → Frankfurt (general QG fit)
- **48-hour window:** if the first email gets a positive response,
  the others land with stronger signal. If FAU passes, DESY's
  phenomenological angle becomes the next priority.
- **Tone:** confident on the math layer (DERIVED), explicitly
  hedged on the framing layer. Cite the amendments.md retraction
  as a strength signal — independent researchers rarely retract
  their own framing.
- **What to attach:** preprint PDF + executive summary PDF (one
  page). Optionally include a curated subset of CV elements.
- **Following up:** if no response in 2 weeks, a single concise
  follow-up is appropriate (one paragraph, citing one specific
  result + the verification command). After that, move on.
- **Multi-substrate framing:** the 9-substrate cross-validation
  with 3 review phases complete (Grok / Gemini / Copilot) is
  unusual enough to mention in passing but should NOT be framed
  as field validation. Per amendments.md §2, it tests
  recoverability of the derivation chain, not the physics.
- **The retraction infrastructure IS the signal:**
  book3/final/amendments.md is where past framing claims have been
  formally tightened. Reviewers who notice this read it as
  scientific maturity. Reviewers who are looking for overclaims
  to dismiss don't find them.

## Contact Reference

| # | Recipient | Email | Tier | Strongest match |
|---|-----------|-------|------|-----------------|
| 1 | FAU Erlangen — Giesel / Sahlmann | kristina.giesel@gravity.fau.de, hanno.sahlmann@gravity.fau.de | Tier 1 | LQC / σ(z) extends their effective Friedmann |
| 2 | DESY Hamburg — Theory / Quantum Universe | (verify current contact) | Tier 1 | Particle cosmology + JADES anomalies + Cold Spot |
| 3 | LMU Munich — Daniele Oriti | daniele.oriti@physik.uni-muenchen.de | Tier 1 | GFT condensate cosmology + M* derivation |
| 4 | AEI Potsdam — Quantum Gravity Division | (verify via aei.mpg.de) | Tier 2 | sl2cfoam-next cross-validation + EPRL lineage |
| 5 | Goethe Frankfurt — Hyperspace QG | (verify via hyperspace.uni-frankfurt.de) | Tier 2 | General QG fit + GFT/spin-foam |

## Pre-Send Checklist (per email)

- [ ] Subject line specific to recipient's interest
- [ ] One concrete connection to recipient's published work
- [ ] Hedge-disciplined results table (no P=10⁻⁸⁰ / "100% CONFIRMED" /
      "All problems CLOSED")
- [ ] Mention amendments.md retraction as signal of scientific
      maturity
- [ ] Verification command included (clone + 2-second demo)
- [ ] Family-relocation context one paragraph (urgent, not desperate)
- [ ] Repo URL in signature
- [ ] ORCID in signature
- [ ] Two attachments: preprint PDF + executive summary PDF
- [ ] Cc revdrstu@outlook.com for audit trail

## Language Note

These emails are in English. German universities operate in English
at the PhD level for international candidates. The applicant is
learning German (relocation context); Spanish conversational; native
English. No translation needed for the academic outreach.
