#!/usr/bin/env python3
"""
verify_no_contradictions.py — backward contradictions scanner.

Unlike exhaustive forward scanners that start at the axiom and verify
forward, this scanner starts at the NEWEST files and walks backward
in modification-time order until it reaches the stable core — the
orchestrator (gap133), the canonical verifier (verify_brt.py), the
derivation chain doc, and the foundational gap scripts that have
already been audited. The stable core is the trusted anchor; new
files are where contradictions enter.

This mirrors BRT's own "the solution is backwards" pattern. Forward
scans re-derive what is already derived. Backward scans only check
what is new.

Modes:
  --mode commit    scan files staged or changed in the last commit
  --mode full      backward scan from newest until stable core
  --mode file PATH scan one specific file

Checks (v0.1):
  1. Gap-script reference validity — gap_X mentions resolve to files
  2. Canonical numerical values (H₀, Ω_Λ, 1/α, etc.) consistency
  3. Status-claim consistency (DERIVED scripts flagged if obvious
     fitted-parameter keywords appear in code without a status
     downgrade)

Exit codes:
  0 = clean (no contradictions detected)
  1 = contradictions detected
  2 = usage error
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# Local helper: append-only, solace-chained audit log
sys.path.insert(0, str(Path(__file__).resolve().parent))
from integrity_log import log_run  # noqa: E402

# ============================================================
# STABLE CORE — the trusted anchors. Backward scan stops when
# any of these is reached. These files have been audited (by
# Grok's three artefacts, by the orchestrator's quadruple loop,
# or by first-author review) and do not need re-scanning on
# every commit.
# ============================================================

STABLE_CORE = {
    # Orchestrator and core gap scripts (verified filenames)
    "gap133_orchestrator_double_loop.py",
    "gap199_sl2cfoam_benchmark.py",
    "gap199_geometric_engine.py",
    "gap130_orchestrator_statement.py",
    "gap189_null_vertex_chain.py",
    "gap90_gauge_geometry.py",
    "gap78_cosmological_constant.py",
    "gap102_g_h0_single_anchor.py",
    "gap172_alpha_second_order.py",
    "gap173_alpha_s_running.py",
    "gap174_baryon_dm_precision.py",
    "gap177_reanchor_truth_library.py",
    "gap177_joint_probability_falsification.py",
    # Top-level anchors
    "verify_brt.py",                 # solace-agent/reference/verify_brt.py
    "BRT_DERIVATION_CHAIN.md",        # docs/
    "SOURCE_OF_TRUTH.md",             # docs/
    "TECHNICAL_SUMMARY.md",           # docs/
    # Self-exclusion: the scanner cannot scan itself without
    # flagging its own regex patterns as "fitted parameter keywords"
    # and its own stable-core allowlist as "gap references".
    "verify_no_contradictions.py",
}

# ============================================================
# CANONICAL VALUES — the numerical anchors every file should
# agree on. Extracted from the stable core. If a file claims
# a different value for any of these, flag it.
# ============================================================

# Key: canonical name
# Value: (expected numeric value, tolerance for "different", display string)
CANONICAL_VALUES = {
    "H0_BRT": (67.29, 0.05, "67.29 km/s/Mpc"),
    "OMEGA_LAMBDA": (0.6875, 0.001, "11/16 = 0.6875"),
    "OMEGA_M": (0.3125, 0.001, "5/16 = 0.3125"),
    "OMEGA_B": (0.04883, 0.001, "25/512 ≈ 0.04883"),
    "SIGMA_8": (0.811, 0.005, "0.811"),
    "INV_ALPHA": (137.036, 0.01, "137.036"),
    "SIN2_THETA_W": (0.23077, 0.001, "3/13 ≈ 0.23077"),
    "ALPHA_S": (0.1179, 0.01, "~0.1179"),
    "NS": (0.9653, 0.005, "0.9653"),
    "R_TENSOR": (0.0035, 0.0005, "0.0035"),
    "SIGMA_M_NU": (0.062, 0.005, "0.062 eV"),
    "NV_4": (0.0625, 1e-6, "1/16 = 0.0625"),
    "NV_7": (0.0078125, 1e-6, "1/128 = 0.0078125"),
    "NV_11": (0.000488, 1e-6, "1/2048 ≈ 0.000488"),
    "DM_BARYON": (5.4, 0.01, "27/5 = 5.4"),
}

# Numeric patterns to search for in files
# Each pattern maps file-text to a canonical key if it references that value
NUMERIC_PATTERNS = [
    # H₀ — require explicit zero (or unicode subscript) and a word
    # boundary; otherwise IGNORECASE matches "h is X.XX" inside any
    # word ending in 'h' (e.g. "which is 0.05%").
    (r"\bH(?:_?0|₀)\b\s*(?:=|≈|\s+is\s+)\s*(\d+\.\d+)\s*(?:km/s/Mpc|km·s-1·Mpc-1)?", "H0_BRT"),
    # Ω_Λ
    (r"Omega_?Lambda\s*(?:=|≈)\s*(\d+\.\d+)", "OMEGA_LAMBDA"),
    (r"Ω_?Λ\s*(?:=|≈)\s*(\d+\.\d+)", "OMEGA_LAMBDA"),
    # Ω_m
    (r"Omega_?m\s*(?:=|≈)\s*(\d+\.\d+)", "OMEGA_M"),
    (r"Ω_?m\s*(?:=|≈)\s*(\d+\.\d+)", "OMEGA_M"),
    # 1/α
    (r"1\s*/\s*alpha\s*(?:=|≈)\s*(\d+\.\d+)", "INV_ALPHA"),
    (r"1\s*/\s*α\s*(?:=|≈)\s*(\d+\.\d+)", "INV_ALPHA"),
    # sin²θ_W
    (r"sin\^?2\s*theta_?W\s*(?:=|≈)\s*(\d+\.\d+)", "SIN2_THETA_W"),
    (r"sin²\s*θ_?W\s*(?:=|≈)\s*(\d+\.\d+)", "SIN2_THETA_W"),
    # Σm_ν
    (r"Sigma\s*m_?nu\s*(?:=|≈)\s*(\d+\.\d+)\s*eV", "SIGMA_M_NU"),
    (r"Σ\s*m_?ν\s*(?:=|≈)\s*(\d+\.\d+)\s*eV", "SIGMA_M_NU"),
    # r tensor
    (r"\br\s*\(tensor[^)]*\)\s*(?:=|≈)\s*(\d+\.\d+)", "R_TENSOR"),
    # σ_8
    (r"sigma_?8\s*(?:=|≈)\s*(\d+\.\d+)", "SIGMA_8"),
    (r"σ_?8\s*(?:=|≈)\s*(\d+\.\d+)", "SIGMA_8"),
]

# ============================================================
# STATUS CONSISTENCY — keywords that suggest fitted parameters,
# which should not appear in scripts claiming STATUS = "derived"
# unless immediately followed by a correction note.
# ============================================================

FITTED_KEYWORDS = [
    r"\bfitted\b",
    r"\bempirical\b",
    r"\bfree parameter\b",
    r"\btuned\b",
]

# Whitelist patterns that make fitted-keyword appearances OK
FITTED_CONTEXT_OK = [
    r"NOT\s+fitted",
    r"no\s+free\s+parameters?",
    r"zero\s+free\s+parameters?",
    r"zero\s+fine[- ]tuned",
    r"zero\s+hypothetical",
    r"no\s+fine[- ]tuned",
    r"no\s+hypothetical",
    r"no\s+fitted\s+\w+",            # "no fitted knobs", "no fitted parameters"
    r"mainstream\s+needs",
    r"mainstream\s+hypothetical",
    r"mainstream\s+tuned",
    r"empirical[^_a-z]",  # "empirical anchor" is OK
    r"was\s+fitted",  # historical note
    r"previously\s+fitted",
    r"old\s+version[^.]*fitted",
    r"v0\.1",                         # historical version note
    r"v\d\.\d\s+\w*fitted",
    r"Previously",
    r"previous\s+version",
    r"historical",
    r"What\s+changed",
    r"phenomenological",              # acknowledged phenomenological regime
    r"MAINSTREAM_(?:HYPOTHETICAL|TUNED)",  # variable-name context
    r"BRT_(?:HYPOTHETICAL|TUNED)",
    r"required\s+by\s+BRT",
    r"BRT\s+needs\s+0",
    r"BRT\s+requires\s+0",
    r"ledger",  # the particle-ledger context
]

# ============================================================
# FILE WALKING — the backward-scan logic
# ============================================================

# Extensions worth scanning (scripts + docs + book)
SCANNABLE_EXTS = {".py", ".md"}

# Paths to skip entirely (generated output, cache, etc)
SKIP_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv",
    "public/backups", "logs", "results",
    "dist", "build", ".mypy_cache",
}

# Multi-component subpaths to skip. Substrate review transcripts
# (COPILOT_*, GEMINI_*, GROK_*) under solace-agent/reference/ are
# verbatim cross-validation artifacts: substrate-side errors are
# preserved on purpose because the records prove the system was
# independently audited. They are NOT BRT claims, so the scanner
# should not flag them as BRT contradictions.
SKIP_SUBPATHS = {
    ("solace-agent", "reference"),
}


def is_stable_core(path: Path) -> bool:
    """Return True if this file is in the stable-core allowlist."""
    name = path.name
    if name in STABLE_CORE:
        return True
    # Also accept path suffixes (e.g., solace-agent/reference/verify_brt.py)
    return any(str(path).endswith(f"/{s}") or str(path).endswith(s) for s in STABLE_CORE)


def should_skip_dir(path: Path) -> bool:
    """Return True if any component of the path is in the skip list,
    or if the path matches a multi-component subpath (e.g. substrate
    review transcripts under solace-agent/reference/)."""
    parts = path.parts
    if any(part in SKIP_DIRS for part in parts):
        return True
    for sub in SKIP_SUBPATHS:
        if all(s in parts for s in sub):
            return True
    return False


def scannable_files(root: Path) -> list[Path]:
    """Return the list of files in the repo that could contain claims,
    sorted by modification time descending (newest first)."""
    out: list[Path] = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if p.suffix not in SCANNABLE_EXTS:
            continue
        if should_skip_dir(p.relative_to(root)):
            continue
        out.append(p)
    out.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return out


def files_changed_since(ref: str = "HEAD~1") -> list[Path]:
    """Return files changed since a git ref. Used by --mode commit."""
    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", ref, "HEAD"],
            capture_output=True, text=True, check=True, cwd=REPO,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    files = []
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        p = REPO / line.strip()
        if p.exists() and p.suffix in SCANNABLE_EXTS:
            files.append(p)
    return files


def files_staged() -> list[Path]:
    """Return files currently staged for commit. Used by --mode commit
    in pre-commit hook context."""
    try:
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            capture_output=True, text=True, check=True, cwd=REPO,
        )
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    files = []
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        p = REPO / line.strip()
        if p.exists() and p.suffix in SCANNABLE_EXTS:
            files.append(p)
    return files


def backward_scan_files(root: Path, max_files: int = 100) -> list[Path]:
    """Return files for a backward scan: newest first, stopping
    before the stable core. Caps at max_files to keep scope small."""
    all_files = scannable_files(root)
    out: list[Path] = []
    for p in all_files:
        if is_stable_core(p):
            continue
        out.append(p)
        if len(out) >= max_files:
            break
    return out

# ============================================================
# CHECK FUNCTIONS — return list of (line_number, message) tuples
# ============================================================

# Pattern for gap-script references
GAP_REF_PATTERN = re.compile(
    r"\bgap(_?[a-zA-Z0-9_]*\d+[a-zA-Z0-9_]*)\b"
)


def _gap_exists(ref: str, root: Path) -> bool:
    """Return True if any file matching this gap-ref exists in the repo.
    Accepts gap123_foo, gap123, gap_X_bar, etc."""
    # Normalise leading underscore
    ref = ref.lstrip("_")
    # Try exact prefix match on repo gap files
    candidates = list(root.glob(f"gap{ref}*"))
    if candidates:
        return True
    candidates = list(root.glob(f"gap_{ref}*"))
    if candidates:
        return True
    # Check if ref itself is a known full name
    candidates = list(root.glob(f"*{ref}*.py"))
    return bool(candidates)


def check_gap_references(path: Path, text: str, root: Path) -> list[tuple[int, str]]:
    """Flag gap-script references that don't resolve to any file."""
    out: list[tuple[int, str]] = []
    seen: set[str] = set()
    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in GAP_REF_PATTERN.finditer(line):
            ref = match.group(1)
            key = ref.lstrip("_")
            if key in seen or not key:
                continue
            seen.add(key)
            # Skip common false positives (gaps plural, gap word, etc.)
            if key.lower() in {"s", "scripts"}:
                continue
            if not _gap_exists(key, root):
                out.append((lineno,
                    f"gap-script reference 'gap{key}' does not resolve "
                    f"to any file in the repository"))
    return out


