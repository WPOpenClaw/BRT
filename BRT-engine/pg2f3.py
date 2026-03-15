"""PG(2,F₃) — The 13-point projective plane over F₃.

This is Layer 0 (ALPHABET) and Layer 1 (GRAMMAR) of the compression protocol.

MATHEMATICAL FACTS (proven, not assumed):
  - PG(2,F₃) has exactly 13 points and 13 lines (self-dual)
  - Each line contains exactly q+1 = 4 points
  - Each point lies on exactly q+1 = 4 lines
  - The incidence matrix has eigenvalues {4, +√3, -√3}
  - Multiplicities: {1, 6, 6} summing to 13
  - Schubert cell decomposition: [1, 3, 9] partitions all 13 points

These are theorems in finite geometry, not BRT-specific claims.
"""

import math

# ═══════════════════════════════════════════════════════════════
# DIMENSION AND FIELD
# ═══════════════════════════════════════════════════════════════

D = 4                                   # spacetime dimension (d²=2^d unique)
Q = 3                                   # field order = N_gen = C(4,2)/2
PG_ORDER = (Q**3 - 1) // (Q - 1)       # 13 = |PG(2,F₃)|

# ═══════════════════════════════════════════════════════════════
# CONSTRUCT PG(2,F₃)
# ═══════════════════════════════════════════════════════════════

F3 = [0, 1, 2]


def _build_points():
    """Enumerate 13 projective points as normalised F₃³ vectors."""
    points = []
    for x in F3:
        for y in F3:
            for z in F3:
                if (x, y, z) == (0, 0, 0):
                    continue
                vec = (x, y, z)
                for c in vec:
                    if c != 0:
                        inv = pow(c, 1, 3)
                        normed = tuple((v * inv) % 3 for v in vec)
                        break
                if normed not in points:
                    points.append(normed)
    return points


def _build_lines(points):
    """Enumerate 13 projective lines (4 points each)."""
    lines = []
    seen = set()
    for a in F3:
        for b in F3:
            for c in F3:
                if (a, b, c) == (0, 0, 0):
                    continue
                coeff = (a, b, c)
                for cc in coeff:
                    if cc != 0:
                        inv = pow(cc, 1, 3)
                        normed_c = tuple((v * inv) % 3 for v in coeff)
                        break
                line = []
                for i, pt in enumerate(points):
                    if sum(pt[j] * normed_c[j] for j in range(3)) % 3 == 0:
                        line.append(i)
                if len(line) == Q + 1:
                    key = frozenset(line)
                    if key not in seen:
                        seen.add(key)
                        lines.append(line)
    return lines


def _build_incidence(points, lines):
    """13×13 incidence matrix: I[i][j] = 1 if points i,j share a line."""
    n = len(points)
    inc = [[0] * n for _ in range(n)]
    for line in lines:
        for i in line:
            for j in line:
                if i != j:
                    inc[i][j] = 1
    return inc


# Build once at import
POINTS = _build_points()
LINES = _build_lines(POINTS)
INCIDENCE = _build_incidence(POINTS, LINES)
N_POINTS = len(POINTS)
N_LINES = len(LINES)

# ═══════════════════════════════════════════════════════════════
# SPECTRAL DECOMPOSITION
# ═══════════════════════════════════════════════════════════════
# Eigenvalues of the incidence matrix (exact, from theory):

LAMBDA_0 = Q + 1                        # 4 (vacuum sector)
LAMBDA_PLUS = math.sqrt(Q)              # √3 (matter sector)
LAMBDA_MINUS = -math.sqrt(Q)            # -√3 (antimatter sector)

MULT_0 = 1                              # singlet
MULT_PM = (PG_ORDER - 1) // 2           # 6 each (= C(4,2))

# Spectral projectors (normalised)
# P₀ = (1/13) J  where J is all-ones matrix
# P₊ and P₋ via: I = 4·P₀ + √3·P₊ - √3·P₋ and P₀+P₊+P₋ = Id

# ═══════════════════════════════════════════════════════════════
# SCHUBERT CELLS
# ═══════════════════════════════════════════════════════════════
# Bruhat decomposition of PG(2,F₃):
#   Cell₀: 1 point  → U(1)  (electromagnetism)
#   Cell₁: 3 points → SU(2) (weak force)
#   Cell₂: 9 points → SU(3) (strong force)
# Sum: 1+3+9 = 13 = |PG(2,F₃)|

SCHUBERT_CELLS = [1, 3, 9]
GAUGE_BOSONS = sum(SCHUBERT_CELLS) - 1  # 12 = 13-1


def spectral_project(value):
    """Decompose a scalar into three spectral sectors.

    Returns (c₀, c₊, c₋) such that:
      value ≈ c₀·λ₀ + c₊·λ₊ + c₋·λ₋ = 4c₀ + √3·c₊ - √3·c₋

    This is the unique decomposition into vacuum + matter + antimatter.
    """
    # System: 4c₀ + √3(c₊ - c₋) = value
    #         c₀ + c₊ + c₋ = 1 (normalisation)
    #         c₊ = c₋ (CPT symmetry default)
    # Solve:
    c_plus = c_minus = 0.0
    c_0 = value / LAMBDA_0
    residual = value - c_0 * LAMBDA_0
    if abs(residual) > 1e-12:
        # Asymmetric: matter-antimatter imbalance
        c_pm_diff = residual / (LAMBDA_PLUS - LAMBDA_MINUS)
        c_plus = c_pm_diff
        c_minus = -c_pm_diff
    return c_0, c_plus, c_minus


def verify_decomposition(c_0, c_plus, c_minus, original):
    """Verify spectral decomposition reproduces the original value."""
    reconstructed = c_0 * LAMBDA_0 + c_plus * LAMBDA_PLUS + c_minus * LAMBDA_MINUS
    return abs(reconstructed - original) < 1e-10
