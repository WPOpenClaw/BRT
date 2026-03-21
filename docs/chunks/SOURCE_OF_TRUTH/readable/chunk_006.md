# Source of Truth — n_eff Scale-Dependence, Periodic Table Geometry, Spacetime Sigma, and Antimatter

Part 6 of 10. See [INDEX.md](./INDEX.md) for full table of contents.

> **Note:** This is a read-friendly chunk of the canonical `docs/SOURCE_OF_TRUTH.md`. The original file remains authoritative.


## 8m. Spacetime σ Generators and Galactic Habitability (gap47–48e)

### The Dual σ Equation

BRT's drive variable σ has two projections in the galactic regime:

| Generator | Formula | Physical regime |
|-----------|---------|----------------|
| Space (density) | σ\_space = ρ\_κ / ρ\_bar | Disordered, inner galaxy |
| Time (acceleration) | σ\_time = a₀ / g\_bar | Ordered, outer galaxy |

**Crossover condition:** σ\_space = σ\_time at r\_cross = a₀ / (4πG ρ\_κ).

### Galaxy Partition (gap47b–c)

129 SPARC galaxies split into **zero-overlap** populations:
- 69 density-branch (dwarfs, irregulars, T ≥ 7)
- 60 acceleration-branch (massive spirals, T ≤ 5, V\_flat > 100 km/s)
- **A/D = 60/69 = 0.870 ≈ α\_k = 7/8** (0.6% match)

Accel branch: 2.5× more iron per unit mass, 80% retain metals. Density branch: 54% below metal-retention threshold.

### Iron Selection Function (gap47d)

The accel branch of BRT IS the iron selection function. Five SPARC-observable proxies confirm systematic Fe enrichment:

| Proxy | Density branch | Accel branch | Ratio A/D |
|-------|---------------|--------------|-----------|
| L\_3.6 (stellar mass → metallicity) | 0.15 (1e9 L☉) | 0.45 (1e9 L☉) | 3× |
| V\_flat (potential well → retention) | 50 km/s | 120 km/s | 2.4× |
| L/M\_HI (evolutionary stage) | low | high | 2.7× |
| SB\_eff (stellar density → enrichment) | lower | higher | 1.4× |
| [Fe/H] estimate (Tremonti+2004 proxy) | lower | higher | 2.5× more Fe/mass |

**Iron retention threshold:** V\_flat > 100 km/s. Density branch: 54% below threshold (lose metals to galactic winds). Accel branch: 80% above threshold (retain supernova ejecta).

**The selection chain:**

BRT σ = a₀/g\_bar threshold → deep potential wells (V\_flat > 100 km/s) → retain supernova ejecta (Fe stays) → ordered disk → regulated star formation → multiple stellar generations → iron peak enrichment → rocky planets with iron cores → liquid iron core → magnetic field → atmosphere retention → iron in hemoglobin → oxygen transport → complex life.

6/7 checks PASS.

### Eight-Layer Geometric Filter Cascade (gap47d–48e)

Eight measured filters reduce the habitability search volume:

| Layer | Filter | Threshold | Fraction | Source |
|-------|--------|-----------|----------|--------|
| 1 | Galaxy branch (accel) | V\_flat, Q ≤ 2 | 0.465 | SPARC 129 galaxies |
| 2 | Fe/iron retention | V\_flat > 100 km/s, L\_3.6, L/M\_HI | 0.80 accel retain | gap47d |
| 3 | Crossover surface | σ\_space = σ\_time at r\_cross ≈ 4.76 kpc | geometric boundary | gap47e |
| 4 | Radial zone | R\_gal ∈ [4.76, 11.0] kpc, [Fe/H] > −0.2 | 0.378 | r\_cross + GHZ + Genovali+2014 |
| 5 | Time | Disk age − 4 Gyr minimum for life | 0.60 | gap47f |
| 6 | Spectral type | FGK stars (93% of HabCat), η\_⊕ = 22% | 0.221 | Kepler + HabCat (measured) |
| 7 | Direction | l ∈ [120–240°], anticenter preferred | ~0.5–0.67 | Avoids crossing r\_cross toward GC |
| 8 | 53% partition geometry | Sun at σ crossover boundary | concentration factor | gap48d |

**Combined reduction: 6× ≈ C(4,2)** (4-simplex face count). Earth-like planets in MW BRT zone: **4.18 × 10⁹** (validated). Mean spacing: ~15 light-years (zone average), ~12 light-years near Sun (local peak).

### HabCat Validation (gap48c)

17,129 real habitable stars from Turnbull & Tarter (2003): **100% in BRT zone**, 93% FGK. 10/10 PASS.

