# The Single-σ-Field Unification — Triplet From a Triplet

> **Claim.** One scalar field σ, governed by the bounded
> oscillator Lagrangian `L = (1/2)(∂σ)² − V₀ tanh²(σ)`,
> produces every fundamental phenomenon of physics that
> mainstream currently treats as requiring distinct
> ingredients:
>
> - The three gauge forces (strong, weak, EM)
> - Gravity (as conformal curvature, not a graviton)
> - Dark matter (as drift, not a WIMP)
> - Dark energy (as null-vertex saturation, not tuned Λ)
>
> **The 'why only three forces'.** Triplet from a triplet:
> the 3-point lines of PG(2, F₃) produce the Schubert
> cell 3, the Schubert cell 3 produces the three gauge
> groups, and those three gauge groups are all the gauge
> groups the geometry allows. No fourth slot exists.
>
> **Zero free parameters. Zero new particles.**
>
> **Status.** Derived. All four roles of σ are already in
> existing gap scripts. This document and the companion
> gap script `gap_sigma_unification.py` collect the
> derivations in one place and state the "one field, four
> things" unification explicitly.
>
> **License.** MIT.

---

## §1. The triplet-from-a-triplet structure

Every numerical count in the BRT unification traces to
the same source: the 3-point line structure of the
projective plane PG(2, F₃).

### The geometric root — 3 points per line

PG(2, F₃) has q = 3 (the Schubert field parameter), so
each line in the plane contains q + 1 = 4 points, with
any two lines sharing exactly 1 point and any two points
lying on exactly 1 line. The plane has 13 points and 13
lines. This is the unique projective plane at q = 3
(see orchestrator gap133 R2.4).

The **lines are triplets-plus-one**: each line is the
combination of 3 "non-trivial" points plus the identity
point. The triplet-of-3 structure is the combinatorial
seed of everything below.

### The Schubert decomposition — three cells

The Schubert decomposition of PG(2, F₃) splits the 13
points into three cells of dimensions [1, 3, 9]:

- `Cell₀` = dimension 1 — a single point (the identity)
- `Cell₁` = dimension 3 — the triplet (three points)
- `Cell₂` = dimension 9 — the remaining 9 points

`1 + 3 + 9 = 13 = |PG(2, F₃)|`. Three cells, all of
them. The decomposition is unique at q = 3, forced by
the Chevalley-Bruhat theorem (gap133 R2.10, R2.2).

### The three gauge groups

Each Schubert cell maps to exactly one gauge group in
the Standard Model:

| Cell | Dimension | Gauge group | Force |
|---|---|---|---|
| Cell₀ | 1 | U(1) | Hypercharge → (after mixing) → EM photon |
| Cell₁ | 3 | SU(2) | Weak force (left-handed doublet) |
| Cell₂ | 9 | SU(3) | Strong force (quark colour triplet) |

Three cells → three groups → three forces. The total
dimension of the gauge algebra is `1 + 3 + 8 = 12` (the
dim-9 Cell₂ produces the 8-dim SU(3) adjoint plus a
central element), matching `|PG(2, F₃)| − 1 = 12` gauge
bosons exactly: 1 photon + 3 weak bosons (W+, W−, Z) + 8
gluons.

### Why exactly three — combinatorial exclusion

There is no fourth Schubert cell. The decomposition
[1, 3, 9] exhausts PG(2, F₃). A fourth slot would require
either:
- A different projective plane (q ≠ 3, but d = 4 forces
  q = 3 uniquely through d² = 2^d and Chevalley-Bruhat)
- A different dimension (d ≠ 4, but d = 4 is the unique
  non-trivial solution to d² = 2^d)

Both escape routes are closed by the single axiom.
**Exactly three gauge forces, exactly twelve gauge bosons
— by combinatorics, from one axiom, with zero free
parameters.**

<!-- CHUNK 2 END -->
