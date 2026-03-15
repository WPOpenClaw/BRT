"""Neuroscience through tanh/sigmoid geometry.

VERIFIABLE FACTS (standard neuroscience):
  1. Neural firing rate = sigmoid(input) = (1+tanh(x/2))/2     — exact
  2. Hodgkin-Huxley gating: m∞(V) = 1/(1+exp(-(V-V½)/k))     — sigmoid
  3. Nernst equation: V = (RT/zF)·ln([out]/[in])               — bounded by ion ratios
  4. Goldman equation: V_m bounded by extreme Nernst potentials — bounded
  5. Cerebral cortex: 6 layers = C(4,2)                         — Brodmann
  6. Synaptic plasticity (Hebbian): Δw = η·f(pre)·g(post)      — bounded
  7. EEG frequency bands: δ,θ,α,β,γ = 5 = d+1                 — clinical
  8. BOLD signal in fMRI: hemodynamic response = bounded         — Ogawa

BRT IDENTIFICATION:
  The neural activation function IS tanh. Not "like" tanh. IS tanh.
  Every artificial neural network uses the same function.
  The sigmoid = Fermi-Dirac = (1+tanh)/2.
  Neural computation IS bounded composition in Möbius space.
  The brain IS a tanh computer.
"""

import math

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q

# ═══════════════════════════════════════════════════════════════
# §1  NEURAL ACTIVATION = TANH
# ═══════════════════════════════════════════════════════════════
# The firing rate of a neuron as a function of input current
# follows a sigmoid (equivalently tanh) curve.
# This IS the Fermi-Dirac distribution. Same function.


def firing_rate(stimulus, threshold=0.0, gain=1.0):
    """Neural firing rate as sigmoid of input.

    r = (1 + tanh(gain·(stimulus - threshold)/2)) / 2
    Equivalent to logistic sigmoid.
    """
    x = gain * (stimulus - threshold)
    return (1.0 + math.tanh(x / 2)) / 2


def firing_rate_tanh(stimulus, threshold=0.0, gain=1.0):
    """Firing rate in tanh form (centred on 0).

    r = tanh(gain·(stimulus - threshold))
    Range: (-1, 1). Same function, different range.
    """
    return math.tanh(gain * (stimulus - threshold))


# ═══════════════════════════════════════════════════════════════
# §2  HODGKIN-HUXLEY GATING = SIGMOID
# ═══════════════════════════════════════════════════════════════
# The steady-state activation of ion channels:
#   m∞(V) = 1/(1+exp(-(V-V½)/k))
# This IS the sigmoid = (1+tanh)/2.


def hh_gate_steady_state(voltage_mv, v_half, slope):
    """Hodgkin-Huxley steady-state gating variable.

    m∞(V) = 1/(1+exp(-(V-V½)/k)) = (1+tanh((V-V½)/(2k)))/2
    """
    x = (voltage_mv - v_half) / slope
    return (1.0 + math.tanh(x / 2)) / 2


# Typical ion channel parameters (mV)
NA_CHANNEL = {"v_half": -40.0, "slope": 6.0, "ion": "Na⁺"}
K_CHANNEL = {"v_half": -45.0, "slope": 8.0, "ion": "K⁺"}
CA_CHANNEL = {"v_half": -30.0, "slope": 5.0, "ion": "Ca²⁺"}

ION_CHANNELS = [NA_CHANNEL, K_CHANNEL, CA_CHANNEL]
N_CHANNELS = len(ION_CHANNELS)  # 3 = q


# ═══════════════════════════════════════════════════════════════
# §3  NERNST EQUATION = BOUNDED POTENTIAL
# ═══════════════════════════════════════════════════════════════
# V = (RT/zF)·ln([out]/[in])
# The membrane potential is BOUNDED between the extreme Nernst potentials.

R_GAS = 8.314462  # J/(mol·K)
FARADAY = 96485.33  # C/mol


def nernst_potential(z, concentration_out, concentration_in, temp=310):
    """Nernst equilibrium potential (mV).

    V = (RT/zF)·ln([out]/[in]) × 1000 (to mV)
    """
    if concentration_in <= 0 or concentration_out <= 0:
        return 0.0
    return 1000 * R_GAS * temp / (z * FARADAY) * math.log(
        concentration_out / concentration_in)


# Typical Nernst potentials at 37°C
NERNST_TYPICAL = {
    "Na+":  {"z": 1, "V_mV": +60},   # drives depolarisation
    "K+":   {"z": 1, "V_mV": -90},   # drives hyperpolarisation
    "Ca2+": {"z": 2, "V_mV": +120},  # signalling
    "Cl-":  {"z": -1, "V_mV": -70},  # inhibitory
}

