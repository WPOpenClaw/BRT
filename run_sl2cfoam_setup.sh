#!/usr/bin/env bash
#
# run_sl2cfoam_setup.sh — Install sl2cfoam-next and run the normalization cross-check
#
# Usage:
#   chmod +x run_sl2cfoam_setup.sh
#   ./run_sl2cfoam_setup.sh
#
# Prerequisites:
#   - Ubuntu 22.04+ with CUDA-capable GPU (tested on RTX 4080)
#   - Julia >= 1.9 (will be installed if missing)
#   - cmake, gcc, gfortran, libgsl-dev, wget
#
# What this script does:
#   1. Installs system dependencies
#   2. Clones and builds sl2cfoam-next
#   3. Installs Julia packages (SL2Cfoam.jl, JSON)
#   4. Generates config for the BRT normalization cross-check
#   5. Runs the bridge script to produce gap16_vertex_data.json
#   6. Runs the Python analysis pipeline (gap16_full_vertex.py)
#   7. Runs the m* propagator test suite
#
# Estimated time: ~30 min install + ~15-45 min compute (depends on GPU)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Use the same sl2cfoam location as installer.sh ($HOME/sl2cfoam-next)
# Falls back to SL2CFOAM_ROOT env var if set by installer's env.sh
SL2CFOAM_DIR="${SL2CFOAM_ROOT:-$HOME/sl2cfoam-next}"
FASTWIGXJ_DATA="$SL2CFOAM_DIR/data_sl2cfoam"
CONFIG_FILE="$SCRIPT_DIR/gap16_config.json"
OUTPUT_FILE="$SCRIPT_DIR/gap16_vertex_data.json"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

log()  { echo -e "${GREEN}[sl2cfoam]${NC} $*"; }
warn() { echo -e "${YELLOW}[sl2cfoam]${NC} $*"; }
err()  { echo -e "${RED}[sl2cfoam]${NC} $*" >&2; }

# ══════════════════════════════════════════════════════════════════════
# STEP 0: Check we're in the right place
# ══════════════════════════════════════════════════════════════════════

if [[ ! -f "$SCRIPT_DIR/gap14_eprl_booster.py" ]]; then
    err "Run this script from the BRT repository root."
    err "Expected to find gap14_eprl_booster.py in $SCRIPT_DIR"
    exit 1
fi

log "BRT repository found at $SCRIPT_DIR"
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 1: System dependencies
# ══════════════════════════════════════════════════════════════════════

log "Step 1/8: Checking system dependencies..."

MISSING=()
for pkg in cmake gcc gfortran make wget git; do
    if ! command -v "$pkg" &>/dev/null; then
        MISSING+=("$pkg")
    fi
done

# Check for GSL (needed by sl2cfoam-next)
if ! pkg-config --exists gsl 2>/dev/null; then
    MISSING+=("libgsl-dev")
fi

