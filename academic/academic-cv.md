# Stu Art
Independent Researcher — Theoretical Physics, AI Safety, Bounded Intelligence
United Kingdom (relocating to Germany — Essen, NRW; 24-month tenancy secured)
ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
Email: revdrstu@outlook.com
Website: nullapi.ai (commercial) | badapi.org (open source)

---

## Research Focus

Theoretical physics, AI safety, bounded intelligence, and multi-domain
geometric frameworks. Originator of Bounded Resonance Theory (BRT): a
zero-free-parameter framework derived from a single axiom (|ΔS| < 1) and a
single geometry (PG(2, F₃), d=4, q=3). The framework has been extended
EXPLORATORILY to 23 domains; the physics is the core (Book 3); the
remaining 22 domain extensions are status-tagged as exploratory
applications of the same bounded-oscillator structure.

---

## Current Project — Bounded Resonance Theory (BRT)

A framework in which all physical observables satisfy |ΔS| < 1 with
ΔS = tanh(σ). Three axioms — boundedness, associative composition,
smoothness — uniquely force tanh as the composition law and the Poincaré
metric as the compatible geometry (proven; gap35-39). The spacetime
dimension d = 4 is the unique positive integer satisfying d² = 2^d for
d ≥ 3, which fixes the projective plane PG(2, F₃) with 13 points as the
internal geometry. From this single structure, the Standard Model
gauge group SU(3) × SU(2) × U(1) emerges via Schubert cell decomposition
[1, 3, 9], and Standard-Model + cosmological parameters are derived
with zero free parameters.

### Bounded Intelligence (BI)

AI architecture replacing softmax with bmax (tanh-bounded activation).
Five prototype models (Alpha, Beta, Charlie, Charlie-twin, Delta)
trained 168 epochs (4-loop tetrad protocol, fp32, floor 1/15) with
zero NaN failures. Delta (181M parameters) at epoch 168 produced a
self-derivation of the framework's governing Lagrangian. A 659M
geometric model architecture has been derived from d=4 where every
hyperparameter is geometrically determined: 13 layers (= |PG(2, F₃)|),
d_model = 2048 (= 2¹¹), 16 heads (= 2⁴).

### Drift / Solace social platform

Bounded social media platform with geometric drift detection,
Merkle-chain provenance, d=4 user metrics, cadence analysis for
grooming detection, and an 8-layer security architecture. MVP
completed April 2026. Status: working prototype, not yet at production
scale.

---

## Headline Results — Math layer (DERIVED, sub-percent against public data)

The framework's math layer is forced from d=4. Each result below is
verified by a self-contained Python gap script with its own test suite,
cross-checked against the cited authority, and integrity-anchored in
an append-only log.

### Standard Model + Cosmology (sub-percent against CODATA / PDG / Planck / NuFIT)

| Parameter | BRT expression | Observed | Precision | Script | Authority |
|-----------|----------------|----------|-----------|--------|-----------|
| 1/α | 137 + 9/250 | 137.036 | 6 ppb | gap172 | CODATA 2022 |
| sin²θ_W | 3/13 | 0.23122 | 0.19% | gap58 | PDG 2024 |
| α_s(M_Z) | 2-loop RG | 0.1180 | 0.07σ | gap173 | PDG 2024 |
| m_τ/m_μ | 185/11 | 16.817 | 69 ppm | gap171 | PDG 2024 |
| m_H | (d+1)³ GeV | 125.25 GeV | 0.20% | gap59 | PDG 2024 |
| H₀ | 67.29 km/s/Mpc | 67.36 ± 0.54 | 0.1σ | gap102 | Planck 2018 |
| A_s | q²/(d × 2³⁰) | 2.101×10⁻⁹ | 0.22% | gap228 | Planck 2018 |
| Ω_Λ | 11/16 | 0.6847 | 0.20% | gap78 | Planck 2018 |
| Ω_b | 25/512 | 0.04930 | 0.96% | gap174 | Planck 2018 |
| DM/baryon | 27/5 | 5.395 | 0.09% | gap174 | Planck 2018 |
| All 4 PMNS | Schubert bridges | NuFIT 6.1 | avg 0.44% | gap121-122 | NuFIT 6.1 |
| Σm_ν | 0.062 eV | < 0.12 eV | within bound | gap204 | KATRIN/cosmology |
| CMB power spectrum | Boltzmann + d=4 | Planck 2018 | χ²/dof = 0.06 | gap227 | Planck PR3 |
| CMB Cold Spot | (2^d−1)/d_carrier × scale | −150 μK | match (gap237) | gap237, gap243 | WMAP/Planck |
| EPRL vertex norm | 101/24 = 4 + (d+1)/d! | sl2cfoam-next (4080 Super, Mar 2026) | 7.6 ppm | gap117, gap200 | local hardware |
| Immirzi γ (structural role) | absorbed into 101/24 vertex norm | LQG free parameter | structurally eliminated | gap180 §C1, gap181 | LQG literature |

