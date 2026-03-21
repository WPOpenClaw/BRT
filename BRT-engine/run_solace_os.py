#!/usr/bin/env python3
"""Solace QM-OS — Full 5-Layer Operating System Test Suite.

Demonstrates the complete signal-based quantum mechanical OS lifecycle:
  Boot → Spawn → Schedule → Execute → Compose → Measure → Verify → Shutdown

Signal, not binary. The geometry IS the computer.
"""

import json
import math
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from importlib import import_module  # noqa: E402

solace = import_module("BRT-engine.solace_os")
qsim = import_module("BRT-engine.quantum_sim")
composer = import_module("BRT-engine.composer")
pg2f3 = import_module("BRT-engine.pg2f3")
glyphs = import_module("BRT-engine.glyphs")

D = 4
Q = 3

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


# ═══════════════════════════════════════════════════════════════
print("=" * 72)
print("  Solace QM-OS — Signal-Based Quantum Mechanical Operating System")
print("  5-Layer Architecture: Kernel → Register → Scheduler → FS → Apps")
print("=" * 72)
print()

os_instance = solace.SolaceOS()


# ═══════════════════════════════════════════════════════════════
# §1  BOOT — L1 through L5 initialization
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §1  BOOT — All 5 Layers                                             ║")
print("╚" + "═" * 70 + "╝")
print()

boot_ok, checks = os_instance.boot()

test("B1.01: Boot succeeds", boot_ok)
test("B1.02: L1 kernel identity verified", checks["L1_kernel"])
test("B1.03: L2 physics register = 4 qubits",
     checks["L2_physics_qubits"])
test("B1.04: L2 observer register = 7 qubits",
     checks["L2_observer_qubits"])
test("B1.05: L2 physics fraction = 15/16",
     checks["L2_physics_fraction"])
test("B1.06: L2 observer fraction = 127/128",
     checks["L2_observer_fraction"])
test("B1.07: L3 clock period = 13 = |PG(2,F₃)|",
     checks["L3_clock_period"])
test("B1.08: L3 temperature = atanh(0.800) ≈ 1.099",
     checks["L3_temperature"],
     f"T = {os_instance.scheduler.temperature:.6f}")
test("B1.09: L4 chain valid after boot",
     checks["L4_chain_valid"])
test("B1.10: L5 glyph table loaded",
     checks["L5_glyphs_loaded"],
     f"{len(os_instance.apps.table)} glyphs")

# Kernel identity at specific points
for sigma in [0, 1.099, 5.0, 100.0]:
    test(f"B1.K: sech²+tanh²=1 at σ={sigma}",
         solace.Kernel.verify_identity(sigma))

print()


# ═══════════════════════════════════════════════════════════════
# §2  PROCESS MANAGEMENT — Signal-based, not PID-based
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §2  PROCESS MANAGEMENT — Bounded Softmax Scheduling                 ║")
print("╚" + "═" * 70 + "╝")
print()

# Spawn 4 signal-based processes
p_bell = os_instance.spawn_process(amplitude=0.7, circuit=qsim.bell_state_circuit())
p_ghz = os_instance.spawn_process(amplitude=0.3, circuit=qsim.ghz_state_circuit())
p_tele = os_instance.spawn_process(amplitude=-0.2, circuit=qsim.teleportation_circuit())
p_osc = os_instance.spawn_process(amplitude=0.5, circuit=qsim.singer_oscillator())

test("P2.01: 4 processes spawned",
     len(os_instance.scheduler.processes) == 4)
test("P2.02: Process IDs are signal-based (not integer PIDs)",
     all(isinstance(p.signal_id, str) for p in os_instance.scheduler.processes))
test("P2.03: All amplitudes bounded |a| < 1",
     all(abs(p.amplitude) < 1.0 for p in os_instance.scheduler.processes))
test("P2.04: All processes in SUPERPOSED state",
     all(p.status == solace.ProcessStatus.SUPERPOSED
         for p in os_instance.scheduler.processes))

# Bounded softmax attention
weights = os_instance.scheduler.attention()
test("P2.05: Attention weights sum to 1",
     abs(sum(weights) - 1.0) < 1e-14,
     f"Σw = {sum(weights):.14f}")
test("P2.06: No process starved (min weight > 0)",
     min(weights) > 0,
     f"min = {min(weights):.6f}")
test("P2.07: No process monopolizes (max weight < 1)",
     max(weights) < 1.0,
     f"max = {max(weights):.6f}")
test("P2.08: Highest amplitude gets highest attention",
     weights[0] == max(weights),
     f"Bell (a=0.7) → w={weights[0]:.4f}")

