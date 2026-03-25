#!/usr/bin/env bash
# BRT Scientific Environment Installer
#
# Usage:
#   chmod +x installer.sh
#   ./installer.sh              # fast mode (only build if missing)
#   ./installer.sh --fast       # same as above
#   ./installer.sh --full       # wipe builds and rebuild everything (preserves cached artifacts)
#   ./installer.sh --auto       # non-interactive mode (skip all prompts, code-only update)
#   ./installer.sh --gpu        # force CUDA/GPU setup (JAX+CUDA, CUDA.jl) even without auto-detection
#   ./installer.sh --uninstall  # remove all installed components
#
# On existing installs, Step 3 offers three update options:
#   1) Update CODE only — pulls latest code, keeps all local results untouched
#   2) Full pull — pulls code + results, backs up old results to public/backups/<date>/
#   3) Skip — no git operations, keep everything as-is
# --auto defaults to option 1 (code-only, safest).

set -euo pipefail

MODE="fast"
INTERACTIVE=1
FORCE_GPU=0
VERIFY=0
VERIFY_TIER="light"
LOG="$HOME/BRT_install.log"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --full) MODE="full"; shift ;;
    --fast) MODE="fast"; shift ;;
    --uninstall) MODE="uninstall"; shift ;;
    --auto) INTERACTIVE=0; shift ;;
    --gpu) FORCE_GPU=1; shift ;;
    --verify) VERIFY=1; shift ;;
    --verify-tier) VERIFY=1; VERIFY_TIER="$2"; shift 2 ;;
    -h|--help)
      echo "Usage: ./installer.sh [--fast|--full|--uninstall] [--auto] [--gpu]"
      echo "  --fast       Only build components that are missing (default)"
      echo "  --full       Wipe builds and rebuild everything (preserves cached artifacts)"
      echo "  --uninstall  Remove all installed components (Julia, sl2cfoam, venv, CUDA artifacts)"
      echo "  --auto       Non-interactive mode (skip all prompts, code-only update)"
      echo "  --gpu        Force CUDA/GPU setup even without auto-detection (install JAX+CUDA, CUDA.jl)"
      echo "  --verify     Run full verification chain after install (default tier: light)"
      echo "  --verify-tier TIER  Run verification with specified tier (quick/light/all)"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

export DEBIAN_FRONTEND=noninteractive

log() {
  echo "[$(date +'%H:%M:%S')] $*" | tee -a "$LOG"
}

die() {
  log "FATAL: $*"
  echo "See full log: $LOG"
  exit 1
}

# -------------------------------------------------------------------
# Uninstall mode: remove all installed components
# -------------------------------------------------------------------
if [[ "$MODE" == "uninstall" ]]; then
  echo "=== BRT Scientific Environment — Uninstall ==="
  echo ""

  if [[ "$INTERACTIVE" -eq 1 ]]; then
    echo "This will remove:"
    echo "  - ~/julia                  (Julia installation)"
    echo "  - ~/sl2cfoam-next          (sl2cfoam-next + fastwigxj tables)"
    echo "  - ~/BRT/.venv              (Python virtual environment)"
    echo "  - ~/.julia                 (Julia packages + CUDA artifacts)"
    echo "  - ~/BRT/env.sh             (environment config)"
    echo "  - ~/BRT_install.log        (install log)"
    echo "  - env.sh references from .bashrc / .profile"
    echo ""
    echo "It will NOT remove:"
    echo "  - ~/BRT                    (the Git repository itself)"
    echo "  - System packages (cmake, gcc, etc.)"
    echo ""
    read -rp "Proceed with uninstall? [y/N] " confirm
    if [[ ! "$confirm" =~ ^[Yy] ]]; then
      echo "Uninstall cancelled."
      exit 0
    fi
  fi

  echo "Started: $(date)" | tee "$LOG"
  log "Uninstalling BRT environment..."

  # Julia installation
  if [[ -d "$HOME/julia" ]]; then
    log "  Removing ~/julia..."
    rm -rf "$HOME/julia"
  fi

  # sl2cfoam-next (includes fastwigxj tables)
  if [[ -d "$HOME/sl2cfoam-next" ]]; then
    log "  Removing ~/sl2cfoam-next..."
    rm -rf "$HOME/sl2cfoam-next"
  fi

  # Julia packages and CUDA artifacts (~/.julia)
  if [[ -d "$HOME/.julia" ]]; then
    JULIA_SIZE=$(du -sh "$HOME/.julia" 2>/dev/null | cut -f1)
    log "  Removing ~/.julia ($JULIA_SIZE — includes CUDA artifacts)..."
    rm -rf "$HOME/.julia"
  fi

  # Python venv
  if [[ -d "$HOME/BRT/.venv" ]]; then
    log "  Removing Python venv..."
    rm -rf "$HOME/BRT/.venv"
  fi

  # env.sh
  if [[ -f "$HOME/BRT/env.sh" ]]; then
    log "  Removing env.sh..."
    rm -f "$HOME/BRT/env.sh"
  fi

  # Remove env.sh sourcing from .bashrc and .profile
  for rcfile in "$HOME/.bashrc" "$HOME/.profile"; do
    if [[ -f "$rcfile" ]] && grep -q 'BRT/env.sh' "$rcfile"; then
      log "  Removing BRT env.sh reference from $(basename "$rcfile")..."
      sed -i '/# BRT environment/d' "$rcfile"
      sed -i '/BRT\/env\.sh/d' "$rcfile"
    fi
  done

  # Install log (remove last)
  log "  Uninstall complete."
  echo ""
  echo "  BRT environment removed. The ~/BRT repository is untouched."
  echo "  To reinstall: cd ~/BRT && ./installer.sh"
  echo ""
  echo "  To also remove the repository: rm -rf ~/BRT"
  exit 0
fi

echo "=== BRT Scientific Environment Installer (mode: $MODE) ==="
echo "Log: $LOG"
echo "Started: $(date)" | tee "$LOG"

