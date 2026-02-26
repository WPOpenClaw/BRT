# BRT Canonical Source of Truth

## 1. Core Definitions
- ΔS = tanh σ
- σ = rapidity-like drift parameter
- ΔS_eff(z) = α z / (1 + β z)  (phenomenological Padé ansatz)
- ΔS_LQG = sqrt(ρ/ρ_c)  (microscopic LQG identity, negligible at cosmological densities)

## 2. Canonical Equations
### 2.1 LQG-inspired luminosity distance
d_L = (1+z) * ∫ dz' / [E(z') * sqrt(1 - ΔS(z')^2)]

### 2.2 Coherence sector mass
M_eff = 1 + 1.25 ΔS / (1 - ΔS)

### 2.3 Time compression
T_eff = 1 / (1 - ΔS)

### 2.4 Trust metric
Trust = exp(-ΔS)

## 3. Domain Tables
(Atomic, nuclear, cosmological, biological — include the table)

## 4. Data Sources
- NIST atomic data: <link>
- CODATA constants: <link>
- Planck 2018 cosmology: <link>
- CEERS/JADES JWST catalogs: <link>
- Nuclear mass tables: <link>

## 5. Derivations
- LQG → ΔS identity
- Padé ansatz justification
- Nuclear ΔS(A,Z,N)
- Atomic ΔS(Z)
- Cosmological ΔS_eff(z)

## 6. Naming Conventions
- ΔS_eff = effective drift (phenomenological)
- ΔS_LQG = microscopic drift (negligible)
- Use “LQG-inspired” not “LQG-derived” for cosmology

## 7. Known Limitations
- LQG ΔS magnitude too small at cosmological densities
- BRT uses effective drift mechanisms beyond ρ/ρ_c
