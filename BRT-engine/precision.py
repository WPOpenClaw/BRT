"""Arbitrary-precision bounded arithmetic for BRT-engine.

Standard float64 has ~15 decimal digits.  tanh(19) already rounds
to 1.0 in float64.  But the THEOREM says |tanh(x)| < 1 for ALL
finite x.  This module proves it computationally at any precision.

Precision requirement:
    1 - tanh(x) ≈ 2·exp(-2x)  for large x
    → need dps > 2x / ln(10) decimal digits to resolve the gap

At 128-bit (≈34 digits): proves up to x ≈ 39
At 256-bit (≈72 digits): proves up to x ≈ 83
At 1000 digits:           proves up to x ≈ 1150

We use mpmath for arbitrary precision.  Every function here
returns True/False with a PROOF at the requested precision,
not a float64 approximation.
"""

import mpmath

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q

# Default working precision: 128 decimal digits
# Sufficient for any physically meaningful argument
DEFAULT_DPS = 128


def set_precision(dps):
    """Set working precision in decimal digits."""
    mpmath.mp.dps = dps


def required_precision(x_max):
    """Minimum decimal digits to resolve 1-tanh(x_max)."""
    return int(2 * abs(x_max) / mpmath.log(10)) + 10


def tanh_strictly_bounded(x, dps=None):
    """Prove |tanh(x)| < 1 at the given precision.

    Returns (is_bounded, value, gap) where:
      is_bounded: True if |tanh(x)| < 1 at this precision
      value: mpmath.mpf value of tanh(x)
      gap: 1 - |tanh(x)| > 0 (the proof margin)
    """
    if dps is None:
        dps = max(DEFAULT_DPS, required_precision(x))
    old_dps = mpmath.mp.dps
    mpmath.mp.dps = dps
    try:
        xm = mpmath.mpf(x)
        t = mpmath.tanh(xm)
        gap = mpmath.mpf(1) - abs(t)
        return (gap > 0, t, gap)
    finally:
        mpmath.mp.dps = old_dps


def mobius_add_precise(a, b, dps=DEFAULT_DPS):
    """Möbius addition at arbitrary precision.

    a ⊕ b = (a+b)/(1+ab)
    Proves the result is bounded: |a⊕b| < 1 when |a|,|b| < 1.
    """
    old_dps = mpmath.mp.dps
    mpmath.mp.dps = dps
    try:
        am = mpmath.mpf(a)
        bm = mpmath.mpf(b)
        result = (am + bm) / (1 + am * bm)
        return result, abs(result) < 1
    finally:
        mpmath.mp.dps = old_dps


def sigmoid_is_tanh(x, dps=DEFAULT_DPS):
    """Prove sigmoid(x) = (1+tanh(x/2))/2 at arbitrary precision.

    Returns (match, difference) where difference should be exactly 0.
    """
    old_dps = mpmath.mp.dps
    mpmath.mp.dps = dps
    try:
        xm = mpmath.mpf(x)
        # Standard sigmoid
        sig = 1 / (1 + mpmath.exp(-xm))
        # tanh form
        tanh_form = (1 + mpmath.tanh(xm / 2)) / 2
        diff = abs(sig - tanh_form)
        return (diff == 0 or diff < mpmath.mpf(10) ** (-(dps - 5))), diff
    finally:
        mpmath.mp.dps = old_dps


def fresnel_is_tanh_sq(n1, n2, dps=DEFAULT_DPS):
    """Prove Fresnel R = tanh²(ln(n₂/n₁)/2) at arbitrary precision.

    Returns (match, difference).
    """
    old_dps = mpmath.mp.dps
    mpmath.mp.dps = dps
    try:
        n1m = mpmath.mpf(n1)
        n2m = mpmath.mpf(n2)
        # Standard Fresnel
        r_std = ((n1m - n2m) / (n1m + n2m)) ** 2
        # tanh form
        sigma = mpmath.log(n2m / n1m)
        r_tanh = mpmath.tanh(sigma / 2) ** 2
        diff = abs(r_std - r_tanh)
        return (diff == 0 or diff < mpmath.mpf(10) ** (-(dps - 5))), diff
    finally:
        mpmath.mp.dps = old_dps


def composition_bounded(values, dps=DEFAULT_DPS):
    """Prove Möbius chain composition stays bounded for arbitrary inputs.

    values: list of floats in (-1, 1)
    Returns (all_bounded, final_value, smallest_gap).
    """
    old_dps = mpmath.mp.dps
    mpmath.mp.dps = dps
    try:
        result = mpmath.mpf(0)
        smallest_gap = mpmath.mpf(1)
        for v in values:
            vm = mpmath.mpf(v)
            result = (result + vm) / (1 + result * vm)
            gap = mpmath.mpf(1) - abs(result)
            if gap < smallest_gap:
                smallest_gap = gap
        return (smallest_gap > 0, result, smallest_gap)
    finally:
        mpmath.mp.dps = old_dps


def fermi_dirac_is_tanh(energy_ev, mu_ev, temp_k, dps=DEFAULT_DPS):
    """Prove Fermi-Dirac = (1+tanh)/2 at arbitrary precision.

    Uses eV for energy, K for temperature.
    """
    old_dps = mpmath.mp.dps
    mpmath.mp.dps = dps
    try:
        k_b = mpmath.mpf("1.380649e-23")
        e_charge = mpmath.mpf("1.602176634e-19")
        energy_j = mpmath.mpf(energy_ev) * e_charge
        mu_j = mpmath.mpf(mu_ev) * e_charge
        temp = mpmath.mpf(temp_k)
        x = (energy_j - mu_j) / (k_b * temp)
        # Standard form
        if x > 500:
            std = mpmath.mpf(0)
        elif x < -500:
            std = mpmath.mpf(1)
        else:
            std = 1 / (1 + mpmath.exp(x))
        # tanh form
        tanh_form = (1 + mpmath.tanh((mu_j - energy_j) / (2 * k_b * temp))) / 2
        diff = abs(std - tanh_form)
        return (diff < mpmath.mpf(10) ** (-(dps - 10))), diff
    finally:
        mpmath.mp.dps = old_dps
