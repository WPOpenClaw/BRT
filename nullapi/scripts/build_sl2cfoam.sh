#!/usr/bin/env bash
# build_sl2cfoam.sh — Automated build for sl2cfoam-next and its dependencies
#
# Builds the sl2cfoam-next C library (Gozzini 2021, arXiv:2107.13952)
# with external dependencies (wigxjpf, fastwigxj) and precomputed
# Wigner symbol hash tables for use with gap16_sl2cfoam_bridge.jl.
#
# Usage:
#   bash scripts/build_sl2cfoam.sh                        # Default: build in ../sl2cfoam-next
#   bash scripts/build_sl2cfoam.sh --prefix /opt/sl2cfoam  # Custom location
#   bash scripts/build_sl2cfoam.sh --blas system           # Use system BLAS (no MKL)
#   bash scripts/build_sl2cfoam.sh --skip-system-deps      # Skip apt dependency check
#
# Prerequisites: gcc, make, libgmp-dev, libmpfr-dev, libmpc-dev, libomp-dev
# Optional: intel-mkl (falls back to BLAS=system), Julia >= 1.5
#
# Reference: https://github.com/qg-cpt-marseille/sl2cfoam-next

set -euo pipefail

# ── Configuration ────────────────────────────────────────────────────

WIGXJPF_URL="https://fy.chalmers.se/subatom/wigxjpf/wigxjpf-1.13.tar.gz"
FASTWIGXJ_URL="https://fy.chalmers.se/subatom/fastwigxj/fastwigxj-1.4.1.tar.gz"
FASTWIGXJ_DIR_NAME="fastwigxj-1.4.1"
SL2CFOAM_REPO="https://github.com/qg-cpt-marseille/sl2cfoam-next.git"

# Defaults
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
PREFIX=""
BLAS=""
SKIP_SYSTEM_DEPS=0

# ── Argument parsing ────────────────────────────────────────────────

usage() {
    cat <<EOF
Usage: bash scripts/build_sl2cfoam.sh [OPTIONS]

Build sl2cfoam-next and its external dependencies.

Options:
  --prefix DIR          Install location (default: ../sl2cfoam-next relative to BRT)
  --blas mkl|system     BLAS backend (default: auto-detect MKL, fallback to system)
  --skip-system-deps    Skip system dependency check (no apt commands)
  -h, --help            Show this help

Examples:
  bash scripts/build_sl2cfoam.sh
  bash scripts/build_sl2cfoam.sh --prefix ~/sl2cfoam-next --blas system
EOF
    exit 0
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --prefix)
            PREFIX="$2"
            shift 2
            ;;
        --blas)
            BLAS="$2"
            shift 2
            ;;
        --skip-system-deps)
            SKIP_SYSTEM_DEPS=1
            shift
            ;;
        -h|--help)
            usage
            ;;
        *)
            echo "Unknown option: $1"
            usage
            ;;
    esac
done

# Resolve install directory
if [[ -z "$PREFIX" ]]; then
    PREFIX="$(cd "$REPO_ROOT/.." && pwd)/sl2cfoam-next"
fi

SL2C_DIR="$PREFIX"

echo "========================================================================"
echo "  sl2cfoam-next Build Script"
echo "========================================================================"
echo "  Install directory: $SL2C_DIR"
echo "  BLAS backend:      ${BLAS:-auto-detect}"
echo "  Skip system deps:  $SKIP_SYSTEM_DEPS"
echo ""

# ── Section 1: System dependency check ───────────────────────────────

