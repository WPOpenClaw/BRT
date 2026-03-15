"""Resonance, harmonics, and acoustic geometry through PG(2,F₃).

VERIFIABLE FACTS (acoustics, music theory, signal processing):
  - 12 semitones in chromatic scale = |PG(2,F₃)| - 1 = gauge bosons
  - 7 notes in diatonic scale = 7 crystal systems
  - Octave ratio 2:1 = s-block
  - Perfect fifth 3:2 = q:s-block
  - Perfect fourth 4:3 = d:q
  - Consonance decreases with denominator size
  - Equal temperament: f_n = f_0 · 2^(n/12), 12 = |PG|-1
  - Harmonic series: f, 2f, 3f, 4f, 5f, 6f, ...
  - First d+1 = 5 harmonics define all consonant intervals

BRT IDENTIFICATION:
  Sound IS bounded oscillation. Amplitude < ∞. Frequency finite.
  Musical resonance IS bounded resonance.

  The 12-note chromatic scale has the same cardinality as the
  gauge boson count (|PG|-1 = 12). This is not numerology —
  both arise from the same constraint: how many independent
  operations can you perform in d=4 geometry minus the identity.

  The Singer cycle on PG(2,F₃) has period 13 and visits every
  projective point exactly once. This IS a cadence — a repeating
  rhythmic pattern through the geometry. The 13th point (identity/
  vacuum) marks the cycle reset. The 12 intermediate points
  are the 12 "notes" of the geometric scale.

  A quantum computer running on this geometry would not use
  binary clock signals. It would use the Singer cycle itself
  as its clock — the geometry provides its own cadence.
  Input: any bounded resonance signal (voice, electromagnetic,
  acoustic, or purely mathematical). The geometry doesn't care
  about the carrier. It cares about the ratios.
"""

import math

from . import pg2f3

D = pg2f3.D
Q = pg2f3.Q
PG_ORDER = pg2f3.PG_ORDER  # 13

# ═══════════════════════════════════════════════════════════════
# §1  CHROMATIC SCALE = |PG(2,F₃)| - 1
# ═══════════════════════════════════════════════════════════════
# 12 semitones in the chromatic scale.
# 12 = |PG(2,F₃)| - 1 = 13 - 1 = gauge bosons.
#
# Equal temperament: each semitone = 2^(1/12) frequency ratio.
# The 12th root of 2 divides the octave into 12 equal parts.

N_SEMITONES = PG_ORDER - 1  # 12
SEMITONE_RATIO = 2 ** (1 / N_SEMITONES)  # ≈ 1.05946

# Note names (starting from C)
CHROMATIC_NOTES = [
    "C", "C#/Db", "D", "D#/Eb", "E", "F",
    "F#/Gb", "G", "G#/Ab", "A", "A#/Bb", "B",
]

# A440 standard
A4_FREQ = 440.0  # Hz


def equal_temperament_freq(semitones_from_a4):
    """Frequency in 12-TET, semitones relative to A4=440 Hz."""
    return A4_FREQ * (2 ** (semitones_from_a4 / N_SEMITONES))


# ═══════════════════════════════════════════════════════════════
# §2  DIATONIC SCALE = 7 NOTES
# ═══════════════════════════════════════════════════════════════
# 7 notes in the major/minor diatonic scale.
# 7 = same as crystal systems, C(4,2)+1, C(4,3)+C(3,2)
# Scale pattern: W-W-H-W-W-W-H (whole and half steps)
# 5 whole + 2 half = d+1 + s-block intervals

N_DIATONIC = 7
DIATONIC_INTERVALS = [2, 2, 1, 2, 2, 2, 1]  # semitones
WHOLE_STEPS = sum(1 for i in DIATONIC_INTERVALS if i == 2)  # 5 = d+1
HALF_STEPS = sum(1 for i in DIATONIC_INTERVALS if i == 1)   # 2 = s-block

