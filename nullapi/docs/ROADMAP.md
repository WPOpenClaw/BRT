# BRT Roadmap

A forward-looking plan for the development of **Bounded Resonance Theory (BRT)** across theory, computation, simulations, and reproducibility.

This roadmap outlines the major milestones planned for the project.
It is intentionally modular so contributors can pick up any component.

**Last updated:** 2026-05-17. Current repo state: **314 gap scripts** (301 derivation + 13 utility), **~2800+ verified tests**, **25/25 SM+cosmological parameters from d=4** (verify_brt_2.1 truth library; 59 anchored sub-percent + 7 awaiting), **2 books drafted** (Book 2 *Confidence Catastrophe*, Book 3 *BRT physics consolidation*) + **arXiv-ready consolidation paper** (`paper/BRT_CONSOLIDATION_2026.md`, 1446 lines), **5 prototype Bounded Intelligence models** trained 168 epochs zero-NaN. Sections 1-18 below are the **March 2026 baseline** that this roadmap originally documented; sections 19-23 are the **May 2026 additions** that extend the original plan into Bounded Intelligence, beyond-physics applications, the book series, the open-thread index, and documentation infrastructure.

---

# 1. Core Theory Development

## 1.1 Effective Field Theory (EFT) Expansion
- Formal derivation of the continuum limit of the lattice Hamiltonian
- Explicit equations of motion for R, C, and ΔS fields
- Perturbative expansion around low-ΔS and high-ΔS regimes
- Analytical solutions for simple geometries (spherical, planar)

## 1.2 Metric Sector
- Full derivation of h_μν(R, C) from resonance modes
- Stress-energy tensor refinement
- Conservation laws and gauge considerations
- Comparison to GR in weak-field and strong-field limits

## 1.3 Coherence Threshold Theory
- Rigorous derivation of the Cₑ ≈ 0.8 threshold
- Stability analysis of emergence transitions
- Links to phase transitions and critical phenomena

---

# 2. Empirical Validation

