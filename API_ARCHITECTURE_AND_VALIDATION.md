# API Architecture and Data Validation

*Data Integrity, API Schemas, Architecture, and Validation Pipeline for the BRT App*

This document defines the **data architecture**, **API schemas**, and **validation rules** for the Bounded Resonance Theory (BRT) science app. The goal is to guarantee **scientific accuracy**, **traceability**, and **zero hallucinated data**.

---

## 1. Architecture Overview

The BRT app uses a **two-layer architecture**:

### Layer 1 --- Frontend (React + Vite)

The React frontend handles all computation and rendering:

- **Calculation engine** (`src/utils/calculations.ts`) computes all BRT quantities client-side
- **Hardcoded datasets** (`src/data/datasets.ts`) contain verified public data from the paper
- **Interactive sliders** allow parameter exploration via `ParameterContext`
- **Recharts** renders all scientific charts
- **KaTeX** renders all mathematical equations

The frontend is self-contained and works without the backend.

### Layer 2 --- Backend (Express.js, Optional)

The Express.js server (`server/api.ts`, port 3001) provides:

- Optional API endpoints for data queries
- Gemini AI integration (for future features)
- SQLite database (for future data storage)

The backend is optional. All core functionality runs in the browser.

---

## 2. Calculation Engine

All BRT formulas are implemented in `src/utils/calculations.ts`:

| Function | Formula | Paper Reference |
|----------|---------|-----------------|
| `calculateDeltaS(z, α, β)` | ΔS(z) = αz / (1 + βz) | Section 2.3 |
| `calculateLambdaCDM_dL(z, H₀, Ωm, ΩΛ)` | Numerical integration of ΛCDM | Standard cosmology |
| `calculateBRT_dL(dL_LCDM, ΔS)` | d_L^BRT = d_L^ΛCDM / (1 - ΔS) | Section 3.6 |
| `calculatePhiHybrid(Φ, Cₑ, ΔS)` | Φ_hybrid = Φ · Cₑ / (1 + ΔS) | Section 2.1 |
| `calculateCeAccumulation(ΔS[])` | Cₑ = Σ exp(-2ΔS) | Section 2.1 |
| `calculateCoherenceSectorMass(ΔS)` | m_κ²(ΔS) = 1 + 1.25·ΔS/(1-ΔS) | Section 2.4 |
| `calculateTimeCompression(ΔS)` | T^c = 1 / (1 - ΔS) | Section 2.7 |
| `calculateTrust(ΔS)` | Trust = exp(-ΔS) | Section 2.1 |
| `calculateLQGAreaOperator(j, γ)` | A = 8πγℓ_P²√(j(j+1)) | Section 2.5 |
| `calculateCollectiveResonance(spins)` | R ∝ √(Σ j_i(j_i+1)) | Section 2.5 |
| `calculateWilsonLoopCadence(phases)` | C = |⟨∏ h_e⟩| | Section 2.5 |
| `calculateCurvatureReplacement(μ, K)` | F -> sin(μK)/μ | Appendix |

Default parameters: α = 1, β = 1, H₀ = 67.4, Ωm = 0.315, ΩΛ = 0.685.

---

## 3. Parameter Management

All interactive parameters are managed through `src/contexts/ParameterContext.tsx`:

- Global state shared across all 14 tabs
- Each tab reads from the context and can set parameters via sliders
- `loadExample(domain)` presets load tuned parameter sets per domain
- Parameter ranges are validated at the slider level (min/max/step)

---

## 4. Dataset Schemas

All datasets are hardcoded in `src/data/datasets.ts` and follow strict schemas.

### 4.1 Cosmology Data

```typescript
{ z, deltaS_paper, deltaS_computed, dL_BRT_paper, dL_BRT_computed,
  dL_LCDM_paper, dL_LCDM_computed, Phi_hybrid_paper, Phi_hybrid_computed }
```

**Source:** Paper Table 1, computed with α=1, β=1

### 4.2 SPARC Galaxy Data

```typescript
{ galaxy, distance_Mpc, v_flat_obs, v_flat_brt, deltaS, Ce }
```

**Source:** Lelli et al. (2016) SPARC database

### 4.3 Cluster Data

```typescript
{ cluster, gasOffset_kpc, galaxyOffset_kpc, deltaS_gas, deltaS_galaxy, Ce }
```

**Source:** Clowe et al. (2006), Menanteau et al., Zitrin et al.

### 4.4 Compact Object Data

```typescript
{ name, mass_obs_Msun, radius_obs_km, radius_std_km, deltaS_core }
```

**Source:** NICER Riley et al. (2019), Miller et al. (2019)

### 4.5 Atomic Data

```typescript
{ element, Z, nist, brt, deltaS }
```

**Source:** NIST Atomic Spectra Database

### 4.6 DNA / Biology Data

```typescript
{ organism, basePairs, errorRate, Ce, category }
```

**Source:** Moody et al. (2024) Nature Ecology & Evolution

---

## 5. Data Source Metadata

Each data source is registered in `src/data/sources.ts` with:

```typescript
{
  id: string,
  name: string,
  url: string,
  citation: string,
  dataType: 'observational' | 'theoretical' | 'derived' | 'reference',
  description: string
}
```

Data source badges (`DataSourceBadge`) are displayed on every chart.

---

## 6. Validation Rules

### Schema Validation
- All dataset arrays are TypeScript-typed
- TypeScript compiler (`tsc --noEmit`) catches type mismatches at build time

### Provenance Validation
- Every dataset has a corresponding entry in `sources.ts`
- `DataSourceBadge` components display the source on every chart
- `ChartTypeBadge` distinguishes observed, model, and derived data

### Numerical Sanity Checks
- ΔS values must satisfy 0 ≤ ΔS < 1
- Redshift must satisfy z ≥ 0
- Rotation curve radii must be positive
- NICER M-R values must lie within published bands

### No Hallucination Rule
- No invented values in datasets
- No extrapolation beyond dataset limits
- No silent fallback to synthetic data
- All BRT model curves are clearly labelled as model output

---

## 7. Frontend Tech Stack

| Component | Technology |
|-----------|-----------|
| Build tool | Vite 6 |
| Language | TypeScript 5.8 |
| Framework | React 19 |
| Styling | Tailwind CSS v4 (dark theme) |
| UI components | Radix UI + shadcn/ui patterns |
| Charts | Recharts |
| 3D graphics | Three.js + React Three Fiber |
| Math rendering | KaTeX + react-katex |
| Data processing | PapaParse, FFT.js |
| Icons | Lucide React |
| Animation | Motion |

### Backend Tech Stack (Optional)

| Component | Technology |
|-----------|-----------|
| Server | Express.js |
| Database | SQLite (better-sqlite3) |
| AI | Google Gemini (optional) |
| Runtime | Node.js via tsx |

---

## 8. Security Requirements

- HTTPS for all external API calls
- No client-side secrets (API keys loaded server-side via `.env`)
- CORS locked to app domain when deployed
- Rate limiting on backend endpoints

---

## 9. Summary

This architecture ensures:

- **Scientific accuracy** --- all formulas match the paper exactly
- **Reproducibility** --- hardcoded datasets with full provenance
- **Transparency** --- source badges on every chart
- **Zero hallucinated data** --- TypeScript typing + provenance metadata
- **Clear provenance** --- every value traceable to a public dataset
- **Robust validation** --- type checking at build time

It is suitable for:

- Academic use
- Public outreach
- Peer review
- Long-term maintainability
