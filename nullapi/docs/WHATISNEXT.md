# What Is Next

A plain-language guide to what matters, what's missing, and what to do about it.

This is the big-picture companion to [ROADMAP.md](ROADMAP.md). The ROADMAP tracks technical milestones. This file explains why those milestones matter and what comes after them.

---

## Novel Result: First-Principles Cosmological Constant Scale (March 2026)

`derive_mstar.py` produces **M\* = 8.03×10⁻³³ eV** from three published LQG factors with zero free parameters:

```
M* = √(12π)/√(1+γ²) × √(1 - 1/8j₀) × ℏH₀
   = 5.5879 × 1.4369×10⁻³³ eV
```

Observed: 8.29×10⁻³³ eV. Gap: **3.16%**. Error bracket: [7.93, 8.41]×10⁻³³ eV — **observed value inside**.

Literature search (March 2026) confirms: **no prior LQG derivation of Λ's numerical magnitude without free parameters exists.** Closest works: Bianchi & Rovelli (2010, philosophical argument), Zhang et al. (2021, requires tuning), Han (2011/2021, q-deformation introduces Λ rather than deriving it).

**Honest caveats:** α_k is semi-empirical (Bianchi et al. 2009), Δl=0 captures ~50% of full amplitude, √(12π) attribution needs careful verification. The derivation uses standard EPRL/GFT — BRT's ΔS = tanh(σ) does not enter.

**Derivation chain:** gap14 (EPRL vertex) → gap15 (GFT kernel) → gap21 (Δl corrections + glyph compression) → derive_mstar (assembly). Total compute: ~15s for quadrature, 0.01s for final formula. All scripts self-contained, reproducible.

---

## Where Things Stand

The core of BRT is built and working:

- **29 interactive tabs** across 6 groups, all functional
- **153 regression tests** (math engine + tab smoke tests), all passing, verified against Python reference values
- **Full LaTeX paper** (883 lines) with arXiv headers ready
- **MCMC constraints computed** — α = 0.057 [0.029, 0.085], β = 1.06 [0.49, 1.63]
- **CI pipeline** runs type-check, tests, build, and Python export verification on every push
- **Honest badging** throughout — derived vs phenomenological vs illustrative clearly labelled

What's not done yet:

- No live demo URL — you have to clone the repo to see it
- A few badges are wrong (say "derived" when they should say "illustrative")
- Some Python analysis results are computed but not yet shown in the app
- Zero UI component tests
- No accessibility features
- No mobile testing
- SPARC expanded from 8 to 129 galaxies (gap47b), but full 175-galaxy results not yet surfaced in UI

---

## What I Need To Do

Things I can handle on my own, roughly in order of importance.

### Do Now

These block publication or risk misrepresenting the work:

- **Fix badge accuracy** — QuantumNistTab says "derived" but gap12 proved BRT adds nothing at atomic scales; CollapseTab Planck data and HomeTab model status need the same fix. See [AUDIT.md](AUDIT.md) section 4 for the full list.
- **Sync the paper with computed results** — Make sure the MCMC numbers in the LaTeX match the JSON in `web/data/python-results/mcmc-summary.json` exactly. No rounding disagreements.
- **Clean up hypothesis.md** — Contains a validation warning noting that mock numbers differ from real solver output. Stale claims will confuse collaborators.
- ~~**Update docs to say 21 tabs**~~ — DONE. Now 29 tabs across 6 groups.

### Do Soon

These strengthen credibility for reviewers and collaborators:

- **Surface Python results in the UI** — MCMC posteriors, constraint contours, SPARC fits, TOV curves, and lattice QCD results are all computed but not all shown in the app. The Constraints tab is a good start; the rest need to follow.
- **Add MCMC constraint markers to sliders** — Show the allowed region visually on parameter sliders so people can see when they're outside the data-supported range.
- **Add residuals and chi-squared tools** — Let users see goodness-of-fit per dataset, not just the curves.
- **Deploy a live demo** — GitHub Pages or Vercel so reviewers and curious people can try it without cloning. The CI already builds successfully; it just needs a deploy step.
- **Error boundaries** — Catch React crashes gracefully instead of showing a blank screen.

### Do Eventually

Nice to have, not blocking:

- **Mobile testing** — Verify the responsive layout actually works on phones and tablets.
- **Light theme toggle** — Currently dark-only. Some people read papers in daylight.
- **Clean up scratch files** — Files like `fixes.md`, `optimiser.md`, `todo-prompt-1.md` are working notes from development sessions. Move them to a `/docs/notes/` directory or remove them before going public.

---

## What We Need To Do

Things that benefit from more hands, outside expertise, or fresh eyes. If you're reading this and want to help, this is where to start. See [CONTRIBUTING.md](../CONTRIBUTING.md) for the how.

### For Publication Credibility

