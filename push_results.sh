#!/usr/bin/env bash
# push_results.sh — Push BRT results + run logs to GitHub
#
# What it does:
#   1. Stages all result files (public/results/, src/data/python-results/)
#   2. Stages pipeline run logs (logs/run_*/summary.json + *.log)
#   3. Commits with a summary of what changed
#   4. Pushes (branch, merge, or direct mode)
#
# The logs/ directory contains timestamped pipeline run output.
# The public/results/ directory contains the actual computed results (JSON/PNG).
#
# Usage:
#   bash push_results.sh                # push to results/<timestamp> branch
#   bash push_results.sh --to-main      # also merge into main
#   bash push_results.sh --force-main   # push directly to main (overwrites)
#   bash push_results.sh --logs-only    # push only logs/ (no result JSONs)
#   bash push_results.sh --no-logs      # push only results (skip logs/)

set -euo pipefail
cd "$(dirname "$0")"

MODE="branch"
PUSH_LOGS=1
PUSH_RESULTS=1
MINIMAL=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --to-main)    MODE="merge"; shift ;;
    --force-main) MODE="direct"; shift ;;
    --logs-only)  PUSH_RESULTS=0; shift ;;
    --no-logs)    PUSH_LOGS=0; shift ;;
    --minimal)    MINIMAL=1; shift ;;
    -h|--help)
      echo "Usage: bash push_results.sh [--to-main|--force-main] [--logs-only|--no-logs] [--minimal]"
      echo "  (default)       push results + logs to results/<timestamp> branch"
      echo "  --to-main       push branch then merge into main"
      echo "  --force-main    commit and push directly on main"
      echo "  --logs-only     push only pipeline logs (skip result JSONs)"
      echo "  --no-logs       push only results (skip pipeline logs)"
      echo "  --minimal       stage only verification-essential files (smaller push)"
      exit 0 ;;
    *) echo "Unknown option: $1"; exit 1 ;;
  esac
done

TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
CURRENT_BRANCH=$(git branch --show-current 2>/dev/null || echo "main")

echo "============================================================"
echo "BRT Results Push"
echo "============================================================"
echo "  Mode:    $MODE"
echo "  Branch:  $CURRENT_BRANCH"
echo "  Results: $([ "$PUSH_RESULTS" -eq 1 ] && echo "yes" || echo "skip")"
echo "  Logs:    $([ "$PUSH_LOGS" -eq 1 ] && echo "yes" || echo "skip")"
echo "  Minimal: $([ "$MINIMAL" -eq 1 ] && echo "yes" || echo "no")"
echo ""

# ── Stage result files ───────────────────────────────────────
if [[ "$PUSH_RESULTS" -eq 1 ]]; then
  if [[ "$MINIMAL" -eq 1 ]]; then
    # Stage only verification-essential files
    git add -f public/results/pipeline-*.json 2>/dev/null || true
    git add -f public/results/BRT_SCIENCE_VERIFICATION*.json 2>/dev/null || true
    git add -f public/results/BRT_FULL_CHAIN*.json 2>/dev/null || true
    git add -f public/results/BRT_RESULTS_MASTER.* 2>/dev/null || true
    git add -f public/results/*.solace 2>/dev/null || true
    git add -f public/results/*_absorption.json 2>/dev/null || true
    git add -f public/results/gap*-*.json 2>/dev/null || true
    git add -f src/data/python-results/*.json 2>/dev/null || true
  else
    # Stage everything in public/results/ (json, png, solace, csv, txt, etc.)
    git add -f public/results/ 2>/dev/null || true
    git add -f src/data/python-results/ 2>/dev/null || true
  fi
fi

# ── Stage pipeline run logs ──────────────────────────────────
if [[ "$PUSH_LOGS" -eq 1 ]]; then
  if [[ "$MINIMAL" -eq 1 ]]; then
    # Stage only summary.json from each run (skip per-script .log files)
    for run_dir in logs/run_*/; do
      if [[ -f "${run_dir}summary.json" ]]; then
        git add -f "${run_dir}summary.json" 2>/dev/null || true
      fi
    done
  else
    # Stage ALL run directories (not just latest)
    for run_dir in logs/run_*/; do
      if [[ -d "$run_dir" ]]; then
        git add -f "$run_dir" 2>/dev/null || true
      fi
    done
  fi

  # Stage verification logs (extensionless files in logs/)
  for vlog in logs/*_verification; do
    if [[ -f "$vlog" ]]; then
      git add -f "$vlog" 2>/dev/null || true
    fi
  done
  # Stage any other loose log files (json, txt)
  git add -f logs/*.json logs/*.txt 2>/dev/null || true

  RUN_COUNT=$(ls -d logs/run_*/ 2>/dev/null | wc -l)
  echo "  Run directories: $RUN_COUNT"
