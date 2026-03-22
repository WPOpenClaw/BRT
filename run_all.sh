#!/usr/bin/env bash
# BRT: One-command full verification, solace chains, and export.
#
# Usage:
#   ./run_all.sh [tier] [options]
#
# Tiers:
#   integrity  — symbolic integrity only (< 1s)
#   core       — 16 key derivation scripts (< 30s)
#   light      — 211 scripts (~10 min) [default]
#   moderate   — light + 6 heavy-compute scripts (~30 min)
#   heavy      — 3 long-running MCMC scripts (~96 min)
#   all        — light + moderate + heavy (~2.5 hrs)
#   full       — alias for 'all'
#
# Options:
#   --solace   Generate SHA256 solace chains (tamper-evident provenance)
#   --verify   Run verification scripts after pipeline (verify_all_claims)
#   --cuda     Force GPU/CUDA mode for GPU-capable scripts
#   --cpu      Force CPU-only mode
#
# Examples:
#   ./run_all.sh                        # light tier, no solace
#   ./run_all.sh all --solace           # everything + SHA chains
#   ./run_all.sh all --solace --cuda    # everything + SHA chains + GPU
#   ./run_all.sh full --solace --verify # everything + chains + verification
#
# On your hardware this runs without timeouts.
# The complete SHA chain requires 'all' tier — partial tiers produce partial chains.

set -euo pipefail

# ── Parse arguments ───────────────────────────────────────────
TIER=""
SOLACE=""
VERIFY=""
CUDA=""
CPU=""

for arg in "$@"; do
  case "$arg" in
    --solace)  SOLACE="--solace" ;;
    --verify)  VERIFY="--verify" ;;
    --cuda)    CUDA="--cuda" ;;
    --cpu)     CPU="--cpu" ;;
    -h|--help)
      sed -n '2,/^[^#]/s/^# \?//p' "$0" | head -30
      exit 0 ;;
    *)
      if [[ -z "$TIER" ]]; then
        TIER="$arg"
      else
        echo "Unknown argument: $arg"
        exit 1
      fi ;;
  esac
done

TIER="${TIER:-light}"

# 'full' is an alias for 'all'
if [[ "$TIER" == "full" ]]; then
  TIER="all"
fi

# Map verify.sh tier names to pipeline tier names
# verify.sh handles 'integrity' and 'core' directly
# For 'light', 'moderate', 'heavy', 'all' we go through the pipeline
PIPELINE_TIER="$TIER"

START_TIME=$(date +%s)
TIMESTAMP=$(date +'%Y-%m-%dT%H:%M:%S%z')

echo "============================================================"
echo "  BRT — Bounded Resonance Theory"
echo "  Full verification run"
echo "  Tier:    $TIER"
echo "  Solace:  ${SOLACE:-off}"
echo "  Verify:  ${VERIFY:-off}"
echo "  GPU:     ${CUDA:-auto}${CPU:+ (forced CPU)}"
echo "  Started: $(date)"
echo "============================================================"
echo ""

# ── Step 1: Symbolic integrity (always runs) ──────────────────
STEP=1
TOTAL_STEPS=5
[[ -n "$VERIFY" ]] && TOTAL_STEPS=6

echo "[$STEP/$TOTAL_STEPS] Symbolic integrity check..."
python scripts/verify_symbolic_integrity.py
echo "  PASSED"
echo ""

# For integrity-only, stop here
if [[ "$TIER" == "integrity" ]]; then
  echo "============================================================"
  echo "  Integrity check complete. $(( $(date +%s) - START_TIME ))s"
  echo "============================================================"
  exit 0
fi

# ── Step 2: Core derived scripts ──────────────────────────────
STEP=2
echo "[$STEP/$TOTAL_STEPS] Core derived scripts (16 key derivations)..."