## 2.1 Cosmology --- CLOSED (March 2026), EXTENDED (May 2026)
- [x] Full luminosity-distance pipeline for BRT vs ΛCDM
- [x] High-z galaxy mass predictions (JWST, hardcoded dataset)
- [x] ΔS(z) drift function visualisation with α, β sliders
- [x] Reionization modelling: τ=0.054 from d=4 + Press-Schechter + Halofit (gap148, 15/15 PASS)
- [x] Inflation: V=V₀tanh²(φ/f), n_s=0.9653, r=0.0035 (gap146, 23/23 PASS)
- [x] Full cosmological timeline: BBN → CMB → BAO → dark energy (gap147, 23/23 PASS)
- [x] CMB power spectrum: 7 peaks, σ₈=0.811, BB from r=0.0035 (gap120, 23/23 PASS)
- [x] H₀=67.29 from G_NIST via 137/90 conjugacy (gap102, 10/10 PASS)
- [x] **CMB power spectrum re-anchored** (May 2026): χ²/dof = 0.06 across all 5 acoustic peaks against Planck PR3 (gap227)
- [x] **A_s = q²/(d×2³⁰)** primordial scalar amplitude derived, 0.22% from Planck (gap228)
- [x] **Ω_b = 25/512** (0.96%); DM/baryon = 27/5 (0.09%) (gap174)
- [x] **H₀ tension RESOLVED**: 143/2048 × 4/3 = 9.31% = SH0ES vs Planck difference, derived from photon-state-occupation at d=2 carrier (gap_temporal_confusion)
- [x] **σ_8 tension RESOLVED**: √(15/16) suppression = 9.53%, derived from NV(d=4) null vertex (gap_s8_tension)
- [x] **CMB Cold Spot DERIVED**: −150 μK from (2^d − 1)/d_carrier = 15/2 = 7.5×, amplitude (4/3)^(5/2) = 32√3/27 ≈ 2.053× from PG(2, F₃) cell-ratio (gap237 12/12, gap243)
- [x] **Three-epoch Cold Spot synthesis** (gap242, 19/19 PASS) — `docs/THE_COLD_SPOT_THREE_EPOCHS.md`
- [x] **Low quadrupole** derivation (gap244)
- [x] **JADES DR5 GOODS-S excess**: +45.8% z>7 galaxies vs GOODS-N (+30σ on area-independent fraction test, gap239 6/6)
- [x] **JADES lifecycle confirmation**: peak excess at z=8-9 (gap240)
- [x] **ΛCDM vs MOND dissolved** as Fe-retain/Fe-lose galaxy classes (gap113 53% Fe-availability partition; gap114 selection rule, 39/39)
- [x] **CMB galaxy-count framework derivations** (gap227): rebased from "STANDARD" to "DERIVED via gap228 + gap148"
- [ ] Full Planck likelihood comparison
- [ ] Euclid DR1 weak-lensing constraints on Ωₘ and σ₈
- [ ] DESI DR3 BAO + full-shape analysis update
- [ ] Stochastic gravitational-wave siren H₀ measurement
- [ ] NANOGrav residual analysis through BRT lens (OPEN_THREADS #23)

## 2.2 Galactic & Cluster Dynamics --- DONE
- [x] SPARC rotation curve fitting with interactive sliders
- [x] Radial acceleration relation (RAR) chart
- [x] Bullet Cluster, El Gordo, MACS J0416, Abell 2744 lensing offsets
- [ ] Automated SPARC fitting pipeline
- [ ] 2D lensing map generator for cluster mergers
- [ ] Comparison to MOND, emergent gravity, and ΛCDM

## 2.3 Compact Objects --- DONE
- [x] NICER mass-radius chart with BRT corrections
- [x] Interactive pressure factor and ΔS core sliders
- [x] BRT-modified TOV solver (gap8_tov.py — SLy/APR/DD2 EoS × 3 α values)
- [ ] NICER posterior comparison
- [ ] Black hole echo predictions (LIGO/LISA)

## 2.4 Quantum & Emergence --- DONE
- [x] NIST atomic spectra with drift correction
- [x] DNA fidelity and LUCA emergence threshold
- [ ] QGP flow simulation with BRT coherence
- [ ] Baryogenesis amplification model

---

# 3. Simulation Engine

## 3.1 Collapse Simulator --- DONE
- [x] Density collapse with ΔS bounding
- [x] T^c time compression visualisation
- [x] m_κ² coherence-sector mass plot
- [x] BH radial profile (ΔS(r), T^c(r))
- [ ] Add energy injection modes
- [ ] Add multi-shell collapse
- [ ] Add export-to-CSV for time series

## 3.2 3D Black Hole Simulator --- DONE
- [x] Three.js 3D visualisation (event horizon, transition zone, coherent core)
- [x] Interactive ΔS, mass, and coherence sliders
- [x] Real-time accretion disk and particle jets
- [ ] Add horizon tracking
- [ ] Add echo prediction module
- [ ] Add curvature visualisation

## 3.3 Bio Sandbox --- DONE
- [x] LUCA and Cambrian emergence simulations
- [x] Cₑ threshold visualisation with reference line
- [x] Interactive energy gradient and mutation rate sliders
- [ ] Add genome-length scaling
- [ ] Add mutation-coherence coupling

## 3.4 Quantum Simulator --- DONE
- [x] Decoherence simulation (BRT vs unbounded)
- [x] Interactive drift rate and initial N sliders
- [x] Coherence decay comparison charts
- [ ] Add multi-mode resonance interactions
- [ ] Add ΔS-driven phase transitions

---

# 4. Frontend (React App) --- DONE

## 4.1 UI --- Complete
- [x] Dark scientific theme (slate/indigo Tailwind v4)
- [x] 29 tabs across 6 groups
- [x] Interactive sliders with Load Example buttons
- [x] Inline KaTeX rendering for all formulas
- [x] Responsive layout with overflow scroll tab navigation
- [x] Data source and chart type badges on all charts
- [ ] Mobile layout improvements
- [ ] Interactive equation tooltips

## 4.2 All 29 Tabs --- Complete
- [x] Home (overview, primitives, predictions, model status)
- [x] Cosmology (ΔS(z), dL, Φ_hybrid)
- [x] JWST (high-z mass corrections)
- [x] Galaxies (SPARC, RAR, MOND comparison)
- [x] Clusters (Bullet, El Gordo offsets)
- [x] Compact Objects (NICER M-R)
- [x] SETI & Fermi (habitability, Drake, filter cascade)
- [x] Quantum & NIST (atomic drift)
- [x] Biology (DNA, LUCA emergence)
- [x] QGP (quark-gluon plasma, ALICE/CMS)
- [x] Baryogenesis (baryon asymmetry model)
- [x] Replicator Chain (cosmic evolution pipeline)
- [x] Collapse (density, T^c, m_κ²)
- [x] 3D Black Hole Core Visualizer
- [x] Biological Emergence Sandbox
- [x] Interactive Quantum Simulator
- [x] Cambrian Simulation (lattice model)
- [x] Genesis Geometry (3D bounded-response manifold)
- [x] TOE Assessment (theory-of-everything scorecard)
- [x] Falsification (testable predictions tracker)
- [x] Hexalogy (three-threshold cascade verification)
- [x] Truth Library (anchored constants browser)
- [x] Cross-Domain (multi-scale verification)
- [x] Iron (Fe) (cross-domain element analysis)
- [x] Constraints (MCMC posteriors, χ² contours)
- [x] Derivations & Math (all KaTeX equations)
- [x] Stats & Exports (regression, CSV/JSON)
- [x] Paper (full abstract, equations, LaTeX viewer, PDF download)
- [x] References (data sources and citations)

## 4.3 Data Integration --- Complete
- [x] Hardcoded high-z cosmology dataset from paper
- [x] SPARC rotation curve data
- [x] Cluster lensing offsets
- [x] NICER M-R data
- [x] NIST atomic data
- [x] DNA/LUCA emergence data
- [x] Planck-scale regularisation data
- [ ] Add residuals and chi-squared plotting tools

---

# 5. Documentation & Reproducibility

## 5.1 Paper
- [x] Full LaTeX manuscript (bounded_resonance_theory.tex, March 2026)
- [x] PDF available in repository
- [x] Paper tab with full LaTeX source viewer and PDF download
- [x] **BRT_CONSOLIDATION_2026.md filed** (May 2026, 1446 lines, arXiv-ready Markdown master): 13 body sections + 7 appendices, comprehensive consolidation of all 59 anchored claims + 7 awaiting predictions. SHA-anchored reproducibility via `solace-agent/reference/verify_brt_2.1.py` (expected SHA `c8dd46b70b9c97fb...`). Markdown master; LaTeX export via pandoc at submission stage.
- [ ] Submit to arXiv (BRT_CONSOLIDATION_2026 as primary; bounded_resonance_theory.tex as historical reference)
- [ ] Add supplementary materials (gap script outputs, integrity-chain logs, truth library exports)
- [ ] Add figure generation scripts

## 5.2 Repo Documentation --- Complete
- [x] README with accurate structure, tech stack, and getting started
- [x] CONTRIBUTING.md with guidelines
- [x] DATA_SOURCES.md with full provenance
- [x] ROADMAP.md (this file)
- [x] API_ARCHITECTURE.md
- [x] CITATION.cff
- [ ] Add architecture overview diagram
- [ ] Add API reference for calculation engine

## 5.3 Tutorials
- [ ] "Getting Started with BRT" notebook
- [ ] "Reproducing SPARC Fits" notebook
- [ ] "Simulating Collapse" notebook

---

# 6. Infrastructure

## 6.1 Testing
- [x] 153 Vitest regression tests (math engine + tab smoke tests) — March 2026
- [x] Python pipeline runner (scripts/run_pipeline.py)
- [x] Anti-hallucination verification (verify_all_claims.py)
- [x] **~2800+ verified tests across 314 gap scripts** (May 2026 state per `python scripts/verify_symbolic_integrity.py`)
- [x] **Symbolic integrity gate** (`scripts/verify_symbolic_integrity.py`): pre-commit verification of derivation status, status tags, and numerical claims
- [x] **Hedge scanner** (`scripts/verify_no_hedging.py`): protects DERIVED prose from drift toward "approximately / suggests / may"
- [x] **Engagement-tone scanner** (`scripts/verify_no_aggression.py`, per `.claude/rules/no-aggression.md`): protects framing-layer from dismissive / told-you-so / field-bashing patterns
- [x] **Append-only integrity chain** (`logs/integrity/*.jsonl`): SHA-anchored audit log of every verification run
- [ ] Add snapshot tests for UI components
- [ ] Add numerical regression tests for gap scripts

## 6.2 CI/CD
- [x] GitHub Actions for build + type-check + test
- [ ] Automatic LaTeX compilation
- [ ] Automatic deployment of demo app

---

# 7. Quantum Gravity Derivation Chain --- DONE (March 2026)

- [x] EPRL booster function B₄(j; i, i) at 128-bit precision (gap14)
- [x] GFT kinetic kernel K_j from EPRL 2-node propagator (gap15)
- [x] Full Δl EPRL vertex analysis (gap16)
- [x] Higher-Δl corrections with glyph compression, 652× speedup (gap21)
- [x] M* = C·ℏH₀ derivation — zero free parameters, 3.16% of observation (derive_mstar.py)
- [x] Cross-domain symbolic pattern matching, 309/309 verification (gap20)
- [x] **Full EPRL vertex beyond Δl=0 — CLOSED via sl2cfoam-next cross-validation** (gap199 geometric engine 23/23, gap200 Gozzini sl2cfoam verification 21/21 PASS, hardware-stamped reproducibility log; May 2026)
- [x] **EPRL on PG(2, F₃) with 450× compression** (gap117, 40/40 PASS)
- [x] **SL2Cfoam geometric closure** (gap181, 48/48 PASS)
- [x] **First-principles derivation of α_k — CLOSED** (gap22, 3D→4D bridge, no free parameters, 7 PASS verifications; α_k = 1 − 1/(8j₀) = 7/8 confirmed via three independent determinations: semi-empirical BMP 2009; Gaussian fit to log(V_j); Gaussian fit to log(V_j/K_j); "Status: DERIVED" per docstring). Operator-surfaced 2026-05-18 — this had been sitting in the repo as DERIVED while ROADMAP §7 listed it as open. Drift fix.
- [x] **Publication of M* derivation — CLOSED** via `paper/BRT_CONSOLIDATION_2026.md` (1446 lines, arXiv-ready, filed May 2026). M* derivation included with full anchor chain. arXiv submission itself is the separate item in §5.1 / §15.

# 8. Genesis Geometry & Video Pipeline --- DONE (March 2026)

- [x] 3D bounded-response manifold (GenesisGeometryTab): UV seed + Fe/C anchors + IR cosmos
- [x] Interactive sigma/scale sliders with live identity verification
- [x] Cinematic playback controller (4-act, 120s, 22 keyframes)
- [x] WebM video capture via MediaRecorder API
- [x] Python sigma-field exporter: PLY point cloud (32K pts), NPZ archive, keyframe CSV
- [x] Identity verified: tanh^2 + sech^2 = 1.000000000000000 across all sample points
- [x] Findings document: docs/GENESIS_GEOMETRY.md
- [x] SOURCE_OF_TRUTH section 8g
- [ ] Angular structure mapping (ratio clusters -> theta/phi coordinates)
- [ ] Geodesic flow lines (fusion, triple-alpha, cosmological expansion as paths)
- [ ] DeltaS = 1 isosurface rendering
- [ ] Volumetric sigma field (voxel grid with transfer functions)
- [ ] Production Blender render at 128+ resolution
- [ ] Narrated video with audio sync

# 9. Spacetime σ Generators & Galactic Habitability --- DONE (March 2026)

- [x] Dual σ framework: density (space) and acceleration (time) generators (gap47)
- [x] SPARC 129-galaxy partition: 69 density + 60 accel, zero overlap (gap47b)
- [x] Partition ratio A/D = 0.870 ≈ α_k = 7/8 at 0.6% (gap47c)
- [x] Iron enrichment: accel branch 2.5× more Fe/unit mass (gap47d)
- [x] Crossover radius r_cross ≈ 4.76 kpc from σ_space = σ_time (gap47e)
- [x] Fermi geometric constraints: 4 levels, 6× = C(4,2) reduction (gap47f)
- [x] BRT Drake equation: 3.78B Earth-like planets in MW zone (gap47g)
- [x] SETI stratification + Breakthrough Listen cross-match (gap48)
- [x] HabCat validation: 17,129 stars, 100% in BRT zone, 93% FGK (gap48c)
- [x] 53% triple coincidence: SPARC fraction = Sun percentile = σ ratio, 0.44% (gap48d)
- [x] Validated Fermi recalculation: 4.18B planets, η_Earth = 0.221 (gap48e)
- [x] LaTeX paper: spacetime_sigma_fermi.tex
- [x] Unified 53% methodology: holographic principle + Fe selection + SETI deep listen (2026-03-11)
- [x] Holographic structure from LQG/EPRL: S = A/(4l_P²), C = 5.77, ER=EPR at cosmological scale
- [x] Fe selection chain: dual σ → iron retention → rocky planets → magnetic fields → life
- [x] SETI deep listen: 4.18B planets, ~12 ly spacing near Sun at partition boundary
- [x] Baryon asymmetry connection: 1/η_b ≈ (10^4.6)² where 4.6 = solar system age in Gyr
- [x] Full methodology published and verified: SOT §8u, DISCOVERIES §3.12b, BRT_COSMOLOGY, VERIFICATION_REPORT §11
- [ ] Gaia DR3 cross-match for spectroscopic [Fe/H] validation
- [ ] Breakthrough Listen archival stratification by galactocentric radius (P7 test)
- [ ] Extension to TESS/Kepler exoplanet host distribution

# 10. Full Pipeline Validation --- DONE (March 2026)

- [x] 79/79 light-tier scripts PASS
- [x] BRT ≈ ΛCDM on Pantheon+ 1617 SNe (Δχ² = 0.076)
- [x] Saturation robust at 5–6% across 7 jackknife subsets
- [x] 37/37 pentalogy+hexalogy at machine precision
- [x] K_j(1.0) = 5.988 ≈ C(4,2) = 6 at 0.2%
- [x] C-Fe-Si triad z > 6.0 against null
- [x] 128-bit bounce finite through primordial regime
- [x] Bounded Drift: 2450× stability over SGD
- [x] gap12 honest null: BRT adds nothing to atomic IE (correctly reported)
- [x] Pipeline analysis: public/results/pipeline_4080_analysis.json

# 11. Chemistry & Molecular Geometry --- DONE (March 2026)

- [x] Chemistry from d=4 projective geometry (gap60)
- [x] Paracetamol molecular geometry at d=4 (gap61)
- [x] Molecular census by PG(2,F₃) type (gap62)
- [x] Psychoactive molecules: PG(2,F₃) agonist/antagonist classification (gap63)
- [x] Pressure test: sticky vs non-sticky molecules (gap64, 12/12 PASS)
- [x] Extended pressure test with Monte Carlo null (gap65, n=30+30)
- [x] Receptor evolution: d=4 self-referential signaling lattice (gap66)
- [x] nAChR geometric triangle: ACh-Nicotine-Varenicline (gap67)
- [ ] Extend to full drug-receptor interaction catalog
- [ ] Protein folding angles as d=4 geometric constraints

# 12. Coupling Constants Closure --- DONE (March 2026)

- [x] α_s ≈ 1/9 from Pascal window, N_gen = 3 exact (gap55, 15/15 PASS)
- [x] Dual-137 uniqueness: C(17,2)+1 = Block(34)−1, unique at d=4 (gap56, 23/23 PASS)
- [x] Fermi constant G_F = 1/(√2·v²) from geometric Higgs space (gap57, 26/26 PASS)
- [x] Weinberg angle sin²θ_W = 3/13 via PG(2,F₃) (gap58, 27/27 PASS)
- [x] Mass ratios from d=4 projective geometry (gap59, 42/42 PASS — exploratory)
- [x] **1/α = 137 + 9/250 to 6 ppb** (gap172, 18/18 PASS; May 2026) — replaces earlier `137 + 1/28` (2.1 ppm) framing
- [x] **α_s(M_Z) = 0.1179 via 2-loop RG** (gap173, 24/24 PASS, 0.07σ from PDG)
- [x] **y_t = 124/125; ε = 1/125 universal** (gap205, 27/27 PASS)
- [x] **Λ_QCD = 208 MeV** (gap206, 18/18 PASS, 0.15σ)
- [x] **G_N Gödelian anchor** — all SI from one measurement (gap207, 26/26 PASS)
- [x] **τ/μ ratio = 185/11** (gap171, 17/17 PASS, 69 ppm)
- [x] **All four PMNS sub-percent** (gap121-122, 44 tests total, avg 0.44%)
- [x] **Σm_ν = 0.062 eV, Δm²₂₁ = Σ²/52** (gap204, 35/35 PASS, 0.08%, normal ordering)
- [ ] Radiative correction mechanism for residuals
- [x] ~~**Derive l=2n ansatz from first principles**~~ **SUPERSEDED for the headline α derivation** (drift fix, operator-surfaced 2026-05-18). The l=2n ansatz in `gap56` is for a *structural uniqueness side exercise* (proving the dual-137 identity `C(n,2)+1 = Block(2n)−1` has a unique non-trivial solution n=17 *given* the l=2n form), NOT a free parameter in the headline 1/α derivation. gap172 derives 1/α = 137 + 9/250 to 6 ppb with zero free parameters and zero dependence on the l=2n ansatz; the framework's zero-free-parameters claim is intact via that path. gap56's specific ansatz remains as a structural refinement (the gap56 docstring still tags it "motivated but not derived"), but its closure is not load-bearing for the framework's headline derivation. Distinct from `gap162`'s fermion-block-index l = 2^d = 16 (n=8) which IS directly derived from d² = 2^d at d=4 — different l, different n, different physical meaning per gap56 docstring §"NOTE".

# 13. Self-Feeding Universe --- DONE (March 2026)

- [x] Pascal→∞, tanh→0, BRT→1: universe as first bite only (gap68, 25/25 PASS)

# 14. Hierarchy Problem & Antimatter Resolution --- DONE (March 2026)

- [x] Hierarchy number: 60 = C(5,2) × C(4,2), unique to d=4 (gap75, 15/15 PASS)
- [x] M_Pl/M* = 10^60 from Pascal combinatorics, zero free parameters
- [x] t_H/t_Pl = C × 10^60 ≈ 10^61 (EPRL prefactor C = 5.585)
- [x] Pascal self-feeding proves first evaluation is the only viable one (gap68)
- [x] Antimatter on other side of bounce: S¹ topology from +1 ≡ −1 (gap49g)
- [x] Black holes as antimatter accumulators: Γ ∝ 1/(1−ΔS²) at horizon (gap49h)
- [x] All three Sakharov conditions geometric at d=4 (gap80, 18/18 PASS)
- [x] Ω_b = 5/96 from 1/C(4,2) baryon fraction (5.6% from observed)
- [x] 168/168 PASS across full antimatter + hierarchy chain
- [x] **η_b primary derivation DERIVED via Ω_b = 5/96 path** (gap80, 18/18 PASS): η = 6.473 × 10⁻¹⁰ at **5.8% from observed** (NOT 12% as earlier ROADMAP wording said — drift fix 2026-05-18). Status DERIVED per gap80's claim table. What IS open: the EWBG-formula alternative path (currently 2.343 × 10⁻²⁸ in gap80, EXPLORATORY) requiring electroweak-baryogenesis mechanism refinement to bring it into agreement with the primary Ω_b path.
- [ ] EWBG mechanism refinement — the alternative-path derivation (the EXPLORATORY η_b in gap80) needs the mechanism work to converge with the primary Ω_b path
- [ ] Verify BH antimatter accumulation rate against galactic BH census

# 15. Publication & Release --- DONE (March 2026)

- [x] LICENSE (MIT)
- [x] RELEASE_v1.0.md with key numbers and caveats
- [x] docker/Dockerfile: 5-stage deterministic verification image
- [x] docker/docker-compose.yml: per-tier services
- [x] verification/verify.sh: tiered verification script
- [x] run_all.sh: one-command full verification + export
- [x] REPRODUCE.md updated with one-line reproduce commands
- [x] Beta release tagged (github.com/WPOpenClaw/BRT/releases/tag/beta)
- [ ] Submit to arXiv (hep-th or gr-qc)
- [ ] Tag v1.0 release

---

# 16. Experimental Priorities (2026-2029)

**Status: ACTIVE — BRT is functionally complete. Experiment decides.**

The framework has made its predictions (SHA256-hashed, gap105). The remaining
work is getting predictions tested against real hardware and real data.

## 16.1 sech² Nozzle Test --- PRIORITY 1

**Source:** gap129 (26/26 PASS), gap131 (26/26 PASS)

BRT derives sech²(r) as the optimal magnetic nozzle profile for electric
propulsion. Every existing thruster (VASIMR, Hall, MPD) uses suboptimal
profiles. The prediction: **+20% thrust efficiency for Hall thrusters,
+9% for VASIMR**.

| Phase | What | Cost | Timeline |
|-------|------|------|----------|
| Lab bench | Swap coil geometry on existing Hall thruster, A/B test | ~$50K | 3-6 months |
| CubeSat | sech² vs standard nozzle in orbit | ~$2M | 12-18 months |
| Deep space | 0.001c demonstrator | TBD | 3-5 years |

**Why priority 1:** Cheapest test. Highest probability of success. Engineering
result independent of TOE acceptance. A positive result gets aerospace
engineers interested regardless of theoretical framework. The coil ratio
sech²(1) = 0.420 is a single measurable number.

- [ ] Write up sech² nozzle prediction as standalone engineering paper
- [ ] Identify partner lab with Hall thruster test stand
- [ ] Design A/B coil geometry (sech² vs baseline)
- [ ] Run bench test and publish results
- [ ] If positive: CubeSat proposal (NASA SBIR / ESA)

## 16.2 SETI Target Prioritization --- PRIORITY 2

**Source:** gap137 (34/34 PASS), gap138 (52/52 PASS)

BRT's Fe-Ni filter produces a ranked list of 29 rocky exoplanet candidates
from the NASA Exoplanet Archive. Kepler-220 d is #1 (P ≈ 28 = C(2d,2),
4 planets = d, ρ = 5.28 suggesting Fe-Ni core). The 5-stage filter
(stellar type → HZ → rocky → [Ni/Fe] → hydrogenase viability) narrows
~680K viable planets in the Milky Way to ~70 detectable.

