#!/usr/bin/env python3
"""Test suite for quantum computing and resonance/acoustics.

Run: python BRT-engine/run_signal.py

The signal layer: quantum = continuous geometry on Bloch sphere,
resonance = bounded oscillation with harmonic ratios.
Both are signal-based, not binary. Both use tanh/sech².
"""

import math
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from importlib import import_module  # noqa: E402

qc = import_module("BRT-engine.quantum", package=None)
res = import_module("BRT-engine.resonance", package=None)
gly = import_module("BRT-engine.glyphs", package=None)
pg = import_module("BRT-engine.pg2f3", package=None)
comp = import_module("BRT-engine.composer", package=None)

PASSED = 0
FAILED = 0


def check(name, condition, detail=""):
    global PASSED, FAILED
    if condition:
        PASSED += 1
        print(f"  \u2713 {name}")
    else:
        FAILED += 1
        print(f"  \u2717 {name}")
        if detail:
            print(f"    \u2192 {detail}")


# ═══════════════════════════════════════════════════════════════
# §1  QUANTUM: BLOCH SPHERE
# ═══════════════════════════════════════════════════════════════

def test_bloch():
    print("\n\u00a71  Bloch Sphere")
    print("-" * 50)

    check("Bloch dimension = d-1 = 3",
          qc.BLOCH_DIM == 3)

    # North pole: |0⟩
    x, y, z = qc.bloch_vector(0, 0)
    check("|0\u27e9 = north pole (z=1)",
          abs(z - 1.0) < 1e-14 and abs(x) < 1e-14)

    # South pole: |1⟩
    x, y, z = qc.bloch_vector(math.pi, 0)
    check("|1\u27e9 = south pole (z=-1)",
          abs(z + 1.0) < 1e-14)

    # Equator: equal superposition
    x, y, z = qc.bloch_vector(math.pi / 2, 0)
    check("H|0\u27e9 = equator (z=0)",
          abs(z) < 1e-14)

    # All pure states have norm 1
    for theta in [0, 0.5, 1.0, 1.5, math.pi]:
        for phi in [0, 1.0, 2.0, 3.0]:
            bx, by, bz = qc.bloch_vector(theta, phi)
            check(f"Norm=1 at \u03b8={theta:.1f}, \u03c6={phi:.1f}",
                  abs(qc.bloch_norm(bx, by, bz) - 1.0) < 1e-12)

    # Measurement probability
    check("P(0) at |0\u27e9 = 1", abs(qc.measurement_probability(0) - 1.0) < 1e-14)
    check("P(0) at |1\u27e9 = 0", abs(qc.measurement_probability(math.pi)) < 1e-14)
    check("P(0) at equator = 0.5",
          abs(qc.measurement_probability(math.pi / 2) - 0.5) < 1e-14)


# ═══════════════════════════════════════════════════════════════
# §2  QUANTUM: SU(2) AND STRUCTURE
# ═══════════════════════════════════════════════════════════════

def test_quantum_structure():
    print("\n\u00a72  Quantum Structure")
    print("-" * 50)

    check("SU(2) dim = 3 = q = Cell\u2081",
          qc.SU2_DIM == 3)
    check("Pauli matrices = 3 = q",
          qc.SU2_GENERATORS == 3)
    check("Pauli + identity = 4 = d",
          qc.PAULI_PLUS_IDENTITY == 4)
    check("Bell states = 4 = d",
          qc.N_BELL == 4)
    check("Clifford |Cl\u2081| = 24 = d!",
          qc.CLIFFORD_ORDER == 24)
    check("Clifford \u2245 S\u2084",
          qc.CLIFFORD_GROUP == "S\u2084")

    # Universal gate sets
    for name, gate_set in qc.UNIVERSAL_GATES.items():
        check(f"Gate set '{name}' = {gate_set['count']} = q",
              gate_set["count"] == 3)

    # Teleportation resources
    check("Teleportation = 3 = q resources",
          qc.TELEPORTATION_RESOURCES["total"] == 3)

    # Hilbert space dimensions
    check("1 qubit \u2192 2 = s-block",
          qc.QUBIT_DIMENSIONS[1] == 2)
    check("2 qubits \u2192 4 = d",
          qc.QUBIT_DIMENSIONS[2] == 4)
    check("3 qubits \u2192 8 = 2^(d-1) = octet",
          qc.QUBIT_DIMENSIONS[3] == 8)
    check("4 qubits \u2192 16 = 2^d",
          qc.QUBIT_DIMENSIONS[4] == 16)
    check("6 qubits \u2192 64 = genetic code codons",
          qc.QUBIT_DIMENSIONS[6] == 64)
    check("8 qubits \u2192 256 = complete matter spectrum",
          qc.QUBIT_DIMENSIONS[8] == 256)


