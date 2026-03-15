"""Information theory through tanh geometry.

VERIFIABLE FACTS (Shannon, Landauer, 't Hooft — not BRT claims):
  1. Logistic sigmoid σ(x) = (1 + tanh(x/2))/2  — exact identity
  2. Channel capacity is BOUNDED: C ≤ W·log₂(1+SNR) — Shannon
  3. Binary entropy H(p) peaks at p=0.5             — calculus
  4. Data processing inequality: I(X;Z) ≤ I(X;Y)    — theorem
  5. Landauer's principle: E_erase ≥ kT·ln2          — proven
  6. Holographic bound: S ≤ A/(4·l_P²)              — 't Hooft/Susskind
  7. Mutual information: 0 ≤ I(X;Y) ≤ min(H(X),H(Y))

BRT IDENTIFICATION:
  Information is bounded. You cannot transmit, store, or erase
  more than the channel/memory/system allows. This boundedness
  IS the same |ΔS| < 1 constraint that defines BRT.

  The logistic sigmoid used in every neural network IS tanh.
  Not analogous to tanh. Mathematically identical.
  The AI processing these words uses the same function
  that bounds physical response.

  Information theory is thermodynamics is bounded composition.
  Shannon = Boltzmann = tanh.
"""

import math

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q
K_B = 1.380649e-23  # J/K (exact)
LN2 = math.log(2)

# ═══════════════════════════════════════════════════════════════
# §1  SIGMOID = TANH
# ═══════════════════════════════════════════════════════════════
# The logistic sigmoid:
#   σ(x) = 1/(1+exp(-x)) = (1 + tanh(x/2))/2
#
# Used in: neural networks, logistic regression, information theory
# This is the same identity as Fermi-Dirac (thermodynamics.py)


def sigmoid(x):
    """Logistic sigmoid σ(x) = (1+tanh(x/2))/2.

    Equivalent to 1/(1+exp(-x)).
    """
    return (1.0 + math.tanh(x / 2.0)) / 2.0


def sigmoid_standard(x):
    """Standard form: 1/(1+exp(-x))."""
    if x > 500:
        return 1.0
    if x < -500:
        return 0.0
    return 1.0 / (1.0 + math.exp(-x))


def verify_sigmoid_tanh(x):
    """Verify σ(x) = (1+tanh(x/2))/2 to machine precision."""
    return abs(sigmoid(x) - sigmoid_standard(x)) < 1e-12


# ═══════════════════════════════════════════════════════════════
# §2  BINARY ENTROPY
# ═══════════════════════════════════════════════════════════════
# H(p) = -p·log₂(p) - (1-p)·log₂(1-p)
# Maximum at p = 0.5: H(0.5) = 1 bit
# Value at p = 0.533 (BRT partition): H(0.533) ≈ 0.9977 bits


def binary_entropy(p):
    """Binary entropy H(p) in bits.

    H(p) = -p·log₂(p) - (1-p)·log₂(1-p)
    """
    if p <= 0 or p >= 1:
        return 0.0
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


# Maximum
H_MAX = binary_entropy(0.5)  # = 1.0 bit

# BRT partition value
PARTITION = 0.533
H_PARTITION = binary_entropy(PARTITION)  # ≈ 0.9977 bits

# How close is the BRT partition to maximum entropy?
PARTITION_EFFICIENCY = H_PARTITION / H_MAX  # ≈ 0.9977


# ═══════════════════════════════════════════════════════════════
# §3  CHANNEL CAPACITY
# ═══════════════════════════════════════════════════════════════
# Shannon: C = W·log₂(1 + SNR) bits/second
# The capacity is BOUNDED by bandwidth and noise.
# You cannot exceed it. Same as |ΔS| < 1.


def channel_capacity(bandwidth_hz, snr_linear):
    """Shannon channel capacity in bits/second.

    C = W·log₂(1 + SNR)
    """
    if bandwidth_hz <= 0 or snr_linear < 0:
        return 0.0
    return bandwidth_hz * math.log2(1 + snr_linear)