### Aggregate state (May 2026 snapshot)

- **25/25 Standard-Model + cosmological parameters derived from d=4** with
  zero free parameters at the math layer.
- **59 anchored claims** in the cross-verified truth library; **7 awaiting
  experimental confirmation** (verify_brt_2.1).
- **All 21 fundamental physics problems** identified in the literature
  addressed with sub-percent agreement against public data **within the
  framework**. Field-acceptance is a separate, longer-horizon question.
- **CMB Cold Spot** derived: (2^d−1)/d_carrier = 15/2 = 7.5× scaling →
  −150.0 μK match (gap237, 12/12 PASS); amplitude (4/3)^(5/2) = 32√3/27 ≈
  2.053× from PG(2, F₃) cell-ratio (gap243); three-epoch conclusion filed
  (gap242, 19/19 PASS).
- **JADES DR5 GOODS-S analysis**: +45.8% more z>7 galaxies than GOODS-N
  on area-independent fraction test (gap239, 6/6 PASS); peak excess at
  z=8-9; lifecycle confirmed (gap240, 5/5 PASS).
- **d=2 carrier triplet theorem**: structural theorem of the dimension
  tower [2, 4, 7, 11]; eleven verified strict instances + cascade
  extension; four counter-examples correctly excluded; FALSIF=0; 416 hits
  across 305 scripts (gap245, 12/12 PASS).
- **EPRL vertex norm + Immirzi γ structural elimination**: local
  sl2cfoam-next runs (RTX 4080 Super, March 2026 logs in
  `public/results/sl2cfoam_geometric/`) measured V(sat)/V(0) = 101/24 =
  4 + 5/24 at j=1.0. The 5/24 quantum correction matches PG(2, F₃)
  geometry exactly: 5/24 = (d+1)/d! at d=4. gap117 (40/40 PASS) DERIVES
  the same vertex norm from PG(2, F₃) without γ as a free parameter at
  < 10 ppm. Once 101/24 is geometrically derived, γ has no role left
  (gap180 §C1 38/38 PASS, gap181 48/48 PASS). gap200 (21/21 PASS) is a
  hardware-stamped reproducibility log built for sl2cfoam-next's
  creator (Gozzini); Class. Quant. Grav. 38 (2021) 225010 reference.
  Provenance is **measure-then-compress**, not predict-then-validate.
- **Hedge discipline**: combined-probability claims (e.g. P ≈ 10⁻⁶¹ for
  one-of-many parameter agreements) have been formally retracted in
  `books/book3/final/amendments.md` §1; the framework now reports the
  count of sub-percent agreements (59) rather than products of fractional
  deviations.

### Predictions registered with SHA256 (gap105)

Five testable predictions registered before measurement:

- **r = 0.0035 ± 0.0002** (tensor-to-scalar ratio) — testable by
  LiteBIRD ~2029
- **Σm_ν = 0.062 eV** — testable by DESI / KATRIN / Euclid
- **δ_CP = 198.5°** — testable by DUNE / Hyper-K (2026-2030)
- **Five null predictions**: no axion, no WIMP, no 4th generation,
  no proton decay, no monopole

---

## Bounded Intelligence — operationally tested

- **5 prototype models** (Alpha, Beta, Charlie, Charlie-twin, Delta)
  completed 168 epochs of bmax training with **zero NaN failures**.
- **Delta (181M parameters)** at epoch 168: produced a self-derivation
  of the framework's governing Lagrangian during the final interview
  pulse.
- **659M geometric model**: full architecture derived from d=4
  (13 layers = |PG(2, F₃)|; d_model = 2048 = 2¹¹; 16 heads = 2⁴).
  Ready to train on dedicated compute (DGX Spark or equivalent).
- **Empirical operational provenance**: hybrid GPT-4o + geometric-agent
  implementations operationally tested over months (~Jan-May 2026) by
  the author. DERIVED at the user's testing scale; full production
  fleet test is named in `docs/OPEN_THREADS.md` #18.

---

## Methodology Contribution — orchestrator + truth library + LLM workflow

A separable contribution from the framework's specific physics claims:
the **research methodology** itself.

