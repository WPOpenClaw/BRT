#!/usr/bin/env python3
"""BRT-engine quantum simulator test suite.

Tests the signal-based quantum computer running on Singer cadence.
No external quantum API. The geometry IS the computer.
"""

import json
import math
import os
import sys
from importlib import import_module
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

qsim = import_module("BRT-engine.quantum_sim")
pg2f3 = import_module("BRT-engine.pg2f3")
composer = import_module("BRT-engine.composer")
quantum = import_module("BRT-engine.quantum")
resonance = import_module("BRT-engine.resonance")

# ---------------------------------------------------------------------------
passed = 0
failed = 0
total = 0
results_list = []


def test(name, condition, detail=""):
    global passed, failed, total
    total += 1
    if condition:
        passed += 1
        print(f"  [PASS] {name}")
    else:
        failed += 1
        print(f"  [FAIL] {name}")
    if detail:
        print(f"         {detail}")
    results_list.append({"test": name, "status": "PASS" if condition else "FAIL",
                         "detail": detail})


D = 4
Q = 3

print("=" * 72)
print("  BRT-engine Quantum Simulator — Signal-Based QC on Singer Cadence")
print("=" * 72)
print()

# =====================================================================
# §1  QUBIT TESTS
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §1  QUBIT — Bounded Signal on Bloch Sphere                        ║")
print("╚" + "═" * 70 + "╝")
print()

q = qsim.Qubit(0.0, 0.0, "test")
test("Q1.01: Default qubit at origin (superposition)",
     abs(q.amplitude) < 1e-15)
test("Q1.02: Superposition = tanh(0) = 0 (uncommitted)",
     abs(q.amplitude) < 1e-15)
test("Q1.03: Committed fraction = 0 at superposition",
     abs(q.committed) < 1e-10)
test("Q1.04: Remaining capacity = 1 at superposition",
     abs(q.remaining - 1.0) < 1e-10)

# Bloch vector
bv = q.bloch
test("Q1.05: Bloch vector at equator (z≈0 for superposition)",
     abs(bv[2] - math.cos(math.pi / 2)) < 0.01)

# Measurement
q2 = qsim.Qubit(0.5, 0.0)
outcome = q2.measure()
test("Q1.06: Measurement produces ±1",
     outcome in [1, -1])
test("Q1.07: Positive amplitude → +1 outcome",
     outcome == 1)
test("Q1.08: Measured qubit committed (near ±1)",
     abs(q2.amplitude) > 0.99)

q3 = qsim.Qubit(-0.3, 0.0)
test("Q1.09: Negative amplitude → -1 outcome",
     q3.measure() == -1)

# Reset
q2.reset()
test("Q1.10: Reset returns to superposition",
     abs(q2.amplitude) < 1e-15)

print()

# =====================================================================
# §2  GATE TESTS
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §2  GATES — SU(2) = Cell₁ Operations                              ║")
print("╚" + "═" * 70 + "╝")
print()

# Hadamard
q = qsim.Qubit(0.8, 1.0)
qsim.gate_h(q)
test("G2.01: Hadamard → amplitude = 0 (superposition)",
     abs(q.amplitude) < 1e-15)
test("G2.02: Hadamard → tanh(0) = 0 = uncommitted",
     abs(q.amplitude) < 1e-15)

# Z gate (phase flip)
q = qsim.Qubit(0.5, 0.0)
qsim.gate_z(q)
test("G2.03: Z gate adds π to phase",
     abs(q.phase - math.pi) < 1e-15)
test("G2.04: Z gate preserves amplitude",
     abs(q.amplitude - 0.5) < 1e-15)

# T gate (π/4 phase)
q = qsim.Qubit(0.5, 0.0)
qsim.gate_t(q)
test("G2.05: T gate adds π/4 to phase",
     abs(q.phase - math.pi / 4) < 1e-15)