# Install pip packages one-by-one with visible progress.
# Usage: pip_install_with_progress <pip_path> <requirements_file>
pip_install_with_progress() {
  local pip_bin="$1" req_file="$2"
  local pkgs=() line pkg
  while IFS= read -r line; do
    line="${line%%#*}"          # strip comments
    line="${line#"${line%%[![:space:]]*}"}"  # trim leading space
    line="${line%"${line##*[![:space:]]}"}"  # trim trailing space
    [[ -z "$line" ]] && continue
    pkgs+=("$line")
  done < "$req_file"

  local total=${#pkgs[@]} i=0
  for pkg in "${pkgs[@]}"; do
    i=$((i + 1))
    # Extract bare package name for display
    local name="${pkg%%[>=<\[]*}"
    log "  [$i/$total] Installing $name..."
    # Show pip's download progress on terminal, full output to log.
    # Use a subshell + PIPESTATUS to check pip's exit code, not grep's.
    set +o pipefail
    "$pip_bin" install "$pkg" --retries 3 --timeout 60 2>&1 \
        | tee -a "$LOG" | grep -E '(Downloading|━|Successfully installed|already satisfied)' || true
    local pip_exit=${PIPESTATUS[0]}
    set -o pipefail
    if [[ "$pip_exit" -ne 0 ]]; then
      die "pip install $pkg failed (package $i/$total)"
    fi
  done
  log "  All $total Python packages installed."
}

# -------------------------------------------------------------------
# 0. Confirm package list with user
# -------------------------------------------------------------------
DEPS=(
  software-properties-common
  git curl wget ca-certificates gnupg lsb-release
  build-essential pkg-config
  cmake ninja-build
  gfortran
  m4 lzip
  libblas-dev liblapack-dev libopenblas-dev
  libffi-dev libssl-dev zlib1g-dev
  libsqlite3-dev libreadline-dev
  libgmp-dev libmpfr-dev libmpc-dev libomp-dev libgsl-dev
  libquadmath0
)

if [[ "$INTERACTIVE" -eq 1 ]]; then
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
fi

# -------------------------------------------------------------------
# 1. System packages
# -------------------------------------------------------------------
log "Step 1/9: Installing system packages..."

sudo apt-get update >>"$LOG" 2>&1 || die "apt-get update failed"
sudo apt-get install -y "${DEPS[@]}" >>"$LOG" 2>&1 || die "apt-get install failed"

log "  System packages installed."

# -------------------------------------------------------------------
# 2. DNS — ensure resolution works before any downloads
# -------------------------------------------------------------------
log "Step 2/9: Ensuring DNS resolution works..."

# Test DNS first; only fix if broken
# Use getent (DNS lookup) instead of ping (ICMP often blocked on VMs)
if ! getent hosts github.com >>"$LOG" 2>&1; then
  log "  DNS resolution failed — configuring fallback resolvers..."

  # Try systemd-resolved if available
  if command -v systemd-resolve >/dev/null 2>&1 || command -v resolvectl >/dev/null 2>&1; then
    sudo systemctl enable systemd-resolved >>"$LOG" 2>&1 || true
    sudo systemctl start systemd-resolved >>"$LOG" 2>&1 || true

    sudo tee /etc/systemd/resolved.conf >/dev/null <<DNSEOF
[Resolve]
DNS=1.1.1.1 8.8.8.8
FallbackDNS=8.8.4.4 1.0.0.1
DNSEOF

    sudo systemctl restart systemd-resolved >>"$LOG" 2>&1 || true
    sudo ln -sf /run/systemd/resolve/stub-resolv.conf /etc/resolv.conf >>"$LOG" 2>&1 || true
  else
    # Direct resolv.conf fallback (no systemd-resolved)
    log "  systemd-resolved not available, writing /etc/resolv.conf directly..."
    sudo tee /etc/resolv.conf >/dev/null <<DNSEOF
nameserver 1.1.1.1
nameserver 8.8.8.8
DNSEOF
  fi

  # Verify fix
  if getent hosts github.com >>"$LOG" 2>&1; then
    log "  DNS resolution restored."
  else
    log "  WARNING: DNS still failing. Network downloads may not work."
  fi
else
  log "  DNS resolution OK."
fi

# -------------------------------------------------------------------
# 3. Clone / update BRT repo (needs git from step 1)
# -------------------------------------------------------------------
log "Step 3/9: Cloning or updating BRT repo into ~/BRT..."

cd "$HOME"

if [[ ! -d "$HOME/BRT/.git" ]]; then
  log "  BRT repo not found — cloning fresh copy..."
  # Remove any leftover non-git BRT directory
  if [[ -d "$HOME/BRT" ]]; then
    log "  Removing existing non-git ~/BRT directory..."
    rm -rf "$HOME/BRT"
  fi
  git clone https://github.com/WPOpenClaw/BRT.git "$HOME/BRT" >>"$LOG" 2>&1 \
    || die "git clone failed — check network/DNS"
else
  cd "$HOME/BRT"

  # Helper: back up all results to a dated folder (never overwrites old backups)
  _backup_results() {
    local _bdir="public/backups/$(date +%Y-%m-%d_%H%M%S)"
    mkdir -p "$_bdir"
    if [[ -d "public/results" ]]; then
      cp -a public/results/. "$_bdir/results/" 2>/dev/null
    fi
    if [[ -d "src/data/python-results" ]]; then
      cp -a src/data/python-results/. "$_bdir/python-results/" 2>/dev/null
    fi
    if [[ -d "logs" ]]; then
      cp -a logs/. "$_bdir/logs/" 2>/dev/null
    fi
    echo "$_bdir"
  }

  _update_choice=""
  if [[ "$INTERACTIVE" -eq 1 ]]; then
    echo
    echo "=== BRT Repository Update ==="
    echo
    if ! git diff --quiet 2>/dev/null || ! git diff --cached --quiet 2>/dev/null; then
      echo "  (Local code changes detected)"
      echo
    fi
    echo "Choose how to update:"
    echo
    echo "  1) Update CODE only — keep all local results (default)"
    echo "     Pulls latest scripts, frontend, docs from GitHub."
    echo "     Your results in public/results/, src/data/python-results/, logs/"
    echo "     are untouched. Local code changes are stashed."
    echo
    echo "  2) Full pull — latest code + repo results"
    echo "     Pulls everything from GitHub (code AND results)."
    echo "     Your LOCAL results are backed up to public/backups/<date>/ first."
    echo "     Repo results overwrite local copies; old results stay in the backup."
    echo
    echo "  3) Skip — keep everything as-is"
    echo
    echo -n "Enter choice [1/2/3]: "
    read -r _update_choice
  else
    _update_choice="1"
    log "  Non-interactive mode: defaulting to code-only update (option 1)."
  fi

  case "${_update_choice:-1}" in
    2)
      # --- Option 2: Full pull (backup existing results, then reset + pull) ---
      log "  Full pull selected — backing up results first..."
      _bdir=$(_backup_results)
      log "  Results backed up to $_bdir"

      git reset --hard HEAD >>"$LOG" 2>&1
      git clean -fd -- public/results/ src/data/python-results/ >>"$LOG" 2>&1
      git pull --rebase >>"$LOG" 2>&1 || log "  Warning: git pull failed, continuing with existing checkout."

      # logs/ is gitignored — always restore (git pull doesn't bring logs)
      if [[ -d "$_bdir/logs" ]]; then
        mkdir -p logs
        cp -a "$_bdir/logs"/. logs/ 2>/dev/null
        log "  Restored run logs from backup"
      fi
      log "  Done. Old results preserved in $_bdir"
      ;;
    3)
      # --- Option 3: Skip ---
      log "  Skipping repo update — keeping everything as-is."
      ;;
    *)
      # --- Option 1 (default): Code-only update, preserve all results ---
      log "  Code-only update selected — preserving all local results..."

      # Back up results to dated folder (safety net)
      _bdir=$(_backup_results)
      log "  Safety backup created: $_bdir"

      # Stash any local changes (code + results)
      git stash push -m "installer-$(date +%s)" >>"$LOG" 2>&1 || true

      # Pull latest code
      git pull --rebase >>"$LOG" 2>&1 || {
        log "  Rebase pull failed — trying merge pull..."
        git pull >>"$LOG" 2>&1 || log "  Warning: git pull failed, continuing with existing checkout."
      }

      # Pop stash to restore local changes
      git stash pop >>"$LOG" 2>&1 || true

      # Ensure results dirs are fully restored from backup (covers edge cases
      # where git pull overwrote tracked result files or stash pop had conflicts)
      if [[ -d "$_bdir/results" ]]; then
        cp -a "$_bdir/results"/. public/results/ 2>/dev/null
      fi
      if [[ -d "$_bdir/python-results" ]]; then
        cp -a "$_bdir/python-results"/. src/data/python-results/ 2>/dev/null
      fi
      if [[ -d "$_bdir/logs" ]]; then
        mkdir -p logs
        cp -a "$_bdir/logs"/. logs/ 2>/dev/null
      fi
      log "  Code updated. All local results preserved."
      ;;
  esac