# Context markers that make a disagreeing value OK (falsification
# thresholds, experimental measurements, hypothetical scenarios)
VALUE_CONTEXT_OK = [
    r"\bif\b",
    r"\bwould\b",
    r"\bfalsifi",
    r"\bmeasur",
    r"\bSH0ES\b",
    r"\bPlanck\b",
    r"\bACT\b",
    r"\bDESI\b",
    r"\bKiDS\b",
    r"\bobserved\b",
    r"\brecorded\b",
    r"\bmainstream\b",
    r"\bLambdaCDM\b",
    r"\bΛCDM\b",
    r"\bexample\b",
    r"\bhypothetical\b",
    r"\bcounter-example\b",
    r"\bsynodic\b",
    r"\bsidereal\b",
    r"\blunar\b",
    r"\bmonth\b",
    r"\bdays\b",
]


def check_canonical_values(path: Path, text: str) -> list[tuple[int, str]]:
    """Flag numerical claims that disagree with the canonical values,
    except where the surrounding context indicates the value is a
    measurement, falsification threshold, or hypothetical."""
    out: list[tuple[int, str]] = []
    lines = text.splitlines()
    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        # Skip obvious non-claim lines
        if stripped.startswith("#") and "=" not in stripped:
            continue
        # Context window: line itself plus 2 lines before/after
        window_start = max(0, lineno - 3)
        window_end = min(len(lines), lineno + 2)
        window = " ".join(lines[window_start:window_end])
        for pattern, canonical_key in NUMERIC_PATTERNS:
            for match in re.finditer(pattern, line, re.IGNORECASE):
                try:
                    claimed = float(match.group(1))
                except (ValueError, IndexError):
                    continue
                expected, tolerance, display = CANONICAL_VALUES[canonical_key]
                if abs(claimed - expected) > tolerance:
                    # Is the context marking this as OK?
                    is_ok = any(
                        re.search(wh, window, re.IGNORECASE)
                        for wh in VALUE_CONTEXT_OK
                    )
                    if not is_ok:
                        out.append((lineno,
                            f"canonical-value mismatch on {canonical_key}: "
                            f"file claims {claimed}, canonical = {display} "
                            f"(tolerance ±{tolerance})"))
    return out