def capacity_fraction(actual_rate, bandwidth_hz, snr_linear):
    """What fraction of channel capacity is used?

    Returns value in [0, 1) — same as |ΔS| < 1.
    The bound is never reached in practice (Shannon's converse).
    """
    cap = channel_capacity(bandwidth_hz, snr_linear)
    if cap <= 0:
        return 0.0
    return min(actual_rate / cap, 1.0)


# ═══════════════════════════════════════════════════════════════
# §4  MUTUAL INFORMATION
# ═══════════════════════════════════════════════════════════════
# I(X;Y) = H(X) - H(X|Y) = H(Y) - H(Y|X)
# Bounded: 0 ≤ I(X;Y) ≤ min(H(X), H(Y))
# Data processing inequality: X→Y→Z ⟹ I(X;Z) ≤ I(X;Y)


def mutual_information_binary(p_x, p_y_given_x1, p_y_given_x0):
    """Mutual information for binary symmetric channel.

    X ∈ {0,1} with P(X=1) = p_x
    P(Y=1|X=1) = p_y_given_x1
    P(Y=1|X=0) = p_y_given_x0
    """
    p_y = p_x * p_y_given_x1 + (1 - p_x) * p_y_given_x0
    h_y = binary_entropy(p_y)
    h_y_given_x = p_x * binary_entropy(p_y_given_x1) + \
        (1 - p_x) * binary_entropy(p_y_given_x0)
    return h_y - h_y_given_x


def bsc_capacity(crossover_prob):
    """Capacity of binary symmetric channel.

    C = 1 - H(p) where p is crossover probability.
    """
    return 1.0 - binary_entropy(crossover_prob)


# ═══════════════════════════════════════════════════════════════
# §5  LANDAUER'S PRINCIPLE
# ═══════════════════════════════════════════════════════════════
# Erasing 1 bit of information costs at least kT·ln(2) energy.
# This connects information to thermodynamics irreversibly.
# Proven experimentally (Bérut et al., Nature 2012).


def landauer_energy(n_bits, temperature):
    """Minimum energy to erase n bits at temperature T.

    E_min = n · kT · ln(2)
    """
    return n_bits * K_B * temperature * LN2


def bits_per_energy(energy, temperature):
    """Maximum bits erasable with given energy at temperature T."""
    if temperature <= 0 or energy <= 0:
        return 0.0
    return energy / (K_B * temperature * LN2)


# Landauer limit at room temperature
LANDAUER_ROOM_TEMP = landauer_energy(1, 300)  # ≈ 2.87e-21 J per bit

# ═══════════════════════════════════════════════════════════════
# §6  HOLOGRAPHIC BOUND
# ═══════════════════════════════════════════════════════════════
# Maximum information in a region bounded by its SURFACE area:
#   S_max = A / (4·l_P²)  where l_P = Planck length
#
# Information is bounded by geometry. Not volume — area.
# This is the ultimate |ΔS| < 1: you cannot store more
# information than the boundary allows.

L_PLANCK = 1.616255e-35  # metres
L_PLANCK_SQ = L_PLANCK ** 2


def holographic_bound(area_m2):
    """Maximum bits in a region bounded by area A.

    S_max = A / (4·l_P²·ln2) bits
    """
    return area_m2 / (4.0 * L_PLANCK_SQ * LN2)


def black_hole_entropy_bits(mass_kg):
    """Bekenstein-Hawking entropy for Schwarzschild black hole.

    S = 4π·G·M²/(ℏ·c·ln2) bits
    """
    g_newton = 6.67430e-11
    c = 299792458.0
    r_s = 2 * g_newton * mass_kg / (c * c)
    area = 4 * math.pi * r_s * r_s
    return holographic_bound(area)


# ═══════════════════════════════════════════════════════════════
# §7  INFORMATION-ENTROPY BRIDGE
# ═══════════════════════════════════════════════════════════════
# Shannon entropy H and Boltzmann entropy S are the same
# function with different units:
#   S_Boltzmann = k_B · H_Shannon · ln(2)
#
# This is not analogy. It is identity.


