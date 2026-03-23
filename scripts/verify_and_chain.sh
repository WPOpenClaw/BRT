#!/usr/bin/env bash
# verify_and_chain.sh — Full post-install verification with solace chain
#
# Runs the complete BRT verification pipeline and produces a tamper-evident
# SHA256 chain proving all derivations were verified on this hardware.
#
# Usage:
#   bash scripts/verify_and_chain.sh                          # light tier, interactive
#   bash scripts/verify_and_chain.sh --tier quick              # smoke test (~6s)
#   bash scripts/verify_and_chain.sh --tier light              # standard (~40 min)
#   bash scripts/verify_and_chain.sh --tier all                # full (~2+ hours)
#   bash scripts/verify_and_chain.sh --auto                    # non-interactive
#   bash scripts/verify_and_chain.sh --auto --commit           # auto-commit results
#   bash scripts/verify_and_chain.sh --auto --commit --push    # full auto

set -euo pipefail

# Defaults
TIER="light"
INTERACTIVE=1
DO_COMMIT=0
DO_PUSH=0
CHUNK_SIZE=20

while [[ $# -gt 0 ]]; do
  case "$1" in
    --tier) TIER="$2"; shift 2 ;;
    --auto) INTERACTIVE=0; shift ;;
    --commit) DO_COMMIT=1; shift ;;
    --push) DO_PUSH=1; DO_COMMIT=1; shift ;;
    --chunk) CHUNK_SIZE="$2"; shift 2 ;;
    -h|--help)
      echo "Usage: bash scripts/verify_and_chain.sh [--tier quick|light|all] [--auto] [--commit] [--push] [--chunk N]"
      echo "  --tier     Pipeline tier (default: light)"
      echo "  --auto     Non-interactive mode"
      echo "  --commit   Commit verification results"
      echo "  --push     Push after commit (implies --commit)"
      echo "  --chunk    Scripts per pipeline chunk (default: 20)"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

# Resolve paths
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
LOG_DIR="$REPO_ROOT/logs/verify_$(date +%Y%m%d_%H%M%S)"
RESULTS_DIR="$REPO_ROOT/public/results"
HW_JSON="$RESULTS_DIR/hardware_fingerprint.json"
SYMBOLIC_LOG="$LOG_DIR/symbolic_integrity.log"
PIPELINE_LOG="$LOG_DIR/pipeline.log"
SCIENCE_LOG="$LOG_DIR/science_verification.log"

mkdir -p "$LOG_DIR" "$RESULTS_DIR"

log() {
  echo "[$(date +'%H:%M:%S')] $*" | tee -a "$LOG_DIR/verify_and_chain.log"
}

die() {
  log "FATAL: $*"
  exit 1
}

# Source env.sh if available (activates venv, Julia, etc.)
if [[ -f "$REPO_ROOT/env.sh" ]]; then
  source "$REPO_ROOT/env.sh"
fi

# Ensure python + numpy available
python3 -c "import numpy" 2>/dev/null || {
  log "NumPy not found — installing..."
  pip install numpy 2>&1 | tail -1
}

log "=============================================="
log "BRT Hardware Anchor Verification Chain"
log "=============================================="
log "  Tier:    $TIER"
log "  Repo:    $REPO_ROOT"
log "  Log dir: $LOG_DIR"
log ""

# -------------------------------------------------------------------
# 1. Hardware fingerprint
# -------------------------------------------------------------------
log "Step 1/5: Collecting hardware fingerprint..."

CPU_MODEL=$(grep -m1 'model name' /proc/cpuinfo 2>/dev/null | cut -d: -f2 | xargs || echo "unknown")
GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1 || echo "none")
RAM_TOTAL=$(free -h 2>/dev/null | awk '/^Mem:/{print $2}' || echo "unknown")
OS_NAME=$(. /etc/os-release 2>/dev/null && echo "$PRETTY_NAME" || echo "unknown")
KERNEL=$(uname -r 2>/dev/null || echo "unknown")
HOSTNAME_VAL=$(hostname 2>/dev/null || echo "unknown")
PYTHON_VER=$(python3 --version 2>&1 || echo "unknown")
NUMPY_VER=$(python3 -c "import numpy; print(numpy.__version__)" 2>/dev/null || echo "none")

cat > "$HW_JSON" << HWEOF
{
  "cpu": "$CPU_MODEL",
  "gpu": "$GPU_NAME",
  "ram": "$RAM_TOTAL",
  "os": "$OS_NAME",
  "kernel": "$KERNEL",
  "hostname": "$HOSTNAME_VAL",
  "python": "$PYTHON_VER",
  "numpy": "$NUMPY_VER",
  "timestamp": "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
}
HWEOF

log "  CPU: $CPU_MODEL"
log "  GPU: $GPU_NAME"
log "  RAM: $RAM_TOTAL"
log "  OS:  $OS_NAME"
log ""

# -------------------------------------------------------------------
# 2. Symbolic integrity gate
# -------------------------------------------------------------------
log "Step 2/5: Running symbolic integrity check..."

cd "$REPO_ROOT"
if python3 scripts/verify_symbolic_integrity.py 2>&1 | tee "$SYMBOLIC_LOG"; then
  log "  Symbolic integrity: PASSED"
else
  log "  Symbolic integrity: FAILED"
  die "Symbolic integrity check failed — cannot proceed with verification chain"
fi
log ""

