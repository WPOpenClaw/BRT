#!/usr/bin/env bash
# BRT Local LLM Tier Setup
#
# Sets up the tiered model routing layer on a local machine:
#   Tier 1 (fast)   — Dolphin 8B or Qwen2.5-Math 7B  (port 5001, ~5GB VRAM)
#   Tier 2 (reason) — DeepSeek-R1-Distill-Qwen 14B    (port 5000, ~9GB VRAM)
#   Tier 3 (code)   — Claude Code (you, the human, runs this)
#
# This script does NOT install BRT itself (use the main installer for that).
# This script does NOT replace bridge/install-bridge.sh (that wires BRT↔OpenClaw↔WPOpenClaw).
# This script ONLY sets up the LLM model tiers for the orchestrator.
#
# Prerequisites:
#   - Python 3.10+ with pip
#   - NVIDIA GPU with 16GB+ VRAM (tested: RTX 4080 Super)
#   - CUDA 12.x installed
#   - BRT already cloned and working
#
# Usage:
#   bash scripts/setup_llm_local.sh              # interactive setup
#   bash scripts/setup_llm_local.sh --check      # check what's installed
#   bash scripts/setup_llm_local.sh --deps-only  # install Python deps only
#   bash scripts/setup_llm_local.sh --pull        # download models only
#
# After setup, start tiers with:
#   bash scripts/start_tiers.sh reason    # start WRITE tier
#   bash scripts/start_tiers.sh fast      # start READ tier
#   bash scripts/start_tiers.sh status    # check tier health

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
LOG="$HOME/BRT_llm_setup.log"

MODE="install"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --check) MODE="check"; shift ;;
    --deps-only) MODE="deps"; shift ;;
    --pull) MODE="pull"; shift ;;
    -h|--help)
      echo "Usage: bash scripts/setup_llm_local.sh [--check|--deps-only|--pull]"
      echo "  --check      Check GPU, Python deps, and model availability"
      echo "  --deps-only  Install Python dependencies only (no model download)"
      echo "  --pull       Download recommended models only"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

log() {
  echo "[$(date +'%H:%M:%S')] $*" | tee -a "$LOG"
}

echo "=== BRT Local LLM Tier Setup ==="
echo "Log: $LOG"
echo "Started: $(date)" | tee "$LOG"
echo

# -------------------------------------------------------------------
# 1. Hardware check
# -------------------------------------------------------------------
log "--- Hardware Detection ---"

# GPU
GPU_OK=0
GPU_VRAM=0
if command -v nvidia-smi >/dev/null 2>&1; then
  GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
  GPU_VRAM_MB=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2>/dev/null | head -1)
  GPU_VRAM=$((GPU_VRAM_MB / 1024))
  GPU_DRIVER=$(nvidia-smi --query-gpu=driver_version --format=csv,noheader 2>/dev/null | head -1)
  log "[OK] GPU: $GPU_NAME (${GPU_VRAM}GB VRAM, driver $GPU_DRIVER)"

  if [[ "$GPU_VRAM" -ge 16 ]]; then
    GPU_OK=1
    log "     16GB+ VRAM — full two-tier support (fast + reason)"
  elif [[ "$GPU_VRAM" -ge 8 ]]; then
    GPU_OK=1
    log "     8-15GB VRAM — single tier only (reason OR fast, not both)"
  else
    log "[!!] Less than 8GB VRAM — local models will be very slow"
  fi
else
  log "[!!] No NVIDIA GPU detected. Models will run on CPU (very slow)."
  log "     Install NVIDIA drivers + CUDA first."
fi

# CPU
CPU_NAME=$(grep -m1 'model name' /proc/cpuinfo 2>/dev/null | cut -d: -f2 | xargs)
CPU_CORES=$(nproc 2>/dev/null || echo "?")
log "[OK] CPU: $CPU_NAME ($CPU_CORES cores)"

# RAM
RAM_MB=$(grep MemTotal /proc/meminfo 2>/dev/null | awk '{print int($2/1024)}')
RAM_GB=$((RAM_MB / 1024))
log "[OK] RAM: ${RAM_GB}GB"

# CUDA
if command -v nvcc >/dev/null 2>&1; then
  CUDA_VER=$(nvcc --version 2>/dev/null | grep "release" | sed 's/.*release //' | sed 's/,.*//')
  log "[OK] CUDA: $CUDA_VER"
elif [[ -d /usr/local/cuda ]]; then
  log "[OK] CUDA: found at /usr/local/cuda"