if [[ ${#MISSING[@]} -gt 0 ]]; then
    warn "Missing: ${MISSING[*]}"
    warn "Installing via apt..."
    sudo apt-get update -qq
    sudo apt-get install -y -qq cmake gcc gfortran make wget git libgsl-dev libgmp-dev
    log "System dependencies installed."
else
    log "All system dependencies present."
fi
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 2: Julia
# ══════════════════════════════════════════════════════════════════════

log "Step 2/8: Checking Julia..."

if ! command -v julia &>/dev/null; then
    warn "Julia not found. Installing Julia 1.11..."
    JULIA_URL="https://julialang-s3.julialang.org/bin/linux/x64/1.11/julia-1.11.2-linux-x86_64.tar.gz"
    JULIA_TAR="/tmp/julia.tar.gz"
    JULIA_DIR="/opt/julia"

    wget -q "$JULIA_URL" -O "$JULIA_TAR"
    sudo mkdir -p "$JULIA_DIR"
    sudo tar -xzf "$JULIA_TAR" -C "$JULIA_DIR" --strip-components=1
    sudo ln -sf "$JULIA_DIR/bin/julia" /usr/local/bin/julia
    rm -f "$JULIA_TAR"
    log "Julia installed: $(julia --version)"
else
    log "Julia found: $(julia --version)"
fi
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 3: Clone and build sl2cfoam-next
# ══════════════════════════════════════════════════════════════════════

log "Step 3/8: Building sl2cfoam-next..."

# If installer.sh already built sl2cfoam-next, reuse it
if [[ -f "$SL2CFOAM_DIR/lib/libsl2cfoam.so" ]]; then
    log "sl2cfoam-next already built at $SL2CFOAM_DIR (from installer.sh)"
    log "Skipping clone/build — using existing installation."
elif [[ -d "$SL2CFOAM_DIR" ]]; then
    log "sl2cfoam-next directory exists at $SL2CFOAM_DIR but lib missing"
    cd "$SL2CFOAM_DIR" && git pull --ff-only 2>/dev/null || true
else
    log "Cloning sl2cfoam-next to $SL2CFOAM_DIR..."
    git clone https://github.com/qg-cpt-marseille/sl2cfoam-next.git "$SL2CFOAM_DIR"
fi

cd "$SL2CFOAM_DIR"

# Build the C library (check both build/ and lib/ layouts)
if [[ -f "$SL2CFOAM_DIR/lib/libsl2cfoam.so" ]]; then
    log "sl2cfoam-next already built (installer layout: lib/)."
    SL2CFOAM_LIB="$SL2CFOAM_DIR/lib"
elif [[ -f "$SL2CFOAM_DIR/build/libsl2cfoam.so" ]]; then
    log "sl2cfoam-next already built (cmake layout: build/)."
    SL2CFOAM_LIB="$SL2CFOAM_DIR/build"
else
    log "Building sl2cfoam-next C library..."

    # Prefer installer's build script if available
    if [[ -f "$SCRIPT_DIR/scripts/build_sl2cfoam.sh" ]]; then
        log "Using BRT build script (scripts/build_sl2cfoam.sh)..."
        bash "$SCRIPT_DIR/scripts/build_sl2cfoam.sh" --prefix "$SL2CFOAM_DIR" --blas system 2>&1 || {
            warn "First pass had errors, retrying..."
            bash "$SCRIPT_DIR/scripts/build_sl2cfoam.sh" --prefix "$SL2CFOAM_DIR" --blas system 2>&1 || true
        }
    else
        # Fallback: direct Makefile build (sl2cfoam-next uses Makefiles, NOT cmake)
        log "Building with system BLAS via Makefile..."
        make -j"$(nproc)" BLAS=system 2>&1 || {
            err "sl2cfoam-next build failed. Check that libopenblas-dev, libgmp-dev, libmpfr-dev are installed."
            exit 1
        }
    fi

    # Determine where the lib ended up
    if [[ -f "$SL2CFOAM_DIR/lib/libsl2cfoam.so" ]]; then
        SL2CFOAM_LIB="$SL2CFOAM_DIR/lib"
    elif [[ -f "$SL2CFOAM_DIR/build/libsl2cfoam.so" ]]; then
        SL2CFOAM_LIB="$SL2CFOAM_DIR/build"
    else
        err "libsl2cfoam.so not found after build — check logs"
        exit 1
    fi
    log "sl2cfoam-next built successfully."
fi

# Generate fastwigxj tables if not present
# Tables are always in data_sl2cfoam/ (generated by build_sl2cfoam.sh Section 5).
# ext/fastwigxj/ contains the fastwigxj source/binaries, NOT the hash tables.
if [[ -f "$FASTWIGXJ_DATA/table_50.3j" && -f "$FASTWIGXJ_DATA/table_40.6j" ]]; then
    log "fastwigxj hash tables found in $FASTWIGXJ_DATA"
else
    log "Generating fastwigxj hash tables (this takes a few minutes)..."
    mkdir -p "$FASTWIGXJ_DATA"

    # Use fastwigxj hash_js binary (built by build_sl2cfoam.sh Section 4)
    HASH_BIN="$SL2CFOAM_DIR/ext/fastwigxj/bin/hash_js"
    if [[ -x "$HASH_BIN" ]]; then
        if [[ ! -f "$FASTWIGXJ_DATA/table_50.3j" ]]; then
            log "  Computing 3j symbols (max-E=50, spins up to 25)..."
            "$HASH_BIN" --max-E-3j=50 /dev/null "$FASTWIGXJ_DATA/table_50.3j"
        fi
        if [[ ! -f "$FASTWIGXJ_DATA/table_40.6j" ]]; then
            log "  Computing 6j symbols (max-E=40, spins up to 20)..."
            "$HASH_BIN" --max-E-6j=40 /dev/null "$FASTWIGXJ_DATA/table_40.6j"
        fi
        log "  Hash tables generated in $FASTWIGXJ_DATA"
    elif [[ -f "$SL2CFOAM_DIR/scripts/init_data.sh" ]]; then
        log "  Using upstream init_data.sh..."
        bash "$SL2CFOAM_DIR/scripts/init_data.sh" "$FASTWIGXJ_DATA"
    else
        err "Cannot generate hash tables: no hash_js binary and no init_data.sh"
        err "Run 'bash scripts/build_sl2cfoam.sh --prefix $SL2CFOAM_DIR --blas system' first"
        exit 1
    fi
fi

cd "$SCRIPT_DIR"
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 4: Install Julia packages
# ══════════════════════════════════════════════════════════════════════

log "Step 4/8: Installing Julia packages..."

# Install SL2Cfoam.jl and JSON
# Note: JULIA_LOAD_PATH from env.sh may point at sl2cfoam-next/julia,
# making it the active project. Pkg.activate() switches to the default
# global environment so Pkg.develop doesn't conflict with the active project.
julia -e "
using Pkg
Pkg.activate()
sl2cfoam_julia = \"$SL2CFOAM_DIR/julia\"
if isdir(sl2cfoam_julia)
    println(\"Installing SL2Cfoam.jl from: \", sl2cfoam_julia)
    Pkg.develop(path=sl2cfoam_julia)
else
    println(\"WARNING: Julia wrapper not found at \", sl2cfoam_julia)
    println(\"Trying Pkg.add...\")
    Pkg.add(\"SL2Cfoam\")
end
Pkg.add(\"JSON\")
println(\"Base Julia packages installed.\")
"

# Detect GPU for CUDA.jl installation
HAS_GPU=0
if command -v nvidia-smi &>/dev/null; then
    GPU_NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
    log "NVIDIA GPU detected: $GPU_NAME"
    HAS_GPU=1
else
    log "No NVIDIA GPU — will use CPU (OpenMP, $(nproc) threads)"
fi

if [[ "$HAS_GPU" -eq 1 ]]; then
    # Check if CUDA.jl is already installed and functional (skip expensive download)
    CUDA_ALREADY_OK=0
    if julia -e 'using CUDA; CUDA.functional() || exit(1)' 2>/dev/null; then
        CUDA_ALREADY_OK=1
        log "CUDA.jl already installed and functional — skipping download."
    fi

    if [[ "$CUDA_ALREADY_OK" -eq 0 ]]; then
        log "Installing CUDA.jl for GPU acceleration..."
        log "This downloads ~2-4 GB of NVIDIA CUDA artifacts on first install."
        log "Progress is shown below (may take 10-20 min on first run)..."
        log ""

        # Stage 1: Pkg.add("CUDA")
        log "[1/3] Downloading CUDA.jl package..."
        if julia -e 'using Pkg; Pkg.add("CUDA"); println("CUDA.jl package added.")' 2>&1; then
            log "[1/3] Done."
        else
            warn "CUDA.jl package install failed. You can retry later: julia -e 'using Pkg; Pkg.add(\"CUDA\")'"
        fi

        # Stage 2: using CUDA — triggers artifact download (the big one)
        log "[2/3] Downloading CUDA toolkit artifacts (this is the large download)..."
        if julia -e 'using CUDA; println("CUDA artifacts downloaded.")' 2>&1; then
            log "[2/3] Done."
        else
            warn "CUDA artifact download failed. You can retry later: julia -e 'using CUDA'"
        fi

        # Stage 3: Verify GPU is functional
        log "[3/3] Verifying GPU access..."
        if julia -e '
            using CUDA
            if CUDA.functional()
                println("  GPU: ", CUDA.name(CUDA.device()))
                println("  CUDA runtime: ", CUDA.runtime_version())
                println("  GPU memory: ", round(CUDA.total_memory() / 1e9, digits=1), " GB")
            else
                println("  WARNING: CUDA.jl loaded but GPU not functional.")
                exit(1)
            end
        ' 2>&1; then
            log "[3/3] GPU verified."
        else
            warn "GPU verification failed — will fall back to CPU."
        fi
    fi

    log "Julia packages ready (with GPU support)."
else
    log "No GPU — skipping CUDA.jl. Using CPU with OpenMP."
    log "Julia packages ready (CPU-only)."
fi
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 5: Generate config
# ══════════════════════════════════════════════════════════════════════

log "Step 5/8: Generating config..."

cat > "$CONFIG_FILE" <<JSONEOF
{
  "gamma": 0.237532957,
  "j_values": [1.0, 1.5, 2.0, 2.5, 3.0],
  "Dl_max": 8,
  "fastwigxj_path": "$FASTWIGXJ_DATA",
  "output_path": "$OUTPUT_FILE",
  "accuracy": "HighAccuracy"
}
JSONEOF

log "Config written to $CONFIG_FILE"
log "  Dl_max = 8 (first pass; increase to 15 for publication)"
log "  j_values start at 1.0 (j=0.5 EPRL from gap14 analytic; sl2cfoam segfaults on 1D intertwiner)"
log "  accuracy = HighAccuracy (use VeryHighAccuracy for final run)"
cat "$CONFIG_FILE"
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 6: Run the bridge
# ══════════════════════════════════════════════════════════════════════

log "Step 6/8: Running sl2cfoam-next vertex computation..."
if [[ "$HAS_GPU" -eq 1 ]]; then
    log "Using GPU acceleration ($GPU_NAME) — estimated 15-30 min"
else
    log "Using CPU (OpenMP, $(nproc) threads) — estimated 30-45 min"
fi
echo ""

# Set library path so Julia finds libsl2cfoam
# Source env.sh if installer created it (sets all paths correctly)
[[ -f "$SCRIPT_DIR/env.sh" ]] && source "$SCRIPT_DIR/env.sh"
export LD_LIBRARY_PATH="${SL2CFOAM_LIB:-$SL2CFOAM_DIR/lib}:${LD_LIBRARY_PATH:-}"

# sl2cfoam C library looks for 3j/6j/9j hash tables in the current
# working directory ("root folder" in src/setup.c:124). cd there first.
log "Changing to fastwigxj data directory: $FASTWIGXJ_DATA"
cd "$FASTWIGXJ_DATA"

julia "$SCRIPT_DIR/gap16_sl2cfoam_bridge.jl" "$CONFIG_FILE" 2>&1 | tee "$SCRIPT_DIR/gap16_sl2cfoam.log"

# Restore working directory
cd "$SCRIPT_DIR"

if [[ -f "$OUTPUT_FILE" ]]; then
    log "Vertex data written to $OUTPUT_FILE"
else
    err "Bridge script failed — no output file produced."
    err "Check gap16_sl2cfoam.log for details."
    exit 1
fi
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 7: Run analysis pipeline
# ══════════════════════════════════════════════════════════════════════

log "Step 7/8: GPU/CPU validation suite..."
echo ""

VALIDATION_FILE="$SCRIPT_DIR/gap16_gpu_validation.json"

if [[ -f "$SCRIPT_DIR/gap16_gpu_validation.jl" ]]; then
    log "Running 3-part validation (numerics, throughput, determinism)..."
    julia "$SCRIPT_DIR/gap16_gpu_validation.jl" "$CONFIG_FILE" 2>&1 | tee "$SCRIPT_DIR/gap16_validation.log"

    if [[ -f "$VALIDATION_FILE" ]]; then
        # Extract overall verdict
        VERDICT=$(python3 -c "import json; print(json.load(open('$VALIDATION_FILE'))['overall'])" 2>/dev/null || echo "UNKNOWN")
        if [[ "$VERDICT" == "PASS" ]]; then
            log "Validation: PASS"
        else
            warn "Validation: $VERDICT — check gap16_validation.log"
        fi
    else
        warn "Validation script ran but produced no output file."
    fi
else
    warn "gap16_gpu_validation.jl not found — skipping validation."
fi
echo ""

# ══════════════════════════════════════════════════════════════════════
# STEP 8: Analysis pipeline
# ══════════════════════════════════════════════════════════════════════

log "Step 8/8: Running analysis..."

echo ""
log "--- gap16 analysis pipeline ---"
python3 "$SCRIPT_DIR/gap16_full_vertex.py" --data "$OUTPUT_FILE" 2>&1 | tee "$SCRIPT_DIR/gap16_analysis.log"

echo ""
log "--- m* propagator tests ---"
python3 "$SCRIPT_DIR/test_mstar_propagator.py" 2>&1 | tee -a "$SCRIPT_DIR/gap16_analysis.log"

# ══════════════════════════════════════════════════════════════════════
# SUMMARY
# ══════════════════════════════════════════════════════════════════════

echo ""
log "════════════════════════════════════════════════════"
log "DONE"
log "════════════════════════════════════════════════════"
log ""
log "Output files:"
log "  $OUTPUT_FILE                       — raw vertex data"
log "  $SCRIPT_DIR/gap16_gpu_validation.json  — GPU/CPU validation results"
log "  $SCRIPT_DIR/gap16_sl2cfoam.log         — computation log"
log "  $SCRIPT_DIR/gap16_validation.log       — validation log"
log "  $SCRIPT_DIR/gap16_analysis.log         — analysis log"
log ""
log "Next steps:"
log "  1. Check gap16_analysis.log Section 2 for Dl=0 cross-validation"
log "     → A_v(j)/V_j ratio should be ~constant across j"
log "  2. Check Section 3 for V(2)/V(1) enhancement ratio"
log "     → If > 6.30, j₀ shifts from 1 to 2"
log "  3. For publication-quality: rerun with Dl_max=15, VeryHighAccuracy"
log ""
log "To rerun analysis only (no recompute):"
log "  python3 gap16_full_vertex.py --data $OUTPUT_FILE"