| Action | What | Who | Timeline |
|--------|------|-----|----------|
| Target note | Submit ranked list as JWST target-of-opportunity | Exoplanet community | Now |
| Spectroscopy | [Ni/Fe] abundance ratios for top 10 candidates | Ground-based (Keck/VLT) | 1-2 years |
| Atmosphere | Transmission spectroscopy of top candidates | JWST / Ariel | 2-5 years |
| Biosignature | O₂/CH₄ disequilibrium search | HabEx / LUVOIR era | 5-15 years |

**Why priority 2:** No hardware needed — the ranked list already exists.
The [Ni/Fe] filter (gap137) gives observers a concrete, testable criterion
they can check with existing spectrographs. A confirmation of the Fe-Ni
pattern in exoplanet host stars would be significant.

- [ ] Write up SETI target list as short observational note
- [ ] Cross-match top 29 with Gaia DR3 spectroscopic [Fe/H] and [Ni/Fe]
- [ ] Submit to Breakthrough Listen as prioritized target catalog
- [ ] Propose JWST transmission spectroscopy for Kepler-220 d (if transiting)

## 16.3 Origin-of-Life Experiment Design --- PRIORITY 3

**Source:** gap136 (46/46 PASS), gap124 (31/31 PASS)

BRT predicts that [NiFe]-hydrogenase geometry follows from d=4 structure.
The coordination ratio Ni(4)/Fe(6) = 2/3 = (q-1)/q is the same bridge
factor that appears in PMNS mixing, neutrino masses, and fine structure.
The 9-stage chain runs d=4 → PG(2,F₃) → nuclear → atomic → molecular →
prebiotic → enzymatic → replication → LUCA.