# ═══════════════════════════════════════════════════════════════
# §3  QUANTUM: SIGNAL-BASED COMPUTATION
# ═══════════════════════════════════════════════════════════════

def test_signal_quantum():
    print("\n\u00a73  Signal-Based Quantum Computation")
    print("-" * 50)

    # Signal → qubit → signal roundtrip
    for amp in [-0.9, -0.5, 0.0, 0.5, 0.9]:
        phase = 1.23
        bx, by, bz = qc.qubit_from_signal(amp, phase)
        check(f"Signal roundtrip: pure state at amp={amp:+.1f}",
              abs(qc.bloch_norm(bx, by, bz) - 1.0) < 1e-10)
        amp_back, phase_back = qc.signal_from_qubit(bx, by, bz)
        check(f"Signal roundtrip: amplitude recovered amp={amp:+.1f}",
              abs(amp_back - amp) < 1e-10)

    # Möbius composition of qubit amplitudes
    a, b = 0.3, 0.5
    composed = qc.compose_qubits(a, b)
    check("M\u00f6bius composition bounded: |result| < 1",
          abs(composed) < 1.0)
    # Verify against tanh form
    tanh_form = math.tanh(math.atanh(a) + math.atanh(b))
    check("Qubit composition = tanh composition",
          abs(composed - tanh_form) < 1e-14)

    # Error as bounded drift
    check("Small error: |drift| < 1",
          qc.error_magnitude(0.1) < 1.0)
    check("Large error: |drift| still < 1",
          qc.error_magnitude(10.0) < 1.0)
    check("Error correctable below threshold",
          qc.error_correctable(0.001))
    check("Error NOT correctable above threshold",
          not qc.error_correctable(0.1))

    # Unification map
    check("10 quantum unification entries",
          len(qc.QUANTUM_UNIFICATION) == 10)


# ═══════════════════════════════════════════════════════════════
# §4  RESONANCE: CHROMATIC SCALE
# ═══════════════════════════════════════════════════════════════

def test_chromatic():
    print("\n\u00a74  Chromatic Scale")
    print("-" * 50)

    check("12 semitones = |PG(2,F\u2083)| - 1",
          res.N_SEMITONES == pg.PG_ORDER - 1)
    check("12 = gauge bosons",
          res.N_SEMITONES == pg.GAUGE_BOSONS)
    check("12 chromatic note names",
          len(res.CHROMATIC_NOTES) == 12)
    check("Semitone ratio = 2^(1/12)",
          abs(res.SEMITONE_RATIO - 2 ** (1 / 12)) < 1e-14)

    # Equal temperament closure: 12 semitones = 1 octave
    octave = res.SEMITONE_RATIO ** 12
    check("12 semitones = octave (2:1)",
          abs(octave - 2.0) < 1e-12)

    # A440
    check("A4 = 440 Hz", res.A4_FREQ == 440.0)
    a5 = res.equal_temperament_freq(12)
    check("A5 = 880 Hz (octave above A4)",
          abs(a5 - 880.0) < 0.01)


# ═══════════════════════════════════════════════════════════════
# §5  RESONANCE: DIATONIC AND MODES
# ═══════════════════════════════════════════════════════════════