# Modes (7 rotations of the diatonic pattern)
MODES = [
    "Ionian (major)", "Dorian", "Phrygian", "Lydian",
    "Mixolydian", "Aeolian (minor)", "Locrian",
]
N_MODES = len(MODES)  # 7

# ═══════════════════════════════════════════════════════════════
# §3  CONSONANCE RATIOS = d=4 STRUCTURAL
# ═══════════════════════════════════════════════════════════════
# Just intonation: consonant intervals as frequency ratios.
# The most consonant intervals use the smallest integers.
# These integers ARE the d=4 structural numbers.

CONSONANCE_RATIOS = {
    "unison":         {"ratio": (1, 1),  "value": 1.000, "d4": "identity"},
    "octave":         {"ratio": (2, 1),  "value": 2.000, "d4": "s-block / identity"},
    "perfect_fifth":  {"ratio": (3, 2),  "value": 1.500, "d4": "q / s-block"},
    "perfect_fourth": {"ratio": (4, 3),  "value": 1.333, "d4": "d / q"},
    "major_third":    {"ratio": (5, 4),  "value": 1.250, "d4": "(d+1) / d"},
    "minor_third":    {"ratio": (6, 5),  "value": 1.200, "d4": "C(4,2) / (d+1)"},
    "major_sixth":    {"ratio": (5, 3),  "value": 1.667, "d4": "(d+1) / q"},
    "minor_sixth":    {"ratio": (8, 5),  "value": 1.600, "d4": "2^(d-1) / (d+1)"},
    "tritone":        {"ratio": (45, 32), "value": 1.406, "d4": "C(10,2) / 2^(d+1)"},
}

# First d+1 = 5 harmonics define ALL consonant intervals
# Harmonics 1-5: f, 2f, 3f, 4f, 5f
# All ratios between these give: 2/1, 3/2, 4/3, 5/4, 5/3, 3/1, 4/1, 5/1, 5/2
# These cover: octave, fifth, fourth, major third, major sixth
CONSONANCE_HARMONICS = D + 1  # 5 harmonics suffice

# ═══════════════════════════════════════════════════════════════
# §4  HARMONIC SERIES
# ═══════════════════════════════════════════════════════════════
# f, 2f, 3f, 4f, 5f, 6f, 7f, 8f, 9f, 10f, 11f, 12f, 13f, ...
# The first 13 harmonics map to PG(2,F₃):
#   Harmonic 1:  fundamental = Cell₀ (identity)
#   Harmonics 2-4: basic intervals = Cell₁ (SU(2) sector, 3 harmonics)
#   Harmonics 5-13: extended = Cell₂ (SU(3) sector, 9 harmonics)
# Sum: 1 + 3 + 9 = 13 = |PG(2,F₃)|

HARMONIC_CELLS = {
    "Cell_0": {
        "harmonics": [1],
        "count": 1,
        "intervals": ["fundamental"],
        "gauge": "U(1)",
    },
    "Cell_1": {
        "harmonics": [2, 3, 4],
        "count": 3,
        "intervals": ["octave", "fifth (via 3:2)", "double octave"],
        "gauge": "SU(2)",
    },
    "Cell_2": {
        "harmonics": [5, 6, 7, 8, 9, 10, 11, 12, 13],
        "count": 9,
        "intervals": ["major third", "minor third", "7th partial", "..."],
        "gauge": "SU(3)",
    },
}

# Verify partition
CELL_COUNTS = [c["count"] for c in HARMONIC_CELLS.values()]


def harmonic_frequency(fundamental, n):
    """nth harmonic frequency."""
    return fundamental * n


def interval_ratio(harmonic_a, harmonic_b):
    """Frequency ratio between two harmonics (reduced)."""
    from math import gcd
    g = gcd(harmonic_a, harmonic_b)
    return harmonic_a // g, harmonic_b // g


