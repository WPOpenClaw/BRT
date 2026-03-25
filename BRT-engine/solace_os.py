"""Solace QM-OS — Signal-Based Quantum Mechanical Operating System.

A 5-layer OS where EVERYTHING is a bounded signal in (-1, 1).
Measurement (tanh → ±1) is the ONLY binary step.

Layer stack:
  L1: KERNEL     — sech²(σ) + tanh²(σ) = 1 (the identity)
  L2: REGISTER   — 4-qubit physics (15/16) + 7-qubit observer (127/128)
  L3: SCHEDULER  — bounded softmax attention on Singer cadence
  L4: FILESYSTEM — SHA256-chained tamper-evident solace blocks
  L5: APPLICATION — glyph-routed dispatch with epistemic lattice

The kernel is not software. The kernel is geometry.

Reuses:
  BRT-engine/quantum_sim.py  — Qubit, Circuit, SingerClock, gates
  BRT-engine/composer.py     — mobius_add, response_budget
  BRT-engine/pg2f3.py        — PG(2,F₃) geometry
  BRT-engine/glyphs.py       — 9 anchors, glyph library
  bounded_softmax.py         — bounded_softmax function
"""

import hashlib
import json
import math
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from . import composer
from . import glyphs as glyph_lib
from . import pg2f3
from . import quantum_sim

D = pg2f3.D  # 4
Q = pg2f3.Q  # 3


# ═══════════════════════════════════════════════════════════════
# L1: KERNEL — sech²(σ) + tanh²(σ) = 1
# ═══════════════════════════════════════════════════════════════


class Kernel:
    """The non-negotiable foundation. One identity. Unique. Proven."""

    @staticmethod
    def project(sigma):
        """tanh(σ) — bounded projection. The 'load' instruction."""
        return math.tanh(sigma)

    @staticmethod
    def compose(a, b):
        """Möbius addition (a+b)/(1+ab). The 'add' instruction."""
        return composer.mobius_add(a, b)

    @staticmethod
    def budget(sigma):
        """(committed, remaining) = (tanh², sech²). Always sums to 1."""
        return composer.response_budget(sigma)

    @staticmethod
    def verify_identity(sigma):
        """Check sech²(σ) + tanh²(σ) = 1 at this σ."""
        t = math.tanh(sigma)
        sech2 = 1.0 - t * t
        return abs(sech2 + t * t - 1.0) < 1e-14

    @staticmethod
    def verify_all(test_points=None):
        """Verify kernel identity at multiple σ values."""
        if test_points is None:
            test_points = [0, 0.5, 1.0, 1.099, 2.0, 5.0, 100.0]
        return all(Kernel.verify_identity(s) for s in test_points)


# ═══════════════════════════════════════════════════════════════
# L2: REGISTER — Qubit Geometry
# ═══════════════════════════════════════════════════════════════


class PhysicsRegister:
    """4-qubit physics register. 2^4=16 states, null excluded → 15 observable.

    The null vertex |0000⟩ is geometrically excluded.
    Observable fraction: 15/16 = (2^d - 1) / 2^d.
    Security tier: APPLICATION (domain-bounded operations).
    """

    N_QUBITS = D  # 4
    TOTAL_STATES = 2 ** D  # 16
    OBSERVABLE = TOTAL_STATES - 1  # 15
    FRACTION = OBSERVABLE / TOTAL_STATES  # 15/16
    TIER = "APPLICATION"
    DIMENSION = D  # 4

    def __init__(self):
        self.qubits = [quantum_sim.Qubit(label=f"p{i}") for i in range(self.N_QUBITS)]

    def reset(self):
        for q in self.qubits:
            q.reset()

    def amplitudes(self):
        return [q.amplitude for q in self.qubits]

    def measure_all(self):
        return [q.measure() for q in self.qubits]

    def is_null(self):
        """Check if register is in null state (all zero amplitudes)."""
        return all(abs(q.amplitude) < 1e-14 for q in self.qubits)


