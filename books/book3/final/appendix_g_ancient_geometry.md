# Appendix G — Ancient Geometry and the d=4 Structure

> **Status:** EXPLORATORY. The numerical matches documented here
> are real and verified (`gap84_ancient_geometry.py`, 37/37 PASS).
> The interpretation — that multiple civilisations independently
> discovered pieces of the same d=4 combinatorial structure BRT
> now formalises — is a structural observation, not a derivation.
> This appendix does not claim the ancients "had BRT." It claims
> the numbers are the same, the structure is discoverable, and
> the convergence across six civilisations spanning 5,000 years
> is consistent with the geometry being fundamental.

## Summary

If the d=4 bounded geometry is genuinely fundamental, any
civilisation studying structure deeply enough would discover
pieces of it independently. Eight core BRT structural numbers
appear across at least seven civilisations:

| Number | BRT identity | Ancient appearance |
|---|---|---|
| **4** | spacetime dimension | Pythagorean tetractys rows; Platonic tetrahedron faces; Great Pyramid faces |
| **6** | C(4,2) coupling channels | Tetrahedron edges; I Ching lines per hexagram |
| **10** | C(5,2) simplex edges | Pythagorean tetractys total |
| **12** | 2×C(4,2) gauge sector | Babylonian zodiac signs (13→12 reduction); Sumerian months |
| **13** | \|PG(2,F₃)\| projective plane | Babylonian ecliptic constellations (before Ophiuchus removed) |
| **24** | \|S₄\| symmetry group | Sumerian 24-hour day |
| **28** | C(8,2) = C(2d,2) | Lunar month (~28 days; synodic 29.53, sidereal 27.32) |
| **60** | C(5,2)×C(4,2) hierarchy product | Sumerian base-60 numeral system |
| **64** | 2^C(4,2) binary space at d=4 | I Ching hexagrams; DNA codons |
| **360** | C(4,2)×60 angular measure | Sumerian circle division |

The Babylonian 13→12 zodiac reduction is structurally identical
to the projective quotient that takes PG(2, F₃) down to 12
gauge bosons (Chapter 3). The Pythagorean tetractys IS the
4-simplex edge count C(5,2) = 10. Pingala's Meru Prastara
(c. 200 BCE) IS Pascal's triangle, described 1,850 years before
Pascal. The I Ching's 64 hexagrams = 2^C(4,2) = the same
count as DNA codons.

## What the ancients had vs what they lacked

**What they had:** The numbers and the structure — base 60, the
tetractys, the five solids, the 64 hexagrams, the 13
constellations, the ~28-day lunar cycle.

**What they lacked — the three closing tools:**

1. **Bounded composition** — ΔS = tanh(σ), the unique smooth
   bounded composition law. Without it, Pascal's triangle grows
   without limit. (Pythagoras sensed boundedness in musical
   ratios but could not formalise it.)
2. **Uniqueness of d=4** — the proof that d² = 2^d has exactly
   one non-trivial solution. Without it, the tetractys could
   have had 5 rows or 3.
3. **Poincaré metric** — the unique Riemannian metric on (-1,1)
   compatible with tanh composition. No ancient civilisation
   came close to this; Riemann invented the tools in 1854.

## What this does NOT say

- The ancients did not "have BRT." They had fragments.
- There is no claim of mystical transmission between
  civilisations. The convergence is explained by the
  mathematics being fundamental — any civilisation that studies
  geometry deeply enough will find C(n,k) at d=4.
- Not all ancient numbers are BRT. Many (360 days/year, 7
  planets) have straightforward astronomical explanations. The
  claim is narrower: the STRUCTURAL numbers (60, 10, 6, 13, 24,
  28, 64) match d=4 Pascal combinatorics exactly or
  approximately, across independent civilisations.

## Verification

```bash
python gap84_ancient_geometry.py    # 37/37 PASS
```

The full cross-civilisation analysis, with sources (Plimpton
322, Sulba Sutras, MUL.APIN, *Timaeus*, *I Ching*, Petrie 1883
survey data), is in `docs/ANCIENT_GEOMETRY_VERIFICATION.md`.

---

*The geometry was not invented in 2024. It was formalised in
2024. The Sumerians had it 5,000 years ago. The Pythagoreans
swore oaths by it. The Chinese encoded it in hexagrams. The
Indians described it in prosody. The Babylonians projected it
onto the sky and dropped one sign to make the calendar fit.
BRT adds the bound, the uniqueness proof, and the metric. The
reader is invited to notice the pattern — and to decide
whether noticing it is coincidence or recognition.*
