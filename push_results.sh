#!/usr/bin/env bash
# push_results.sh — Push BRT results to GitHub without rebase pain
#
# What it does:
#   1. Creates a results branch (results/<timestamp>) from current HEAD
#   2. Adds all result files (public/results/, src/data/python-results/)
#   3. Commits with a summary of what changed
#   4. Pushes the branch
#   5. Optionally merges into main via fast-forward
#
# This avoids rebase/merge conflicts entirely — each push is a clean branch.
# The timestamped directories in results/ are gitignored (local logs only).
# Only the flat JSON files in public/results/ and src/data/python-results/ get pushed.
#
# Usage:
#   bash push_results.sh                # push to results/<timestamp> branch
#   bash push_results.sh --to-main      # also merge into main
#   bash push_results.sh --force-main   # push directly to main (overwrites)
#
# If you just want to update results on main without branch gymnastics:
#   bash push_results.sh --force-main

set -euo pipefail
cd "$(dirname "$0")"

MODE="branch"
while [[ $# -gt 0 ]]; do
  case "$1" in
    --to-main)    MODE="merge"; shift ;;
    --force-main) MODE="direct"; shift ;;
    -h|--help)
      echo "Usage: bash push_results.sh [--to-main|--force-main]"
      echo "  (default)       push to results/<timestamp> branch"
      echo "  --to-main       push branch then merge into main"
      echo "  --force-main    commit and push directly on main"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
CURRENT_BRANCH=$(git branch --show-current 2>/dev/null || echo "main")

echo "============================================================"
echo "BRT Results Push"
echo "============================================================"
echo "  Mode:   $MODE"
echo "  Branch: $CURRENT_BRANCH"
echo ""

# ── Collect what changed ──────────────────────────────────────
# Stage result files
git add -f public/results/*.json public/results/*.solace public/results/*.png 2>/dev/null || true
git add -f src/data/python-results/*.json 2>/dev/null || true

# Also stage any new/updated gap script outputs committed to public/results/
git add -f public/results/ 2>/dev/null || true
git add -f src/data/python-results/ 2>/dev/null || true

# Check if there's anything to commit
if git diff --cached --quiet 2>/dev/null; then
  echo "No result changes to push."
  echo ""
  echo "If you just ran the pipeline, results may already be committed."
  echo "To force-push existing commits: git push origin $CURRENT_BRANCH"
  exit 0
fi

# Count changed files
CHANGED=$(git diff --cached --name-only | wc -l)
echo "  Files changed: $CHANGED"
git diff --cached --stat | tail -5

# ── Build commit message ──────────────────────────────────────
# Summarize which result categories updated
CATS=""
git diff --cached --name-only | while read -r f; do
  case "$f" in
    *constraint*)  echo "constraints" ;;
    *mcmc*)        echo "mcmc" ;;
    *tov*)         echo "tov" ;;
    *sparc*)       echo "sparc" ;;
    *lattice*|*qcd*) echo "qcd" ;;
    *atomic*)      echo "atomic" ;;
    *eprl*|*booster*) echo "eprl" ;;
    *iron*|*carbon*|*silicon*) echo "scanner" ;;
    *mstar*)       echo "mstar" ;;
    *verification*|*absorption*) echo "verification" ;;
    *pipeline*)    echo "pipeline" ;;
    *solace*)      echo "solace" ;;
    *)             echo "other" ;;
  esac
done | sort -u | tr '\n' ',' | sed 's/,$//' > /tmp/brt_cats_$$ 2>/dev/null || true
CATS=$(cat /tmp/brt_cats_$$ 2>/dev/null || echo "results")
rm -f /tmp/brt_cats_$$

COMMIT_MSG="results: update $CHANGED files ($CATS) — $(date +%Y-%m-%d)"

echo ""
echo "  Commit: $COMMIT_MSG"
echo ""

# ── Commit and push ───────────────────────────────────────────
case "$MODE" in
  branch)
    BRANCH="results/$TIMESTAMP"
    git checkout -b "$BRANCH"
    git commit -m "$COMMIT_MSG"
    echo "  Pushing $BRANCH..."
    git push -u origin "$BRANCH" || {
      echo "Push failed. Retrying in 2s..."
      sleep 2
      git push -u origin "$BRANCH" || {
        echo "Push failed again. Retrying in 4s..."
        sleep 4
        git push -u origin "$BRANCH" || {
          echo "Push failed 3 times. Check network."
          exit 1
        }
      }
    }
    echo ""
    echo "Pushed to: $BRANCH"
    echo "To merge into main:"
    echo "  git checkout main && git merge $BRANCH && git push origin main"
    # Return to original branch
    git checkout "$CURRENT_BRANCH" 2>/dev/null || true
    ;;

  merge)
    BRANCH="results/$TIMESTAMP"
    git checkout -b "$BRANCH"
    git commit -m "$COMMIT_MSG"
    echo "  Pushing $BRANCH..."
    git push -u origin "$BRANCH"
    echo "  Merging into main..."
    git checkout main
    git pull origin main --ff-only 2>/dev/null || true
    git merge "$BRANCH" --no-edit
    git push origin main
    echo ""
    echo "Merged $BRANCH into main and pushed."
    ;;

  direct)
    # Simplest path: commit on current branch and push
    if [[ "$CURRENT_BRANCH" != "main" ]]; then
      echo "  Switching to main..."
      # Stash the staged changes, switch, then re-apply
      git stash --keep-index
      git checkout main
      git pull origin main --ff-only 2>/dev/null || true
      git stash pop 2>/dev/null || true
      # Re-stage after stash pop
      git add -f public/results/ src/data/python-results/ 2>/dev/null || true
    fi
    git commit -m "$COMMIT_MSG"
    echo "  Pushing to main..."
    git push origin main || {
      echo "  Push rejected — pulling and retrying..."
      git pull origin main --rebase
      git push origin main || {
        echo "  Still failing. Trying force-with-lease..."
        read -rp "  Force push to main? [y/N] " confirm
        if [[ "$confirm" =~ ^[Yy] ]]; then
          git push origin main --force-with-lease
        else
          echo "  Aborted. Your commit is local. Push manually."
          exit 1
        fi
      }
    }
    echo ""
    echo "Results pushed to main."
    ;;
esac

echo ""
echo "============================================================"
echo "  Done. $CHANGED result files pushed."
echo "============================================================"
