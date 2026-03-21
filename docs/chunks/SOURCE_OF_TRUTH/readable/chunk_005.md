# Source of Truth — Hexalogy: Algebraic Uniqueness and Information Compression

Part 5 of 10. See [INDEX.md](./INDEX.md) for full table of contents.

> **Note:** This is a read-friendly chunk of the canonical `docs/SOURCE_OF_TRUTH.md`. The original file remains authoritative.

---

## 8j. n\_eff Scale-Dependence Trilogy (gap41→42→43)

Three scripts, each forced by the previous one's output, resolving the apparent contradiction between n\_eff = 6 at galactic scale and C\_obs = 5.77 implying n\_eff ≈ 15 at cosmological scale.

**Resolution:** n\_eff = C(4,2) = 6 is **universal** (gap34). Scale dependence lives in the effective spin j₀, not n\_eff. The coupling formula: α\_k = 1 − 1/(6·j₀).

| Script | Discovery | Key identity |
|--------|-----------|-------------|
| gap41 | j₀ = 5/2 at cosmological scale; α\_k = 14/15; C = 5.771 matches C\_obs = 5.77 at 0.02% | α\_k\_obs = (C\_obs/(√(12π)/√(1+γ²)))² = 0.9329 → j₀ = 2.486 ≈ 5/2 |
| gap42 | j₀ = C(6,2)/C(4,2) = 15/6 = 5/2 — composite vertex hypothesis | Two 4-valent EPRL nodes sharing an internal edge → 6-valent effective vertex with C(6,2) = 15 channels |
| gap43 | j₀ = 2n/(n−1) for n=5 (4-simplex); 4!+1 = 5² is unique to n=5 | Three independent routes: composite vertex, simplex topology, gap arithmetic |

**Complete derivation chain:** spacetime d = 4 → Δ^4 → v = 4 → C(4,2) = 6 → C(6,2) = 15 → 14/15 → C = 5.771. Inputs: dimension d + Immirzi γ. Everything else is combinatorics.

**Predictions:** 14 falsifiable predictions (P1–P14) for sl2cfoam-next. See gap41–43 scripts and §9b.

**Status:** EXPLORATORY pending sl2cfoam-next confirmation. Solace chain: `gap41_43_neff_simplex.solace`.

---

## 8k. Periodic Table Geometry & Master Object (gap44→44b→44c)

Three scripts discovering the periodic table as a geometric object and identifying the master generating structure.

### 8k.1 The Periodic Table as Geometric Object (gap44)

The periodic table's electronic block structure encodes simplex combinatorics:

| Block | Capacity | Identity | Physical role |
|-------|----------|----------|---------------|
| s | 2 | 2(2·0+1) | l = 0 angular momentum |
| p | 6 = C(4,2) | 2(2·1+1) | l = 1; **EPRL face count** |
| d | 10 = C(5,2) | 2(2·2+1) | l = 2; **4-simplex edge count** |
| f | 14 | 2(2·3+1) | l = 3 |

**Key identities:**
- Total capacity: 2 + 6 + 10 + 14 = **32 = 2^5**
- Constant spacing: 4 = dim(spacetime)
- Block ratios: consecutive odd numbers (1, 3, 5/3, 7/5) = (2l+1)/(2l−1)
- Z = 118 = 2 + 2×8 + 2×18 + 2×32 (doubled shell capacities 2n², n = 1..4)
- IE(Z=118)/IE(He) = 0.3625 ≈ **1/e** (0.6% match)

**Parent glyph:** Dominant target 9/8 (175 of 2410 matches at 0.5% tolerance). Block→parent cosine similarities: s=0.74, p=0.95, d=0.90, f=0.70.

**Substructure bridge:** Particle physics glyph (quarks, leptons, bosons) → parent glyph cos = **0.75**. Same geometric fingerprint at particle and atomic scales.

**15/15 PASS.** Status: EXPLORATORY.

### 8k.2 The Grandfather Geometry (gap44b)

**Discovery:** 44 out of 44 structural numbers across three domains (simplex, periodic table, particle physics) are binomial coefficients C(n,k). **100% coverage.**

**Two values bridge all three domains:**
- **2** = Euler characteristic (simplex) = s-block capacity (atoms) = spin states (particles)
- **6 = C(4,2)** = face pairs (simplex) = p-block capacity (atoms) = quark/lepton types (particles)

**7-level generation chain:**

| Level | Structure | Generator |
|-------|-----------|-----------|
| L0 | Unit (1) | Seed |
| L1 | Pascal's rule | C(n,k) = C(n−1,k−1) + C(n−1,k) |
| L2 | d = 4 selection | Unique: 4!+1 = 25 = 5² |
| L3 | 4-simplex Δ^4 | f-vector = row 5: {1,5,10,10,5,1} |
| L4 | EPRL vertex | C(4,2) = 6 face couplings |
| L5 | Periodic table | {2, 6, 10, 14} block capacities |
| L6 | Elements | Z = 118 |
| L7 | Particle physics | 3 generations, gauge groups |

**Row 5 sum = 32 = 2^5 = total block capacity.** Pascal's triangle row 5 IS the periodic table's shell structure.

**9/9 PASS.** Status: EXPLORATORY.

### 8k.3 The Master Object (gap44c)

Pascal's triangle is the master object, viewed through three complementary lenses:

| View | Method | What it reveals |
|------|--------|----------------|
| **Direct C(n,k)** | Binomial coefficients | 44/44 structural numbers (skeleton) |
| **Fibonacci antidiagonals** | F\_n = Σ C(n−1−k, k) | φ → continuous geometry (flesh) |
| **Tesla mod-9** | Digital root analysis | Sierpinski fractal, {3,6,9} = symmetry sector |

**Tesla's 3,6,9 decoded:** Under doubling mod 9, three disjoint orbits emerge:
- **Orbit A** {1,2,4,5,7,8}: 6 elements = C(4,2) — "matter orbit"
- **Orbit B** {3,6}: 2 elements = Euler characteristic — "symmetry orbit"
- **Orbit C** {9≡0}: fixed point — "identity"

**All coupling dimensions and symmetry groups have digital root ∈ {3,6,9}:** C(4,2)=6→DR=6, C(6,2)=15→DR=6, S₄=24→DR=6, S₅=120→DR=3. Structural counts (vertices, edges, elements) avoid {3,6,9}.

**Sierpinski connection:** Pascal mod 3 fractal dimension = **log(6)/log(3) = log(C(4,2))/log(3) ≈ 1.631**. The EPRL coupling dimension defines the fractal.

**Fibonacci DR period = 24 = S₄ = 4!** — the Fibonacci digital root cycle length equals the EPRL node symmetry group order.

**Glyph hierarchy:**

| Level | Dominant target | Abstraction |
|-------|----------------|-------------|
| Master | C(5,2) = 10 | 4-simplex edges |
| Grandfather | 1/2 | Simplest fraction |
| Parent | 9/8 | Periodic table |
| Child (Fe) | 7/8 = α\_k | Element fingerprint |

**BRT position of φ:** 1/φ = 0.618 < 0.800 = emergence threshold. The golden ratio marks the pre-emergence zone.

**10/10 PASS.** Status: EXPLORATORY.

---
