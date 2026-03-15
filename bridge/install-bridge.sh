#!/usr/bin/env bash
# BRT Three-System Bridge Installer
#
# Wires together three independent systems on the same machine:
#   1. BRT         — Physics computation engine (Python pipeline + Express API)
#   2. OpenClaw    — AI orchestrator (local-first, multi-provider LLM)
#   3. WPOpenClaw  — Research dashboard (WordPress + Ollama + JupyterLab)
#
# Each system has its own installer that handles dependencies.
# This script ONLY creates bridge config — it does NOT reinstall anything.
#
# Usage:
#   chmod +x bridge/install-bridge.sh
#   ./bridge/install-bridge.sh              # interactive setup
#   ./bridge/install-bridge.sh --check      # detect installed systems only
#   ./bridge/install-bridge.sh --auto       # non-interactive (use defaults)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
BRIDGE_ENV="$SCRIPT_DIR/.env.bridge"
LOG="$HOME/BRT_bridge.log"

MODE="install"
INTERACTIVE=1

while [[ $# -gt 0 ]]; do
  case "$1" in
    --check) MODE="check"; shift ;;
    --auto) INTERACTIVE=0; shift ;;
    -h|--help)
      echo "Usage: ./bridge/install-bridge.sh [--check|--auto]"
      echo "  --check  Detect installed systems and report status"
      echo "  --auto   Non-interactive mode (use defaults)"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

log() {
  echo "[$(date +'%H:%M:%S')] $*" | tee -a "$LOG"
}

# -------------------------------------------------------------------
# Detect installed systems
# -------------------------------------------------------------------
echo "=== BRT Three-System Bridge ==="
echo "Log: $LOG"
echo "Started: $(date)" | tee "$LOG"
echo

# 1. BRT
BRT_FOUND=0
BRT_API_PORT=3001
BRT_FRONTEND_PORT=3000
if [[ -f "$BRT_ROOT/server/api.ts" && -f "$BRT_ROOT/scripts/run_pipeline.py" ]]; then
  BRT_FOUND=1
  log "[OK] BRT found at $BRT_ROOT"
  log "     API: http://localhost:$BRT_API_PORT"
  log "     Frontend: http://localhost:$BRT_FRONTEND_PORT"
else
  log "[--] BRT not found"
fi

# 2. OpenClaw
OPENCLAW_FOUND=0
OPENCLAW_ROOT=""
OPENCLAW_GATEWAY_PORT=18789
if command -v openclaw >/dev/null 2>&1; then
  OPENCLAW_FOUND=1
  OPENCLAW_ROOT="$(dirname "$(dirname "$(command -v openclaw)")")"
  log "[OK] OpenClaw found: $(openclaw --version 2>/dev/null || echo 'installed')"
  log "     Gateway: ws://127.0.0.1:$OPENCLAW_GATEWAY_PORT"
elif [[ -d "$HOME/.openclaw" ]]; then
  OPENCLAW_FOUND=1
  OPENCLAW_ROOT="$HOME/.openclaw"
  log "[OK] OpenClaw found at $OPENCLAW_ROOT"
else
  log "[--] OpenClaw not found"
  log "     Install: curl -fsSL https://openclaw.ai/install.sh | bash"
fi

# 3. WPOpenClaw
WPOPENCLAW_FOUND=0
WPOPENCLAW_ROOT=""
WPOPENCLAW_PORT=8080
# Check common locations
for candidate in "$HOME/WPOpenClaw" "$HOME/wpopenclaw" "/opt/wpopenclaw"; do
  if [[ -f "$candidate/docker/docker-compose.yml" ]] || [[ -f "$candidate/docker-compose.yml" ]]; then
    WPOPENCLAW_FOUND=1
    WPOPENCLAW_ROOT="$candidate"
    break
  fi
done
if [[ "$WPOPENCLAW_FOUND" -eq 1 ]]; then
  log "[OK] WPOpenClaw found at $WPOPENCLAW_ROOT"
  log "     WordPress: http://localhost:$WPOPENCLAW_PORT"
else
  log "[--] WPOpenClaw not found"
  log "     Install: curl -fsSL https://raw.githubusercontent.com/WPOpenClaw/WPOpenClaw/main/install.sh | bash"
fi

# 4. Ollama
OLLAMA_FOUND=0
OLLAMA_PORT=11434
if command -v ollama >/dev/null 2>&1; then
  OLLAMA_FOUND=1
  log "[OK] Ollama found: $(ollama --version 2>/dev/null || echo 'installed')"
  log "     API: http://localhost:$OLLAMA_PORT"
  # List available models
  if ollama list >/dev/null 2>&1; then
    MODELS=$(ollama list 2>/dev/null | tail -n +2 | awk '{print $1}' | head -5 | tr '\n' ', ' | sed 's/,$//')
    if [[ -n "$MODELS" ]]; then
      log "     Models: $MODELS"
    fi
  fi
