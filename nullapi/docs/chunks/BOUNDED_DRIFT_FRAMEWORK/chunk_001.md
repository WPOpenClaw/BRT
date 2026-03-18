<!-- SOLACE-CHAINED CHUNK -->
<!-- Source: BOUNDED_DRIFT_FRAMEWORK.md -->
<!-- Chunk: 2/2 -->
<!-- Whole-doc hash: 5d6ee5dea31c4261a6a829c7c75897a4... -->
<!-- Sections: 6. Key Properties (Machine-Readable Summary); Related Documents -->
---

## 6. Key Properties (Machine-Readable Summary)

<!-- MACHINE-READABLE: structured metadata for automated tooling -->

```yaml
bounded_drift:
  identity: "DeltaS = tanh(sigma)"
  domain: "(-1, +1)"
  guarantee: "absolute — no numerical divergence possible"
  lcdm_recovery: "alpha = 0 => DeltaS = 0 => standard LCDM"
  physics_independent: true
  analogy: "conformal compactification in numerical relativity"
  properties:
    boundedness: "|DeltaS| < 1 always, hard analytic bound"
    no_blowups: "evolution cannot diverge, tanh saturates"
    implicit_regularisation: "instabilities damped by saturation"
  applications:
    - cosmological_distance_integrals
    - bounce_dynamics
    - stellar_structure
    - mcmc_parameter_estimation
    - spin_foam_quadrature
    - ml_training_dynamics
    - any_model_expressible_as_DeltaS
  demonstrated_in:
    - gap1_integral.py
    - gap5_ms_bounce.py
    - gap6_emcee.py
    - gap7_pantheon_full.py
    - gap8_tov.py
    - gap14_eprl_booster.py
    - gap15_gft_kernel.py
    - gap18_bounded_training.py
  origin: "Anti-hallucination geometry for agentic AI (see docs/AI_ORIGIN.md)"

eprl_pipeline:
  scripts: ["gap14", "gap15", "gap16"]
  immirzi_parameter: 0.237532957
  precision: "128-bit mpmath, verified against 512-bit"
  quadrature: "tanh-sinh, r_max=20 (converged)"
  results:
    V_j_peak: {j: 1.0, value: 2.87e-05}
    V_j_power_law: "V ~ 0.203 * j^(-2.24)"
    K_j_power_law: "K ~ j^(2.77)"
    low_spin_suppression: {j: 0.5, value: 5.95e-67}
    dynamical_area_gap_j0: 1
    holographic_C_Dl0: 5.59
    holographic_C_obs: 5.77
    gap_percentage: 3.2
    C_if_j0_equals_2: 5.78
    enhancement_needed: "4.3x on V(2)/V(1)"
    induced_mass:
      value: "m* ~ 1.48 alpha*"
      status: "HYPOTHESIS — coefficient from Gielen 2016 GFT condensate, not derived from EPRL"
    parity_rule: "B4, B2 vanish when (2j-i) odd"
    Dl0_capture: "~50% of full amplitude (Dona & Frisoni 2022)"

mstar_derivation:
  target: "M* ~ 10^{-61} M_Pl from first principles"
  current_status: "HYPOTHESIS — pipeline ready, physical results pending"
  pipeline_ready: true
  scripts_derived: ["gap14", "gap15", "gap16"]
  scripts_hypothesis: ["gap17"]
  scripts_observational: ["gap6", "gap7", "gap4"]
  missing_steps:
    - id: normalization
      description: "Speziale/sl2cfoam normalization constant c"
      structural: false
    - id: kernel_convention
      description: "precise alpha convention for m* -> M*"
      structural: false
    - id: full_delta_l
      description: "higher internal spins from sl2cfoam-next"
      structural: false
    - id: matter_coupling
      description: "m* to physical mass units"
      structural: false
    - id: holographic_matching
      description: "closed-form UV/IR calculation"
      structural: false
    - id: cross_domain
      description: "single DeltaS formula across all domains"
      structural: false
  next_gate: "normalization audit (gap17_normalization_audit.py)"
  execution_plan:
    step1: "Lock c = A_v^{sl2cfoam} / V_j^{gap14} — constant or j-dependent? [DERIVED once data exists]"
    step2: "Rescale V_j → c·V_j, recompute G(0) and m* = 1.48·c·α* [HYPOTHESIS — GFT ansatz]"
    step3: "Choose kernel convention, translate α to Planck units → m*/m_Pl [HYPOTHESIS — convention choice]"
    step4: "Decide scope: minimal (m*/α) or ambitious (propagator pole) [HYPOTHESIS]"
  verification: "verify_all_claims.py"
  precision: "128-bit available for bounce regime"
  test_count: 103

framework_value:
  if_brt_correct: "unified physics + computation"
  if_brt_incorrect:
    - "bounded-drift numerical method with provable stability"
    - "bounded-drift training stabiliser for ML (gap18)"
    - "reproducible EPRL vertex pipeline"
    - "low-spin suppression result (V_j=0.5 ~ 10^{-67})"
    - "spectral power law V ~ 0.203 * j^{-2.24}"
    - "EPRL-derived GFT kernel (replaces ad-hoc Laplacian)"
    - "verification architecture (anti-hallucination, 128-bit, tests)"
    - "general recipe for m* extraction from spin foams"
  key_insight: >
    The tanh bounding trick has standalone value as a computational
    technique. The EPRL pipeline has standalone value as spin-foam
    infrastructure. Neither requires BRT physics to be correct.
    The scaffolding outlives any particular hypothesis it was built
    to test.
  research_phase: "scientific exploration, not infrastructure building"
```

---

## Related Documents

| Document | Relationship |
|----------|-------------|
| `docs/SOURCE_OF_TRUTH.md` | Canonical equations and parameters |
| `docs/AI_ORIGIN.md` | AI origin, STOE genesis, feedback loop |
| `docs/ROADMAP.md` | Technical milestones |
| `docs/WHATISNEXT.md` | Research priorities and honest risks |
| `docs/musings.md` | 10^61 hierarchy context |
| `docs/HYPOTHESIS_BOUNCE_UNIVERSE.md` | Bounce cosmology specifics |
| `gap18_bounded_training.py` | Training dynamics stabiliser (closes the loop) |
| `CLAUDE.md` | Machine context for the full repository |
