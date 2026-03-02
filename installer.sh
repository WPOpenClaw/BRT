# chmod +x installer.sh
# ./installer.sh          # fast mode (only build if missing)
# ./installer.sh --fast   # same as above
# ./installer.sh --full   # wipe builds and rebuild everything

#!/usr/bin/env bash
set -euo pipefail

MODE="fast"
LOG="$HOME/BRT_install.log"

if [[ "${1:-}" == "--full" ]]; then
  MODE="full"
elif [[ "${1:-}" == "--fast" ]]; then
  MODE="fast"
fi

echo "=== BRT Scientific Environment Installer (mode: $MODE) ==="
echo "Log: $LOG"
echo "Started: $(date)" | tee "$LOG"

log() {
  echo "[$(date +'%H:%M:%S')] $*" | tee -a "$LOG"
}

estimate() {
  # $1 = label, $2 = rough minutes
  log "$1 (estimated $2 minutes)..."
}

# ---------- 1. System packages ----------

log "Step 1/8: Installing system packages..."
sudo apt update >>"$LOG" 2>&1
sudo apt install -y \
  software-properties-common \
  git curl wget ca-certificates \
  build-essential pkg-config \
  cmake ninja-build \
  gfortran \
  libblas-dev liblapack-dev \
  libffi-dev libssl-dev \
  libsqlite3-dev \
  make resolvconf >>"$LOG" 2>&1

# ---------- 2. DNS sanity ----------

log "Step 2/8: Configuring DNS (resolvconf + Cloudflare)..."
sudo systemctl enable resolvconf.service >>"$LOG" 2>&1 || true
sudo systemctl start resolvconf.service >>"$LOG" 2>&1 || true
echo "nameserver 1.1.1.1" | sudo tee /etc/resolvconf/resolv.conf.d/head >/dev/null
sudo resolvconf -u >>"$LOG" 2>&1 || true
ping -c 3 github.com >>"$LOG" 2>&1 || log "Warning: ping github.com failed, but continuing."

# ---------- 3. Python 3.10 via deadsnakes ----------

log "Step 3/8: Installing Python 3.10 via deadsnakes..."
if ! command -v python3.10 >/dev/null 2>&1; then
  sudo add-apt-repository -y ppa:deadsnakes/ppa >>"$LOG" 2>&1
  sudo apt update >>"$LOG" 2>&1
  sudo apt install -y python3.10 python3.10-venv python3.10-dev >>"$LOG" 2>&1
fi

PYTHON_BIN="/usr/bin/python3.10"
VENV_DIR="$HOME/BRT/.venv"

log "Creating Python venv at $VENV_DIR..."
mkdir -p "$HOME/BRT"
if [[ ! -d "$VENV_DIR" ]]; then
  "$PYTHON_BIN" -m venv "$VENV_DIR" >>"$LOG" 2>&1
fi
# shellcheck disable=SC1090
source "$VENV_DIR/bin/activate"
pip install --upgrade pip wheel setuptools >>"$LOG" 2>&1

# ---------- 4. Node.js via nvm (Node 20) ----------

log "Step 4/8: Installing Node.js (nvm + Node 20)..."
if [[ ! -d "$HOME/.nvm" ]]; then
  curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash >>"$LOG" 2>&1
fi

export NVM_DIR="$HOME/.nvm"
# shellcheck disable=SC1090
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"

if ! nvm ls 20 >/dev/null 2>&1; then
  nvm install 20 >>"$LOG" 2>&1
fi
nvm use 20 >>"$LOG" 2>&1
nvm alias default 20 >>"$LOG" 2>&1

# ---------- 5. Julia 1.10.4 tarball ----------

log "Step 5/8: Installing Julia 1.10.4 (tarball)..."
JULIA_VERSION="1.10.4"
JULIA_DIR="$HOME/julia"
if [[ ! -d "$JULIA_DIR" ]]; then
  mkdir -p "$JULIA_DIR"
  cd "$HOME"
  J_TARBALL="julia-$JULIA_VERSION-linux-x86_64.tar.gz"
  if [[ ! -f "$J_TARBALL" ]]; then
    curl -L "https://julialang-s3.julialang.org/bin/linux/x64/1.10/$J_TARBALL" -o "$J_TARBALL" >>"$LOG" 2>&1
  fi
  tar -xzf "$J_TARBALL" >>"$LOG" 2>&1
  mv "julia-$JULIA_VERSION" "$JULIA_DIR"
fi

export JULIA_HOME="$JULIA_DIR"
export PATH="$JULIA_HOME/bin:$PATH"
export JULIA_NUM_THREADS="$(nproc)"
export JULIA_CPU_TARGET="native"

# ---------- 6. Clone / update BRT repo ----------

log "Step 6/8: Cloning or updating BRT repo into ~/BRT..."
cd "$HOME"
if [[ ! -d "$HOME/BRT/.git" ]]; then
  rm -rf "$HOME/BRT"
  git clone https://github.com/WPOpenClaw/BRT.git "$HOME/BRT" >>"$LOG" 2>&1
else
  cd "$HOME/BRT"
  git pull --rebase >>"$LOG" 2>&1 || log "Warning: git pull failed, continuing with existing checkout."
fi

cd "$HOME/BRT"

# ---------- 7. Python & JS dependencies ----------