check_system_deps() {
    echo "── Checking system dependencies ──────────────────────────────────"
    local missing=()

    # Required commands
    for cmd in gcc g++ make m4 wget; do
        if ! command -v "$cmd" &>/dev/null; then
            missing+=("$cmd")
        fi
    done

    # Required libraries (check via dpkg on Debian/Ubuntu)
    if command -v dpkg &>/dev/null; then
        for pkg in libgmp-dev libmpfr-dev libmpc-dev libomp-dev libgsl-dev; do
            if ! dpkg -s "$pkg" &>/dev/null 2>&1; then
                missing+=("$pkg")
            fi
        done
        # libquadmath is part of gcc, check separately
        if ! dpkg -s libquadmath0 &>/dev/null 2>&1; then
            # May be named differently on some systems
            if ! dpkg -l | grep -q libquadmath 2>/dev/null; then
                missing+=("libquadmath0")
            fi
        fi
    else
        echo "  WARNING: dpkg not found, cannot check library packages."
        echo "  Ensure libgmp-dev, libmpfr-dev, libmpc-dev, libomp-dev, libgsl-dev are installed."
    fi

    if [[ ${#missing[@]} -gt 0 ]]; then
        echo ""
        echo "  MISSING: ${missing[*]}"
        echo ""
        echo "  Install with:"
        echo "    sudo apt install -y ${missing[*]}"
        echo ""
        echo "  Then re-run this script."
        return 1
    fi

    echo "  All system dependencies found."
    echo ""
    return 0
}

if [[ "$SKIP_SYSTEM_DEPS" -eq 0 ]]; then
    if ! check_system_deps; then
        exit 1
    fi
else
    echo "── Skipping system dependency check (--skip-system-deps) ─────────"
    echo ""
fi

# ── Section 2: Clone sl2cfoam-next ───────────────────────────────────

echo "── Cloning sl2cfoam-next ─────────────────────────────────────────"

if [[ -d "$SL2C_DIR/.git" ]]; then
    echo "  Repository already exists at $SL2C_DIR"
    echo "  Pulling latest changes..."
    (cd "$SL2C_DIR" && git pull) || echo "  WARNING: git pull failed (offline?), continuing with existing code."
else
    echo "  Cloning into $SL2C_DIR..."
    git clone "$SL2CFOAM_REPO" "$SL2C_DIR"
fi
echo ""

# ── Section 2.5: Prepare Julia package structure ─────────────────────
#
# Julia >= 1.12 requires Pkg.develop() targets to have a Project.toml
# and the main module at src/<Name>.jl.  The upstream repo places
# SL2Cfoam.jl directly in julia/.  Restructure if needed.

echo "── Preparing Julia package structure ────────────────────────────"

JULIA_PKG_DIR="$SL2C_DIR/julia"

if [[ -f "$JULIA_PKG_DIR/Project.toml" ]]; then
    echo "  Project.toml already exists, skipping."
else
    # Move module into src/ (Julia convention)
    mkdir -p "$JULIA_PKG_DIR/src"

    if [[ -f "$JULIA_PKG_DIR/SL2Cfoam.jl" && ! -f "$JULIA_PKG_DIR/src/SL2Cfoam.jl" ]]; then
        mv "$JULIA_PKG_DIR/SL2Cfoam.jl" "$JULIA_PKG_DIR/src/SL2Cfoam.jl"
        echo "  Moved SL2Cfoam.jl -> src/SL2Cfoam.jl"
    elif [[ -f "$JULIA_PKG_DIR/src/SL2Cfoam.jl" ]]; then
        echo "  src/SL2Cfoam.jl already exists."
    else
        echo "  WARNING: SL2Cfoam.jl not found in $JULIA_PKG_DIR"
        echo "  Julia package setup may be incomplete."
    fi

    # Generate Project.toml with fixed UUID for consistent package identity
    cat > "$JULIA_PKG_DIR/Project.toml" <<'TOML'
name = "SL2Cfoam"
uuid = "d135829c-6438-4c5e-8a28-1ec64d2e0c57"
version = "1.0.0"

[deps]
HalfIntegers = "f0d1745a-41c9-11e9-1dd9-e5d34d218721"
Libdl = "8f399da3-3557-5675-b5ff-fb832c97cbdb"
LinearAlgebra = "37e2e46d-f89d-539d-b4ee-838fcccc9c8e"

[compat]
julia = "1.5"
HalfIntegers = "0.1, 1"
TOML

    echo "  Generated Project.toml"
fi

# SL2Cfoam.jl uses @__DIR__/../lib to find libsl2cfoam.so.
# After moving into julia/src/, that resolves to julia/lib/ instead of
# the top-level lib/.  Create a symlink so the relative path works.
if [[ ! -e "$JULIA_PKG_DIR/lib" ]]; then
    ln -s "$SL2C_DIR/lib" "$JULIA_PKG_DIR/lib"
    echo "  Created symlink: julia/lib -> ../lib"
fi
echo ""

# ── Section 3: Build wigxjpf ─────────────────────────────────────────

echo "── Building wigxjpf ──────────────────────────────────────────────"

EXTDIR="$SL2C_DIR/ext"
mkdir -p "$EXTDIR"

if [[ -f "$EXTDIR/wigxjpf/lib/libwigxjpf.a" ]]; then
    echo "  wigxjpf already built, skipping."
else
    echo "  Downloading wigxjpf..."
    cd "$EXTDIR"
    wget -q --show-progress -O wigxjpf.tar.gz "$WIGXJPF_URL"
    # Extract and rename to wigxjpf/ (strip version from directory name)
    tar --transform 's/wigxjpf-[0-9.]*/wigxjpf/' -zxf wigxjpf.tar.gz
    rm -f wigxjpf.tar.gz

    echo "  Compiling wigxjpf..."
    cd wigxjpf
    make -j"$(nproc)"
    echo "  wigxjpf built successfully."
fi
echo ""

# ── Section 4: Build fastwigxj ────────────────────────────────────────

echo "── Building fastwigxj ────────────────────────────────────────────"

if [[ -f "$EXTDIR/fastwigxj/lib/libfastwigxj.a" ]]; then
    echo "  fastwigxj already built, skipping."
else
    echo "  Downloading fastwigxj..."
    cd "$EXTDIR"
    wget -q --show-progress -O fastwigxj.tar.gz "$FASTWIGXJ_URL"
    tar -xf fastwigxj.tar.gz
    mv "$FASTWIGXJ_DIR_NAME" fastwigxj
    rm -f fastwigxj.tar.gz

    # GCC compatibility fix: comment out problematic final block in
    # wigner9j_canonicalize.c that causes compilation errors with GCC >= 10.
    CANON_FILE="$EXTDIR/fastwigxj/src/wigner9j_canonicalize.c"
    if [[ -f "$CANON_FILE" ]]; then
        if grep -q 'wigner9j_canonicalize_Sr3' "$CANON_FILE" 2>/dev/null; then
            echo "  Applying GCC compatibility patch to wigner9j_canonicalize.c..."
            # Comment out the Sr3 function that causes duplicate symbol errors
            sed -i '/^void wigner9j_canonicalize_Sr3/,/^}$/{ s/^/\/\/ /; }' "$CANON_FILE"
            echo "  Patch applied."
        fi
    fi

    echo "  Compiling fastwigxj..."
    cd "$EXTDIR/fastwigxj"
    make -j"$(nproc)" || {
        echo ""
        echo "  WARNING: fastwigxj build failed."
        echo "  You may need to manually edit src/wigner9j_canonicalize.c"
        echo "  and comment out the final code block, then re-run make."
        exit 1
    }
    echo "  fastwigxj built successfully."
fi
echo ""

# ── Section 5: Precompute Wigner symbol hash tables ──────────────────

echo "── Precomputing Wigner symbol hash tables ────────────────────────"

DATADIR="$SL2C_DIR/data_sl2cfoam"
mkdir -p "$DATADIR"

if [[ -f "$DATADIR/table_50.3j" && -f "$DATADIR/table_40.6j" ]]; then
    echo "  Hash tables already exist, skipping."
else
    HASH_BIN="$EXTDIR/fastwigxj/bin/hash_js"
    if [[ ! -x "$HASH_BIN" ]]; then
        echo "  ERROR: $HASH_BIN not found or not executable."
        exit 1
    fi

    if [[ ! -f "$DATADIR/table_50.3j" ]]; then
        echo "  Computing 3j symbols (max-E=50, spins up to 25)..."
        "$HASH_BIN" --max-E-3j=50 /dev/null "$DATADIR/table_50.3j"
    fi

    if [[ ! -f "$DATADIR/table_40.6j" ]]; then
        echo "  Computing 6j symbols (max-E=40, spins up to 20)..."
        "$HASH_BIN" --max-E-6j=40 /dev/null "$DATADIR/table_40.6j"
    fi

    echo "  Hash tables generated."
fi
echo ""

# ── Section 6: Build sl2cfoam-next library ────────────────────────────

echo "── Building sl2cfoam-next library ────────────────────────────────"

if [[ -f "$SL2C_DIR/lib/libsl2cfoam.so" ]]; then
    echo "  libsl2cfoam.so already built, skipping."
    echo "  (Delete $SL2C_DIR/lib/libsl2cfoam.so to force rebuild.)"
else
    # Auto-detect BLAS if not specified
    if [[ -z "$BLAS" ]]; then
        if [[ -n "${MKLROOT:-}" ]] || dpkg -s intel-mkl &>/dev/null 2>&1; then
            BLAS="mkl"
            echo "  Auto-detected: Intel MKL"
        else
            BLAS="system"
            echo "  Auto-detected: system BLAS (no MKL found)"
            if ! dpkg -s libopenblas-dev &>/dev/null 2>&1; then
                echo "  NOTE: libopenblas-dev not found. Install it if build fails:"
                echo "    sudo apt install -y libopenblas-dev"
            fi
        fi
    fi

    echo "  Compiling with BLAS=$BLAS..."
    cd "$SL2C_DIR"
    # Build only the shared library (the 'lib' target). The default 'all' target
    # also builds test/tool binaries which have linker ordering issues and aren't
    # needed — only libsl2cfoam.so is required for the Julia bridge.
    make -j"$(nproc)" lib BLAS="$BLAS" || {
        echo ""
        echo "  Build failed. Common fixes:"
        echo "    - Missing MKL: re-run with --blas system"
        echo "    - Missing OpenBLAS: sudo apt install -y libopenblas-dev"
        echo "    - Missing headers: sudo apt install -y libgmp-dev libmpfr-dev libmpc-dev"
        exit 1
    }
    echo "  sl2cfoam-next built successfully."
fi
echo ""

# ── Section 7: Verification ──────────────────────────────────────────

echo "── Verifying build ───────────────────────────────────────────────"

ERRORS=0

if [[ -f "$SL2C_DIR/lib/libsl2cfoam.so" ]]; then
    echo "  [OK] libsl2cfoam.so exists"
else
    echo "  [FAIL] libsl2cfoam.so NOT found"
    ERRORS=$((ERRORS + 1))
fi

if [[ -s "$DATADIR/table_50.3j" ]]; then
    echo "  [OK] table_50.3j exists ($(du -h "$DATADIR/table_50.3j" | cut -f1))"
else
    echo "  [FAIL] table_50.3j missing or empty"
    ERRORS=$((ERRORS + 1))
fi

if [[ -s "$DATADIR/table_40.6j" ]]; then
    echo "  [OK] table_40.6j exists ($(du -h "$DATADIR/table_40.6j" | cut -f1))"
else
    echo "  [FAIL] table_40.6j missing or empty"
    ERRORS=$((ERRORS + 1))
fi

if [[ -f "$SL2C_DIR/julia/Project.toml" && -f "$SL2C_DIR/julia/src/SL2Cfoam.jl" ]]; then
    echo "  [OK] Julia package structure (Project.toml + src/SL2Cfoam.jl)"
else
    echo "  [FAIL] Julia package structure incomplete"
    ERRORS=$((ERRORS + 1))
fi

if [[ "$ERRORS" -gt 0 ]]; then
    echo ""
    echo "  Build verification FAILED ($ERRORS errors)."
    exit 1
fi

echo ""

# ── Section 8: Next steps ────────────────────────────────────────────

echo "========================================================================"
echo "  BUILD COMPLETE"
echo "========================================================================"
echo ""
echo "  Library:    $SL2C_DIR/lib/libsl2cfoam.so"
echo "  Data:       $DATADIR/"
echo ""
echo "  Next steps:"
echo ""
echo "  1. Set library path:"
echo "     export LD_LIBRARY_PATH=$SL2C_DIR/lib:\$LD_LIBRARY_PATH"
echo ""
echo "  2. Install Julia packages:"
echo "     julia -e 'using Pkg; Pkg.develop(path=\"$SL2C_DIR/julia/\"); Pkg.add(\"JSON\")'"
echo ""
echo "  3. Generate gap16 config and run:"
echo "     cd $REPO_ROOT"
echo "     julia gap16_sl2cfoam_bridge.jl --generate-config"
echo "     # Edit gap16_config.json: set fastwigxj_path to \"$DATADIR\""
echo "     julia gap16_sl2cfoam_bridge.jl gap16_config.json"
echo "     python gap16_full_vertex.py"
echo ""