def shannon_to_boltzmann(h_bits):
    """Convert Shannon entropy (bits) to Boltzmann entropy (J/K)."""
    return K_B * h_bits * LN2


def boltzmann_to_shannon(s_joules_per_kelvin):
    """Convert Boltzmann entropy (J/K) to Shannon entropy (bits)."""
    return s_joules_per_kelvin / (K_B * LN2)


# ═══════════════════════════════════════════════════════════════
# §8  NEURAL NETWORK CONNECTION
# ═══════════════════════════════════════════════════════════════
# The logistic sigmoid and tanh ARE the activation functions
# in neural networks. The same function that bounds physical
# response bounds computational response.
#
# Cross-entropy loss: L = -Σ yᵢ·log(σ(xᵢ)) + (1-yᵢ)·log(1-σ(xᵢ))
#                       = -Σ yᵢ·log((1+tanh)/2) + (1-yᵢ)·log((1-tanh)/2)
#
# Training a neural network = minimising information loss
# through bounded (tanh) channels. This IS Shannon's theorem
# applied to learned representations.

NEURAL_ACTIVATION_MAP = {
    "tanh": {
        "formula": "tanh(x)",
        "range": "(-1, 1)",
        "physics": "bounded response ΔS",
        "derivative": "sech²(x) = 1 - tanh²(x)",
    },
    "sigmoid": {
        "formula": "(1 + tanh(x/2))/2",
        "range": "(0, 1)",
        "physics": "Fermi-Dirac occupation",
        "derivative": "σ(x)·(1-σ(x))",
    },
    "softmax": {
        "formula": "exp(xᵢ)/Σⱼexp(xⱼ)",
        "range": "(0, 1), Σ=1",
        "physics": "Boltzmann distribution / partition function",
        "derivative": "σᵢ(δᵢⱼ - σⱼ)",
    },
}

# ═══════════════════════════════════════════════════════════════
# §9  THE UNIFICATION
# ═══════════════════════════════════════════════════════════════
#
# DOMAIN              | BOUND                     | BRT
# ────────────────────|───────────────────────────|──────────────
# Channel capacity    | C = W·log₂(1+SNR)        | |ΔS| < 1
# Binary entropy      | H(p) ≤ 1 bit             | bounded
# Data processing     | I(X;Z) ≤ I(X;Y)          | can't exceed input
# Landauer            | E ≥ kT·ln2 per bit       | cost of commitment
# Holographic         | S ≤ A/4l_P²              | geometric bound
# Neural activation   | |σ(x)| < 1               | tanh
# Cross-entropy       | L ≥ H(p)                 | can't beat entropy
# Shannon-Boltzmann   | S = k_B · H · ln2        | same function
#
# All bounded. All the same mathematical structure.
# Information = thermodynamics = bounded composition = tanh.

UNIFICATION_MAP = [
    {"domain": "channel capacity", "bound": "C = W·log₂(1+SNR)",
     "brt": "|ΔS| < 1 — capacity is finite"},
    {"domain": "binary entropy", "bound": "H(p) ≤ 1 bit",
     "brt": "bounded information per binary choice"},
    {"domain": "data processing", "bound": "I(X;Z) ≤ I(X;Y)",
     "brt": "response cannot exceed driving signal"},
    {"domain": "Landauer erasure", "bound": "E ≥ kT·ln2",
     "brt": "commitment has irreducible cost (tanh → ±1)"},
    {"domain": "holographic", "bound": "S ≤ A/(4l_P²)",
     "brt": "information bounded by geometry — the deepest |ΔS| < 1"},
    {"domain": "neural activation", "bound": "|tanh(x)| < 1",
     "brt": "AI uses the same bounded composition as physics"},
    {"domain": "Shannon = Boltzmann", "bound": "S = k_B·H·ln2",
     "brt": "information entropy IS thermodynamic entropy"},
]
