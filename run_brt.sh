#!/usr/bin/env bash
# run_brt.sh — One-shot BRT pipeline runner
#
# Runs gap scripts in priority order:
#   1. Symbolic integrity check (instant)
#   2. Core derived results (M*, EPRL chain, constraints)
#   3. Discovery engine (Fe/C/Si scanner)
#   4. Remaining light tier
#   5. Moderate tier
#   6. Heavy tier (optional, --heavy flag)
#   7. Export results to JSON
#   8. Verification (optional, --verify flag)
#
# Usage:
#   bash run_brt.sh              # light + moderate + export (~55 min)
#   bash run_brt.sh --light      # light + export only (~12 min)
#   bash run_brt.sh --heavy      # everything including heavy (~150 min)
#   bash run_brt.sh --verify     # add verification pass
#   bash run_brt.sh --all        # heavy + verify (full run)
#
# Results go to: results/run_<timestamp>_priority/
# JSON exports to: public/results/ + src/data/python-results/

set -euo pipefail

cd "$(dirname "$0")"

# Source environment if available
if [[ -f "$HOME/BRT/env.sh" ]]; then
  source "$HOME/BRT/env.sh"
fi

# Fallback: activate venv directly if env.sh didn't
if [[ -z "${VIRTUAL_ENV:-}" && -f ".venv/bin/activate" ]]; then
  source .venv/bin/activate
fi

PYTHON="${PYTHON:-python3}"
RUN_HEAVY=0
RUN_VERIFY=0
LIGHT_ONLY=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --heavy)  RUN_HEAVY=1; shift ;;
    --verify) RUN_VERIFY=1; shift ;;
    --light)  LIGHT_ONLY=1; shift ;;
    --all)    RUN_HEAVY=1; RUN_VERIFY=1; shift ;;
    -h|--help)
      echo "Usage: bash run_brt.sh [--light|--heavy|--all] [--verify]"
      echo "  (default)   light + moderate + export (~55 min)"
      echo "  --light     light + export only (~12 min)"
      echo "  --heavy     everything including heavy tier (~150 min)"
      echo "  --verify    add verification pass at the end"
      echo "  --all       heavy + verify (full run)"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

TIMESTAMP=$(date +"%Y-%m-%d_%H%M%S")
RUN_DIR="results/run_${TIMESTAMP}_priority"
mkdir -p "$RUN_DIR"

LOG="$RUN_DIR/run_brt.log"
PASS=0
FAIL=0
SKIP=0
TOTAL_START=$SECONDS

log() { echo "[$(date +'%H:%M:%S')] $*" | tee -a "$LOG"; }

run_script() {
  local script="$1"
  local label="$2"

  if [[ ! -f "$script" ]]; then
    log "  SKIP: $script not found"
    SKIP=$((SKIP + 1))
    return 0
  fi

  local base="${script%.*}"
  local logfile="$RUN_DIR/${base//\//_}.log"
  local start=$SECONDS

  log "  Running $label ($script)..."

  if MPLBACKEND=Agg "$PYTHON" "$script" 2>&1 | tee "$logfile"; then
    local elapsed=$(( SECONDS - start ))
    log "  PASS (${elapsed}s)"
    PASS=$((PASS + 1))
  else
    local elapsed=$(( SECONDS - start ))
    log "  FAIL (${elapsed}s) — see $logfile"
    FAIL=$((FAIL + 1))
  fi
}

# ── Phase 0: Symbolic integrity (instant) ────────────────────
log "============================================================"
log "BRT Priority Pipeline — $(date)"
log "============================================================"
log ""
log "Phase 0: Symbolic integrity check"
if "$PYTHON" scripts/verify_symbolic_integrity.py >> "$LOG" 2>&1; then
  log "  Symbolic integrity: PASS"
else
  log "  Symbolic integrity: FAIL — continuing anyway"
fi

# ── Phase 1: Core derived (highest priority) ─────────────────
log ""
log "Phase 1: Core derived results (~2 min)"
log "────────────────────────────────────────"
run_script "derive_mstar.py"              "M* first-principles derivation"
run_script "gap14_eprl_booster.py"        "EPRL spin-foam booster functions"
run_script "gap22_alpha_k_derivation.py"  "alpha_k derivation (3D->4D bridge)"
run_script "gap21_dl_corrections.py"      "Higher-Dl vertex + glyph compression"
run_script "gap13_zgrav_predictions.py"   "Max gravitational redshift predictions"
run_script "constraint_analysis.py"       "Joint cosmic constraints"

# ── Phase 2: Observational constraints ────────────────────────
log ""
log "Phase 2: Observational constraints (~3 min)"
log "────────────────────────────────────────"
run_script "gap1_integral.py"             "Rapidity integral & Pade"
run_script "gap3_sensitivity.py"          "Curvature bridging sensitivity"
run_script "gap4_desi_mcmc.py"            "DESI DR2 BAO constraints"
run_script "gap29_bounded_friedmann.py"   "Bounded-response Friedmann equation"

# ── Phase 3: Discovery engine (Fe/C/Si scanner) ──────────────
log ""
log "Phase 3: Discovery engine — ratio scanner (~5 min)"
log "────────────────────────────────────────"
run_script "gap25_iron_unified.py"        "Iron cross-domain BRT validation"
run_script "gap26_iron_geometry.py"        "Iron geometric fingerprint"
run_script "gap27_iron_deep.py"            "Iron deep structure"
run_script "gap28_ratio_clusters.py"       "Iron ratio cluster analysis"
run_script "gap30_carbon_universality.py"  "Carbon universality test"
run_script "gap31_carbon_geometry.py"      "Carbon deep geometry"
run_script "gap31c_convergence_bootstrap.py" "Convergence index bootstrap"
run_script "gap31d_alpha_k_universality.py"  "alpha_k universality"
run_script "gap31e_silicon_geometry.py"    "Silicon deep geometry"