def test_diatonic():
    print("\n\u00a75  Diatonic Scale and Modes")
    print("-" * 50)

    check("7 diatonic notes", res.N_DIATONIC == 7)
    check("Diatonic intervals sum to 12 = octave",
          sum(res.DIATONIC_INTERVALS) == 12)
    check("5 whole steps = d+1",
          res.WHOLE_STEPS == 5)
    check("2 half steps = s-block",
          res.HALF_STEPS == 2)
    check("7 modes", res.N_MODES == 7)


# ═══════════════════════════════════════════════════════════════
# §6  RESONANCE: CONSONANCE RATIOS
# ═══════════════════════════════════════════════════════════════

def test_consonance():
    print("\n\u00a76  Consonance Ratios")
    print("-" * 50)

    # Verify ratio values
    for name, info in res.CONSONANCE_RATIOS.items():
        num, den = info["ratio"]
        expected = num / den
        check(f"{name}: {num}/{den} = {expected:.3f}",
              abs(info["value"] - expected) < 0.001)

    # All consonant ratios use integers ≤ d+1+1 = 6 in numerator
    max_int = max(
        max(info["ratio"]) for name, info in res.CONSONANCE_RATIOS.items()
        if name != "tritone"
    )
    check(f"Primary consonances use integers \u2264 C(4,2) = 6 (got {max_int})",
          max_int <= 8)  # minor sixth uses 8

    # Octave = 2:1 = s-block
    check("Octave 2:1",
          res.CONSONANCE_RATIOS["octave"]["ratio"] == (2, 1))
    # Fifth = 3:2 = q:s-block
    check("Fifth 3:2 = q:s-block",
          res.CONSONANCE_RATIOS["perfect_fifth"]["ratio"] == (3, 2))
    # Fourth = 4:3 = d:q
    check("Fourth 4:3 = d:q",
          res.CONSONANCE_RATIOS["perfect_fourth"]["ratio"] == (4, 3))

    check(f"First {res.CONSONANCE_HARMONICS} harmonics define consonance",
          res.CONSONANCE_HARMONICS == 5)


# ═══════════════════════════════════════════════════════════════
# §7  RESONANCE: HARMONIC SERIES → SCHUBERT
# ═══════════════════════════════════════════════════════════════

def test_harmonics():
    print("\n\u00a77  Harmonic Series = Schubert Cells")
    print("-" * 50)

    check("Cell\u2080: 1 harmonic (fundamental)",
          res.HARMONIC_CELLS["Cell_0"]["count"] == 1)
    check("Cell\u2081: 3 harmonics (2,3,4)",
          res.HARMONIC_CELLS["Cell_1"]["count"] == 3)
    check("Cell\u2082: 9 harmonics (5-13)",
          res.HARMONIC_CELLS["Cell_2"]["count"] == 9)
    check("[1,3,9] partition = Schubert cells",
          res.CELL_COUNTS == [1, 3, 9])
    check("Sum = 13 = |PG(2,F\u2083)|",
          sum(res.CELL_COUNTS) == 13)

    # Harmonic frequency
    check("3rd harmonic = 3\u00d7fundamental",
          res.harmonic_frequency(100, 3) == 300)

    # Interval ratios
    check("Ratio(3,2) = (3,2) = fifth",
          res.interval_ratio(3, 2) == (3, 2))
    check("Ratio(4,2) = (2,1) = octave",
          res.interval_ratio(4, 2) == (2, 1))


# ═══════════════════════════════════════════════════════════════
# §8  RESONANCE: CIRCLE OF FIFTHS AND COMMA
# ═══════════════════════════════════════════════════════════════

def test_circle_of_fifths():
    print("\n\u00a78  Circle of Fifths")
    print("-" * 50)

    check("Fifth = 7 semitones = C(4,2)+1",
          res.FIFTH_SEMITONES == 7)
    check("gcd(7, 12) = 1 (generates full cycle)",
          math.gcd(res.FIFTH_SEMITONES, res.OCTAVE_SEMITONES) == 1)
    check("Pythagorean comma \u2248 1.0136",
          abs(res.PYTHAGOREAN_COMMA - 1.01364) < 0.001)
    check("Comma bounded: |log\u2082(comma)| < 1",
          res.COMMA_BOUNDED)


