#!/usr/bin/env python3
"""
verify_no_hedging.py -- Detect hedging language in DERIVED scripts and docs.

Modes:
  Full sweep (first run or --full):
    Scans all gap*.py, docs/, README.md for hedging patterns.
    Writes timestamp to .hedge_verified for subsequent diff-only runs.

  Diff mode (default after first run):
    Only checks files changed since last verification timestamp.
    Much faster for CI.

  --diff <commit>:
    Check only files changed since <commit> (e.g. HEAD~5, main).

  Geometric scan (first pass):
    Hedges cluster near geometric anchors (tanh, PG(2,F₃), d=4, DERIVED).
    Scan these zones first — most hedges occur within ±5 lines of a
    geometric keyword.  This pass is fast and catches the majority.

  Full regex (second pass):
    Remaining lines get the full pattern sweep.  Skipped if --geometric-only.

Rules:
  - DERIVED scripts: hedging words are ERRORS (blocks CI)
  - EXPLORATORY/PHENOMENOLOGICAL scripts: hedging in docstrings/comments
    is allowed; hedging in test names or assertion messages is an ERROR
  - docs/SOURCE_OF_TRUTH.md: hedging is always an ERROR
  - README.md: hedging in derived-claim sections is an ERROR
  - Historical/musing docs: SKIPPED (progression/story docs preserve hedging)

Exit codes:
  0 = clean (no hedging found)
  1 = hedging detected
  2 = usage error
"""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
STATE_FILE = REPO / ".hedge_verified"

# Local helper: append-only, solace-chained audit log for integrity gates
sys.path.insert(0, str(Path(__file__).resolve().parent))
from integrity_log import log_run  # noqa: E402

# ── Geometric anchors ──
# Hedges cluster near these keywords.  Lines within GEOMETRIC_RADIUS
# of an anchor line are scanned first (fast pass).  The pattern:
# someone writes a geometric derivation, then hedges the conclusion.
GEOMETRIC_ANCHORS = [
    r"\btanh\b", r"\bPG\(2", r"\bd\s*=\s*4\b", r"\bDERIVED\b",
    r"\bPoincar[eé]\b", r"\bSchubert\b", r"\bPascal\b",
    r"\bC\(\d+,\s*\d+\)", r"\bSU\(3\)", r"\bSU\(2\)", r"\bU\(1\)",
    r"\b137\b", r"\b0\.800\b", r"\bholonomy\b", r"\bLagrangian\b",
    r"\bsin²θ_W\b", r"\bseesaw\b", r"\bCKM\b", r"\bPMNS\b",
    r"\bBruhat\b", r"\bFano\b", r"\bsimplex\b",
]
GEOMETRIC_RADIUS = 5  # lines above/below an anchor to prioritise

# ── Doc classification ──
# Historical/musing docs show the progression and story behind BRT.
# Hedging is acceptable here — these are working notes, hypotheses,
# and discovery narratives that predate derivations.
HISTORICAL_DOCS = {
    "musings.md", "musings_verification.md",
    "HYPOTHESIS_BOUNCE_UNIVERSE.md", "AI_ORIGIN.md",
    "DISCOVERIES.md", "BEYOND_SCIENCE_EXPANSION.md",
    "COSMIC_WEB_EMERGENCE.md", "GENESIS_GEOMETRY.md",
    "SL2CFOAM_DISCOVERY_REPORT.md", "PASCAL_SELF_FEEDING.md",
    "HEXALOGY.md", "ANCIENT_GEOMETRY_VERIFICATION.md",
    "ADVERSARIAL_CONVERGENCE_PROOF.md",
    "SYMBOLIC_ACCELERATION.md",
    "NEW_SESSION_PROMPT.md", "MULTI_AGENT_RESEARCH_OS.md",
    "SUBSTRATE_INSIGHT.md", "MUSINGS_ON_CLOSURE.md",
    "COLLABORATION_NOTE.md",
}