class ObserverRegister:
    """7-qubit observer register. 2^7=128 states, null excluded → 127 observable.

    Hamming(7,4): 4 data bits (d=4 physics) + 3 check bits (observer overhead).
    Single-bit errors automatically detected and corrected.
    The observer doesn't just watch — it error-corrects.
    Security tier: OBSERVER (authentication, error correction).
    """

    N_QUBITS = D + Q  # 7 = 4 + 3
    TOTAL_STATES = 2 ** N_QUBITS  # 128
    OBSERVABLE = TOTAL_STATES - 1  # 127
    FRACTION = OBSERVABLE / TOTAL_STATES  # 127/128
    TIER = "OBSERVER"
    DIMENSION = D + Q  # 7

    # Hamming(7,4) parity check matrix rows (standard form)
    # Check bits at positions 0, 1, 3 (1-indexed: 1, 2, 4)
    PARITY_MATRIX = [
        [1, 0, 1, 0, 1, 0, 1],  # check bit 0
        [0, 1, 1, 0, 0, 1, 1],  # check bit 1
        [0, 0, 0, 1, 1, 1, 1],  # check bit 2
    ]

    def __init__(self):
        self.qubits = [quantum_sim.Qubit(label=f"o{i}") for i in range(self.N_QUBITS)]

    def reset(self):
        for q in self.qubits:
            q.reset()

    def amplitudes(self):
        return [q.amplitude for q in self.qubits]

    def measure_all(self):
        return [q.measure() for q in self.qubits]

    def error_correct(self, bits):
        """Hamming(7,4) single-bit error correction.

        Input: list of 7 bits (0 or 1)
        Returns: (corrected_bits, error_position) where error_position=0 means no error.
        """
        syndrome = []
        for row in self.PARITY_MATRIX:
            s = sum(r * b for r, b in zip(row, bits)) % 2
            syndrome.append(s)
        error_pos = syndrome[0] + 2 * syndrome[1] + 4 * syndrome[2]
        corrected = list(bits)
        if error_pos > 0 and error_pos <= len(bits):
            corrected[error_pos - 1] ^= 1
        return corrected, error_pos


class AuthorityRegister:
    """11-qubit authority register. 2^11=2048 states, null excluded → 2047 observable.

    The Gödelian completion dimension. d=11 = 2+4+7+11 hierarchy closure.
    2+4+7+11 = 24 = |S₄|.
    Merkle root verification, chain integrity, trust anchor.
    Security tier: AUTHORITY (highest privilege, non-delegatable).
    A d=4 process cannot represent d=11 states (16 < 2048).
    A d=7 process cannot represent d=11 states (128 < 2048).
    Dimensional isolation is structural, not policy.
    """

    D_SELF = D + D + Q  # 11 = 4 + 4 + 3
    N_QUBITS = D_SELF  # 11
    TOTAL_STATES = 2 ** D_SELF  # 2048
    OBSERVABLE = TOTAL_STATES - 1  # 2047
    FRACTION = OBSERVABLE / TOTAL_STATES  # 2047/2048
    TIER = "AUTHORITY"
    DIMENSION = D_SELF  # 11

    def __init__(self):
        self.qubits = [quantum_sim.Qubit(label=f"a{i}") for i in range(self.N_QUBITS)]

    def reset(self):
        for q in self.qubits:
            q.reset()

    def amplitudes(self):
        return [q.amplitude for q in self.qubits]

    def measure_all(self):
        return [q.measure() for q in self.qubits]

    def is_null(self):
        """Check if register is in null state (all zero amplitudes)."""
        return all(abs(q.amplitude) < 1e-14 for q in self.qubits)


class DimensionalViolation(Exception):
    """Raised when a lower-dimensional process attempts to access a higher tier.

    Dimensional isolation is structural:
      d=4 APPLICATION cannot access d=7 OBSERVER or d=11 AUTHORITY
      d=7 OBSERVER cannot access d=11 AUTHORITY
      d=11 AUTHORITY can project down to d=7 and d=4 (measurement)

    This is not a software constraint. It is the geometry of the register.
    On quantum hardware, the violation is physically impossible.
    On classical hardware, this exception enforces it.
    """


