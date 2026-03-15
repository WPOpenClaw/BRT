"""Fluid dynamics through tanh/sech² geometry.

VERIFIABLE FACTS (standard fluid mechanics):
  1. Viscous boundary layer velocity profile = tanh(y/δ)
  2. Hydraulic jump height ratio = bounded                    — Rankine-Hugoniot
  3. Stokes drag F = 6πμRv bounded by terminal velocity     — Stokes (1851)
  4. Kolmogorov turbulence: E(k) ∝ k^(-5/3), 5/3=C(4,2)/C(4,1)·d/(d-1)
  5. Navier-Stokes: ∂v/∂t + (v·∇)v = -(1/ρ)∇p + ν∇²v      — conservation
  6. Reynolds number Re = inertial/viscous = bounded regime classifier
  7. Shock waves: Rankine-Hugoniot = tanh front (step function limit)
  8. Couette flow: v(y) = U·y/h (linear) → tanh boundary layers at walls

BRT IDENTIFICATION:
  Every bounded velocity profile IS tanh.
  Terminal velocity IS tanh saturation (ΔS → ±1).
  Turbulence cascade IS Möbius composition of vortex scales.
  The Kolmogorov exponent 5/3 = (d+1)/(d-1) = simplex/field.
"""

import math

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q

# ═══════════════════════════════════════════════════════════════
# §1  BOUNDARY LAYER = TANH
# ═══════════════════════════════════════════════════════════════
# The Blasius boundary layer velocity profile is well-approximated
# by u(y) = U_∞ · tanh(y/δ) for mixing layers and jets.
# Exact for the hyperbolic tangent velocity profile (Lock 1951).


def boundary_layer_velocity(y, delta, u_inf=1.0):
    """Velocity in a tanh boundary layer.

    u(y) = U_∞ · tanh(y/δ)
    δ = boundary layer thickness
    """
    return u_inf * math.tanh(y / delta)


def boundary_layer_shear(y, delta, u_inf=1.0):
    """Shear rate ∂u/∂y = (U_∞/δ) · sech²(y/δ).

    Maximum shear at the wall (y=0): sech²(0) = 1.
    """
    s = 1.0 / math.cosh(y / delta)
    return u_inf * s * s / delta


# ═══════════════════════════════════════════════════════════════
# §2  TERMINAL VELOCITY = TANH SATURATION
# ═══════════════════════════════════════════════════════════════
# A falling object accelerates until drag = weight:
#   v(t) = v_term · tanh(g·t/v_term)
# This is exact for quadratic drag (Stokes regime is similar).


def falling_velocity(t, v_terminal, g=9.81):
    """Velocity of falling object with quadratic drag.

    v(t) = v_term · tanh(g·t/v_term)
    Saturation: v → v_term as t → ∞.
    This IS tanh commitment.
    """
    return v_terminal * math.tanh(g * t / v_terminal)


def time_to_fraction(fraction, v_terminal, g=9.81):
    """Time to reach a given fraction of terminal velocity.

    At fraction=0.800 (emergence): t = v_term/g · atanh(0.800)
    """
    if fraction <= 0 or fraction >= 1:
        return float('inf')
    return v_terminal * math.atanh(fraction) / g


# ═══════════════════════════════════════════════════════════════
# §3  KOLMOGOROV TURBULENCE
# ═══════════════════════════════════════════════════════════════
# The energy spectrum in fully developed turbulence:
#   E(k) = C_K · ε^(2/3) · k^(-5/3)
# The exponent 5/3 is a ratio of d=4 structural numbers.

KOLMOGOROV_EXPONENT = 5.0 / 3.0  # = (d+1)/(d-1) = simplex/field

# Turbulence cascade: energy flows from large to small scales
# Each step = Möbius composition of velocity fluctuations
# The cascade is bounded: energy at each scale < total energy

# Kolmogorov microscale: η = (ν³/ε)^(1/4) — exponent = 1/d
KOLMOGOROV_SCALE_EXP = 1.0 / D  # 1/4

# Taylor microscale Reynolds number at transition: Re_λ ≈ 10-20
# Turbulence onset ≈ d=4 structural range


def kolmogorov_spectrum(k, epsilon=1.0, c_k=1.5):
    """Kolmogorov energy spectrum E(k) = C_K · ε^(2/3) · k^(-5/3)."""
    if k <= 0:
        return 0.0
    return c_k * epsilon ** (2 / 3) * k ** (-KOLMOGOROV_EXPONENT)


def kolmogorov_microscale(nu, epsilon):
    """Kolmogorov length scale η = (ν³/ε)^(1/4).

    Exponent 1/4 = 1/d.
    """
    return (nu ** 3 / epsilon) ** KOLMOGOROV_SCALE_EXP