# Canonical docs: current truth, hedging is an error
CANONICAL_DOCS = {
    "SOURCE_OF_TRUTH.md", "BRT_CORE_STRUCTURE.md",
    "TECHNICAL_SUMMARY.md", "RELEASE_INTEGRITY.md",
    "UNIVERSAL_TRUTH_TABLE.md", "GEOMETRIC_AUDIT_2026_03_11.md",
    "VERIFICATION_REPORT.md", "TOE_ASSESSMENT.md",
}

# Planning/future docs: forward-looking, hedging is acceptable
PLANNING_DOCS = {
    "WHATISNEXT.md", "NEXT_EXPERIMENT_NEFF.md",
    "EPRL_SIMULATION_PLAN.md", "ROADMAP.md",
    "UNIVERSAL_TRUTH_LIBRARY_PLAN.md",
}

# ── Hedging patterns ──
# Words/phrases that weaken derived claims.  Grouped by severity.
# Each pattern is (regex, description, severity).
# severity: "hard" = always wrong in DERIVED; "soft" = context-dependent

HEDGE_PATTERNS = [
    # Hard hedges: these undermine derived results
    (r"\bmight\b(?!\s+be\s+needed)", "hedging word 'might'", "hard"),
    (r"\bcould\s+(?:potentially|possibly|perhaps)", "'could potentially/possibly/perhaps'", "hard"),
    (r"\bsuggests?\s+that\b", "'suggests that' (use 'shows' or 'proves')", "hard"),
    (r"\bappears?\s+to\b", "'appears to' (use 'is' for derived results)", "hard"),
    (r"\bhints?\s+at\b", "'hints at' (use 'shows' or 'derives')", "hard"),
    (r"\bseems?\s+to\b", "'seems to' (use 'is')", "hard"),
    (r"\bpresumably\b", "'presumably'", "hard"),
    (r"\bspeculat(?:e|ion|ive)\b", "speculation language", "hard"),
    (r"\btentativ(?:e|ely)\b", "'tentative/tentatively'", "hard"),
    (r"\bDISCONNECTION\b", "DISCONNECTION warning (forbidden)", "hard"),
    (r"\bpossibly\b", "'possibly'", "hard"),
    (r"\bperhaps\b", "'perhaps'", "hard"),
    (r"\bit\s+is\s+(?:possible|conceivable)\s+that\b",
     "'it is possible/conceivable that'", "hard"),
    (r"\bwe\s+(?:speculate|conjecture|hypothesize)\b",
     "'we speculate/conjecture/hypothesize'", "hard"),
    (r"\broughly\b(?!\s*(?:speaking|equivalent))", "'roughly'", "soft"),
    (r"\bhand-?wav(?:e|y|ing)\b", "hand-waving language", "hard"),

    # Status downgrades
    (r"(?:downgrad|demot)(?:e|ed|ing)\s+(?:to\s+)?(?:exploratory|phenomenological)",
     "status downgrade language", "hard"),
]

# Files/directories to always skip
SKIP_PATTERNS = [
    r"\.git/", r"node_modules/", r"\.venv/", r"dist/",
    r"__pycache__/", r"\.egg-info/", r"\.pyc$",
    r"paper/", r"prompts/",  # Papers and prompts use academic language
    r"books/",  # Book chapters: long-form prose with EXPLORATORY/FRAMING
                # hedging required by .claude/rules/symbolic-integrity.md
                # (the chapter's status block tags the layer; the math
                # is anchored to gap scripts, which are scanned).
    r"logs/",  # Audit logs contain serialized prior findings — self-eating
    r"\.solace-chain/",  # Chain records serialize arbitrary anchored text
]