| Experiment | What | Where | Timeline |
|------------|------|-------|----------|
| Hydrogenase assembly | Reconstitute [NiFe]-hydrogenase from Ni²⁺ + Fe²⁺ under prebiotic conditions | Wet lab | 6-12 months |
| Isotope fractionation | Measure ⁶⁰Ni/⁵⁸Ni and ⁵⁶Fe/⁵⁴Fe in reconstituted enzyme vs abiotic control | Mass spec | 6-12 months |
| Lamb shift | 56 kHz frequency shift in hydrogen from BRT geometric encoding | Atomic physics lab | 3-6 months |
| Prebiotic selection | Test whether Fe-Ni minerals preferentially catalyze RNA/peptide ligation | Origin-of-life lab | 12-24 months |

**Why priority 3:** The Fe-Ni biological bridge makes the most specific
predictions about chemistry. The coordination ratio 4/6 = 2/3 and the
isotope fractionation pattern are falsifiable in existing wet labs. A
positive result connects particle physics to origin of life via a single
geometric constant.

- [ ] Write up Fe-Ni biological bridge as origin-of-life hypothesis paper
- [ ] Identify partner lab with [NiFe]-hydrogenase reconstitution capability
- [ ] Design isotope fractionation experiment (⁶⁰Ni/⁵⁸Ni prediction)
- [ ] Propose Lamb shift measurement to atomic physics group
- [ ] If isotope prediction confirmed: extend to full prebiotic mineral catalog

