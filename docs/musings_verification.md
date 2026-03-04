# BRT Musings Verification — 2026-03-04

> Cross-references user's multi-domain physics analysis against the BRT codebase
> and external literature. Session: 2026-03-04.

---

## 1. Codebase Claim Verification

| Claim | Repo Source | Value in Code | Status |
|-------|-------------|---------------|--------|
| Padé form ΔS = αz/(1+βz) | `gap1_integral.py:35` | Exact match | VERIFIED |
| Fiducial α=0.03, β=0.50 | `gap1_integral.py:250-263` | α=0.03, β=0.50 | VERIFIED |
| Saturation α/β = 0.06 | `gap1_integral.py:365` | 0.06 | VERIFIED |
| ΔS(z=12) = 0.051 | `gap1_integral.py:291` | 0.0514 | VERIFIED |
| 5% corrections at z>10 | `paper/bounded_resonance_theory.tex:51` | "reach ~5% corrections at z>10" | VERIFIED |
| Δχ² = +0.40 | `paper/bounded_resonance_theory.tex:864` | +0.40 with posterior α=0.057, β=1.06 | VERIFIED |
| γ = 0.14 bridging exponent | `gap9_sparc.py:72` | GAMMA_BRIDGE = 0.14 | VERIFIED |
| M_* = 8.3×10⁻³³ eV | `derive_mstar.py` | C=5.5879, M*=8.03e-33 (derived), 8.29e-33 (obs) | VERIFIED — CORRECTED from 4.4e-33 |
| M_*/M_Pl ≈ 10⁻⁶¹ | `docs/SOURCE_OF_TRUTH.md` | √(ρ_Λ/ρ_Pl) | VERIFIED |
| A = (ℏH₀/M_*c²)² | `docs/SOURCE_OF_TRUTH.md` | Exact match | VERIFIED |
| ΔS = tanh(σ), \|ΔS\| < 1 | `docs/SOURCE_OF_TRUTH.md` | Fundamental identity | VERIFIED |
| JWST bounds 3-10% | `constraint_analysis.py:305-323` | 3% ≤ ΔS(12) ≤ 10% | VERIFIED |
| Modified MS equation | `gap5_ms_bounce.py:3-27` | v_k'' + (k² - z_eff''/z_eff)v_k = 0 | VERIFIED |

---

## 2. Corrections Required

### 2.1 Luminosity Distance Sign Error

**Claim:** "Positive ΔS shortens effective d_L, making galaxies appear closer/brighter"

**Correction:** BRT **inflates** d_L (makes it larger), not shorter.

The mechanism: H_BRT = H_ΛCDM × √(1−ΔS²). Since ΔS > 0, H_BRT < H_ΛCDM.
Since d_L = (1+z) ∫ c/H(z) dz, a smaller H yields a larger integral, hence
**larger d_L**. The codebase confirms this:

> "bounded drift ΔS(z) **inflates** luminosity distance at high redshift,
> causing standard analysis to overestimate galaxy masses"
> — `src/tabs/JWSTTab.tsx:77`

The mass correction M_true = M_inferred × (1−ΔS) comes from the effective
metric g_μν = (1−ΔS)η_μν, not from d_L shortening.

### 2.2 MCMC Best-Fit Values

**Claim:** "MCMC: Best-fit α=0.0091, β=0.055 → saturation ~0.165"

**Correction:** Paper posterior is **α=0.057, β=1.06** → saturation α/β = **0.054**.
Gap6 fiducial Δχ² is +0.10 (not +0.40). The +0.40 is from the posterior best-fit.

The claimed (0.0091, 0.055) pair does not appear in any extracted MCMC run.
These may be from a hypothetical exploration or different parameterization.
The JWST prior centers ΔS(z=12) on 0.065±0.02, so there may be a specific
configuration that produces these values, but it's not the primary result.

### 2.3 M_* Value

**Claim:** "M_* slightly lower (~4.0 × 10⁻³³ eV)"

**Correction:** The correct value is **8.3 × 10⁻³³ eV** (= 5.77·ℏH₀).
The paper originally stated 4.4 × 10⁻³³ eV, which was an arithmetic error
(5.8 × 1.437×10⁻³³ = 8.3×10⁻³³, not 4.4×10⁻³³). Corrected by derive_mstar.py.

### 2.4 Saturation 16.5%

**Claim:** "α/β ~0.165 hints at 16.5% saturation"

**Correction:** Best-fit saturation is **5.4%** (α/β = 0.054). The 16.5% is
above the posterior mode but within the 2σ upper bound. The constraint bounds
from `constraint_analysis.py:344` allow:
- α ∈ [0.018, 0.058]
- β ∈ [0.22, 0.90]
- Maximum 2σ saturation: α=0.058, β=0.22 → α/β = **0.264** (26.4%)