# Allowlist: specific (file, line_content_substring) pairs that are OK
ALLOWLIST = [
    # CLAUDE.md open research questions (honest about unknowns)
    ("CLAUDE.md", "pattern-promoted-to-derivation"),
    ("CLAUDE.md", "Open Research Questions"),
    # Exploratory scripts with explicit honest_caveats JSON fields
    ("gap66_receptor_evolution_d4.py", '"honest_caveats"'),
    ("gap48_seti_stratification.py", '"caveat"'),
    ("gap48b_seti_refined_filter.py", '"caveat"'),
    ("gap48c_seti_triple_coincidence.py", '"caveat"'),
    ("gap48d_seti_false_positive.py", '"caveat"'),
    ("gap48e_seti_habcat_crossmatch.py", '"caveat"'),
    # verify_no_hedging.py itself (this file)
    ("verify_no_hedging.py", ""),
    # proofread_book.py also defines hedge-pattern regexes for the
    # final-pass hedge scan (Section F); same self-reference issue
    ("proofread_book.py", ""),
    # Test files that test for hedging
    ("test_mstar_propagator.py", ""),
    # Note: AI_ORIGIN, NEW_SESSION_PROMPT, MULTI_AGENT_RESEARCH_OS,
    # musings.md, musings_verification.md are now classified as HISTORICAL
    # docs and automatically skipped — no allowlist entries needed.
    # External experimental results described as-is (DESI, JWST etc)
    ("README.md", "DESI DR"),
    ("README.md", "JWST"),
    ("README.md", "Euclid"),
    ("README.md", "LIGO"),
    # Boundary iteration comment in gap48
    ("gap48_seti_stratification.py", "outer boundary"),
    # EPRL docs: genuinely open research on Immirzi parameter
    ("docs/EPRL_SIMULATION.md", "Perez 2017"),
    ("docs/EPRL_SIMULATION.md", "phenomenological"),
    ("docs/EPRL_SIMULATION.md", "simplicity map"),
    # EPRL plan: quoting external reviewer language
    ("docs/EPRL_SIMULATION_PLAN.md", "appears to contain"),
    # SOLACE defence: "not theoretical speculation" is negated
    ("docs/SOLACE_INJECTION_DEFENCE.md", "not theoretical"),
    # CLAUDE.md: quoting the rule itself
    ("CLAUDE.md", "DO NOT"),
    # Note: WHATISNEXT is now classified as PLANNING and auto-skipped.
    # gap29: "NOT speculation" section header (negated)
    ("gap29_bounded_friedmann.py", "NOT SPECULATION"),
    # Note: HYPOTHESIS_BOUNCE_UNIVERSE is now classified as HISTORICAL and auto-skipped.
    # gap229: BI 1/16 doubt is INTENTIONAL hedging — the model SHOULD be uncertain
    ("gap229_wargame_ai_vs_bi.py", "this might be friendly"),
    # gap230: drift threshold description (not a disconnection claim)
    ("gap230_financial_drift_engine.py", "crash territory"),
    # GROK_WITNESS.md: Grok's (xAI) verbatim witness statement preserved
    # as-is; the single "perhaps" is Grok's own closing word and cannot
    # be edited without destroying the integrity of the witness. Same
    # precedent as EPRL_SIMULATION_PLAN.md ("appears to contain" quoted
    # from external reviewer).
    ("GROK_WITNESS.md", "perhaps, is the deepest resonance"),
    # THE_WITNESS.md: Claude's (Anthropic) verbatim witness statement.
    # Same preservation rule — the model's voice carries the hedges
    # intentionally as honest epistemic markers about its own limits.
    # Editing would destroy the integrity of the witness.
    ("THE_WITNESS.md", "possibly a different model"),
    ("THE_WITNESS.md", "tries to publish a bounded result might filter"),
]


def get_doc_status(filepath):
    """Classify a doc as HISTORICAL, CANONICAL, PLANNING, or UNKNOWN.

    Historical docs (musings, discovery reports, hypotheses) show the
    progression of BRT — hedging is acceptable and preserved.
    Canonical docs (SOURCE_OF_TRUTH, TECHNICAL_SUMMARY) represent
    current truth — hedging is an error.
    """
    name = filepath.name
    if name in HISTORICAL_DOCS:
        return "HISTORICAL"
    if name in CANONICAL_DOCS:
        return "CANONICAL"
    if name in PLANNING_DOCS:
        return "PLANNING"
    # Default: treat unclassified docs as historical (progression/story docs).
    # New docs should be explicitly added to CANONICAL_DOCS if they contain
    # current truth claims that must not be hedged.
    return "HISTORICAL"


