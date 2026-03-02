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

# -------------------------------------------------------------------
# 0. System package confirmation
# -------------------------------------------------------------------
DEPS=(
  software-properties-common
  git curl wget ca-certificates
  build-essential pkg-config
  cmake ninja-build
  gfortran
  m4
  libblas-dev liblapack-dev libopenblas-dev
  libffi-dev libssl-dev
  libsqlite3-dev
  libgmp-dev libmpfr-dev libmpc-dev libomp-dev libgsl-dev
  libquadmath0
  systemd-resolved
)

echo
echo "The following system packages will be installed (or upgraded):"
for p in "${DEPS[@]}"; do
  echo "  - $p"
done
echo
read -r -p "Proceed with installing these packages? [Y/n]: " ANSWER
ANSWER=${ANSWER:-Y}

if [[ "$ANSWER" =~ ^[Nn]$ ]]; then
  echo "Aborting at user request."
  exit 1
fi

# -------------------------------------------------------------------
# 1. System packages
# -------------------------------------------------------------------
log "Step 1/8: Installing system packages..."

sudo apt update >>"$LOG" 2>&1
sudo apt install -y "${DEPS[@]}" >>"$LOG" 2>&1

# -------------------------------------------------------------------
# 2. DNS via systemd-resolved
# -------------------------------------------------------------------
log "Step 2/8: Configuring DNS using systemd-resolved..."

sudo systemctl enable systemd-resolved >>"$LOG" 2>&1 || true
sudo systemctl start systemd-resolved >>"$LOG" 2>&1 || true

sudo bash -c 'cat > /etc/systemd/resolved.conf' <<EOF
[Resolve]
DNS=1.1.1.1
FallbackDNS=8.8.8.8
EOF

sudo systemctl restart systemd-resolved >>"$LOG" 2>&1 || true
sudo ln -sf /run/systemd/resolve/stub-resolv.conf /etc/resolv.conf >>"$LOG" 2>&1 || true

ping -c 3 github.com >>"$LOG" 2>&1 || log "Warning: DNS ping failed, continuing."

# -------------------------------------------------------------------
# 3. Python 3.10 via deadsnakes + venv
# -------------------------------------------------------------------
log "Step 3/8: Installing Python 3.10 via deadsnakes..."

if ! command -v python3.10 >/dev/null 2>&1; then
  sudo add-apt-repository -y ppa:deadsnakes/ppa >>"$LOG" 2>&1
  sudo apt update >>"$LOG" 2>&1
  sudo apt install -y python3.10 python3.10-venv python3.10-dev >>"$LOG" 2>&1
fi

PYTHON_BIN="/usr/bin/python3.10"
mkdir -p "$HOME/BRT"
VENV_DIR="$HOME/BRT/.venv"

log "Creating Python venv at $VENV_DIR..."
if [[ ! -d "$VENV_DIR" ]]; then
  "$PYTHON_BIN" -m venv "$VENV_DIR" >>"$LOG" 2>&1
fi

"$VENV_DIR/bin/pip" install --upgrade pip wheel setuptools >>"$LOG" 2>&1

# -------------------------------------------------------------------
# 4. Node.js via nvm (Node 20)
# -------------------------------------------------------------------
log "Step 4/8: Installing Node.js (nvm + Node 20)..."

if [[ ! -d "$HOME/.nvm" ]]; then
  curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.7/install.sh | bash >>"$LOG" 2>&1
fi

export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"

if ! nvm ls 20 >/dev/null 2>&1; then
  nvm install 20 >>"$LOG" 2>&1
fi
nvm use 20 >>"$LOG" 2>&1
nvm alias default 20 >>"$LOG" 2>&1

# -------------------------------------------------------------------
# 5. Julia 1.10.4 tarball
# -------------------------------------------------------------------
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

# -------------------------------------------------------------------
# 6. Clone / update BRT repo
# -------------------------------------------------------------------
log "Step 6/8: Cloning or updating BRT repo into ~/BRT..."

cd "$HOME"

if [[ ! -d "$HOME/BRT/.git" ]]; then
  log "BRT repo not found — cloning fresh copy..."
  rm -rf "$HOME/BRT"
  git clone https://github.com/WPOpenClaw/BRT.git "$HOME/BRT" >>"$LOG" 2>&1
else
  cd "$HOME/BRT"

  if ! git diff --quiet || ! git diff --cached --quiet; then
    log "Local changes detected in BRT repo."
    echo
    echo "The BRT folder contains local modifications."
    echo "Choose an option:"
    echo "  1) Keep current local version (default)"
    echo "  2) Discard local changes and pull latest from GitHub"
    echo -n "Enter choice [1/2]: "
    read -r choice

    if [[ "$choice" == "2" ]]; then
      log "Resetting repo and pulling latest..."
      git reset --hard HEAD >>"$LOG" 2>&1
      git pull --rebase >>"$LOG" 2>&1 || log "Warning: git pull failed, continuing with existing checkout."
    else
      log "Keeping current local version."
    fi

  else
    log "No local changes — pulling latest..."
    git pull --rebase >>"$LOG" 2>&1 || log "Warning: git pull failed, continuing with existing checkout."
  fi