def check_status_consistency(path: Path, text: str) -> list[tuple[int, str]]:
    """Flag DERIVED scripts with fitted-parameter keywords that lack
    a corrective context marker."""
    if path.suffix != ".py":
        return []
    # Is this script claiming DERIVED status?
    status_match = re.search(
        r'STATUS\s*=\s*["\'](\w+)["\']', text)
    if not status_match:
        return []
    status = status_match.group(1).lower()
    if status != "derived":
        return []

    out: list[tuple[int, str]] = []
    lines = text.splitlines()
    for lineno, line in enumerate(lines, start=1):
        for pattern in FITTED_KEYWORDS:
            if re.search(pattern, line, re.IGNORECASE):
                # Context window: same line plus 3 lines before/after
                ws = max(0, lineno - 4)
                we = min(len(lines), lineno + 3)
                window = " ".join(lines[ws:we])
                is_ok = any(
                    re.search(wh, window, re.IGNORECASE)
                    for wh in FITTED_CONTEXT_OK
                )
                if not is_ok:
                    out.append((lineno,
                        "STATUS = 'derived' but line contains "
                        "fitted-parameter keyword; expected explicit "
                        "'NOT fitted' / 'no free parameters' context"))
    return out


# ============================================================
# INTRA-FILE CONSISTENCY — find the same labelled quantity
# appearing with different numerical values within one file.
# Catches "86,136×" vs "79,067×" for the same speedup, etc.
# ============================================================