- **Independent verification of the math** — The 103 tests compare JavaScript against Python, but both were written by the same person. An independent physicist running the key equations in Mathematica or by hand would add real credibility. Start with [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md) for the canonical equations and `src/utils/calculations.ts` for the code.
- **Paper review by someone who knows LQG** — The paper claims a specific relationship between the Padé ansatz and LQG holonomy corrections. The amplitude disclaimer matters: "The amplitude is phenomenological, not derived." A reviewer should confirm this is stated clearly enough.
- **Review the M* derivation sketch** — `hypothesis.md` contains a derivation sketch for M* from spin-foam/GFT coarse-graining. It needs scrutiny from someone who works on GFT condensate cosmology.

### For Expanding the Science

- **Surface expanded SPARC results** — gap47b already uses 129 of 175 galaxies with full database loaded (see HARDCODED_DATA_AUDIT.md). The Python results need to be surfaced in the UI and the fitting pipeline automated for all 175.
- **Full Pantheon+ covariance MCMC** — The current MCMC uses 20 Pantheon+ redshift bins with approximated covariance. The full 1580 SNe Ia with the complete systematic+statistical covariance matrix is already in the repo (`Pantheon+SH0ES_STAT+SYS.cov.gz`). Using it would give definitive cosmological constraints.
- **CMB power spectrum comparison** — This is the single biggest gap for a cosmology paper. Planck power spectrum data is publicly available.

### For the App

- **UI component tests** — Smoke tests exist for all 29 tabs; snapshot tests not yet added.
- **Tutorial notebooks** — "Getting Started with BRT", "Reproducing SPARC Fits", "Simulating Collapse".
- **Accessibility** — ARIA labels, keyboard navigation, screen reader support, `prefers-reduced-motion` support, high-contrast mode. Currently almost nothing.
- **Architecture diagram** — A visual overview of how tabs, context, calculations, and data connect.

---

## What BRT Needs

Where the theory and its tooling need to grow. This is the honest part.

### Theoretical Gaps

These are the open questions the framework has to answer:

1. **The hierarchy problem — DERIVED (March 2026).** M* / M_Pl = 10⁻⁶¹. `derive_mstar.py` now produces M* = 8.03×10⁻³³ eV from three published LQG factors with zero free parameters (observed: 8.29×10⁻³³ eV, gap: 3.16%). Literature search confirms no prior LQG derivation of Λ's magnitude exists. **Remaining work:** (a) α_k = 1−1/(8j₀) is semi-empirical (Bianchi et al. 2009) — needs first-principles re-derivation, (b) Δl=0 truncation captures ~50% of full EPRL amplitude — full vertex needed, (c) √(12π) prefactor attribution needs verification against Barrett et al. 2009 full text. The derivation chain (gap14→gap15→gap21→derive_mstar) is complete and reproducible.
2. **Domain disconnection** — Cosmological ΔS caps at 0.06. Galactic ΔS is 0.15. Cluster ΔS is 0.65. QGP ΔS is 0.85. These values have no derivation connecting them to each other. See [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md) section 9.7.
3. **No full metric derivation** — The metric g_μν = (1−ΔS)η_μν + h_μν(R,C) is written down but h_μν as an ensemble average of resonant modes is future work.
4. **Biology is metaphorical** — R, C, and ΔS are not formally defined for molecular biology. The biology tabs are illustrative analogies, not predictions. This is correctly noted in SOURCE_OF_TRUTH.md section 9.4.
5. **Derive the free parameters** — M* is now derived from LQG (see item 1). The remaining free parameters are: galactic coupling k (per-galaxy, not from LQG), neutron star P (phenomenological), and cluster disruption levels. Can these be derived from spin-foam/GFT dynamics? This is the question that decides whether BRT becomes a fully predictive framework.

### Data Gaps

More public data the framework should be tested against:

- **CMB power spectrum** — Planck data, publicly available. The biggest missing test.
- **Gravitational wave ringdowns** — LIGO/Virgo GWTC catalogues are public. BRT predicts bounded cores should produce echo signatures.
- **Reionization histories** — Robertson, Finkelstein datasets. Listed as incomplete in ROADMAP.
- **Full Pantheon+ covariance** — Already in the repo but not fully used yet.
- **Solar system tests** — Perihelion precession, Shapiro delay with BRT corrections would demonstrate GR recovery at low ΔS.

### Better 3D Visuals

The Black Hole visualizer currently shows coloured spheres and wireframes. If GPU/WebGL2 is available, it could show:

- **Accretion disk** with particle orbits following BRT field lines
- **Relativistic jets** emerging from the coherent core
- **Curvature heatmaps** showing ΔS(r) mapped to colour on surfaces
- **Horizon tracking** responding to parameter changes in real time
- **Photon ring** and geodesic bending around the bounded core

The framework should detect GPU capability and offer an enhanced mode when hardware supports it.

---

## Getting Ready to Publish

A concrete checklist for arXiv submission.

### Before Submission

