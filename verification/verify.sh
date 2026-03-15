#!/usr/bin/env bash
# BRT verification script — exits nonzero on any failure.
# Usage: ./verification/verify.sh [tier]
#   tier: integrity | core | light | full (default: core)
set -euo pipefail

TIER="${1:-core}"
PASS=0
FAIL=0

echo "========================================"
echo "  BRT Verification — tier: $TIER"
echo "========================================"
echo ""

# --- Stage 1: Symbolic integrity (always runs) ---
echo "--- Stage 1: Symbolic integrity ---"
python scripts/verify_symbolic_integrity.py
if [ $? -ne 0 ]; then
    echo "FATAL: Symbolic integrity check failed."
    exit 1
fi
echo "Stage 1: PASSED"
echo ""

if [ "$TIER" = "integrity" ]; then
    echo "All integrity checks passed."
    exit 0
fi

# --- Stage 2: Core derived scripts ---
echo "--- Stage 2: Core derived scripts ---"
CORE_SCRIPTS=(
    gap37_lie_algebra.py
    gap51_z118_pascal_identity.py
    gap56_dual137_uniqueness.py
    gap58_weinberg_projective.py
    gap85_lagrangian_zero_param.py
    gap90_gauge_geometry.py
    gap94_gauge_dynamics.py
    gap95_fermion_emergence.py
    gap96_gravity_from_geometry.py
    gap97_scale_setting.py
    gap102_g_h0_single_anchor.py
    gap105_advance_predictions.py
    gap121_theta13_schubert_bridge.py
    gap122_delta_cp_bridge.py
    gap134_truth_library_audit.py
    gap135_fe_ni_resolution.py
)

for script in "${CORE_SCRIPTS[@]}"; do
    if [ -f "$script" ]; then
        echo -n "  $script ... "
        if python "$script" > /dev/null 2>&1; then
            echo "PASS"
            PASS=$((PASS + 1))
        else
            echo "FAIL"
            FAIL=$((FAIL + 1))
        fi
    fi
done

echo ""
echo "Stage 2: $PASS passed, $FAIL failed"
echo ""

if [ "$TIER" = "core" ]; then
    if [ $FAIL -gt 0 ]; then
        echo "FAILED: $FAIL core scripts failed."
        exit 1
    fi
    echo "All core checks passed ($PASS scripts)."
    exit 0
fi

# --- Stage 3: Pipeline tiers ---
echo "--- Stage 3: Pipeline ($TIER) ---"
python scripts/run_pipeline.py --tier "$TIER"
PIPELINE_EXIT=$?

if [ $PIPELINE_EXIT -ne 0 ]; then
    echo "FAILED: Pipeline tier '$TIER' returned nonzero."
    exit 1
fi

echo ""
echo "========================================"
echo "  All $TIER checks passed."
echo "========================================"
exit 0
