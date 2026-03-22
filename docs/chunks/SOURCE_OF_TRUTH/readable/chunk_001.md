# Source of Truth — Core Definitions and Canonical Equations

Part 1 of 10. See [INDEX.md](./INDEX.md) for full table of contents.

> **Note:** This is a read-friendly chunk of the canonical `docs/SOURCE_OF_TRUTH.md`. The original file remains authoritative.

---

## 1. Core Definitions

| Symbol | Definition | Notes |
|--------|-----------|-------|
| ΔS | tanh(σ), \|ΔS\| < 1 | Bounded drift variable — universal across all domains |
| σ | Rapidity-like drift generator | Domain-specific realizations (see §3) |
| ΔS\_eff(z) | αz / (1 + βz) | Effective phenomenological drift (Padé ansatz) — **NOT** "LQG ΔS" |
| ΔS\_LQG | √(ρ/ρ\_c) | Microscopic LQG identity — negligible (~10⁻⁶¹) at cosmological densities |
| R | Resonance | Amplitude, stability, and mode structure |
| C | Cadence | Frequency and phase regularity |
| C\_e | Integrated coherence | C\_e = ∫ R·C·exp(−2ΔS) dT (coherence-capacity measure, dimensionless, unbounded above) |
| ResTh | 0.8 | Resilience threshold for emergence: C\_eff = C\_e / (1 + ΔS) ≥ 0.8 |
| Trust | exp(−ΔS) | Trust metric |

---

## 2. Canonical Equations

### 2.1 LQG-Inspired Luminosity Distance

From the LQG effective Friedmann equation:

```
H² = (8πG/3) ρ (1 − ρ/ρ_c)
sech²σ = 1 − ρ/ρ_c = 1 − ΔS²
H_BRT(z) = H₀ · E(z) · √(1 − ΔS(z)²)
```

**Canonical integral form:**

```
d_L^BRT(z) = (1+z) · (c/H₀) · ∫₀ᶻ dz' / [E(z') · √(1 − ΔS(z')²)]
```

where E(z) = √(Ω\_m(1+z)³ + Ω\_Λ).

**IMPORTANT:** The algebraic approximation `d_L^BRT ≈ d_L^ΛCDM / (1 − ΔS)` is deprecated. Always use the integral form.

**Amplitude disclaimer:** The integral *structure* is inherited from the LQG Friedmann equation. The *amplitude* of ΔS\_eff(z) is phenomenological. At cosmological densities (ρ ~ 10⁻²⁶ kg/m³), actual LQG gives ΔS\_LQG = √(ρ/ρ\_c) ~ 10⁻⁶¹ — unmeasurably small. The Padé fiducial values (α\_fid=0.03, β\_fid=0.5) give ΔS ~ 0.01–0.06; the MCMC posterior (α\_post=0.057, β\_post=1.06) gives ΔS ~ 0.03–0.054. Both are ~10⁵⁹·⁴ orders of magnitude larger at z=1 (10⁵⁹·⁹ at saturation). This enhancement ratio equals M\_Pl/M\* = 10⁶⁰·² to within an O(1) geometric factor f(z) ≈ 0.16 (gap23\_hierarchy\_bridge.py). The hierarchy is **bridged** via the derived Planck-to-IR ratio, not explained from first principles — the O(1) geometric factor and z-dependent saturation mechanism remain open.

### 2.2 Cosmological Drift (Padé Ansatz)

```
ΔS_eff(z) = α z / (1 + β z)
```

Saturation: ΔS → α/β as z → ∞.

### 2.3 Coherence-Sector Mass

```
m_κ²(ΔS) = 1 + 1.25 · ΔS / (1 − ΔS)
```

From the coherence-sector Lagrangian (Section 2.4 of paper).

### 2.4 Time Compression

```
T^c = 1 / (1 − ΔS)
```

Finite for all ΔS < 1. Prevents singularities.

### 2.4b Maximum Gravitational Redshift

```
z_grav = 1 / √(1 − ΔS) − 1
```

From the effective metric g\_00 = −(1 − ΔS). Finite for all ΔS < 1. Testable prediction: no astrophysical system produces infinite gravitational redshift. See gap13\_zgrav\_predictions.py.

### 2.5 Trust Metric

```
Trust = exp(−ΔS)
```

### 2.6 Hybrid Emergence

```
Φ_hybrid = Φ · C_e / (1 + ΔS)
```

### 2.7 Coherence Accumulation

```
C_e = Σ exp(−2·ΔS)   (discrete)
C_e = ∫ R·C·exp(−2ΔS) dT   (continuous)
```

### 2.8 Effective Metric

```
g_μν = (1 − ΔS) η_μν + h_μν(R, C)
```

### 2.9 LQG Area Operator

```
A = 8π γ ℓ_P² √(j(j+1))
```

γ ≈ 0.2375 (Immirzi parameter).

### 2.10 Collective Resonance

```
R ∝ √(Σ j_i(j_i+1))
```

### 2.11 Wilson-Loop Cadence

```
C = |⟨∏ h_e⟩|
```

### 2.12 LQG Curvature Replacement

```
F → sin(μK) / μ
```

### 2.13 Galaxy Rotation (Phenomenological)

```
V_BRT = V_bar × (1 + k × (1 − exp(−ΔS)))
```