fi

cd "$HOME/BRT"

# -------------------------------------------------------------------
# 7. Python & JS dependencies
# -------------------------------------------------------------------
log "Step 7/8: Installing Python and JS dependencies..."

if [[ -f "requirements.txt" ]]; then
  "$VENV_DIR/bin/pip" install -r requirements.txt >>"$LOG" 2>&1
else
  log "Warning: requirements.txt not found, skipping Python deps."
fi

if [[ -f "package.json" ]]; then
  npm install >>"$LOG" 2>&1
else
  log "Warning: package.json not found, skipping JS deps."
fi

# -------------------------------------------------------------------
# 8. Build sl2cfoam-next (two-pass build with Makefile patch)
# -------------------------------------------------------------------
log "Step 8/8: Building sl2cfoam-next stack..."

SL2C_PREFIX="$HOME/sl2cfoam-next"

if [[ "$MODE" == "full" ]]; then
  log "Full mode: removing existing sl2cfoam-next at $SL2C_PREFIX..."
  rm -rf "$SL2C_PREFIX"
fi

if [[ ! -x "scripts/build_sl2cfoam.sh" ]]; then
  log "Error: scripts/build_sl2cfoam.sh not found or not executable."
  exit 1
fi

# First build (clone + initial compile)
log "Running initial sl2cfoam-next build (clone + first compile)..."
bash scripts/build_sl2cfoam.sh --prefix "$SL2C_PREFIX" --blas system >>"$LOG" 2>&1

# Patch Makefile
log "Patching sl2cfoam-next Makefile for missing symbols..."

MAKEFILE="$SL2C_PREFIX/Makefile"

if [[ -f "$MAKEFILE" ]]; then
  sed -i 's|^lib/libsl2cfoam.so:.*|lib/libsl2cfoam.so: $(OBJ)|' "$MAKEFILE"
  sed -i 's|$(CC) -shared -o $@.*|$(CC) -shared -o $@ $(OBJ) -lopenblas -lm -lgmp -lmpfr -lmpc -lgsl -lgslcblas|' "$MAKEFILE"

  sed -i 's|^bin/lib_test:.*|bin/lib_test: $(OBJ)|' "$MAKEFILE"
  sed -i 's|$(CC) -o $@.*|$(CC) -o $@ $(OBJ) -lopenblas -lm -lgmp -lmpfr -lmpc -lgsl -lgslcblas|' "$MAKEFILE"

  log "Makefile patched successfully."

  log "Rebuilding sl2cfoam-next with patched Makefile..."
  bash scripts/build_sl2cfoam.sh --prefix "$SL2C_PREFIX" --blas system >>"$LOG" 2>&1
else
  log "Warning: Makefile not found — cannot patch."
fi

# -------------------------------------------------------------------
# Automatic Julia package setup
# -------------------------------------------------------------------
log "Running Julia package setup..."

julia -e "using Pkg; Pkg.develop(path=\"$SL2C_PREFIX/julia\"); Pkg.add(\"JSON\")" >>"$LOG" 2>&1

# -------------------------------------------------------------------
# Environment configuration
# -------------------------------------------------------------------
log "Writing environment configuration to ~/BRT/env.sh and updating ~/.bashrc..."

ENV_FILE="$HOME/BRT/env.sh"

cat > "$ENV_FILE" << 'EOF'
# BRT + sl2cfoam-next environment

export JULIA_HOME="$HOME/julia"
export PATH="$JULIA_HOME/bin:$PATH"
export JULIA_NUM_THREADS="$(nproc)"
export JULIA_CPU_TARGET="native"

export SL2CFOAM_ROOT="$HOME/sl2cfoam-next"
export LD_LIBRARY_PATH="$SL2CFOAM_ROOT/lib:${LD_LIBRARY_PATH:-}"
export LIBRARY_PATH="$SL2CFOAM_ROOT/lib:${LIBRARY_PATH:-}"
export CPATH="$SL2CFOAM_ROOT/include:${CPATH:-}"

export WIGXJPF_ROOT="$SL2CFOAM_ROOT/ext/wigxjpf"
export FASTWIGXJ_ROOT="$SL2CFOAM_ROOT/ext/fastwigxj"

export JULIA_LOAD_PATH="$SL2CFOAM_ROOT/julia:${JULIA_LOAD_PATH:-}"

export PYTHONPATH="$HOME/BRT:${PYTHONPATH:-}"

export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
EOF

if ! grep -q 'source "$HOME/BRT/env.sh"' "$HOME/.bashrc" 2>/dev/null; then
  echo 'source "$HOME/BRT/env.sh"' >> "$HOME/.bashrc"
fi

log "Installer finished successfully."
echo
echo "=== BRT + sl2cfoam-next environment ready ==="
echo "Mode: $MODE"
echo "Log file: $LOG"
echo
echo "Open a new shell or run:"
echo "  source \$HOME/BRT/env.sh"
echo
echo "Then try:"
echo "  julia -e 'using SL2Cfoam'"
echo "  python gap16_full_vertex.py"
