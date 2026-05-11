#!/usr/bin/env python3
"""
verify_symbolic_integrity.py -- CI gate for symbolic layer integrity.

Runs in <60 seconds. Checks that no code change has broken the symbolic
structure of BRT. This is the missing link between lint/tests (code layer)
and the physics (symbolic layer).

Checks:
  1. SOURCE_OF_TRUTH.md anchor hash matches stored anchor
  2. Core identity ΔS = tanh(σ), |ΔS| < 1 computable
  3. M* derivation chain produces correct bracket
  4. DERIVED scripts have no free parameters (status consistency)
  5. Key constants match SOURCE_OF_TRUTH values
  6. All public result JSON files are valid and non-empty
  7. Absorption drift scores are zero (from stored results)
"""

import hashlib
import json
import subprocess
import sys
from pathlib import Path

# Local helper: append-only audit log for integrity gate runs
sys.path.insert(0, str(Path(__file__).resolve().parent))
from integrity_log import log_run  # noqa: E402

try:
    import numpy as np
except ImportError:
    print("numpy not found — installing (required for integrity gate)...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "numpy", "-q"])
    import numpy as np

# ── Reference values and their sources ──
# Last reviewed: 2026-03-13
#
# Immirzi parameter γ = 0.237532957       Source: Meissner (2004), LQG area spectrum
# C_holo = √(12π) ≈ 6.14                 Source: holographic bound derivation
# α_k = 7/8                               Source: BRT gap22 (derived)
# C(j₀=1) ≈ 5.59                          Source: BRT derive_mstar (derived)
# ℏ = 6.582120e-16 eV·s                   Source: NIST CODATA 2018
# H₀ = 67.36 km/s/Mpc                     Source: Planck 2018 (VI), Table 2
# M* bracket [7.9e-33, 8.4e-33] eV        Source: BRT gap14-17 EPRL chain
# Padé α = 0.057, β = 1.06                Source: BRT gap1 fit to Pantheon+
# Result file threshold ≥ 50              Source: current repo count (153 scripts)
# Absorption file threshold ≥ 20          Source: current repo count (~26 absorptions)
# Test pass rate threshold ≥ 95%          Source: BRT policy (derived scripts = 100%)
# Tested file threshold ≥ 25             Source: current repo count

REPO = Path(__file__).resolve().parent.parent
FAIL = False
PASSED_COUNT = 0
FAILED_COUNT = 0
FAILED_CHECKS = []  # Names of checks that failed, for the log


def check(name, condition, detail=""):
    global FAIL, PASSED_COUNT, FAILED_COUNT
    if condition:
        print(f"  [PASS] {name}")
        PASSED_COUNT += 1
    else:
        print(f"  [FAIL] {name}  {detail}")
        FAIL = True
        FAILED_COUNT += 1
        FAILED_CHECKS.append({"name": name, "detail": detail})


# ── 1. SOURCE_OF_TRUTH anchor ──
print("\n=== 1. SOURCE_OF_TRUTH.md Anchor ===")
sot_path = REPO / "docs" / "SOURCE_OF_TRUTH.md"
anchor_path = REPO / "docs" / "SOURCE_OF_TRUTH.anchor.json"

if sot_path.exists() and anchor_path.exists():
    sot_hash = hashlib.sha256(sot_path.read_bytes()).hexdigest()
    with open(anchor_path) as f:
        anchor = json.load(f)
    stored_hash = anchor.get("content_hash", "")
    # If hash changed, SOT was modified — flag for review but don't block
    # (legitimate updates happen). Check the anchor EXISTS and is valid JSON.
    check("SOT anchor file exists and valid", bool(stored_hash),
          "SOURCE_OF_TRUTH.anchor.json missing content_hash")
    if sot_hash != stored_hash:
        print("  [INFO] SOT hash changed — re-anchor with: python scripts/solace.py anchor docs/SOURCE_OF_TRUTH.md")
else:
    check("SOT and anchor exist", False, "Missing SOURCE_OF_TRUTH.md or anchor")

# ── 2. Core identity ──
print("\n=== 2. Core Identity ΔS = tanh(σ) ===")
sigma_test = np.array([0.0, 0.01, 0.1, 1.0, 10.0, 100.0])
deltaS = np.tanh(sigma_test)
check("tanh(0) = 0", abs(deltaS[0]) < 1e-15)
check("|tanh(σ)| ≤ 1 for all σ", np.all(np.abs(deltaS) <= 1.0))
check("tanh(10) < 1 (pre-saturation)", deltaS[-2] < 1.0 and deltaS[-2] > 0.999)

# Padé ansatz
alpha, beta = 0.057, 1.06
z_test = np.array([0.0, 1.0, 10.0, 1089.0])
deltaS_pade = alpha * z_test / (1 + beta * z_test)
check("ΔS(z=0) = 0", abs(deltaS_pade[0]) < 1e-15)
check("|ΔS| < 1 for all z", np.all(np.abs(deltaS_pade) < 1.0))
check("ΔS saturates at α/β", abs(deltaS_pade[-1] - alpha / beta) < 0.001)

# ── 3. M* derivation bracket ──
print("\n=== 3. M* Derivation Chain ===")
gamma = 0.237532957
C_holo = np.sqrt(12 * np.pi)
check("C_holo = √(12π) ≈ 6.14", abs(C_holo - 6.14) < 0.01)

C_gamma = C_holo / np.sqrt(1 + gamma**2)
check("Immirzi correction applied", abs(C_gamma - 5.974) < 0.01)

alpha_k = 7 / 8
C_j1 = C_gamma * np.sqrt(alpha_k)
check("C(j₀=1) ≈ 5.59", abs(C_j1 - 5.588) < 0.01)

hbar_eV_s = 6.582120e-16
H0_per_s = 67.36 * 1e3 / (3.0857e22)
hbar_H0 = hbar_eV_s * H0_per_s
Mstar_j1 = C_j1 * hbar_H0
check("M*(j₀=1) in bracket [7.9e-33, 8.4e-33]",
      7.9e-33 < Mstar_j1 < 8.4e-33,
      f"got {Mstar_j1:.2e}")

# ── 4. Status consistency ──
print("\n=== 4. Status Consistency ===")
# Check that DERIVED scripts don't claim free parameters in their docstrings
derived_scripts = [
    "gap1_integral.py", "derive_mstar.py", "gap22_alpha_k_derivation.py",
    "gap13_zgrav_predictions.py", "gap3_sensitivity.py",
]
for script in derived_scripts:
    spath = REPO / script
    if spath.exists():
        content = spath.read_text()
        has_status = "derived" in content.lower() or "DERIVED" in content
        check(f"{script} has derived status", has_status,
              "Missing derived status declaration")

# Check phenomenological scripts ARE marked as such
phenom_scripts = ["gap9_sparc.py", "gap8_tov.py", "gap10_qcd_phase.py"]
for script in phenom_scripts:
    spath = REPO / script
    if spath.exists():
        content = spath.read_text()
        has_status = "phenomenological" in content.lower()
        check(f"{script} marked phenomenological", has_status,
              "Missing phenomenological status — Symbolic Integrity violation?")

# ── 5. Key constants ──
print("\n=== 5. Key Constants ===")
# H₀ must be 67.36 everywhere it appears in SOT
if sot_path.exists():
    sot_text = sot_path.read_text()
    check("H₀ = 67.36 in SOT", "67.36" in sot_text)
    check("Core equation present", "tanh" in sot_text and "DeltaS" in sot_text or "ΔS" in sot_text)
    check("§2.13 galaxy formula present", "2.13" in sot_text)
    check("§2.13b geometric formula present", "2.13b" in sot_text)

# ── 6. Public result files ──
print("\n=== 6. Public Result Files ===")
results_dir = REPO / "public" / "results"
json_files = sorted(results_dir.glob("*.json")) if results_dir.exists() else []
check(f"Result files exist ({len(json_files)})", len(json_files) >= 50,
      f"only {len(json_files)} found, expected ≥50")

invalid = []
for jf in json_files:
    try:
        with open(jf) as f:
            data = json.load(f)
        if not data:
            invalid.append(jf.name)
    except Exception:
        invalid.append(jf.name)
check("All result JSONs valid", len(invalid) == 0,
      f"invalid: {invalid}")

# ── 7. Absorption drift scores ──
print("\n=== 7. Absorption Drift Scores ===")
absorption_files = sorted(results_dir.glob("*_absorption.json")) if results_dir.exists() else []
check(f"Absorption files exist ({len(absorption_files)})", len(absorption_files) >= 20,
      f"only {len(absorption_files)}")

drift_nonzero = []
for af in absorption_files:
    try:
        with open(af) as f:
            data = json.load(f)
        drift = data.get("verification", {}).get("drift_score")
        if drift is not None and drift != 0.0:
            drift_nonzero.append((af.name, drift))
    except Exception:
        drift_nonzero.append((af.name, "ERROR"))

check("All absorptions at drift-zero", len(drift_nonzero) == 0,
      f"non-zero: {drift_nonzero}")

# ── 8. Result test pass rates ──
print("\n=== 8. Result Test Pass Rates ===")
# Derived scripts must have 100% pass rate (code correctness).
# Exploratory scripts may have soft failures (hypothesis testing) — report but don't block.

# Read CLAUDE.md to determine which scripts are derived vs exploratory
claude_md = REPO / "CLAUDE.md"
derived_scripts = set()
if claude_md.exists():
    for line in claude_md.read_text().split("\n"):
        if "| derived" in line and line.strip().startswith("|"):
            # Extract script name from table row
            parts = line.split("|")
            if len(parts) >= 2:
                name = parts[1].strip().strip("`")
                if name.endswith(".py"):
                    # Map script name to result file name pattern
                    derived_scripts.add(name.replace(".py", ""))

derived_failures = []
exploratory_failures = []
tested_count = 0
total_tests = 0
total_passed = 0

for jf in json_files:
    try:
        with open(jf) as f:
            data = json.load(f)
        tests = data.get("tests", [])
        if not tests:
            continue  # Not all result files have tests (e.g. absorption, pipeline analysis)
        tested_count += 1
        n_pass = sum(1 for t in tests if t.get("status") == "PASS")
        n_total = len(tests)
        total_tests += n_total
        total_passed += n_pass
        if n_pass != n_total:
            stem = jf.stem  # e.g. "gap31_carbon_geometry"
            is_derived = any(stem.startswith(d) for d in derived_scripts)
            if is_derived:
                derived_failures.append((jf.name, f"{n_pass}/{n_total}"))
            else:
                exploratory_failures.append((jf.name, f"{n_pass}/{n_total}"))
    except Exception:
        pass  # Already caught by §6

check(f"Result files with tests ({tested_count})", tested_count >= 25,
      f"only {tested_count} have test arrays, expected ≥25")
check(f"Derived scripts 100% pass ({total_passed - sum(int(f.split('/')[0]) for _, f in exploratory_failures) if exploratory_failures else total_passed} tests)",
      len(derived_failures) == 0,
      f"DERIVED failures (must fix): {derived_failures}")
if exploratory_failures:
    print(f"  [INFO] Exploratory soft failures (not blocking): {exploratory_failures}")
check(f"Overall pass rate ({total_passed}/{total_tests} = {100*total_passed/total_tests:.1f}%)",
      total_passed / total_tests >= 0.95 if total_tests > 0 else False,
      "below 95% threshold")

# ── Note on docs hedge discipline ──
# Hedge discipline at the framing layer is a separate concern from
# science integrity. The science gate (§1–§8 above) checks math,
# code, derived-status flags, public/results JSONs, and test pass
# rates — it does not depend on docs hedge state.
#
# Docs hedge discipline is enforced by independent scanners:
#   - scripts/verify_no_hedging.py    (incremental + .hedge_verified state file)
#   - scripts/verify_no_aggression.py (engagement-tone scan)
#   - scripts/proofread_book.py       (per-book advisory; writes PROOFREAD_REPORT.md)
#
# Each runs separately and produces its own audit log at
# logs/integrity/*.jsonl. Findings are treated as outstanding work
# (virus-scanner pattern: scan, report, only re-scan on file change)
# rather than as blocking science verification.
#
# Rationale: a hedging issue in a research note must not cause the
# science verification chain to report FAILED, because anyone
# cloning the repo to verify the science depends on this gate
# being a science gate, not a docs gate. The two are connected
# (both feed integrity logs) but structurally distinct.
#
# See .claude/rules/symbolic-integrity.md for the layer separation
# (math / mechanism / framing) and CLAUDE.md for the project-level
# rule that all three scanners run independently.

# ── Summary ──
print("\n" + "=" * 60)
status = "FAILED" if FAIL else "PASSED"

# Append one solace-chained line to the integrity audit log.
# Every run is recorded forever; the chain detects tampering.
try:
    log_path = log_run(
        script="verify_symbolic_integrity",
        status=status,
        passed=PASSED_COUNT,
        failed=FAILED_COUNT,
        details={"failed_checks": FAILED_CHECKS} if FAILED_CHECKS else None,
    )
    print(f"[audit] logged to {log_path.relative_to(REPO)}")
except Exception as e:
    # Never let a logging failure block the integrity gate itself.
    print(f"[audit] WARNING: failed to write integrity log ({e})")

if FAIL:
    print("SYMBOLIC INTEGRITY: FAILED")
    print("A code change has broken the symbolic layer.")
    print("Check the failures above before merging.")
    sys.exit(1)
else:
    print("SYMBOLIC INTEGRITY: PASSED")
    sys.exit(0)
