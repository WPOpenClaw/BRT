# Source of Truth — Parameters, Domain Status, Data Sources, and Derivation Chain

Part 2 of 10. See [INDEX.md](./INDEX.md) for full table of contents.

> **Note:** This is a read-friendly chunk of the canonical `docs/SOURCE_OF_TRUTH.md`. The original file remains authoritative.

## 3. Canonical Parameter Values

### 3.1 Global (Cosmological)

| Parameter | Symbol | Default | Range | Source |
|-----------|--------|---------|-------|--------|
| Hubble constant | H₀ | 67.36 km/s/Mpc | 50–100 | Planck 2018 (Aghanim et al. 2020) |
| Matter density | Ω\_m | 0.3153 | 0–1 | Planck 2018 |
| Dark energy density | Ω\_Λ | 0.6847 | 0–1 | Planck 2018 |
| Drift scale (fiducial) | α\_fid | 0.03 | 0.001–0.5 | Padé ansatz starting point |
| Drift scale (MCMC posterior) | α\_post | 0.057 | [0.029, 0.085] (68% CI) | gap6\_emcee.py, 57 pts (30 CC + 7 DESI + 20 Pantheon+) |
| Drift saturation (fiducial) | β\_fid | 0.5 | 0.01–5 | Padé ansatz starting point |
| Drift saturation (MCMC posterior) | β\_post | 1.06 | [0.49, 1.63] (68% CI) | gap6\_emcee.py, 57 pts |
| Hybrid potential | Φ | 0.1 | 0.01–1 | — |
| LQG critical density | ρ\_c | 2.11×10⁹⁶ kg/m³ | — | 0.41 × ρ\_Planck |

### 3.2 Domain-Specific (All Phenomenological)

| Parameter | Domain | Default | Description |
|-----------|--------|---------|-------------|
| galDeltaS | Galaxies | 0.15 | Phenomenological galactic drift (NOT from cosmological formula) |
| couplingK (k) | Galaxies | 2.94 | Free coupling parameter (NOT derived from LQG) |
| gasDisruption | Clusters | 0.65 | Phenomenological gas disruption level |
| galaxyRetention | Clusters | 0.10 | Phenomenological galaxy retention level |
| deltaSCore | Compact | 0.001 | ΔS → 0 in neutron star core |
| pressureFactor (P) | Compact | 1.0 | Free pressure factor (NOT derived from LQG) |
| quantumDeltaS | Quantum | 10⁻⁶ (log₁₀ = −6) | Quantum-scale drift (logarithmic) |
| driftScale | QGP | 1.0 | Phenomenological QGP drift scale |
| viscosityFactor | QGP | 1.0 | Phenomenological viscosity scaling |
| coherenceScale | Baryogenesis | 1.0 | Coherence amplification factor |
| cpViolation | Baryogenesis | 0.1 | CP violation strength |

---

## 4. Domain Status Table

| Domain | Formula | σ Generator | Status | Free Parameters |
|--------|---------|-------------|--------|-----------------|
| Cosmology d\_L | Padé + LQG integral | σ(z) from LQC integration | **Derived** (LQG-inspired) | α, β (constrained by data) |
| Singularity prevention | ΔS = tanh(σ) < 1 | — | **Derived** (LQG) | None |
| Atomic (QM recovery) | ΔS → 0 recovers QM | σ(Z) = α'Z + σ₀ | **Derived** (trivially — ΔS=0 recovers QM) | α', σ₀ (fitted) |
| Nuclear | ΔS(A,Z,N) = tanh(σ) | σ(A,Z,N) = α'A + β'(Z−N)²/A + γ'/√A + σ₀ | **Partially derived** | α', β', γ', σ₀ (fitted to AME 2020) |
| Galaxy rotation | V\_BRT = V\_bar(1+k·e^{−ΔS}) | None (ΔS is free) | **Phenomenological** | k (free), galDeltaS (free) |
| Neutron stars | R\_BRT = R\_std(1+P/(1+ΔS·10³)) | None (ΔS is free) | **Phenomenological** | P (free), deltaSCore (free) |
| Cluster dynamics | Gas/galaxy disruption model | None | **Phenomenological** | gasDisruption, galaxyRetention |
| QGP elliptic flow | No first-principles formula | None | **Illustrative** | driftScale, viscosityFactor |
| Baryogenesis | Phenomenological ODE: ΔS = 0.95·exp(−3.5t) | None | **Illustrative** | coherenceScale, cpViolation |
| Biology / emergence | R, C, ΔS undefined for biology | None | **Illustrative** (metaphorical) | energyGradient, mutationRate |
| Replicator chain | Conceptual pipeline | None | **Illustrative** | None (values are narrative) |

---

## 5. Naming Conventions

| Term | Meaning | Usage Rule |
|------|---------|-----------|
| ΔS\_eff | Effective phenomenological drift | Use for the Padé ansatz ΔS(z) = αz/(1+βz) |
| ΔS\_LQG | Microscopic LQG drift | Use for √(ρ/ρ\_c) — negligible at cosmological densities |
| "LQG-inspired" | The integral structure comes from LQG | Use this language for the d\_L integral |
| "LQG-derived" | ❌ DO NOT USE for cosmological ΔS amplitude | The amplitude is phenomenological, not derived |
| "Phenomenological" | Formula contains free parameters not from LQG | Use for galaxies, clusters, neutron stars |
| "Illustrative" | No BRT formula exists; qualitative analogy only | Use for QGP, baryogenesis, biology |
| "Derived" | Computed from BRT/LQG equations with no extra free params | Use for cosmological d\_L, singularity prevention |