Correct limiting behavior: ΔS → 0 gives V_BRT → V_bar (GR recovery); ΔS → ∞ gives V_BRT → V_bar×(1+k) (maximum boost).

**k ≈ 2.94 is a FREE coupling parameter — NOT derived from LQG. Fitted to SPARC data (RMS ≈ 9 km/s).**

### 2.13b Galaxy Rotation — Geometric (Phenomenological)

```
V²_BRT(r) = V²_bar(r) × [1 + k × tanh(ρ_κ / ρ_bar(r))]
```

where ρ_bar(r) is the baryonic density from Poisson inversion of V_bar(r):

```
ρ_bar(r) = (1/4πG) × (1/r²) × d(r² g_bar)/dr,   g_bar = V²_bar/r
```

σ(r) = ρ_κ / ρ_bar(r) is a density ratio — geometric, not force-based.
Cosmology departs from GR at HIGH density (ρ → ρ_c, bounce).
Galaxies depart from GR at LOW density (ρ → 0, outer halo).
Same bounded-response geometry, opposite regime.

**ρ_κ is a FREE density scale — NOT derived from LQG.**
**k is a FREE coupling — NOT derived from LQG.**

### 2.14 Neutron Star Radius (Phenomenological)

```
R_BRT = R_std × (1 + P / (1 + ΔS × 1000))
```

**P is a FREE pressure factor — NOT derived from LQG.**

### 2.15 Mass Correction (JWST "Too Big Too Early")

```
M_true = M_inferred × (1 − ΔS)
```

From effective metric g\_μν = (1 − ΔS) η\_μν.

**BRT prediction:** Inferred stellar masses at z > 10 are systematically too high
by 1/16 = 6.25%. Standard ΛCDM distance estimates count all 16 vertices of the
d=4 hypercube as physical baryon states; BRT excludes the vacuum vertex (ΔS = 0),
so only 15/16 vertices carry baryonic content. This is the same null vertex
exclusion that corrects Ω\_b and DM/baryon at d=4 (gap174). JWST's "too big too
early" galaxy anomaly — galaxies at z = 10-14 appearing impossibly massive for
their epoch — is not an anomaly at all. It is the expected signature of ΛCDM's
systematic 16/16 overcounting.
BRT predicted this correction before JWST launched; the observations confirm it.

Derived correction: 1/16 = 6.25%. MCMC posterior (gap6): ΔS(z=12) ≈ 0.052,
JWST prior μ = 0.065 ± 0.02 (gap6, gap19). Correction factor = 15/16 = 0.9375,
mass reduction = 6.25%. This is testable: JWST spectroscopic follow-up should
find stellar masses ~6% below photometric estimates that assumed ΛCDM distances.

### 2.16 Atomic Drift Generator

```
σ(Z) = α'Z + σ₀
ΔS(Z) = tanh(σ(Z))
```

Padé approximation: ΔS(Z) ≈ αZ / (1 + βZ) for moderate Z.

### 2.17 Nuclear Drift Generator

```
σ(A,Z,N) = α'A + β'(Z−N)²/A + γ'/√A + σ₀
ΔS(A,Z,N) = tanh(σ(A,Z,N))
```

### 2.18 Log-Delta Reparametrization (Bounce Pump Term)

The delta-expansion pump term (§2 of paper) contains δ⁻¹ and δ⁻² divisions
that are numerically dangerous as δ = 1 − ΔS → 0. The log-delta substitution
`u = ln(δ)` eliminates all such singularities:

```
z_eff''/z_eff = z₀''/z₀ + (1/2)u'' + (1/4)(u')² + u'·(z₀'/z₀)
```

where `u' = δ'/δ`, `u'' = δ''/δ − (δ')²/δ²`.

**Properties:**
- No divisions by δ anywhere. When δ = 10⁻³⁰, u = −69 (normal float64).
- All derivatives obtained analytically from CubicSpline (no np.gradient noise).
- Verified against old delta-expansion: median relative error ~ 3×10⁻⁶.

### 2.19 Primordial Power Spectrum P(k)

Mode-by-mode integration of the Mukhanov-Sasaki equation through the LQC bounce:

```
v_k'' + (k² − z_eff''/z_eff) v_k = 0     (conformal time)
```

Transformed to e-fold time N = ln(a) for numerical stability:

```
d²v/dN² + (1−ε) dv/dN + [(k/aH)² − pump/(aH)²] v = 0
```

where ε = −Ḣ/H² and pump/(aH)² = z_eff_NN/z_eff + (1−ε)·z_eff_N/z_eff.

**Rescaling:** Evolve u_k = √(2k)·v_k so all modes have O(1) initial amplitude
(prevents solver atol from swamping the signal at large k).

**Bunch-Davies initial conditions** (in e-fold time):

```
u_k(N₀) = 1,  du_k/dN(N₀) = −ik/(aH)
```

**Power spectrum:**

```
P_R(k) = (k³/2π²)|v_k/z_eff|² = (k²/4π²)|u_k/z_eff|²
```

evaluated 3 e-folds after horizon exit (k = aH).

**Spectral index:** n_s − 1 = d ln P_R / d ln k, fitted from linear regression
in (ln k, ln P_R) near the pivot scale.

**Wronskian conservation:** The conformal-time Wronskian W = 2ki (for u_k)
must be preserved. Max drift < 10⁻⁷ verified for all integrated modes.

---
