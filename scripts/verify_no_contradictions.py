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
import json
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
    "gap133_orchestrator_double_loop.py",
    "gap199_sl2cfoam_benchmark.py",
    "gap130_orchestrator_statement.py",
    "gap189_null_vertex_chain.py",
    "gap90_gauge_from_schubert.py",
    "gap78_omega_lambda.py",
    "gap102_hubble_constant.py",
    "gap172_alpha_precision.py",
    "gap173_alpha_s_precision.py",
    "gap174_baryon_dm_precision.py",
    "gap177_truth_library.py",
    "verify_brt.py",                 # solace-agent/reference/verify_brt.py
    "BRT_DERIVATION_CHAIN.md",        # docs/
    "SOURCE_OF_TRUTH.md",             # docs/
    "TECHNICAL_SUMMARY.md",           # docs/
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
    # H₀
    (r"H_?0?\s*(?:=|≈|\s+is\s+)\s*(\d+\.\d+)\s*(?:km/s/Mpc|km·s-1·Mpc-1)?", "H0_BRT"),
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
    r"empirical[^_a-z]",  # "empirical anchor" is OK
    r"was\s+fitted",  # historical note
    r"previously\s+fitted",
    r"old\s+version[^.]*fitted",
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


def is_stable_core(path: Path) -> bool:
    """Return True if this file is in the stable-core allowlist."""
    name = path.name
    if name in STABLE_CORE:
        return True
    # Also accept path suffixes (e.g., solace-agent/reference/verify_brt.py)
    return any(str(path).endswith(f"/{s}") or str(path).endswith(s) for s in STABLE_CORE)


def should_skip_dir(path: Path) -> bool:
    """Return True if any component of the path is in the skip list."""
    return any(part in SKIP_DIRS for part in path.parts)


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


def check_canonical_values(path: Path, text: str) -> list[tuple[int, str]]:
    """Flag numerical claims that disagree with the canonical values."""
    out: list[tuple[int, str]] = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        # Skip obvious non-claim lines
        if stripped.startswith("#") and "=" not in stripped:
            continue
        for pattern, canonical_key in NUMERIC_PATTERNS:
            for match in re.finditer(pattern, line, re.IGNORECASE):
                try:
                    claimed = float(match.group(1))
                except (ValueError, IndexError):
                    continue
                expected, tolerance, display = CANONICAL_VALUES[canonical_key]
                if abs(claimed - expected) > tolerance:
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
    for lineno, line in enumerate(text.splitlines(), start=1):
        for pattern in FITTED_KEYWORDS:
            if re.search(pattern, line, re.IGNORECASE):
                # Check for whitelist context within the same line
                is_ok = any(
                    re.search(wh, line, re.IGNORECASE)
                    for wh in FITTED_CONTEXT_OK
                )
                if not is_ok:
                    out.append((lineno,
                        f"STATUS = 'derived' but line contains "
                        f"fitted-parameter keyword; expected explicit "
                        f"'NOT fitted' / 'no free parameters' context"))
    return out


def scan_file(path: Path, root: Path) -> list[tuple[Path, int, str]]:
    """Run all checks on a single file. Return list of contradictions."""
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    issues: list[tuple[Path, int, str]] = []
    for lineno, msg in check_gap_references(path, text, root):
        issues.append((path, lineno, msg))
    for lineno, msg in check_canonical_values(path, text):
        issues.append((path, lineno, msg))
    for lineno, msg in check_status_consistency(path, text):
        issues.append((path, lineno, msg))
    return issues

# === END ===
