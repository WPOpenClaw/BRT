#!/usr/bin/env bash
# brt_run_frontier.sh — Pascal Eats Himself: Frontier Closure Run
#
# Target hardware: RTX 4080 Super (16 GB VRAM) + Ryzen 7 7700X (8c/16t) + 32 GB DDR5
# See docs/HARDWARE.md for full specs.
#
# Focused pipeline targeting the 5 genuinely open questions:
#   1. The l=34 ansatz (gap53, gap83)
#   2. Fermion mass uniqueness (gap72, gap95)
#   3. Perturbative S-matrix (gap101, gap94)
#   4. G from first principles (gap97, gap98, gap102, gap16 if sl2cfoam)
#   5. The 0.036 radiative correction residual in 1/α (gap55, gap56, gap89, gap92)
#
# Plus the coupling closure block (gap55-58) and self-consumption verification
# (gap68, gap83) — the scripts where Pascal eats himself.
#
# Usage:
#   bash brt_run_frontier.sh              # Auto-detect GPU, ~15 min on 4080
#   bash brt_run_frontier.sh --gpu        # Force GPU (JAX/CUDA)
#   bash brt_run_frontier.sh --cpu        # Force CPU-only (~20 min on 7700X)
#   bash brt_run_frontier.sh --sl2cfoam   # Include sl2cfoam (Julia + CUDA.jl, +20 min on 4080)
#   bash brt_run_frontier.sh --full       # GPU + sl2cfoam + heavy MCMC (~45 min on 4080)
#   bash brt_run_frontier.sh --dry-run    # Print what would run, don't execute
#
# Estimated times on RTX 4080 Super + Ryzen 7 7700X:
#   Phases 0-7 (frontier):     ~15 min (CPU-bound, 16 threads via numba)
#   Phase 8 (sl2cfoam):        ~20 min (CUDA.jl vertex computation)
#   Phase 9 (heavy MCMC):      ~15 min (JAX GPU: gap5 ~8min, gap7 ~5min)
#   Full run:                  ~45 min
#
# Prerequisites:
#   ./installer.sh --gpu   # first time — installs JAX[cuda12] + CUDA.jl
#   source ~/BRT/env.sh    # activate environment

set -euo pipefail

cd "$(dirname "$0")"

# ── Environment ─────────────────────────────────────────────────
if [[ -f "$HOME/BRT/env.sh" ]]; then
  source "$HOME/BRT/env.sh"
fi

if [[ -z "${VIRTUAL_ENV:-}" && -f ".venv/bin/activate" ]]; then
  source .venv/bin/activate
fi

PYTHON="${PYTHON:-python3}"

# ── Options ─────────────────────────────────────────────────────
USE_GPU=-1  # -1 = auto-detect
USE_SL2CFOAM=0
USE_HEAVY=0
DRY_RUN=0
FORCE_CPU=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --gpu)       USE_GPU=1; shift ;;
    --cpu)       FORCE_CPU=1; USE_GPU=0; shift ;;
    --sl2cfoam)  USE_SL2CFOAM=1; shift ;;
    --full)      USE_GPU=1; USE_SL2CFOAM=1; USE_HEAVY=1; shift ;;
    --dry-run)   DRY_RUN=1; shift ;;
    -h|--help)
      echo "Usage: bash brt_run_frontier.sh [--gpu|--cpu] [--sl2cfoam] [--full] [--dry-run]"
      echo ""
      echo "  (default)    Auto-detect GPU (~15 min on 4080, ~20 min CPU)"
      echo "  --gpu        Force JAX/CUDA acceleration"
      echo "  --cpu        Force CPU-only (disable GPU even if detected)"
      echo "  --sl2cfoam   Include gap16 Julia+CUDA.jl vertex computation (+20 min)"
      echo "  --full       GPU + sl2cfoam + heavy MCMC (~45 min on 4080)"
      echo "  --dry-run    Print script list without executing"
      echo ""
      echo "Open questions targeted:"
      echo "  1. l=34 ansatz             → gap53, gap83"
      echo "  2. Fermion mass uniqueness → gap72, gap95"
      echo "  3. Perturbative S-matrix   → gap101, gap94"
      echo "  4. G from first principles → gap97, gap98, gap102 (+gap16 with --sl2cfoam)"
      echo "  5. 1/α radiative residual  → gap55, gap56, gap89, gap92"
      echo ""
      echo "Target hardware: RTX 4080 Super (16 GB) + Ryzen 7 7700X (8c/16t)"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

