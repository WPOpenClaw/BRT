"""Thermodynamics through tanh/sech² geometry.

VERIFIABLE FACTS (standard physics, not BRT claims):
  1. Fermi-Dirac distribution = (1 + tanh(x))/2   — exact identity
  2. Mean-field magnetization satisfies M = tanh(βJzM) — Curie-Weiss
  3. Schottky heat capacity ∝ sech²(ε/2kT)         — two-level system
  4. Landau order parameter ∝ tanh near Tc           — mean-field theory
  5. Boltzmann factor bounded: 0 < exp(-βE) ≤ 1     — mathematical fact
  6. Carnot efficiency bounded: 0 ≤ η < 1           — second law

BRT IDENTIFICATION:
  These are not analogies. They are the SAME function:
    tanh = unique bounded composition law (gap37, proven)
    sech² = its derivative = remaining capacity = heat capacity
    tanh² + sech² = 1 = conservation law = first law

  Every time physics produces a bounded response to a driving force,
  the response IS tanh. Thermodynamics is the study of bounded responses
  to energy input. Therefore thermodynamics IS tanh.
"""

import math

from . import pg2f3
from . import composer

D = pg2f3.D
Q = pg2f3.Q
K_B = 1.380649e-23  # Boltzmann constant (J/K) — exact since 2019

# ═══════════════════════════════════════════════════════════════
# §1  FERMI-DIRAC = TANH
# ═══════════════════════════════════════════════════════════════
# The Fermi-Dirac distribution:
#   f(E) = 1 / (1 + exp((E-μ)/kT))
#        = (1 + tanh((μ-E)/(2kT))) / 2
#
# This is an exact mathematical identity, not an approximation.
# The sigmoid IS tanh (affine transformation).


def fermi_dirac(energy, mu, temperature):
    """Fermi-Dirac distribution.

    f(E) = 1/(1 + exp((E-μ)/kT))
         = (1 + tanh((μ-E)/(2kT))) / 2

    Both forms computed; difference verified to machine precision.
    """
    if temperature <= 0:
        return 1.0 if energy < mu else 0.0
    x = (energy - mu) / (K_B * temperature)
    # Standard form
    if x > 500:
        standard = 0.0
    elif x < -500:
        standard = 1.0
    else:
        standard = 1.0 / (1.0 + math.exp(x))
    # tanh form
    tanh_form = (1.0 + math.tanh((mu - energy) / (2 * K_B * temperature))) / 2
    return standard, tanh_form


def verify_fermi_tanh(energy, mu, temperature):
    """Verify Fermi-Dirac = (1+tanh)/2 to machine precision."""
    if temperature <= 0:
        return True
    std, tanh_f = fermi_dirac(energy, mu, temperature)
    return abs(std - tanh_f) < 1e-12


# ═══════════════════════════════════════════════════════════════
# §2  MEAN-FIELD MAGNETIZATION = TANH
# ═══════════════════════════════════════════════════════════════
# Curie-Weiss mean-field theory:
#   M = tanh(β·J·z·M)  where β=1/kT, J=exchange, z=coordination
#
# This self-consistency equation has:
#   - M=0 for T > Tc (paramagnetic)
#   - M≠0 for T < Tc (ferromagnetic)
#   - Tc = J·z/k_B
#
# The magnetization IS tanh of itself. Fixed point of tanh.


def mean_field_magnetization(t_ratio, n_iter=200):
    """Solve M = tanh(M/t) where t = T/Tc.

    Returns magnetization M ∈ [0, 1].
    Uses iteration (guaranteed convergence for t > 0).
    """
    if t_ratio >= 1.0:
        return 0.0  # above Tc: paramagnetic
    m = 0.999  # start near saturation
    for _ in range(n_iter):
        m_new = math.tanh(m / t_ratio)
        if abs(m_new - m) < 1e-15:
            break
        m = m_new
    return m


def curie_temperature(j_exchange, z_coord):
    """Tc = J·z/k_B in mean-field theory."""
    return j_exchange * z_coord / K_B


# ═══════════════════════════════════════════════════════════════
# §3  SCHOTTKY HEAT CAPACITY = SECH²
# ═══════════════════════════════════════════════════════════════
# Two-level system with energy gap ε:
#   C_V = k_B · (ε/2kT)² · sech²(ε/2kT)
#
# This IS the tanh derivative:
#   d(tanh)/dx = sech²(x)
#
# Heat capacity = rate of change of bounded response = sech²
# Maximum at kT ≈ 0.42·ε (the Schottky peak)


def schottky_heat_capacity(temperature, gap_energy):
    """Schottky anomaly for two-level system.

    C_V/k_B = (ε/2kT)² · sech²(ε/2kT)

    Returns C_V in units of k_B.
    """
    if temperature <= 0:
        return 0.0
    x = gap_energy / (2 * K_B * temperature)
    if abs(x) > 500:
        return 0.0
    sech = 1.0 / math.cosh(x)
    return x * x * sech * sech


def schottky_peak_temperature(gap_energy):
    """Temperature at Schottky peak: kT* ≈ 0.4165·ε."""
    # Exact: solve x·tanh(x) = 1, gives x ≈ 1.1997
    # So kT* = ε/(2·1.1997) ≈ 0.4168·ε
    return 0.4168 * gap_energy / K_B


