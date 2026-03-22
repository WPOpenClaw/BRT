#!/usr/bin/env bash
# bundle_results.sh — Create a minimal verification bundle for BRT results
#
# Produces a self-contained tarball (or zip) with everything needed to verify
# BRT pipeline results WITHOUT the full repo (no gap scripts, no frontend, no node_modules).
#
# Contents:
#   results/          — pipeline summaries, gap result JSONs, science verification
#   run-summaries/    — per-run summary.json from each pipeline execution
#   solace/           — tamper-evident audit trail (.solace files)
#   verification/     — absorption drift JSONs, domain verification logs
#   frontend-data/    — curated 11-file set for frontend display
#   MANIFEST.json     — SHA256 hashes of every file in the bundle
#
# Usage:
#   bash scripts/bundle_results.sh                       # brt-results-YYYYMMDD_HHMMSS.tar.gz
#   bash scripts/bundle_results.sh --output my.tar.gz    # custom output path
#   bash scripts/bundle_results.sh --include-logs        # also include per-script .log files
#   bash scripts/bundle_results.sh --zip                 # output as .zip instead

set -euo pipefail
REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
OUTPUT=""
FORMAT="tar"
INCLUDE_FULL_LOGS=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --output)       OUTPUT="$2"; shift 2 ;;
    --include-logs) INCLUDE_FULL_LOGS=1; shift ;;
    --zip)          FORMAT="zip"; shift ;;
    -h|--help)
      echo "Usage: bash scripts/bundle_results.sh [--output <path>] [--include-logs] [--zip]"
      echo "  (default)        Create brt-results-YYYYMMDD_HHMMSS.tar.gz"
      echo "  --output <path>  Custom output file path"
      echo "  --include-logs   Include per-script .log files (larger bundle)"
      echo "  --zip            Output as .zip instead of .tar.gz"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

# Default output name
if [[ -z "$OUTPUT" ]]; then
  if [[ "$FORMAT" == "zip" ]]; then
    OUTPUT="brt-results-${TIMESTAMP}.zip"
  else
    OUTPUT="brt-results-${TIMESTAMP}.tar.gz"
  fi
fi

STAGING=$(mktemp -d "/tmp/brt_bundle.XXXXXX")
BUNDLE_NAME="brt-verification-${TIMESTAMP}"
BUNDLE_DIR="$STAGING/$BUNDLE_NAME"
mkdir -p "$BUNDLE_DIR"/{results,run-summaries,solace,verification,frontend-data}

echo "============================================================"
echo "BRT Results Bundle"
echo "============================================================"
echo "  Output:  $OUTPUT"
echo "  Format:  $FORMAT"
echo "  Logs:    $([ "$INCLUDE_FULL_LOGS" -eq 1 ] && echo "included" || echo "summaries only")"
echo ""

# Helper: count files copied into a dir
count_dir() { find "$1" -type f 2>/dev/null | wc -l; }

# ── 1. Pipeline summaries ─────────────────────────────────────
cp public/results/pipeline-*.json "$BUNDLE_DIR/results/" 2>/dev/null || true
echo "  Pipeline summaries:    $(count_dir "$BUNDLE_DIR/results")"

# ── 2. Run summaries (just summary.json from each run dir) ────
for run_dir in logs/run_*/; do
  if [[ -f "${run_dir}summary.json" ]]; then
    run_name=$(basename "$run_dir")
    cp "${run_dir}summary.json" "$BUNDLE_DIR/run-summaries/${run_name}.json"
  fi
done
echo "  Run summaries:         $(count_dir "$BUNDLE_DIR/run-summaries")"

# ── 3. Science verification, truth library, full chain ────────
for pattern in \
    "public/results/BRT_SCIENCE_VERIFICATION*.json" \
    "public/results/BRT_FULL_CHAIN*.json" \
    "public/results/BRT_RESULTS_MASTER.*"; do
  # shellcheck disable=SC2086
  cp $pattern "$BUNDLE_DIR/results/" 2>/dev/null || true