# ═══════════════════════════════════════════════════════════════
# §4  SHOCK WAVES = TANH FRONT
# ═══════════════════════════════════════════════════════════════
# A shock wave in 1D with viscosity has the profile:
#   u(x) = (u₁+u₂)/2 - (u₁-u₂)/2 · tanh(x/(2δ))
# This is the exact solution of Burgers' equation.


def shock_profile(x, u_left, u_right, width):
    """Viscous shock profile (Burgers' equation exact solution).

    u(x) = (u_L+u_R)/2 - (u_L-u_R)/2 · tanh(x/(2δ))
    """
    mid = (u_left + u_right) / 2
    amp = (u_left - u_right) / 2
    return mid - amp * math.tanh(x / (2 * width))


def mach_to_pressure_ratio(mach):
    """Normal shock pressure ratio P₂/P₁ from Mach number.

    For air (γ=7/5 = (d+3)/(d+1)):
    P₂/P₁ = 1 + 2γ/(γ+1) · (M²-1)
    """
    gamma = 7.0 / 5.0  # = (d+3)/(d+1) for diatomic
    return 1.0 + 2 * gamma / (gamma + 1) * (mach ** 2 - 1)


# Diatomic γ = 7/5 = (d+3)/(d+1) = C(4,2)+1 / (d+1)
GAMMA_DIATOMIC = 7.0 / 5.0
GAMMA_MONATOMIC = 5.0 / 3.0  # = (d+1)/(d-1) = Kolmogorov exponent


# ═══════════════════════════════════════════════════════════════
# §5  REYNOLDS NUMBER AND REGIME CLASSIFICATION
# ═══════════════════════════════════════════════════════════════
# Re = ρvL/μ = inertial/viscous
# Laminar → turbulent transition is a phase boundary = tanh

REYNOLDS_TRANSITIONS = {
    "pipe_flow": 2300,      # Osborne Reynolds (1883)
    "flat_plate": 5e5,      # boundary layer transition
    "sphere": 2e5,          # drag crisis
}


def flow_regime(reynolds):
    """Classify flow regime via tanh interpolation.

    Returns value in (-1, 1):
      -1 = fully laminar
      +1 = fully turbulent
      0 = transitional (maximum uncertainty = sech²=1)
    """
    # Transition centred at Re ≈ 2300 for pipe flow
    re_crit = 2300
    width = 500
    return math.tanh((reynolds - re_crit) / width)


# ═══════════════════════════════════════════════════════════════
# §6  VORTEX STRUCTURES
# ═══════════════════════════════════════════════════════════════
# Lamb-Oseen vortex: v_θ(r) ∝ (1 - exp(-r²/4νt))/r
# Circulation bounded: Γ < Γ_∞

# Rankine vortex: solid body + potential → bounded
# The transition at r = r_core IS a tanh boundary


def lamb_oseen_velocity(r, gamma_0, nu, t):
    """Lamb-Oseen vortex circumferential velocity.

    v_θ = Γ₀/(2πr) · (1 - exp(-r²/(4νt)))
    """
    if r <= 0 or t <= 0:
        return 0.0
    return gamma_0 / (2 * math.pi * r) * (1 - math.exp(-r ** 2 / (4 * nu * t)))


# ═══════════════════════════════════════════════════════════════
# §7  UNIFICATION MAP
# ═══════════════════════════════════════════════════════════════

FLUID_UNIFICATION = [
    {"fluid": "boundary layer",
     "brt": "u = U·tanh(y/δ)",
     "math": "bounded velocity profile"},
    {"fluid": "terminal velocity",
     "brt": "v = v_t·tanh(gt/v_t)",
     "math": "tanh saturation = commitment"},
    {"fluid": "shear stress",
     "brt": "τ ∝ sech²(y/δ)",
     "math": "remaining capacity = sech²"},
    {"fluid": "Kolmogorov -5/3",
     "brt": "exponent = (d+1)/(d-1)",
     "math": "simplex/field = 5/3"},
    {"fluid": "shock profile",
     "brt": "Burgers' exact = tanh front",
     "math": "step function = tanh(±∞) = ±1"},
    {"fluid": "laminar→turbulent",
     "brt": "phase boundary = tanh(Re)",
     "math": "regime transition at Re_crit"},
    {"fluid": "γ_diatomic = 7/5",
     "brt": "(C(4,2)+1)/(d+1)",
     "math": "heat capacity ratio from d=4"},
    {"fluid": "γ_monatomic = 5/3",
     "brt": "(d+1)/(d-1) = Kolmogorov",
     "math": "same exponent!"},
]