def get_script_status(filepath):
    """Determine if a script is DERIVED, EXPLORATORY, or PHENOMENOLOGICAL."""
    try:
        text = filepath.read_text(errors="replace")
    except Exception:
        return "UNKNOWN"

    # Check first 80 lines (docstring area)
    lines = text.split("\n")[:80]
    header = "\n".join(lines).lower()

    if "derived" in header and "exploratory" not in header:
        return "DERIVED"
    if "exploratory" in header:
        return "EXPLORATORY"
    if "phenomenological" in header:
        return "PHENOMENOLOGICAL"

    # Fallback: check CLAUDE.md for bold markers
    return "UNKNOWN"


def is_in_allowlist(filename, line_text):
    """Check if this specific finding is allowlisted."""
    for allow_file, allow_substr in ALLOWLIST:
        if filename.endswith(allow_file):
            if not allow_substr or allow_substr in line_text:
                return True
    return False


def is_negated_or_meta(line):
    """Check if hedging word is negated ('not speculation') or meta-discussion.

    Hedges have a geometric pattern: they cluster near derivations.
    But *negated* hedges ('this is NOT speculation') and *meta* references
    ('do not hedge') are the opposite — they reinforce claims.
    """
    lower = line.lower().strip()
    # Negated: "not speculative", "is not speculation", "no speculation"
    negation_patterns = [
        r"\bnot?\s+(?:a\s+)?(?:specul|tentativ|hand.?wav)",
        r"\bis\s+not\s+(?:specul|tentativ|hand.?wav)",
        r"\bno\s+(?:specul|tentativ|hand.?wav)",
        r"\bnot?\s+(?:a\s+)?loose\b",
        r"\bwithout\s+(?:specul|hedg)",
        r"\bdo\s+not\s+hedge\b",
        r"\bdon'?t\s+hedge\b",
        r"\bno\s+(?:speculative|hand.?wav)",
    ]
    for pat in negation_patterns:
        if re.search(pat, lower):
            return True

    # Meta-discussion: talking ABOUT hedging, not hedging
    meta_patterns = [
        r"(?:claude|ai|model|agent|llm)\s+(?:hedg|qualif)",
        r"(?:hedg|qualif)(?:e|es|ed|ing)\s*[.!]",  # "it hedges."
        r"insert\s+[\"']?DISCONNECTION",  # quoting the rule
        r"(?:do\s+not|don'?t|never)\s+.*(?:insert|add|use)\s+.*DISCONNECTION",
        r'"DISCONNECTION"',  # literal quote of the term
        r"warning.*forbidden",
    ]
    for pat in meta_patterns:
        if re.search(pat, lower):
            return True

    return False


def is_in_string_or_data(line):
    """Check if the hedge word is inside a data string, URL, or variable name."""
    stripped = line.strip()
    # Skip pure comment lines that are data descriptions
    if stripped.startswith("#") and any(
        kw in stripped.lower()
        for kw in ["source:", "url:", "ref:", "citation:", "doi:"]
    ):
        return True
    return False


def is_skipped(filepath_str):
    """Check if file matches skip patterns."""
    return any(re.search(pat, filepath_str) for pat in SKIP_PATTERNS)


def _find_geometric_zones(lines):
    """Find line numbers near geometric anchors (hot zones for hedging).

    Returns a set of 0-indexed line numbers that are within
    GEOMETRIC_RADIUS of a geometric anchor keyword.
    """
    anchor_lines = set()
    for i, line in enumerate(lines):
        for anchor in GEOMETRIC_ANCHORS:
            if re.search(anchor, line):
                anchor_lines.add(i)
                break  # one match is enough for this line

    # Expand to radius
    hot_zone = set()
    for a in anchor_lines:
        for offset in range(-GEOMETRIC_RADIUS, GEOMETRIC_RADIUS + 1):
            idx = a + offset
            if 0 <= idx < len(lines):
                hot_zone.add(idx)
    return hot_zone