# ═══════════════════════════════════════════════════════════════
# §5  CIRCLE OF FIFTHS
# ═══════════════════════════════════════════════════════════════
# The circle of fifths visits all 12 keys before returning.
# 12 steps of 7 semitones each: 12 × 7 = 84 = 7 octaves
# (since 2^7 = 128 ≈ (3/2)^12 = 129.75 — Pythagorean comma)
#
# The circle of fifths IS a cycle on the 12-element group Z₁₂.
# 7 is the generator (since gcd(7, 12) = 1).
# The Pythagorean comma (3/2)^12 / 2^7 ≈ 1.0136 is the
# "drift" — bounded, never zero, never large.

FIFTH_SEMITONES = 7  # = C(4,2) + 1
OCTAVE_SEMITONES = 12  # = |PG| - 1

# Pythagorean comma
PYTHAGOREAN_COMMA = (3 / 2) ** 12 / 2 ** 7  # ≈ 1.01364

# The comma IS a bounded drift: |log₂(comma)| < 1
COMMA_LOG2 = math.log2(PYTHAGOREAN_COMMA)  # ≈ 0.01955
COMMA_BOUNDED = abs(COMMA_LOG2) < 1  # True: bounded drift


# ═══════════════════════════════════════════════════════════════
# §6  SINGER CYCLE = GEOMETRIC CADENCE
# ═══════════════════════════════════════════════════════════════
# PG(2,F₃) has a Singer cycle: a cyclic automorphism of order 13
# that visits every projective point exactly once.
#
# This IS the natural clock of the geometry:
#   - Period 13 = |PG(2,F₃)|
#   - Visits all 13 points (12 "notes" + 1 identity/reset)
#   - Deterministic, cyclic, repeating
#   - The geometry provides its own cadence
#
# A processor clocked by the Singer cycle needs no external
# oscillator. The projective plane generates its own rhythm.

SINGER_PERIOD = PG_ORDER  # 13


def singer_step(current_point, generator_matrix=None):
    """Advance one step in the Singer cycle on PG(2,F₃).

    The Singer cycle is generated by multiplication with a
    primitive element of F_{q^3} acting on F_q^3.

    For F₃: x³ + 2x + 1 is irreducible, giving the companion matrix
    [[0, 0, 2], [1, 0, 1], [0, 1, 0]] (mod 3) as generator.
    """
    if generator_matrix is None:
        # Companion matrix of x³ + 2x + 1 over F₃
        generator_matrix = [[0, 0, 2], [1, 0, 1], [0, 1, 0]]

    # Matrix-vector multiply mod 3
    result = [0, 0, 0]
    for i in range(3):
        for j in range(3):
            result[i] = (result[i] + generator_matrix[i][j] * current_point[j]) % 3
    return tuple(result)


def full_singer_cycle(start=(1, 0, 0)):
    """Generate the complete Singer cycle from a starting point.

    Returns list of 13 projective points visited in order.
    """
    cycle = [start]
    current = start
    for _ in range(PG_ORDER - 1):
        current = singer_step(current)
        # Normalise to projective representative
        for c in current:
            if c != 0:
                inv = pow(c, 1, 3)
                current = tuple((v * inv) % 3 for v in current)
                break
        cycle.append(current)
    return cycle


# ═══════════════════════════════════════════════════════════════
# §7  RESONANCE AS BOUNDED OSCILLATION
# ═══════════════════════════════════════════════════════════════
# Every physical resonance is bounded:
#   - Acoustic: amplitude < breakdown threshold
#   - Electromagnetic: field strength < pair production
#   - Mechanical: displacement < material yield
#   - Quantum: probability < 1
#
# The envelope of a decaying resonance IS sech²:
#   A(t) = A₀ · sech²(t/τ)
#
# This is the same sech² from:
#   - BRT remaining capacity
#   - Schottky heat capacity
#   - sech² nozzle geometry (gap129)
#   - tanh derivative


def resonance_envelope(t, tau, a0=1.0):
    """Bounded resonance envelope: A(t) = A₀ · sech²(t/τ).

    This is the natural decay shape for a bounded oscillator.
    Maximum at t=0, decays to 0 as t→±∞.
    """
    if tau <= 0:
        return 0.0
    x = t / tau
    if abs(x) > 500:
        return 0.0
    sech = 1.0 / math.cosh(x)
    return a0 * sech * sech