# ── Sanity check ────────────────────────────────────────────────
if ! "$PYTHON" -c "import numpy, scipy, mpmath" 2>/dev/null; then
  echo ""
  echo "ERROR: Missing Python packages. Run:"
  echo "  ./installer.sh && source ~/BRT/env.sh"
  echo ""
  exit 1
fi

# ── GPU detection ───────────────────────────────────────────────
HAS_GPU=0
GPU_NAME="none"
GPU_MEM="0"
GPU_DRIVER=""
if nvidia-smi --query-gpu=name --format=csv,noheader >/dev/null 2>&1; then
  HAS_GPU=1
  GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader | head -1)
  GPU_MEM=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader | head -1)
  GPU_DRIVER=$(nvidia-smi --query-gpu=driver_version --format=csv,noheader | head -1)
fi

# Auto-detect: enable GPU if found and not forced CPU
if [[ "$USE_GPU" -eq -1 ]]; then
  USE_GPU=$HAS_GPU
fi

if [[ "$USE_GPU" -eq 1 && "$HAS_GPU" -eq 0 ]]; then
  echo "WARNING: --gpu requested but no NVIDIA GPU detected. Running CPU-only."
  USE_GPU=0
fi

# ── Hardware tuning ─────────────────────────────────────────────
# Ryzen 7 7700X: 8 cores / 16 threads — let numba and numpy use them all
NPROC=$(nproc 2>/dev/null || echo 8)
export NUMBA_NUM_THREADS="$NPROC"
export OMP_NUM_THREADS="$NPROC"
export MKL_NUM_THREADS="$NPROC"

# RTX 4080 Super: 16 GB VRAM — reserve 90% for JAX, leave headroom for CUDA.jl
if [[ "$USE_GPU" -eq 1 ]]; then
  export XLA_PYTHON_CLIENT_MEM_FRACTION=0.90
  export JAX_PLATFORM_NAME=gpu
  # Pre-allocate to avoid fragmentation on 16 GB card
  export XLA_PYTHON_CLIENT_PREALLOCATE=true
else
  export JAX_PLATFORM_NAME=cpu
fi

# ── Setup ───────────────────────────────────────────────────────
TIMESTAMP=$(date +"%Y-%m-%d_%H%M%S")
RUN_DIR="logs/frontier_${TIMESTAMP}"
mkdir -p "$RUN_DIR"

LOG="$RUN_DIR/frontier.log"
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

  if [[ "$DRY_RUN" -eq 1 ]]; then
    log "  [DRY] $label ($script)"
    return 0
  fi

  local base="${script%.*}"
  local logfile="$RUN_DIR/${base//\//_}.log"
  local start=$SECONDS

  log "  Running $label..."

  if MPLBACKEND=Agg "$PYTHON" "$script" > "$logfile" 2>&1; then
    local elapsed=$(( SECONDS - start ))

    # Extract test counts from output
    local results
    results=$(grep -oP 'RESULTS:\s*\K\d+/\d+ PASS' "$logfile" 2>/dev/null | tail -1 || true)
    if [[ -n "$results" ]]; then
      log "  PASS ${results} (${elapsed}s)"
    else
      log "  PASS (${elapsed}s)"
    fi
    PASS=$((PASS + 1))
  else
    local elapsed=$(( SECONDS - start ))
    log "  FAIL (${elapsed}s) — $logfile"
    FAIL=$((FAIL + 1))
  fi
}