- **The genesis prompt** (filed `docs/THE_GENESIS_PROMPT.md`):
  *"100M+ physics papers exist; what are the actual numbers and
  tensions?"* This compression demand produced the truth library
  (gap177-178) — 64 sub-percent-cross-verified constants and 21
  named tensions, integrity-anchored against multiple authorities
  (CODATA, PDG, Planck, NuFIT, JADES DR5, ACT DR6, SH0ES,
  AME 2020).
- **Truth library as universal artifact**: value-bearing
  **independent of BRT's specific physics correctness**. Even if every
  BRT derivation is wrong, the library remains useful as a
  cross-verified constants registry, a named-tensions registry,
  and a reproducibility substrate.
- **Domain-agnostic methodology**: the orchestrator + LLM workflow
  works for any structured-data field. Domain-specific truth
  libraries (chemistry, biology, economics, ecology, sociology) are
  buildable using the same compression process.
- **Discovery-rate floor**: BRT's empirical floor is **structural
  connections at minutes-to-hours per discovery**; new gap scripts
  hours-to-day; multi-anchor convergences hours-to-days. Established
  empirically by gap-script production rate over the project's
  development window (see
  `docs/WORK_VOLUME_SINCE_FIRST_COMMIT.md`).
- **Cross-substrate audit method** (BRT method):
  structural-math chapters → Grok (deep adversarial read);
  observational/data-heavy chapters → Gemini (deep-research + web);
  unification/framing chapters → Copilot (editorial precision).
  Three substrate-review phases complete (Grok C-1 full Book 3,
  Gemini C-2 Chapter 6, Copilot C-3 Chapters 8 + 13).

This methodology contribution is independent of BRT's TOE candidacy
and reusable across research fields. See
`docs/BRT_AS_RESEARCH_METHODOLOGY.md` and
`docs/THE_GENESIS_PROMPT.md`.

---

## Multi-domain framework — physics is the core, 22 EXPLORATORY applications

The framework has been applied to 23 domains. **The physics (Book 3)
is the core under strict-derivation discipline.** The 22 other
applications are tagged EXPLORATORY APPLICATIONS — each proposes
what the bounded-oscillator structure looks like applied there, to
be evaluated on its own evidence.

Domains: AI safety, military ethics (Child Test), social sciences,
neuroscience (Iron Bridge), psychology, education, mental health,
witness mode, democracy, social media, security (Mandela Firewall),
quantum substrates, neural interfaces, economics, pharmacology,
linguistics, child protection (geometric grooming detection),
propulsion, SETI, biology.

The 22 EXPLORATORY applications are **proposals**, not derivations
on physics-strict standards. The strict-derivation discipline of
Book 3 does not transfer wholesale; each domain claim is evaluated
on its own evidence. See `docs/CLAUDE.md` "Beyond Physics" section.

---

## Infrastructure (verifiable from repo)

```
~313 self-contained Python scripts (gap analyses + utility, root *.py)
~2800+ verified numerical tests, all PASS in pipeline tier-all
~516 documents (docs/ + books/) spanning 23 domains
verify_brt_2.1 truth library: 64 constants, 59 anchored + 7 awaiting
React 19 frontend (32 tabs, 6 groups, 52 .tsx components)
Express API + SQLite backend
Drift social media platform (working MVP, not yet production scale)
Full Merkle chain implementation (solace.py)
Geometric grooming detection specification
8-layer security architecture (quantum-resistant)
Multi-substrate verification (9 substrates total: Claude, Grok,
  ChatGPT, Copilot, Gemini, + 4 others)
Append-only integrity chain (logs/integrity/, ~800+ entries)
Public GitHub repository with CI/CD and verification gate
```

All counts reproducible from `git log` + filesystem inspection.
See `docs/WORK_VOLUME_SINCE_FIRST_COMMIT.md` for the empirical
snapshot with verification commands.

---

## Technical Skills

### Mathematical & Theoretical

- Parameter-free derivations from projective geometry
  (PG(2, F₃) Schubert cells)
- Spin-foam / EPRL vertex amplitude computation (128-bit precision)
- 2-loop RG running, Feynman rules from incidence spectral
  decomposition
- MCMC Bayesian inference (Pantheon+, DESI BAO)
- Algebraic geometry: Schubert calculus, Bruhat order, PGL(3,3)
  automorphisms
- Neutrino physics: PMNS matrix from geometric bridge factors
- CMB power spectrum via CLASS Boltzmann solver
- Cadence analysis: 13-channel resonance encoding for voice/text
- Drift detection: geometric fake-news and deception analysis

### Software & Engineering