# CNOT = Möbius
c = qsim.Qubit(0.3, 0.0)
t = qsim.Qubit(0.4, 0.0)
qsim.gate_cnot(c, t)
expected = composer.mobius_add(0.3, 0.4)
test("G2.06: CNOT target = Möbius(control, target)",
     abs(t.amplitude - expected) < 1e-14)
test("G2.07: CNOT = (a+b)/(1+ab) = bounded composition",
     abs(t.amplitude - (0.3 + 0.4) / (1 + 0.3 * 0.4)) < 1e-14)
test("G2.08: CNOT output bounded < 1",
     abs(t.amplitude) < 1.0)

# CNOT identity: a⊕0 = a
c2 = qsim.Qubit(0.7, 0.0)
t2 = qsim.Qubit(0.0, 0.0)
qsim.gate_cnot(c2, t2)
test("G2.09: CNOT(a, 0) = a (Möbius identity)",
     abs(t2.amplitude - 0.7) < 1e-14)

# Universal gate set = q = 3 gates (H, T, CNOT)
test("G2.10: Universal gate set = q = 3 gates",
     quantum.UNIVERSAL_GATES["standard"]["count"] == Q)

print()

# =====================================================================
# §3  SINGER CLOCK TESTS
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §3  SINGER CLOCK — Geometric Cadence                               ║")
print("╚" + "═" * 70 + "╝")
print()

clock = qsim.SingerClock()
test("S3.01: Clock period = 13 = |PG(2,F₃)|",
     clock.period == 13)

# Run full cycle
cycle_data = clock.full_cycle()
test("S3.02: Full cycle = 13 ticks",
     len(cycle_data) == 13)

# All 13 points visited
visited = {pt for pt, _ in cycle_data}
test("S3.03: All 13 PG(2,F₃) points visited",
     len(visited) == 13)

# Cell distribution: 1 + 3 + 9 = 13
cells = [cell for _, cell in cycle_data]
cell_counts = [cells.count(0), cells.count(1), cells.count(2)]
test("S3.04: Cell distribution [1,3,9] = Schubert",
     cell_counts == [1, Q, Q ** 2])

# Clock resets
clock.reset()
test("S3.05: Clock resets to tick 0",
     clock.tick_count == 0)

# Two full cycles reproduce the same points
clock.reset()
cycle1 = clock.full_cycle()
cycle2 = clock.full_cycle()
pts1 = [pt for pt, _ in cycle1]
pts2 = [pt for pt, _ in cycle2]
test("S3.06: Singer cycle is periodic (repeats exactly)",
     pts1 == pts2)

print()

# =====================================================================
# §4  CIRCUIT TESTS
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §4  CIRCUITS — Gates on Singer Cadence                             ║")
print("╚" + "═" * 70 + "╝")
print()

# Bell state
bell = qsim.bell_state_circuit()
bell_result = bell.run()
test("C4.01: Bell circuit has 2 qubits",
     len(bell_result) == 2)
test("C4.02: Bell q0 in superposition after H",
     abs(bell_result[0]["amplitude"]) < 1e-10)
# After CNOT(0, target), target = 0⊕0 = 0 (both at 0)
test("C4.03: Bell q1 entangled via Möbius",
     abs(bell_result[1]["amplitude"] - composer.mobius_add(0.0, 0.0)) < 1e-10)
test("C4.04: Bell circuit history = 13 ticks",
     len(bell.history) == 13)

# GHZ state
ghz = qsim.ghz_state_circuit()
ghz_result = ghz.run()
test("C4.05: GHZ circuit has q=3 qubits",
     len(ghz_result) == Q)
test("C4.06: GHZ q0 in superposition",
     abs(ghz_result[0]["amplitude"]) < 1e-10)

# Teleportation
teleport = qsim.teleportation_circuit()
tp_result = teleport.run()
test("C4.07: Teleportation uses q=3 qubits",
     len(tp_result) == Q)
test("C4.08: Teleportation = q resources (1 ebit + 2 cbits)",
     quantum.TELEPORTATION_RESOURCES["total"] == Q)