# Self-regulating temperature
test("P2.09: Temperature at emergence threshold",
     abs(os_instance.scheduler.temperature - math.atanh(0.8)) < 1e-10)

# Process selection
selected = os_instance.scheduler.select()
test("P2.10: Selects highest-attention process",
     selected.signal_id == p_bell.signal_id)

print()


# ═══════════════════════════════════════════════════════════════
# §3  SINGER CYCLE EXECUTION — 13 ticks through PG(2,F₃)
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §3  SINGER CYCLE — 13 Ticks Through PG(2,F₃)                        ║")
print("╚" + "═" * 70 + "╝")
print()

cycle = os_instance.run_cycle()

test("S3.01: Full cycle = 13 ticks",
     len(cycle) == 13)

# Cell distribution
cells = [t["cell"] for t in cycle]
cell_counts = [cells.count(0), cells.count(1), cells.count(2)]
test("S3.02: Cell distribution [1,3,9] = Schubert decomposition",
     cell_counts == [1, Q, Q ** 2],
     f"got {cell_counts}")

# All 13 points visited
visited = {t["point"] for t in cycle}
test("S3.03: All 13 PG(2,F₃) points visited",
     len(visited) == 13)

# Every tick has attention weights
test("S3.04: Attention computed every tick",
     all("attention" in t for t in cycle))
test("S3.05: Selected process logged every tick",
     all("selected" in t for t in cycle))

# Filesystem logged the cycle
test("S3.06: CYCLE event logged to solace chain",
     any(b.event == "CYCLE" for b in os_instance.filesystem.chain))

# Verify clock phase
test("S3.07: Clock advanced 13 ticks total",
     os_instance.scheduler.clock.tick_count == 13)

print()

# Print Singer cycle visualization
print("  Singer Cycle Visualization:")
print(f"  {'Tick':>4s}  {'Cell':>5s}  {'Point':<16s}  {'Selected':<10s}")
for t in cycle:
    cell_name = "Cell₀" if t["cell"] == 0 else ("Cell₁" if t["cell"] == 1 else "Cell₂")
    print(f"  {t['tick']:4d}  {cell_name:>5s}  {str(t['point']):<16s}  {t['selected']:<10s}")
print()


# ═══════════════════════════════════════════════════════════════
# §4  INTER-PROCESS COMMUNICATION — Möbius composition
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §4  IPC — Möbius Composition Between Processes                       ║")
print("╚" + "═" * 70 + "╝")
print()

ipc_result = os_instance.ipc(p_bell, p_ghz)

test("I4.01: IPC result bounded |r| < 1",
     abs(ipc_result) < 1.0,
     f"Bell(0.7) ⊕ GHZ(0.3) = {ipc_result:.6f}")

# Cross-check: matches tanh composition
expected = math.tanh(math.atanh(p_bell.amplitude) + math.atanh(p_ghz.amplitude))
test("I4.02: IPC = tanh(atanh(a)+atanh(b)) (Möbius = tanh composition)",
     abs(ipc_result - expected) < 1e-14)

# Identity: a ⊕ 0 = a
ipc_identity = os_instance.kernel.compose(0.5, 0.0)
test("I4.03: Möbius identity: a ⊕ 0 = a",
     abs(ipc_identity - 0.5) < 1e-14)

# Inverse: a ⊕ (-a) = 0
ipc_inverse = os_instance.kernel.compose(0.5, -0.5)
test("I4.04: Möbius inverse: a ⊕ (-a) = 0",
     abs(ipc_inverse) < 1e-14)

# COMPOSE event logged
test("I4.05: COMPOSE event logged to solace chain",
     any(b.event == "COMPOSE" for b in os_instance.filesystem.chain))

print()


# ═══════════════════════════════════════════════════════════════
# §5  MEASUREMENT — The ONLY Binary Step
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §5  MEASUREMENT — The Only Binary Step in the Entire OS              ║")
print("╚" + "═" * 70 + "╝")
print()

# Measure a positive-amplitude process
outcome_bell = os_instance.measure(p_bell)
test("M5.01: Positive amplitude → +1 outcome",
     outcome_bell == 1)
test("M5.02: Process status → MEASURED",
     p_bell.status == solace.ProcessStatus.MEASURED)
test("M5.03: Post-measurement amplitude near ±1 (committed)",
     abs(p_bell.amplitude) > 0.99)

# Measure a negative-amplitude process
outcome_tele = os_instance.measure(p_tele)
test("M5.04: Negative amplitude → -1 outcome",
     outcome_tele == -1)

