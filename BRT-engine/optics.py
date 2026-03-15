"""Optics through bounded response geometry.

VERIFIABLE FACTS (standard optics):
  1. Fresnel reflectance at normal incidence: R = ((n₁-n₂)/(n₁+n₂))²  — bounded
  2. Beer-Lambert law: I = I₀·exp(-αL) = I₀·(1-tanh²(αL/2))·...     — bounded
  3. Malus' law: I = I₀·cos²θ = I₀·(1+cos2θ)/2                      — bounded
  4. Snell's law: n₁sinθ₁ = n₂sinθ₂                                  — bounded angles
  5. Brewster's angle: tan θ_B = n₂/n₁                               — single value
  6. Total internal reflection: sinθ_c = n₂/n₁ (θ_c exists only if n₁>n₂)
  7. Optical path length bounded in cavities → resonance modes
  8. Polarization states on Poincaré sphere ≡ Bloch sphere (S²⊂R³)

BRT IDENTIFICATION:
  Fresnel reflectance IS Möbius composition: R = ((n₁-n₂)/(n₁+n₂))² = tanh²
  Polarization on the Poincaré sphere IS the SAME S² as the qubit Bloch sphere.
  Cavity resonances ARE Singer cycle harmonics.
  Beer-Lambert absorption IS tanh saturation.
"""

import math

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q

# ═══════════════════════════════════════════════════════════════
# §1  FRESNEL REFLECTANCE = TANH²
# ═══════════════════════════════════════════════════════════════
# At normal incidence:
#   R = ((n₁-n₂)/(n₁+n₂))²
#
# Define σ = ln(n₂/n₁). Then n₂/n₁ = e^σ, and:
#   (n₁-n₂)/(n₁+n₂) = (1-e^σ)/(1+e^σ) = -tanh(σ/2)
#   R = tanh²(σ/2)
#
# This is exact. Not an approximation.


def fresnel_normal(n1, n2):
    """Fresnel reflectance at normal incidence.

    R = ((n₁-n₂)/(n₁+n₂))²
    """
    r = (n1 - n2) / (n1 + n2)
    return r * r


def fresnel_as_tanh(n1, n2):
    """Fresnel reflectance via tanh identity.

    R = tanh²(ln(n₂/n₁)/2)
    """
    if n1 <= 0 or n2 <= 0:
        return 0.0
    sigma = math.log(n2 / n1)
    return math.tanh(sigma / 2) ** 2


def verify_fresnel_tanh(n1, n2):
    """Verify R_standard = R_tanh to machine precision."""
    return abs(fresnel_normal(n1, n2) - fresnel_as_tanh(n1, n2)) < 1e-14


# ═══════════════════════════════════════════════════════════════
# §2  BEER-LAMBERT ABSORPTION
# ═══════════════════════════════════════════════════════════════
# Transmitted intensity: I/I₀ = exp(-αL)
# Absorption fraction: A = 1 - exp(-αL) → bounded in [0, 1)
# This IS tanh saturation of absorption.


def beer_lambert(alpha, length):
    """Transmitted fraction I/I₀ = exp(-αL)."""
    return math.exp(-alpha * length)


def absorption_fraction(alpha, length):
    """Absorbed fraction A = 1 - exp(-αL). Bounded in [0, 1)."""
    return 1.0 - math.exp(-alpha * length)


# ═══════════════════════════════════════════════════════════════
# §3  SNELL'S LAW AND CRITICAL ANGLES
# ═══════════════════════════════════════════════════════════════


def snell_refraction(theta_i, n1, n2):
    """Refracted angle from Snell's law.

    Returns angle in radians, or None for total internal reflection.
    """
    sin_t = n1 * math.sin(theta_i) / n2
    if abs(sin_t) > 1.0:
        return None  # total internal reflection
    return math.asin(sin_t)


def critical_angle(n1, n2):
    """Critical angle for total internal reflection.

    θ_c = arcsin(n₂/n₁). Only exists if n₁ > n₂.
    """
    if n1 <= n2:
        return None  # no TIR
    return math.asin(n2 / n1)