else
  log "[--] CUDA toolkit not found (bitsandbytes 4-bit quantization may fail)"
  log "     Install: https://developer.nvidia.com/cuda-downloads"
fi

echo

# -------------------------------------------------------------------
# 2. Python dependency check
# -------------------------------------------------------------------
log "--- Python Dependencies ---"

PYTHON_CMD=""
for cmd in python3 python; do
  if command -v "$cmd" >/dev/null 2>&1; then
    PY_VER=$("$cmd" --version 2>&1 | awk '{print $2}')
    PYTHON_CMD="$cmd"
    log "[OK] Python: $PY_VER ($cmd)"
    break
  fi
done

if [[ -z "$PYTHON_CMD" ]]; then
  log "[!!] Python not found. Install Python 3.10+."
  exit 1
fi

# Check key packages
check_pkg() {
  local pkg="$1" import_name="${2:-$1}"
  if "$PYTHON_CMD" -c "import $import_name" 2>/dev/null; then
    local ver
    ver=$("$PYTHON_CMD" -c "import $import_name; print(getattr($import_name, '__version__', 'installed'))" 2>/dev/null)
    log "  [OK] $pkg ($ver)"
    return 0
  else
    log "  [--] $pkg not installed"
    return 1
  fi
}

DEPS_OK=1
check_pkg "torch" "torch" || DEPS_OK=0
check_pkg "transformers" "transformers" || DEPS_OK=0
check_pkg "accelerate" "accelerate" || DEPS_OK=0
check_pkg "flask" "flask" || DEPS_OK=0
check_pkg "bitsandbytes" "bitsandbytes" || DEPS_OK=0

# Check CUDA in torch
if "$PYTHON_CMD" -c "import torch; assert torch.cuda.is_available()" 2>/dev/null; then
  TORCH_CUDA=$("$PYTHON_CMD" -c "import torch; print(torch.version.cuda)" 2>/dev/null)
  log "  [OK] PyTorch CUDA: $TORCH_CUDA"
else
  log "  [--] PyTorch has no CUDA support (models will run on CPU)"
fi

echo

# -------------------------------------------------------------------
# 3. Check-only mode: stop here
# -------------------------------------------------------------------
if [[ "$MODE" == "check" ]]; then
  echo
  log "--- Model Router Status ---"
  "$PYTHON_CMD" "$BRT_ROOT/server/model_router.py" status 2>/dev/null || log "  Model router not yet configured."
  echo
  log "--- Existing LAN Servers ---"
  "$PYTHON_CMD" "$BRT_ROOT/server/providers.py" status 2>/dev/null || log "  No providers registered."
  echo
  echo "Run without --check to install dependencies and download models."
  exit 0
fi

# -------------------------------------------------------------------
# 4. Install Python dependencies
# -------------------------------------------------------------------
if [[ "$DEPS_OK" -eq 0 ]] || [[ "$MODE" == "deps" ]]; then
  log "--- Installing Python Dependencies ---"

  # Core inference stack
  PKGS="torch transformers accelerate flask"

  # bitsandbytes for 4-bit quantization (requires CUDA)
  if [[ "$GPU_OK" -eq 1 ]]; then
    PKGS="$PKGS bitsandbytes"
  fi

  log "Installing: $PKGS"
  "$PYTHON_CMD" -m pip install --upgrade $PKGS 2>&1 | tail -5 | tee -a "$LOG"
  log "Dependencies installed."
  echo
fi

if [[ "$MODE" == "deps" ]]; then
  log "Dependencies installed. Run again without --deps-only to download models."
  exit 0
fi

# -------------------------------------------------------------------
# 5. Download recommended models
# -------------------------------------------------------------------
if [[ "$MODE" == "pull" ]] || [[ "$MODE" == "install" ]]; then
  log "--- Model Download ---"
  echo
  echo "Recommended models for ${GPU_VRAM}GB VRAM:"
  echo
  echo "  WRITE tier (verification, derivation chains):"
  echo "    1. deepseek-ai/DeepSeek-R1-Distill-Qwen-14B  (~9GB VRAM, best math)"
  echo "    2. microsoft/Phi-4-reasoning-plus              (~10GB VRAM, strong reasoning)"
  echo "    3. Qwen/Qwen3-14B                              (~9GB VRAM, dual-mode)"
  echo
  echo "  READ tier (fast lookups, glyph queries):"
  echo "    4. cognitivecomputations/Dolphin3.0-Llama3.1-8B (~5GB VRAM, uncensored)"
  echo "    5. Qwen/Qwen2.5-Math-7B-Instruct               (~5GB VRAM, math specialist)"
  echo
  echo "  NOTE: Models are downloaded to HuggingFace cache (~/.cache/huggingface/)"
  echo "        First download is large (8-28GB). Subsequent loads are instant."
  echo

  # Interactive model selection
  read -rp "Download WRITE tier model? (DeepSeek-R1-Distill-Qwen-14B) [Y/n] " dl_write
  if [[ ! "$dl_write" =~ ^[Nn] ]]; then
    log "Downloading DeepSeek-R1-Distill-Qwen-14B (this may take a while)..."
    "$PYTHON_CMD" -c "