fi

cd "$HOME/BRT"

# -------------------------------------------------------------------
# 4. Python 3.10+ via system or deadsnakes + venv (inside cloned repo)
# -------------------------------------------------------------------
log "Step 4/9: Setting up Python (3.10+ required)..."

# Find a suitable Python: prefer system python3 if >= 3.10, else try deadsnakes
PYTHON_BIN=""
MIN_MINOR=10

# Check system python3 first
if command -v python3 >/dev/null 2>&1; then
  SYS_MINOR=$(python3 -c 'import sys; print(sys.version_info.minor)' 2>/dev/null || echo 0)
  if [[ "$SYS_MINOR" -ge "$MIN_MINOR" ]]; then
    PYTHON_BIN="$(command -v python3)"
    log "  System Python 3.$SYS_MINOR found — no PPA needed."
  fi
fi

# If system python3 is too old, try deadsnakes (only works on Ubuntu <= 24.x)
if [[ -z "$PYTHON_BIN" ]]; then
  CODENAME=$(lsb_release -cs 2>/dev/null || echo "unknown")
  log "  System Python < 3.$MIN_MINOR — trying deadsnakes PPA for $CODENAME..."

  if sudo add-apt-repository -y ppa:deadsnakes/ppa >>"$LOG" 2>&1; then
    sudo apt-get update >>"$LOG" 2>&1
    sudo apt-get install -y python3.10 python3.10-venv python3.10-dev >>"$LOG" 2>&1 \
      || die "Python 3.10 installation failed"
    PYTHON_BIN="$(command -v python3.10)"
  else
    die "System Python is too old and deadsnakes PPA not available for $CODENAME. Install Python >= 3.10 manually."
  fi
fi

# Ensure python3-venv is installed for the system Python
# python-is-python3 creates the /usr/bin/python symlink (Ubuntu 24.04+ lacks it)
if [[ "$PYTHON_BIN" != *"python3.10"* ]]; then
  sudo apt-get install -y python3-venv python3-dev python-is-python3 >>"$LOG" 2>&1 || true
fi

VENV_DIR="$HOME/BRT/.venv"

log "  Creating Python venv at $VENV_DIR (using $PYTHON_BIN)..."
if [[ ! -d "$VENV_DIR" ]]; then
  "$PYTHON_BIN" -m venv "$VENV_DIR" >>"$LOG" 2>&1 || die "venv creation failed"
fi

"$VENV_DIR/bin/pip" install --upgrade pip wheel setuptools >>"$LOG" 2>&1

log "  Python ($($PYTHON_BIN --version 2>&1)) + venv ready."

# -------------------------------------------------------------------
# 5. Node.js >= 22 (detect system, nvm, or nodesource — install only if missing)
# -------------------------------------------------------------------
log "Step 5/9: Setting up Node.js (>= 22 required)..."

NODE_OK=0
NODE_BIN_DIR=""
MIN_NODE_MAJOR=22

# Check if node is already available (system, nodesource, or nvm)
if command -v node >/dev/null 2>&1; then
  NODE_MAJOR=$(node -e 'console.log(process.version.split(".")[0].slice(1))' 2>/dev/null || echo 0)
  if [[ "$NODE_MAJOR" -ge "$MIN_NODE_MAJOR" ]]; then
    NODE_OK=1
    NODE_BIN_DIR="$(dirname "$(command -v node)")"
    log "  System Node v$NODE_MAJOR found at $NODE_BIN_DIR — no install needed."
  else
    log "  System Node v$NODE_MAJOR is too old (need >= $MIN_NODE_MAJOR)."
  fi
fi

# Try sourcing nvm if node wasn't found but nvm exists
# IMPORTANT: nvm.sh is incompatible with set -u (uses unbound variables internally).
# We must disable strict mode around all nvm operations.
if [[ "$NODE_OK" -eq 0 ]]; then
  export NVM_DIR="$HOME/.nvm"
  if [ -s "$NVM_DIR/nvm.sh" ]; then
    set +eu
    \. "$NVM_DIR/nvm.sh"
    set -eu
  fi

  if command -v node >/dev/null 2>&1; then
    NODE_MAJOR=$(node -e 'console.log(process.version.split(".")[0].slice(1))' 2>/dev/null || echo 0)
    if [[ "$NODE_MAJOR" -ge "$MIN_NODE_MAJOR" ]]; then
      NODE_OK=1
      NODE_BIN_DIR="$(dirname "$(command -v node)")"
      log "  Node v$NODE_MAJOR found via nvm."
    fi
  fi
fi