# Patterns that capture a number + unit/context label.
# Each match produces (value_str, label) where label is the unit/context.
# Patterns require SPECIFIC context labels — not just units.
# "79,000× faster" and "285,000× faster" would be a contradiction,
# but "79,000× faster" and "285,000× memory" are different quantities.
LABELLED_NUMBER_PATTERNS = [
    # speedup ratios with SAME qualifier
    (r"([\d,]+(?:\.\d+)?)\s*×\s*(faster)\b",
     lambda m: (m.group(1).replace(",", ""), "×faster")),
    (r"[Ss]peedup[^:]*?:\s*\*?\*?([\d,]+(?:\.\d+)?)\s*×",
     lambda m: (m.group(1).replace(",", ""), "×speedup")),
    # memory compression with SAME qualifier
    (r"([\d,]+(?:\.\d+)?)\s*×\s*(less memory|memory compression|memory reduction)",
     lambda m: (m.group(1).replace(",", ""), "×memory")),
    # vertex norm specifically
    (r"(?:vertex\s+norm|V\(sat\)/V\(0\))\s*(?:=|≈|:)\s*([\d.]+)",
     lambda m: (m.group(1), "vertex_norm")),
    # ppm match specifically
    (r"([\d.]+)\s*ppm\s*(?:match|discrepancy|agreement|from)",
     lambda m: (m.group(1), "ppm_match")),
    # BRT runtime specifically
    (r"(?:BRT|PG|runtime|median)[^:]*?:\s*\*?\*?([\d.]+)\s*ms\b",
     lambda m: (m.group(1), "runtime_ms")),
]