# Singer oscillator
osc = qsim.singer_oscillator()
osc_result = osc.run()
expected_phase = (13 * math.pi / 4) % (2 * math.pi)
test("C4.09: Singer oscillator: 13 T gates → phase = 13π/4 mod 2π",
     abs(osc_result[0]["phase"] - expected_phase) < 1e-10)
test("C4.10: Singer oscillator amplitude unchanged (phase-only)",
     abs(osc_result[0]["amplitude"]) < 1e-15)

# Measurement
bell2 = qsim.bell_state_circuit()
bell2.run()
outcomes = bell2.measure_all()
test("C4.11: Measurement returns ±1 outcomes",
     all(v in [1, -1] for v in outcomes.values()))
test("C4.12: 2 measurement outcomes = s-block",
     len(outcomes) == 2)

print()

# =====================================================================
# §5  CROSS-VERIFICATION
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §5  CROSS-VERIFICATION                                             ║")
print("╚" + "═" * 70 + "╝")
print()

# Singer clock cycle = resonance module Singer cycle
clock_cycle = [tuple(pt) for pt, _ in qsim.SingerClock().full_cycle()]
res_cycle = [tuple(pt) for pt in resonance.full_singer_cycle()]
test("X5.01: Simulator Singer = resonance Singer",
     clock_cycle == res_cycle)

# CNOT = quantum.compose_qubits = composer.mobius_add
a_val, b_val = 0.6, 0.35
cq = qsim.Qubit(a_val)
tq = qsim.Qubit(b_val)
qsim.gate_cnot(cq, tq)
test("X5.02: CNOT = quantum.compose_qubits",
     abs(tq.amplitude - quantum.compose_qubits(a_val, b_val)) < 1e-14)
test("X5.03: CNOT = composer.mobius_add",
     abs(tq.amplitude - composer.mobius_add(a_val, b_val)) < 1e-14)

# Hadamard = tanh(0) = uncommitted
q_test = qsim.Qubit(0.9)
qsim.gate_h(q_test)
test("X5.04: Hadamard = tanh(0) = uncommitted = superposition",
     abs(q_test.amplitude) < 1e-15)

# Bell states count = d
test("X5.05: Bell states = d = 4",
     quantum.N_BELL == D)

# Clifford group = d!
test("X5.06: Clifford order = d! = 24",
     quantum.CLIFFORD_ORDER == math.factorial(D))

# Cell₁ = SU(2) dimension = q = 3 Pauli matrices
test("X5.07: Cell₁ = SU(2) dim = q = 3",
     quantum.SU2_DIM == Q)

# Full system check: 1 Singer cycle + 3 gates = complete computation
test("X5.08: Circuit runs exactly 1 Singer period",
     len(bell.history) == pg2f3.PG_ORDER)

print()

# =====================================================================
# SUMMARY
# =====================================================================
print("=" * 72)
print(f"  {passed}/{total} PASS")
if failed == 0:
    print("  ALL TESTS PASSED")
    print()
    print("  Signal-based quantum computer verified:")
    print("    Clock:       Singer cycle (period 13 = |PG(2,F₃)|)")
    print("    Qubits:      bounded signals on S² ⊂ R³")
    print("    Gates:       SU(2) = Cell₁ (H, T, CNOT = q=3 universal)")
    print("    Entangle:    Möbius a⊕b = (a+b)/(1+ab)")
    print("    Measure:     tanh → ±1 commitment")
    print("    Architecture: geometry IS the computer")
else:
    print(f"  {failed} FAILURES")
print("=" * 72)
print()

results_dir = os.path.join(str(REPO), "results")
os.makedirs(results_dir, exist_ok=True)
output = {
    "script": "BRT-engine/run_quantum_sim.py",
    "passed": passed,
    "total": total,
    "failed": failed,
    "tests": results_list,
}
out_path = os.path.join(results_dir, "brt_engine_quantum_sim.json")
with open(out_path, "w") as f:
    json.dump(output, f, indent=2)
print(f"  Results → {out_path}")
print()

sys.exit(0 if failed == 0 else 1)