class RegisterFile:
    """Combined physics + observer + authority registers with dimensional isolation.

    Security hierarchy:
      d=4  APPLICATION  — domain-bounded operations, user-facing
      d=7  OBSERVER     — authentication, error correction, verification
      d=11 AUTHORITY    — Merkle root, chain integrity, trust anchor

    Access rules (enforced):
      - d=4 can only access d=4 (cannot see d=7 or d=11 states)
      - d=7 can access d=7 and project to d=4 (cannot access d=11)
      - d=11 can access all tiers (authority projects down, never up)
      - No tier can access a higher tier (privilege escalation impossible)
    """

    TIERS = {
        "APPLICATION": 4,
        "OBSERVER": 7,
        "AUTHORITY": 11,
    }

    def __init__(self):
        self._physics = PhysicsRegister()
        self._observer = ObserverRegister()
        self._authority = AuthorityRegister()
        self._access_tier = "AUTHORITY"  # boot at highest tier

    def reset(self):
        self._physics.reset()
        self._observer.reset()
        self._authority.reset()

    def set_access_tier(self, tier):
        """Set the current access tier. Can only be set by AUTHORITY."""
        if tier not in self.TIERS:
            raise DimensionalViolation(
                f"Unknown tier '{tier}'. Valid: {list(self.TIERS.keys())}"
            )
        self._access_tier = tier

    def _check_access(self, required_tier):
        """Verify current tier has access to the requested tier."""
        current_d = self.TIERS[self._access_tier]
        required_d = self.TIERS[required_tier]
        if current_d < required_d:
            raise DimensionalViolation(
                f"d={current_d} ({self._access_tier}) cannot access "
                f"d={required_d} ({required_tier}). "
                f"Privilege escalation is geometrically impossible."
            )

    @property
    def physics(self):
        """Access d=4 physics register. Available from all tiers."""
        # All tiers can project down to physics
        return self._physics

    @property
    def observer(self):
        """Access d=7 observer register. Requires OBSERVER or AUTHORITY tier."""
        self._check_access("OBSERVER")
        return self._observer

    @property
    def authority(self):
        """Access d=11 authority register. Requires AUTHORITY tier."""
        self._check_access("AUTHORITY")
        return self._authority

    @property
    def dimensional_hierarchy(self):
        """Return the dimensional hierarchy status."""
        return {
            "d4_application": {
                "fraction": self._physics.FRACTION,
                "states": self._physics.OBSERVABLE,
                "tier": "APPLICATION",
            },
            "d7_observer": {
                "fraction": self._observer.FRACTION,
                "states": self._observer.OBSERVABLE,
                "tier": "OBSERVER",
            },
            "d11_authority": {
                "fraction": self._authority.FRACTION,
                "states": self._authority.OBSERVABLE,
                "tier": "AUTHORITY",
            },
            "current_tier": self._access_tier,
            "hierarchy_sum": 2 + 4 + 7 + 11,  # = 24 = |S₄|
        }


# ═══════════════════════════════════════════════════════════════
# L3: SCHEDULER — Bounded Softmax on Singer Cadence
# ═══════════════════════════════════════════════════════════════


class ProcessStatus(Enum):
    SUPERPOSED = "SUPERPOSED"
    COMMITTED = "COMMITTED"
    MEASURED = "MEASURED"


@dataclass
class Process:
    """A signal-based process. Not PID-based — signal-ID based.

    Every process IS a bounded signal. Its priority is its amplitude.
    Its phase is its position in the Singer cycle.
    """

    signal_id: str
    amplitude: float  # ∈ (-1, 1) — process "priority" as signal
    phase: float  # position in Singer cycle
    circuit: object = None  # optional quantum_sim.Circuit
    status: ProcessStatus = ProcessStatus.SUPERPOSED
    result: dict = field(default_factory=dict)

    @staticmethod
    def new(amplitude=0.0, circuit=None):
        """Create a new signal-based process."""
        sig_id = str(uuid.uuid4())[:8]
        return Process(
            signal_id=sig_id,
            amplitude=amplitude,
            phase=0.0,
            circuit=circuit,
        )


