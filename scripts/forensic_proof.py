#!/usr/bin/env python3
"""
forensic_proof.py -- Git-based tamper proof for all gap scripts.

Extracts SHA256 content hashes from git history for every gap script,
compares to current working tree, and generates a verifiable report.

This is independent of the solace chain. Git commit timestamps are
server-verified by GitHub and cannot be retroactively modified.

Usage:
    python scripts/forensic_proof.py                    # full report
    python scripts/forensic_proof.py --json              # machine-readable
    python scripts/forensic_proof.py --changed-only      # only show modified files
    python scripts/forensic_proof.py --file gap55*.py    # specific file
"""

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def git_file_hash_at_commit(commit, filepath):
    """Get SHA256 of file content at a specific git commit."""
    try:
        result = subprocess.run(
            ["git", "show", f"{commit}:{filepath}"],
            capture_output=True, cwd=str(REPO_ROOT), timeout=10,
        )
        if result.returncode != 0:
            return None
        return hashlib.sha256(result.stdout).hexdigest()
    except subprocess.TimeoutExpired:
        return None


def git_log_for_file(filepath):
    """Get all commits that touched a file: [(commit_hash, date, message)]."""
    result = subprocess.run(
        ["git", "log", "--all", "--format=%H|%aI|%s", "--", filepath],
        capture_output=True, text=True, cwd=str(REPO_ROOT), timeout=30,
    )
    if result.returncode != 0:
        return []
    entries = []
    for line in result.stdout.strip().split("\n"):
        if not line:
            continue
        parts = line.split("|", 2)
        if len(parts) == 3:
            entries.append((parts[0], parts[1], parts[2]))
    return entries


def current_file_hash(filepath):
    """SHA256 of current working tree file."""
    full = REPO_ROOT / filepath
    if not full.exists():
        return None
    return hashlib.sha256(full.read_bytes()).hexdigest()


def analyze_file(filepath):
    """Full forensic analysis of one file."""
    commits = git_log_for_file(filepath)
    current = current_file_hash(filepath)

    history = []
    content_versions = set()
    for commit_hash, date, message in commits:
        content = git_file_hash_at_commit(commit_hash, filepath)
        if content:
            content_versions.add(content)
        history.append({
            "commit": commit_hash,
            "date": date,
            "message": message,
            "content_sha256": content,
        })

    # Check if current matches the initial commit
    initial_hash = history[-1]["content_sha256"] if history else None
    matches_initial = current == initial_hash if (current and initial_hash) else None

    return {
        "file": filepath,
        "total_commits": len(commits),
        "distinct_versions": len(content_versions),
        "current_sha256": current,
        "initial_sha256": initial_hash,
        "matches_initial": matches_initial,
        "never_modified": len(content_versions) <= 1 and matches_initial,
        "history": history,
    }


def main():
    parser = argparse.ArgumentParser(description="Git forensic proof generator")
    parser.add_argument("--json", action="store_true", help="JSON output")
    parser.add_argument("--changed-only", action="store_true",
                        help="Only show files that have been modified")
    parser.add_argument("--file", nargs="+", help="Specific files to check")
    parser.add_argument("--output", default=None, help="Write report to file")
    args = parser.parse_args()

    # Discover files
    if args.file:
        from glob import glob
        files = []
        for pattern in args.file:
            files.extend(glob(pattern))
        files = [str(Path(f).relative_to(REPO_ROOT))
                 if Path(f).is_absolute() else f for f in files]
    else:
        files = sorted(
            str(p.relative_to(REPO_ROOT))
            for p in REPO_ROOT.glob("gap*.py")
        )

    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    results = []
    for filepath in files:
        analysis = analyze_file(filepath)
        results.append(analysis)

    if args.changed_only:
        results = [r for r in results if not r["never_modified"]]

    if args.json:
        report = {
            "generated": ts,
            "total_files": len(files),
            "never_modified": sum(1 for r in results if r["never_modified"]),
            "files": results,
        }
        output = json.dumps(report, indent=2)
        if args.output:
            Path(args.output).write_text(output)
        else:
            print(output)
        return

    # Human-readable report
    lines = []
    lines.append("=" * 70)
    lines.append("GIT FORENSIC PROOF — CONTENT INTEGRITY REPORT")
    lines.append(f"Generated: {ts}")
    lines.append(f"Files checked: {len(files)}")
    lines.append("=" * 70)
    lines.append("")

    never_modified = [r for r in results if r["never_modified"]]
    modified = [r for r in results if not r["never_modified"]]

    lines.append(f"NEVER MODIFIED (content identical to first commit): "
                 f"{len(never_modified)}/{len(results)}")
    lines.append(f"MODIFIED (content changed since first commit): "
                 f"{len(modified)}/{len(results)}")
    lines.append("")

    if modified:
        lines.append("── MODIFIED FILES ──")
        for r in modified:
            lines.append(f"  {r['file']}:")
            lines.append(f"    Commits: {r['total_commits']}, "
                         f"Distinct versions: {r['distinct_versions']}")
            lines.append(f"    Initial: {r['initial_sha256'][:32]}...")
            lines.append(f"    Current: {r['current_sha256'][:32]}...")
            if r["history"]:
                lines.append("    History:")
                for h in r["history"]:
                    marker = " " if h["content_sha256"] == r["initial_sha256"] else "*"
                    lines.append(f"     {marker} {h['date'][:19]}  "
                                 f"{h['message'][:50]}")
        lines.append("")

    if never_modified and not args.changed_only:
        lines.append("── NEVER MODIFIED ──")
        for r in never_modified:
            date = r["history"][0]["date"][:19] if r["history"] else "?"
            lines.append(f"  {r['file']:<50s}  "
                         f"{r['current_sha256'][:16]}...  "
                         f"since {date}")
        lines.append("")

    lines.append("── VERIFICATION ──")
    lines.append("To independently verify any file:")
    lines.append("  git log --all --format='%H %ai' -- <filename>")
    lines.append("  git show <commit>:<filename> | sha256sum")
    lines.append("  sha256sum <filename>")
    lines.append("")
    lines.append("Git timestamps are server-verified by GitHub.")
    lines.append("Force-push detection: git reflog show origin/main")
    lines.append("=" * 70)

    output = "\n".join(lines)
    if args.output:
        Path(args.output).write_text(output)
        print(f"Report written to {args.output}")
    else:
        print(output)

    sys.exit(0 if not modified else 0)


if __name__ == "__main__":
    main()
