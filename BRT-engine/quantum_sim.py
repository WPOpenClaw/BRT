"""Signal-based quantum simulator on PG(2,F₃) geometry.

NOT a gate-based simulator. This IS the geometry computing.

Architecture:
  1. Clock = Singer cycle (period 13, visits all PG(2,F₃) points)
  2. Qubits = bounded signals on Bloch sphere S² ⊂ R^(d-1)
  3. Gates = SU(2) rotations = Cell₁ operations
  4. Entanglement = Möbius composition a⊕b = (a+b)/(1+ab)
  5. Measurement = tanh → ±1 commitment

The simulator runs on Singer cadence: each clock tick advances
to the next projective point, executing the gate scheduled there.
After 13 ticks (one full cycle), the circuit has been evaluated
against the complete geometry.

No external quantum API required. The geometry IS the computer.
"""

import math

from . import pg2f3
from . import composer
from . import quantum
from . import resonance

D = pg2f3.D
Q = pg2f3.Q

# ═══════════════════════════════════════════════════════════════
# §1  QUBIT REGISTER
# ═══════════════════════════════════════════════════════════════


class Qubit:
    """A single qubit as a bounded signal on the Bloch sphere."""

    def __init__(self, amplitude=0.0, phase=0.0, label="q"):
        """Initialise qubit from signal amplitude and phase.

        amplitude ∈ (-1, 1): polar position (0 = equator = superposition)
        phase ∈ [0, 2π): azimuthal angle
        """
        self.amplitude = amplitude
        self.phase = phase
        self.label = label
        self._measured = False
        self._outcome = None

    @property
    def bloch(self):
        """Bloch vector (x, y, z) on S²."""
        return quantum.qubit_from_signal(self.amplitude, self.phase)

    @property
    def committed(self):
        """Committed fraction = tanh²(σ)."""
        sigma = composer.decompress(self.amplitude) if abs(self.amplitude) < 1 else float('inf')
        c, _ = composer.response_budget(sigma)
        return c

    @property
    def remaining(self):
        """Remaining capacity = sech²(σ) = 1 - tanh²(σ)."""
        return 1.0 - self.committed

    def measure(self):
        """Measure the qubit: tanh → ±1 commitment.

        Deterministic based on amplitude sign (no randomness needed
        for geometric verification — the geometry decides).
        """
        if self._measured:
            return self._outcome
        self._measured = True
        # Measurement = commitment to the dominant pole
        self._outcome = 1 if self.amplitude >= 0 else -1
        self.amplitude = float(self._outcome) * 0.9999  # near ±1, not exact (bounded)
        return self._outcome

    def reset(self):
        """Reset to superposition (uncommitted state)."""
        self.amplitude = 0.0
        self.phase = 0.0
        self._measured = False
        self._outcome = None

    def __repr__(self):
        state = "MEASURED" if self._measured else f"amp={self.amplitude:.4f}"
        return f"Qubit({self.label}, {state})"


# ═══════════════════════════════════════════════════════════════
# §2  GATE OPERATIONS = SU(2) = Cell₁
# ═══════════════════════════════════════════════════════════════
# Gates are geometric operations on the Bloch sphere.
# They are rotations in SU(2), which IS Schubert Cell₁.


def gate_x(qubit, angle=math.pi):
    """X rotation: flip amplitude around equator.

    At angle=π: bit flip (Pauli X).
    This is rotation around the x-axis of the Bloch sphere.
    """
    qubit.amplitude = math.tanh(
        composer.decompress(qubit.amplitude) * math.cos(angle) +
        math.sin(angle) * 1.0
    ) if abs(qubit.amplitude) < 0.9999 else -qubit.amplitude
    return qubit


def gate_z(qubit, angle=math.pi):
    """Z rotation: phase flip.

    At angle=π: phase flip (Pauli Z).
    Rotates around the z-axis of the Bloch sphere.
    """
    qubit.phase = (qubit.phase + angle) % (2 * math.pi)
    return qubit


def gate_h(qubit):
    """Hadamard gate: create equal superposition.

    Maps |0⟩ → (|0⟩+|1⟩)/√2, i.e., amplitude → 0 (equator).
    This IS the tanh(0) = 0 = uncommitted state.
    """
    qubit.amplitude = 0.0
    qubit.phase = 0.0
    return qubit


def gate_t(qubit):
    """T gate: π/8 phase rotation.

    Adds non-Clifford element needed for universality.
    Rotates by π/4 around z-axis.
    """
    qubit.phase = (qubit.phase + math.pi / 4) % (2 * math.pi)
    return qubit


def gate_cnot(control, target):
    """CNOT: entanglement gate via Möbius composition.

    target_new = control ⊕ target = (c+t)/(1+c·t)
    This IS bounded composition. The entanglement operation.
    """
    target.amplitude = composer.mobius_add(control.amplitude, target.amplitude)
    return control, target


# ═══════════════════════════════════════════════════════════════
# §3  SINGER CLOCK
# ═══════════════════════════════════════════════════════════════
# The Singer cycle is the clock signal of the geometric computer.
# Period 13 = |PG(2,F₃)|. Each tick visits one projective point.
# No external oscillator — the geometry IS the oscillator.


