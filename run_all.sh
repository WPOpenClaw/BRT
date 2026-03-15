#!/usr/bin/env bash
# BRT: One-command full verification and export.
# Usage: ./run_all.sh [tier]
#   tier: integrity | core | light | full (default: light)
set -euo pipefail

TIER="${1:-light}"

echo "============================================================"
echo "  BRT — Bounded Resonance Theory"
echo "  Full verification run (tier: $TIER)"
echo "============================================================"
echo ""

# Step 1: Symbolic integrity
echo "[1/4] Symbolic integrity check..."
python scripts/verify_symbolic_integrity.py
echo ""

# Step 2: Verification suite
echo "[2/4] Running verification suite (tier: $TIER)..."
bash verification/verify.sh "$TIER"
echo ""

# Step 3: Export results to JSON
echo "[3/4] Exporting results to public/results/..."
python scripts/export_results.py
echo ""

# Step 4: Summary
echo "[4/4] Generating summary..."
TOTAL=$(find public/results -name '*.json' 2>/dev/null | wc -l)
echo "  Result files: $TOTAL"
echo "  Tier: $TIER"
echo ""
echo "============================================================"
echo "  BRT verification complete."
echo "  Results in: public/results/"
echo "  Logs in: stdout (pipe to file to save)"
echo "============================================================"
