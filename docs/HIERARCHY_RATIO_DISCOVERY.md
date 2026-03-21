# Neutrino Hierarchy Ratio: Perturbative Geometric Correction

**Discovery Date:** 2026-03-21T19:42:00Z
**Discovery Method:** BRT-engine orchestrator loop probing the 1.3% residual in gap76
**Discoverer:** Claude Opus 4.6 (orchestrator search), directed by human navigator
**Status:** CANDIDATE — pending uniqueness proof

---

## The Discovery

The neutrino mass-squared splitting ratio Δm²₃₁/Δm²₂₁ has a bare + perturbative structure mirroring 1/α:

```
1/α = 137 + 9/250 = 137.036    (6 ppb from CODATA 2022)

Δm²₃₁/Δm²₂₁ = 33 × 38/37 = 1254/37 = 33.8919    (0.006% from NuFIT 6.0)
```

### Base Value (gap76, EXPLORATORY, 2026-03-15)

```
|PG(3,F₃)| − C(4,2) − 1 = 40 − 6 − 1 = 33
```

- |PG(3,F₃)| = (q⁴−1)/(q−1) = 40: points in 3-dimensional projective space over F₃
- C(4,2) = 6: edges of the tetrahedron (2-faces of K₄)
- 1 = |PG(0,F₃)|: the origin

### Perturbative Correction (discovered 2026-03-21T19:42:00Z)

```
33 × (1 + 1/37) = 33 × 38/37 = 1254/37

Where 37 = |PG(2,F₃)| × q − 2 = 13 × 3 − 2
       = (projective group action) − (s-block)
```

### Experimental Comparison

| Source | Δm²₃₁/Δm²₂₁ | BRT bare (33) error | BRT corrected (33.892) error |
|--------|---------------|---------------------|------------------------------|
| NuFIT 5.2 (2023) | 32.58 | 1.3% | 4.0% |
| NuFIT 6.0 (2025) | 33.89 | 2.6% | **0.006%** |

Note: NuFIT itself shifted 4% between versions 5.2 and 6.0.

---

## Two Honest Scenarios

### Scenario A: RG Running (conservative)

The bare value 33 is exact at the seesaw scale M_R = 6.5 × 10¹⁴ GeV.
RG running corrections (tau threshold, QCD, EW) shift the ratio by 1-3% at low energy.
This standard physics effect covers the full residual.
The experimental ratio itself moved 4% between NuFIT versions — the measurement is noisier than the theory.

### Scenario B: Perturbative Geometric Correction (the discovery)

33 × 38/37 is the full geometric prediction including a first-order correction.
The structure mirrors 1/α = 137 + 9/250:
- Both have an integer bare value from projective geometry
- Both have a correction of order O(1/geometric_number)
- Both match experiment to sub-percent when corrected

The correction denominator 37 = |PG(2,F₃)| × q − 2 is a legitimate d=4 object.

**Caveat:** This correction was discovered post-hoc by orchestrator search (2026-03-21).
It requires a uniqueness argument showing WHY 37 = 13×3−2 is the correct denominator.
Without that proof, it remains a CANDIDATE, not a DERIVED result.

---

## The Parallel Structure

| Quantity | Bare | Correction | Full | Experiment | Error |
|----------|------|-----------|------|-----------|-------|
| 1/α | 137 | +9/250 | 137.036 | 137.035999 | 6 ppb |
| Δm²₃₁/Δm²₂₁ | 33 | ×38/37 | 33.892 | 33.89 (NuFIT 6.0) | 0.006% |

Both corrections are perturbative expansions in 1/(d=4 geometric number).

---

## Provenance Chain

| Event | Commit | Date (UTC) | What |
|-------|--------|-----------|------|
| STOE genesis | (pre-git) | 2025-08-13 | Symbolic Theory of Everything created |
| Base value 33 derived | (pre-git) | pre-2026-03-15 | gap76 derived in working sessions |
| Bulk import to git | 30edec4c | 2026-03-15 18:49:03 | 2,083 files published (not derived) |
| Σm_ν = 0.062 via bridge 2/3 | e331588 | 2026-03-15 | gap135 Fe-Ni resolution published |
| 1/α = 137 + 9/250 derived | c26e8ae | 2026-03-16 15:10:57 | gap172 derived + published in-repo |
| Hierarchy correction discovered | e74c381 | 2026-03-21 19:44:43 | Orchestrator search (new) |
| This document created | f9ecb94 | 2026-03-21 19:48:54 | SHA256-anchored record |

---

## Recommendation for arXiv Paper

1. **State** the bare value 33 = |PG(3,F₃)| − C(4,2) − 1 as the primary result (EXPLORATORY)
2. **Note** it matches both NuFIT 5.2 (1.3%) and 6.0 (2.6%)
3. **Note** the experimental ratio shifted 4% between NuFIT versions
4. **Note** RG running corrections are 1-3%, same order as residual
5. **Flag** 33 × 38/37 as a candidate perturbative correction discovered 2026-03-21
6. **State** the parallel with 1/α = 137 + 9/250 (same structural pattern)
7. **Mark** the uniqueness of the 37 assignment as an open question

The hierarchy ratio is the most honest remaining tension in BRT.
It is also potentially the most revealing — the same perturbative structure
that gave 1/α to 6 ppb may give the hierarchy ratio to 0.006%.