from transformers import AutoTokenizer, AutoModelForCausalLM
print('Downloading tokenizer...')
AutoTokenizer.from_pretrained('deepseek-ai/DeepSeek-R1-Distill-Qwen-14B', trust_remote_code=True)
print('Downloading model weights...')
AutoModelForCausalLM.from_pretrained('deepseek-ai/DeepSeek-R1-Distill-Qwen-14B', trust_remote_code=True, torch_dtype='auto')
print('Done.')
" 2>&1 | tee -a "$LOG"
    log "WRITE tier model downloaded."
  fi

  echo
  read -rp "Download READ tier model? (Dolphin3.0-Llama3.1-8B) [Y/n] " dl_read
  if [[ ! "$dl_read" =~ ^[Nn] ]]; then
    log "Downloading Dolphin3.0-Llama3.1-8B..."
    "$PYTHON_CMD" -c "
from transformers import AutoTokenizer, AutoModelForCausalLM
print('Downloading tokenizer...')
AutoTokenizer.from_pretrained('cognitivecomputations/Dolphin3.0-Llama3.1-8B', trust_remote_code=True)
print('Downloading model weights...')
AutoModelForCausalLM.from_pretrained('cognitivecomputations/Dolphin3.0-Llama3.1-8B', trust_remote_code=True, torch_dtype='auto')
print('Done.')
" 2>&1 | tee -a "$LOG"
    log "READ tier model downloaded."
  fi
fi

echo

# -------------------------------------------------------------------
# 6. Write model tier config
# -------------------------------------------------------------------
log "--- Writing Model Tier Config ---"

TIER_CONFIG="$BRT_ROOT/server/model_tiers.json"
if [[ -f "$TIER_CONFIG" ]]; then
  log "  Model tier config already exists at $TIER_CONFIG"
  log "  (Delete it to regenerate with defaults)"
else
  log "  Generating default tier config..."
  "$PYTHON_CMD" "$BRT_ROOT/server/model_router.py" status >/dev/null 2>&1
  log "  Written to $TIER_CONFIG"
fi

echo

# -------------------------------------------------------------------
# 7. Summary
# -------------------------------------------------------------------
echo "==========================================================="
echo "  BRT Local LLM Setup — Complete"
echo "==========================================================="
echo
echo "  Hardware:"
echo "    GPU:  ${GPU_NAME:-none} (${GPU_VRAM}GB VRAM)"
echo "    CPU:  ${CPU_NAME:-unknown} ($CPU_CORES cores)"
echo "    RAM:  ${RAM_GB}GB"
echo
echo "  Start model tiers:"
echo "    bash scripts/start_tiers.sh reason   # WRITE tier (port 5000)"
echo "    bash scripts/start_tiers.sh fast     # READ  tier (port 5001)"
echo "    bash scripts/start_tiers.sh status   # health check"
echo
echo "  Or use lan_serve.py directly:"
echo "    python server/lan_serve.py --preset reason"
echo "    python server/lan_serve.py --preset fast"
echo "    python server/lan_serve.py --list-presets"
echo
echo "  Check routing:"
echo "    python server/model_router.py status"
echo "    python server/model_router.py test"
echo
echo "  Three-tier architecture:"
echo "    Tier 1 (fast)   → Dolphin 8B          (port 5001, glyph lookups)"
echo "    Tier 2 (reason) → DeepSeek-R1 14B     (port 5000, verification)"
echo "    Tier 3 (code)   → Claude Code          (complex reasoning, code)"
echo
echo "  Bridge integration:"
echo "    bash bridge/install-bridge.sh   # wire BRT↔OpenClaw↔WPOpenClaw"
echo "    bash bridge/bridge-status.sh    # check all systems"
echo
echo "  Log: $LOG"
echo