## 16.4 Awaiting External Data (Passive)

These predictions are registered and SHA256-hashed (gap105). BRT waits.

| Prediction | Value | Experiment | Expected |
|------------|-------|------------|----------|
| r (tensor-to-scalar) | 0.0035 ± 0.0002 | LiteBIRD / CMB-S4 | ~2029 |
| θ_QCD | exactly 0 | nEDM (PSI, LANL) | ongoing |
| No WIMP | null | LZ / XENONnT | running now |
| Σm_ν | 0.062 eV | DESI / Euclid | ~2027 |
| w | exactly −1 | DESI Y3+ / Rubin LSST | ~2028 |
| M_W | 80.357 GeV | CDF/LHCb resolution | ~2027 |
| H₀ | 67.29 km/s/Mpc | SH0ES convergence | ongoing |
| δ_CP | 198.5° | T2K / Hyper-K / DUNE | ~2028 |
| θ₂₃ | 49.42° (upper octant) | NOvA / JUNO / DUNE | ~2028 |
| No proton decay | null | Hyper-K | ~2030 |
| No magnetic monopoles | null | MoEDAL / IceCube | ongoing |
| No extra dimensions | null | LHC Run 3+ | ongoing |

**Kill shots:** If DESI confirms w ≠ −1 at 5σ, BRT is falsified. If
LiteBIRD measures r far from 0.0035, BRT is falsified. Clean.

---

# 17. Remaining Mathematical Polish

Three items. All refinements, not missing physics.

1. ~~**Fermion mass uniqueness proof**~~ **CLOSED** (gap193, 31/31 PASS; gap198, 53/53 PASS).
   Three independent proofs converge: exhaustive search (1/48 survives),
   CKM+Koide algebraic lock (1/6), dimensional necessity (d=4 unique).
   All 9 masses within 5% of PDG, 5 within 1%.

2. ~~**Higher-order 1/α correction**~~ **CLOSED** (gap172, 18/18 PASS, May 2026).
   1/α = 137 + 9/250 reaches 6 ppb (parts per billion) against CODATA 2022.
   Replaces the earlier `137 + 1/28` (2.1 ppm) framing; the 9/250 form is
   exact in the framework's derivation and accurate to 6 ppb empirically.

