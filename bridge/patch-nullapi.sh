#!/usr/bin/env bash
# BRT → NullAPI Build Patch
#
# Simulates patching the NullAPI (OpenClaw v2026.1.30 fork) build with
# BRT's plugin, TruthLibrary interface, and bridge wiring.
#
# This script:
#   1. Copies the BRT plugin into NullAPI's plugin directory
#   2. Injects the TruthLibrary interface into NullAPI's plugin-sdk
#   3. Creates openclaw.plugin.json manifest
#   4. Adds build/test scripts to NullAPI's package.json
#   5. Wires the bridge configuration
#
# Usage:
#   bash bridge/patch-nullapi.sh /path/to/nullapi          # apply patch
#   bash bridge/patch-nullapi.sh /path/to/nullapi --dry-run # show what would change
#   bash bridge/patch-nullapi.sh /path/to/nullapi --verify  # verify existing patch

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m'

DRY_RUN=0
VERIFY=0
NULLAPI_DIR=""

usage() {
  echo "Usage: bash bridge/patch-nullapi.sh <nullapi-dir> [--dry-run|--verify]"
  echo ""
  echo "  <nullapi-dir>  Path to NullAPI (OpenClaw fork) root directory"
  echo "  --dry-run      Show what would change without modifying anything"
  echo "  --verify       Check if patch is already applied correctly"
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=1; shift ;;
    --verify) VERIFY=1; shift ;;
    -h|--help) usage ;;
    -*) echo "Unknown option: $1"; usage ;;
    *) NULLAPI_DIR="$1"; shift ;;
  esac
done

[[ -z "$NULLAPI_DIR" ]] && usage

# Resolve to absolute path
NULLAPI_DIR="$(cd "$NULLAPI_DIR" 2>/dev/null && pwd)" || {
  echo -e "${RED}ERROR: Directory not found: $NULLAPI_DIR${NC}"
  exit 1
}

log() { echo -e "${CYAN}[BRT→NullAPI]${NC} $1"; }
ok()  { echo -e "${GREEN}  ✓${NC} $1"; }
skip(){ echo -e "${YELLOW}  ⊘${NC} $1 (skipped)"; }
err() { echo -e "${RED}  ✗${NC} $1"; }

# ================================================================
# Validation
# ================================================================

log "Validating targets..."

# Check NullAPI is a valid OpenClaw fork
if [[ ! -f "$NULLAPI_DIR/package.json" ]]; then
  err "No package.json found in $NULLAPI_DIR"
  exit 1
fi

NULLAPI_VERSION=$(node -e "console.log(require('$NULLAPI_DIR/package.json').version)" 2>/dev/null || echo "unknown")
NULLAPI_NAME=$(node -e "console.log(require('$NULLAPI_DIR/package.json').name)" 2>/dev/null || echo "unknown")
ok "NullAPI: $NULLAPI_NAME v$NULLAPI_VERSION at $NULLAPI_DIR"

# Check BRT root
if [[ ! -f "$BRT_ROOT/scripts/verify_symbolic_integrity.py" ]]; then
  err "BRT root not found at $BRT_ROOT"
  exit 1
fi
ok "BRT root: $BRT_ROOT"

# Check BRT plugin exists
if [[ ! -f "$BRT_ROOT/openclaw-plugin/src/index.ts" ]]; then
  err "BRT plugin not found at $BRT_ROOT/openclaw-plugin/"
  exit 1
fi
ok "BRT plugin source: $BRT_ROOT/openclaw-plugin/"

# ================================================================
# Verify mode
# ================================================================

if [[ $VERIFY -eq 1 ]]; then
  log "Verifying patch status..."
  PASS=0
  FAIL=0

  check() {
    if [[ -e "$1" ]]; then
      ok "$2"
      PASS=$((PASS + 1))
    else
      err "$2 — MISSING: $1"
      FAIL=$((FAIL + 1))
    fi
  }

  check "$NULLAPI_DIR/extensions/brt-physics/src/index.ts" "BRT plugin installed"
  check "$NULLAPI_DIR/extensions/brt-physics/openclaw.plugin.json" "Plugin manifest"
  check "$NULLAPI_DIR/extensions/brt-physics/src/truth-library.ts" "TruthLibrary implementation"
  check "$NULLAPI_DIR/src/plugin-sdk/truth-library.ts" "TruthLibrary interface in SDK"
  check "$NULLAPI_DIR/.env.bridge" "Bridge environment config"

  echo ""
  log "Result: ${PASS} passed, ${FAIL} failed"
  [[ $FAIL -eq 0 ]] && exit 0 || exit 1
fi

# ================================================================
# Phase 1: Copy BRT plugin into NullAPI extensions
# ================================================================

log "Phase 1: Installing BRT plugin as NullAPI extension..."

PLUGIN_DEST="$NULLAPI_DIR/extensions/brt-physics"

if [[ $DRY_RUN -eq 1 ]]; then
  skip "Would create $PLUGIN_DEST/"
  skip "Would copy openclaw-plugin/src/ → $PLUGIN_DEST/src/"
