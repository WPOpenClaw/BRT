#!/usr/bin/env bash
# cherry-pick-security.sh — Forensic cherry-picker for OpenClaw
#
# Clones upstream OpenClaw, analyses commits between the pinned
# pre-acquisition tag and a target tag, then:
#   1. Flags new contributors appearing after the acquisition date
#   2. Detects code-pattern shifts (new imports, style changes, deps)
#   3. Classifies commits as SAFE / TAINTED / REVIEW
#   4. Optionally cherry-picks only SAFE commits onto the pinned base
#
# The idea: genuine bug/security fixes touch src/security/, src/channels/,
# src/media-understanding/.  Tainted commits touch src/wizard/ (onboarding),
# src/providers/, src/gateway/server/ (discovery), or change default models.
#
# Usage:
#   bash bridge/cherry-pick-security.sh                    # analyse only
#   bash bridge/cherry-pick-security.sh --apply            # cherry-pick SAFE
#   bash bridge/cherry-pick-security.sh --target v2026.2.26  # custom range

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
LOG="$BRT_ROOT/bridge/cherry-pick-audit.log"

# --- Configuration ---
PINNED_TAG="v2026.1.30"
TARGET_TAG="v2026.3.13"
ACQUISITION_DATE="2026-02-15"
OPENCLAW_REPO="https://github.com/openclaw/openclaw.git"
WORK_DIR="/tmp/openclaw-forensic-$$"
APPLY=0

# Directories that are SAFE to cherry-pick from
SAFE_DIRS=(
    "src/security/"
    "src/channels/transport/"
    "src/media-understanding/"
    "src/logging/"
    "src/cli/"
    "docs/"
    "test/"
    "tests/"
)

# Directories that are TAINTED — skip any commit touching these
TAINTED_DIRS=(
    "src/wizard/"
    "src/providers/"
    "src/gateway/server/"
    "src/gateway/protocol/"
    "src/agents/"
    "src/routing/"
)

# File patterns that indicate taint
TAINTED_PATTERNS=(
    "openai"
    "codex"
    "gpt-5"
    "gpt-4"
    "api[_-]key"
    "OPENAI_API_KEY"
    "default.*model"
)

# Code style patterns — new patterns appearing post-acquisition
# indicate different contributors / coding standards
STYLE_MARKERS=(
    "import.*from.*@openai"
    "require.*openai"
    "process\.env\.OPENAI"
    "apiKey.*required"
    "throw new.*ApiKeyMissing"
    "oauth.*codex"
)

# --- Parse arguments ---
while [[ $# -gt 0 ]]; do
    case "$1" in
        --apply) APPLY=1; shift ;;
        --target) TARGET_TAG="$2"; shift 2 ;;
        --pinned) PINNED_TAG="$2"; shift 2 ;;
        -h|--help)
            echo "Usage: bash bridge/cherry-pick-security.sh [--apply] [--target TAG]"
            echo "  --apply       Cherry-pick SAFE commits onto pinned base"
            echo "  --target TAG  Analyse up to this tag (default: $TARGET_TAG)"
            echo "  --pinned TAG  Base tag (default: $PINNED_TAG)"
            exit 0 ;;
        *) echo "Unknown: $1"; exit 1 ;;
    esac
done

# --- Helpers ---
ts() { date +'%H:%M:%S'; }

log() {
    echo "[$(ts)] $*" | tee -a "$LOG"
}

# --- Clone upstream ---
echo "=== OpenClaw Forensic Cherry-Picker ==="
echo "Base:   $PINNED_TAG (pre-acquisition)"
echo "Target: $TARGET_TAG"
echo "Date:   acquisition on $ACQUISITION_DATE"
echo "Log:    $LOG"
echo
echo "Started: $(date)" | tee "$LOG"

if [[ -d "$WORK_DIR" ]]; then
    rm -rf "$WORK_DIR"
fi

log "Cloning upstream (shallow, both tags)..."
git clone --no-checkout --filter=blob:none "$OPENCLAW_REPO" "$WORK_DIR" 2>>"$LOG" || {
    log "ERROR: Clone failed. Check network."
    exit 1
}