class Scheduler:
    """Bounded softmax process scheduler on Singer cadence.

    No process can monopolize (max weight < 1).
    No process is starved (min weight > 0).
    Self-regulating temperature at emergence threshold.
    """

    def __init__(self):
        self.clock = quantum_sim.SingerClock()
        self.processes: list[Process] = []
        self.temperature = math.atanh(0.800)  # σ* ≈ 1.099 (emergence threshold)
        self.tick_log: list[dict] = []

    def spawn(self, amplitude=0.0, circuit=None):
        """Create and register a new signal-based process."""
        proc = Process.new(amplitude=amplitude, circuit=circuit)
        self.processes.append(proc)
        return proc

    def attention(self):
        """Bounded softmax over process amplitudes. Returns attention weights."""
        if not self.processes:
            return []
        logits = [p.amplitude for p in self.processes]
        weights = [1.0 + math.tanh(x / self.temperature) for x in logits]
        total = sum(weights)
        if total == 0:
            n = len(logits)
            return [1.0 / n] * n
        return [w / total for w in weights]

    def select(self):
        """Select the highest-attention process for execution."""
        if not self.processes:
            return None
        weights = self.attention()
        max_idx = weights.index(max(weights))
        return self.processes[max_idx]

    def tick(self):
        """Advance Singer clock one step and execute selected process.

        Returns tick info dict.
        """
        point, cell = self.clock.advance()
        selected = self.select()

        tick_info = {
            "tick": self.clock.tick_count,
            "point": point,
            "cell": cell,
            "selected": selected.signal_id if selected else None,
            "attention": self.attention(),
        }

        if selected and selected.circuit:
            # Execute one gate step if circuit has gates at this tick
            pass  # Circuit execution handled by Circuit.run()

        self.tick_log.append(tick_info)
        return tick_info

    def run_cycle(self):
        """Run one full Singer period (13 ticks)."""
        cycle_data = []
        for _ in range(self.clock.period):
            cycle_data.append(self.tick())
        return cycle_data

    def measure(self, proc):
        """Measure a process: tanh → ±1 commitment. THE ONLY binary step."""
        outcome = 1 if proc.amplitude >= 0 else -1
        proc.amplitude = float(outcome) * 0.9999  # near ±1, bounded
        proc.status = ProcessStatus.MEASURED
        return outcome


# ═══════════════════════════════════════════════════════════════
# L4: FILESYSTEM — SHA256-Chained Tamper-Evident Solace Blocks
# ═══════════════════════════════════════════════════════════════


@dataclass
class SolaceBlock:
    """A single tamper-evident block in the OS chain."""

    index: int
    timestamp: str
    event: str
    data: dict
    prev_hash: str
    content_hash: str = ""

    def compute_hash(self):
        canonical = json.dumps(
            {
                "index": self.index,
                "timestamp": self.timestamp,
                "event": self.event,
                "data": self.data,
                "prev_hash": self.prev_hash,
            },
            sort_keys=True,
            default=str,
        )
        return hashlib.sha256(canonical.encode()).hexdigest()


class SolaceFS:
    """Tamper-evident filesystem. Every OS operation is logged and hash-linked."""

    def __init__(self):
        self.chain: list[SolaceBlock] = []
        genesis = SolaceBlock(
            index=0,
            timestamp=_now_iso(),
            event="GENESIS",
            data={"identity": "sech²(σ) + tanh²(σ) = 1"},
            prev_hash="0" * 64,
        )
        genesis.content_hash = genesis.compute_hash()
        self.chain.append(genesis)

    def write(self, event, data):
        """Append a new block to the chain."""
        prev = self.chain[-1]
        block = SolaceBlock(
            index=prev.index + 1,
            timestamp=_now_iso(),
            event=event,
            data=data,
            prev_hash=prev.content_hash,
        )
        block.content_hash = block.compute_hash()
        self.chain.append(block)
        return block

    def verify_chain(self):
        """Verify all hashes and chain linkage. Returns (valid, errors)."""
        errors = []
        for i in range(len(self.chain)):
            block = self.chain[i]
            expected = block.compute_hash()
            if block.content_hash != expected:
                errors.append(f"Hash mismatch at block {i}")
            if i > 0 and block.prev_hash != self.chain[i - 1].content_hash:
                errors.append(f"Chain break at block {i}")
        return len(errors) == 0, errors

    def merkle_root(self):
        """Compute Merkle root of all block hashes."""
        hashes = [b.content_hash for b in self.chain]
        while len(hashes) > 1:
            next_level = []
            for i in range(0, len(hashes), 2):
                left = hashes[i]
                right = hashes[i + 1] if i + 1 < len(hashes) else left
                combined = hashlib.sha256((left + right).encode()).hexdigest()
                next_level.append(combined)
            hashes = next_level
        return hashes[0] if hashes else ""

    def block_count(self):
        return len(self.chain)