done

# Key gap results (truth library audit, predictions, etc.)
for f in \
    public/results/gap134-*.json \
    public/results/gap169-*.json \
    public/results/gap177-*.json \
    public/results/gap105-*.json; do
  cp "$f" "$BUNDLE_DIR/results/" 2>/dev/null || true
done

# ── 4. All solace chain files (tamper-evident) ────────────────
cp public/results/*.solace "$BUNDLE_DIR/solace/" 2>/dev/null || true
echo "  Solace chains:         $(count_dir "$BUNDLE_DIR/solace")"

# ── 5. Absorption drift files ─────────────────────────────────
cp public/results/*_absorption.json "$BUNDLE_DIR/verification/" 2>/dev/null || true

# ── 6. Verification logs from logs/ ───────────────────────────
cp logs/*_verification.json "$BUNDLE_DIR/verification/" 2>/dev/null || true
echo "  Verification files:    $(count_dir "$BUNDLE_DIR/verification")"

# ── 7. All gap result JSONs ───────────────────────────────────
cp public/results/gap*-*.json "$BUNDLE_DIR/results/" 2>/dev/null || true
# Also grab gap results without hyphen (e.g., gap51.json)
cp public/results/gap[0-9]*.json "$BUNDLE_DIR/results/" 2>/dev/null || true
echo "  Result JSONs:          $(count_dir "$BUNDLE_DIR/results")"

# ── 8. Frontend curated data ──────────────────────────────────
cp src/data/python-results/*.json "$BUNDLE_DIR/frontend-data/" 2>/dev/null || true
echo "  Frontend data:         $(count_dir "$BUNDLE_DIR/frontend-data")"

# ── 9. Optionally include full logs ───────────────────────────
if [[ "$INCLUDE_FULL_LOGS" -eq 1 ]]; then
  mkdir -p "$BUNDLE_DIR/full-logs"
  for run_dir in logs/run_*/; do
    if [[ -d "$run_dir" ]]; then
      run_name=$(basename "$run_dir")
      mkdir -p "$BUNDLE_DIR/full-logs/$run_name"
      cp "$run_dir"* "$BUNDLE_DIR/full-logs/$run_name/" 2>/dev/null || true
    fi
  done
  echo "  Full logs:             $(count_dir "$BUNDLE_DIR/full-logs")"
fi

# ── 10. Generate MANIFEST.json with SHA256 hashes ─────────────
python3 -c "
import hashlib, json, os
bundle = '$BUNDLE_DIR'
manifest = {
    'generated': '$(date -Iseconds)',
    'bundle': '$BUNDLE_NAME',
    'files': []
}
for root, dirs, files in os.walk(bundle):
    for f in sorted(files):
        if f == 'MANIFEST.json':
            continue
        path = os.path.join(root, f)
        rel = os.path.relpath(path, bundle)
        h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
        manifest['files'].append({
            'path': rel,
            'sha256': h,
            'bytes': os.path.getsize(path)
        })
manifest['total_files'] = len(manifest['files'])
total_bytes = sum(f['bytes'] for f in manifest['files'])
manifest['total_bytes'] = total_bytes
json.dump(manifest, open(os.path.join(bundle, 'MANIFEST.json'), 'w'), indent=2)
print(f'  Manifest:              {len(manifest[\"files\"])} files, {total_bytes / 1024 / 1024:.1f} MB')
"

# ── 11. Create archive ────────────────────────────────────────
echo ""
if [[ "$FORMAT" == "zip" ]]; then
  (cd "$STAGING" && zip -rq "$REPO_ROOT/$OUTPUT" "$BUNDLE_NAME")
else
  tar czf "$OUTPUT" -C "$STAGING" "$BUNDLE_NAME"
fi
rm -rf "$STAGING"

SIZE=$(du -h "$OUTPUT" | cut -f1)
echo "============================================================"
echo "  Bundle: $OUTPUT ($SIZE)"
echo "  Verify: tar tzf $OUTPUT | head -20"
echo "============================================================"
