# Verified Data Sources

Verified datasets, APIs, and references used in the Bounded Resonance Theory (BRT) project.

This document lists all real-world datasets, APIs, and peer-reviewed references used in the BRT science app, manuscript, and visualisations. Every dataset included here is:

- Publicly accessible
- Verifiable
- Cited with source and URL
- Used without modification except for formatting or unit conversion
- Never fabricated or hallucinated

---

## 1. Cosmology Data

### 1.1 Planck 2018 (CMB, ΛCDM parameters)

**Source:** Planck Collaboration (2018), ESA
**URL:** https://pla.esac.esa.int
**Use in BRT:**
- Cosmological parameters (Ω_m, H₀, Ω_b, etc.)
- Baseline ΛCDM comparison curves
- Low-ℓ CMB suppression tests

**Notes:** Always use the latest Planck likelihoods and parameter chains.

### 1.2 JWST CEERS / JADES High-z Galaxy Catalogs

**Sources:** CEERS Collaboration, JADES Collaboration
**URLs:**
- https://ceers.github.io
- https://jwst-jades.github.io

**Use in BRT:**
- High-redshift galaxy stellar masses (hardcoded in `src/data/datasets.ts`)
- Redshift distribution
- Mass-to-light ratios
- Reionization timing

**Notes:** BRT uses these to compute ΔS(z) fits and mass-shift predictions. The high-z dataset is hardcoded in the Cosmology tab matching the paper.

### 1.3 Reionization Data (x_HI vs z)

**Sources:** Robertson et al., Finkelstein et al., Fan et al. (quasar damping wings)
**Use in BRT:**
- Reionization timeline
- Comparison with BRT coherence-boosted early structure formation

---

## 2. Galactic Dynamics

### 2.1 SPARC Rotation Curve Database

**Source:** Lelli, McGaugh & Schombert (2016)
**URL:** https://astroweb.cwru.edu/SPARC/
**Use in BRT:**
- Rotation curves for >150 galaxies (sample in `src/data/datasets.ts`)
- Radial acceleration relation (RAR)
- Baryonic mass models

**Notes:** BRT uses only baryonic mass; no dark matter halo profiles.

---

## 3. Cluster Mergers

### 3.1 Bullet Cluster (1E 0657-56)

**Source:** Clowe et al. (2006)
**URL:** https://arxiv.org/abs/astro-ph/0608407
**Use in BRT:**
- Lensing-gas offsets (hardcoded in `src/data/datasets.ts`)
- Collisionless vs collisional components
- Coherence-based morphology

### 3.2 El Gordo, MACS J0416, Abell 2744

**Sources:** Menanteau et al., Zitrin et al., Jauzac et al.
**Use in BRT:**
- Lensing maps
- Gas distributions
- Offset distances

**Notes:** Offsets are reproduced using BRT bounded drift σ (phenomenological) without dark matter.

---

## 4. Neutron Stars

### 4.1 NICER Mass-Radius Constraints

**Sources:** Riley et al. (2019), Miller et al. (2019)
**URL:** https://heasarc.gsfc.nasa.gov/docs/nicer/
**Use in BRT:**
- M-R bands (hardcoded in `src/data/datasets.ts`)
- Maximum mass constraints
- Comparison with BRT finite-core predictions

---

## 5. Black Holes

### 5.1 LIGO/Virgo/KAGRA Ringdown Data

**Source:** LIGO Scientific Collaboration
**URL:** https://www.ligo.org/science/PublicationCatalog.php
**Use in BRT:**
- Ringdown residuals
- Echo searches
- Horizon regularisation tests

### 5.2 Gravitational Redshift Formula (GR)

**Source:** Standard GR textbooks
**Use in BRT:**
- Mapping z -> ΔS(r)
- Computing T^c(r) near the horizon

---

## 6. Quark-Gluon Plasma (QGP)

### 6.1 ALICE / CMS Flow Data

**Sources:** ALICE Collaboration, CMS Collaboration
**URLs:**
- https://alice-collaboration.web.cern.ch
- https://cms.cern

**Use in BRT:**
- Elliptic flow (v₂)
- Shear viscosity to entropy ratio (η/s)
- Coherence-driven collective behaviour

---

## 7. Early Universe Physics

### 7.1 Baryogenesis Constraints

**Sources:** PDG (Particle Data Group), Sakharov conditions, CP-violation measurements
**URL:** https://pdg.lbl.gov
**Use in BRT:**
- CP-violation amplification
- Coherence-threshold-driven asymmetry

---

## 8. Biological Emergence

### 8.1 DNA Fidelity and Error Rates

**Sources:** NIST biochemical data, peer-reviewed polymerase fidelity studies
**Use in BRT:**
- Mapping biochemical error rates to Cₑ (in `src/data/datasets.ts`)
- Emergence threshold validation

### 8.2 LUCA Genome Stability

**Sources:** Moody et al. (2024) Nature Ecology & Evolution, Weiss et al. (Nature Microbiology)
**Use in BRT:**
- Coherence threshold in biological systems
- Stability vs drift analysis

---

## 9. General Physics References

- Ashtekar et al. (2006) --- LQG effective dynamics
- Misner, Thorne & Wheeler --- Gravitation
- Carroll --- Spacetime and Geometry
- PDG --- Particle physics constants

---

## Data Location in Codebase

All datasets used in the app are hardcoded in:

- **`src/data/datasets.ts`** --- Main dataset file with cosmology, SPARC, cluster, NICER, atomic, DNA, Planck, QGP, baryogenesis, and replicator chain data
- **`src/data/sources.ts`** --- Data source metadata (names, URLs, citations)
- **`src/utils/calculations.ts`** --- BRT calculation engine (all formulas from the paper)

---

## Data Integrity Rules

- No fabricated data
- All values must be traceable to a source
- Derived quantities must show equations + inputs
- If data is missing, the app must say so explicitly
- All plots must distinguish: observed data, BRT model curves, derived quantities

---

## Contributing New Data

To add a dataset:

1. Add the data array to `src/data/datasets.ts`
2. Add source metadata to `src/data/sources.ts`
3. Include citation, URL, and notes on preprocessing
4. Update this DATA_SOURCES.md
5. Submit a PR