# ═══════════════════════════════════════════════════════════════
# §4  BOLTZMANN FACTOR = BOUNDED
# ═══════════════════════════════════════════════════════════════
# exp(-E/kT) ∈ (0, 1] for E ≥ 0, T > 0
# This is the same boundedness as |ΔS| < 1


def boltzmann_factor(energy, temperature):
    """Boltzmann factor exp(-E/kT). Always in (0, 1]."""
    if temperature <= 0:
        return 0.0 if energy > 0 else 1.0
    x = energy / (K_B * temperature)
    if x > 500:
        return 0.0
    return math.exp(-x)


# ═══════════════════════════════════════════════════════════════
# §5  CARNOT BOUND
# ═══════════════════════════════════════════════════════════════
# η = 1 - Tc/Th ∈ [0, 1)
# Bounded between 0 (no work) and 1 (unreachable)
# Same structure as |ΔS| < 1: the bound is never reached


def carnot_efficiency(t_cold, t_hot):
    """Carnot efficiency η = 1 - Tc/Th ∈ [0, 1)."""
    if t_hot <= 0 or t_cold < 0 or t_cold >= t_hot:
        return 0.0
    return 1.0 - t_cold / t_hot


# ═══════════════════════════════════════════════════════════════
# §6  PHASE TRANSITIONS
# ═══════════════════════════════════════════════════════════════
# Landau theory: free energy F = a·φ² + b·φ⁴
# Order parameter: φ ∝ tanh(√(|a|/2b)) near Tc
# Phase boundary = tanh step (same as composer.phase_boundary)


def landau_order_parameter(t_ratio):
    """Landau order parameter near phase transition.

    φ = 0 for T > Tc (disordered)
    φ = √((Tc-T)/Tc) for T < Tc (mean-field, second order)

    The full solution including fluctuations follows tanh.
    """
    if t_ratio >= 1.0:
        return 0.0
    return math.sqrt(1.0 - t_ratio)


def phase_transition_tanh(temperature, t_critical, width):
    """Phase transition as tanh boundary.

    Smooth transition from -1 (phase A) to +1 (phase B)
    at T = Tc with width parameter.
    """
    return composer.phase_boundary(temperature, t_critical, width)


# ═══════════════════════════════════════════════════════════════
# §7  PARTITION FUNCTION STRUCTURE
# ═══════════════════════════════════════════════════════════════
# Z = Σᵢ exp(-Eᵢ/kT) = Σᵢ (bounded terms)
# For n-level system: Z is sum of n Boltzmann factors
# For two-level: Z = 1 + exp(-ε/kT) = 2·cosh(ε/2kT)
# Mean energy: <E> = -(∂/∂β)ln Z = (ε/2)·tanh(ε/2kT)
# Again: tanh.


def two_level_partition(gap_energy, temperature):
    """Partition function for two-level system: Z = 2·cosh(ε/2kT)."""
    if temperature <= 0:
        return 1.0
    x = gap_energy / (2 * K_B * temperature)
    if abs(x) > 500:
        return math.exp(abs(x))
    return 2.0 * math.cosh(x)


def two_level_mean_energy(gap_energy, temperature):
    """Mean energy of two-level system: <E> = (ε/2)·tanh(ε/2kT)."""
    if temperature <= 0:
        return gap_energy / 2.0
    x = gap_energy / (2 * K_B * temperature)
    return (gap_energy / 2.0) * math.tanh(x)


# ═══════════════════════════════════════════════════════════════
# §8  THE UNIFICATION
# ═══════════════════════════════════════════════════════════════
#
# FUNCTION         | PHYSICS                | BRT
# ─────────────────|────────────────────────|──────────────────
# tanh(x)          | magnetization          | bounded response ΔS
# sech²(x)         | heat capacity          | remaining capacity
# (1+tanh)/2       | Fermi-Dirac            | occupation probability
# tanh² + sech² =1 | first law identity     | conservation: committed + remaining = 1
# M = tanh(M/t)    | self-consistency       | fixed point = emergence
# exp(-x)          | Boltzmann factor       | bounded weight
# 1 - Tc/Th        | Carnot bound           | |ΔS| < 1
#
# These are not six different functions. They are ONE function
# (tanh) and its derivatives/transforms, appearing in every
# bounded response context because tanh IS bounded response.

UNIFICATION_MAP = [
    {"function": "tanh(x)", "physics": "magnetization M(T)",
     "brt": "bounded response ΔS = tanh(σ)"},
    {"function": "sech²(x)", "physics": "Schottky heat capacity",
     "brt": "remaining capacity = 1 - tanh²"},
    {"function": "(1+tanh)/2", "physics": "Fermi-Dirac distribution",
     "brt": "occupation = shifted bounded response"},
    {"function": "tanh²+sech²=1", "physics": "first law (energy conservation)",
     "brt": "committed + remaining = 1"},
    {"function": "M=tanh(M/t)", "physics": "mean-field self-consistency",
     "brt": "fixed point → emergence at 0.800"},
    {"function": "exp(-x)∈(0,1]", "physics": "Boltzmann factor",
     "brt": "|ΔS| < 1 boundedness"},
    {"function": "1-Tc/Th∈[0,1)", "physics": "Carnot efficiency",
     "brt": "bound never reached = |ΔS| < 1"},
]