cd "$WORK_DIR"
git fetch origin "refs/tags/$PINNED_TAG:refs/tags/$PINNED_TAG" \
                 "refs/tags/$TARGET_TAG:refs/tags/$TARGET_TAG" 2>>"$LOG" || true

# =====================================================================
# PHASE 1: Contributor forensics
# =====================================================================
log ""
log "=========================================="
log "PHASE 1: Contributor forensics"
log "=========================================="

# Get all contributors BEFORE acquisition
log "Contributors before $ACQUISITION_DATE:"
PRE_CONTRIBUTORS=$(git log "$PINNED_TAG" --format="%an <%ae>" --until="$ACQUISITION_DATE" \
    | sort -u)
echo "$PRE_CONTRIBUTORS" | tee -a "$LOG"
PRE_COUNT=$(echo "$PRE_CONTRIBUTORS" | wc -l)
log "  Total pre-acquisition contributors: $PRE_COUNT"

# Get all contributors AFTER acquisition
log ""
log "Contributors after $ACQUISITION_DATE:"
POST_CONTRIBUTORS=$(git log "$PINNED_TAG..$TARGET_TAG" --format="%an <%ae>" --after="$ACQUISITION_DATE" \
    | sort -u)
echo "$POST_CONTRIBUTORS" | tee -a "$LOG"
POST_COUNT=$(echo "$POST_CONTRIBUTORS" | wc -l)
log "  Total post-acquisition contributors: $POST_COUNT"

# Find NEW contributors (appeared only after acquisition)
log ""
log "--- NEW contributors (not seen before $ACQUISITION_DATE) ---"
NEW_CONTRIBUTORS=""
while IFS= read -r contributor; do
    [[ -z "$contributor" ]] && continue
    if ! echo "$PRE_CONTRIBUTORS" | grep -qF "$contributor"; then
        NEW_CONTRIBUTORS="$NEW_CONTRIBUTORS$contributor"$'\n'
        log "  [NEW] $contributor"
    fi
done <<< "$POST_CONTRIBUTORS"

if [[ -z "$NEW_CONTRIBUTORS" ]]; then
    log "  No new contributors found."
else
    NEW_COUNT=$(echo "$NEW_CONTRIBUTORS" | grep -c . || true)
    log "  $NEW_COUNT new contributor(s) appeared post-acquisition"
fi

# =====================================================================
# PHASE 2: Commit classification
# =====================================================================
log ""
log "=========================================="
log "PHASE 2: Commit classification"
log "=========================================="

# Get all commits in range
COMMITS=$(git log "$PINNED_TAG..$TARGET_TAG" --format="%H" --reverse)
TOTAL=$(echo "$COMMITS" | grep -c . || true)
log "Total commits to analyse: $TOTAL"

SAFE_LIST="$WORK_DIR/safe_commits.txt"
TAINTED_LIST="$WORK_DIR/tainted_commits.txt"
REVIEW_LIST="$WORK_DIR/review_commits.txt"
: > "$SAFE_LIST"
: > "$TAINTED_LIST"
: > "$REVIEW_LIST"

SAFE_COUNT=0
TAINTED_COUNT=0
REVIEW_COUNT=0

