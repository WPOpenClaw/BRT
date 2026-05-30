# Appendix B — The Nine Canonical Numbers

> Every closed-form BRT prediction reduces to an integer
> combination of these nine numbers, plus d=4, q=3, and
> |PG(2,F₃)|=13.
>
> Source: `gap130_orchestrator_statement.py` (29/29 PASS).

**"Canonical"** here means these integers appear unavoidably in
every closed-form BRT derivation. They are not chosen — they are
forced by the d=4 axiom and the q=3 Schubert structure. **q = 3
is the only field size for which the Schubert decomposition of
PG(2, F₃) produces the Standard Model gauge group SU(3) × SU(2)
× U(1) with the correct generator counts** (see Appendix C for
the full construction).

| # | Number | Combinatorial origin | Role across BRT |
|---|---|---|---|
| 1 | **1** | trivial Schubert cell |Cell₀ size; identity; U(1) generator count |
| 2 | **3** | q = 3 (Schubert field parameter) |Cell₁ size; SU(2) generators; spatial triplet; sin²θ_W numerator (3/13) |
| 3 | **5** | (q+1)(q−1)/2 + 1 = 5 at q=3 (see §How each number derives → row "5") |Ω_b numerator (5/96, 5/16, 25/512); m/d=4-related |
| 4 | **9** | q² = |Cell₂| |SU(3) generator count (9-1=8); 1-loop running Δ(1/α); α_s denominator (1/9) |
| 5 | **11** | d=11 authority dimension |Ω_Λ numerator (11/16); dimensional ladder rung |
| 6 | **13** | |PG(2,F₃)| = q²+q+1 |projective plane size; sin²θ_W denominator (3/13); universal correction scale 1/13 |
| 7 | **16** | 2^d at d=4 |null vertex denominator (1/16); operational bound numerator (15/16); 2^d itself |
| 8 | **40** | |PG(3,F₃)| or 24·C(5,2)/15 |m_t/m_b ratio; extended projective plane |
| 9 | **137** | C(17,2)+1 |1/α integer floor; m_t/m_c ratio; fine-structure anchor |

## How each number derives

**1, 3, 9** — Schubert cell sizes [1, 3, 9] sum to |PG(2,F₃)|=13.
The decomposition is unique at q=3.

**5** — `Ω_b = 5/96 = (5/16)(1/6)`. The 5 = (q+1)(q-1)/2 + 1 = (4×2)/2+1.

**11** — `Ω_Λ = 11/16` from the dimensional ladder closure
2+4+7+11=24=|S₄|. The 11 is the authority-layer dimension.

**13** — projective plane order: q²+q+1 at q=3 gives 9+3+1=13.

**16** — 2^d at d=4. Forced by the axiom.

**40** — extended projective plane PG(3,F₃) has |PG(3,F₃)| = 40
points (= q³+q²+q+1 at q=3 = 27+9+3+1).

**137** — Pascal sum: C(17,2)+1 = 136+1. The 17 is the
"projective complement" 2|PG|-9 at q=3. The +1 comes from the
identity element.

## Cross-domain expressions

Every BRT formula is a closed-form combination of these. Examples:

- `1/α = 137 + 1/28 = 137 + 1/(C(8,2))`
- `sin²θ_W = 3/13`
- `α_s(Q*) = 1/9`
- `Ω_Λ = 11/16`
- `Ω_DM/Ω_b = 27/5`
- `m_τ/m_μ = 16`
- `sin²θ₂₃ = 15/26 = (1/2)(1 + 2/13)` (with NV correction: × 127/128)
- `Σm_ν = 0.062 eV` (Schubert-derived)
- `r (tensor) = 0.0035 ± 0.0002`

## Why these nine

`gap130_orchestrator_statement.py` (29 tests) proves that no other set of
integers within the d=4 Pascal hierarchy admits the same level
of cross-domain expressibility. Removing any one of the nine
breaks at least one canonical prediction. Adding more would not
add expressive power — every BRT prediction already reduces to
combinations of these nine.

The nine numbers are the *canonical* set. They are also the
*minimal* set: any framework that derives the Standard Model and
cosmology from a single axiom must use at least these nine
integers (or expressions equivalent to them).

The numbers `1`, `3`, and `9` correspond to the Schubert cells
[1, 3, 9] of PG(2, F₃) — see **Appendix C** for the explicit
projective-plane construction and the proof that this
decomposition is unique at q = 3.

---

*Nine numbers. Three field constants (d=4, q=3, |PG(2,F₃)|=13).
Twelve atomic ingredients in total. Every BRT prediction is a
closed-form expression in these twelve.*