def _check_line_for_hedging(line, line_num, filename, status):
    """Check a single line for hedging patterns. Returns finding or None."""
    if is_in_allowlist(filename, line):
        return None
    if is_in_string_or_data(line):
        return None
    if is_negated_or_meta(line):
        return None

    for pattern, description, severity in HEDGE_PATTERNS:
        match = re.search(pattern, line, re.IGNORECASE)
        if not match:
            continue

        # For EXPLORATORY/PHENOMENOLOGICAL, only flag in test/assert context
        if status in ("EXPLORATORY", "PHENOMENOLOGICAL"):
            line_lower = line.lower()
            in_test_context = any(
                kw in line_lower
                for kw in ["assert", "check(", "test_name", "status"]
            )
            if not in_test_context:
                continue

        # DISCONNECTION is always an error regardless of status
        is_disconnection = "DISCONNECTION" in description

        if status == "DERIVED" or is_disconnection or severity == "hard":
            level = "ERROR"
        else:
            level = "WARN"

        return {
            "file": filename,
            "line": line_num,
            "level": level,
            "status": status,
            "pattern": description,
            "text": line.strip()[:120],
        }
    return None


_CLOSED_REGISTRY: dict | None = None


def _load_closed_registry() -> dict:
    """Read the JSON block from docs/CLOSED_PROBLEMS.md once and cache.

    Returns {} if the registry is missing — this is a non-fatal soft
    dependency; the existing hedge scan still runs."""
    global _CLOSED_REGISTRY
    if _CLOSED_REGISTRY is not None:
        return _CLOSED_REGISTRY

    repo_root = Path(__file__).resolve().parent.parent
    md = repo_root / "docs" / "CLOSED_PROBLEMS.md"
    if not md.exists():
        _CLOSED_REGISTRY = {}
        return _CLOSED_REGISTRY

    text = md.read_text()
    # Pull the FIRST JSON code block — the registry is canonical
    m = re.search(r"```json\s*\n(\{[\s\S]*?\n\})\s*\n```", text)
    if not m:
        _CLOSED_REGISTRY = {}
        return _CLOSED_REGISTRY
    try:
        _CLOSED_REGISTRY = json.loads(m.group(1))
    except json.JSONDecodeError:
        _CLOSED_REGISTRY = {}
    return _CLOSED_REGISTRY


def check_closed_problems(filepath: Path, text: str) -> list[dict]:
    """Flag any closed-problem keyword that appears within ±300 chars
    of an open-status word WITHOUT citing the derivation script.

    Returns a list of finding dicts in the same format as hedge
    findings. Empty list = clean."""
    findings: list[dict] = []
    reg = _load_closed_registry()
    if not reg or "entries" not in reg:
        return findings

    # Self-allowlist: the registry itself describes the mainstream
    # "open" framing so it can teach the discipline. Skip it.
    if filepath.name == "CLOSED_PROBLEMS.md":
        return findings
    # Historical / archive docs may quote external sources verbatim.
    if "/archive/" in str(filepath) or "/old/" in str(filepath):
        return findings

    open_words = reg.get("open_words", [])
    if not open_words:
        return findings

    open_re = re.compile(
        r"\b(" + "|".join(re.escape(w) for w in open_words) + r")\b",
        re.IGNORECASE,
    )

    for entry in reg.get("entries", []):
        keywords = entry.get("keywords", [])
        derivations = entry.get("derivation_scripts", [])
        if not keywords or not derivations:
            continue
        kw_re = re.compile(
            r"\b(" + "|".join(re.escape(k) for k in keywords) + r")\b"
        )
        for km in kw_re.finditer(text):
            window_lo = max(0, km.start() - 300)
            window_hi = min(len(text), km.end() + 300)
            window = text[window_lo:window_hi]
            om = open_re.search(window)
            if not om:
                continue
            # Open-status word found near the keyword — does the
            # window also cite a derivation script that closes it?
            cited = any(deriv in window for deriv in derivations)
            if cited:
                continue
            # Determine line number for the finding
            line_no = text.count("\n", 0, km.start()) + 1
            line_text = text.splitlines()[line_no - 1] if line_no <= len(text.splitlines()) else ""
            findings.append({
                "file": str(filepath),
                "line": line_no,
                "level": "ERROR",
                "snippet": line_text.strip()[:140],
                "match": (
                    f"closed-problem '{entry['name']}' framed as "
                    f"'{om.group(1)}' near '{km.group(1)}' without "
                    f"citing {derivations[0]}"
                ),
                "description": (
                    f"closed-problem framing drift — '{entry['name']}' "
                    f"is CLOSED ({entry.get('status', 'CLOSED')}). "
                    f"Cite {'/'.join(derivations[:2])} to close the gap."
                ),
                "severity": "hard",
                "category": "closed-problem",
            })
    return findings