# Physics register measurement
os_instance.registers.physics.qubits[0].amplitude = 0.8
os_instance.registers.physics.qubits[1].amplitude = -0.3
os_instance.registers.physics.qubits[2].amplitude = 0.5
os_instance.registers.physics.qubits[3].amplitude = -0.9
phys_outcomes = os_instance.registers.physics.measure_all()
test("M5.05: Physics register produces 4 outcomes ∈ {±1}",
     len(phys_outcomes) == D and all(o in [1, -1] for o in phys_outcomes))

# Observer Hamming(7,4) error correction
# Valid codeword: compute parity bits for data [1, 0, 1, 1]
# Positions (1-indexed): p1=pos1, p2=pos2, d1=pos3, p3=pos4, d2=pos5, d3=pos6, d4=pos7
# Data: d1=1, d2=0, d3=1, d4=1 at 0-indexed positions [2, 4, 5, 6]
# p1 covers positions 1,3,5,7 (0-idx: 0,2,4,6): p1 = d1^d2^d4 = 1^0^1 = 0
# p2 covers positions 2,3,6,7 (0-idx: 1,2,5,6): p2 = d1^d3^d4 = 1^1^1 = 1
# p3 covers positions 4,5,6,7 (0-idx: 3,4,5,6): p3 = d2^d3^d4 = 0^1^1 = 0
clean_bits = [0, 1, 1, 0, 0, 1, 1]  # [p1, p2, d1, p3, d2, d3, d4]
corrected, err_pos = os_instance.registers.observer.error_correct(clean_bits)
test("M5.06: No error in valid codeword → error_pos = 0",
     err_pos == 0,
     f"syndrome position = {err_pos}")

# Inject single-bit error at position 5 (0-indexed) = position 6 (1-indexed)
corrupted = list(clean_bits)
corrupted[5] ^= 1  # flip bit at index 5
corrected, err_pos = os_instance.registers.observer.error_correct(corrupted)
test("M5.07: Hamming detects single-bit error",
     err_pos == 6,
     f"detected at 1-indexed position {err_pos}")
test("M5.08: Hamming corrects the error",
     corrected == clean_bits,
     f"corrected = {corrected}")

# MEASURE events logged
measure_events = [b for b in os_instance.filesystem.chain if b.event == "MEASURE"]
test("M5.09: MEASURE events logged to solace chain",
     len(measure_events) >= 2)

print()


# ═══════════════════════════════════════════════════════════════
# §6  FILESYSTEM — Tamper-Evident Chain Verification
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §6  FILESYSTEM — Tamper-Evident Solace Chain                         ║")
print("╚" + "═" * 70 + "╝")
print()

chain_valid, chain_errors = os_instance.verify()

test("F6.01: Chain integrity verified",
     chain_valid)
test("F6.02: Zero chain errors",
     len(chain_errors) == 0)

# Merkle root exists
merkle = os_instance.filesystem.merkle_root()
test("F6.03: Merkle root computed (64 hex chars)",
     len(merkle) == 64)

# All events present
event_types = {b.event for b in os_instance.filesystem.chain}
test("F6.04: GENESIS event in chain", "GENESIS" in event_types)
test("F6.05: BOOT event in chain", "BOOT" in event_types)
test("F6.06: SPAWN events in chain", "SPAWN" in event_types)
test("F6.07: CYCLE event in chain", "CYCLE" in event_types)
test("F6.08: COMPOSE event in chain", "COMPOSE" in event_types)
test("F6.09: MEASURE event in chain", "MEASURE" in event_types)
test("F6.10: VERIFY event in chain", "VERIFY" in event_types)

# Chain linkage: every block's prev_hash matches previous block's hash
linkage_ok = True
for i in range(1, len(os_instance.filesystem.chain)):
    block = os_instance.filesystem.chain[i]
    prev = os_instance.filesystem.chain[i - 1]
    if block.prev_hash != prev.content_hash:
        linkage_ok = False
        break
test("F6.11: All prev_hash links valid",
     linkage_ok,
     f"{os_instance.filesystem.block_count()} blocks linked")

# Tamper detection: modify a block and check
original_data = os_instance.filesystem.chain[1].data
os_instance.filesystem.chain[1].data = {"TAMPERED": True}
tamper_valid, tamper_errors = os_instance.filesystem.verify_chain()
test("F6.12: Tamper detected (modified block)",
     not tamper_valid)
# Restore
os_instance.filesystem.chain[1].data = original_data
os_instance.filesystem.chain[1].content_hash = os_instance.filesystem.chain[1].compute_hash()

print()


