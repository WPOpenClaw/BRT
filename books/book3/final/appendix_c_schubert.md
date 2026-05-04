# Appendix C — The Schubert Cell Decomposition

> The Standard Model gauge group, fermion mass spectrum, and PMNS
> matrix all live inside the Schubert cell decomposition of
> PG(2, F₃). This appendix gives the explicit construction.

**Why q = 3 in one sentence:** q = 3 is the smallest field size
for which the Schubert filtration of PG(2, F_q) produces the cell
sequence [1, 3, 9] that maps onto the Standard Model gauge group
U(1) × SU(2) × SU(3). For the **canonical numbers** {1, 3, 9}
appearing throughout this appendix and their wider role across the
framework, see **Appendix B**.

## §1. The projective plane PG(2, F₃)

Over the finite field F₃ = {0, 1, 2} (arithmetic mod 3), the
projective plane PG(2, F₃) consists of:

- **13 points** (homogeneous coordinates [x : y : z] up to
  scaling)
- **13 lines** (each a 1-parameter family of points)
- Each line passes through **q+1 = 4 points**
- Each point lies on **q+1 = 4 lines**

The 13 points, with one canonical choice of representatives:

```
Cell₀ (1 point):  [1 : 0 : 0]
Cell₁ (3 points): [0 : 1 : 0], [1 : 1 : 0], [1 : 2 : 0]
Cell₂ (9 points): [0 : 0 : 1], [1 : 0 : 1], [2 : 0 : 1],
                  [0 : 1 : 1], [1 : 1 : 1], [2 : 1 : 1],
                  [0 : 2 : 1], [1 : 2 : 1], [2 : 2 : 1]
```

The decomposition `1 + 3 + 9 = 13` is the **Schubert filtration**
— the standard stratification of a projective plane by ascending
dimension.

### ASCII diagram — the [1, 3, 9] cell structure

```
                       PG(2, F₃) — 13 points, 13 lines, q = 3

                                 ●  Cell₀ (size 1, dim 0)
                                  \  z = 0 plane: the origin
                                   \  → U(1) hypercharge
                                    \
                              ● ● ●  Cell₁ (size 3, dim 1)
                              \ | /  z = 0, w = 0 line
                               \|/   → SU(2)_L weak isospin
                                ●     [3 generators]
                              ●●●●●
                            ●●●●●●●●● Cell₂ (size 9, dim 2)
                            ●●●●●●●●●  the affine plane (z ≠ 0)
                            ●●●●●●●●●  → U(3) → SU(3) colour
                                       [9 − 1 = 8 generators]

                Total: 1 + 3 + 9 = 13 = |PG(2, F₃)|
                Generators: 1 + 3 + 8 = 12 = 13 − 1
                                       (the projective quotient)
```

> *Figure C.1 placeholder — visual diagram of the Schubert
> filtration as nested projective subspaces, with the gauge-group
> assignment colour-coded. To be replaced with a properly drawn
> figure in the typeset edition. The figure should show: the
> 1-point Cell₀ as a single dot, the 3-point Cell₁ as a line
> through it, and the 9-point Cell₂ as the affine plane that
> together with the line and the point closes the projective
> plane at 13 points total.*

## §2. The cells and their gauge-theory roles

| Cell | Size | Gauge group | Role |
|---|---|---|---|
| Cell₀ | 1 (= q⁰) | U(1) | hypercharge / electromagnetism |
| Cell₁ | 3 (= q¹) | SU(2) | weak isospin, three generators |
| Cell₂ | 9 (= q²) | U(3) → SU(3) | colour; trace-projected to 8 generators |

Total gauge generators: 1 + 3 + 8 = 12 = |PG(2,F₃)| - 1. The
"-1" is the projective overall U(1) quotient (taking the U(3) on
Cell₂ down to SU(3)).

## §3. The incidence matrix

`gap92_quantum_geometry.py` constructs the incidence matrix
between primary and dual cells:

```
            dCell₀  dCell₁  dCell₂
Cell₀         0      1      3       (sum = 4)
Cell₁         1      2      9       (sum = 12)
Cell₂         3      9     24       (sum = 36)
```

Row sums: 4, 12, 36 = |Cell_i| × (q+1). Each row sums to the
total number of incidences from cells of that size to all dual
cells.

The diagonal asymmetry (I[1,1]=2 vs I[2,2]=24) is the source of
the **μ-τ asymmetry** in PMNS:

> sin²θ₂₃ = (1/2)(1 + (Cell₁ asymmetry)/(|PG|)) = (1/2)(1 + 2/13) = 15/26

The diagonal ratio I[2,2]/I[1,1] = 24/2 = 12 = |PG(2,F₃)| - 1
recovers the gauge boson count from a different angle.

## §4. Schubert assignment is unique

`gap198_fermion_mass_nogo.py` (53 tests) proves that the
assignment of fermion sectors to Schubert cells is **unique up
to conjugacy** at q=3. There are exactly 24 candidate orderings;
only one (the Bruhat order at d=4) produces the observed
fermion mass hierarchy.

This means the fermion mass spectrum is forced — not fitted —
once the Schubert decomposition is in place.

## §5. The bridge factor (q-1)/q = 2/3

Many BRT corrections involve the bridge factor:

> (q-1)/q = 2/3 at q=3

Examples:
- PMNS θ₁₃ correction (gap121)
- δ_CP correction (gap122)
- Σm_ν via Schubert filtration (gap204)
- [NiFe]-hydrogenase active-site geometry (gap136: 4/6 = 2/3)
- CKM Wolfenstein A correction (gap74)

The bridge factor is universal at q=3 because it is the
geometry's natural step between Cell₁ (size 3) and Cell₂ (size 9):
the ratio of (q-1) to q expresses the "Pascal-step" deficit.

## §6. The universal correction scale 1/13

All sub-leading-order BRT corrections in the PMNS sector are
multiples of 1/13 = 1/|PG(2,F₃)|:

- θ₁₂: correction (q-1)/|PG| = 2/13
- θ₂₃: correction (q-1)/|PG| × 1/2 = 1/13 (in the 15/26 formula)
- δ_CP: shift 2π/13 above π
- sin²θ_W: 3/13 (leading-order itself)

The 1/13 is the inverse of |PG(2,F₃)|; it is the projective
plane's "resolution scale" — the smallest fractional correction
the geometry admits.

## §7. Extension to PG(3, F₃) — the 40

The 3-dimensional projective space over F₃ has:

> |PG(3, F₃)| = q³ + q² + q + 1 = 27 + 9 + 3 + 1 = 40

The 40 is one of the nine canonical numbers (Appendix B). It
appears in:

- m_t / m_b ratio (= |PG(3,F₃)| ≈ 40)
- Schubert decomposition for higher-mass fermion sectors
- Extension to 4D Schubert cells [1, 3, 9, 27] for the full PG(3,F₃)

## §8. The dimensional ladder is the cell hierarchy

The dimensional ladder 2 + 4 + 7 + 11 = 24 = |S₄| (Chapter 1)
is dual to the cell hierarchy:

- Cell at dim 0: trivial (size 1) — U(1) at d=4 spacetime
- Cell at dim 1: line (size q=3) — SU(2)
- Cell at dim 2: plane (size q²=9) — SU(3)
- (Hypothetical cell at dim 3: would have size q³=27)

The 24 = 1 + 3 + 9 + 11 in another arrangement, where 11 is the
authority-layer correction. The Schubert filtration and the
dimensional ladder are the same structure viewed from two
angles.

---

*One projective plane (13 points). One field (F₃). One
filtration (1+3+9). One Standard Model.*