while IFS= read -r sha; do
    [[ -z "$sha" ]] && continue
    SHORT="${sha:0:10}"
    SUBJECT=$(git log -1 --format="%s" "$sha")
    AUTHOR=$(git log -1 --format="%an <%ae>" "$sha")
    COMMIT_DATE=$(git log -1 --format="%ai" "$sha")
    FILES_CHANGED=$(git diff-tree --no-commit-id --name-only -r "$sha" 2>/dev/null || echo "")

    VERDICT="SAFE"
    REASONS=""

    # Check 1: New contributor?
    if echo "$NEW_CONTRIBUTORS" | grep -qF "$AUTHOR" 2>/dev/null; then
        VERDICT="REVIEW"
        REASONS="$REASONS new-contributor;"
    fi

    # Check 2: Touches tainted directories?
    for tdir in "${TAINTED_DIRS[@]}"; do
        if echo "$FILES_CHANGED" | grep -q "^$tdir" 2>/dev/null; then
            VERDICT="TAINTED"
            REASONS="$REASONS touches-$tdir;"
            break
        fi
    done

    # Check 3: Diff contains tainted patterns?
    if [[ "$VERDICT" != "TAINTED" ]]; then
        DIFF_CONTENT=$(git diff-tree -p "$sha" 2>/dev/null || echo "")
        for pattern in "${TAINTED_PATTERNS[@]}"; do
            if echo "$DIFF_CONTENT" | grep -qi "$pattern" 2>/dev/null; then
                if [[ "$VERDICT" == "SAFE" ]]; then
                    VERDICT="REVIEW"
                fi
                REASONS="$REASONS pattern:$pattern;"
            fi
        done

        # Check 4: New code style markers?
        for marker in "${STYLE_MARKERS[@]}"; do
            if echo "$DIFF_CONTENT" | grep -qE "^\+.*$marker" 2>/dev/null; then
                VERDICT="TAINTED"
                REASONS="$REASONS style:$marker;"
                break
            fi
        done
    fi

    # Check 5: Only touches safe dirs? Upgrade REVIEW→SAFE
    if [[ "$VERDICT" == "REVIEW" ]]; then
        ALL_SAFE=1
        while IFS= read -r changed_file; do
            [[ -z "$changed_file" ]] && continue
            FILE_SAFE=0
            for sdir in "${SAFE_DIRS[@]}"; do
                if [[ "$changed_file" == $sdir* ]]; then
                    FILE_SAFE=1
                    break
                fi
            done
            if [[ "$FILE_SAFE" -eq 0 ]]; then
                ALL_SAFE=0
                break
            fi
        done <<< "$FILES_CHANGED"
        if [[ "$ALL_SAFE" -eq 1 && -z "$REASONS" ]]; then
            VERDICT="SAFE"
        fi
    fi

    # Record
    case "$VERDICT" in
        SAFE)
            echo "$sha  $SUBJECT" >> "$SAFE_LIST"
            SAFE_COUNT=$((SAFE_COUNT + 1))
            ;;
        TAINTED)
            echo "$sha  [$REASONS] $SUBJECT" >> "$TAINTED_LIST"
            TAINTED_COUNT=$((TAINTED_COUNT + 1))
            ;;
        REVIEW)
            echo "$sha  [$REASONS] $SUBJECT" >> "$REVIEW_LIST"
            REVIEW_COUNT=$((REVIEW_COUNT + 1))
            ;;
    esac

    # Progress
    DONE=$((SAFE_COUNT + TAINTED_COUNT + REVIEW_COUNT))
    if (( DONE % 25 == 0 )); then
        log "  Analysed $DONE/$TOTAL commits..."
    fi

done <<< "$COMMITS"

# =====================================================================
# PHASE 3: Code pattern shift detection
# =====================================================================
log ""
log "=========================================="
log "PHASE 3: Code pattern shift detection"
log "=========================================="

log "Scanning for style/dependency shifts in TAINTED commits..."

# Check package.json changes for new OpenAI-related deps
PKG_COMMITS=$(git log "$PINNED_TAG..$TARGET_TAG" --format="%H" -- "package.json" "pnpm-lock.yaml" 2>/dev/null || echo "")
if [[ -n "$PKG_COMMITS" ]]; then
    log "  Commits touching package.json / lockfile:"
    while IFS= read -r psha; do
        [[ -z "$psha" ]] && continue
        PSUBJECT=$(git log -1 --format="%s" "$psha")
        PDIFF=$(git diff-tree -p "$psha" -- "package.json" 2>/dev/null || echo "")
        if echo "$PDIFF" | grep -qi "openai\|codex\|gpt-" 2>/dev/null; then
            log "    [TAINTED-DEP] ${psha:0:10} $PSUBJECT"
        else
            log "    [OK-DEP]      ${psha:0:10} $PSUBJECT"
        fi
    done <<< "$PKG_COMMITS"