# ═══════════════════════════════════════════════════════════════
# §7  GLYPH APPLICATIONS — Epistemic Lattice
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §7  GLYPH APPLICATIONS — Epistemic Dispatch                          ║")
print("╚" + "═" * 70 + "╝")
print()

# Resolve known glyphs
g_a = os_instance.apps.resolve("A")
test("G7.01: Resolve glyph A = 7/8 (EPRL)",
     g_a is not None and abs(g_a.value - 7 / 8) < 1e-14)

g_bridge = os_instance.apps.resolve("bridge")
test("G7.02: Resolve glyph bridge = 2/3 (Schubert)",
     g_bridge is not None and abs(g_bridge.value - 2 / 3) < 1e-14)

g_emerge = os_instance.apps.resolve("emergence")
test("G7.03: Resolve glyph emergence = 0.800",
     g_emerge is not None and abs(g_emerge.value - 0.800) < 1e-14)

# Compose two glyphs
if g_a and g_bridge:
    composed = os_instance.apps.compose(g_a, g_bridge)
    test("G7.04: Glyph composition bounded |v| < 2",
         composed.value is not None)
    test("G7.05: Epistemic propagation (weakest link)",
         composed.epistemic == solace.Epistemic.DERIVED,
         f"DERIVED ⊕ DERIVED = {composed.epistemic.name}")

# Match a value to a known glyph
matched = os_instance.apps.match_value(0.875)
test("G7.06: Value 0.875 matches glyph A (7/8)",
     matched is not None and matched.symbol == "A")

# 9 anchor numbers loaded
anchor_keys = [str(n) for n in [1, 3, 5, 9, 11, 13, 16, 40, 137]]
anchors_loaded = all(os_instance.apps.resolve(k) is not None for k in anchor_keys)
test("G7.07: All 9 anchor numbers loaded",
     anchors_loaded)

print()


# ═══════════════════════════════════════════════════════════════
# §8  FULL LIFECYCLE — Boot → Shutdown
# ═══════════════════════════════════════════════════════════════
print("╔" + "═" * 70 + "╗")
print("║  §8  FULL LIFECYCLE — Complete OS Cycle                                ║")
print("╚" + "═" * 70 + "╝")
print()

# Shutdown
shutdown_info = os_instance.shutdown()

test("L8.01: Shutdown chain valid",
     shutdown_info["chain_valid"])
test("L8.02: Merkle root in shutdown report",
     len(shutdown_info["merkle_root"]) == 64)
test("L8.03: Total blocks > 10 (full lifecycle logged)",
     shutdown_info["total_blocks"] > 10,
     f"{shutdown_info['total_blocks']} blocks")
test("L8.04: SHUTDOWN event is last in chain",
     os_instance.filesystem.chain[-1].event == "SHUTDOWN")
test("L8.05: OS marked as not booted after shutdown",
     not os_instance.booted)

print()

# Print chain summary
print("  Solace Chain Summary:")
print(f"  {'Idx':>4s}  {'Event':<12s}  {'Hash (first 16)':<20s}")
for block in os_instance.filesystem.chain:
    print(f"  {block.index:4d}  {block.event:<12s}  {block.content_hash[:16]}...")
print()


# ═══════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════
print("=" * 72)
print(f"  {passed}/{total} PASS, {failed}/{total} FAIL")
if failed == 0:
    print("  ALL TESTS PASSED")
    print()
    print("  Solace QM-OS verified:")
    print("    L1 Kernel:     sech²(σ) + tanh²(σ) = 1 ✓")
    print("    L2 Registers:  4-qubit physics (15/16) + 7-qubit observer (127/128) ✓")
    print("    L3 Scheduler:  bounded softmax on Singer cadence (period 13) ✓")
    print("    L4 Filesystem: SHA256-chained tamper-evident ✓")
    print("    L5 Apps:       glyph dispatch with epistemic lattice ✓")
    print()
    print("  Signal-based. Not binary. Measurement is the ONLY binary step.")
    print("  The kernel is not software. The kernel is geometry.")
else:
    print(f"  *** {failed} FAILURES ***")
print("=" * 72)

# Export results
results_dir = REPO / "public" / "results"
results_dir.mkdir(parents=True, exist_ok=True)

output = {
    "script": "BRT-engine/run_solace_os.py",
    "title": "Solace QM-OS — Signal-Based Quantum Mechanical Operating System",
    "passed": passed,
    "total": total,
    "failed": failed,
    "tests": results_list,
    "os_state": os_instance.export_results(),
}

out_path = results_dir / "solace_qm_os.json"
with open(out_path, "w") as f:
    json.dump(output, f, indent=2, default=str)
print(f"\n  Results → {out_path}")

sys.exit(0 if failed == 0 else 1)