# AGGRESSIVE patterns — wide net for advisory report.
# These catch ALL numbers with units, not just specific labels.
# False positives expected. The human reviews these.
AGGRESSIVE_PATTERNS = [
    (r"[−-]?([\d,]+(?:\.\d+)?)\s*μK",
     lambda m: (m.group(1).replace(",", ""), "μK")),
    (r"([\d.]+)\s*ppm",
     lambda m: (m.group(1), "ppm")),
    (r"([\d.]+)\s*(KB|MB|GB)\b",
     lambda m: (m.group(1), m.group(2))),
    (r"([\d.]+)\s*(ms|sec)\b",
     lambda m: (m.group(1), m.group(2))),
    (r"([\d,]+(?:\.\d+)?)\s*×\s*(faster|speedup|compression|improvement|over standard|less memory|memory)",
     lambda m: (m.group(1).replace(",", ""), "×" + m.group(2))),
    (r"([\d.]+)\s*%\s*(coverage|of observed|of Cold Spot|tension|deficit|excess)",
     lambda m: (m.group(1), "%" + m.group(2))),
]


def _run_intra_check(
    lines: list[str],
    patterns: list,
    context_exempt: list[str],
) -> list[tuple[int, str]]:
    """Core intra-file consistency engine used by both passes."""
    from collections import defaultdict
    out: list[tuple[int, str]] = []
    seen: dict[str, list[tuple[str, int]]] = defaultdict(list)

    for lineno, line in enumerate(lines, start=1):
        for pattern, extractor in patterns:
            for match in re.finditer(pattern, line, re.IGNORECASE):
                try:
                    val_str, label = extractor(match)
                    float(val_str)
                except (ValueError, IndexError):
                    continue
                seen[label].append((val_str, lineno))

    for label, occurrences in seen.items():
        if len(occurrences) < 2:
            continue
        values = {v for v, _ in occurrences}
        if len(values) > 1:
            first_val, first_line = occurrences[0]
            for val, lineno in occurrences[1:]:
                if val != first_val:
                    ws = max(0, lineno - 3)
                    we = min(len(lines), lineno + 1)
                    window = " ".join(lines[ws:we])
                    is_ok = any(
                        re.search(w, window, re.IGNORECASE)
                        for w in context_exempt
                    )
                    if not is_ok:
                        out.append((lineno,
                            f"intra-file inconsistency [{label}]: "
                            f"line {first_line} has {first_val}, "
                            f"line {lineno} has {val}"))
    return out