fi

# =====================================================================
# PHASE 4: Report
# =====================================================================
log ""
log "=========================================="
log "PHASE 4: Results"
log "=========================================="
log ""
log "  SAFE:    $SAFE_COUNT commits (clean to cherry-pick)"
log "  TAINTED: $TAINTED_COUNT commits (OpenAI contamination)"
log "  REVIEW:  $REVIEW_COUNT commits (manual inspection needed)"
log ""
log "Files:"
log "  $SAFE_LIST"
log "  $TAINTED_LIST"
log "  $REVIEW_LIST"

if [[ "$TAINTED_COUNT" -gt 0 ]]; then
    log ""
    log "--- TAINTED commits (DO NOT cherry-pick) ---"
    cat "$TAINTED_LIST" | while IFS= read -r line; do
        log "  $line"
    done
fi

if [[ "$REVIEW_COUNT" -gt 0 ]]; then
    log ""
    log "--- REVIEW commits (inspect manually) ---"
    cat "$REVIEW_LIST" | while IFS= read -r line; do
        log "  $line"
    done
fi

# =====================================================================
# PHASE 5: Apply (optional)
# =====================================================================
if [[ "$APPLY" -eq 1 ]]; then
    log ""
    log "=========================================="
    log "PHASE 5: Cherry-picking SAFE commits"
    log "=========================================="

    if [[ "$SAFE_COUNT" -eq 0 ]]; then
        log "No SAFE commits to apply."
    else
        # Work on the pinned installation
        OPENCLAW_DIR="$HOME/.openclaw"
        if [[ ! -d "$OPENCLAW_DIR/.git" ]]; then
            log "ERROR: $OPENCLAW_DIR is not a git repo. Cannot cherry-pick."
            log "       Run install-bridge.sh first to clone at $PINNED_TAG."
            exit 1
        fi

        # Create a forensic branch
        FORENSIC_BRANCH="brt-security-patches-$(date +%Y%m%d)"
        log "Creating branch: $FORENSIC_BRANCH"
        git -C "$OPENCLAW_DIR" checkout -b "$FORENSIC_BRANCH" "$PINNED_TAG" 2>>"$LOG"

        APPLIED=0
        FAILED=0
        while IFS= read -r line; do
            CHERRY_SHA=$(echo "$line" | awk '{print $1}')
            CHERRY_SUBJECT=$(echo "$line" | cut -d' ' -f3-)
            if git -C "$OPENCLAW_DIR" cherry-pick --no-commit "$CHERRY_SHA" 2>>"$LOG"; then
                git -C "$OPENCLAW_DIR" commit -m "[security-patch] $CHERRY_SUBJECT" \
                    -m "Cherry-picked from upstream $CHERRY_SHA" \
                    -m "Forensic audit: SAFE classification" 2>>"$LOG"
                APPLIED=$((APPLIED + 1))
                log "  [OK] ${CHERRY_SHA:0:10} $CHERRY_SUBJECT"
            else
                git -C "$OPENCLAW_DIR" cherry-pick --abort 2>/dev/null || true
                FAILED=$((FAILED + 1))
                log "  [CONFLICT] ${CHERRY_SHA:0:10} $CHERRY_SUBJECT — skipped"
            fi
        done < "$SAFE_LIST"

        log ""
        log "Applied: $APPLIED  Conflicts: $FAILED"
        log "Branch: $FORENSIC_BRANCH"
        log ""
        log "To use: git -C $OPENCLAW_DIR checkout $FORENSIC_BRANCH"
        log "To revert: git -C $OPENCLAW_DIR checkout $PINNED_TAG"
    fi
else
    log ""
    log "Dry run complete. To apply SAFE commits:"
    log "  bash bridge/cherry-pick-security.sh --apply --target $TARGET_TAG"
fi

# =====================================================================
# Cleanup
# =====================================================================
log ""
log "Audit log: $LOG"
log "Work dir:  $WORK_DIR (remove when done: rm -rf $WORK_DIR)"
log "Finished:  $(date)"