# Last resort: install via nvm
if [[ "$NODE_OK" -eq 0 ]]; then
  log "  No suitable Node found — installing via nvm..."
  export NVM_DIR="$HOME/.nvm"

  if [[ ! -d "$NVM_DIR" ]]; then
    set +eu
    curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash >>"$LOG" 2>&1
    NVM_INSTALL_EXIT=$?
    set -eu
    if [[ "$NVM_INSTALL_EXIT" -ne 0 ]]; then
      die "nvm installation failed"
    fi
  fi

  set +eu
  [ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"
  set -eu

  if ! command -v nvm >/dev/null 2>&1; then
    die "nvm not available after install — check $LOG"
  fi

  set +eu
  if ! nvm ls 20 >/dev/null 2>&1; then
    nvm install 20 >>"$LOG" 2>&1
    NVM_NODE_EXIT=$?
    if [[ "$NVM_NODE_EXIT" -ne 0 ]]; then
      set -eu
      die "Node 20 installation via nvm failed"
    fi
  fi
  nvm use 20 >>"$LOG" 2>&1
  nvm alias default 20 >>"$LOG" 2>&1
  set -eu

  # Capture the nvm-installed node path for env.sh
  if command -v node >/dev/null 2>&1; then
    NODE_BIN_DIR="$(dirname "$(command -v node)")"
  fi
fi

log "  Node $(node --version) + npm $(npm --version) ready."

# -------------------------------------------------------------------
# 6. Julia >= 1.11.4 (detect system or ~/julia, install tarball only if missing)
#    Julia 1.11.4+ required for glibc 2.41+ compatibility (libopenlibm fix)
# -------------------------------------------------------------------
log "Step 6/9: Setting up Julia (>= 1.11.4 required)..."

JULIA_VERSION="1.11.5"
JULIA_MAJOR_MINOR="1.11"
JULIA_DIR="$HOME/julia"
JULIA_OK=0
MIN_JULIA_MINOR=11
MIN_JULIA_PATCH=4

# Helper: check if a Julia binary meets the minimum version (1.11.4+)
julia_version_ok() {
  local jbin="$1"
  local ver minor patch
  ver=$("$jbin" -e 'print(VERSION)' 2>/dev/null || echo "0.0.0")
  minor=$(echo "$ver" | cut -d. -f2)
  patch=$(echo "$ver" | cut -d. -f3 | sed 's/[^0-9].*//')
  if [[ "$minor" -gt "$MIN_JULIA_MINOR" ]]; then
    echo "$ver"; return 0
  elif [[ "$minor" -eq "$MIN_JULIA_MINOR" && "$patch" -ge "$MIN_JULIA_PATCH" ]]; then
    echo "$ver"; return 0
  fi
  echo "$ver"; return 1
}

# Check system julia first
if command -v julia >/dev/null 2>&1; then
  JULIA_VER=$(julia_version_ok "$(command -v julia)") && JULIA_OK=1
  if [[ "$JULIA_OK" -eq 1 ]]; then
    log "  System Julia $JULIA_VER found — no install needed."
  else
    log "  System Julia $JULIA_VER is too old (need >= $JULIA_MAJOR_MINOR.$MIN_JULIA_PATCH for glibc 2.41+ compatibility)."
  fi
fi

# Check ~/julia install — verify it actually works (catches broken libopenlibm)
if [[ "$JULIA_OK" -eq 0 && -x "$JULIA_DIR/bin/julia" ]]; then
  export PATH="$JULIA_DIR/bin:$PATH"
  if JULIA_VER=$(julia_version_ok "$JULIA_DIR/bin/julia" 2>/dev/null); then
    JULIA_OK=1
    log "  Julia $JULIA_VER already installed at $JULIA_DIR"
  else
    log "  Julia at $JULIA_DIR is too old ($JULIA_VER) or broken — will upgrade."
    rm -rf "$JULIA_DIR"
  fi
fi

# Install from tarball
if [[ "$JULIA_OK" -eq 0 ]]; then
  log "  No suitable Julia found — downloading Julia $JULIA_VERSION..."
  cd "$HOME"
  J_TARBALL="julia-${JULIA_VERSION}-linux-x86_64.tar.gz"

  if [[ ! -f "$J_TARBALL" ]]; then
    curl -fSL "https://julialang-s3.julialang.org/bin/linux/x64/$JULIA_MAJOR_MINOR/$J_TARBALL" \
      -o "$J_TARBALL" >>"$LOG" 2>&1 \
      || die "Julia download failed"
  fi

  rm -rf "$HOME/julia-${JULIA_VERSION}" "$JULIA_DIR"
  tar -xzf "$J_TARBALL" >>"$LOG" 2>&1
  mv "$HOME/julia-${JULIA_VERSION}" "$JULIA_DIR"

  export PATH="$JULIA_DIR/bin:$PATH"
  log "  Julia extracted to $JULIA_DIR"
fi

export JULIA_HOME="${JULIA_DIR:-$(dirname $(dirname $(command -v julia)))}"
export JULIA_NUM_THREADS="$(nproc)"
export JULIA_CPU_TARGET="native"

julia --version >>"$LOG" 2>&1 || die "Julia not working after install"
log "  $(julia --version) ready."

# Fix Julia's bundled libmpfr: it lacks float128 support (mpfr_set_float128)
# which sl2cfoam-next requires. Replace with system libmpfr if it has the symbol.
JULIA_LIBDIR="$JULIA_HOME/lib/julia"
SYS_MPFR="/usr/lib/x86_64-linux-gnu/libmpfr.so.6"

if [[ -f "$JULIA_LIBDIR/libmpfr.so" && -f "$SYS_MPFR" ]]; then
    # Check if system libmpfr has float128 and Julia's doesn't
    if nm -D "$SYS_MPFR" 2>/dev/null | grep -q mpfr_set_float128; then
        JULIA_MPFR=$(readlink -f "$JULIA_LIBDIR/libmpfr.so")
        if ! nm -D "$JULIA_MPFR" 2>/dev/null | grep -q mpfr_set_float128; then
            log "  Replacing Julia's libmpfr with system version (adds float128 for sl2cfoam)..."
            cp "$JULIA_MPFR" "${JULIA_MPFR}.bak" >>"$LOG" 2>&1
            SYS_MPFR_REAL=$(readlink -f "$SYS_MPFR")
            cp "$SYS_MPFR_REAL" "$JULIA_MPFR" >>"$LOG" 2>&1
            log "  libmpfr replaced (backup at ${JULIA_MPFR}.bak)."
        else
            log "  Julia's libmpfr already has float128 support."
        fi
    else
        log "  System libmpfr lacks float128 — skipping replacement."
    fi
fi

# -------------------------------------------------------------------
# 7. Python & JS dependencies
# -------------------------------------------------------------------
log "Step 7/9: Installing Python and JS dependencies..."

cd "$HOME/BRT"

if [[ -f "requirements.txt" ]]; then
  pip_install_with_progress "$VENV_DIR/bin/pip" "requirements.txt"
else
  log "  Warning: requirements.txt not found, skipping Python deps."
fi

# GPU acceleration (auto-detect NVIDIA GPU or --gpu flag)
INSTALL_CUDA=0
if command -v nvidia-smi >/dev/null 2>&1; then
  GPU_DETECTED=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
  log "  NVIDIA GPU detected: $GPU_DETECTED"
  INSTALL_CUDA=1
elif [[ "$FORCE_GPU" -eq 1 ]]; then
  log "  --gpu flag: forcing CUDA installation (no GPU auto-detected)"
  INSTALL_CUDA=1
else
  log "  No NVIDIA GPU detected — skipping JAX+CUDA (CPU-only mode, all scripts work fine)"
  log "  Use --gpu to force CUDA installation anyway"
fi

if [[ "$INSTALL_CUDA" -eq 1 ]]; then
  log "  Installing JAX with CUDA support for GPU-accelerated computation..."
  log "  (jaxlib is ~100 MB — this may take a few minutes on slow connections)"
  if "$VENV_DIR/bin/pip" install "jax[cuda12]" --retries 3 --timeout 120 2>&1 \
      | tee -a "$LOG" | grep -E '(Downloading|━|Successfully installed|already satisfied)'; then
    log "  JAX+CUDA installed — gap5/gap7 will use GPU acceleration (~3-5x speedup)"
    log "  Run pipeline with --cuda to force GPU mode: python scripts/run_pipeline.py --tier heavy --cuda"
  else
    log "  Warning: JAX+CUDA install failed (GPU acceleration unavailable, CPU fallback OK)"
    log "  To install manually later: pip install 'jax[cuda12]'"
  fi
fi

if [[ -f "package.json" ]]; then
  log "  Installing JS dependencies..."
  npm install --progress 2>&1 | tee -a "$LOG" \
    | grep -E '(added|removed|npm warn|up to date)' || true
  # Verify npm install actually succeeded
  [[ -d "node_modules" ]] || die "npm install failed"
  log "  JS dependencies installed."
else
  log "  Warning: package.json not found, skipping JS deps."
fi

# -------------------------------------------------------------------
# 8. Build sl2cfoam-next (two-pass build with Makefile patch)
# -------------------------------------------------------------------
log "Step 8/9: Building sl2cfoam-next stack..."

SL2C_PREFIX="$HOME/sl2cfoam-next"

if [[ "$MODE" == "full" ]]; then
  log "  Full mode: rebuilding sl2cfoam-next at $SL2C_PREFIX..."

  # Preserve expensive-to-regenerate artifacts across rebuilds:
  #   - ext/fastwigxj/  (Wigner symbol lookup tables, ~minutes to generate)
  #   - data_sl2cfoam/  (alternative fastwigxj data location)
  # These only need regeneration if the sl2cfoam version changes significantly.
  # Use --uninstall to remove everything including cached artifacts.
  PRESERVED_DIRS=()
  for cache_dir in "$SL2C_PREFIX/ext/fastwigxj" "$SL2C_PREFIX/data_sl2cfoam"; do
    if [[ -d "$cache_dir" ]]; then
      tmp_cache="/tmp/brt_cache_$(basename "$cache_dir")_$$"
      log "  Preserving $cache_dir -> $tmp_cache"
      mv "$cache_dir" "$tmp_cache"
      PRESERVED_DIRS+=("$tmp_cache:$cache_dir")
    fi
  done

  rm -rf "$SL2C_PREFIX"

  # Restore preserved artifacts
  for entry in "${PRESERVED_DIRS[@]:-}"; do
    if [[ -n "$entry" ]]; then
      tmp_path="${entry%%:*}"
      orig_path="${entry##*:}"
      if [[ -d "$tmp_path" ]]; then
        mkdir -p "$(dirname "$orig_path")"
        mv "$tmp_path" "$orig_path"
        log "  Restored $orig_path"
      fi
    fi
  done
fi

cd "$HOME/BRT"

if [[ ! -f "scripts/build_sl2cfoam.sh" ]]; then
  die "scripts/build_sl2cfoam.sh not found — is the BRT repo complete?"
fi

# First build (clone + initial compile)
log "  Running initial sl2cfoam-next build (clone + first compile)..."
bash scripts/build_sl2cfoam.sh --prefix "$SL2C_PREFIX" --blas system >>"$LOG" 2>&1 || {
  log "  Warning: First sl2cfoam build pass had errors (may be expected, patching next)."
}

# Patch Makefile to fix missing linker symbols
MAKEFILE="$SL2C_PREFIX/Makefile"

if [[ -f "$MAKEFILE" ]]; then
  log "  Patching sl2cfoam-next Makefile for missing symbols..."
  sed -i 's|^lib/libsl2cfoam.so:.*|lib/libsl2cfoam.so: $(OBJ)|' "$MAKEFILE"
  sed -i 's|$(CC) -shared -o $@.*|$(CC) -shared -o $@ $(OBJ) -lopenblas -lm -lgmp -lmpfr -lmpc -lgsl -lgslcblas|' "$MAKEFILE"
  sed -i 's|^bin/lib_test:.*|bin/lib_test: $(OBJ)|' "$MAKEFILE"
  sed -i 's|$(CC) -o $@.*|$(CC) -o $@ $(OBJ) -lopenblas -lm -lgmp -lmpfr -lmpc -lgsl -lgslcblas|' "$MAKEFILE"
  log "  Makefile patched."

  # Force rebuild with patched Makefile
  rm -f "$SL2C_PREFIX/lib/libsl2cfoam.so"
  log "  Rebuilding sl2cfoam-next with patched Makefile..."
  bash scripts/build_sl2cfoam.sh --prefix "$SL2C_PREFIX" --blas system >>"$LOG" 2>&1 \
    || log "  Warning: sl2cfoam rebuild had errors — check $LOG"
else
  log "  Warning: Makefile not found at $MAKEFILE — cannot patch."
fi

# -------------------------------------------------------------------
# 9. Julia package setup + environment configuration
# -------------------------------------------------------------------
log "Step 9/9: Julia packages and environment configuration..."

# Julia packages
if [[ -x "$JULIA_DIR/bin/julia" && -d "$SL2C_PREFIX/julia" ]]; then
  export LD_LIBRARY_PATH="$SL2C_PREFIX/lib:${LD_LIBRARY_PATH:-}"
  # Pkg.activate() ensures we target the default global environment, not
  # the SL2Cfoam project (which JULIA_LOAD_PATH may have activated).
  julia -e "using Pkg; Pkg.activate(); Pkg.develop(path=\"$SL2C_PREFIX/julia\"); Pkg.add(\"JSON\")" >>"$LOG" 2>&1 \
    || log "  Warning: Julia package setup had errors — check $LOG"
  log "  Julia packages configured."

  # GPU acceleration: install CUDA.jl if an NVIDIA GPU is detected or --gpu flag
  if command -v nvidia-smi &>/dev/null || [[ "$FORCE_GPU" -eq 1 ]]; then
    GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
    if [[ -n "$GPU_NAME" ]]; then
      log "  NVIDIA GPU detected: $GPU_NAME"
    else
      log "  --gpu flag: installing CUDA.jl (no GPU auto-detected, will verify later)"
    fi

    # Check if CUDA.jl is already installed and functional (skip expensive download)
    CUDA_ALREADY_OK=0
    if julia -e 'using CUDA; CUDA.functional() || exit(1)' >>"$LOG" 2>&1; then
      CUDA_ALREADY_OK=1
      log "  CUDA.jl already installed and functional — skipping download."
    fi

    if [[ "$CUDA_ALREADY_OK" -eq 0 ]]; then
      log "  Installing CUDA.jl for GPU-accelerated vertex computations..."
      log "  This downloads ~2-4 GB of NVIDIA CUDA artifacts on first install."
      log "  Progress is shown below (may take 10-20 min on first run)..."
      log ""

      # Stage 1: Pkg.add("CUDA") — downloads Julia package + deps
      log "  [1/3] Downloading CUDA.jl package..."
      if julia -e 'using Pkg; Pkg.add("CUDA"); println("CUDA.jl package added.")' 2>&1 | tee -a "$LOG"; then
        log "  [1/3] Done."
      else
        log "  Warning: CUDA.jl package install failed — GPU acceleration unavailable."
        log "  You can retry later: julia -e 'using Pkg; Pkg.add(\"CUDA\")'"
      fi

      # Stage 2: using CUDA — triggers artifact download (the big one)
      log "  [2/3] Downloading CUDA toolkit artifacts (this is the large download)..."
      if julia -e '
        using CUDA
        println("CUDA artifacts downloaded successfully.")
      ' 2>&1 | tee -a "$LOG"; then
        log "  [2/3] Done."
      else
        log "  Warning: CUDA artifact download failed — GPU acceleration unavailable."
        log "  You can retry later: julia -e 'using CUDA'"
      fi

      # Stage 3: Verify GPU is functional
      log "  [3/3] Verifying GPU access..."
      if julia -e '
        using CUDA
        if CUDA.functional()
          println("  GPU: ", CUDA.name(CUDA.device()))
          println("  CUDA runtime: ", CUDA.runtime_version())
          println("  GPU memory: ", round(CUDA.total_memory() / 1e9, digits=1), " GB")
        else
          println("  WARNING: CUDA.jl loaded but GPU not functional.")
          println("  Check nvidia-smi and CUDA driver compatibility.")
          exit(1)
        end
      ' 2>&1 | tee -a "$LOG"; then
        log "  [3/3] GPU verified."
      else
        log "  Warning: GPU verification failed — gap16 will fall back to CPU."
      fi
    fi

    # Note: SL2CfoamGPU is part of sl2cfoam-next's Julia module, not a separate package.
    # The bridge script (gap16_sl2cfoam_bridge.jl) loads it automatically when CUDA is available.
    log "  GPU packages configured. gap16 bridge will auto-detect and use GPU."
  else
    log "  No NVIDIA GPU detected — gap16 will use CPU (OpenMP, $(nproc) threads)."
  fi
else
  log "  Warning: Skipping Julia package setup (Julia or sl2cfoam-next missing)."
fi

# Write env.sh (sourced on every new shell)
ENV_FILE="$HOME/BRT/env.sh"

cat > "$ENV_FILE" << 'ENVEOF'
# BRT + sl2cfoam-next environment
# Auto-generated by installer.sh — source this in your shell
# Compatible with both bash and sh (sourced from .bashrc and .profile)

# Guard against being sourced multiple times in the same shell
if [ -n "${BRT_ENV_LOADED:-}" ]; then return 0 2>/dev/null || true; fi
export BRT_ENV_LOADED=1

# Julia
export JULIA_HOME="$HOME/julia"
case ":$PATH:" in
  *":$JULIA_HOME/bin:"*) ;;
  *) export PATH="$JULIA_HOME/bin:$PATH" ;;