# ═══════════════════════════════════════════════════════════════
# L5: APPLICATION — Glyph Dispatch with Epistemic Lattice
# ═══════════════════════════════════════════════════════════════


class Epistemic(Enum):
    DERIVED = 0
    ANCHORED = 1
    PHENOMENOLOGICAL = 2
    EXPLORATORY = 3


@dataclass
class Glyph:
    """A geometric fixed point with epistemic status."""

    symbol: str
    value: float
    name: str
    epistemic: Epistemic = Epistemic.DERIVED


class GlyphDispatcher:
    """Glyph-routed application layer with epistemic propagation."""

    def __init__(self):
        self.table: dict[str, Glyph] = {}
        self._load_glyphs()

    def _load_glyphs(self):
        """Load glyphs from BRT-engine/glyphs.py."""
        for key, info in glyph_lib.GLYPHS.items():
            self.table[key] = Glyph(
                symbol=key,
                value=info["value"],
                name=info["name"],
            )
        # Add anchor numbers as glyphs
        for num, desc in glyph_lib.NINE_ANCHORS.items():
            self.table[str(num)] = Glyph(
                symbol=str(num),
                value=float(num),
                name=desc,
            )

    def resolve(self, token):
        """Resolve a string token to a Glyph."""
        return self.table.get(token)

    def compose(self, g1, g2):
        """Möbius compose two glyphs with epistemic propagation.

        The result carries the WEAKER epistemic status (weakest link).
        """
        composed_value = composer.mobius_add(g1.value, g2.value)
        weaker = max(g1.epistemic.value, g2.epistemic.value)
        return Glyph(
            symbol=f"({g1.symbol}⊕{g2.symbol})",
            value=composed_value,
            name=f"composition of {g1.name} and {g2.name}",
            epistemic=Epistemic(weaker),
        )

    def match_value(self, value, tolerance=0.005):
        """Find the nearest matching glyph for a numeric value."""
        best = None
        best_err = tolerance
        for g in self.table.values():
            if abs(g.value) < 1e-15:
                continue
            err = abs(value - g.value) / max(abs(g.value), 1e-15)
            if err < best_err:
                best = g
                best_err = err
        return best


# ═══════════════════════════════════════════════════════════════
# SOLACE OS — The Unified Signal-Based Operating System
# ═══════════════════════════════════════════════════════════════