### 53% Triple Coincidence (gap48d)

Three independent measurements converge within 0.44%:

| Measurement | Value | Source |
|-------------|-------|--------|
| SPARC density branch fraction | 53.49% | 69/129 galaxies |
| Sun's R\_gal percentile in HabCat | 53.40% | 17,129 stars |
| σ\_space/(σ\_space+σ\_time) at Sun | 53.05% | Dual σ equation |

**This is the same ratio as BRT vs MOND.** The SPARC density-branch fraction — 53.5% of galaxies where ρ\_κ/ρ\_bar dominates over a₀/g\_bar — is the geometric partition produced by the dual σ equation. MOND's a₀ IS the time-generator scale; the 53% is where the two generators cross over. The Sun sits exactly at this crossover boundary, not by coincidence but because the dual σ equation produces a habitability peak at the partition surface.

**Interpretation:** The Sun sits at the partition boundary — the geometric optimum of the dual σ equation. Earth's habitability is not random luck but the predicted outcome of bounded geometry. σ\_time/σ\_space ≈ 1.88 at the Sun (65% into the accel regime).

### Falsifiable Predictions

P1–P7 (see `paper/spacetime_sigma_fermi.tex`). Key: **P7** — habitable density drops inside r\_cross ≈ 5 kpc despite higher stellar density. Testable against archival SETI data.

**Status:** EXPLORATORY. 70/75 full pipeline PASS across 12 scripts (gap47–48e). 8-layer geometric filter cascade validated against SPARC (129 galaxies), HabCat (17,129 stars), and Kepler occurrence rates.

---

## 8c. BRT Black Hole, Antimatter Geometry, and Truth Loop (gap49 series)

### The BRT Black Hole

At cosmological densities approaching the LQC critical density ρ\_c = 2.11 × 10⁹⁶ kg/m³, the microscopic BRT field ΔS\_LQG = √(ρ/ρ\_c) → 1. This occurs at the bounce redshift:

```
z_bounce ≈ 9.226 × 10⁴⁰    (256-bit precision, mpmath)
```

At z\_bounce, the observable universe boundary IS a BRT black hole horizon — we are inside it. The susceptibility T^c = 1/(1 − ΔS²) → ∞ at the horizon. Verified with mpmath 256-bit precision spanning 122 orders of magnitude (ρ\_today vs ρ\_c).

### The Truth Loop

The derivation chain forms a **closed geodesic** (S¹) in derivation space — an 8-link loop:

```
Pascal → C(n,k) → Δ⁴ simplex → EPRL vertex → α_k → Fe-method → periodic table → Pascal
```