# ── Phase 4: Remaining light tier ─────────────────────────────
log ""
log "Phase 4: Remaining light tier (~4 min)"
log "────────────────────────────────────────"
run_script "gap9_sparc.py"                "SPARC rotation curves"
run_script "gap10_qcd_phase.py"           "QCD phase transition"
run_script "gap12_atomic_nist.py"         "Atomic ionisation (NIST)"
run_script "gap18_bounded_training.py"    "Bounded drift training dynamics"
run_script "gap20_symbolic_patterns.py"   "Cross-domain symbolic patterns"
run_script "gap23_hierarchy_bridge.py"    "Planck-to-IR hierarchy bridge"
run_script "gap24_geometric_universality.py" "f(z)=1/(2pi) + bounded Lorenz"

# ── Phase 5: 1/24 trilogy + pentalogy + hexalogy ─────────────
log ""
log "Phase 5: 1/24 trilogy + pentalogy + hexalogy (~4 min)"
log "────────────────────────────────────────"
# 1/24 trilogy
run_script "gap32_rho_kappa_geometry.py"   "rho_kappa geometric pattern matching"
run_script "gap33_one_24th_derivation.py"  "1/24 correction derivation"
run_script "gap34_pairwise_proof.py"       "Pairwise face correlation proof"
# Pentalogy: algebraic uniqueness (60/60, derived)
run_script "gap35_rapidity_composition.py" "Rapidity composition law"
run_script "gap36_hyperbolic_geometry.py"  "Hyperbolic geometry of bounded drift"
run_script "gap37_lie_algebra.py"          "Lie algebra classification (16/16)"
run_script "gap38_information_geometry.py" "Fisher=Poincare metric (10/10)"
run_script "gap39_heat_kernel.py"          "Heat kernel + emergence threshold (11/11)"
# Hexalogy: verification substrates
run_script "gap40_information_compression.py"  "Entropy gap compression (6/6)"
run_script "gap40b_roundtrip_transcode.py"     "Round-trip transcode (12/12)"
run_script "gap40c_boiling_point.py"           "Three-threshold cascade (15/15)"
run_script "gap40d_grok_absorption.py"         "Grok hexalogy absorption (19/19)"

# ── Phase 6: Moderate tier (skip if --light) ──────────────────
if [[ "$LIGHT_ONLY" -eq 0 ]]; then
  log ""
  log "Phase 6: Moderate tier (~44 min)"
  log "────────────────────────────────────────"
  run_script "gap6_emcee.py"              "MCMC constraints (57 pts)"
  run_script "gap8_tov.py"                "TOV neutron star mass-radius"
  run_script "gap15_gft_kernel.py"        "EPRL-derived GFT kinetic kernel"
  run_script "gap16_full_vertex.py"       "Full Dl EPRL vertex analysis"
  run_script "gap17_normalization_audit.py" "sl2cfoam normalization audit"
  run_script "gap31b_shuffle_deep.py"     "Deep shuffle analysis"
  run_script "gap31f_silicon_full.py"     "Silicon full pipeline"
fi

# ── Phase 7: Heavy tier (only with --heavy or --all) ─────────
if [[ "$RUN_HEAVY" -eq 1 ]]; then
  log ""
  log "Phase 7: Heavy tier (~96 min)"
  log "────────────────────────────────────────"
  run_script "gap5_ms_bounce.py"          "Mukhanov-Sasaki bounce solver"
  run_script "gap7_pantheon_full.py"      "Full Pantheon+ covariance MCMC"
  run_script "gap19_subset_validation.py" "MCMC subset validation (jackknife)"
fi

# ── Phase 8: Export results to JSON ───────────────────────────
log ""
log "Phase 8: Exporting results to JSON"
log "────────────────────────────────────────"
if "$PYTHON" scripts/export_results.py >> "$LOG" 2>&1; then
  log "  Export: PASS"
else
  log "  Export: FAIL — see $LOG"
fi

# ── Phase 9: Verification (only with --verify or --all) ──────
if [[ "$RUN_VERIFY" -eq 1 ]]; then
  log ""
  log "Phase 9: Verification"
  log "────────────────────────────────────────"
  run_script "test_mstar_propagator.py"   "M* propagator unit tests (24 tests)"
  run_script "verify_all_claims.py"       "Anti-hallucination verification"
fi

# ── Summary ───────────────────────────────────────────────────
TOTAL_ELAPSED=$(( SECONDS - TOTAL_START ))
TOTAL_MIN=$(( TOTAL_ELAPSED / 60 ))
TOTAL_SEC=$(( TOTAL_ELAPSED % 60 ))

log ""
log "============================================================"
log "PIPELINE COMPLETE"
log "============================================================"
log "  Time:    ${TOTAL_MIN}m ${TOTAL_SEC}s"
log "  Passed:  $PASS"
log "  Failed:  $FAIL"
log "  Skipped: $SKIP"
log "  Results: $RUN_DIR"
log "  JSON:    public/results/ + src/data/python-results/"
log "============================================================"

# Write machine-readable summary
cat > "$RUN_DIR/summary.json" << SUMEOF
{
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "elapsed_seconds": $TOTAL_ELAPSED,
  "passed": $PASS,
  "failed": $FAIL,
  "skipped": $SKIP,
  "run_dir": "$RUN_DIR"
}
SUMEOF

if [[ "$FAIL" -gt 0 ]]; then
  log ""
  log "Some scripts failed. Check individual logs in $RUN_DIR/"
  exit 1
fi

log ""
log "All scripts passed. Ready to push results:"
log "  bash push_results.sh"
