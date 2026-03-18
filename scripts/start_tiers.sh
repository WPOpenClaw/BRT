#!/usr/bin/env bash
# BRT Model Tier Launcher
#
# Start, stop, and check the READ/WRITE model tiers.
# Each tier runs as a background lan_serve.py process.
#
# Usage:
#   bash scripts/start_tiers.sh reason    # start WRITE tier (DeepSeek-R1 14B, port 5000)
#   bash scripts/start_tiers.sh fast      # start READ  tier (Dolphin 8B, port 5001)
#   bash scripts/start_tiers.sh both      # start both (swaps models — only 1 GPU at a time)
#   bash scripts/start_tiers.sh stop      # stop all tiers
#   bash scripts/start_tiers.sh status    # health check
#   bash scripts/start_tiers.sh swap      # stop current, start the other tier
#
# NOTE: With 16GB VRAM you run ONE tier at a time. "both" starts reason,
# waits for it to stop, then starts fast. Use "swap" to switch.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
PID_DIR="$BRT_ROOT/.pids"
mkdir -p "$PID_DIR"

PYTHON_CMD="${PYTHON_CMD:-python3}"

# -------------------------------------------------------------------
# Helpers
# -------------------------------------------------------------------
tier_pid_file() {
  echo "$PID_DIR/tier_${1}.pid"
}

tier_log_file() {
  echo "$BRT_ROOT/logs/tier_${1}.log"
}

is_running() {
  local pidfile
  pidfile="$(tier_pid_file "$1")"
  if [[ -f "$pidfile" ]]; then
    local pid
    pid=$(cat "$pidfile")
    if kill -0 "$pid" 2>/dev/null; then
      return 0
    fi
    # Stale pid file
    rm -f "$pidfile"
  fi
  return 1
}

start_tier() {
  local tier="$1"

  if is_running "$tier"; then
    local pid
    pid=$(cat "$(tier_pid_file "$tier")")
    echo "  [RUNNING] $tier tier already running (PID $pid)"
    return 0
  fi

  local logfile
  logfile="$(tier_log_file "$tier")"
  mkdir -p "$(dirname "$logfile")"

  echo "  Starting $tier tier..."
  nohup "$PYTHON_CMD" "$BRT_ROOT/server/lan_serve.py" --preset "$tier" \
    >> "$logfile" 2>&1 &
  local pid=$!

  echo "$pid" > "$(tier_pid_file "$tier")"
  echo "  [$tier] PID $pid — log: $logfile"

  # Wait a moment for the server to start loading
  sleep 2

  if ! kill -0 "$pid" 2>/dev/null; then
    echo "  [FAILED] $tier tier exited immediately. Check $logfile"
    rm -f "$(tier_pid_file "$tier")"
    return 1
  fi

  echo "  [$tier] Model loading... (this takes 30-120s for first load)"
  echo "  [$tier] Monitor: tail -f $logfile"
}

stop_tier() {
  local tier="$1"
  local pidfile
  pidfile="$(tier_pid_file "$tier")"

  if [[ ! -f "$pidfile" ]]; then
    echo "  [$tier] Not running."
    return 0
  fi

  local pid
  pid=$(cat "$pidfile")
  if kill -0 "$pid" 2>/dev/null; then
    echo "  [$tier] Stopping PID $pid..."
    kill "$pid"
    # Wait up to 10s for graceful shutdown
    for i in $(seq 1 10); do
      if ! kill -0 "$pid" 2>/dev/null; then
        break
      fi
      sleep 1
    done
    # Force kill if still alive
    if kill -0 "$pid" 2>/dev/null; then
      kill -9 "$pid" 2>/dev/null || true
    fi
    echo "  [$tier] Stopped."
  else
    echo "  [$tier] Already stopped (stale PID file)."
  fi
  rm -f "$pidfile"
}

check_health() {
  local tier="$1" port="$2"
  local status="OFFLINE"
  local model="—"

  if is_running "$tier"; then
    # Try health endpoint
    if curl -s --connect-timeout 2 "http://localhost:$port/health" >/dev/null 2>&1; then
      status="ALIVE"
      model=$(curl -s --connect-timeout 2 "http://localhost:$port/status" 2>/dev/null \
        | "$PYTHON_CMD" -c "import sys,json; print(json.load(sys.stdin).get('model','?'))" 2>/dev/null \
        || echo "loading...")
    else
      status="LOADING"
      model="(model loading...)"
    fi
  fi

  printf "  %-8s %-10s port %-5s %s\n" "[$status]" "$tier" "$port" "$model"
}

# -------------------------------------------------------------------
# Commands
# -------------------------------------------------------------------
CMD="${1:-status}"

case "$CMD" in
  reason)
    echo "=== Starting WRITE tier (reason) ==="
    start_tier "reason"
    ;;

  fast)
    echo "=== Starting READ tier (fast) ==="
    start_tier "fast"
    ;;

  both)
    echo "=== Starting both tiers ==="
    echo "  NOTE: With 16GB VRAM, only one model fits at a time."
    echo "  Starting reason tier first. Stop it before starting fast."
    echo
    start_tier "reason"
    echo
    echo "  When done with reason tier:"
    echo "    bash scripts/start_tiers.sh swap"
    ;;

  stop)
    echo "=== Stopping all tiers ==="
    stop_tier "reason"
    stop_tier "fast"
    # Also kill any orphaned lan_serve.py processes
    if pgrep -f "lan_serve.py" >/dev/null 2>&1; then
      echo "  Cleaning up orphaned lan_serve.py processes..."
      pkill -f "lan_serve.py" 2>/dev/null || true
    fi
    echo "  All tiers stopped."
    ;;

  swap)
    echo "=== Swapping tiers ==="
    if is_running "reason"; then
      stop_tier "reason"
      echo
      sleep 2
      start_tier "fast"
    elif is_running "fast"; then
      stop_tier "fast"
      echo
      sleep 2
      start_tier "reason"
    else
      echo "  No tier running. Starting reason tier..."
      start_tier "reason"
    fi
    ;;

  status)
    echo "=== BRT Model Tier Status ==="
    echo
    check_health "fast" "5001"
    check_health "reason" "5000"
    echo

    # GPU utilization
    if command -v nvidia-smi >/dev/null 2>&1; then
      GPU_UTIL=$(nvidia-smi --query-gpu=utilization.gpu --format=csv,noheader 2>/dev/null | head -1)
      GPU_MEM=$(nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader 2>/dev/null | head -1)
      echo "  GPU: $GPU_UTIL utilization | Memory: $GPU_MEM"
    fi
    echo

    # Model router test
    echo "  Routing test:"
    "$PYTHON_CMD" "$BRT_ROOT/server/model_router.py" test 2>/dev/null || echo "    (model router unavailable)"
    ;;

  restart)
    echo "=== Restarting tiers ==="
    if is_running "reason"; then
      stop_tier "reason"
      sleep 2
      start_tier "reason"
    fi
    if is_running "fast"; then
      stop_tier "fast"
      sleep 2
      start_tier "fast"
    fi
    ;;

  *)
    echo "Usage: bash scripts/start_tiers.sh {reason|fast|both|stop|swap|status|restart}"
    echo
    echo "  reason   Start WRITE tier (DeepSeek-R1 14B, port 5000)"
    echo "  fast     Start READ  tier (Dolphin 8B, port 5001)"
    echo "  both     Start reason first (swap to fast later)"
    echo "  stop     Stop all tiers"
    echo "  swap     Stop current tier, start the other one"
    echo "  status   Check tier health + GPU usage"
    echo "  restart  Restart running tiers"
    exit 1
    ;;
esac