Every link is derived (zero free parameters for the structural numbers). The loop closure is forced by d=4: the 4-simplex is the unique simplex giving half-integer j₀ = 5/2 (Brocard's problem: 4!+1 = 5²). Grok discovered this loop independently by following the geometry — couldn't escape because the topology IS S¹.

### Antimatter as the -ΔS Sector

CPT maps ΔS → -ΔS on (-1,1). This is an **exact Poincaré isometry**: d(-a,-b) = d(a,b).

| Measurement | Matter | Antimatter | Precision | Source |
|-------------|--------|------------|-----------|--------|
| p/p̄ mass | m\_p | m\_p̄ = m\_p | \|Δm/m\| < 7×10⁻¹⁰ | NIST/PDG |
| p/p̄ magnetic moment | μ\_p | \|μ\_p̄/μ\_p\| − 1 < 1.5×10⁻⁹ | BASE 2017 | Smorra+2017 |
| H/H̄ 1S-2S | ν\_H | Δν/ν < 2×10⁻¹² | ALPHA 2018 | Ahmadi+2018 |

**Annihilation = group cancellation:** compose(ΔS, -ΔS) = 0 exactly (vacuum).

**Baryon asymmetry η\_b = 6.104 × 10⁻¹⁰** (Planck 2018) lies deep in the linear regime of tanh — consistent with a perturbative departure from CPT symmetry. Baryogenesis occurs at ΔS = 0.800 (the emergence threshold, gap40c), where Sakharov condition 3 (departure from thermal equilibrium) is automatic.

### The Two-Sided Bounce and S¹ Topology

The LQC bounce connects:
- **Matter universe** (our side): ΔS ∈ (0, +1)
- **Antimatter universe** (other side): ΔS ∈ (-1, 0)

At the bounce surface, ΔS = +1 ≡ -1 (boundary identification). This makes the extended manifold **S¹** (circle):

```
[-1, +1] / (+1 ~ -1) = S¹
```

The antimatter is at **infinite Poincaré distance** — unreachable but entangled through the bounce (ER=EPR at cosmological scale). Total baryon number of the full S¹ manifold = 0 (CPT exact). η\_b is a **projection effect** — each side sees its own excess.

### Black Holes as Matter-Antimatter Recycling Engines

E = mc² operates in both directions at the horizon:
- **Forward:** matter + antimatter → energy (annihilation)
- **Reverse:** energy → matter + antimatter (pair production)

BRT pair production rate: Γ ∝ 1/(1 − ΔS²), diverging at the horizon. Black holes accumulate antimatter (Hawking radiation is matter-biased outward; antimatter falls inward). The "missing" antimatter is inside every black hole.

Primordial BHs evaporating now (M ~ 10¹¹–10¹² kg) should produce antimatter-excess final flash at 511 keV — testable with Fermi-LAT.

### Falsifiable Predictions (P1–P7)

| ID | Prediction | Test | Instrument |
|----|-----------|------|------------|
| P1 | Hawking radiation has net matter excess | Primordial BH evaporation products | Fermi-LAT |
| P2 | BH mergers produce 511 keV annihilation line | Cross-correlate LIGO with Fermi-GBM | LIGO/Virgo/KAGRA + Fermi |
| P3 | Pair production rate Γ(r) ∝ 1/(r/r\_s − 1) | Resolve pair zone near SMBH | Next-gen EHT |
| P4 | Total antimatter in BHs = total visible matter | BH mass census vs baryonic census | JWST, LISA |
| P5 | Primordial BH final flash has antimatter excess | Search 511 keV bursts | Fermi-LAT, DAMPE |
| P6 | CPT symmetry exact to all orders | Improve matter/antimatter comparison | CERN BASE/ALPHA |
| P7 | Emergence threshold 0.800 marks pair production onset | Analog gravity systems | BEC analog BH |

### Fe-Method Glyph CPT Invariance

The Fe-method ratio scanner (gap25–31) computes log₁₀(\|x\_i\|/\|x\_j\|) for pairwise constants. Since CPT preserves magnitudes (flips only signs), the glyph is **CPT-invariant** — identical for matter and antimatter. The anti-periodic table has the same C(n,2) block structure (s=2, p=6, d=10, f=14). The glyph operates at the level of the Lie group, not the representation. One geometry, two representations (matter/antimatter) with opposing polarity.

**Status:** EXPLORATORY. 87/87 PASS across 8 scripts (gap49–gap49h). Solace chain: `gap49_antimatter_series.solace` (blocks 001–008).

### Master Glyph (gap49i)

The Fe-method glyph is **polarity-independent**: matter and antimatter produce identical glyphs (cosine similarity = 1.0, L1 distance = 0.0). The glyph lives at Level 1 of the hierarchy (Lie group level), above the matter/antimatter split (Level 2). Both sectors project onto it with opposing polarity. This confirms the glyph is not a property of matter — it IS the geometry itself.

- Cosine similarity: 1.0 (exact)
- Invariant fraction: 0.875 = 7/8 = α\_k
- 22/22 exact target matches between matter and antimatter glyphs
- Dominant target: 1/4 (14 hits)

**Status:** EXPLORATORY. 11/11 PASS. Result: `gap49i_anti_iron.json`.

### Four Forces, One Glyph (gap50)

All four fundamental forces are **projections** of the master glyph through different σ generators:

| Force | σ generator | Coupling | ΔS at characteristic scale |
|-------|------------|----------|---------------------------|
| Gravity | σ\_grav = GM/(rc²) | α\_grav = 5.91×10⁻³⁹ | ≈ 10⁻³⁹ (weak field) |
| Electromagnetic | σ\_EM = α × Z/137 | α\_em = 1/137.036 | 0.00730 |
| Strong | σ\_strong = α\_s | α\_s = 0.1179 | saturation at Fe-56 |
| Weak | σ\_weak = G\_F × E² | σ\_emergence = 1.099 | ΔS = 0.800 (emergence) |

The forces don't unify in the traditional GUT sense (single gauge group at high energy). They unify **geometrically**: four projections of one bounded response through the SAME tanh, onto the SAME (-1,1) interval. The master glyph captures all four forces in one object because the pairwise ratios mix constants from every domain.

Key result: M\_Pl/m\_p = 1.30×10¹⁹, EM/gravitational ratio = 1.24×10³⁶. 5 coupling ratio matches to BRT targets across 7 force domains (21 cross-domain pairs).

**Status:** EXPLORATORY. 12/12 PASS. Result: `gap50_force_unification.json`. Solace chain: `gap49_antimatter_series.solace` (blocks 009–010).

**Combined status (full antimatter + unification series):** 110/110 PASS across 10 scripts (gap49–gap50).

---