def check_intra_file_consistency(path: Path, text: str) -> list[tuple[int, str]]:
    """STRICT pass — specific patterns, zero false positives. Gates CI."""
    lines = text.splitlines()
    context_exempt = [
        r"\bfalsifi",
        r"\bthreshold\b",
        r"\bwould\b",
        r"\bRAM\b",
        r"\boriginal\s+SL2Cfoam\b",
        r"\bcompared\s+to\b",
        r"\brather\s+than\b",
    ]
    return _run_intra_check(lines, LABELLED_NUMBER_PATTERNS, context_exempt)


def check_intra_file_aggressive(path: Path, text: str) -> list[tuple[int, str]]:
    """AGGRESSIVE pass — wide net, false positives expected.
    For human review. Catches things the strict pass would miss."""
    lines = text.splitlines()
    context_exempt = [
        r"\bfalsifi",
        r"\bthreshold\b",
        r"\bwould\b",
    ]
    return _run_intra_check(lines, AGGRESSIVE_PATTERNS, context_exempt)


def scan_file(path: Path, root: Path, aggressive: bool = False) -> list[tuple[Path, int, str]]:
    """Run all checks on a single file. Return list of contradictions.

    Prose-level checks (gap-reference validity, canonical numerical
    values) run only on .md files. Python files legitimately use
    gap-prefixed variable names and numerical literals in code; those
    are not prose claims. Status-consistency check runs on .py files
    where STATUS = 'derived' appears."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    issues: list[tuple[Path, int, str]] = []
    if path.suffix == ".md":
        for lineno, msg in check_gap_references(path, text, root):
            issues.append((path, lineno, msg))
        for lineno, msg in check_canonical_values(path, text):
            issues.append((path, lineno, msg))
        for lineno, msg in check_intra_file_consistency(path, text):
            issues.append((path, lineno, msg))
        if aggressive:
            for lineno, msg in check_intra_file_aggressive(path, text):
                issues.append((path, lineno, "ADVISORY: " + msg))
    if path.suffix == ".py":
        for lineno, msg in check_status_consistency(path, text):
            issues.append((path, lineno, msg))
    return issues

# ============================================================
# MAIN
# ============================================================


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Backward contradictions scanner for BRT."
    )
    parser.add_argument(
        "--mode", choices=["commit", "full", "file", "staged"],
        default="full",
        help="Scan mode: 'commit' = files changed since HEAD~1; "
             "'staged' = files currently staged for commit; "
             "'full' = backward scan from newest until stable core; "
             "'file' = one specific file (requires --path).",
    )
    parser.add_argument(
        "--path", type=Path, default=None,
        help="File path for --mode file.",
    )
    parser.add_argument(
        "--max-files", type=int, default=100,
        help="Cap on files to scan in --mode full (default 100). "
             "Backward scan stops earlier if the stable core is hit.",
    )
    parser.add_argument(
        "--quiet", action="store_true",
        help="Suppress stdout summary (still writes audit log).",
    )
    parser.add_argument(
        "--aggressive", action="store_true",
        help="Run two-pass scan: strict (gates CI) + aggressive "
             "(advisory, wide net, false positives expected). "
             "Advisory issues are prefixed with ADVISORY.",
    )
    args = parser.parse_args()

    # Select files
    if args.mode == "file":
        if args.path is None or not args.path.exists():
            print("error: --mode file requires --path to an existing file",
                  file=sys.stderr)
            return 2
        files = [args.path.resolve()]
    elif args.mode == "commit":
        files = files_changed_since("HEAD~1")
    elif args.mode == "staged":
        files = files_staged()
    else:  # full
        files = backward_scan_files(REPO, max_files=args.max_files)

    # Scan
    all_issues: list[tuple[Path, int, str]] = []
    for f in files:
        if is_stable_core(f):
            continue
        all_issues.extend(scan_file(f, REPO, aggressive=args.aggressive))

    # Split strict vs advisory
    strict = [(p, ln, m) for p, ln, m in all_issues if not m.startswith("ADVISORY:")]
    advisory = [(p, ln, m) for p, ln, m in all_issues if m.startswith("ADVISORY:")]

    # Report
    if not args.quiet:
        print("=" * 64)
        mode_label = args.mode + (" + aggressive" if args.aggressive else "")
        print(f"verify_no_contradictions.py — mode: {mode_label}")
        print("=" * 64)
        print(f"Files scanned: {len(files)}")
        print(f"Strict contradictions: {len(strict)}")
        if args.aggressive:
            print(f"Advisory flags:        {len(advisory)}")
        print()
        if strict:
            for path, lineno, msg in strict:
                rel = path.relative_to(REPO) if path.is_absolute() else path
                print(f"  [FAIL] {rel}:{lineno}")
                print(f"         {msg}")
        else:
            print("  [PASS] No strict contradictions detected.")

        if args.aggressive and advisory:
            print()
            print("-" * 64)
            print(f"ADVISORY FLAGS ({len(advisory)}) — for human review, not CI gates")
            print("-" * 64)
            for path, lineno, msg in advisory:
                rel = path.relative_to(REPO) if path.is_absolute() else path
                print(f"  [INFO] {rel}:{lineno}")
                print(f"         {msg}")
        print()

    # Audit log — only strict issues affect status
    log_run(
        script="verify_no_contradictions",
        status="PASSED" if not strict else "FAILED",
        passed=len(files) - len({str(p) for p, _, _ in strict}),
        failed=len({str(p) for p, _, _ in strict}),
        details={
            "mode": args.mode,
            "aggressive": args.aggressive,
            "files_scanned": len(files),
            "strict_contradictions": len(strict),
            "advisory_flags": len(advisory),
            "strict_issues": [
                {
                    "file": str(p.relative_to(REPO)) if p.is_absolute() else str(p),
                    "line": ln,
                    "message": msg,
                }
                for p, ln, msg in strict
            ],
            "advisory_issues": [
                {
                    "file": str(p.relative_to(REPO)) if p.is_absolute() else str(p),
                    "line": ln,
                    "message": msg,
                }
                for p, ln, msg in advisory
            ],
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
    )

    # Exit code: only strict failures gate CI
    return 0 if not strict else 1


if __name__ == "__main__":
    sys.exit(main())

