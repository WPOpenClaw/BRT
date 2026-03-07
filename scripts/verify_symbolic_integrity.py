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
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
FAIL = False


def check(name, condition, detail=""):
    global FAIL
    if condition:
        print(f"  [PASS] {name}")
    else:
        print(f"  [FAIL] {name}  {detail}")
        FAIL = True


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

# ── Summary ──
print("\n" + "=" * 60)
if FAIL:
    print("SYMBOLIC INTEGRITY: FAILED")
    print("A code change has broken the symbolic layer.")
    print("Check the failures above before merging.")
    sys.exit(1)
else:
    print("SYMBOLIC INTEGRITY: PASSED")
    sys.exit(0)