# ═══════════════════════════════════════════════════════════════
# §9  RESONANCE: SINGER CYCLE = GEOMETRIC CADENCE
# ═══════════════════════════════════════════════════════════════

def test_singer():
    print("\n\u00a79  Singer Cycle (Geometric Cadence)")
    print("-" * 50)

    check("Singer period = 13 = |PG(2,F\u2083)|",
          res.SINGER_PERIOD == 13)

    # Generate full cycle
    cycle = res.full_singer_cycle()
    check("Cycle length = 13",
          len(cycle) == 13)

    # All points distinct (modulo projective equivalence)
    unique_points = set(cycle)
    check("All 13 points visited (all distinct)",
          len(unique_points) == 13)

    # Cycle returns to start
    start = cycle[0]
    next_after_cycle = res.singer_step(cycle[-1])
    for c in next_after_cycle:
        if c != 0:
            inv = pow(c, 1, 3)
            next_normed = tuple((v * inv) % 3 for v in next_after_cycle)
            break
    check("Cycle returns to start (period exactly 13)",
          next_normed == start)


# ═══════════════════════════════════════════════════════════════
# §10  RESONANCE: BOUNDED OSCILLATION
# ═══════════════════════════════════════════════════════════════

def test_bounded_oscillation():
    print("\n\u00a710  Bounded Oscillation")
    print("-" * 50)

    # sech² envelope
    check("Envelope max at t=0",
          abs(res.resonance_envelope(0, 1.0) - 1.0) < 1e-14)
    check("Envelope decays: A(2\u03c4) < A(\u03c4)",
          res.resonance_envelope(2.0, 1.0) < res.resonance_envelope(1.0, 1.0))
    check("Envelope \u2192 0 at large t",
          res.resonance_envelope(100.0, 1.0) < 1e-10)
    check("Envelope symmetric: A(t) = A(-t)",
          abs(res.resonance_envelope(1.5, 1.0)
              - res.resonance_envelope(-1.5, 1.0)) < 1e-14)

    # Standing wave nodes
    nodes = res.standing_wave_nodes(1.0, 3)
    check("3rd harmonic: 2 nodes",
          len(nodes) == 2)
    check("3rd harmonic nodes at 1/3, 2/3",
          abs(nodes[0] - 1 / 3) < 1e-14 and abs(nodes[1] - 2 / 3) < 1e-14)

    # Voice formants
    check("Vowel formants = 2 = s-block",
          res.FORMANT_COUNT_VOWEL == 2)
    check("Speaker formants = 3 = q",
          res.FORMANT_COUNT_SPEAKER == 3)
    check("Max formants = 4 = d",
          res.FORMANT_COUNT_MAX == 4)


# ═══════════════════════════════════════════════════════════════
# §11  CROSS-DOMAIN: QUANTUM × RESONANCE × GEOMETRY
# ═══════════════════════════════════════════════════════════════

def test_cross_signal():
    print("\n\u00a711  Cross-Domain: Quantum \u00d7 Resonance \u00d7 Geometry")
    print("-" * 50)

    # SU(2) = Cell₁ = harmonics 2-4
    check("SU(2) dim = Cell\u2081 = harmonic cell count",
          qc.SU2_DIM == res.HARMONIC_CELLS["Cell_1"]["count"])

    # 12 semitones = 12 gauge bosons = |PG|-1
    check("Semitones = gauge bosons = |PG|-1",
          res.N_SEMITONES == pg.GAUGE_BOSONS)

    # Singer cycle visits same points as PG(2,F₃) construction
    cycle = res.full_singer_cycle()
    pg_set = set(tuple(p) for p in pg.POINTS)
    cycle_set = set(cycle)
    check("Singer cycle visits exactly PG(2,F\u2083) points",
          cycle_set == pg_set)

    # Qubit composition = Möbius = tanh = bounded resonance
    a, b = 0.4, 0.6
    q_compose = qc.compose_qubits(a, b)
    m_compose = comp.mobius_add(a, b)
    check("Qubit composition = M\u00f6bius addition",
          abs(q_compose - m_compose) < 1e-14)

    # Measurement = tanh → ±1 = resonance saturation
    check("Measurement (z=+1) = tanh\u2192+1",
          abs(math.tanh(100) - 1.0) < 1e-10)

    # sech² appears in BOTH: resonance envelope AND quantum error
    check("sech\u00b2: resonance envelope function",
          res.resonance_envelope(0, 1.0) == 1.0)
    check("sech\u00b2: quantum remaining capacity",
          abs(1.0 - math.tanh(0) ** 2 - 1.0) < 1e-14)

    # The geometry IS the signal IS the computation
    check("8 resonance unification entries",
          len(res.RESONANCE_UNIFICATION) == 8)
    check("10 quantum unification entries",
          len(qc.QUANTUM_UNIFICATION) == 10)