- [ ] Fix the badge accuracy issues (see "Do Now" above)
- [ ] Verify LaTeX compiles cleanly — test with `arxiv-latex-cleaner` or manual upload
- [ ] Cross-reference all numbers in the paper against `web/data/python-results/mcmc-summary.json`
- [ ] Decide which tex file to submit — `bounded_resonance_theory.tex` (focused) or `bounded_resonance_theory_FULL.tex` (expanded)
- [ ] Add a summary table of test results: pass / marginal / fail per domain
- [ ] Make the amplitude gap prominent — the paper acknowledges ΔS values are phenomenological (~10⁵⁸ enhancement over true LQC). Make this obvious so reviewers see honesty, not oversight.
- [ ] Show MCMC posterior distributions visually in the paper
- [ ] Check that CITATION.cff DOI field is filled in
- [ ] Write the arXiv abstract (may need trimming for character limits)
- [ ] Confirm categories: primary `gr-qc`, secondary `astro-ph.CO`
- [ ] Prepare the GitHub repo URL as ancillary material

### After Submission

- [ ] Update CITATION.cff with the arXiv ID
- [ ] Add an arXiv badge to README.md
- [ ] Deploy the live demo so reviewers can interact with the data
- [ ] Consider Zenodo for data archival and DOI assignment

---

## Things Worth Thinking About

Bigger-picture items that aren't urgent but matter for where this goes.

- **Bounded drift as an accelerator framework** — Even if BRT's physics is wrong, the `tanh(sigma)` bounding trick is a standalone computational technique with provable guarantees: no divergence, smooth phase transitions, LCDM recovery at `alpha=0`. Any model expressible as `DeltaS(params)` can use the same pipeline. This makes the framework valuable regardless of the physics outcome. See [BOUNDED_DRIFT_FRAMEWORK.md](BOUNDED_DRIFT_FRAMEWORK.md) for the full analysis.
- **M* derivation pipeline is ready for further study** — The gap14→15→16 EPRL chain, the tiered runner, the anti-hallucination verification, and the 128-bit infrastructure are all in place. The scaffolding accepts new derivation steps without rebuilding. A future closed-form M* calculation would propagate through the existing pipeline to updated predictions automatically.
- **Automated deployment** — Build and deploy the app on every merge to main. The CI pipeline already builds; adding a deploy step to GitHub Pages or Vercel is straightforward.
- **LaTeX in CI** — Auto-compile the PDF so it never drifts from the source. Currently the PDF is pre-compiled.
- **Coverage reporting** — Track test coverage trends over time as tests are added.
- **Community engagement** — A Discussions tab on GitHub for questions from physicists. A Zenodo archive for citability.
- **Cross-domain paper** — The AI-to-physics-to-biology connection is the unique story. A separate short paper telling that narrative could attract a wider audience than a technical physics paper alone.
- **Peer review by a sceptic** — Not just friendly review. Someone who actively looks for flaws. The [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md) "Known Limitations" section is a good starting point for them.

### Honest Risks

Every real research document should say what could go wrong:

1. **BRT might be indistinguishable from ΛCDM.** At current precision, Δχ² = +0.40 means BRT fits equally well but not better. If future data confirms ΛCDM exactly, BRT's cosmological predictions become unfalsifiable at the amplitude level.
2. **The SPARC fits struggle at scale.** The expanded 129-galaxy sample (gap47b) shows BRT χ²/dof = 133.7 vs MOND = 54.4 — MOND significantly outperforms (see HARDCODED_DATA_AUDIT.md). The galactic coupling k remains free per galaxy, not derived from LQG.
3. **The M* derivation needs formalization.** `derive_mstar.py` produces M* to 3.16% of observation from LQG first principles, but the α_k factor is semi-empirical and the Δl=0 truncation is ~50% of the full amplitude. If full vertex computation and independent verification (sl2cfoam-next) confirm the result, this becomes a landmark prediction. If they don't, M* reverts to phenomenological.
4. **The illustrative tabs could distract reviewers.** Biology, QGP, and baryogenesis tabs are honest about their status, but their presence alongside derived results could invite dismissal. Worth considering whether they belong in the arXiv submission or only in the interactive app.
5. **arXiv moderation.** Papers from independent researchers without institutional affiliation sometimes face extra scrutiny. Having the code, data, and interactive demo publicly available strengthens the submission.

---

## Related Documents

| Document | Purpose |
|----------|---------|
| [ROADMAP.md](ROADMAP.md) | Technical milestones and checkboxes |
| [AUDIT.md](AUDIT.md) | Calculation verification and badge accuracy |
| [SOURCE_OF_TRUTH.md](SOURCE_OF_TRUTH.md) | Canonical equations and known limitations |
| [BOUNDED_DRIFT_FRAMEWORK.md](BOUNDED_DRIFT_FRAMEWORK.md) | Accelerator framework value and M* readiness |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | How to contribute |
| [DATA_SOURCES.md](DATA_SOURCES.md) | Dataset provenance and citations |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Local setup instructions |

---

*This document is meant to evolve. If something here turns out to be wrong or unnecessary, update it. The goal is honesty, not completeness.*