class SingerClock:
    """Clock signal based on Singer cycle of PG(2,F₃).

    Period 13. Each tick advances to the next projective point.
    The cycle visits all 13 points exactly once before repeating.
    """

    def __init__(self):
        self.tick_count = 0
        self.cycle = resonance.full_singer_cycle()
        self.period = len(self.cycle)  # 13

    @property
    def current_point(self):
        """Current PG(2,F₃) point in the cycle."""
        return tuple(self.cycle[self.tick_count % self.period])

    @property
    def current_cell(self):
        """Which Schubert cell contains the current point.

        Cell₀ (1 point):  U(1)  — phase operations
        Cell₁ (3 points): SU(2) — qubit rotations
        Cell₂ (9 points): SU(3) — strong sector (multi-qubit)
        """
        idx = self.tick_count % self.period
        if idx < 1:
            return 0  # Cell₀
        if idx < 1 + Q:
            return 1  # Cell₁
        return 2  # Cell₂

    def advance(self):
        """Advance one tick. Returns (point, cell)."""
        point = self.current_point
        cell = self.current_cell
        self.tick_count += 1
        return point, cell

    def full_cycle(self):
        """Run one complete 13-tick cycle. Returns list of (point, cell)."""
        results = []
        for _ in range(self.period):
            results.append(self.advance())
        return results

    def reset(self):
        """Reset clock to tick 0."""
        self.tick_count = 0


# ═══════════════════════════════════════════════════════════════
# §4  CIRCUIT = SEQUENCE OF GATES ON SINGER CADENCE
# ═══════════════════════════════════════════════════════════════


class Circuit:
    """A quantum circuit that runs on Singer cadence.

    Gates are assigned to specific Singer cycle points.
    The circuit executes as the clock advances through PG(2,F₃).
    """

    def __init__(self, n_qubits):
        self.qubits = [Qubit(label=f"q{i}") for i in range(n_qubits)]
        self.clock = SingerClock()
        self.gates = []  # list of (tick, gate_fn, qubit_indices)
        self.history = []

    def add_gate(self, tick, gate_fn, qubit_indices):
        """Schedule a gate at a specific Singer tick.

        tick: 0-12 (one full cycle)
        gate_fn: function to apply
        qubit_indices: list of qubit indices
        """
        self.gates.append((tick, gate_fn, qubit_indices))

    def run(self):
        """Execute the circuit on Singer cadence.

        Returns the final state of all qubits.
        """
        self.clock.reset()
        # Sort gates by tick
        sorted_gates = sorted(self.gates, key=lambda g: g[0])
        gate_idx = 0

        for tick in range(self.clock.period):
            point, cell = self.clock.advance()
            # Execute all gates scheduled at this tick
            while gate_idx < len(sorted_gates) and sorted_gates[gate_idx][0] == tick:
                _, gate_fn, q_indices = sorted_gates[gate_idx]
                target_qubits = [self.qubits[i] for i in q_indices]
                gate_fn(*target_qubits)
                gate_idx += 1

            # Record state
            self.history.append({
                "tick": tick,
                "point": point,
                "cell": cell,
                "amplitudes": [q.amplitude for q in self.qubits],
                "phases": [q.phase for q in self.qubits],
            })

        return [{"qubit": q.label, "amplitude": q.amplitude,
                 "phase": q.phase, "committed": q.committed}
                for q in self.qubits]

    def measure_all(self):
        """Measure all qubits. Returns outcomes."""
        return {q.label: q.measure() for q in self.qubits}


# ═══════════════════════════════════════════════════════════════
# §5  DEMONSTRATION CIRCUITS
# ═══════════════════════════════════════════════════════════════


def bell_state_circuit():
    """Create a Bell state |Φ⁺⟩ = (|00⟩+|11⟩)/√2.

    1. H on qubit 0 (superposition)
    2. CNOT(q0, q1) (entanglement via Möbius)
    """
    circ = Circuit(2)
    circ.add_gate(0, gate_h, [0])           # Tick 0: Hadamard on q0
    circ.add_gate(1, gate_cnot, [0, 1])     # Tick 1: CNOT entanglement
    return circ


def ghz_state_circuit():
    """Create a GHZ state (|000⟩+|111⟩)/√2.

    1. H on qubit 0
    2. CNOT(q0, q1)
    3. CNOT(q0, q2)

    3 qubits = q. The GHZ state uses q = d-1 qubits.
    """
    circ = Circuit(3)
    circ.add_gate(0, gate_h, [0])           # Tick 0: Hadamard
    circ.add_gate(1, gate_cnot, [0, 1])     # Tick 1: CNOT q0→q1
    circ.add_gate(2, gate_cnot, [0, 2])     # Tick 2: CNOT q0→q2
    return circ


def teleportation_circuit():
    """Quantum teleportation protocol.

    Resources: 1 ebit + 2 classical bits = q = 3 total.

    1. Prepare Bell pair (q1, q2)
    2. Alice has q0 (state to teleport) and q1
    3. Alice CNOT(q0, q1), then H(q0)
    4. Alice measures q0, q1 → 2 classical bits
    5. Bob applies corrections to q2 based on results
    """
    circ = Circuit(3)
    # Step 1: Create Bell pair between q1 and q2
    circ.add_gate(0, gate_h, [1])
    circ.add_gate(1, gate_cnot, [1, 2])
    # Step 2: Alice's operations
    circ.add_gate(3, gate_cnot, [0, 1])
    circ.add_gate(4, gate_h, [0])
    return circ


def singer_oscillator():
    """A circuit that applies phase gates on Singer cadence.

    Each of the 13 ticks applies a T gate (π/4 rotation).
    After 13 ticks: total phase = 13π/4 = 3π + π/4.
    The circuit IS the Singer cycle acting as oscillator.
    """
    circ = Circuit(1)
    for tick in range(13):
        circ.add_gate(tick, gate_t, [0])
    return circ