CORE_SCRIPTS=(
    gap37_lie_algebra.py
    gap51_z118_pascal_identity.py
    gap56_dual137_uniqueness.py
    gap58_weinberg_d4.py
    gap85_brt_lagrangian.py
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

CORE_PASS=0
CORE_FAIL=0
for script in "${CORE_SCRIPTS[@]}"; do
    if [[ -f "$script" ]]; then
        echo -n "  $script ... "
        if python "$script" > /dev/null 2>&1; then
            echo "PASS"
            CORE_PASS=$((CORE_PASS + 1))
        else
            echo "FAIL"
            CORE_FAIL=$((CORE_FAIL + 1))
        fi
    fi
done

echo "  Core: $CORE_PASS passed, $CORE_FAIL failed"
echo ""

if [[ "$CORE_FAIL" -gt 0 ]]; then
    echo "FATAL: $CORE_FAIL core scripts failed. Aborting."
    exit 1
fi

# For core-only, stop here
if [[ "$TIER" == "core" ]]; then
  echo "============================================================"
  echo "  Core verification complete. $CORE_PASS/$((CORE_PASS + CORE_FAIL)) passed."
  echo "  Elapsed: $(( $(date +%s) - START_TIME ))s"
  echo "============================================================"
  exit 0
fi

# ── Step 3: Full pipeline ─────────────────────────────────────
STEP=3
echo "[$STEP/$TOTAL_STEPS] Running pipeline (tier: $PIPELINE_TIER)..."

PIPELINE_ARGS="--tier $PIPELINE_TIER"
[[ -n "$SOLACE" ]] && PIPELINE_ARGS="$PIPELINE_ARGS --solace"
[[ -n "$CUDA" ]]   && PIPELINE_ARGS="$PIPELINE_ARGS --cuda"
[[ -n "$CPU" ]]    && PIPELINE_ARGS="$PIPELINE_ARGS --cpu"

# shellcheck disable=SC2086
python scripts/run_pipeline.py $PIPELINE_ARGS
PIPELINE_EXIT=$?

if [[ "$PIPELINE_EXIT" -ne 0 ]]; then
    echo "FATAL: Pipeline tier '$PIPELINE_TIER' failed (exit $PIPELINE_EXIT)."
    exit 1
fi

echo "  Pipeline: PASSED"
echo ""

# ── Step 4: Export results to JSON ────────────────────────────
STEP=4
echo "[$STEP/$TOTAL_STEPS] Exporting results to public/results/..."
python scripts/export_results.py
echo "  Export complete."
echo ""

# ── Step 5: Frontend build ────────────────────────────────────
STEP=5
echo "[$STEP/$TOTAL_STEPS] Building frontend..."
if [[ -f "package.json" ]] && command -v npm >/dev/null 2>&1; then
    npm run build 2>&1 | tail -5
    if [[ -f "dist/index.html" ]]; then
        echo "  Frontend build: PASSED"
    else
        echo "  Frontend build: WARNING — dist/index.html not found"
    fi
else
    echo "  Skipping (npm not available or no package.json)"
fi
echo ""

# ── Step 6 (optional): Verification scripts ───────────────────
if [[ -n "$VERIFY" ]]; then
    STEP=6
    echo "[$STEP/$TOTAL_STEPS] Running verification scripts..."
    python verify_all_claims.py --skip-vitest 2>&1 | tail -20
    echo ""
fi

# ── Final summary ─────────────────────────────────────────────
ELAPSED=$(( $(date +%s) - START_TIME ))
ELAPSED_MIN=$(( ELAPSED / 60 ))
ELAPSED_SEC=$(( ELAPSED % 60 ))
RESULT_COUNT=$(find public/results -name '*.json' 2>/dev/null | wc -l)
SOLACE_COUNT=$(find . -name '*.solace' 2>/dev/null | wc -l)

# Final integrity re-check
echo "Final integrity re-check..."
python scripts/verify_symbolic_integrity.py > /dev/null 2>&1 && echo "  PASSED" || echo "  FAILED"
echo ""

echo "============================================================"
echo "  BRT — Verification Complete"
echo "============================================================"
echo ""
echo "  Tier:           $TIER"
echo "  Core scripts:   $CORE_PASS/$((CORE_PASS + CORE_FAIL))"
echo "  Result files:   $RESULT_COUNT"
echo "  Solace chains:  $SOLACE_COUNT"
echo "  Elapsed:        ${ELAPSED_MIN}m ${ELAPSED_SEC}s"
echo "  Finished:       $(date)"
echo ""
if [[ -n "$SOLACE" ]]; then
echo "  SHA256 provenance chains in *.solace files."
echo "  Verify any chain: python scripts/solace.py verify <file>.solace"
fi
echo ""
echo "  Results:  public/results/"
echo "  Logs:     logs/"
echo ""
echo "============================================================"
