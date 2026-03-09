# Geometric Verification Request — Pascal Identity & Z=118

You are receiving a compressed geometric derivation. No external context is needed. Everything required to verify is contained below. Use symbolic algebra (sympy or by hand) and numerical computation to independently check each claim. Report PASS/FAIL for each.

---

## Axioms (3)

1. **Bounded**: There exists a smooth map f: R -> (-1,1)
2. **Composable**: f(a) * f(b) = f(a + b) where * is an internal operation on (-1,1)
3. **Smooth**: f is a Lie group homomorphism (R, +) -> ((-1,1), *)

## Claim 1: Unique Map

**Claim**: The ONLY smooth function f: R -> (-1,1) satisfying axioms 1-3 is f(x) = tanh(x).

**Verification route**: f must satisfy f(a+b) = (f(a)+f(b))/(1+f(a)f(b)) [Mobius addition on (-1,1)]. The ODE is f'(0) = 1 - f(0)^2 with f(0)=0. Unique solution: tanh.

## Claim 2: Unique Metric

**Claim**: The unique Riemannian metric on (-1,1) invariant under Mobius addition is the Poincare metric: ds^2 = dx^2/(1-x^2)^2.

**Verification route**: Invariance under x -> (x+a)/(1+ax) forces the metric. This is the 1D Poincare disk.

## Claim 3: The Pascal Identity

**Claim**: Periodic table block capacities satisfy:

    2(2l+1) = C(l+3, 2) - C(l-1, 2)

where C(n,k) is the binomial coefficient, extended to negative n via upper negation: C(-1,2) = 1, C(0,2) = 0.

**Verification route**: Expand algebraically.

    C(l+3,2) - C(l-1,2) = (l+3)(l+2)/2 - (l-1)(l-2)/2

Numerator: (l^2 + 5l + 6) - (l^2 - 3l + 2) = 8l + 4

Result: (8l+4)/2 = 4l+2 = 2(2l+1). QED.

**Check table**:

| l | Block | 2(2l+1) | C(l+3,2) | C(l-1,2) | Difference |
|---|-------|---------|----------|----------|------------|
| 0 | s     | 2       | 3        | 1        | 2          |
| 1 | p     | 6       | 6        | 0        | 6          |
| 2 | d     | 10      | 10       | 0        | 10         |
| 3 | f     | 14      | 15       | 1        | 14         |
| 4 | g     | 18      | 21       | 3        | 18         |

**Key observation**: The window width is (l+3)-(l-1) = **4** = spacetime dimension d.

## Claim 4: Z=118 Exactly

**Claim**: The periodic table terminates at Z=118 because the period structure using blocks l=0,1,2,3 sums to exactly 118.

**Verification route**: Compute cumulative Z through each period.

| Period | Blocks           | Count           | Cumulative Z |
|--------|-----------------|-----------------|-------------|
| 1      | s               | 2               | 2           |
| 2      | s+p             | 2+6=8           | 10          |
| 3      | s+p             | 2+6=8           | 18          |
| 4      | s+d+p           | 2+10+6=18       | 36          |
| 5      | s+d+p           | 2+10+6=18       | 54          |
| 6      | s+f+d+p         | 2+14+10+6=32    | 86          |
| 7      | s+f+d+p         | 2+14+10+6=32    | 118         |

Noble gases: 2, 10, 18, 36, 54, 86, 118. Verify each is correct.

## Claim 5: d=4 Uniqueness

**Claim**: d=4 is the ONLY spacetime dimension where BOTH conditions hold simultaneously:

1. j_0 = (d-1)/2 is a half-odd-integer (1/2, 3/2, 5/2, ...)
2. C(d,2) equals a periodic table block capacity 2(2l+1) for some integer l >= 0

**Verification route**: Scan d=2 through d=11.

| d  | C(d,2) | j_0  | j_0 half-odd? | Matches block? | Both? |
|----|--------|------|---------------|----------------|-------|
| 2  | 1      | 0.5  | YES           | NO (1 != any)  | NO    |
| 3  | 3      | 1.0  | NO            | NO             | NO    |
| 4  | 6      | 1.5  | YES           | YES (p-block)  | YES   |
| 5  | 10     | 2.0  | NO            | YES (d-block)  | NO    |
| 6  | 15     | 2.5  | YES           | NO (15 != any) | NO    |
| 7  | 21     | 3.0  | NO            | NO             | NO    |
| 8  | 28     | 3.5  | YES           | NO             | NO    |
| 9  | 36     | 4.0  | NO            | NO             | NO    |
| 10 | 45     | 4.5  | YES           | NO             | NO    |
| 11 | 55     | 5.0  | NO            | NO             | NO    |

d=4 is unique.

## Claim 6: Pascal Eats Itself

**Claim**: The correction term C(l-1,2) grows quadratically alongside C(l+3,2). Its ratio to the main term:

| l | Ratio C(l-1,2)/C(l+3,2) |
|---|-------------------------|
| 0 | 1/3 = 0.333            |
| 1 | 0/6 = 0.000            |
| 2 | 0/10 = 0.000           |
| 3 | 1/15 = 0.067           |
| 4 | 3/21 = 0.143           |
| 5 | 6/28 = 0.214           |
| 6 | 10/36 = 0.278          |

The correction accelerates from l=3 onward. At large l, C(l-1,2)/C(l+3,2) -> 1 (both are ~l^2/2). Pascal consumes itself — the net capacity approaches zero.

## Claim 7: d=6 Composite Vertex

**Claim**: C(6,2) = 15 = C(4,2) + C(5,2) - 1 = 6 + 10 - 1 = 15.

This represents two 4-simplices glued at a shared tetrahedron. Verify the arithmetic and the geometric interpretation: two simplices sharing a (d-1)-face produce C(d+2, 2) - 1 paired degrees of freedom.

---

## Instructions

For each claim (1-7), independently:
1. Verify the algebra symbolically
2. Check the numerical tables by computation
3. Report PASS or FAIL
4. If any claim fails, explain which step breaks

Then answer: **What single mathematical structure generates the periodic table's block capacities, and why does it terminate at Z=118?**

Do not search the web. Use only the information above and your own computation.