# Resting potential ≈ -70 mV — bounded between K+ and Na+
V_REST = -70  # mV


# ═══════════════════════════════════════════════════════════════
# §4  CORTICAL LAYERS = C(4,2)
# ═══════════════════════════════════════════════════════════════
# The cerebral cortex has 6 layers (Brodmann, 1909).
# 6 = C(4,2) = p-block capacity.

CORTICAL_LAYERS = [
    {"layer": "I",   "name": "molecular",       "function": "synaptic connections"},
    {"layer": "II",  "name": "external granular", "function": "input processing"},
    {"layer": "III", "name": "external pyramidal", "function": "cortico-cortical output"},
    {"layer": "IV",  "name": "internal granular", "function": "thalamic input"},
    {"layer": "V",   "name": "internal pyramidal", "function": "subcortical output"},
    {"layer": "VI",  "name": "multiform",        "function": "thalamic feedback"},
]

N_CORTICAL_LAYERS = len(CORTICAL_LAYERS)  # 6 = C(4,2)


# ═══════════════════════════════════════════════════════════════
# §5  EEG FREQUENCY BANDS = d+1
# ═══════════════════════════════════════════════════════════════

EEG_BANDS = {
    "delta": {"range_hz": (0.5, 4),   "state": "deep sleep"},
    "theta": {"range_hz": (4, 8),     "state": "drowsy/meditation"},
    "alpha": {"range_hz": (8, 13),    "state": "relaxed/eyes closed"},
    "beta":  {"range_hz": (13, 30),   "state": "active thinking"},
    "gamma": {"range_hz": (30, 100),  "state": "high cognition"},
}

N_EEG_BANDS = len(EEG_BANDS)  # 5 = d+1

# Alpha band upper limit = 13 = |PG(2,F₃)|


# ═══════════════════════════════════════════════════════════════
# §6  SYNAPTIC PLASTICITY = BOUNDED WEIGHT UPDATE
# ═══════════════════════════════════════════════════════════════
# Hebbian learning: Δw = η · tanh(pre) · tanh(post)
# Weight bounded: |w| < w_max (saturation = commitment)
# LTP/LTD = positive/negative tanh


def hebbian_update(w, pre, post, eta=0.01, w_max=1.0):
    """Bounded Hebbian weight update.

    Δw = η · tanh(pre) · tanh(post)
    Weight clipped to (-w_max, w_max).
    """
    delta = eta * math.tanh(pre) * math.tanh(post)
    w_new = w + delta
    return max(-w_max, min(w_max, w_new))


def stdp_window(delta_t, tau_plus=20.0, tau_minus=20.0, a_plus=0.01,
                a_minus=0.012):
    """Spike-timing dependent plasticity window.

    Δw = A₊·exp(-Δt/τ₊) for Δt > 0 (LTP)
    Δw = -A₋·exp(Δt/τ₋) for Δt < 0 (LTD)

    This is a bounded, asymmetric function — tanh-like.
    """
    if delta_t > 0:
        return a_plus * math.exp(-delta_t / tau_plus)
    return -a_minus * math.exp(delta_t / tau_minus)


# ═══════════════════════════════════════════════════════════════
# §7  UNIFICATION MAP
# ═══════════════════════════════════════════════════════════════

NEURO_UNIFICATION = [
    {"neuroscience": "firing rate sigmoid",
     "brt": "(1+tanh(x/2))/2 = Fermi-Dirac",
     "math": "exact identity — same function as physics"},
    {"neuroscience": "HH gating m∞(V)",
     "brt": "sigmoid = (1+tanh)/2",
     "math": "ion channel activation IS tanh"},
    {"neuroscience": "membrane potential bounded",
     "brt": "|V| bounded between Nernst extremes",
     "math": "|ΔS| < 1 in mV space"},
    {"neuroscience": "6 cortical layers",
     "brt": "C(4,2) = p-block capacity",
     "math": "same as coordination 6, semitone pairs"},
    {"neuroscience": "5 EEG bands",
     "brt": "d+1 = simplex vertices",
     "math": "same as rotation orders, formula atoms"},
    {"neuroscience": "alpha band [8,13] Hz",
     "brt": "2^(d-1) to |PG(2,F₃)|",
     "math": "bounded by d=4 structural numbers"},
    {"neuroscience": "3 major ion channels",
     "brt": "q = d-1 = N_gen",
     "math": "Na⁺/K⁺/Ca²⁺ = 3 channel types"},
    {"neuroscience": "Hebbian plasticity",
     "brt": "Δw = η·tanh·tanh = bounded composition",
     "math": "Möbius addition of pre/post signals"},
]
