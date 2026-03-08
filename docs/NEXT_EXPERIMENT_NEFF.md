# Next Experiment: n_eff Scale-Dependence Activation Curve

> **Status:** Planned — awaiting sl2cfoam-next infrastructure
> **Priority:** Highest-value open physics question in BRT
> **Depends on:** gap34_pairwise_proof.py, sl2cfoam-next (Julia)
> **Anchored predictions:** SOURCE_OF_TRUTH.md §9b (P1–P5)

---

## The Question

Why does the effective pair activation number n_eff = 6 at galactic scale
but ~14.9 at cosmological scale?

BRT's bounded response operates at every scale, but the number of
effectively activated face-pair correlations in the EPRL 4-simplex vertex
appears to depend on the coarse-graining scale mu. At galactic scales,
C(4,2) = 6 pairwise couplings dominate (yielding alpha_k = 5/6). At
cosmological scales, C_obs = 5.77 implies n_eff ~ 14.9 (yielding
alpha_k ~ 0.933).

## What We Know

| Scale | n_eff | alpha_k = 1 - 1/n_eff | Source |
|-------|-------|------------------------|--------|
| Galactic (rho_kappa) | 6 | 5/6 = 0.8333 | gap32 + gap33 + gap34 |
| Cosmological (C_obs) | ~14.9 | ~0.933 | gap34 (from C_obs = 5.77) |

The 1/24 trilogy (gap32-33-34) established the galactic value through
three independent routes:
- gap32: rho_kappa ratio scanning (0.06% SPARC match)
- gap33: 1/24 = 1/C(4,2) - 1/(2*4) from 4-valent node combinatorics
- gap34: Delta_l > 0 breaks face degeneracy (71% Plancherel weight)

## The Experiment

### Objective
Determine whether n_eff(mu) flows monotonically from 6 (galactic) to ~15
(cosmological) as the coarse-graining scale mu increases.

### Method
1. Install sl2cfoam-next (Julia package) with GPU support
2. Compute EPRL vertex amplitudes at varying coarse-graining scales
3. At each scale, extract the effective number of correlated face pairs
4. Plot n_eff(mu) vs coarse-graining scale
5. Test each of the 5 falsifiable predictions (P1-P5)

### Pass/Fail Criteria (from SOURCE_OF_TRUTH §9b)

| ID | Prediction | Pass criterion |
|----|-----------|----------------|
| P1 | n_eff = 6 at galactic scale | n_eff -> 6 within numerical error |
| P2 | n_eff ~ 14.9 at cosmological scale | Consistent with C_obs = 5.77 |
| P3 | 1/24 correction from vertex structure | Explicit Delta_alpha_k = 1/24 emerges |
| P4 | 8 -> 6 face activation pattern | Delta_l > 0 reorganizes into C(4,2) pairs |
| P5 | Monotone flow n_eff(mu): 6 -> ~15 | Structured flow exists |

### Falsification
If P5 finds no monotone flow, the pair-activation mechanism is falsified.
This would NOT invalidate the galactic result (gap32-34), but it would
mean the cosmological-to-galactic connection requires a different mechanism.

## Infrastructure Requirements

- Julia >= 1.9 with sl2cfoam-next package
- GPU (CUDA) for vertex amplitude computation
- Estimated runtime: moderate tier (5-15 min per scale point)
- Output: JSON results for each scale point -> anchor in .solace chain

## Pseudocode

```python
# gap42_neff_flow.py (planned)
scales = np.logspace(-3, 3, 20)  # mu from sub-galactic to super-cosmological
n_eff_results = []

for mu in scales:
    # Call sl2cfoam-next via Julia subprocess
    vertex_data = compute_eprl_vertex(j_max=20, delta_l_max=2, scale=mu)

    # Extract face-pair correlations
    correlation_matrix = extract_face_correlations(vertex_data)

    # Compute effective pair count
    n_eff = effective_pair_count(correlation_matrix)
    alpha_k = 1 - 1/n_eff

    n_eff_results.append({
        'scale': mu,
        'n_eff': n_eff,
        'alpha_k': alpha_k,
    })

# Test P5: monotone flow
is_monotone = all(n_eff_results[i]['n_eff'] <= n_eff_results[i+1]['n_eff']
                  for i in range(len(n_eff_results)-1))
```