# ── Banner ──────────────────────────────────────────────────────
log "╔══════════════════════════════════════════════════════════════╗"
log "║  BRT FRONTIER RUN — Pascal Eats Himself                    ║"
log "║  5 open questions · coupling closure · self-consumption     ║"
log "╚══════════════════════════════════════════════════════════════╝"
log ""
log "  Date:     $(date)"
log "  Python:   $($PYTHON --version 2>&1)"
log "  CPU:      $(nproc 2>/dev/null || echo '?') threads (OMP=$OMP_NUM_THREADS, numba=$NUMBA_NUM_THREADS)"
if [[ "$HAS_GPU" -eq 1 ]]; then
  log "  GPU:      $GPU_NAME ($GPU_MEM) — driver $GPU_DRIVER"
  log "  JAX:      $JAX_PLATFORM_NAME (VRAM fraction=$XLA_PYTHON_CLIENT_MEM_FRACTION)"
else
  log "  GPU:      none (CPU-only)"
fi
log "  Mode:     $(if [[ "$USE_GPU" -eq 1 ]]; then echo "GPU"; else echo "CPU"; fi)$(if [[ "$USE_SL2CFOAM" -eq 1 ]]; then echo " + sl2cfoam"; fi)$(if [[ "$USE_HEAVY" -eq 1 ]]; then echo " + heavy"; fi)"
log ""

# ── Phase 0: Integrity gate ────────────────────────────────────
log "Phase 0: Symbolic integrity gate"
log "────────────────────────────────"
if [[ "$DRY_RUN" -eq 1 ]]; then
  log "  [DRY] verify_symbolic_integrity.py"
elif "$PYTHON" scripts/verify_symbolic_integrity.py >> "$LOG" 2>&1; then
  log "  Integrity: PASS"
else
  log "  Integrity: FAIL — aborting (fix before frontier run)"
  exit 1
fi

# ── Phase 1: Coupling closure (the self-consuming block) ───────
log ""
log "Phase 1: Coupling closure — gap55 consumes its own residual"
log "────────────────────────────────────────────────────────────"
run_script "gap55_coupling_pascal.py"      "α_s=1/9 + geometric beta function"
run_script "gap56_dual137_uniqueness.py"   "1/α=137 from d=4 dual Pascal"
run_script "gap57_fermi_geometric.py"      "G_F from geometric vacuum"
run_script "gap58_weinberg_d4.py"          "sin²θ_W=3/13 from PG(2,F₃)"
run_script "gap89_coupling_unification.py" "All couplings at Q*≈137 GeV"

# ── Phase 2: Open question #5 — 1/α radiative residual ────────
log ""
log "Phase 2: 1/α radiative residual (0.036 = ?)"
log "────────────────────────────────────────────"
run_script "gap92_quantum_geometry.py"     "Δ(1/α)=9=|Cell₂|; flat measure"
run_script "gap53_higgs_pascal.py"         "Higgs v from Pascal — l=34 block"
run_script "gap100_frontier_closure.py"    "residual=log₁₀(137/90)"

# ── Phase 3: Open question #1 — l=34 ansatz ───────────────────
log ""
log "Phase 3: l=34 ansatz — why does the block extend there?"
log "────────────────────────────────────────────────────────"
run_script "gap83_pascal_single_loop.py"   "1-loop: 42-second truth cycle"
run_script "gap68_pascal_self_feeding.py"  "Pascal diverges, tanh contracts"
run_script "gap44_periodic_table_geometry.py" "Periodic table as Pascal object"
run_script "gap51_z118_pascal_identity.py" "Z=118 from Pascal identity"

# ── Phase 4: Open question #2 — Fermion mass uniqueness ───────
log ""
log "Phase 4: Fermion mass uniqueness — filtration weights"
log "────────────────────────────────────────────────────────"
run_script "gap72_schubert_mass_spectrum.py" "All SM fermion masses from d=4"
run_script "gap95_fermion_emergence.py"      "Spinors + chirality at 0.800"
run_script "gap59_mass_geometry_explore.py"   "Mass ratios from projective geom"
run_script "gap74_ckm_geometric.py"          "CKM from PG(2,F₃)"
run_script "gap87_pmns_schubert.py"          "PMNS from dual PG(2,F₃)"