# -------------------------------------------------------------------
# 3. Pipeline execution
# -------------------------------------------------------------------
log "Step 3/5: Running pipeline (tier: $TIER, chunk: $CHUNK_SIZE)..."

PIPELINE_EXIT=0
PIPELINE_SUMMARY=""

# Find the latest summary JSON after pipeline run
_find_latest_summary() {
  ls -t "$REPO_ROOT"/logs/run_*/summary.json 2>/dev/null | head -1
}

if [[ "$TIER" == "all" ]]; then
  # Run light → moderate → heavy sequentially
  for sub_tier in light moderate heavy; do
    log "  Running sub-tier: $sub_tier..."
    python3 scripts/run_pipeline.py --tier "$sub_tier" --solace \
      --chunk "$CHUNK_SIZE" --resume 2>&1 | tee -a "$PIPELINE_LOG" || {
      log "  Sub-tier $sub_tier had failures"
      PIPELINE_EXIT=1
    }
  done
else
  python3 scripts/run_pipeline.py --tier "$TIER" --solace \
    --chunk "$CHUNK_SIZE" --resume 2>&1 | tee -a "$PIPELINE_LOG" || {
    log "  Pipeline had failures"
    PIPELINE_EXIT=1
  }
fi

# Extract summary counts from pipeline log
PIPE_TOTAL=$(grep -c '^\[' "$PIPELINE_LOG" 2>/dev/null || echo 0)
PIPE_PASS=$(grep -c '\[PASS\]' "$PIPELINE_LOG" 2>/dev/null || echo 0)
PIPE_FAIL=$(grep -c '\[FAIL\]' "$PIPELINE_LOG" 2>/dev/null || echo 0)

# Try to find the JSON summary produced by run_pipeline.py
PIPELINE_SUMMARY=$(_find_latest_summary)

log "  Pipeline results: $PIPE_PASS passed, $PIPE_FAIL failed (of $PIPE_TOTAL)"
log ""

# -------------------------------------------------------------------
# 4. Science verification
# -------------------------------------------------------------------
log "Step 4/5: Running science verification..."

SCIENCE_EXIT=0
python3 scripts/verify_against_science.py 2>&1 | tee "$SCIENCE_LOG" || {
  SCIENCE_EXIT=$?
  log "  Science verification had issues (exit $SCIENCE_EXIT)"
}

SCIENCE_RESULTS="$RESULTS_DIR/BRT_SCIENCE_VERIFICATION_RESULTS.json"
log ""

# -------------------------------------------------------------------
# 5. Build master solace chain
# -------------------------------------------------------------------
log "Step 5/5: Building master solace chain..."

CHAIN_ARGS="--hardware $HW_JSON --symbolic $SYMBOLIC_LOG"

if [[ -n "$PIPELINE_SUMMARY" && -f "$PIPELINE_SUMMARY" ]]; then
  CHAIN_ARGS="$CHAIN_ARGS --pipeline $PIPELINE_SUMMARY"
fi

if [[ -f "$SCIENCE_RESULTS" ]]; then
  CHAIN_ARGS="$CHAIN_ARGS --science $SCIENCE_RESULTS"
fi

python3 scripts/build_master_chain.py $CHAIN_ARGS 2>&1 | tee -a "$LOG_DIR/master_chain.log"

log ""
log "=============================================="
log "Verification chain complete"
log "=============================================="
log "  Hardware fingerprint: $HW_JSON"
log "  Symbolic integrity:  $SYMBOLIC_LOG"
log "  Pipeline log:        $PIPELINE_LOG"
log "  Science verification: $SCIENCE_LOG"
log "  Master chain:        $RESULTS_DIR/BRT_HARDWARE_VERIFICATION.solace"
log ""

# -------------------------------------------------------------------
# Commit and push (optional)
# -------------------------------------------------------------------
if [[ "$DO_COMMIT" -eq 0 && "$INTERACTIVE" -eq 1 ]]; then
  echo ""
  read -rp "Commit verification results? [y/N] " confirm
  if [[ "$confirm" =~ ^[Yy] ]]; then
    DO_COMMIT=1
    read -rp "Push to remote? [y/N] " push_confirm
    if [[ "$push_confirm" =~ ^[Yy] ]]; then
      DO_PUSH=1
    fi
  fi
fi

if [[ "$DO_COMMIT" -eq 1 ]]; then
  log "Committing verification results..."
  cd "$REPO_ROOT"

  git add public/results/ logs/ 2>/dev/null || true
  git add src/data/python-results/ 2>/dev/null || true

  COMMIT_MSG="verify: hardware anchor [$TIER] — $PIPE_PASS/$PIPE_TOTAL passed — $(date -u +%Y-%m-%d)"

  git commit -m "$COMMIT_MSG" 2>&1 | tee -a "$LOG_DIR/git.log" || {
    log "  Commit failed or nothing to commit"
  }

  if [[ "$DO_PUSH" -eq 1 ]]; then
    BRANCH=$(git rev-parse --abbrev-ref HEAD 2>/dev/null || echo "main")
    log "  Pushing to origin/$BRANCH..."
    git push -u origin "$BRANCH" 2>&1 | tee -a "$LOG_DIR/git.log" || {
      log "  Push failed — you can push manually: git push -u origin $BRANCH"
    }
  fi
fi

log "Done. Full log: $LOG_DIR/verify_and_chain.log"