log "Step 7/8: Installing Python and JS dependencies..."
# Python requirements
if [[ -f "requirements.txt" ]]; then
  pip install -r requirements.txt >>"$LOG" 2>&1
else
  log "Warning: requirements.txt not found."
fi

# JS deps
if [[ -f "package.json" ]]; then
  npm install >>"$LOG" 2>&1
else
  log "Warning: package.json not found."
fi

# ---------- 8. Scientific builds (wigxjpf, fastwigxj, sl2cfoam-next) ----------

log "Step 8/8: Building scientific stack (wigxjpf, fastwigxj, sl2cfoam-next)..."

BUILD_DIR="$HOME/BRT/build"
WIG_DIR="$BUILD_DIR/wigxjpf"
FAST_DIR="$BUILD_DIR/fastwigxj"
SL2_DIR="$BUILD_DIR/sl2cfoam-next"

if [[ "$MODE" == "full" ]]; then
  log "Full mode: removing existing builds..."
  rm -rf "$WIG_DIR" "$FAST_DIR" "$SL2_DIR"
fi

mkdir -p "$BUILD_DIR"

build_wigxjpf() {
  if [[ -f "$WIG_DIR/lib/libwigxjpf.so" ]]; then
    log "wigxjpf already built, skipping."
    return
  fi
  estimate "Building wigxjpf" 3
  if [[ -f "scripts/install_wigxjpf.sh" ]]; then
    bash scripts/install_wigxjpf.sh >>"$LOG" 2>&1
  else
    log "Error: scripts/install_wigxjpf.sh not found."
    return 1
  fi
}

build_fastwigxj() {
  if [[ -f "$FAST_DIR/lib/libfastwigxj.so" ]]; then
    log "fastwigxj already built, skipping."
    return
  fi
  estimate "Building fastwigxj" 3
  if [[ -f "scripts/install_fastwigxj.sh" ]]; then
    bash scripts/install_fastwigxj.sh >>"$LOG" 2>&1
  else
    log "Error: scripts/install_fastwigxj.sh not found."
    return 1
  fi
}

build_sl2cfoam() {
  if [[ -f "$SL2_DIR/lib/libsl2cfoam.so" ]]; then
    log "sl2cfoam-next already built, skipping."
    return
  fi
  estimate "Building sl2cfoam-next" 10
  if [[ -f "scripts/install_sl2cfoam.sh" ]]; then
    bash scripts/install_sl2cfoam.sh >>"$LOG" 2>&1
  elif [[ -f "scripts/build_sl2cfoam.sh" ]]; then
    bash scripts/build_sl2cfoam.sh >>"$LOG" 2>&1
  else
    log "Error: sl2cfoam install script not found."
    return 1
  fi
}

build_wigxjpf
build_fastwigxj
build_sl2cfoam

# ---------- Environment file ----------

log "Writing environment configuration to ~/BRT/env.sh and updating ~/.bashrc..."

ENV_FILE="$HOME/BRT/env.sh"
cat > "$ENV_FILE" << 'EOF'
# BRT scientific environment

# Julia
export JULIA_HOME="$HOME/julia"
export PATH="$JULIA_HOME/bin:$PATH"
export JULIA_NUM_THREADS="$(nproc)"
export JULIA_CPU_TARGET="native"

# wigxjpf
export WIGXJPF_ROOT="$HOME/BRT/build/wigxjpf"
export LD_LIBRARY_PATH="$WIGXJPF_ROOT/lib:${LD_LIBRARY_PATH:-}"
export LIBRARY_PATH="$WIGXJPF_ROOT/lib:${LIBRARY_PATH:-}"
export CPATH="$WIGXJPF_ROOT/include:${CPATH:-}"

# fastwigxj
export FASTWIGXJ_ROOT="$HOME/BRT/build/fastwigxj"
export LD_LIBRARY_PATH="$FASTWIGXJ_ROOT/lib:${LD_LIBRARY_PATH:-}"
export LIBRARY_PATH="$FASTWIGXJ_ROOT/lib:${LIBRARY_PATH:-}"
export CPATH="$FASTWIGXJ_ROOT/include:${CPATH:-}"

# sl2cfoam-next
export SL2CFOAM_ROOT="$HOME/BRT/build/sl2cfoam-next"
export LD_LIBRARY_PATH="$SL2CFOAM_ROOT/lib:${LD_LIBRARY_PATH:-}"
export LIBRARY_PATH="$SL2CFOAM_ROOT/lib:${LIBRARY_PATH:-}"
export CPATH="$SL2CFOAM_ROOT/include:${CPATH:-}"
export JULIA_LOAD_PATH="$SL2CFOAM_ROOT/lib:${JULIA_LOAD_PATH:-}"

# Python
export PYTHONPATH="$HOME/BRT:${PYTHONPATH:-}"

# Node (nvm default)
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
EOF

if ! grep -q 'source "$HOME/BRT/env.sh"' "$HOME/.bashrc" 2>/dev/null; then
  echo 'source "$HOME/BRT/env.sh"' >> "$HOME/.bashrc"
fi

log "Installer finished successfully."
echo
echo "=== BRT environment ready ==="
echo "Mode: $MODE"
echo "Log file: $LOG"
echo
echo "Open a new shell or run:"
echo "  source \$HOME/BRT/env.sh"
echo
echo "Then you can, for example:"
echo "  cd \$HOME/BRT"
echo "  npm run dev"
echo "or"
echo "  python gap16_full_vertex.py"
