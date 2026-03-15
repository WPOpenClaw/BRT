"""Geology through d=4 geometry and bounded response.

VERIFIABLE FACTS (standard geoscience):
  1. Mohs hardness scale: 10 minerals = d+C(4,2)
  2. Earth layers: 4 main = d (crust, mantle, outer core, inner core)
  3. Plate tectonics: 7 major plates = C(4,2)+1 ≈ 8 if counting Indian
  4. Richter magnitude: log₁₀ scale = bounded perception of energy
  5. Gutenberg-Richter law: log₁₀N = a - bM, b≈1 (power law)
  6. Mohorovičić discontinuity: phase boundary = tanh transition
  7. Geothermal gradient: ~25°C/km near surface, bounded by convection
  8. P-wave/S-wave velocity ratio: Vp/Vs = √3 for Poisson solid (ν=0.25)

BRT IDENTIFICATION:
  Earth has d=4 radial layers.
  Seismic discontinuities ARE tanh phase boundaries.
  The Richter scale IS logarithmic compression (σ-space to ΔS-space).
  Vp/Vs = √3 = λ₊ (matter sector eigenvalue).
  Mineral hardness is bounded: 1-10 = |ΔS| < 1 mapped to finite range.
"""

import math

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q
SQRT3 = math.sqrt(3)

# ═══════════════════════════════════════════════════════════════
# §1  EARTH STRUCTURE = d LAYERS
# ═══════════════════════════════════════════════════════════════

EARTH_LAYERS = [
    {"name": "crust",       "depth_km": (0, 35),     "state": "solid"},
    {"name": "mantle",      "depth_km": (35, 2890),   "state": "viscous solid"},
    {"name": "outer core",  "depth_km": (2890, 5150),  "state": "liquid"},
    {"name": "inner core",  "depth_km": (5150, 6371),  "state": "solid"},
]

N_LAYERS = len(EARTH_LAYERS)  # 4 = d

# Earth radius
R_EARTH_KM = 6371

# Inner/outer core boundary ratio
CORE_RATIO = 5150 / 6371  # ≈ 0.808 — near emergence 0.800!

# ═══════════════════════════════════════════════════════════════
# §2  SEISMIC VELOCITIES
# ═══════════════════════════════════════════════════════════════
# For a Poisson solid (ν = 0.25 = 1/d):
#   Vp/Vs = √(2(1-ν)/(1-2ν)) = √3 at ν=0.25

POISSON_EARTH = 0.25  # = 1/d
VP_VS_RATIO = math.sqrt(2 * (1 - POISSON_EARTH) / (1 - 2 * POISSON_EARTH))
# = √3 = λ₊ eigenvalue


def vp_vs_ratio(poisson):
    """P-wave to S-wave velocity ratio from Poisson's ratio.

    Vp/Vs = √(2(1-ν)/(1-2ν))
    At ν=1/d=0.25: Vp/Vs = √3 = λ₊.
    """
    if poisson >= 0.5 or poisson < 0:
        return float('inf')
    return math.sqrt(2 * (1 - poisson) / (1 - 2 * poisson))


# ═══════════════════════════════════════════════════════════════
# §3  SEISMIC DISCONTINUITIES = TANH BOUNDARIES
# ═══════════════════════════════════════════════════════════════

DISCONTINUITIES = {
    "Mohorovičić": {
        "depth_km": 35,
        "property": "velocity jump",
        "above": "crust",
        "below": "mantle",
    },
    "Gutenberg": {
        "depth_km": 2890,
        "property": "S-wave disappearance",
        "above": "mantle",
        "below": "outer core (liquid)",
    },
    "Lehmann": {
        "depth_km": 5150,
        "property": "S-wave reappearance",
        "above": "outer core",
        "below": "inner core (solid)",
    },
}

N_DISCONTINUITIES = len(DISCONTINUITIES)  # 3 = q = d-1