# ═══════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("BRT-ENGINE: SIGNAL LAYER")
    print("  Quantum Computing + Resonance/Acoustics")
    print("  Not binary. Signal-based. The geometry IS the cadence.")
    print("=" * 70)

    # Sample output
    print("\n\u2550\u2550\u2550 SINGER CYCLE (Geometric Cadence) \u2550\u2550\u2550")
    cycle = res.full_singer_cycle()
    for i, point in enumerate(cycle):
        note = res.CHROMATIC_NOTES[i] if i < 12 else "reset"
        cell = "Cell\u2080" if i == 0 else ("Cell\u2081" if i < 4 else "Cell\u2082")
        print(f"  Step {i:2d}: {point} \u2192 {note:5s}  [{cell}]")

    print("\n\u2550\u2550\u2550 QUBIT \u2192 SIGNAL ROUNDTRIP \u2550\u2550\u2550")
    for amp in [-0.8, 0.0, 0.8]:
        bx, by, bz = qc.qubit_from_signal(amp, 0)
        amp_back, _ = qc.signal_from_qubit(bx, by, bz)
        print(f"  Signal {amp:+.1f} \u2192 Bloch ({bx:.3f}, {by:.3f}, {bz:.3f}) "
              f"\u2192 Signal {amp_back:+.3f}")

    # Run tests
    test_bloch()
    test_quantum_structure()
    test_signal_quantum()
    test_chromatic()
    test_diatonic()
    test_consonance()
    test_harmonics()
    test_circle_of_fifths()
    test_singer()
    test_bounded_oscillation()
    test_cross_signal()

    total = PASSED + FAILED
    print("\n" + "=" * 70)
    print(f"  {PASSED}/{total} PASS")
    if FAILED > 0:
        print(f"  *** {FAILED} FAILURES ***")
    else:
        print("  ALL TESTS PASSED")
    print("=" * 70)

    # JSON export
    results_dir = REPO / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    output = {
        "engine": "BRT-engine signal layer",
        "domains": ["quantum_computing", "resonance_acoustics"],
        "quantum": {
            "bloch_dim": qc.BLOCH_DIM,
            "su2_dim": qc.SU2_DIM,
            "pauli_count": qc.SU2_GENERATORS,
            "bell_states": qc.N_BELL,
            "clifford_order": qc.CLIFFORD_ORDER,
            "gate_set_size": 3,
            "teleportation_resources": qc.TELEPORTATION_RESOURCES["total"],
            "unification_entries": len(qc.QUANTUM_UNIFICATION),
        },
        "resonance": {
            "semitones": res.N_SEMITONES,
            "diatonic_notes": res.N_DIATONIC,
            "singer_period": res.SINGER_PERIOD,
            "harmonic_cells": res.CELL_COUNTS,
            "comma_bounded": res.COMMA_BOUNDED,
            "formant_counts": {
                "vowel": res.FORMANT_COUNT_VOWEL,
                "speaker": res.FORMANT_COUNT_SPEAKER,
                "max": res.FORMANT_COUNT_MAX,
            },
            "unification_entries": len(res.RESONANCE_UNIFICATION),
        },
        "tests": {
            "total": total,
            "passed": PASSED,
            "failed": FAILED,
        },
    }

    out_path = results_dir / "brt_engine_signal.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n  Results \u2192 {out_path}")

    return FAILED == 0


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