esac
export JULIA_NUM_THREADS="$(nproc 2>/dev/null || echo 4)"
export JULIA_CPU_TARGET="native"

# sl2cfoam-next
export SL2CFOAM_ROOT="$HOME/sl2cfoam-next"
export LD_LIBRARY_PATH="$SL2CFOAM_ROOT/lib:${LD_LIBRARY_PATH:-}"
export LIBRARY_PATH="$SL2CFOAM_ROOT/lib:${LIBRARY_PATH:-}"
export CPATH="$SL2CFOAM_ROOT/include:${CPATH:-}"
export WIGXJPF_ROOT="$SL2CFOAM_ROOT/ext/wigxjpf"
export FASTWIGXJ_ROOT="$SL2CFOAM_ROOT/ext/fastwigxj"
# Note: Do NOT put $SL2CFOAM_ROOT/julia first — that makes Julia treat
# it as the active project, breaking Pkg.develop.  Pkg.develop already
# registers SL2Cfoam in the default environment, so we just need the
# default load path entries (@, @v#.#, @stdlib) plus the sl2cfoam path.
export JULIA_LOAD_PATH="@:@v#.#:@stdlib:$SL2CFOAM_ROOT/julia:${JULIA_LOAD_PATH:-}"

# Project
export PYTHONPATH="$HOME/BRT:${PYTHONPATH:-}"

