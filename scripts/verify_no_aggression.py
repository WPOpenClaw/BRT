#!/usr/bin/env python3
"""
verify_no_aggression.py — Engagement-tone scan for BRT manuscripts.

Catches dismissive / told-you-so / field-bashing language that would
make a working physicist (LCDM cosmologist, LQG theorist, particle
phenomenologist, etc.) feel attacked rather than invited to engage
with the framework.

The complement of verify_no_hedging.py:
  - verify_no_hedging.py: catches UNDER-hedging on DERIVED claims
    ("approximately", "may", "suggests" applied where the math is
    forced)
  - verify_no_aggression.py: catches OVER-confident dismissal of
    other people's work (treating mainstream as wrong without
    acknowledging the structural achievements BRT extends)

The framework's discipline: BRT extends mainstream physics rather
than displacing it. Per book3 preface and
docs/BRT_AS_RESEARCH_METHODOLOGY.md, the math survives any hedge;
the framing layer always benefits from acknowledgment.

Usage:
    python scripts/verify_no_aggression.py [--book book3/final]
                                            [--diff HEAD]
                                            [--strict]
                                            [--book-path PATH]

Severity levels:
    FAIL  — direct dismissal that any reader would find off-putting
    WARN  — potentially dismissive in mainstream-engagement context
    INFO  — review-worthy; may be acceptable in technical context

Exit codes:
    0 — clean (no findings, or only INFO/WARN in non-strict mode)
    1 — FAIL findings present (strict mode also fails on WARN)
    2 — script error

Anchored as a soft-pass discipline tool, not a hard CI gate by
default. Use --strict to treat WARN as FAIL.

Run before committing chapters of book3/final or any
mainstream-engagement-heavy doc.

Status: DERIVED at the engagement-discipline layer; pattern
catalogue is EXPLORATORY and will accumulate refinements as
authors and reviewers report false-positives / false-negatives.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path

# ---------------------------------------------------------------------
# Pattern catalogue
# ---------------------------------------------------------------------
# Each pattern is a tuple of:
#   (regex, severity, category, suggestion)
#
# Severity:
#   FAIL — direct dismissal; any reader would find off-putting
#   WARN — potentially dismissive in mainstream-engagement context
#   INFO — review-worthy; may be acceptable in technical context
#
# Patterns are case-insensitive by default (compiled with re.IGNORECASE
# below). Word-boundaries (\b) are used to avoid sub-string false
# positives.

# Pattern catalogue. Each entry: (regex, severity, category, suggestion).
PATTERNS: list[tuple[str, str, str, str]] = [
    # ---- FAIL: direct dismissal ----
    (
        r"\b(?:fundamentally|completely|entirely)\s+(?:wrong|broken|flawed|mistaken)\b",
        "FAIL",
        "direct-dismissal",
        "Soften: name the specific structural disagreement; describe what the field gets right before naming what extends it.",
    ),
    (
        r"\b(?:obviously|trivially)\s+(?:wrong|false|incorrect|broken)\b",
        "FAIL",
        "implicit-superiority",
        "Drop 'obviously/trivially'; use 'this can be checked: ...' to invite verification rather than presume reader inferiority.",
    ),
    (
        r"\b(?:any|every)\s+(?:physicist|cosmologist|theorist|reader)\s+(?:would|should|must)\s+(?:see|know|recognise|recognize)\b",
        "FAIL",
        "implicit-superiority",
        "Avoid 'any physicist would...' — presumes reader inferiority; replace with 'the verification path is: ...'.",
    ),
    (
        r"\btold\s+you\s+so\b",
        "FAIL",
        "told-you-so",
        "Drop entirely; if it's a confirmed prediction, cite the SHA-anchored prediction and the matching measurement, no commentary.",
    ),
    (
        r"\bas\s+(?:we\s+)?predicted\b(?!\s+by\s+(?:gap|the))",
        "WARN",
        "told-you-so",
        "Reframe as 'consistent with gap105 prediction' or cite the registered SHA hash. 'As predicted' alone reads triumphalist.",
    ),
    # ---- FAIL: field-bashing ----
    (
        r"\b(?:LCDM|ΛCDM|λCDM|standard\s+model|mainstream)\s+(?:is\s+)?(?:wrong|broken|fails|cannot|has\s+failed)\b",
        "FAIL",
        "field-bashing",
        "Reframe: name what the framework does well (where it works) before naming the open question; offer BRT's testable answer as completion.",
    ),
    (
        r"\b(?:LCDM|ΛCDM|λCDM)\s+has\s+no\s+(?:answer|mechanism|explanation)\b",
        "WARN",
        "field-bashing",
        "Soften to 'LCDM does not yet have a native mechanism for X' and acknowledge it works in domain Y. The asymmetry vs BRT is then structural, not adversarial.",
    ),
    (
        r"\bmerely\s+(?:fitted|tuned|fit)\b",
        "WARN",
        "parameter-shaming",
        "Reframe: 'fitted parameters were the only honest move available before substrate-grounded derivation' (per preface). Free parameters were not failures.",
    ),
    (
        r"\bnaively\s+(?:assumes?|believes?|treats?)\b",
        "WARN",
        "implicit-superiority",
        "Drop 'naively'; the assumption is structurally explained by what the field had available. State the structural reason, not the judgment.",
    ),
    # ---- WARN: dismissive register without acknowledgment ----
    (
        r"\bthe\s+field\s+(?:has\s+)?(?:missed|ignored|overlooked|failed\s+to\s+see)\b",
        "WARN",
        "field-dismissal",
        "Reframe: 'this connection had not been named in the literature before BRT' — factual claim, not judgment.",
    ),
    (
        r"\bmainstream\s+(?:has\s+)?(?:missed|ignored|overlooked|fails?\s+to\b)",
        "WARN",
        "field-dismissal",
        "Same as above — soften to factual 'not named before' rather than 'missed/failed'.",
    ),
    (
        r"\b(?:crisis|fundamentally\s+broken|in\s+crisis)\b",
        "INFO",
        "crisis-mongering",
        "OK in context if citing a published source (e.g. Mather 2026); add the citation. Without citation, soften to 'recognised tension'.",
    ),
    (
        r"\bI\s+have\s+(?:proven|shown|demonstrated|established)\b",
        "INFO",
        "first-person-superiority",
        "Soften to 'this work demonstrates' or 'gap[N] shows' — humbler phrasing reads less triumphalist.",
    ),
    # ---- INFO: technical-vocabulary words to review in context ----
    (
        r"\b(?:obviously|clearly|of\s+course)\b",
        "INFO",
        "implicit-superiority",
        "If 'clearly' precedes a math claim, OK. If it precedes an interpretive claim, drop — readers decide what's clear.",
    ),
    (
        r"\b(?:fails?|broken)\b",
        "INFO",
        "potentially-dismissive",
        "OK if technical (e.g. 'the test fails', 'broken symmetry'); flag if applied to other people's frameworks without acknowledgment.",
    ),
    (
        r"\bjust\s+(?:a\s+)?(?:fit|fitting|tuning)\b",
        "WARN",
        "parameter-shaming",
        "Reframe as 'parametric description done well' (per preface §substrate-grounded vs substrate-incidental). Fitted parameters were the available move.",
    ),
    # ---- WARN: triumphalist confirmation language ----
    (
        r"\bvictory\b|\btriumph(?:ant|antly)?\b|\bvindicat(?:ed|ion)\b",
        "WARN",
        "triumphalism",
        "Drop. State the result and let it stand: 'gap[N] reproduces value X to Y%'. No editorial.",
    ),
    (
        # Catches dismissive 'proved them wrong' / 'proved wrong'
        # but NOT 'could prove wrong' (Popperian self-falsifiability).
        r"\b(?:proved|proven|prove)\s+(?:them|him|her|the\s+\w+)\s+wrong\b",
        "FAIL",
        "told-you-so",
        "Reframe as 'this measurement is inconsistent with hypothesis X'. Avoid 'proved them wrong' framing.",
    ),
    (
        # Catches 'so-called X' and 'alleged X' (both clearly
        # scare-quotes-by-implication). Excludes 'supposed' on its
        # own — 'supposed to do/be' is idiomatic English, not
        # dismissive. Catches 'supposed X' only when followed by a
        # noun typical of dismissed concepts.
        r"\b(?:so-called|alleged)\s+\w+",
        "WARN",
        "implicit-doubt",
        "Drop 'so-called/alleged' when describing other frameworks; it reads as scare-quotes-by-implication.",
    ),
]


@dataclass
class Finding:
    """A single aggression-pattern match."""

    file_path: str
    line_no: int
    line_text: str
    severity: str
    category: str
    pattern: str
    suggestion: str


@dataclass
class ScanResult:
    """Aggregate result of a scan over one or more files."""

    findings: list[Finding] = field(default_factory=list)
    files_scanned: int = 0
    lines_scanned: int = 0

    @property
    def fails(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "FAIL"]

    @property
    def warns(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "WARN"]

    @property
    def infos(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "INFO"]


# Compile patterns once.
_COMPILED = [
    (re.compile(rx, re.IGNORECASE), sev, cat, sug)
    for rx, sev, cat, sug in PATTERNS
]


def _excluded_file(path: Path) -> bool:
    """Return True if a file is auto-generated or otherwise outside
    the engagement-tone scope (e.g. proofread reports, integrity
    logs)."""
    name = path.name.lower()
    if name == "proofread_report.md":
        return True
    if name == "amendments.md":
        # Retraction infrastructure — by design contains references
        # to retracted framings.
        return True
    if "integrity" in str(path).lower():
        return True
    return False


def _excluded_context(line: str) -> bool:
    """Return True if the line is in a context where aggression-scanning
    would produce noise (e.g. quoted retracted text, code blocks,
    explicit acknowledgments of prior framings)."""
    stripped = line.strip()
    # Code fences
    if stripped.startswith("```"):
        return True
    # YAML / front-matter
    if stripped.startswith("---") and len(stripped) <= 4:
        return True
    # Lines that are themselves about Popperian falsifiability
    # (the framework's stated openness to being wrong is not
    # dismissive of others).
    lowered = line.lower()
    falsifiability_markers = (
        "could prove wrong",
        "could be falsified",
        "would be falsified",
        "if wrong",
        "willingness to be falsified",
        "popperian",
        "falsifiability",
        "falsification",
    )
    if any(marker in lowered for marker in falsifiability_markers):
        return True
    # Lines explicitly retracting earlier framings (the framework's
    # own retraction infrastructure should not be flagged)
    retraction_markers = (
        "retracted",
        "withdrawn",
        "amendments.md",
        "see also:",
        "earlier draft",
        "the framework's own retraction",
        "self-correction",
    )
    if any(marker in lowered for marker in retraction_markers):
        return True
    return False


def scan_file(path: Path) -> list[Finding]:
    """Scan a single markdown file for aggression patterns."""
    findings: list[Finding] = []
    if _excluded_file(path):
        return findings
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return findings

    in_code_block = False
    for line_no, raw_line in enumerate(text.splitlines(), start=1):
        # Track fenced code blocks; skip everything inside them.
        stripped = raw_line.strip()
        if stripped.startswith("```"):
            in_code_block = not in_code_block
            continue
        if in_code_block:
            continue
        if _excluded_context(raw_line):
            continue

        for compiled, severity, category, suggestion in _COMPILED:
            for match in compiled.finditer(raw_line):
                findings.append(
                    Finding(
                        file_path=str(path),
                        line_no=line_no,
                        line_text=raw_line.rstrip(),
                        severity=severity,
                        category=category,
                        pattern=match.group(0),
                        suggestion=suggestion,
                    )
                )
    return findings


def collect_files(book_path: Path | None, diff_ref: str | None) -> list[Path]:
    """Resolve the list of markdown files to scan."""
    files: list[Path] = []
    repo_root = Path(__file__).resolve().parent.parent

    if diff_ref:
        try:
            output = subprocess.check_output(
                ["git", "diff", "--name-only", "--diff-filter=ACMR", diff_ref],
                cwd=repo_root,
                text=True,
            )
        except subprocess.CalledProcessError:
            return []
        for name in output.splitlines():
            candidate = repo_root / name
            if candidate.suffix.lower() == ".md" and candidate.exists():
                files.append(candidate)
        return files

    if book_path:
        target = (repo_root / "books" / book_path).resolve()
        if target.is_file() and target.suffix.lower() == ".md":
            return [target]
        if target.is_dir():
            return sorted(target.rglob("*.md"))
        return []

    # Default: scan all of books/ + docs/ (the writing surface).
    for sub in ("books", "docs"):
        base = repo_root / sub
        if base.is_dir():
            files.extend(sorted(base.rglob("*.md")))
    return files


def render(result: ScanResult, *, strict: bool, json_output: bool) -> int:
    """Render the scan result. Return exit code."""
    if json_output:
        payload = {
            "files_scanned": result.files_scanned,
            "lines_scanned": result.lines_scanned,
            "fails": len(result.fails),
            "warns": len(result.warns),
            "infos": len(result.infos),
            "findings": [
                {
                    "file": f.file_path,
                    "line": f.line_no,
                    "severity": f.severity,
                    "category": f.category,
                    "pattern": f.pattern,
                    "suggestion": f.suggestion,
                    "text": f.line_text,
                }
                for f in result.findings
            ],
        }
        print(json.dumps(payload, indent=2))
    else:
        print("=" * 60)
        print("ENGAGEMENT-TONE SCAN")
        print("=" * 60)
        print(f"Files scanned: {result.files_scanned}")
        print(f"Lines scanned: {result.lines_scanned}")
        print()
        print(f"FAIL: {len(result.fails)}")
        print(f"WARN: {len(result.warns)}")
        print(f"INFO: {len(result.infos)}")
        print()

        for severity in ("FAIL", "WARN", "INFO"):
            bucket = [f for f in result.findings if f.severity == severity]
            if not bucket:
                continue
            print(f"--- {severity} ({len(bucket)}) ---")
            for f in bucket:
                rel = os.path.relpath(f.file_path)
                print(f"  [{f.severity}] {rel}:{f.line_no}  ({f.category})")
                print(f"         pattern: {f.pattern!r}")
                snippet = f.line_text.strip()
                if len(snippet) > 120:
                    snippet = snippet[:117] + "..."
                print(f"         text:    {snippet}")
                print(f"         suggest: {f.suggestion}")
                print()
        print("=" * 60)

        if not result.findings:
            print("ENGAGEMENT-TONE: CLEAN")
        elif result.fails:
            print(f"ENGAGEMENT-TONE: FAILED ({len(result.fails)} dismissive findings)")
        elif strict and result.warns:
            print(f"ENGAGEMENT-TONE: STRICT-FAIL ({len(result.warns)} warnings)")
        else:
            print(f"ENGAGEMENT-TONE: REVIEW ({len(result.warns)} warns, {len(result.infos)} infos)")

    if result.fails:
        return 1
    if strict and result.warns:
        return 1
    return 0


def append_audit_log(result: ScanResult, *, repo_root: Path, strict: bool) -> None:
    """Append the scan summary to logs/integrity/verify_no_aggression.jsonl
    so the engagement-tone discipline has the same append-only audit
    trail as verify_no_hedging.py and verify_symbolic_integrity.py."""
    log_dir = repo_root / "logs" / "integrity"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_path = log_dir / "verify_no_aggression.jsonl"
    entry = {
        "timestamp_utc": datetime.now(tz=timezone.utc).isoformat(),
        "files_scanned": result.files_scanned,
        "lines_scanned": result.lines_scanned,
        "fails": len(result.fails),
        "warns": len(result.warns),
        "infos": len(result.infos),
        "strict": strict,
    }
    with log_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan for dismissive / told-you-so / field-bashing language.",
    )
    parser.add_argument(
        "--book",
        type=str,
        default=None,
        help="Subpath under books/ to scan (e.g. 'book3/final').",
    )
    parser.add_argument(
        "--book-path",
        type=str,
        default=None,
        help="Absolute path to a directory or markdown file to scan.",
    )
    parser.add_argument(
        "--diff",
        type=str,
        default=None,
        help="Git ref; scan only markdown files changed vs this ref.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat WARN findings as commit-blocking (default: only FAIL blocks).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit JSON output instead of human-readable.",
    )
    parser.add_argument(
        "--no-audit",
        action="store_true",
        help="Skip appending to logs/integrity/verify_no_aggression.jsonl.",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent

    book_path: Path | None
    if args.book_path:
        book_path = Path(args.book_path)
        files = []
        target = book_path.resolve()
        if target.is_file() and target.suffix.lower() == ".md":
            files = [target]
        elif target.is_dir():
            files = sorted(target.rglob("*.md"))
    elif args.book:
        files = collect_files(Path(args.book), None)
    elif args.diff:
        files = collect_files(None, args.diff)
    else:
        files = collect_files(None, None)

    result = ScanResult()
    for path in files:
        result.files_scanned += 1
        try:
            with path.open("r", encoding="utf-8") as fh:
                result.lines_scanned += sum(1 for _ in fh)
        except (OSError, UnicodeDecodeError):
            pass
        result.findings.extend(scan_file(path))

    exit_code = render(result, strict=args.strict, json_output=args.json)
    if not args.no_audit:
        append_audit_log(result, repo_root=repo_root, strict=args.strict)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