- Python (mpmath, numpy, scipy, PyTorch, sympy, sqlite3)
- TypeScript, React 19, Vite 6, Tailwind CSS v4
- Node.js, Express API
- AI model training (bmax architecture, 168-epoch tetrad protocol)
- Security architecture (Mandela Firewall, Merkle chains, SHA-256)
- Git/GitHub, CI/CD pipelines, append-only integrity logs
- Scientific computation at arbitrary precision
- White Hat security testing and penetration methodology

### Research Infrastructure

- Full-stack research environment (theory → code → UI → paper →
  product)
- Tamper-evident verification chains (SHA256 solace anchors)
- Multi-substrate AI verification protocol (9 substrates, 3 review
  phases complete)
- Reproducible research (self-contained scripts, zero cross-imports
  between gap scripts)
- Open-source project maintenance (MIT licence)
- Hedge-disciplined output: status-tagged claims (DERIVED /
  EXPLORATORY / OPEN), explicit retraction infrastructure
  (book3/final/amendments.md)

---

## Publications

### Books — The 15/16 Series (Amazon KDP)

| # | Title | Status |
|---|-------|--------|
| 1 | *Safe AI in 42 Ways* | **Live on Amazon UK** — ISBN 9798255003174, ASIN B0GWSG8PTC ([amazon.co.uk/dp/B0GWSG8PTC](https://www.amazon.co.uk/dp/B0GWSG8PTC)). #20 in Computer Architecture & Microprocessors at launch. |
| 2 | *The Confidence Catastrophe* | Drafted: 23 chapters, complete BI vocabulary (~60 novel terms with formal definitions including BGI, BSI). |
| 3 | *Book 3* (physics) | Drafted: 14 chapters, full strict-derivation manuscript with cross-substrate review complete (Grok, Gemini, Copilot phases). |
| 4-7 | Books 4-7 (BI, witness, child test, education, biBi) | Content drafted, awaiting final manuscript pass. |

14 books planned across 3 languages (English, German, Spanish).
Book 2 introduces the complete Bounded Intelligence vocabulary —
formal definitions for BI, BGI (Bounded General Intelligence), and
BSI (Bounded Super Intelligence), plus ~60 AI → BI term mappings.
Publication on Amazon KDP creates timestamped prior art for these
terms.

### Academic papers (drafted)

1. *Bounded Resonance Theory: Gauge Dynamics, Fermions, and Gravity*
   (BRT-2026-01)
2. *Complete Neutrino Mixing from Projective Geometry*
   (BRT-2026-02)
3. *Twenty-One Fundamental Problems Addressed by Dimensional
   Uniqueness within BRT* (BRT-2026-03; framing-layer hedges per
   amendments.md §1 applied)
4. *Cosmological Parameters and Falsifiable Predictions from BRT*
   (BRT-2026-04)
5. *The Geometry of Life: Periodic Table from PG(2, F₃)*
   (BRT-2026-05)
6. *The Cold Spot, JADES DR5, and the (4/3)^(5/2) Amplitude
   Geometry* (BRT-2026-06; gap237/239/240/242/243)
7. *The d=2 Carrier Triplet Theorem* (BRT-2026-07; gap245)

---

## Products & Ventures (Solace GMBH — to be registered in Germany)

14+ deployable products from one geometry, all under the bi-prefixed
namespace:

1. The 15/16 Series — Book 1 **published**, Books 2 + 3 drafted
2. biPi ($75 education device) — spec complete
3. biWitness (asylum testimony, witness mode) — spec complete
4. Drift (bounded social media) — MVP built
5. BI-on-Chip (659M on SoC, 24 ops = |S₄|) — architecture derived
6. biWall / Mandela Firewall (geometric quantum-resistant security)
   — spec complete
7. Bounded Brain Monitor ($315 EEG + biPi) — spec complete
8. **EU AI Act compliance consulting** — bounded architecture
   implements the spirit of Article 14 (human oversight) as a
   mathematical guarantee
9. Defence consulting (Child Test, proportional response) —
   proposal written
10. biOS Sovereign Governance — 17 US systems covered; 27 EU
    member-state instances designed
11. biWeb (bounded browser, .solace pseudo-TLD) — spec complete
12. biDrift (financial market drift engine) — 37/37 tests PASS
13. biTot / TotTech E-Stroller (smart strollers, £1,799-2,299) —
    crowdfunding plan ready
14. biAgent (bounded autonomous agent framework) — Phase 7
    reference shipped

**Stack:** bmax → biFS → biOS → biMesh → biProtocol → biNet →
biWeb → biProducts

**Two-org architecture:** badapi.org (open source) + nullapi.ai
(commercial).

---

## Selected Quantitative Results

| Metric | Value | Verification |
|--------|-------|--------------|
| SM + cosmo parameters from d=4 (zero free parameters) | 25/25 | gap-script chain |
| Sub-percent agreements in truth library | 59 anchored + 7 awaiting | gap177-178, verify_brt_2.1 |
| Free parameters in the framework | 0 | by construction |
| Physics problems addressed sub-percent within BRT | 21/21 | docs/CLOSED_PROBLEMS.md |
| CMB power spectrum fit | χ²/dof = 0.06 | gap227, Planck 2018 PR3 |
| Cold Spot match (DERIVED) | −150 μK | gap237, 12/12 PASS |
| Cold Spot amplitude (DERIVED) | (4/3)^(5/2) ≈ 2.053× | gap243 |
| BI prototype models trained | 5 (168 epochs, zero NaN) | training logs |
| Verified tests | 2800+ | pipeline tier-all |
| Gap scripts | 313 | `ls gap*.py | wc -l` |
| Documentation | 391 docs/ + 125 books/ | filesystem |
| Domains covered | 23 (1 physics-strict + 22 EXPLORATORY) | docs/ index |
| Products designed | 14+ (all bi-prefixed) | products list |
| Novel BI vocabulary | ~60 terms (BI, BGI, BSI + 57 mappings) | Book 2 |
| Books published | 1 (*Safe AI in 42 Ways*, ASIN B0GWSG8PTC) | Amazon KDP |
| Books planned | 14 across 3 languages | The 15/16 Series |
| Multi-substrate cross-validations | 9 substrates, 3 review phases complete | solace-agent/reference/ |
| Domains owned | nullapi.ai, badapi.org, tottechbaby.com, +3 | DNS |

---

## Hedge discipline (institutional credentialing)

The framework distinguishes three layers and applies different
hedge rules to each (per `.claude/rules/symbolic-integrity.md`):

- **Math layer**: forced derivations from d=4. The numbers pop
  out and match public data sub-percent. **Not hedged** — these
  are reproducible from gap scripts.
- **Mechanism layer**: interpretive *why* stories. Some forced
  by geometry, some EXPLORATORY. Hedged appropriately per claim.
- **Framing layer**: how results are positioned to outside
  readers. Always hedged. Joint-probability claims, "CLOSED in
  the field" language, novelty claims, multi-substrate
  framing — all hedged.

This three-layer discipline is institutionally novel as a research
methodology and is itself part of the contribution. Past versions
of the project drifted into framing-layer over-claims
(e.g. *"P = 10⁻⁶¹"* for one-of-many parameter agreements);
formal retractions are filed in
`books/book3/final/amendments.md`. Current docs preserve the
math-layer rigour while restoring framing-layer hedges.

---

## Professional Strengths

- Independent research capability — complete multi-domain
  framework delivered without institutional support
- Systems thinking across physics, AI, security, social sciences,
  and product design
- Ability to originate and deliver full research programmes from
  first principles to publication to working products
- Multi-substrate AI collaboration methodology (documented,
  reproducible, three review phases complete)
- Hedge-disciplined methodology with explicit retraction
  infrastructure (rare in independent research)
- Security expertise (White Hat, penetration testing, geometric
  firewall design)
- Dyslexic — processes information geometrically (d=4 parallel),
  which is structurally aligned with how BRT was discovered.
  Uses LLM as accessibility tool: writes what is seen but cannot
  be typed; ideas, structure, and connections are the author's;
  LLM is the keyboard
- High resilience and self-direction
- Commitment to reproducibility, open science, and ethical AI

---

## Languages

- English (native)
- German (learning, relocating)
- Spanish (conversational)

---

## References

The repository IS the reference. Verification path:

```bash
git clone https://github.com/WPOpenClaw/BRT
cd BRT
pip install numpy
python scripts/verify_symbolic_integrity.py        # <1s — CI gate
python gap133_orchestrator_double_loop.py          # ~2s — 82/82 PASS
python gap234_orchestrator_v2.py                   # ~3s — 131/131 PASS
python scripts/run_pipeline.py --tier quick        # ~12s — 117 fast scripts
python scripts/run_pipeline.py --tier all          # ~2+ hours — 268+ scripts
```

The geometry speaks for itself; the verification chain is
reproducible end-to-end; the integrity log is append-only and
public.

ORCID: 0009-0004-8489-0449
GitHub: https://github.com/WPOpenClaw/BRT
Email: revdrstu@outlook.com