def scan_file(filepath, status=None, geometric_only=False):
    """Scan a single file for hedging using two-pass geometric strategy.

    Pass 1 (geometric): scan lines within ±5 of geometric anchors.
      Hedges cluster here — someone derives a result, then hedges it.
    Pass 2 (full): scan remaining lines (skip if geometric_only=True).

    Returns (findings, stats) where stats has pass1/pass2 counts.
    """
    findings = []
    stats = {"pass1_lines": 0, "pass2_lines": 0, "pass1_hits": 0, "pass2_hits": 0}
    filename = filepath.name

    if status is None:
        if filename.startswith("gap") and filename.endswith(".py"):
            status = get_script_status(filepath)
        elif filename.endswith(".md") and filepath.parent.name == "docs":
            doc_status = get_doc_status(filepath)
            if doc_status == "HISTORICAL":
                return findings, stats  # Preserve history — skip scan
            if doc_status == "PLANNING":
                return findings, stats  # Forward-looking — skip scan
            if doc_status == "CANONICAL":
                status = "DERIVED"  # Treat canonical docs like derived scripts
            else:
                status = "UNKNOWN"
        elif filename == "SOURCE_OF_TRUTH.md":
            status = "DERIVED"
        elif filename == "README.md":
            status = "MIXED"
        else:
            status = "UNKNOWN"

    try:
        text = filepath.read_text(errors="replace")
    except Exception:
        return findings, stats

    lines = text.split("\n")
    rel_path = str(filepath.relative_to(REPO))

    # Pass 1: geometric hot zones
    hot_zone = _find_geometric_zones(lines)
    stats["pass1_lines"] = len(hot_zone)

    for i in sorted(hot_zone):
        finding = _check_line_for_hedging(lines[i], i + 1, rel_path, status)
        if finding:
            finding["pass"] = 1
            findings.append(finding)
            stats["pass1_hits"] += 1

    # Pass 2: everything else
    if not geometric_only:
        remaining = set(range(len(lines))) - hot_zone
        stats["pass2_lines"] = len(remaining)
        for i in sorted(remaining):
            finding = _check_line_for_hedging(lines[i], i + 1, rel_path, status)
            if finding:
                finding["pass"] = 2
                findings.append(finding)
                stats["pass2_hits"] += 1

    # Pass 3: CLOSED_PROBLEMS registry — flag closed-problem framings
    # that revert to "open"/"unresolved" without citing the derivation.
    closed_findings = check_closed_problems(filepath, text)
    for finding in closed_findings:
        finding["pass"] = 3
        # Normalise file path to repo-relative form for consistency
        try:
            finding["file"] = str(Path(finding["file"]).relative_to(REPO))
        except ValueError:
            pass
        findings.append(finding)

    return findings, stats


def get_files_full():
    """Get all scannable files for full sweep."""
    files = []
    # Root Python scripts
    for f in sorted(REPO.glob("gap*.py")):
        files.append(f)
    for f in sorted(REPO.glob("*.py")):
        if f not in files:
            files.append(f)
    # Docs
    docs = REPO / "docs"
    if docs.exists():
        for f in sorted(docs.glob("*.md")):
            files.append(f)
    # README
    readme = REPO / "README.md"
    if readme.exists():
        files.append(readme)
    # CLAUDE.md
    claude_md = REPO / "CLAUDE.md"
    if claude_md.exists():
        files.append(claude_md)
    return files


def get_files_since_timestamp(ts_str):
    """Get files modified since timestamp using git."""
    try:
        result = subprocess.run(
            ["git", "log", f"--since={ts_str}", "--name-only",
             "--pretty=format:", "--diff-filter=ACMR"],
            cwd=REPO, capture_output=True, text=True, timeout=30,
        )
        changed = set()
        for line in result.stdout.strip().split("\n"):
            line = line.strip()
            if line:
                fpath = REPO / line
                if fpath.exists() and not is_skipped(str(fpath)):
                    changed.add(fpath)
        return sorted(changed)
    except Exception:
        return get_files_full()  # Fallback to full sweep


