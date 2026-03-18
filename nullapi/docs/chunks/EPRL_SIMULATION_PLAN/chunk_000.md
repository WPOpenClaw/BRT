<!-- SOLACE-CHAINED CHUNK -->
<!-- Source: EPRL_SIMULATION_PLAN.md -->
<!-- Chunk: 1/2 -->
<!-- Whole-doc hash: a6e06aa069de849a0d19e0f94d78c924... -->
<!-- Sections: #Quick verdict; #Why this could be novel (evidence and context); #Precise criteria that must be met to claim novelty; #Experiments to establish (or refute) novelty — ranked by impact; #Potential theoretical implications if confirmed -->
---

### Quick verdict
Yes — the work **appears to contain potentially novel numerical science**, provided the observed \(j=\tfrac12\) suppression and the measured \(V_j\) scaling survive the precision, truncation, and cross‑validation checks described earlier. The repository already has the right ingredients (code, write‑up, visualisation scaffolding) to turn an interesting numerical observation into a robust, publishable result.   [arXiv.org](https://arxiv.org/pdf/2212.14396v1)  [Github](https://github.com/qg-cpt-marseille/sl2cfoam-next)

---

### Why this could be novel (evidence and context)
- **Concrete, testable claim.** A strong suppression specifically at \(j=\tfrac12\) is a crisp, falsifiable statement about the EPRL vertex weight \(V_j\); such targeted numerical claims are valuable when they point to unexpected selection rules or nontrivial prefactors.  
- **Numerical approach matters.** Modern high‑performance EPRL toolchains (e.g., *sl2cfoam* / *sl2cfoam‑next*) emphasise booster decompositions and careful numerical control; new, reproducible deviations from their expected behaviour are worth reporting.   [Github](https://github.com/qg-cpt-marseille/sl2cfoam-next)  [Github](https://github.com/qg-cpt-marseille/sl2cfoam)  
- **Literature space.** Reviews and recent work show active development of numerical methods and discovery of subtle effects (complex critical points, curved geometries, numerical asymptotics). A robust, reproducible suppression that cannot be traced to conventions or numerics would be a novel empirical input to that literature.   [arXiv.org](https://arxiv.org/pdf/2212.14396v1)

---

### Precise criteria that must be met to claim novelty
1. **Precision robustness** — suppression persists as numerical precision is increased (double → quad → arbitrary precision) and relative changes converge to zero.  
2. **Truncation independence** — result stable under systematic increases of cutoffs and quadrature resolution, or extrapolates to a stable limit with quantified uncertainty.  
3. **Normalization / convention alignment** — identical normalization and phase conventions used in reference codes/papers produce the same qualitative effect (so it is not a convention artefact).  
4. **Independent implementation** — reproduced by at least one independent codebase (e.g., sl2cfoam‑next) or by a different numerical method (integration representation vs booster decomposition).   [Github](https://github.com/qg-cpt-marseille/sl2cfoam-next)  [Github](https://github.com/qg-cpt-marseille/sl2cfoam)  
5. **Analytic consistency or explanation** — either an analytic asymptotic argument supports the suppression (saddle point, selection rule) or the numerics motivate a new analytic conjecture.

If all five hold, the result is novel and scientifically significant; if any fail, the observation is likely a numerical artefact or convention mismatch.

---

### Experiments to establish (or refute) novelty — ranked by impact
1. **Precision convergence sweep (fast, high impact).** Evaluate representative boosters at increasing precision; produce convergence plots and recommended working precision.  
2. **Truncation sweep + extrapolation (moderate).** Vary sum/integral cutoffs and quadrature nodes; extrapolate to infinite cutoff and report uncertainties.  
3. **Cross‑implementation check (high effort, decisive).** Reproduce the same evaluation with sl2cfoam‑next or another independent implementation and compare residuals.   [Github](https://github.com/qg-cpt-marseille/sl2cfoam-next)  
4. **Normalization audit (low effort).** Create a short notebook that computes a simple, analytically known limit or identity to verify normalization conventions.  
5. **Full \(j\)-scan with error bars and \(\gamma\) sensitivity (higher effort).** Produce CSVs and heatmaps of \(V_j\) vs \(j\) and \(\gamma\) with propagated uncertainties.  
6. **Asymptotic matching (theory + numerics).** Attempt a saddle‑point or stationary‑phase estimate for the regime where suppression appears and compare exponents/prefactors.

---

### Potential theoretical implications if confirmed
- **Selection rule or dynamical suppression** for low spins could change how boundary states and coarse‑graining are interpreted in spin‑foam amplitudes.  
- **Model‑building consequences** for semiclassical limits: if low‑spin contributions are suppressed, effective large‑spin dominance and the route to Regge geometry could be affected.  
- **Guidance for analytic work**: a robust numerical pattern can motivate new asymptotic analyses or identify missing factors in existing derivations.

---