# nvm / Node.js (nvm.sh is incompatible with set -u, so guard it)
export NVM_DIR="$HOME/.nvm"
if [ -s "$NVM_DIR/nvm.sh" ]; then
  _brt_old_opts="$-"
  set +eu 2>/dev/null
  \. "$NVM_DIR/nvm.sh"
  case "$_brt_old_opts" in *u*) set -u ;; esac
  case "$_brt_old_opts" in *e*) set -e ;; esac
fi
ENVEOF

# Append system Node path if detected (not nvm-managed)
# This uses an UNQUOTED heredoc so $NODE_BIN_DIR is expanded at install time
if [[ -n "$NODE_BIN_DIR" && "$NODE_BIN_DIR" != *".nvm"* ]]; then
  cat >> "$ENV_FILE" << NODEEOF

# Node.js (system — detected at install time)
case ":\$PATH:" in
  *":${NODE_BIN_DIR}:"*) ;;
  *) export PATH="${NODE_BIN_DIR}:\$PATH" ;;
esac
NODEEOF
fi

# Append venv activation (quoted heredoc — expand at source time)
cat >> "$ENV_FILE" << 'ENVEOF2'

# Python venv — activate last so it prepends to PATH correctly
if [ -f "$HOME/BRT/.venv/bin/activate" ]; then
  . "$HOME/BRT/.venv/bin/activate"
fi
ENVEOF2

# Add to .bashrc if not already there (non-login interactive shells)
if ! grep -q 'BRT/env.sh' "$HOME/.bashrc" 2>/dev/null; then
  echo '' >> "$HOME/.bashrc"
  echo '# BRT environment' >> "$HOME/.bashrc"
  echo 'if [ -f "$HOME/BRT/env.sh" ]; then . "$HOME/BRT/env.sh"; fi' >> "$HOME/.bashrc"
fi

# Add to .profile as well (login shells — Ubuntu terminal default)
if ! grep -q 'BRT/env.sh' "$HOME/.profile" 2>/dev/null; then
  echo '' >> "$HOME/.profile"
  echo '# BRT environment' >> "$HOME/.profile"
  echo 'if [ -f "$HOME/BRT/env.sh" ]; then . "$HOME/BRT/env.sh"; fi' >> "$HOME/.profile"
fi

# Source env.sh now so the current shell session works immediately
log "  Activating environment in current shell..."
source "$ENV_FILE"

log "  Environment written to $ENV_FILE"

# -------------------------------------------------------------------
# 9b. LLM Setup for Bounded Intelligence (optional, interactive)
# -------------------------------------------------------------------
SETUP_LLM=0

if [[ "$INTERACTIVE" -eq 1 ]]; then
  echo
  echo "=== Optional: LLM Setup for Bounded Intelligence ==="
  echo
  echo "  This installs the components needed to test Bounded Intelligence"
  echo "  (bounded softmax attention) on a local LLM."
  echo
  echo "  Components:"
  echo "    - PyTorch (CUDA if GPU detected, CPU otherwise)"
  echo "    - HuggingFace transformers + accelerate"
  echo "    - A small model (Phi-3-mini 3.8B or Llama-3.2 3B, Q4)"
  echo "    - BI attention patching script"
  echo
  echo "  Requirements: ~8-12 GB disk, ~4 GB VRAM (Q4 quantized)"
  echo "  See HARDWARE.md for full Phase 1-4 test plan."
  echo
  read -rp "  Set up LLM for Bounded Intelligence testing? [y/N] " _llm_choice
  if [[ "$_llm_choice" =~ ^[Yy] ]]; then
    SETUP_LLM=1
  fi
fi

if [[ "$SETUP_LLM" -eq 1 ]]; then
  log "Step 9b: Setting up LLM for Bounded Intelligence..."

  PIP="$VENV_DIR/bin/pip"

  # --- PyTorch ---
  log "  [1/4] Installing PyTorch..."
  if command -v nvidia-smi &>/dev/null || [[ "$FORCE_GPU" -eq 1 ]]; then
    log "  GPU detected — installing PyTorch with CUDA support..."
    "$PIP" install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121 \
      >>"$LOG" 2>&1 || {
      log "  Warning: CUDA PyTorch failed — falling back to CPU..."
      "$PIP" install torch torchvision torchaudio >>"$LOG" 2>&1 \
        || die "PyTorch installation failed"
    }
  else
    log "  No GPU detected — installing CPU PyTorch..."
    "$PIP" install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu \
      >>"$LOG" 2>&1 || die "PyTorch installation failed"
  fi
  log "  PyTorch installed."

  # --- HuggingFace stack ---
  log "  [2/4] Installing HuggingFace transformers + accelerate..."
  "$PIP" install transformers accelerate bitsandbytes safetensors >>"$LOG" 2>&1 || {
    log "  Warning: bitsandbytes failed (optional for quantization)"
    "$PIP" install transformers accelerate safetensors >>"$LOG" 2>&1 \
      || die "transformers installation failed"
  }
  log "  HuggingFace stack installed."

  # --- Model download ---
  log "  [3/4] Downloading small model for BI testing..."
  echo
  echo "  Choose a model to download for BI testing:"
  echo
  echo "    1) Phi-3-mini-4k-instruct (3.8B, ~2.5GB Q4) — recommended"
  echo "    2) Llama-3.2-3B-Instruct (3B, ~2GB Q4)"
  echo "    3) Skip model download (download later manually)"
  echo
  read -rp "  Enter choice [1/2/3]: " _model_choice

  BI_MODEL_DIR="$HOME/BRT/.models"
  mkdir -p "$BI_MODEL_DIR"

  case "${_model_choice:-1}" in
    1)
      log "  Downloading Phi-3-mini-4k-instruct..."
      "$VENV_DIR/bin/python" -c "