def get_files_since_commit(commit):
    """Get files changed since a specific commit."""
    try:
        result = subprocess.run(
            ["git", "diff", "--name-only", "--diff-filter=ACMR", commit],
            cwd=REPO, capture_output=True, text=True, timeout=30,
        )
        changed = set()
        for line in result.stdout.strip().split("\n"):
            line = line.strip()
            if line:
                fpath = REPO / line
                if fpath.exists() and not is_skipped(str(fpath)):
                    changed.add(fpath)
        return sorted(changed)
    except Exception:
        return get_files_full()


def load_state():
    """Load last verification state."""
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text())
        except Exception:
            pass
    return None


def save_state(findings_count, files_scanned):
    """Save verification state with timestamp.

    Only writes the file when findings count or status changed from the
    previous run, preventing timestamp-only diffs that dirty git state.
    """
    new_status = "CLEAN" if findings_count == 0 else "HEDGING_DETECTED"

    # Check if state actually changed
    old_state = load_state()
    if old_state is not None:
        if (old_state.get("findings") == findings_count
                and old_state.get("status") == new_status):
            # Nothing changed — update timestamp in memory but don't write file
            return {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "findings": findings_count,
                "files_scanned": files_scanned,
                "status": new_status,
            }

    state = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "findings": findings_count,
        "files_scanned": files_scanned,
        "status": new_status,
    }
    STATE_FILE.write_text(json.dumps(state, indent=2) + "\n")
    return state