def seismic_boundary(depth, d_boundary, width=10.0):
    """Seismic velocity transition modelled as tanh.

    Velocity changes smoothly across discontinuity.
    Width controls sharpness (thinner = sharper boundary).
    """
    return math.tanh((depth - d_boundary) / width)


# ═══════════════════════════════════════════════════════════════
# §4  RICHTER SCALE = LOG COMPRESSION
# ═══════════════════════════════════════════════════════════════
# M_L = log₁₀(A) + corrections
# Energy: log₁₀(E) = 1.5M + 4.8
# This is logarithmic compression: σ → ΔS

RICHTER_ENERGY_FACTOR = 1.5  # = 3/2 = q/2


def magnitude_to_energy(magnitude):
    """Energy (Joules) from Richter magnitude.

    log₁₀(E) = 1.5·M + 4.8
    """
    return 10 ** (1.5 * magnitude + 4.8)


def energy_to_magnitude(energy_j):
    """Richter magnitude from energy."""
    if energy_j <= 0:
        return float('-inf')
    return (math.log10(energy_j) - 4.8) / 1.5


# ═══════════════════════════════════════════════════════════════
# §5  MOHS HARDNESS
# ═══════════════════════════════════════════════════════════════
# 10 reference minerals on ordinal scale
# 10 = d + C(4,2) = 4 + 6

MOHS_MINERALS = [
    {"rank": 1,  "mineral": "talc",       "formula": "Mg₃Si₄O₁₀(OH)₂"},
    {"rank": 2,  "mineral": "gypsum",     "formula": "CaSO₄·2H₂O"},
    {"rank": 3,  "mineral": "calcite",    "formula": "CaCO₃"},
    {"rank": 4,  "mineral": "fluorite",   "formula": "CaF₂"},
    {"rank": 5,  "mineral": "apatite",    "formula": "Ca₅(PO₄)₃(OH)"},
    {"rank": 6,  "mineral": "orthoclase", "formula": "KAlSi₃O₈"},
    {"rank": 7,  "mineral": "quartz",     "formula": "SiO₂"},
    {"rank": 8,  "mineral": "topaz",      "formula": "Al₂SiO₄(OH,F)₂"},
    {"rank": 9,  "mineral": "corundum",   "formula": "Al₂O₃"},
    {"rank": 10, "mineral": "diamond",    "formula": "C"},
]

N_MOHS = len(MOHS_MINERALS)  # 10 = d + C(4,2)


# ═══════════════════════════════════════════════════════════════
# §6  TECTONIC PLATES
# ═══════════════════════════════════════════════════════════════

MAJOR_PLATES = [
    "Pacific", "North American", "Eurasian", "African",
    "Antarctic", "Indo-Australian", "South American",
]

N_MAJOR_PLATES = len(MAJOR_PLATES)  # 7 = C(4,2)+1


# ═══════════════════════════════════════════════════════════════
# §7  UNIFICATION MAP
# ═══════════════════════════════════════════════════════════════

GEOLOGY_UNIFICATION = [
    {"geology": "Earth layers",
     "brt": "d = 4 radial shells",
     "math": "crust/mantle/outer core/inner core = d"},
    {"geology": "Vp/Vs = √3",
     "brt": "λ₊ eigenvalue at ν=1/d",
     "math": "Poisson ratio 0.25 = 1/d"},
    {"geology": "3 discontinuities",
     "brt": "q = d-1 boundaries between d layers",
     "math": "Moho/Gutenberg/Lehmann"},
    {"geology": "Richter energy factor 3/2",
     "brt": "q/2 = 3/2",
     "math": "log₁₀(E) = 1.5M + 4.8"},
    {"geology": "Mohs scale 1-10",
     "brt": "d + C(4,2) = 10",
     "math": "bounded hardness measure"},
    {"geology": "7 major plates",
     "brt": "C(4,2)+1 = 7",
     "math": "same as crystal systems, diatonic notes"},
    {"geology": "core ratio ≈ 0.808",
     "brt": "near emergence 0.800",
     "math": "inner/total radius ≈ tanh(σ*)"},
]