else
  log "[--] Ollama not found"
  log "     Install: curl -fsSL https://ollama.ai/install.sh | sh"
fi

# GPU check
if command -v nvidia-smi >/dev/null 2>&1; then
  GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
  GPU_MEM=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader 2>/dev/null | head -1)
  log "[OK] GPU: $GPU_NAME ($GPU_MEM)"
else
  log "[--] No NVIDIA GPU detected"
fi

echo
log "Systems detected: BRT=$BRT_FOUND OpenClaw=$OPENCLAW_FOUND WPOpenClaw=$WPOPENCLAW_FOUND Ollama=$OLLAMA_FOUND"

# -------------------------------------------------------------------
# Check-only mode: stop here
# -------------------------------------------------------------------
if [[ "$MODE" == "check" ]]; then
  echo
  TOTAL=$((BRT_FOUND + OPENCLAW_FOUND + WPOPENCLAW_FOUND + OLLAMA_FOUND))
  echo "Bridge status: $TOTAL/4 systems detected"
  if [[ "$TOTAL" -ge 2 ]]; then
    echo "Run without --check to create bridge config."
  fi
  exit 0
fi

# -------------------------------------------------------------------
# Interactive: ask for missing system paths
# -------------------------------------------------------------------
if [[ "$INTERACTIVE" -eq 1 ]]; then
  if [[ "$WPOPENCLAW_FOUND" -eq 0 ]]; then
    echo
    read -rp "WPOpenClaw path (or press Enter to skip): " WPOC_PATH
    if [[ -n "$WPOC_PATH" && -d "$WPOC_PATH" ]]; then
      WPOPENCLAW_ROOT="$WPOC_PATH"
      WPOPENCLAW_FOUND=1
      log "  WPOpenClaw set to $WPOPENCLAW_ROOT"
    fi
  fi
fi

# -------------------------------------------------------------------
# Install missing systems (with user confirmation)
# -------------------------------------------------------------------
install_missing() {
  local name="$1" installer="$2"

  if [[ "$INTERACTIVE" -eq 1 ]]; then
    echo
    read -rp "Install $name now? [y/N] " confirm
    if [[ ! "$confirm" =~ ^[Yy] ]]; then
      log "  Skipping $name installation."
      return 1
    fi
  fi

  log "  Installing $name..."
  if eval "$installer" >>"$LOG" 2>&1; then
    log "  $name installed successfully."
    return 0
  else
    log "  Warning: $name installation failed — check $LOG"
    return 1
  fi
}

if [[ "$BRT_FOUND" -eq 0 ]]; then
  if [[ -f "$BRT_ROOT/installer.sh" ]]; then
    install_missing "BRT" "bash $BRT_ROOT/installer.sh --auto" && BRT_FOUND=1
  fi
fi

if [[ "$OPENCLAW_FOUND" -eq 0 ]]; then
  install_missing "OpenClaw" "curl -fsSL https://openclaw.ai/install.sh | bash" && OPENCLAW_FOUND=1
fi

if [[ "$OLLAMA_FOUND" -eq 0 ]]; then
  install_missing "Ollama" "curl -fsSL https://ollama.ai/install.sh | sh" && OLLAMA_FOUND=1
fi

# -------------------------------------------------------------------
# Write bridge config
# -------------------------------------------------------------------
log "Writing bridge config to $BRIDGE_ENV..."

cat > "$BRIDGE_ENV" << EOF
# BRT Three-System Bridge Configuration
# Auto-generated by install-bridge.sh on $(date -Iseconds)
#
# Each system keeps its own config — this file only holds bridge wiring.
# Edit paths below if systems are in non-default locations.

# System locations
BRT_ROOT=$BRT_ROOT
OPENCLAW_ROOT=${OPENCLAW_ROOT:-~/.openclaw}
WPOPENCLAW_ROOT=${WPOPENCLAW_ROOT:-}

# Ports (each system's defaults — change if you've customised them)
BRT_API_PORT=$BRT_API_PORT
BRT_FRONTEND_PORT=$BRT_FRONTEND_PORT
OPENCLAW_GATEWAY_PORT=$OPENCLAW_GATEWAY_PORT
WPOPENCLAW_PORT=$WPOPENCLAW_PORT
OLLAMA_PORT=$OLLAMA_PORT

