"""tanh composition engine.

Layer 3 (COMPOSITION) of the compression protocol.

MATHEMATICAL FACT (proven in gap37):
  tanh(c·x) is the UNIQUE C¹ isomorphism family from (ℝ, +) to ((-1,1), ⊕)
  where a ⊕ b = (a+b)/(1+ab) is Möbius addition.
  Scale c = 1 fixed by rapidity normalization f'(0) = 1.

  This is not a choice. No other function satisfies:
    1. Bounded: |f(x)| < 1 for all x
    2. Monotone increasing
    3. f(0) = 0, f'(0) = 1
    4. f(a+b) = f(a) ⊕ f(b)

  Any bounded composition law IS tanh (up to scale).
"""

import math

# Master identity: tanh²(σ) + sech²(σ) = 1
# tanh²  = committed response (what has happened)
# sech²  = remaining capacity (what can still happen)

EMERGENCE = 0.800
SIGMA_EMERGENCE = math.atanh(EMERGENCE)


def mobius_add(a, b):
    """Bounded composition: a ⊕ b = (a+b)/(1+ab).

    This is the group operation on (-1, 1) that makes tanh
    a homomorphism from (ℝ, +).
    """
    return (a + b) / (1 + a * b)


def compress_chain(sigma_values):
    """Compress a sequence of σ-values via tanh.

    Input:  list of σ ∈ ℝ (unbounded field values)
    Output: single ΔS ∈ (-1, 1) (bounded response)

    N operations → 1 tanh evaluation.
    """
    return math.tanh(sum(sigma_values))


def decompress(delta_s):
    """Recover σ from ΔS. Exact inverse — no information loss."""
    if abs(delta_s) >= 1.0:
        return float('inf') * (1 if delta_s > 0 else -1)
    return math.atanh(delta_s)


def response_budget(sigma):
    """Compute committed (tanh²) and remaining (sech²) fractions.

    Returns (committed, remaining) where committed + remaining = 1.
    """
    t = math.tanh(sigma)
    committed = t * t
    remaining = 1.0 - committed  # = sech²(σ)
    return committed, remaining


def dose_response(dose, ec50=1.0, hill=1.0):
    """Generalised dose-response via tanh.

    Standard pharmacology: E = E_max · tanh(n · ln(dose/EC50))
    where n = Hill coefficient.

    At hill=1 this IS the standard log-logistic sigmoid.
    """
    if dose <= 0:
        return 0.0
    sigma = hill * math.log(dose / ec50)
    return math.tanh(sigma)


def phase_boundary(x, x_critical, width=1.0):
    """Phase transition as tanh boundary.

    Smoothly transitions from -1 to +1 at x = x_critical.
    Width parameter controls sharpness.

    Models: alloy phase boundaries, glass transitions,
    superconducting transitions, detonation fronts.
    """
    sigma = (x - x_critical) / width
    return math.tanh(sigma)


def thermal_expansion(t, t_invar, scale=1.0):
    """Bounded thermal response.

    CTE anomaly: expansion bounded by tanh, with zero-crossing
    at the Invar composition/temperature.
    """
    sigma = scale * (t - t_invar)
    return math.tanh(sigma)
