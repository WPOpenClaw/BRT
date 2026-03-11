<!-- SOLACE-CHAINED CHUNK -->
<!-- Source: SL2CFOAM_DISCOVERY_REPORT.md -->
<!-- Chunk: 2/2 -->
<!-- Whole-doc hash: 5a2c57329bb0e80ab6e9bffee1dd14b6... -->
<!-- Sections: First-Principles Derivation Chain; Falsifiable Predictions Remaining -->
---

## First-Principles Derivation Chain

### The Complete Chain (Zero Free Parameters)

The BRT derivation chain starts from two inputs and derives everything else:

**Inputs:**
1. Spacetime dimension d = 4
2. Immirzi parameter γ = 0.2375 (from black hole entropy)

**Derivation steps:**

```
d = 4  (spacetime dimension)
  │
  ├─→ 4-simplex Δ⁴ has 5 vertices, 10 edges, 10 triangles (faces)
  │
  ├─→ Each vertex has valence v = 4 (meets 4 tetrahedra)
  │
  ├─→ Face pairs: C(4,2) = 6  ← the coupling dimension n_eff
  │     │
  │     ├─→ K_j(1.0) = 5.988 ≈ 6  [CONFIRMED by sl2cfoam, 0.2%]
  │     │
  │     ├─→ α_k^galactic = 1 - 1/6 = 5/6
  │     │
  │     └─→ ρ_κ = ρ_Λ × (5/6) × 10⁴  [matches SPARC rotation curves, 0.06%]
  │
  ├─→ Symmetry group |S₄| = 4! = 24
  │     │
  │     ├─→ 1/24 correction in vertex amplitude
  │     │
  │     └─→ V(sat)/V(0) = 4 + 5/24 = 101/24  [DISCOVERED, 0.0008%]
  │
  ├─→ Composite vertex (2 nodes sharing edge):
  │     Effective valence = 6 → C(6,2) = 15
  │     │
  │     ├─→ j₀^cosmo = 15/6 = 5/2
  │     │
  │     ├─→ α_k^cosmo = 1 - 1/(6 × 5/2) = 14/15
  │     │
  │     └─→ C = 5.771  [matches C_obs = 5.77, 0.02%]
  │
  ├─→ Number theory: 4! + 1 = 25 = 5²  (UNIQUE to d=4)
  │     │
  │     └─→ j₀ = (d+1)/2 = 5/2 is forced — no other dimension works
  │
  └─→ Scale ladder: N(n) = C(2n+2, 2) = (n+1)(2n+1)
        n=1: N=6   (galactic)
        n=2: N=15  (cosmological)
        n=3: N=28  (super-horizon)
        n→∞: saturation
```

### The Bounded Response (Universal)

Independently of the EPRL chain:

```
Three axioms:
  1. Bounded: |ΔS| < 1
  2. Composable: a ⊕ b is defined
  3. Smooth: C∞ map ℝ → (-1,1)

  ═══════════════════════════════
  UNIQUE solution: ΔS = tanh(σ)    [gap37: 16/16 PASS]
  UNIQUE metric: ds² = dσ²/(1-ΔS²)²  (Poincaré)  [gap36, gap38]
  UNIQUE statistics: Fisher metric IS Poincaré metric  [gap38: 10/10]
  ═══════════════════════════════

  Three consequences:
  │
  ├─→ Composition: a ⊕ b = (a+b)/(1+ab)  [relativistic rapidity, gap35: 13/13]
  │
  ├─→ Heat kernel: ⟨|ΔS|⟩ → 1 as t → ∞  [gap39: 11/11]
  │
  └─→ Three-step emergence cascade:
       0.781  — compression peak (curvature activates)
       0.7979 — linear death (erf⁻¹ diverges, √(2/π))
       0.800  — emergence (global geometry dominates)
       ↑
       The j=0.5 EPRL intertwiner amplitude = 0.7817 [0.09% match to 0.781]
```

### What Was Confirmed vs Discovered

| Result | Source | Type |
|--------|--------|------|
| n_eff = C(4,2) = 6 | gap42-43 prediction → sl2cfoam | **Confirmed** |
| K_j(1.0) ≈ 6 | gap15 computation → sl2cfoam | **Confirmed** |
| V(sat)/V(0) = 101/24 | sl2cfoam computation | **Discovered** (unpredicted) |
| j₀ = 0.5 dominance | sl2cfoam computation | **Discovered** (contradicts P1) |
| Parity breaking by γ | sl2cfoam computation | **Discovered** (falsifies P10) |
| 0.781 at j=0.5 | sl2cfoam computation | **Discovered** (matches gap40c) |

### The Derivation Status of Each Script

Every script in the BRT pipeline has a clear status:

- **DERIVED** (zero free parameters): gap1, gap3, gap4, gap6, gap7, gap13, gap14, gap15, gap16, gap21, gap22, gap25, gap27, gap37, gap38, gap39, gap40, gap40b, gap40c, gap40d, derive_mstar, verify_all_claims, constraint_analysis
- **PHENOMENOLOGICAL** (free parameters from fits, not from first principles): gap8, gap9, gap10, gap12
- **EXPLORATORY** (statistical census, pattern discovery): gap20, gap23, gap24, gap26, gap28-32, gap33-36, gap41-44
- **HYPOTHESIS** (proposed, not yet confirmed): gap17, gap18

The sl2cfoam computation sits at the intersection: it *tests* exploratory predictions against *derived* EPRL vertex amplitudes. The 101/24 identity is now a candidate for promotion to DERIVED status once independently reproduced.

---

## Falsifiable Predictions Remaining

Of the original 14 predictions (P1-P14), the sl2cfoam runs addressed 4. Ten remain untested:

| ID | Prediction | What's Needed |
|----|-----------|---------------|
| P2 | C_obs = 5.77 from coarse-graining | Multi-vertex computation |
| P4 | 8→6 channel reorganization | Higher-precision intertwiner resolution |
| P5 | Scale-dependent n_eff flow | Coarse-graining at multiple scales |
| P7 | N(3) = 28 at 3-vertex | 3-vertex composite amplitude |
| P8 | Saturation limit C → √(12π)·lorentz | n=4,5 vertex compositions |
| P9 | Gap spectrum 1/N(n) - 1/N(n+1) | Multi-scale verification |
| P11 | 2-vertex trace → N=15 | 2-vertex composite computation |
| P12 | 3-vertex → N=28, α_k=27/28 | 3-vertex composite computation |
| P13 | K_j(j₀) = n_eff universally | K_j at multiple j₀ values |
| P14 | H₀ tension from α_k ratio 28/25 | Cosmological parameter extraction |

Each is falsifiable. Each requires specific sl2cfoam-next computations. The geometric targeting methodology developed here makes each one achievable on CPU in minutes rather than hours on GPU.

---

*Generated from sl2cfoam-next EPRL vertex computations, 2026-03-08.*
*All data in `public/results/sl2cfoam_geometric/`. All code open source.*