# Optional BRT API authentication (set to enable bearer token auth)
BRT_API_KEY=

# Ollama model for BRT substrate verification
OLLAMA_MODEL=llama3.1
EOF

log "  Bridge config written."

# -------------------------------------------------------------------
# Register BRT plugin with OpenClaw
# -------------------------------------------------------------------
PLUGIN_DIR="$BRT_ROOT/openclaw-plugin"

if [[ "$OPENCLAW_FOUND" -eq 1 && -d "$PLUGIN_DIR" ]]; then
  log "Registering BRT plugin with OpenClaw..."

  # Check if plugin has been built
  if [[ ! -d "$PLUGIN_DIR/dist" ]]; then
    if [[ -f "$PLUGIN_DIR/package.json" ]]; then
      log "  Building BRT OpenClaw plugin..."
      (cd "$PLUGIN_DIR" && npm install && npm run build) >>"$LOG" 2>&1 \
        || log "  Warning: Plugin build failed — check $LOG"
    fi
  fi

  # Symlink plugin into OpenClaw extensions
  if command -v openclaw >/dev/null 2>&1; then
    openclaw plugins install -l "$PLUGIN_DIR" >>"$LOG" 2>&1 \
      || log "  Warning: Plugin registration failed. Try manually: openclaw plugins install -l $PLUGIN_DIR"
    log "  BRT plugin registered with OpenClaw."
  else
    # Manual symlink fallback
    OPENCLAW_EXT="$HOME/.openclaw/extensions"
    mkdir -p "$OPENCLAW_EXT"
    if [[ ! -L "$OPENCLAW_EXT/brt-plugin" ]]; then
      ln -sf "$PLUGIN_DIR" "$OPENCLAW_EXT/brt-plugin"
      log "  BRT plugin symlinked to $OPENCLAW_EXT/brt-plugin"
    fi
  fi
fi

# -------------------------------------------------------------------
# Verify OpenClaw local LLM autodetection
# -------------------------------------------------------------------
if [[ "$OPENCLAW_FOUND" -eq 1 && "$OLLAMA_FOUND" -eq 1 ]]; then
  log "Verifying OpenClaw local LLM autodetection..."
  if command -v ollama >/dev/null 2>&1 && ollama list >/dev/null 2>&1; then
    MODEL_COUNT=$(ollama list 2>/dev/null | tail -n +2 | wc -l)
    log "  Ollama has $MODEL_COUNT model(s) available for OpenClaw autodetection."
  else
    log "  Ollama running but no models loaded. Pull a model: ollama pull llama3.1"
  fi
fi

# -------------------------------------------------------------------
# Summary
# -------------------------------------------------------------------
echo
echo "==========================================================="
echo "  BRT Three-System Bridge — Setup Complete"
echo "==========================================================="
echo
echo "  Config:  $BRIDGE_ENV"
echo "  Log:     $LOG"
echo
echo "  Systems:"
[[ "$BRT_FOUND" -eq 1 ]]        && echo "    [OK] BRT          → http://localhost:$BRT_API_PORT/api/health"
[[ "$OPENCLAW_FOUND" -eq 1 ]]   && echo "    [OK] OpenClaw     → ws://127.0.0.1:$OPENCLAW_GATEWAY_PORT (primary GUI)"
[[ "$WPOPENCLAW_FOUND" -eq 1 ]] && echo "    [OK] WPOpenClaw   → http://localhost:$WPOPENCLAW_PORT (optional)"
[[ "$OLLAMA_FOUND" -eq 1 ]]     && echo "    [OK] Ollama       → http://localhost:$OLLAMA_PORT (autodetected by OpenClaw)"
echo

# Check plugin registration
BRT_PLUGIN_BUILT=0
if [[ -f "$PLUGIN_DIR/dist/index.js" ]]; then
  BRT_PLUGIN_BUILT=1
  echo "    [OK] BRT Plugin   → built + registered"
else
  echo "    [--] BRT Plugin   → not built (cd openclaw-plugin && npm run build)"
fi
echo
echo "  Quick start (OpenClaw default GUI — recommended):"
echo "    cd $BRT_ROOT && npm run dev:full    # Start BRT API + frontend"
echo "    openclaw                            # Launch OpenClaw GUI (autodetects Ollama)"
echo "    bash bridge/bridge-status.sh        # Check all systems"
echo
echo "  Data ingestion:"
echo "    python scripts/update_constants.py          # Check for data updates"
echo "    python scripts/ingest_and_rerun.py --apply  # Full update cycle"
echo
echo "  WPOpenClaw integration (optional):"
echo "    See docs/WPOPENCLAW_BRIDGE.md"
echo