else
  mkdir -p "$PLUGIN_DEST/src"
  mkdir -p "$PLUGIN_DEST/skills/brt"

  # Copy adapted plugin source (use the nullapi-adapted version)
  cp "$BRT_ROOT/bridge/nullapi-plugin/src/index.ts" "$PLUGIN_DEST/src/index.ts"
  cp "$BRT_ROOT/bridge/nullapi-plugin/src/truth-library.ts" "$PLUGIN_DEST/src/truth-library.ts"
  cp "$BRT_ROOT/bridge/nullapi-plugin/openclaw.plugin.json" "$PLUGIN_DEST/openclaw.plugin.json"
  cp "$BRT_ROOT/bridge/nullapi-plugin/package.json" "$PLUGIN_DEST/package.json"
  cp "$BRT_ROOT/bridge/nullapi-plugin/tsconfig.json" "$PLUGIN_DEST/tsconfig.json"

  # Copy skill docs if they exist
  if [[ -d "$BRT_ROOT/openclaw-plugin/skills/brt" ]]; then
    cp -r "$BRT_ROOT/openclaw-plugin/skills/brt/"* "$PLUGIN_DEST/skills/brt/" 2>/dev/null || true
  fi

  ok "BRT plugin installed at $PLUGIN_DEST/"
fi

# ================================================================
# Phase 2: Inject TruthLibrary interface into plugin-sdk
# ================================================================

log "Phase 2: Injecting TruthLibrary interface into plugin-sdk..."

SDK_TRUTH="$NULLAPI_DIR/src/plugin-sdk/truth-library.ts"

if [[ $DRY_RUN -eq 1 ]]; then
  skip "Would create $SDK_TRUTH"
else
  cp "$BRT_ROOT/bridge/nullapi-plugin/sdk/truth-library.ts" "$SDK_TRUTH"
  ok "TruthLibrary interface at $SDK_TRUTH"

  # Add export to plugin-sdk index if not already present
  SDK_INDEX="$NULLAPI_DIR/src/plugin-sdk/index.ts"
  if [[ -f "$SDK_INDEX" ]]; then
    if ! grep -q "truth-library" "$SDK_INDEX" 2>/dev/null; then
      echo '' >> "$SDK_INDEX"
      echo '// BRT Truth Library interface' >> "$SDK_INDEX"
      echo 'export type { TruthAnchor, VerificationResult, TruthLibrary } from "./truth-library.js";' >> "$SDK_INDEX"
      ok "Added TruthLibrary export to plugin-sdk/index.ts"
    else
      skip "TruthLibrary export already in plugin-sdk/index.ts"
    fi
  fi
fi

# ================================================================
# Phase 3: Bridge environment configuration
# ================================================================

log "Phase 3: Writing bridge configuration..."

BRIDGE_ENV="$NULLAPI_DIR/.env.bridge"

if [[ $DRY_RUN -eq 1 ]]; then
  skip "Would create $BRIDGE_ENV"
else
  cat > "$BRIDGE_ENV" << EOF
# BRT ↔ NullAPI Bridge Configuration
# Generated by: bridge/patch-nullapi.sh
# Date: $(date -u +%Y-%m-%dT%H:%M:%SZ)

# BRT paths
BRT_ROOT=$BRT_ROOT
BRT_API_URL=http://localhost:3001

# NullAPI paths
NULLAPI_ROOT=$NULLAPI_DIR

# Ollama (local LLM)
OLLAMA_HOST=http://localhost:11434

# Plugin config
BRT_PLUGIN_TIER=light
BRT_PLUGIN_VERIFY=true

# Security (optional — set to enable bearer auth on BRT API)
# BRT_API_KEY=
EOF
  ok "Bridge config at $BRIDGE_ENV"
fi

# ================================================================
# Phase 4: Add build script entries
# ================================================================

log "Phase 4: Checking build integration..."

if [[ $DRY_RUN -eq 1 ]]; then
  skip "Would add 'brt:build' and 'brt:verify' scripts to package.json"
else
  # Check if scripts already patched
  if grep -q "brt:verify" "$NULLAPI_DIR/package.json" 2>/dev/null; then
    skip "Build scripts already present in package.json"
  else
    # Use node to safely patch package.json
    node -e "
      const fs = require('fs');
      const pkg = JSON.parse(fs.readFileSync('$NULLAPI_DIR/package.json', 'utf-8'));
      pkg.scripts = pkg.scripts || {};
      pkg.scripts['brt:build'] = 'cd extensions/brt-physics && tsc';
      pkg.scripts['brt:verify'] = 'cd extensions/brt-physics && node -e \"require(\\\"./dist/index.js\\\")\"';
      pkg.scripts['brt:health'] = 'node -e \"fetch(\\\"http://localhost:3001/api/health\\\").then(r=>r.json()).then(console.log).catch(()=>console.log({status:\\\"down\\\"}))\"';
      fs.writeFileSync('$NULLAPI_DIR/package.json', JSON.stringify(pkg, null, 2) + '\n');
    " 2>/dev/null && ok "Added brt:build, brt:verify, brt:health scripts" || skip "Could not patch package.json (node not available or parse error)"
  fi
fi

# ================================================================
# Summary
# ================================================================

echo ""
log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
if [[ $DRY_RUN -eq 1 ]]; then
  log "DRY RUN complete. No files were modified."
  log "Run without --dry-run to apply changes."
else
  log "Patch applied successfully."
  log ""
  log "Next steps:"
  log "  1. cd $NULLAPI_DIR"
  log "  2. pnpm install                    # install deps"
  log "  3. pnpm brt:build                  # compile BRT plugin"
  log "  4. pnpm build                      # full NullAPI build"
  log "  5. Start BRT API: cd $BRT_ROOT && node server/api.ts"
  log "  6. Start NullAPI: cd $NULLAPI_DIR && pnpm dev"
  log ""
  log "Verify: bash bridge/patch-nullapi.sh $NULLAPI_DIR --verify"
fi
log "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