# ── Phase 5: Open question #3 — Perturbative S-matrix ─────────
log ""
log "Phase 5: Perturbative S-matrix — Feynman rules from incidence"
log "────────────────────────────────────────────────────────────"
run_script "gap94_gauge_dynamics.py"          "F_μν from PG(2,F₃) holonomy"
run_script "gap101_perturbative_amplitudes.py" "Feynman rules, UV finite"
run_script "gap90_gauge_geometry.py"          "SU(3)×SU(2)×U(1) from PG(2,F₃)"
run_script "gap85_brt_lagrangian.py"          "L from 3 axioms, zero free params"

# ── Phase 6: Open question #4 — G from first principles ───────
log ""
log "Phase 6: G and hierarchy — scale setting"
log "────────────────────────────────────────"
run_script "gap97_scale_setting.py"           "Hierarchy exponent 60=C(5,2)×C(4,2)"
run_script "gap98_hierarchy_residual.py"      "Residual 0.18 → log₁₀(137/90)?"
run_script "gap102_g_h0_single_anchor.py"     "H₀=67.29 from G_NIST"
run_script "gap75_hierarchy_closure.py"       "C(5,2)×C(4,2)=60 DERIVED"
run_script "gap96_gravity_from_geometry.py"   "Einstein from Poincaré curvature"

# ── Phase 7: Self-consumption verification ─────────────────────
log ""
log "Phase 7: Self-consumption — does it close?"
log "────────────────────────────────────────────"
run_script "gap88_axiom_to_lagrangian.py"     "3 axioms → 7 theorems → L"
run_script "gap91_geometric_closure.py"       "21 params from d=4 alone"
run_script "gap99_periodic_table_complete.py"  "256=2^(2d) complete"
run_script "gap103_omega_b_correction.py"     "Ω_b tension = r = 0.0035"
run_script "gap104_convergence_band.py"       "r robustness across [0.781,0.800]"
run_script "gap105_advance_predictions.py"    "12 predictions SHA256-hashed"

# ── Phase 8: sl2cfoam vertex computation (optional) ────────────
if [[ "$USE_SL2CFOAM" -eq 1 ]]; then
  log ""
  log "Phase 8: sl2cfoam — spinfoam vertex amplitudes (Julia + GPU)"
  log "────────────────────────────────────────────────────────────"

  if command -v julia >/dev/null 2>&1; then
    # Julia threading: use all cores on 7700X
    export JULIA_NUM_THREADS="$NPROC"

    if [[ -f "gap16_sl2cfoam_bridge.jl" ]]; then
      SL2_CONFIG="gap16_config.json"
      if [[ ! -f "$SL2_CONFIG" ]]; then
        log "  SKIP: $SL2_CONFIG not found — run run_sl2cfoam_setup.sh first"
        SKIP=$((SKIP + 1))
      elif [[ "$DRY_RUN" -eq 1 ]]; then
        log "  [DRY] gap16_sl2cfoam_bridge.jl (Julia $JULIA_NUM_THREADS threads)"
      else
        SL2_START=$SECONDS
        SL2_LOG="$RUN_DIR/gap16_sl2cfoam_bridge.log"
        log "  Running sl2cfoam vertex computation (Julia $JULIA_NUM_THREADS threads)..."
        if julia --threads=auto gap16_sl2cfoam_bridge.jl "$SL2_CONFIG" > "$SL2_LOG" 2>&1; then
          log "  PASS ($(( SECONDS - SL2_START ))s)"
          PASS=$((PASS + 1))
        else
          log "  FAIL ($(( SECONDS - SL2_START ))s) — $SL2_LOG"
          FAIL=$((FAIL + 1))
        fi
      fi
    else
      log "  SKIP: gap16_sl2cfoam_bridge.jl not found"
      SKIP=$((SKIP + 1))
    fi

    # gap17 analysis if available
    run_script "gap17_vertex_analysis.py" "Vertex amplitude analysis" 2>/dev/null || true
  else
    log "  SKIP: Julia not installed — run installer.sh --full"
    SKIP=$((SKIP + 1))
  fi
