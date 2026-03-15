#!/usr/bin/env bash
# BRT Three-System Bridge — Health Check
#
# Pings all three systems + Ollama and reports status.
# Run after install-bridge.sh or any time you need to verify connectivity.
#
# Usage:
#   bash bridge/bridge-status.sh
#   bash bridge/bridge-status.sh --json     # machine-readable output

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRIDGE_ENV="$SCRIPT_DIR/.env.bridge"

# Load bridge config if it exists
if [[ -f "$BRIDGE_ENV" ]]; then
  set -a
  source "$BRIDGE_ENV"
  set +a
fi

# Defaults
BRT_API_PORT="${BRT_API_PORT:-3001}"
OPENCLAW_GATEWAY_PORT="${OPENCLAW_GATEWAY_PORT:-18789}"
WPOPENCLAW_PORT="${WPOPENCLAW_PORT:-8080}"
OLLAMA_PORT="${OLLAMA_PORT:-11434}"

JSON_MODE=0
[[ "${1:-}" == "--json" ]] && JSON_MODE=1

PASS=0
FAIL=0
RESULTS=()

check() {
  local name="$1" url="$2" expected="$3"
  local status="DOWN" detail=""

  response=$(curl -s -o /dev/null -w "%{http_code}" --connect-timeout 3 "$url" 2>/dev/null) || response="000"

  if [[ "$response" == "$expected" ]] || [[ "$response" =~ ^2[0-9][0-9]$ ]]; then
    status="UP"
    PASS=$((PASS + 1))
    detail="HTTP $response"
  else
    FAIL=$((FAIL + 1))
    if [[ "$response" == "000" ]]; then
      detail="Connection refused"
    else
      detail="HTTP $response"
    fi
  fi

  if [[ "$JSON_MODE" -eq 0 ]]; then
    if [[ "$status" == "UP" ]]; then
      echo "  [UP]   $name  ($detail)"
    else
      echo "  [DOWN] $name  ($detail)"
    fi
  fi

  RESULTS+=("{\"name\":\"$name\",\"status\":\"$status\",\"detail\":\"$detail\",\"url\":\"$url\"}")
}

if [[ "$JSON_MODE" -eq 0 ]]; then
  echo "=== BRT Bridge Status Check ==="
  echo
fi

# Check each system
check "BRT API"     "http://localhost:$BRT_API_PORT/api/health" "200"
check "BRT Frontend" "http://localhost:${BRT_FRONTEND_PORT:-3000}/" "200"
check "Ollama"       "http://localhost:$OLLAMA_PORT/api/tags" "200"
check "WPOpenClaw"   "http://localhost:$WPOPENCLAW_PORT/" "200"

# OpenClaw uses WebSocket — check if the process is running instead
OPENCLAW_STATUS="DOWN"
OPENCLAW_DETAIL="Not running"
if pgrep -f "openclaw" >/dev/null 2>&1; then
  OPENCLAW_STATUS="UP"
  OPENCLAW_DETAIL="Process running"
  PASS=$((PASS + 1))
elif ss -tlnp 2>/dev/null | grep -q ":$OPENCLAW_GATEWAY_PORT "; then
  OPENCLAW_STATUS="UP"
  OPENCLAW_DETAIL="Port $OPENCLAW_GATEWAY_PORT listening"
  PASS=$((PASS + 1))
else
  FAIL=$((FAIL + 1))
fi

if [[ "$JSON_MODE" -eq 0 ]]; then
  if [[ "$OPENCLAW_STATUS" == "UP" ]]; then
    echo "  [UP]   OpenClaw Gateway  ($OPENCLAW_DETAIL)"
  else
    echo "  [DOWN] OpenClaw Gateway  ($OPENCLAW_DETAIL)"
  fi
fi

RESULTS+=("{\"name\":\"OpenClaw Gateway\",\"status\":\"$OPENCLAW_STATUS\",\"detail\":\"$OPENCLAW_DETAIL\"}")

# BRT OpenClaw Plugin check
BRT_ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
PLUGIN_STATUS="NOT_BUILT"
PLUGIN_DETAIL="dist/index.js missing"
if [[ -f "$BRT_ROOT_DIR/openclaw-plugin/dist/index.js" ]]; then
  PLUGIN_STATUS="BUILT"
  PLUGIN_DETAIL="dist/index.js present"
  if [[ -L "$HOME/.openclaw/extensions/brt-plugin" ]] || command -v openclaw >/dev/null 2>&1; then
    PLUGIN_STATUS="REGISTERED"
    PLUGIN_DETAIL="Built + registered"
  fi
fi

if [[ "$JSON_MODE" -eq 0 ]]; then
  echo "  [${PLUGIN_STATUS}] BRT Plugin  ($PLUGIN_DETAIL)"
fi
RESULTS+=("{\"name\":\"BRT Plugin\",\"status\":\"$PLUGIN_STATUS\",\"detail\":\"$PLUGIN_DETAIL\"}")

# Local LLM detection (Ollama models)
LLM_STATUS="NONE"
LLM_DETAIL="No models"
if command -v ollama >/dev/null 2>&1 && ollama list >/dev/null 2>&1; then
  MODEL_COUNT=$(ollama list 2>/dev/null | tail -n +2 | wc -l)
  if [[ "$MODEL_COUNT" -gt 0 ]]; then
    MODELS=$(ollama list 2>/dev/null | tail -n +2 | awk '{print $1}' | head -3 | tr '\n' ', ' | sed 's/,$//')
    LLM_STATUS="AVAILABLE"
    LLM_DETAIL="$MODEL_COUNT model(s): $MODELS"
  fi
fi

if [[ "$JSON_MODE" -eq 0 ]]; then
  echo "  [${LLM_STATUS}] Local LLMs  ($LLM_DETAIL)"
fi
RESULTS+=("{\"name\":\"Local LLMs\",\"status\":\"$LLM_STATUS\",\"detail\":\"$LLM_DETAIL\"}")

# GPU check
if [[ "$JSON_MODE" -eq 0 ]]; then
  echo
  if command -v nvidia-smi >/dev/null 2>&1; then
    GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
    GPU_UTIL=$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader 2>/dev/null | head -1)
    GPU_MEM=$(nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader 2>/dev/null | head -1)
    echo "  GPU: $GPU_NAME | Util: $GPU_UTIL | Mem: $GPU_MEM"
  else
    echo "  GPU: Not detected"
  fi
fi

# Summary
TOTAL=$((PASS + FAIL))

if [[ "$JSON_MODE" -eq 1 ]]; then
  echo "{\"timestamp\":\"$(date -Iseconds)\",\"up\":$PASS,\"down\":$FAIL,\"total\":$TOTAL,\"systems\":[$(IFS=,; echo "${RESULTS[*]}")]}"
else
  echo
  echo "  Status: $PASS/$TOTAL systems up"
  if [[ "$FAIL" -gt 0 ]]; then
    echo "  Run install-bridge.sh to set up missing systems."
  else
    echo "  All systems connected."
  fi
fi