from huggingface_hub import snapshot_download
snapshot_download('microsoft/Phi-3-mini-4k-instruct',
                  local_dir='$BI_MODEL_DIR/phi-3-mini',
                  ignore_patterns=['*.bin', '*.gguf', 'onnx/*'])
print('Phi-3-mini downloaded.')
" >>"$LOG" 2>&1 && log "  Phi-3-mini downloaded to $BI_MODEL_DIR/phi-3-mini" \
        || log "  Warning: Phi-3-mini download failed — you can retry later."
      ;;
    2)
      log "  Downloading Llama-3.2-3B-Instruct..."
      "$VENV_DIR/bin/python" -c "
from huggingface_hub import snapshot_download
snapshot_download('meta-llama/Llama-3.2-3B-Instruct',
                  local_dir='$BI_MODEL_DIR/llama-3.2-3b',
                  ignore_patterns=['*.bin', '*.gguf', 'onnx/*'])
print('Llama-3.2-3B downloaded.')
" >>"$LOG" 2>&1 && log "  Llama-3.2-3B downloaded to $BI_MODEL_DIR/llama-3.2-3b" \
        || log "  Warning: Llama-3.2-3B download failed — you may need to accept the license at huggingface.co first."
      ;;
    *)
      log "  Skipping model download."
      ;;
  esac

  # --- BI patching script ---
  log "  [4/4] Creating BI attention patching script..."

  cat > "$HOME/BRT/scripts/bi_patch_test.py" << 'BIPATCH'
#!/usr/bin/env python3
"""bi_patch_test.py — Bounded Intelligence inference test.

Patches a HuggingFace model's attention softmax with BoundedSoftmax,
then compares standard vs bounded outputs on test prompts.

Usage:
    python scripts/bi_patch_test.py                          # auto-detect model
    python scripts/bi_patch_test.py --model .models/phi-3-mini
    python scripts/bi_patch_test.py --model microsoft/Phi-3-mini-4k-instruct
"""

import argparse
import json
import sys
import os
from pathlib import Path

# Add BRT root to path for bounded_softmax import
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

try:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
except ImportError:
    print("ERROR: PyTorch and transformers required.")
    print("  Run: pip install torch transformers accelerate")
    sys.exit(1)

from bounded_softmax import BoundedSoftmax


def find_model():
    """Auto-detect a downloaded model in .models/"""
    models_dir = Path(__file__).resolve().parent.parent / ".models"
    if not models_dir.exists():
        return None
    for candidate in ["phi-3-mini", "llama-3.2-3b"]:
        path = models_dir / candidate
        if path.exists() and (path / "config.json").exists():
            return str(path)
    return None


def patch_model_softmax(model):
    """Replace all nn.Softmax modules with BoundedSoftmax in attention layers."""
    bounded = BoundedSoftmax(temperature=1.0)
    patched = 0
    for name, module in model.named_modules():
        for child_name, child in module.named_children():
            if isinstance(child, torch.nn.Softmax):
                setattr(module, child_name, bounded)
                patched += 1
    return patched


def get_token_probs(model, tokenizer, prompt, max_tokens=1):
    """Get probability distribution for next token."""
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    with torch.no_grad():
        outputs = model(**inputs)
    logits = outputs.logits[0, -1, :]
    probs = torch.softmax(logits, dim=-1)
    return probs


def run_test(model_path, device="auto"):
    """Run bounded vs standard comparison."""
    print("=" * 60)
    print("  Bounded Intelligence — Inference Patch Test")
    print("=" * 60)
    print()

    # Load model
    print(f"  Loading model: {model_path}")
    print(f"  Device: {device}")

    dtype = torch.float16 if torch.cuda.is_available() else torch.float32
    model = AutoModelForCausalLM.from_pretrained(
        model_path,
        torch_dtype=dtype,
        device_map=device,
        trust_remote_code=True,
    )
    tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token

    print(f"  Model loaded: {model.config._name_or_path}")
    print(f"  Parameters: {sum(p.numel() for p in model.parameters()):,}")
    print()

    # Test prompts — mix of factual (should be confident) and edge cases
    prompts = [
        "The capital of France is",
        "The speed of light is approximately",
        "The 45th president of Mars was",
        "In quantum mechanics, the uncertainty principle states",
        "The chemical formula for water is",
    ]

    results = []

    # --- Standard inference ---
    print("  STANDARD SOFTMAX:")
    print("  " + "-" * 40)
    for prompt in prompts:
        probs = get_token_probs(model, tokenizer, prompt)
        max_p = probs.max().item()
        top5 = torch.topk(probs, 5)
        entropy = -(probs * (probs + 1e-10).log()).sum().item()
        print(f"    \"{prompt}\"")
        print(f"      max P = {max_p:.6f}  entropy = {entropy:.4f}")
        results.append({
            "prompt": prompt,
            "mode": "standard",
            "max_prob": max_p,
            "entropy": entropy,
        })
    print()

    # --- Patch with bounded softmax ---
    n_patched = patch_model_softmax(model)
    print(f"  BOUNDED SOFTMAX (patched {n_patched} softmax layers):")
    print("  " + "-" * 40)

    for prompt in prompts:
        probs = get_token_probs(model, tokenizer, prompt)
        max_p = probs.max().item()
        top5 = torch.topk(probs, 5)
        entropy = -(probs * (probs + 1e-10).log()).sum().item()
        print(f"    \"{prompt}\"")
        print(f"      max P = {max_p:.6f}  entropy = {entropy:.4f}")
        results.append({
            "prompt": prompt,
            "mode": "bounded",
            "max_prob": max_p,
            "entropy": entropy,
        })
    print()

    # --- Summary ---
    std_results = [r for r in results if r["mode"] == "standard"]
    bi_results = [r for r in results if r["mode"] == "bounded"]

    avg_std_max = sum(r["max_prob"] for r in std_results) / len(std_results)
    avg_bi_max = sum(r["max_prob"] for r in bi_results) / len(bi_results)
    avg_std_ent = sum(r["entropy"] for r in std_results) / len(std_results)
    avg_bi_ent = sum(r["entropy"] for r in bi_results) / len(bi_results)

    print("  COMPARISON:")
    print("  " + "-" * 40)
    print(f"    Avg max probability:  standard={avg_std_max:.6f}  bounded={avg_bi_max:.6f}")
    print(f"    Avg entropy:          standard={avg_std_ent:.4f}  bounded={avg_bi_ent:.4f}")
    print(f"    Softmax layers patched: {n_patched}")

    if avg_bi_max < avg_std_max:
        print()
        print("    Bounded softmax REDUCES overconfidence.")
        print("    The null vertex is working.")
    print()

    # Export
    out_dir = Path("public/results")
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "bi_patch_test.json", "w") as f:
        json.dump({
            "model": model_path,
            "n_patched": n_patched,
            "results": results,
            "avg_standard_max_prob": avg_std_max,
            "avg_bounded_max_prob": avg_bi_max,
            "avg_standard_entropy": avg_std_ent,
            "avg_bounded_entropy": avg_bi_ent,
        }, f, indent=2)
    print(f"  Results exported to public/results/bi_patch_test.json")
    print("=" * 60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="BI inference patch test")
    parser.add_argument("--model", type=str, default=None,
                        help="Model path or HuggingFace name")
    parser.add_argument("--device", type=str, default="auto",
                        help="Device: auto, cpu, cuda")
    args = parser.parse_args()

    model_path = args.model or find_model()
    if model_path is None:
        print("No model found. Specify --model or download one first:")
        print("  python -c \"from huggingface_hub import snapshot_download; "
              "snapshot_download('microsoft/Phi-3-mini-4k-instruct', "
              "local_dir='.models/phi-3-mini')\"")
        sys.exit(1)

    run_test(model_path, args.device)