---

## 6. Data Sources

| Dataset | Source | Citation | Type |
|---------|--------|----------|------|
| SPARC rotation curves | astroweb.cwru.edu/SPARC | Lelli, McGaugh, Schombert (2016) AJ 152, 157 | Observational |
| Planck 2018 CMB | ESA Planck Legacy Archive | Planck Collaboration (2020) A&A 641, A6 | Observational |
| NICER neutron stars | HEASARC | Riley et al. (2019) ApJL 887, L21; Miller et al. (2019) ApJL 887, L24 | Observational |
| JWST JADES | STScI MAST Archive | Eisenstein et al. (2023) arXiv:2306.02465 | Observational |
| NIST Atomic Spectra | physics.nist.gov/asd | Kramida et al. (2024) NIST ASD v5.12 | Observational |
| ALICE v₂ (QGP) | HEPData ins877822 | ALICE Collaboration (2010) PRL 105, 252302 | Observational |
| Bullet Cluster | ADS | Clowe et al. (2006) ApJL 648, L109 | Observational |
| Planck BBN η | ESA Planck Legacy Archive | Planck Collaboration (2020) η = (6.104 ± 0.058) × 10⁻¹⁰ | Observational |
| AME 2020 nuclear masses | IAEA Nuclear Data Services | Wang et al. (2021) Chinese Physics C 45, 030003 | Observational |
| LQG holonomy corrections | — | Ashtekar, Pawlowski, Singh (2006) PRD 73, 124038 | Theoretical |
| BRT paper | github.com/WPOpenClaw/BRT | Art, Stu (2026) | Theoretical |

---

## 7. Derivation Chain

### 7.1 LQG → ΔS Identity
```
H² = (8πG/3)ρ(1 − ρ/ρ_c)
1 − ρ/ρ_c = sech²σ
ΔS = tanh σ
```
This is the fundamental identity. Valid at Planck densities.

### 7.2 Padé Ansatz Justification
In the matter-dominated era, integrating the LQC correction yields σ(z) ≈ α'z. The Padé[1,1] form ΔS\_eff(z) = αz/(1+βz) approximates tanh(σ(z)) and saturates at α/β. Parameters α, β are constrained by:
- Match ΛCDM at z < 2 (SNe Ia, cosmic chronometers)
- Measurable mass correction at z > 10 (JWST)

**This is the ONLY derived cosmological chain. All other domains use independent σ generators.**

### 7.3 Atomic σ(Z)
σ(Z) = α'Z + σ₀, where α' = drift per proton. ΔS = tanh(σ(Z)). Fitted to NIST ionization energies (118 elements, RMSE ≈ 2.61 eV).

### 7.4 Nuclear σ(A,Z,N)
σ(A,Z,N) = α'A + β'(Z−N)²/A + γ'/√A + σ₀. Mirrors semi-empirical mass formula structure. Fitted to AME 2020 (3000+ nuclei, χ² ≈ 0.17–0.91).

### 7.5 Cosmological ΔS\_eff(z)
**Fiducial:** ΔS\_eff(z) = 0.03z / (1 + 0.5z). Saturation: 0.06. At z=1: 0.02. At z=12: 0.051.
**MCMC posterior (gap6\_emcee.py):** ΔS\_eff(z) = 0.057z / (1 + 1.06z). Saturation: 0.054. At z=1: 0.028. At z=12: 0.052. Δχ² = +0.404 vs ΛCDM.

**Prior sensitivity (gap19\_subset\_validation.py):** With JWST prior, 18% saturation is EXCLUDED (P < 1% for all subsets). Without JWST prior, 18% saturation is NOT EXCLUDED (P up to 10.8%). The JWST high-z constraint does real work bounding the upper tail. All 7 component subsets yield α, β within 0.5σ of full-data posterior — no single dataset dominates.

---

## 8. Numerical Precision Requirements

**All numerical verification of BRT equations must use 128-bit (quad) precision or higher.**

| Context | Minimum Precision | Rationale |
|---------|------------------|-----------|
| Symbolic algebra verification | 128-bit | Avoid false "verified" claims from float64 cancellation |
| Finite-difference derivatives | 128-bit | Second derivatives of Ω require h² ≪ 1 with stable subtraction |
| Near-bounce regime (ΔS → 1⁻) | 128-bit | Ω⁴ = (1−ΔS)² → 0 causes catastrophic cancellation in float64 |
| Slow-roll regime (ΔS ~ 10⁻⁵) | 64-bit acceptable | Corrections are O(ΔS²) ~ 10⁻¹⁰, well above float64 floor |
| Power spectrum P(k) integration | 128-bit | Mode function oscillations require stable accumulation |

**Implementation:** Use Python `mpmath` (mp.prec=256 for EPRL vertex workflows; mp.prec=128 minimum for bounce regime). C/Fortran `__float128` / `REAL(16)`, or Mathematica arbitrary precision are acceptable alternatives. Standard float64 (`double`) is **not sufficient** for verifying the Mukhanov–Sasaki expansion coefficients. The 128→256 upgrade was prompted by external cross-validation (Grok/xAI) identifying rounding at display boundaries in intermediate M* chain values.

---