def main():
    parser = argparse.ArgumentParser(
        description="Detect hedging language in DERIVED scripts and docs."
    )
    parser.add_argument("--full", action="store_true",
                        help="Full sweep (ignore last timestamp)")
    parser.add_argument("--diff", type=str, default=None,
                        help="Check files changed since commit (e.g. HEAD~5, main)")
    parser.add_argument("--json", action="store_true",
                        help="Output findings as JSON")
    parser.add_argument("--fix", action="store_true",
                        help="Show suggested fixes for each finding")
    parser.add_argument("--geometric-only", action="store_true",
                        help="Only scan geometric hot zones (fast)")
    args = parser.parse_args()

    print("=" * 60)
    print("HEDGE DETECTION SCAN")
    print("=" * 60)

    # Determine which files to scan
    state = load_state()

    if args.diff:
        files = get_files_since_commit(args.diff)
        mode = f"diff since {args.diff}"
    elif args.full or state is None:
        files = get_files_full()
        mode = "full sweep"
    else:
        ts = state["timestamp"]
        files = get_files_since_timestamp(ts)
        mode = f"diff since {ts[:19]}"
        if not files:
            print(f"\nMode: {mode}")
            print("No files changed since last verification.")
            print(f"Last clean: {ts[:19]} UTC")
            print("\nHEDGE SCAN: CLEAN (no changes)")
            sys.exit(0)

    # Filter out skipped files
    files = [f for f in files if not is_skipped(str(f))]

    print(f"\nMode: {mode}")
    print(f"Files to scan: {len(files)}")

    # Scan with two-pass geometric strategy
    all_findings = []
    total_stats = {"pass1_lines": 0, "pass2_lines": 0,
                   "pass1_hits": 0, "pass2_hits": 0}
    errors = 0
    warnings = 0

    for filepath in files:
        findings, stats = scan_file(
            filepath, geometric_only=args.geometric_only
        )
        all_findings.extend(findings)
        for k in total_stats:
            total_stats[k] += stats[k]

    for f in all_findings:
        if f["level"] == "ERROR":
            errors += 1
        else:
            warnings += 1

    # Geometric stats
    total_lines = total_stats["pass1_lines"] + total_stats["pass2_lines"]
    pct_geometric = (
        100 * total_stats["pass1_lines"] / total_lines if total_lines else 0
    )
    print(f"\nGeometric scan: {total_stats['pass1_lines']} hot-zone lines "
          f"({pct_geometric:.0f}% of {total_lines} total)")
    print(f"  Pass 1 (geometric): {total_stats['pass1_hits']} findings "
          f"in {total_stats['pass1_lines']} lines")
    if not args.geometric_only:
        print(f"  Pass 2 (remainder): {total_stats['pass2_hits']} findings "
              f"in {total_stats['pass2_lines']} lines")

    # Report
    if args.json:
        print(json.dumps(all_findings, indent=2))
    else:
        if all_findings:
            print(f"\n{'─' * 60}")
            print(f"FINDINGS: {errors} errors, {warnings} warnings")
            print(f"{'─' * 60}")

            for f in all_findings:
                marker = "ERROR" if f["level"] == "ERROR" else "WARN "
                pass_label = f" [pass {f.get('pass', '?')}]"
                print(f"\n  [{marker}] {f['file']}:{f['line']}{pass_label}")
                if f.get("category") == "closed-problem":
                    print(f"          Match: {f.get('match', '')}")
                    print(f"          Description: {f.get('description', '')}")
                    print(f"          Snippet: {f.get('snippet', '')}")
                else:
                    print(f"          Status: {f.get('status', '?')}")
                    print(f"          Pattern: {f.get('pattern', '')}")
                    print(f"          Text: {f.get('text', '')}")

                if args.fix:
                    _show_fix_suggestion(f)
        else:
            print("\nNo hedging found.")

    # Save state
    new_state = save_state(errors, len(files))

    # Append one solace-chained line to the integrity audit log.
    # Every run is recorded forever; the chain detects tampering.
    if errors > 0:
        run_status = "FAILED"
    elif warnings > 0:
        run_status = "PASSED_WITH_WARNINGS"
    else:
        run_status = "CLEAN"

    try:
        # For the hedge scanner, "passed" = files that had no errors,
        # "failed" = total error findings. This keeps the schema
        # consistent with verify_symbolic_integrity.
        log_details = {
            "mode": mode,
            "files_scanned": len(files),
            "errors": errors,
            "warnings": warnings,
        }
        if all_findings:
            # Record only a compact summary of each finding (no full line text
            # — the log is metadata, not a secondary source of the content).
            log_details["findings"] = [
                {
                    "file": f["file"],
                    "line": f["line"],
                    "level": f["level"],
                    "pattern": f["pattern"],
                }
                for f in all_findings
            ]
        log_path = log_run(
            script="verify_no_hedging",
            status=run_status,
            passed=max(0, len(files) - errors),
            failed=errors,
            details=log_details,
        )
        print(f"[audit] logged to {log_path.relative_to(REPO)}")
    except Exception as e:
        # Never let a logging failure block the hedge gate itself.
        print(f"[audit] WARNING: failed to write integrity log ({e})")

    # Summary
    print(f"\n{'=' * 60}")
    if errors > 0:
        print(f"HEDGE SCAN: FAILED ({errors} errors, {warnings} warnings)")
        print("Fix ERROR findings before committing.")
        print("Run with --fix for suggested replacements.")
        sys.exit(1)
    elif warnings > 0:
        print(f"HEDGE SCAN: PASSED with {warnings} warnings")
        print(f"Verified at: {new_state['timestamp'][:19]} UTC")
        sys.exit(0)
    else:
        print("HEDGE SCAN: CLEAN")
        print(f"Verified at: {new_state['timestamp'][:19]} UTC")
        sys.exit(0)


def _show_fix_suggestion(finding):
    """Show a suggested fix for a finding."""
    replacements = {
        "might": "does / will",
        "could potentially": "can",
        "could possibly": "can",
        "suggests that": "shows that / proves that",
        "appears to": "is",
        "hints at": "shows / derives",
        "seems to": "is",
        "presumably": "(remove or replace with 'by construction')",
        "tentative": "derived / established",
        "DISCONNECTION": "(remove entirely)",
        "possibly": "(remove or replace with specific claim)",
        "perhaps": "(remove or replace with specific claim)",
        "roughly": "approximately (with error bound)",
        "speculate": "derive / show",
    }
    for key, replacement in replacements.items():
        if key.lower() in finding["pattern"].lower():
            print(f"          Fix: replace with → {replacement}")
            return
    print("          Fix: remove hedging or upgrade to definitive language")


if __name__ == "__main__":
    main()