fi

# Check if there's anything to commit
if git diff --cached --quiet 2>/dev/null; then
  echo "No changes to push."
  echo ""
  echo "If you just ran the pipeline, results may already be committed."
  echo "To force-push existing commits: git push origin $CURRENT_BRANCH"
  exit 0
fi

# Count changed files
CHANGED=$(git diff --cached --name-only | wc -l)
echo "  Files staged: $CHANGED"
git diff --cached --stat | tail -5

# ── Build commit message ──────────────────────────────────────
CATS=$(git diff --cached --name-only | while read -r f; do
  case "$f" in
    logs/*)        echo "logs" ;;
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
done | sort -u | tr '\n' ',' | sed 's/,$//')
CATS="${CATS:-results}"

COMMIT_MSG="results: update $CHANGED files ($CATS) — $(date +%Y-%m-%d)"

echo ""
echo "  Commit: $COMMIT_MSG"
echo ""

# ── Commit and push ───────────────────────────────────────────
case "$MODE" in
  branch)
    # Sync with remote before branching to avoid conflicts
    echo "  Syncing with remote main..."
    git pull origin main --rebase 2>/dev/null || true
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
    # Sync with remote before branching to avoid conflicts
    echo "  Syncing with remote main..."
    git pull origin main --rebase 2>/dev/null || true
    BRANCH="results/$TIMESTAMP"
    git checkout -b "$BRANCH"
    git commit -m "$COMMIT_MSG"
    echo "  Pushing $BRANCH..."
    git push -u origin "$BRANCH"
    echo "  Merging into main..."
    git checkout main
    git pull origin main --rebase 2>/dev/null || true
    git merge "$BRANCH" --no-edit
    git push origin main
    echo ""
    echo "Merged $BRANCH into main and pushed."
    ;;

  direct)
    # Simplest path: commit on current branch and push
    if [[ "$CURRENT_BRANCH" != "main" ]]; then
      echo "  Switching to main..."
      git stash 2>/dev/null || true
      git checkout main
      git stash pop 2>/dev/null || true
    fi
    # Always sync with remote before committing
    echo "  Syncing with remote main..."
    git pull origin main --rebase 2>/dev/null || git pull origin main --ff-only 2>/dev/null || true
    # Re-stage after pull (rebase can unstage files)
    if [[ "$PUSH_RESULTS" -eq 1 ]]; then
      git add -f public/results/ src/data/python-results/ 2>/dev/null || true
    fi
    if [[ "$PUSH_LOGS" -eq 1 ]]; then
      for rd in logs/run_*/; do
        [[ -d "$rd" ]] && git add -f "$rd" 2>/dev/null || true
      done
      git add -f logs/*.json logs/*.txt 2>/dev/null || true
      for vl in logs/*_verification; do
        [[ -f "$vl" ]] && git add -f "$vl" 2>/dev/null || true
      done
    fi
    # Check if there's still something to commit after re-staging
    if git diff --cached --quiet 2>/dev/null; then
      echo "  Nothing to commit after sync — results may already be on main."
      exit 0
    fi
    git commit -m "$COMMIT_MSG"
    echo "  Pushing to main..."
    git push origin main || {
      echo "  Push rejected — rebasing and retrying..."
      git pull origin main --rebase
      git push origin main || {
        echo "  Push failed. Check network or permissions."
        exit 1
      }
    }
    echo ""
    echo "Results pushed to main."
    ;;
esac

echo ""
echo "============================================================"
echo "  Done. $CHANGED files pushed."
echo "============================================================"