def brewster_angle(n1, n2):
    """Brewster's angle: tan θ_B = n₂/n₁."""
    return math.atan(n2 / n1)


# ═══════════════════════════════════════════════════════════════
# §4  POINCARÉ SPHERE = BLOCH SPHERE
# ═══════════════════════════════════════════════════════════════
# Polarization states of light map to the Poincaré sphere:
#   S₁ = cos2χ·cos2ψ   (horizontal/vertical)
#   S₂ = cos2χ·sin2ψ   (diagonal)
#   S₃ = sin2χ          (circular)
# This IS the Bloch sphere S² ⊂ R³ = R^(d-1).

POINCARE_DIM = D - 1  # 3 = same as Bloch sphere


def stokes_parameters(chi, psi):
    """Stokes parameters on Poincaré sphere.

    chi: ellipticity angle (-π/4 to π/4)
    psi: orientation angle (0 to π)
    Returns (S₁, S₂, S₃) normalised.
    """
    return (
        math.cos(2 * chi) * math.cos(2 * psi),
        math.cos(2 * chi) * math.sin(2 * psi),
        math.sin(2 * chi),
    )


# ═══════════════════════════════════════════════════════════════
# §5  FABRY-PÉROT CAVITY = RESONANCE
# ═══════════════════════════════════════════════════════════════
# Standing wave condition: L = n·λ/2
# Free spectral range: Δν = c/(2L)
# Finesse: F = π√R/(1-R) — bounded by reflectance


def fabry_perot_modes(length, wavelength):
    """Number of half-wavelengths fitting in cavity.

    m = 2L/λ (integer for resonance).
    """
    return 2 * length / wavelength


def finesse(reflectance):
    """Cavity finesse F = π√R/(1-R).

    Bounded: F → ∞ only as R → 1.
    This is the 1/(1-R) pole = 1/sech² in BRT terms.
    """
    if reflectance >= 1.0:
        return float('inf')
    if reflectance <= 0.0:
        return 0.0
    return math.pi * math.sqrt(reflectance) / (1.0 - reflectance)


# ═══════════════════════════════════════════════════════════════
# §6  GAUSSIAN BEAM = SECH² ENVELOPE
# ═══════════════════════════════════════════════════════════════
# Gaussian beam intensity: I(r) = I₀ · exp(-2r²/w²)
# Soliton pulse shape: I(t) = I₀ · sech²(t/τ)
# The optical soliton IS the sech² pulse — same function as
# Schottky heat capacity, boundary layer shear, and derivative of tanh.


def gaussian_intensity(r, w0):
    """Gaussian beam intensity at distance r from axis.

    I/I₀ = exp(-2r²/w₀²)
    """
    return math.exp(-2 * r ** 2 / w0 ** 2)


def soliton_intensity(t, tau):
    """Optical soliton intensity profile.

    I/I₀ = sech²(t/τ)
    """
    s = 1.0 / math.cosh(t / tau)
    return s * s


# ═══════════════════════════════════════════════════════════════
# §7  UNIFICATION MAP
# ═══════════════════════════════════════════════════════════════

OPTICS_UNIFICATION = [
    {"optics": "Fresnel reflectance",
     "brt": "R = tanh²(ln(n₂/n₁)/2)",
     "math": "exact — same as Möbius composition"},
    {"optics": "Beer-Lambert absorption",
     "brt": "A = 1 - exp(-αL) → bounded [0,1)",
     "math": "tanh saturation of absorption"},
    {"optics": "Poincaré sphere",
     "brt": "S² ⊂ R³ = R^(d-1)",
     "math": "identical to Bloch sphere"},
    {"optics": "optical soliton",
     "brt": "I = sech²(t/τ)",
     "math": "same function as remaining capacity"},
    {"optics": "Fabry-Pérot resonance",
     "brt": "standing waves = geometric modes",
     "math": "cavity = bounded oscillation"},
    {"optics": "Brewster angle",
     "brt": "tan θ_B = n₂/n₁",
     "math": "single zero of reflection = ΔS sign flip"},
]