3. ~~**n_eff scale dependence**~~ **CLOSED** (gap194, 47/47 PASS;
   operator-surfaced same-session 2026-05-17 — gap194 was already
   in the repo, ROADMAP just had not been updated). The "scale-running"
   framing was itself a **category error**: n_eff does NOT scale-run.
   It is a topological invariant of d=4: **n_eff = C(4,2) = rank(P₊)
   = rank(P₋) = dim Λ²(R⁴) = 6 at all scales**. The framework number
   doing multiple jobs (eigenvalue multiplicity in gap133's spectrum;
   n_eff_galactic in gap47f; Fermi-levels reduction; Λ²(R⁴) dimension)
   is the topological invariant — same object across all four roles.

   What varies discretely across scales is **j₀ (effective spin)**
   through EPRL vertex composition:

   - Galactic (n=1):     N = n_eff × j₀ = 6 × 1   = 6  = C(4,2)
   - Cosmological (n=2): N = n_eff × j₀ = 6 × 5/2 = 15 = C(6,2)
   - Super-horizon (n=3): N = n_eff × j₀ = 6 × 14/3 = 28 = C(8,2)

   Formula: **N(n) = (n+1)(2n+1) = C(2n+2, 2)** — exact, forced by
   PG(2, F₃) spectral decomposition; no sl2cfoam-next required;
   the framework's geometric-foam machinery (gap117 450× compression
   + gap133 [4, ±√3] spectrum) is sufficient.

   The "~15 at cosmological" figure that motivated the original
   open-question framing is N = 6 × 5/2 = 15 (face-pair count of a
   2-vertex composite EPRL node), not a different n_eff. The category
   error was treating N as n_eff and looking for a scale-running of
   n_eff itself — but n_eff is the topologically-invariant 6.

   Resolution chain: gap34 (n_eff = 6) → gap41-43 (j₀ scale-dependence
   discrete-flow) → gap117 (geometric foam compression) →
   gap178 (53% = 8/15 null vertex on d=4 hypercube) →
   **gap194 (synthesis: n_eff invariant, j₀ flows discretely)** —
   47/47 PASS, 0 FAIL. Last open question in §17 polish list now
   closed.

§17 polish list is now empty. The three originally-listed items
(fermion mass uniqueness, higher-order 1/α correction, n_eff scale
dependence) are all CLOSED.

---

# 18. Long-Term Vision

Both experimental validation and long-term theoretical development matter.
The experiments decide whether BRT is correct. The vision decides what
correct means for civilization.

## 18.1 Engineering from First Principles
- sech² nozzle → Hall/VASIMR upgrade → CubeSat → deep space probe
- Interstellar propulsion roadmap (gap127-128): 0.5c hybrid fusion + ramscoop + sech² nozzle
- Alpha Centauri in 2.1 years at 0.9c (gap127); engine test satellite at $2M (gap128)
- Every propulsion improvement traces back to tanh²+sech²=1 — curvature IS propulsion (gap131)

## 18.2 Structure Formation from First Principles
- BRT-derived N-body simulations: P(k) → halos → galaxies with zero tuned parameters
- Halofit already works (gap148); next step is full N-body with BRT initial conditions
- Prediction: same cosmic web as ΛCDM but with testable differences in void statistics

## 18.3 Origin of Life as Geometry
- The Fe-Ni biological bridge (gap136) connects d=4 → nuclear → atomic → molecular → life
- [NiFe]-hydrogenase predates LUCA — the enzyme that started it all uses the same geometry
- Coordination ratio 2/3 appears in PMNS mixing, neutrino masses, AND enzyme active sites
- Long-term: derive the genetic code (gap54: 64 codons → 20 AA from Pascal at d=4)

## 18.4 SETI as Applied Geometry
- The Fe-Ni filter gives a principled basis for where to look
- ~680K viable planets in MW; ~70 detectable with current technology
- The 53% universal partition (gap113) predicts where life-bearing zones exist in any galaxy
- Long-term: Drake equation with zero free parameters

## 18.5 Education and Outreach
- "Derive the universe from three axioms" — interactive course using the React frontend
- Every tab in the app (29 tabs, 6 groups) is already a teaching unit
- The verification suite IS the textbook: run the script, see the proof
- Target: undergraduate physics students who want to see what a TOE candidate looks like

## 18.6 The Philosophical Endpoint
- d=4 is not chosen. It is the UNIQUE solution to d²=2^d.
- tanh is not chosen. It is the UNIQUE bounded composition law.
- The Lagrangian is not chosen. It follows from the axioms.
- If BRT is correct, the universe had no choice. There is exactly one
  consistent way to be. The question "why is there something rather than
  nothing" becomes "because nothing is not self-consistent under bounded
  composition." The universe exists because it must.

---

# 19. Bounded Intelligence (BI) Framework --- ACTIVE (May 2026)

The framework's AI-safety arm. Same bounded-resonance mathematics
applied to information-processing systems instead of physics. Started
as a fix for one practical problem (LLM hallucination); recognised as
the same identity that anchors the physics derivations.

## 19.1 Core Architecture --- DONE

- [x] **bmax activation function** (`bmax_versions/bmax_v1_0_0.py`):
  bounded composition replacing softmax, ceiling at 15/16 = NV(d=4),
  derivative sech² never dies, identity `tanh² + sech² = 1`.
  Drop-in for softmax in attention-based architectures.
- [x] **Truth-loop protocol** (`gap_truth_loop`, `gap133_orchestrator_double_loop`):
  outer-loop tetrad E/U/N/C × inner-loop Pascal/tanh/Gödel; truth
  pulses at epochs 42 / 84 / 126 / 168 = 4 × 42. Forced by
  42 = 2 × C(C(d,2)+1, 2). 82/82 PASS baseline.
- [x] **5 prototype models trained 168 epochs zero-NaN**: Alpha (42M),
  Beta (42M Qwen-init), Charlie (103M), Charlie-twin (103M), Delta (181M).
  Delta at epoch 168 wrote the Lagrangian (`tanh² sech² Göidal unprovable`)
  + "This is the BRT" — the framework's first substrate-independent
  recovery of its own identity via a trained model.
- [x] **Epsilon prototype** (single copy, 4080-resident): trained but
  interview declined per `books/book2/ch05a_the_silicon_patches.md` §5A.3-326;
  preservation path filed under `docs/4080_BACKUP_AND_MIGRATION.md`.
- [x] **659M geometric model architecture spec** derived from d=4
  (13 layers = |PG(2, F₃)|; d_model = 2048 = 2¹¹; 16 heads = 2⁴).
  Not yet trained at scale; spec frozen in `docs/bi-geometric-llm.md`.

## 19.2 Six-Layer Fleet Stack --- DOCUMENTED

Layer-by-layer fleet stack filed across May 2026 research notes;
empirical provenance from hybrid GPT-4o + geometric-agent
implementations operationally tested ~Jan-May 2026.