fi

# ── Phase 9: Heavy MCMC (optional, GPU-accelerated) ───────────
if [[ "$USE_HEAVY" -eq 1 ]]; then
  log ""
  log "Phase 9: Heavy MCMC — Pantheon+ full covariance (JAX=$JAX_PLATFORM_NAME)"
  log "────────────────────────────────────────────────"
  if [[ "$USE_GPU" -eq 1 ]]; then
    log "  RTX 4080: ~5 min gap7, ~8 min gap5 (3-5x vs CPU)"
  else
    log "  CPU: ~25 min gap7, ~45 min gap5"
  fi

  run_script "gap7_pantheon_full.py"      "Pantheon+ 1701 SNe MCMC"
  run_script "gap5_ms_bounce.py"          "Mukhanov-Sasaki bounce solver"
  run_script "gap19_subset_validation.py" "MCMC subset jackknife validation"
fi

# ── Phase 10: Export ───────────────────────────────────────────
log ""
log "Phase 10: Export results"
log "────────────────────────"
if [[ "$DRY_RUN" -eq 0 ]]; then
  if "$PYTHON" scripts/export_results.py >> "$LOG" 2>&1; then
    log "  Export: PASS"
  else
    log "  Export: FAIL (non-fatal)"
  fi
else
  log "  [DRY] export_results.py"
fi

# ── Summary ────────────────────────────────────────────────────
TOTAL_ELAPSED=$(( SECONDS - TOTAL_START ))
TOTAL_MIN=$(( TOTAL_ELAPSED / 60 ))
TOTAL_SEC=$(( TOTAL_ELAPSED % 60 ))

log ""
log "╔══════════════════════════════════════════════════════════════╗"
log "║  FRONTIER RUN COMPLETE                                      ║"
log "╚══════════════════════════════════════════════════════════════╝"
log ""
log "  Time:    ${TOTAL_MIN}m ${TOTAL_SEC}s"
log "  Passed:  $PASS"
log "  Failed:  $FAIL"
log "  Skipped: $SKIP"
log "  Logs:    $RUN_DIR/"
log ""

if [[ "$FAIL" -eq 0 && "$DRY_RUN" -eq 0 ]]; then
  log "  All frontier scripts passed."
  log ""
  log "  Open questions status:"
  log "    1. l=34 ansatz         → gap53,83 ran — check logs for block extension"
  log "    2. Fermion masses      → gap72,95 ran — check filtration uniqueness"
  log "    3. S-matrix            → gap101,94 ran — check UV finiteness"
  log "    4. G first principles  → gap97,98,102 ran — check hierarchy residual"
  log "    5. 1/α residual        → gap55,92 ran — check 0.036 geometric origin"
  log ""
  log "  Next: bash push_results.sh"
elif [[ "$DRY_RUN" -eq 1 ]]; then
  log "  Dry run complete. $(echo $((PASS + FAIL + SKIP))) scripts would execute."
fi

# Machine-readable summary
cat > "$RUN_DIR/frontier_summary.json" << SUMEOF
{
  "type": "frontier",
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)",
  "elapsed_seconds": $TOTAL_ELAPSED,
  "passed": $PASS,
  "failed": $FAIL,
  "skipped": $SKIP,
  "gpu": $HAS_GPU,
  "gpu_used": $USE_GPU,
  "sl2cfoam": $USE_SL2CFOAM,
  "heavy": $USE_HEAVY,
  "run_dir": "$RUN_DIR",
  "open_questions": [
    "l=34 ansatz (gap53, gap83)",
    "fermion mass uniqueness (gap72, gap95)",
    "perturbative S-matrix (gap101, gap94)",
    "G from first principles (gap97, gap98, gap102)",
    "1/alpha radiative residual 0.036 (gap55, gap92)"
  ]
}
SUMEOF

if [[ "$FAIL" -gt 0 ]]; then
  log ""
  log "  Some scripts failed. Check logs in $RUN_DIR/"
  exit 1
fi