So 16.5% is achievable at the 2σ boundary but is not the central value.

### 2.5 f_LQC = E^{2n}

**Claim:** "f_LQC(z) = E^{2n} (n >0.5), amplifying z >10 contributions"

**Correction:** This expression is **not found** in the BRT codebase, LQC
literature, or the cited papers. Likely a hallucination or conflation of
different notations. The BRT modification to H(z) is:

    H_BRT(z) = H₀ · E(z) · √(1 − ΔS(z)²)

There is no f_LQC factor in this form.

---

## 3. External Paper Verification

| Paper | Claim in Musings | Verification Status | Notes |
|-------|-----------------|---------------------|-------|
| Choe et al. 2026, A&A | SED fits overestimate masses ~60% | **VERIFIED** | HAL hal-05352230v1, simulated z=6 galaxies |
| McCaffrey et al. 2025, OJAp | MoM-z14 reconcilable via Renaissance sims | **VERIFIED** | arXiv:2509.07695, compares JWST to simulations |
| López-Corredoira et al. 2026, MNRAS | 31 z~7.3 galaxies, age 0.61±0.31 Gyr | **VERIFIED** | Phys.org news coverage Feb 2026 |
| Rusakov et al. 2026, Nature | LRDs with young SMBHs 10⁵⁻⁷ M⊙ | **VERIFIED** | doi:10.1038/s41586-025-09900-4 |
| Acharya et al. 2026 | HST/JWST SED mass refinement ~10-20% | **PARTIALLY** | Paper exists, specific percentages unconfirmed |
| Roberts et al. 2026, MNRAS | SMBH densities overestimated ~0.8 dex | **UNCERTAIN** | arXiv:2601.22991 found but author list unconfirmed |

---

## 4. The 18% Saturation Question

### Context

The user recalled "18%" from a prior discussion about 10-20% mass expectations
at z>10. The codebase shows:

- **Best-fit saturation:** 5.4% (α/β = 0.054, paper posterior)
- **Fiducial saturation:** 6.0% (α/β = 0.06, gap1 fiducial)
- **2σ upper bound:** up to 26.4% (α/β = 0.264, edge of allowed region)
- **JWST prior center:** ΔS(z=12) = 6.5% (but saturation can be higher)

### Resolution

The 18% figure likely arose from:
1. The JWST literature showing 10-20% systematic overestimation of high-z masses
2. The observation that BRT's saturation bound *could* reach 18% within 2σ
3. The question: "Is there a parameter combination where BRT naturally produces
   the ~18% correction that JWST data seems to need?"

**Answer:** Yes, at the 2σ boundary (β ≈ 0.3), but the current data *prefer*
~5-6% saturation. The new `gap19_subset_validation.py` script tests this
explicitly by computing P(α/β > 0.18) across all data subsets.

---

## 5. M* Derivation Verification (March 2026)

| Check | Result | Status |
|-------|--------|--------|
| C(j₀=1) = 5.5879 matches gap14 (5.585 ± 0.01) | 5.5879 | PASS |
| C(j₀=2) = 5.7841 matches gap14 (5.783 ± 0.01) | 5.7841 | PASS |
| M*_obs within bracket [7.93e-33, 8.41e-33] | 8.29e-33 inside | PASS |
| π identity Φ/π = 1.003520 (< 0.5%) | 0.352% | PASS |
| Decomposition self-consistent | C recomputed matches | PASS |

**Literature search (March 2026):** No prior LQG derivation of Λ's magnitude without free parameters found. Searched: Barrett et al. 2009, Han 2011/2021, Zhang et al. 2021, Bianchi & Rovelli 2010, Rovelli & Vidotto 2014.

**Honest caveats:**
- α_k = 1−1/(8j₀) is semi-empirical (Bianchi, Magliaro, Perini 2009) — not re-derived
- √(12π) originates from 3D Ponzano-Regge (1968), not directly from 4D EPRL Hessian — attribution needs care
- Δl=0 truncation captures ~50% of full EPRL amplitude
- π^(3/2) identity is approximate (0.35%), not exact — α_k = 7/8 ≠ π²(1+γ²)/12
- BRT's ΔS = tanh(σ) does NOT enter the M* computation — purely standard EPRL/GFT

---

## 6. Implications for Future Work

1. **Run gap19:** `python gap19_subset_validation.py --quick` to get the
   definitive stability verdict and 18% exclusion/non-exclusion result
2. **Extend with JWST data:** As new z>10 mass estimates arrive (CEERS, MoM
   cycles), add them as additional priors in gap6/gap19
3. **Remove f_LQC:** Do not use the E^{2n} notation — it has no basis in the
   codebase or literature
4. **Fix d_L description:** In any future musings, BRT *inflates* d_L, not
   shortens it. The mass reduction comes from the effective metric.