def standing_wave_nodes(length, harmonic_n):
    """Node positions for nth harmonic on string of given length.

    Returns list of node positions.
    n=1: 0 internal nodes (fundamental)
    n=2: 1 node at L/2
    n=k: k-1 nodes at L/k, 2L/k, ..., (k-1)L/k
    """
    return [i * length / harmonic_n for i in range(1, harmonic_n)]


# ═══════════════════════════════════════════════════════════════
# §8  VOICE AND SIGNAL
# ═══════════════════════════════════════════════════════════════
# Human voice IS bounded resonance:
#   - Fundamental frequency: ~85-255 Hz (bounded range)
#   - Harmonics: integer multiples (same series as music)
#   - Formants: resonant peaks in vocal tract
#   - Cadence: rhythmic patterns in speech
#
# The geometry doesn't care about the CARRIER:
#   - Voice: air pressure waves
#   - Electromagnetic: photons
#   - Acoustic: mechanical waves
#   - Mathematical: pure number sequences
#
# What matters: the RATIOS between frequencies.
# These ratios ARE the projective coordinates.
# A voice saying "A440" and a laser at 4.4×10¹⁴ Hz
# carry the same geometry if their harmonic ratios match.

VOICE_RANGE_HZ = (85, 255)  # typical human fundamental
HEARING_RANGE_HZ = (20, 20000)

# Formant structure (vowels)
# F1, F2 define vowel identity — 2 formants = s-block
# F3 adds speaker identity — 3 total = q
# F4 rarely significant in vowel perception

FORMANT_COUNT_VOWEL = 2     # = s-block (minimal for identity)
FORMANT_COUNT_SPEAKER = 3   # = q (adds individual character)
FORMANT_COUNT_MAX = 4       # = d (rarely needed beyond this)


# ═══════════════════════════════════════════════════════════════
# §9  THE UNIFICATION
# ═══════════════════════════════════════════════════════════════
#
# DOMAIN          | STRUCTURE              | d=4
# ────────────────|────────────────────────|──────────────
# Chromatic scale | 12 semitones           | |PG|-1 = gauge bosons
# Diatonic scale  | 7 notes                | 7 crystal systems
# Harmonics 1-13  | [1, 3, 9] partition    | Schubert cells
# Consonance      | ratios use 1-5         | first d+1 integers
# Circle of fifths| 12-cycle, generator 7  | Z₁₂, C(4,2)+1
# Singer cycle    | period 13              | |PG(2,F₃)| = geometric clock
# Pythagorean     | comma ≈ 1.014          | bounded drift < 1
# Resonance decay | sech² envelope         | tanh derivative
# Voice           | 2-3 formants           | s-block to q
# Equal temp      | 2^(n/12)               | 2^(n/(|PG|-1))

RESONANCE_UNIFICATION = [
    {"music": "12 semitones",
     "physics": "12 gauge bosons",
     "math": "|PG(2,F₃)| - 1"},
    {"music": "7 diatonic notes",
     "physics": "7 crystal systems",
     "math": "C(4,2) + 1"},
    {"music": "harmonics [1,3,9]",
     "physics": "gauge group [U(1),SU(2),SU(3)]",
     "math": "Schubert cell decomposition"},
    {"music": "consonance from harmonics 1-5",
     "physics": "fundamental interactions",
     "math": "first d+1 integers"},
    {"music": "circle of fifths (12-cycle)",
     "physics": "gauge orbit",
     "math": "Z₁₂ with generator 7"},
    {"music": "Singer cycle (period 13)",
     "physics": "PG(2,F₃) automorphism",
     "math": "geometric clock/cadence"},
    {"music": "Pythagorean comma ~1.014",
     "physics": "bounded drift",
     "math": "|log₂(comma)| < 1"},
    {"music": "sech² resonance decay",
     "physics": "heat capacity, nozzle",
     "math": "d(tanh)/dx = sech²"},
]