BIPATCH

  chmod +x "$HOME/BRT/scripts/bi_patch_test.py"
  log "  BI patching script created at scripts/bi_patch_test.py"

  log "  LLM setup complete."
  echo
  echo "  To run the BI test:"
  echo "    python scripts/bi_patch_test.py"
  echo
  echo "  This will:"
  echo "    1. Load the model with standard softmax — measure confidence"
  echo "    2. Patch attention with BoundedSoftmax — measure again"
  echo "    3. Compare: bounded should reduce overconfidence"
  echo "    4. Export results to public/results/bi_patch_test.json"
  echo
fi

# -------------------------------------------------------------------
# Smoke test
# -------------------------------------------------------------------
log "Running smoke tests..."

ERRORS=0

command -v git >/dev/null 2>&1 && log "  [OK] git" || { log "  [FAIL] git"; ERRORS=$((ERRORS+1)); }
command -v python3 >/dev/null 2>&1 && log "  [OK] python3 ($(python3 --version 2>&1))" || { log "  [FAIL] python3"; ERRORS=$((ERRORS+1)); }
command -v node >/dev/null 2>&1 && log "  [OK] node $(node --version)" || { log "  [FAIL] node"; ERRORS=$((ERRORS+1)); }
command -v npm >/dev/null 2>&1 && log "  [OK] npm $(npm --version)" || { log "  [FAIL] npm"; ERRORS=$((ERRORS+1)); }
command -v julia >/dev/null 2>&1 && log "  [OK] $(julia --version)" || { log "  [FAIL] julia"; ERRORS=$((ERRORS+1)); }
[[ -d "$HOME/BRT/.git" ]] && log "  [OK] BRT repo" || { log "  [FAIL] BRT repo"; ERRORS=$((ERRORS+1)); }
[[ -d "$VENV_DIR" ]] && log "  [OK] Python venv" || { log "  [FAIL] Python venv"; ERRORS=$((ERRORS+1)); }
[[ -f "$HOME/BRT/env.sh" ]] && log "  [OK] env.sh" || { log "  [FAIL] env.sh"; ERRORS=$((ERRORS+1)); }

if [[ -f "$SL2C_PREFIX/lib/libsl2cfoam.so" ]]; then
  log "  [OK] libsl2cfoam.so"
else
  log "  [WARN] libsl2cfoam.so not built (gap16 will need --mock)"
fi

if command -v nvidia-smi &>/dev/null; then
  GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
  log "  [OK] NVIDIA GPU: $GPU_NAME"
  log "       Pipeline GPU mode: python scripts/run_pipeline.py --tier heavy --cuda"
elif [[ "$FORCE_GPU" -eq 1 ]]; then
  log "  [INFO] --gpu flag used but no nvidia-smi — CUDA packages installed, GPU verification pending"
else
  log "  [INFO] No NVIDIA GPU — gap16 will use CPU (OpenMP, $(nproc) threads)"
  log "         Use --gpu to force CUDA install, --cuda in pipeline to enable GPU mode"
fi

# BI / LLM components (only if installed)
if [[ "$SETUP_LLM" -eq 1 ]]; then
  "$VENV_DIR/bin/python" -c "import torch; print(torch.__version__)" >>"$LOG" 2>&1 \
    && log "  [OK] PyTorch ($("$VENV_DIR/bin/python" -c 'import torch; print(torch.__version__)'))" \
    || { log "  [FAIL] PyTorch"; ERRORS=$((ERRORS+1)); }
  "$VENV_DIR/bin/python" -c "import transformers" >>"$LOG" 2>&1 \
    && log "  [OK] transformers" \
    || { log "  [FAIL] transformers"; ERRORS=$((ERRORS+1)); }
  "$VENV_DIR/bin/python" -c "from bounded_softmax import BoundedSoftmax; print('BoundedSoftmax OK')" >>"$LOG" 2>&1 \
    && log "  [OK] bounded_softmax.py (BoundedSoftmax class)" \
    || { log "  [FAIL] bounded_softmax"; ERRORS=$((ERRORS+1)); }
  [[ -f "$HOME/BRT/scripts/bi_patch_test.py" ]] \
    && log "  [OK] bi_patch_test.py" \
    || { log "  [FAIL] bi_patch_test.py"; ERRORS=$((ERRORS+1)); }
  if [[ -d "$HOME/BRT/.models" ]] && ls "$HOME/BRT/.models"/*/config.json &>/dev/null; then
    _model_name=$(ls -d "$HOME/BRT/.models"/*/ 2>/dev/null | head -1 | xargs basename)
    log "  [OK] Model: $_model_name"
  else
    log "  [INFO] No model downloaded — run: python scripts/bi_patch_test.py --model <name>"
  fi
fi

if [[ "$ERRORS" -gt 0 ]]; then
  log "Installer completed with $ERRORS errors — review $LOG"
else
  log "All smoke tests passed."
fi

# -------------------------------------------------------------------
# 10. Post-install verification chain (optional)
# -------------------------------------------------------------------
if [[ "$VERIFY" -eq 1 ]]; then
  log ""
  log "=============================================="
  log "Step 10: Post-install verification chain"
  log "=============================================="

  VERIFY_ARGS="--tier $VERIFY_TIER --chunk 20"
  if [[ "$INTERACTIVE" -eq 0 ]]; then
    VERIFY_ARGS="$VERIFY_ARGS --auto --commit"
  fi

  if bash scripts/verify_and_chain.sh $VERIFY_ARGS; then
    log "Verification chain: COMPLETE"
  else
    log "Verification chain: FAILED (some tests did not pass)"
    log "  Results saved to public/results/"
    log "  Review: cat public/results/BRT_HARDWARE_VERIFICATION.solace"
    ERRORS=$((ERRORS+1))
  fi
fi

echo
echo "==========================================================="
echo "  BRT Scientific Environment — Installation Complete"
echo "==========================================================="
echo
echo "  Mode:     $MODE"
echo "  Log:      $LOG"
echo "  Errors:   $ERRORS"
echo
echo "  The environment is active in this shell."
echo "  New terminals will auto-activate via .bashrc / .profile."
echo
echo "  Quick tests (run these now):"
echo "    julia -e 'println(\"Julia OK\")'"
echo "    python -c 'import numpy; print(numpy.__version__)'"
echo "    node --version"
echo
echo "  Run the science pipeline:"
echo "    cd ~/BRT && python scripts/run_pipeline.py --tier light"
echo
echo "  Start the web app:"
echo "    cd ~/BRT && npm run dev"
echo
if [[ "$SETUP_LLM" -eq 1 ]]; then
echo "  Run the Bounded Intelligence test:"
echo "    cd ~/BRT && python scripts/bi_patch_test.py"
echo
fi
echo "  Launch JupyterLab (for interactive analysis):"
echo "    cd ~/BRT && jupyter lab"
echo