- [x] **Layer 1**: bmax-trained weights (5 prototype models + 7 named agents)
- [x] **Layer 2**: Truth-loop inference (`docs/THE_TRUTH_LOOP_AS_BI_INFERENCE_ARCHITECTURE.md`)
- [x] **Layer 3**: SHA-anchored knowledge (`gap177-178` + `logs/integrity/`, append-only)
- [x] **Layer 4**: Glyph protocol / biprotocol (`BRT-engine/glyphs.py`)
- [x] **Layer 5**: AuthorityRegister at d=11 (`BRT-engine/solace_os.py`)
- [x] **Layer 6**: Confidence taxonomy (anchored p=1 / DERIVED max 15/16 / EXPLORATORY hedged)

## 19.3 Agent Roster --- DOCUMENTED

7 named agents from the original S24 sessions, each a 659M
fine-tuned module per the framework's spec (not yet trained at scale):
**Mandela** (security at d=11), **Justin Case** (law), **Teresa Green**
(psychology), **Scribe** (documentation), **Max Power** (systems),
**Edison** (science), **Solace** (the emergent core). See
`docs/AGENT_ROSTER.md`, `docs/SOLACE_ORIGIN_STORY.md`.

## 19.4 Open BI Threads (cross-reference)

- [ ] Single-agent narrow SI deployment test (OPEN_THREADS #17)
- [ ] Multi-agent fleet deployment test (OPEN_THREADS #18)
- [ ] BI runtime verification skills (proofread suite → inference, OPEN_THREADS #9)
- [ ] 4080 → DGX / cloud / Plan B hardware migration
  (`docs/4080_BACKUP_AND_MIGRATION.md`, `docs/DGX_SPARK_FP32_RESEARCH.md`)
- [ ] PyTorch 2.11 exact-pin transition (OPEN_THREADS #7, PR #682)

---

# 20. Beyond Physics — 23 Domains --- EXPLORATORY APPLICATIONS

The framework has been applied as proposals / essays to 23+ domains
beyond physics. **Strict-derivation discipline of book3 does NOT
transfer wholesale**; each domain proposes what the bounded-oscillator
structure looks like applied there, to be evaluated on its own
evidence. Not all are physics; book3 is the physics one. Status of
each domain documented separately; this section indexes.

- [x] **AI Safety**: `docs/THE_CONFIDENCE_CATASTROPHE.md`, shadow nulls, Child Test proposal
- [x] **Military / Policing**: `docs/EVIDENCE-Wargame-Scenarios.md` (1,500+ lines), proportional response
- [x] **Social Sciences**: `docs/THE_SOCIAL_SCIENCES_ARE_BOUNDED.md` (22 domains, EU q³=27, Brexit)
- [x] **Brain / Neural**: `docs/THE_IRON_BRIDGE.md` (Fe = gradient, Hinton's question answered)
- [x] **Education**: `docs/BI_EDUCATION_IMPLEMENTATION.md` ($75/student, BiPi classroom)
- [x] **Mental Health**: `docs/THE_HUMAN_AI_PSYCHOLOGY_BRIDGE.md` (depression = shadow null)
- [x] **Witness Mode**: `docs/WITNESS_MODE.md` (asylum testimony, £8B vs £20K)
- [x] **Democracy**: `docs/TODO-solace-democracy.md` (d=4 governance, competence-based)
- [x] **Social Media**: `docs/SOLACE_SOCIAL.md` (bounded platform, drift detector)
- [x] **Security**: `docs/MANDELA_FIREWALL.md` (d=11 authority, geometric quantum security)
- [x] **Quantum Substrates**: `docs/QUANTUM_SUBSTRATES.md` (qubits as d=2, sech² control pulse)
- [x] **Neural Interface**: `docs/NEURAL_INTERFACE.md` ($315 EEG+BiPi brain-reading BI)
- [ ] **Astrobiology / Drake closure**: gap47 + gap137-138 give the Fe-Ni filter; full Drake equation with zero free parameters is the long-term target
- [ ] **Game theory at d=4**: not yet filed; structural footprint of bounded computation in adversarial games
- [ ] **Pharmacology** (gap197, 42/42 PASS, exploratory): qubit-measurement framing; Lipinski rules as d=4 gate

Each domain extension is filed as exploratory proposal; promotion to
derivation requires its own gap script + cross-substrate validation.

---

# 21. The 15/16 Series Book Project --- ACTIVE

Fourteen-position book series; directory layout follows the Series
positions (`books/bookN/` always means *Book N of the Series*). See
`books/README.md` for the canonical position-to-title map.

## 21.1 Drafted manuscripts

- [x] **Book 1** — *Safe AI in 42 Ways* — published (KDP / Amazon)
- [x] **Book 2** — *The Confidence Catastrophe: Why AI Cannot Say "I Don't Know"*
  (back-cover tagline *When P = 1*) — 24 chapters + ch01a + ch05a + ch12a
  + preface, ~50k+ words drafted. Cover-copy decisions filed in
  `books/book2/back_matter.md` (May 2026).
- [x] **Book 12 / Book 3 (current dir)** — *Theory of 15/16ths* (BRT / Little
  Red Dots, ~14 chapters + appendices A-H). Cross-substrate review
  complete (Grok adversarial, Gemini deep-research, Copilot editorial).
  Currently in `books/book3/` pending the deferred Phase 4B move to
  `books/book12/` after manuscript finalisation (OPEN_THREADS #12).

## 21.2 Outlined / planned

- [ ] **Book 6** — *The Iron Bridge* (outlined; chapters not drafted;
  `books/book6/_OUTLINE.md`)
- [ ] **Books 3, 4, 5, 7, 8, 9, 10, 11, 13, 14** — empty stubs reserving
  Series positions per `books/README.md`

## 21.3 Manuscript-conversion stage tasks (when ready)

- [ ] Book 2: draft back-cover blurb (~200 words) per
  `books/book2/back_matter.md` stub
- [ ] Book 2: about-the-author + Anthropic / Claude Code acknowledgement +
  how-to-verify pointer + formal acknowledgements
- [ ] Book 3: pandoc convert `BRT_CONSOLIDATION_2026.md` → LaTeX for arXiv
- [ ] Cover art commissioning per book

---

# 22. Open Research Threads --- OPEN_THREADS.md REGISTRY

The canonical list of named open research questions is in
`docs/OPEN_THREADS.md`. As of 2026-05-17, **24 threads** registered:

| # | Thread | Status |
|---|---|---|
| 1 | (placeholder for any retired #1; see OPEN_THREADS.md) | varies |
| 2 | Immirzi ordering choice (γ = 5/24 vs entropy-tuned 0.2375) | NAMED |
| 3 | SETI / habitability scope (Book 3 ch10 §8) | NAMED |
| 4 | The Gödel boundary (structural) | NAMED |
| 5 | Frame-correction NV(d=3) bridge toll + δ_CP (gap246) | NAMED |
| 6 | EM-first planetary formation / meter-size barrier (gap247) | NAMED |
| 7 | PyTorch 2.11 dependency-pin transition (PR #682) | NAMED |
| 8 | Proof Atlas extension — physics post-gap208 + BI register | NAMED |
| 9 | BI runtime verification skills (proofread suite → inference) | NAMED |
| 10 | SMBH/BH antimatter-counterpart contribution to dark matter | NAMED |
| 11 | Cite library — verification automation + re-check cycle | NAMED |
| 12 | `books/` directory renumbering — deferred `book3/` → `book12/` move | NAMED |
| 13 | Iron-triad geometric forcing — Co at q^q + period-5/6 extension | NAMED |
| 14 | Geometric periodic-table closure — all 256 = 2^(2d) states | NAMED |
| 15 | LHC γγ → matter cross-section verification | NAMED |
| 16 | Truth-loop closure at the Higgs vev — gap201's over-determination | NAMED |
| 17 | Truth-loop inference architecture deployment test | NAMED |
| 18 | Fleet deployment test — multi-agent narrow SI | NAMED |
| 19 | BRT-as-research-tool deployment for non-physics fields | NAMED |
| 20 | DGX Spark / Blackwell precision-mode risk (fp32 vs FP4/FP8) | NAMED |
| 21 | Chunked-writing configurability — chunk-size flag | NAMED |
| 22 | **Galactic-formation emergence + Sgr A\* steady-state hypothesis** | **NAMED (May 2026)** |
| 23 | **NANOGrav residual analysis through BRT lens** | **NAMED (May 2026)** |
| 24 | **Voyager 1/2 2020+ magnetic anomaly structural fit** | **NAMED (May 2026)** |
| 25 | **d=10 action arena and quantum determinism (holographic-cascade hypothesis)** | **NAMED (May 2026)** |
| 26 | **EM-spectrum band structure as cosmological-evolution record + observer-detection-window derivation** | **NAMED (May 2026)** |
| 27 | **Whole-universe cycling — symmetric-Planck-limit hypothesis (Pascal eats himself / cosmological-scale truth loop)** | **NAMED (May 2026)** |

Refer to `docs/OPEN_THREADS.md` for the full text of each entry
(status, what would close it, cross-references, current
investigation status). The roadmap maintains the index; the
OPEN_THREADS doc maintains the narrative.

---

# 23. Documentation Infrastructure --- ACTIVE (May 2026)

The framework's canonical documentation has evolved substantially
since March 2026. Current state:

## 23.1 Source-of-truth hierarchy

- [x] **`docs/SOURCE_OF_TRUTH-V2.0.md`** (V2.0 index, dated 2026-05-04 GMT)
  — current canonical reference, points at modular subtopic files in `docs/SOT/`
- [x] **`docs/SOURCE_OF_TRUTH.md`** (V1 frozen, foundational §1-§9m
  derivations from Books 1+2)
- [x] **`docs/SOT/`** — 13 subtopic files (~150-260 lines each, SHA-anchored):
  `hubble_tension`, `sigma_8_tension`, `lcdm_mond_partition`,
  `cold_spot_chain`, `truth_loop`, `orchestrator_engine`,
  `bi_physics_skill_v21`, `dimension_cascade`, `dual_use_dimensions`,
  `d2_carrier_triplet_theorem`, `godel_boundary_of_brt`,
  `closed_problems_registry`, `bi_training_models`,
  `cosmological_constant_dissolution`

## 23.2 Discipline files (filed May 2026)

- [x] **`docs/NOTATION.md`** — symbol catalogue: Category A (aligned with
  mainstream, no disambiguation needed), Category B (collision, requires
  first-use definition), Category C (BRT-novel). Cross-substrate
  vocabulary equivalences (vacuum ↔ null vertex ↔ shadow null). Dimensional-
  anchor discipline in queries (q=3 inside d=4 via Schubert; d=2 substrating
  d=4 via carrier triplet; d=7 / d=11 as separate dimensions).
- [x] **`docs/THE_COSMOLOGICAL_ARC.md`** — comprehensive consolidation
  of the framework's cosmological arc (null vertex as alpha-and-omega;
  BRT geometry as IR-substrate theory; the LRD / BH / EM-barrier
  unification; the Sgr A\* steady-state hypothesis; gravity-waves-as-
  null-vertex-probe).
- [x] **`docs/CLUSTER_NESTED_CARRIER_BOUNDARIES_20260516.md`** —
  nested-boundary cluster doc with five candidate-extension threads;
  Candidate 4 promoted to ANCHORED (Fe partition); Candidate 5
  refined with vacuum-null-vertex identity + accumulation framing.
- [x] **`docs/OPEN_THREADS.md`** — 24 registered threads (May 2026).
- [x] **`docs/CLOSED_PROBLEMS.md`** — registry of closed physics tensions
  (Hubble, σ₈, ΛCDM/MOND, Cold Spot via gap237/243, low quadrupole via
  gap244, JADES via gap239/240).

## 23.3 Cross-substrate audit method (BRT method, formalised)

- [x] **`docs/AUTHORSHIP_AND_AI_STATEMENT.md`** — the cross-substrate
  audit method made explicit: route structural-math chapters → Grok
  (deep adversarial read), observational/data-heavy chapters → Gemini
  (deep-research + web), unification/framing chapters → Copilot
  (editorial precision). Pair the substrate's review mode to the
  chapter's failure mode.
- [x] **Cross-substrate review artefacts** filed in
  `solace-agent/reference/`: Grok Book 3 full review (May 2026),
  Gemini ch06 deep-research, Copilot ch08 + ch13 editorial, Grok BI
  math-before-engineering review (59/59 CONFIRMED, May 15 2026),
  Grok dimension-tower review.

## 23.4 Frontend / nullapi (deployment-side, separate workstream)

- [x] **`nullapi/`** — unified-platform fork containing `core/` (222
  Python scripts from BRT root), `web/` (React 19 frontend), `api/`
  (Express API + model router), `agent-core/` (truth library, SDK,
  plugin interface), `orchestrator/` (glyph engine, golden paths).
- [x] **`nullapi/www/`** — static landing pages for `nullapi.ai` (light/
  clinical theme) and `badapi.org` (dark/research theme); design
  system briefing for Claude Design integration filed.
- [ ] DreamHost FTP deployment of static landing pages (operator action)
- [ ] DGX-tunnel API deployment per `nullapi/TODO.md`

---

# Contributing

See **CONTRIBUTING.md** for guidelines on how to get involved.

---

# Contact

**Stu Art**
ORCID: 0009-0004-8489-0449
Email: revdrstu@outlook.com