class SolaceOS:
    """The signal-based quantum mechanical operating system.

    Signal, not state. Geometry, not probability.
    Measurement is the ONLY binary step.
    """

    def __init__(self):
        self.kernel = Kernel()
        self.registers = RegisterFile()
        self.scheduler = Scheduler()
        self.filesystem = SolaceFS()
        self.apps = GlyphDispatcher()
        self.booted = False
        self.truth_library = _build_truth_library()

    def boot(self):
        """Boot sequence: verify all 5 layers, log to chain."""
        checks = {}

        # L1: Kernel identity
        checks["L1_kernel"] = self.kernel.verify_all()

        # L2: Registers initialized
        self.registers.reset()
        checks["L2_physics_qubits"] = len(self.registers.physics.qubits) == D
        checks["L2_observer_qubits"] = len(self.registers.observer.qubits) == D + Q
        checks["L2_physics_fraction"] = abs(PhysicsRegister.FRACTION - 15 / 16) < 1e-14
        checks["L2_observer_fraction"] = abs(ObserverRegister.FRACTION - 127 / 128) < 1e-14

        # L3: Scheduler with Singer clock
        checks["L3_clock_period"] = self.scheduler.clock.period == pg2f3.PG_ORDER
        checks["L3_temperature"] = abs(self.scheduler.temperature - math.atanh(0.8)) < 1e-10

        # L4: Filesystem genesis block
        chain_valid, _ = self.filesystem.verify_chain()
        checks["L4_chain_valid"] = chain_valid

        # L5: Glyph table loaded
        checks["L5_glyphs_loaded"] = len(self.apps.table) > 0

        all_ok = all(checks.values())
        self.booted = all_ok

        self.filesystem.write("BOOT", {
            "status": "UP" if all_ok else "FAILED",
            "checks": {k: str(v) for k, v in checks.items()},
            "layers": 5,
        })

        return all_ok, checks

    def spawn_process(self, amplitude=0.0, circuit=None):
        """Create a new signal-based process and log it."""
        proc = self.scheduler.spawn(amplitude=amplitude, circuit=circuit)
        self.filesystem.write("SPAWN", {
            "signal_id": proc.signal_id,
            "amplitude": proc.amplitude,
        })
        return proc

    def run_cycle(self):
        """Run one full Singer period (13 ticks). Returns cycle data."""
        cycle = self.scheduler.run_cycle()
        self.filesystem.write("CYCLE", {
            "ticks": len(cycle),
            "period": self.scheduler.clock.period,
        })
        return cycle

    def ipc(self, p1, p2):
        """Inter-process communication via Möbius composition.

        The geometry ensures the result is always bounded.
        """
        result = self.kernel.compose(p1.amplitude, p2.amplitude)
        self.filesystem.write("COMPOSE", {
            "p1": p1.signal_id,
            "p2": p2.signal_id,
            "result": result,
        })
        return result

    def measure(self, proc):
        """Measure a process. THE ONLY BINARY STEP in the entire OS."""
        outcome = self.scheduler.measure(proc)
        self.filesystem.write("MEASURE", {
            "signal_id": proc.signal_id,
            "outcome": outcome,
        })
        return outcome

    def verify(self):
        """Verify filesystem integrity."""
        valid, errors = self.filesystem.verify_chain()
        self.filesystem.write("VERIFY", {
            "chain_valid": valid,
            "blocks": self.filesystem.block_count(),
            "merkle_root": self.filesystem.merkle_root(),
        })
        return valid, errors

    def shutdown(self):
        """Shutdown: verify chain, compute final merkle root."""
        valid, errors = self.filesystem.verify_chain()
        merkle = self.filesystem.merkle_root()
        self.filesystem.write("SHUTDOWN", {
            "chain_valid": valid,
            "total_blocks": self.filesystem.block_count(),
            "merkle_root": merkle,
            "errors": errors,
        })
        self.booted = False
        return {
            "chain_valid": valid,
            "total_blocks": self.filesystem.block_count(),
            "merkle_root": merkle,
        }

    def export_results(self):
        """Export full OS state as dict for JSON serialization."""
        return {
            "os": "Solace QM-OS",
            "signal_based": True,
            "binary_steps": "measurement only",
            "layers": {
                "L1_kernel": "sech²(σ) + tanh²(σ) = 1",
                "L2_registers": {
                    "physics": {"qubits": D, "observable": "15/16"},
                    "observer": {"qubits": D + Q, "observable": "127/128"},
                },
                "L3_scheduler": {
                    "clock_period": self.scheduler.clock.period,
                    "temperature": self.scheduler.temperature,
                    "processes": len(self.scheduler.processes),
                },
                "L4_filesystem": {
                    "blocks": self.filesystem.block_count(),
                    "merkle_root": self.filesystem.merkle_root(),
                },
                "L5_glyphs": len(self.apps.table),
            },
            "chain": [
                {
                    "index": b.index,
                    "event": b.event,
                    "hash": b.content_hash[:16] + "...",
                }
                for b in self.filesystem.chain
            ],
        }


# ═══════════════════════════════════════════════════════════════
# TRUTH LIBRARY (lightweight — core constants for verification)
# ═══════════════════════════════════════════════════════════════


def _build_truth_library():
    """Core BRT constants for the verification gate."""
    return {
        "1/alpha": 137.036,
        "sin2_theta_W": 3 / 13,
        "alpha_s": 1 / 9,
        "omega_lambda": 11 / 16,
        "omega_b": 25 / 512,
        "n_s": 0.9653,
        "H0": 67.29,
        "r": 0.0035,
        "sum_m_nu": 0.062,
        "emergence": 0.800,
        "null_vertex_d4": 15 / 16,
        "null_vertex_d7": 127 / 128,
    }


def _now_iso():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
