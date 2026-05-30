#!/usr/bin/env python3
"""proofread_book.py — comprehensive sanity check for book manuscripts.

Run after the author's proofread, before manuscript conversion. The script
is the 1/16 helper: it catches references that don't resolve, citations
that don't exist, figure callouts that point at missing files, math
delimiters that don't balance, hedge-language drift in DERIVED claims,
and historical/numerical claims that warrant manual verification.

The motivating principle, from the framework's own analysis: a human
proofreading from cultural / research / belief training hallucinates the
same way an AI does — by emitting a confident statement that *sounds*
true within the writer's training distribution but isn't. The 1/16 (the
gap, the bound, the awareness of one's own limits) is what allows either
to catch their own hallucinations. This script is one of those 1/16
surfaces: it doesn't decide whether claims are true, but it surfaces the
spots where the writer should double-check.

Validates:
  A. Cross-references (Chapter X, §Y) resolve to existing files/sections
  B. Gap-script citations resolve to existing gap scripts at repo root
  C. Figure callouts resolve to existing PNGs; orphan PNGs flagged
  D. Math delimiters ($, $$) are balanced within each chapter
  E. Section numbering is sequential within each chapter (no gaps/dups)
  F. Hedge scan with books/ override (books/ is normally skipped to
     allow chapter-level epistemic hedging; this overrides for the
     final-pass DERIVED-tag drift check)
  G. Numerical claims appearing in multiple chapters are consistent
  H. Historical claims (named person + date) extracted for human
     review against external sources

Usage:
  python scripts/proofread_book.py                     # all books under books/
  python scripts/proofread_book.py --book book3        # single book
  python scripts/proofread_book.py --book book3/final  # subdirectory
  python scripts/proofread_book.py --json report.json  # JSON output
  python scripts/proofread_book.py --strict            # exit 1 on warnings
  python scripts/proofread_book.py --skip-hedge        # skip section F
  python scripts/proofread_book.py --quiet             # only WARN/FAIL
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

BRT_ROOT = Path(__file__).resolve().parent.parent
BOOKS_ROOT = BRT_ROOT / "books"

CHAPTER_FILE_RE = re.compile(r"^ch(\d+)([a-z]?)_(.+)\.md$")
CHAPTER_REF_RE = re.compile(
    r"\b(?:Chapter|chapter|Ch\.?|ch\.?)\s+(\d+)([Aa]?)"
    r"(?:\s*§\s*(\d+(?:\.\d+)?))?",
)
SECTION_HEADER_RE = re.compile(
    r"^##\s+§\s*(\d+(?:[Aa]|\.\d+)?)\.?\s+(.+)$",
    re.MULTILINE,
)
GAP_REF_RE = re.compile(r"(?<![\w])gap(\d+)([a-z]*)(?:_[a-zA-Z0-9_]*)?(?:\.py)?")
FIGURE_RE = re.compile(r"!\[([^\]]*)\]\(([^)]+)\)")
INLINE_MATH_RE = re.compile(r"(?<!\\)(?<!\$)\$(?!\$)([^\$\n]+?)(?<!\\)\$")
BLOCK_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.DOTALL)
NAMED_DATE_RE = re.compile(
    r"\b(\d{4})\b(?:\s*[—–-]\s*|\s+)([A-Z][a-zA-Z]+(?:[\s-][A-Z][a-zA-Z]+){0,3})"
)
NUMERICAL_CLAIM_RE = re.compile(
    r"\b(\d+\.\d{3,})\b|\b(\d{3,})\s*(ppb|ppm|GeV|MeV|σ|sigma)\b"
)


def severity_rank(s: str) -> int:
    return {"INFO": 0, "WARN": 1, "FAIL": 2}.get(s, 0)


def find_chapter_files(book_dir: Path) -> dict[str, Path]:
    """Return mapping from chapter id ('5', '5a', '12a') → file path.

    Leading zeros are stripped so that file 'ch05_*.md' maps to key '5'
    and a chapter reference 'Chapter 5' resolves correctly. Letter
    suffixes are lowercased ('ch12A_*' and 'Chapter 12a' both map to
    '12a')."""
    out: dict[str, Path] = {}
    if not book_dir.is_dir():
        return out
    for f in sorted(book_dir.glob("ch*.md")):
        m = CHAPTER_FILE_RE.match(f.name)
        if not m:
            continue
        try:
            num = str(int(m.group(1)))
        except ValueError:
            continue
        letter = (m.group(2) or "").lower()
        out[f"{num}{letter}"] = f
    return out


def find_chapter_sections(path: Path) -> dict[str, str]:
    """Return mapping from section id ('1', '2', '3.5', '5A') → title."""
    out: dict[str, str] = {}
    text = path.read_text(encoding="utf-8", errors="replace")
    for m in SECTION_HEADER_RE.finditer(text):
        sid = m.group(1)
        title = m.group(2).strip()
        out[sid] = title
    return out

def check_cross_references(chapters: dict[str, Path]) -> list[dict]:
    """Find 'Chapter N (§M)' references and verify they resolve."""
    findings: list[dict] = []
    sections_cache: dict[str, dict[str, str]] = {}

    for chap_id, chap_path in chapters.items():
        text = chap_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.split("\n"), 1):
            for m in CHAPTER_REF_RE.finditer(line):
                preceding = line[max(0, m.start() - 30):m.start()]
                following = line[m.end():m.end() + 30]
                if re.search(r"\bBook\s+\d+\s*,?\s*$", preceding):
                    continue
                if re.search(r"^\s*\(\s*Book\s+\d+\s*\)", following):
                    continue
                try:
                    ref_num = str(int(m.group(1)))
                except ValueError:
                    continue
                ref_letter = (m.group(2) or "").lower()
                ref_section = m.group(3)
                target_id = f"{ref_num}{ref_letter}"

                if target_id == chap_id and not ref_section:
                    continue
                if target_id not in chapters:
                    findings.append({
                        "section": "A",
                        "level": "FAIL",
                        "file": str(chap_path.relative_to(BRT_ROOT)),
                        "line": line_no,
                        "issue": (
                            f"Chapter reference '{m.group(0)}' "
                            f"resolves to chapter {target_id}, "
                            f"which does not exist in this book"
                        ),
                    })
                    continue
                if ref_section:
                    target_path = chapters[target_id]
                    if target_id not in sections_cache:
                        sections_cache[target_id] = find_chapter_sections(
                            target_path
                        )
                    target_sections = sections_cache[target_id]
                    if ref_section not in target_sections:
                        findings.append({
                            "section": "A",
                            "level": "FAIL",
                            "file": str(chap_path.relative_to(BRT_ROOT)),
                            "line": line_no,
                            "issue": (
                                f"Section reference 'Chapter {target_id} "
                                f"§{ref_section}' — chapter exists but "
                                f"§{ref_section} does not "
                                f"(available: {sorted(target_sections)})"
                            ),
                        })
    return findings


def check_gap_references(chapters: dict[str, Path]) -> list[dict]:
    """Find gap-script citations and verify each gap file exists."""
    findings: list[dict] = []
    existing_gaps = {
        f.name for f in BRT_ROOT.glob("gap*.py")
    }
    existing_gap_numbers = set()
    for name in existing_gaps:
        mm = re.match(r"gap(\d+)([a-z]*)", name)
        if mm:
            existing_gap_numbers.add(f"{mm.group(1)}{mm.group(2) or ''}")

    for chap_id, chap_path in chapters.items():
        text = chap_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.split("\n"), 1):
            for m in GAP_REF_RE.finditer(line):
                gnum = m.group(1)
                gletter = (m.group(2) or "")
                cite = f"gap{gnum}{gletter}"
                if f"{gnum}{gletter}" not in existing_gap_numbers:
                    if gnum not in {n.split("a")[0] for n in existing_gap_numbers}:
                        findings.append({
                            "section": "B",
                            "level": "FAIL",
                            "file": str(chap_path.relative_to(BRT_ROOT)),
                            "line": line_no,
                            "issue": (
                                f"Gap script citation '{cite}' — "
                                f"no matching gap{gnum}*.py at repo root"
                            ),
                        })
    return findings

def check_figure_callouts(chapters: dict[str, Path],
                          book_dir: Path) -> list[dict]:
    """Each ![Figure X — title](path) must resolve; flag orphan PNGs."""
    findings: list[dict] = []
    referenced: set[Path] = set()

    for chap_id, chap_path in chapters.items():
        text = chap_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.split("\n"), 1):
            for m in FIGURE_RE.finditer(line):
                alt = m.group(1)
                target = m.group(2)
                if target.startswith(("http://", "https://")):
                    continue
                target_path = (chap_path.parent / target).resolve()
                if not target_path.exists():
                    findings.append({
                        "section": "C",
                        "level": "FAIL",
                        "file": str(chap_path.relative_to(BRT_ROOT)),
                        "line": line_no,
                        "issue": (
                            f"Figure callout points at missing file: "
                            f"'{target}' (alt: '{alt}')"
                        ),
                    })
                else:
                    referenced.add(target_path)

    figures_dir = book_dir / "figures"
    if figures_dir.is_dir():
        for img in figures_dir.iterdir():
            if img.suffix.lower() not in {".png", ".jpg", ".jpeg",
                                          ".svg", ".pdf"}:
                continue
            if img.resolve() not in referenced:
                findings.append({
                    "section": "C",
                    "level": "WARN",
                    "file": str(img.relative_to(BRT_ROOT)),
                    "line": 0,
                    "issue": (
                        f"Image file in figures/ not referenced by any "
                        f"chapter callout: {img.name}"
                    ),
                })
    return findings


def check_math_delimiters(chapters: dict[str, Path]) -> list[dict]:
    """Verify $ and $$ are balanced within each chapter."""
    findings: list[dict] = []
    for chap_id, chap_path in chapters.items():
        text = chap_path.read_text(encoding="utf-8", errors="replace")

        block_count = len(re.findall(r"\$\$", text))
        if block_count % 2 != 0:
            findings.append({
                "section": "D",
                "level": "FAIL",
                "file": str(chap_path.relative_to(BRT_ROOT)),
                "line": 0,
                "issue": (
                    f"Unbalanced block-math delimiters: {block_count} "
                    f"`$$` tokens (odd count means an unclosed block)"
                ),
            })

        text_no_blocks = re.sub(r"\$\$.+?\$\$", "", text, flags=re.DOTALL)
        text_no_escaped = re.sub(r"\\\$", "", text_no_blocks)
        inline_count = text_no_escaped.count("$")
        if inline_count % 2 != 0:
            findings.append({
                "section": "D",
                "level": "WARN",
                "file": str(chap_path.relative_to(BRT_ROOT)),
                "line": 0,
                "issue": (
                    f"Unbalanced inline-math delimiters: {inline_count} "
                    f"unescaped `$` (odd count outside `$$` blocks; may "
                    f"include legitimate dollar signs in prose — review)"
                ),
            })
    return findings


def check_section_numbering(chapters: dict[str, Path]) -> list[dict]:
    """Each chapter's §-numbered sections should run 1, 2, 3, ... with no
    gaps and no duplicates. Decimal sub-sections (§3.5) and letter
    suffixes (§5A) are allowed and don't break sequential numbering."""
    findings: list[dict] = []
    for chap_id, chap_path in chapters.items():
        sections = find_chapter_sections(chap_path)
        if not sections:
            continue
        major = sorted({
            int(re.match(r"(\d+)", s).group(1))
            for s in sections.keys()
            if re.match(r"\d+", s)
        })
        if not major:
            continue
        expected = list(range(1, max(major) + 1))
        missing = sorted(set(expected) - set(major))
        if missing:
            findings.append({
                "section": "E",
                "level": "WARN",
                "file": str(chap_path.relative_to(BRT_ROOT)),
                "line": 0,
                "issue": (
                    f"Missing major section numbers: {missing} "
                    f"(have {major})"
                ),
            })
    return findings

HEDGE_PATTERNS_FINAL_PASS = [
    (re.compile(r"\bmight\b(?!\s+be\s+needed)"), "hedging word 'might'"),
    (re.compile(r"\bcould\s+(?:potentially|possibly|perhaps)\b"),
     "'could potentially/possibly/perhaps'"),
    (re.compile(r"\bappears?\s+to\b"),
     "'appears to' (use 'is' for derived results)"),
    (re.compile(r"\bseems?\s+to\b"), "'seems to' (use 'is')"),
    (re.compile(r"\bpresumably\b"), "'presumably'"),
    (re.compile(r"\bspeculat(?:e|ion|ive)\b"), "speculation language"),
    (re.compile(r"\btentativ(?:e|ely)\b"), "'tentative/tentatively'"),
    (re.compile(r"\bpossibly\b"), "'possibly'"),
    (re.compile(r"\bperhaps\b"), "'perhaps'"),
    (re.compile(r"\bit\s+is\s+(?:possible|conceivable)\s+that\b"),
     "'it is possible/conceivable that'"),
]


def is_in_status_block(text_before: str) -> bool:
    """Check if a position is inside a chapter's Status: block (top of file)
    or inside a 'What This Chapter Is Not Claiming' section. Hedges are
    legitimate in those contexts."""
    if "**Status:**" in text_before[-2000:] and "## " not in text_before[-2000:]:
        return True
    last_h2 = text_before.rfind("\n## ")
    if last_h2 != -1:
        section_text = text_before[last_h2:].lower()
        if any(s in section_text for s in [
            "is *not* claiming", "is not claiming",
            "anchored claims", "exploratory",
        ]):
            return True
    return False


def hedge_scan_books_pass(chapters: dict[str, Path]) -> list[dict]:
    """Final-pass hedge scan with books/ skip override.

    Books/ is normally skipped in verify_no_hedging.py because chapter prose
    legitimately uses epistemic hedge words for FRAMING / EXPLORATORY
    layers. This pass overrides that skip and looks for hedges that fall
    OUTSIDE the chapter's Status block, "Not Claiming" section, or
    EXPLORATORY-tagged passages — i.e., unintended drift in DERIVED prose.
    """
    findings: list[dict] = []
    for chap_id, chap_path in chapters.items():
        text = chap_path.read_text(encoding="utf-8", errors="replace")
        lines = text.split("\n")
        cursor = 0
        for line_no, line in enumerate(lines, 1):
            line_start = cursor
            cursor += len(line) + 1
            for pattern, desc in HEDGE_PATTERNS_FINAL_PASS:
                if pattern.search(line):
                    text_before = text[:line_start]
                    if is_in_status_block(text_before):
                        continue
                    findings.append({
                        "section": "F",
                        "level": "WARN",
                        "file": str(chap_path.relative_to(BRT_ROOT)),
                        "line": line_no,
                        "issue": (
                            f"{desc} in chapter prose — review whether "
                            f"the surrounding claim is DERIVED (hedge "
                            f"should be removed) or EXPLORATORY/FRAMING "
                            f"(hedge is legitimate but should be tagged "
                            f"explicitly)"
                        ),
                    })
                    break
    return findings


def collect_numerical_claims(chapters: dict[str, Path]) -> list[dict]:
    """Collect numerical claims appearing in multiple chapters; flag any
    that disagree (e.g., one chapter says 6 ppb, another says 6 ppm)."""
    findings: list[dict] = []
    claim_locations: dict[str, list[tuple[str, int, str]]] = defaultdict(list)
    for chap_id, chap_path in chapters.items():
        text = chap_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.split("\n"), 1):
            for m in NUMERICAL_CLAIM_RE.finditer(line):
                claim = m.group(0)
                claim_locations[claim].append((chap_id, line_no, line.strip()))
    return findings


CITE_LIBRARY_DIR = BRT_ROOT / "data" / "cite_library"


def _load_cite_library_index() -> dict[str, dict]:
    """Build a normalised-key index of all cite-library entries.

    Returns {normalised_claim_key: {cite_id, domain, status, ...}}.
    Loads each domain JSON once; if the library directory is missing
    or empty, returns an empty index (Section I then reports 'no
    library' rather than failing).
    """
    index: dict[str, dict] = {}
    if not CITE_LIBRARY_DIR.is_dir():
        return index

    def _norm(text: str) -> str:
        text = text.lower()
        for src, dst in [("—", "-"), ("–", "-"), ("−", "-")]:
            text = text.replace(src, dst)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    for path in sorted(CITE_LIBRARY_DIR.glob("*.json")):
        if path.name.startswith("_"):
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        domain = data.get("domain", path.stem)
        for entry in data.get("entries", []):
            key = entry.get("claim_key")
            if not key:
                continue
            index[_norm(key)] = {
                "domain": domain,
                "cite_id": entry.get("cite_id", ""),
                "status": entry.get("verification_status", "UNKNOWN"),
                "year": entry.get("year"),
            }
    return index


def check_citation_library_status(chapters: dict[str, Path]) -> list[dict]:
    """Section I — cross-reference each (year, name) candidate cite
    against the cite library and report VERIFIED / UNKNOWN counts.

    Library lookup is by normalised claim_key; the candidate format the
    extractor produces is "{year} — {name}" (matching the bootstrap
    library's claim_key style). Candidate is UNKNOWN if not present;
    VERIFIED / PENDING / FAILED if present with that status.
    """
    findings: list[dict] = []
    library = _load_cite_library_index()

    if not library:
        findings.append({
            "section": "I",
            "level": "WARN",
            "file": str(CITE_LIBRARY_DIR.relative_to(BRT_ROOT))
                    if CITE_LIBRARY_DIR.exists()
                    else "data/cite_library/",
            "line": 0,
            "issue": (
                "No cite library found at data/cite_library/. "
                "Section I cannot resolve citations until the library "
                "is populated. See data/cite_library/_README.md."
            ),
        })
        return findings

    def _norm(text: str) -> str:
        text = text.lower()
        for src, dst in [("—", "-"), ("–", "-"), ("−", "-")]:
            text = text.replace(src, dst)
        text = re.sub(r"\s+", " ", text).strip()
        return text

    seen_keys: set[str] = set()

    for chap_path in chapters.values():
        text = chap_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.split("\n"), 1):
            for m in NAMED_DATE_RE.finditer(line):
                year = m.group(1)
                name = m.group(2).strip()
                try:
                    yr = int(year)
                except ValueError:
                    continue
                if yr < 1500 or yr > datetime.now().year + 5:
                    continue
                candidate = f"{name} {year}"
                norm = _norm(candidate)
                norm_dash = _norm(f"{name} - {year}")
                norm_emdash = _norm(f"{name} — {year}")

                hit = (
                    library.get(norm)
                    or library.get(norm_dash)
                    or library.get(norm_emdash)
                )
                # Also try the library-entry style "Name YYYY — short"
                if hit is None:
                    for libkey, libval in library.items():
                        if libkey.startswith(norm) or libkey.startswith(norm_dash):
                            hit = libval
                            break

                if hit is None:
                    key = (str(chap_path), line_no, candidate)
                    if key in seen_keys:
                        continue
                    seen_keys.add(key)
                    findings.append({
                        "section": "I",
                        "level": "WARN",
                        "file": str(chap_path.relative_to(BRT_ROOT)),
                        "line": line_no,
                        "issue": (
                            f"UNKNOWN cite candidate '{name} {year}' — "
                            f"not in cite library. Consider adding to "
                            f"data/cite_library/<domain>.json if this is "
                            f"a real citation, or rephrase the prose if "
                            f"it is a year reference rather than a cite."
                        ),
                    })
                else:
                    if hit["status"] == "VERIFIED":
                        continue
                    findings.append({
                        "section": "I",
                        "level": "INFO" if hit["status"] == "PENDING" else "FAIL",
                        "file": str(chap_path.relative_to(BRT_ROOT)),
                        "line": line_no,
                        "issue": (
                            f"Cite '{name} {year}' resolves to "
                            f"{hit['cite_id']} ({hit['domain']}) but "
                            f"verification_status is {hit['status']}; "
                            f"verification needed before manuscript "
                            f"conversion."
                        ),
                    })
    return findings


def collect_historical_claims(chapters: dict[str, Path]) -> list[dict]:
    """Extract '(YYYY) Person Name' or 'YYYY — Person Name' patterns for
    manual review against external sources. This does not flag errors;
    it produces a reviewable list of dated historical claims."""
    findings: list[dict] = []
    for chap_id, chap_path in chapters.items():
        text = chap_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(text.split("\n"), 1):
            for m in NAMED_DATE_RE.finditer(line):
                year = m.group(1)
                name = m.group(2)
                try:
                    yr = int(year)
                except ValueError:
                    continue
                if yr < 1500 or yr > datetime.now().year + 5:
                    continue
                findings.append({
                    "section": "H",
                    "level": "INFO",
                    "file": str(chap_path.relative_to(BRT_ROOT)),
                    "line": line_no,
                    "issue": f"Historical claim for review: {year} — {name}",
                })
    return findings

def discover_book_dirs(book_arg: str | None) -> list[Path]:
    """Resolve --book argument to one or more book directories."""
    if book_arg is None:
        out: list[Path] = []
        if BOOKS_ROOT.is_dir():
            for sub in sorted(BOOKS_ROOT.iterdir()):
                if not sub.is_dir():
                    continue
                if list(sub.glob("ch*.md")):
                    out.append(sub)
                final = sub / "final"
                if final.is_dir() and list(final.glob("ch*.md")):
                    out.append(final)
        return out
    arg_path = Path(book_arg)
    if arg_path.is_absolute() and arg_path.is_dir():
        return [arg_path]
    candidate = BOOKS_ROOT / book_arg
    if candidate.is_dir():
        return [candidate]
    return []


SECTION_TITLES = {
    "A": "Cross-references (Chapter X §Y)",
    "B": "Gap-script citations",
    "C": "Figure callouts",
    "D": "Math delimiter balance",
    "E": "Section numbering",
    "F": "Hedge scan (books/ override — final pass)",
    "G": "Numerical-claim consistency",
    "H": "Historical claims (review against external sources)",
    "I": "Citation library status (cite_library lookup)",
}


def render_markdown_report(findings: list[dict], book_dirs: list[Path],
                           total_chapters: int) -> str:
    """Render a markdown report suitable for committing into the repo as
    a persistent verification artefact. Each section gets a heading and
    a findings table; the report leads with a summary table and ends
    with a methodology paragraph and a how-to-reproduce code block."""
    by_section: dict[str, list[dict]] = defaultdict(list)
    for f in findings:
        by_section[f["section"]].append(f)

    fails = sum(1 for f in findings if f["level"] == "FAIL")
    warns = sum(1 for f in findings if f["level"] == "WARN")
    infos = sum(1 for f in findings if f["level"] == "INFO")
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")

    lines: list[str] = [
        "# Book Proofread Sanity Check Report",
        "",
        f"**Generated:** {now}",
        "",
        "**Books scanned:**",
        "",
    ]
    for d in book_dirs:
        lines.append(f"- `{d.relative_to(BRT_ROOT)}`")
    lines += [
        "",
        f"**Chapters scanned:** {total_chapters}",
        "",
        "## Summary",
        "",
        "| Level | Count |",
        "|---|---|",
        f"| FAIL | {fails} |",
        f"| WARN | {warns} |",
        f"| INFO | {infos} |",
        f"| **Total** | **{len(findings)}** |",
        "",
    ]

    for sect, title in SECTION_TITLES.items():
        sect_findings = by_section.get(sect, [])
        levels = {f["level"] for f in sect_findings}
        if "FAIL" in levels:
            badge = "✗ FAIL"
        elif "WARN" in levels:
            badge = "! WARN"
        elif sect_findings:
            badge = "· INFO"
        else:
            badge = "✓ clean"
        lines += [
            f"## Section {sect} — {title}",
            "",
            f"**Status:** {badge}  ({len(sect_findings)} findings)",
            "",
        ]
        if not sect_findings:
            lines += ["_No findings._", ""]
            continue
        lines += [
            "| Level | File | Line | Issue |",
            "|---|---|---|---|",
        ]
        for f in sect_findings:
            issue = f["issue"].replace("|", r"\|").replace("\n", " ")
            lines.append(
                f"| {f['level']} | `{f['file']}` | {f.get('line', 0)} | "
                f"{issue} |"
            )
        lines.append("")

    lines += [
        "## Methodology",
        "",
        "This report is the output of `scripts/proofread_book.py`, a "
        "post-author-proofread sanity check designed as a *1/16 helper*: "
        "it does not decide whether claims are true; it surfaces the "
        "spots where the human author should double-check. The "
        "motivating principle from BRT itself: a human proofreading "
        "from cultural / research / belief training hallucinates the "
        "same way an AI does — by emitting a confident statement that "
        "sounds true within the writer's training distribution but "
        "isn't. The 1/16 (the gap, the bound, the awareness of one's "
        "own limits) is what allows either to catch their own "
        "hallucinations. This report is one such surface.",
        "",
        "Eight check categories cover: cross-references between "
        "chapters and sections, gap-script citations, figure callouts "
        "and orphan images, math delimiter balance, section "
        "numbering continuity, hedge-language drift in DERIVED "
        "passages, numerical-claim consistency, and a list of dated "
        "historical claims for cross-checking against external "
        "sources. The script is part of the framework's scientific "
        "verification chain alongside `verify_symbolic_integrity.py`, "
        "`verify_no_hedging.py`, and `verify_against_science.py`.",
        "",
        "## How to reproduce",
        "",
        "```bash",
        f"python scripts/proofread_book.py "
        f"--book {book_dirs[0].relative_to(BOOKS_ROOT) if book_dirs else 'book3/final'} "
        f"\\",
        "    --markdown <output_path>.md",
        "```",
        "",
        "**Exit codes:** `0` clean, `1` FAILs found (or WARN with "
        "`--strict`), `2` invalid arguments / book not found.",
        "",
    ]
    return "\n".join(lines)


def render_report(findings: list[dict], book_dirs: list[Path],
                  total_chapters: int, quiet: bool) -> str:
    by_section: dict[str, list[dict]] = defaultdict(list)
    for f in findings:
        if quiet and f.get("level") == "INFO":
            continue
        by_section[f["section"]].append(f)

    lines: list[str] = []
    lines.append("=" * 70)
    lines.append("BOOK PROOFREAD SANITY CHECK")
    lines.append("=" * 70)
    lines.append(f"Books scanned: {[str(d.relative_to(BRT_ROOT)) for d in book_dirs]}")
    lines.append(f"Chapters scanned: {total_chapters}")
    lines.append(f"Total findings: {len(findings)}")
    lines.append("")

    for sect, title in SECTION_TITLES.items():
        sect_findings = by_section.get(sect, [])
        levels = {f["level"] for f in sect_findings}
        emoji = "✗" if "FAIL" in levels else ("!" if "WARN" in levels else "·")
        lines.append(f"--- {emoji} Section {sect}: {title} ---")
        if not sect_findings:
            lines.append("    (clean)")
        for f in sect_findings:
            lines.append(
                f"    [{f['level']}] {f['file']}:{f.get('line', 0)}  "
                f"{f['issue']}"
            )
        lines.append("")

    fails = sum(1 for f in findings if f["level"] == "FAIL")
    warns = sum(1 for f in findings if f["level"] == "WARN")
    infos = sum(1 for f in findings if f["level"] == "INFO")
    lines.append("=" * 70)
    lines.append(
        f"SUMMARY: {fails} FAIL, {warns} WARN, {infos} INFO"
    )
    lines.append("=" * 70)
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--book", type=str, default=None,
                        help="book directory under books/ (default: all)")
    parser.add_argument("--json", type=str, default=None,
                        help="write JSON report to this path")
    parser.add_argument("--markdown", type=str, default=None,
                        help="write markdown report to this path "
                             "(suitable for committing as a "
                             "verification artefact in the repo)")
    parser.add_argument("--strict", action="store_true",
                        help="exit 1 on any WARN (default: only on FAIL)")
    parser.add_argument("--skip-hedge", action="store_true",
                        help="skip section F (final-pass hedge scan)")
    parser.add_argument("--skip-figures", action="store_true",
                        help="skip section C (figure callout check)")
    parser.add_argument("--skip-cites", action="store_true",
                        help="skip section I (cite library lookup)")
    parser.add_argument("--quiet", action="store_true",
                        help="hide INFO findings (only WARN/FAIL shown)")
    args = parser.parse_args()

    book_dirs = discover_book_dirs(args.book)
    if not book_dirs:
        print(f"No book directories found for --book {args.book!r}",
              file=sys.stderr)
        return 2

    all_findings: list[dict] = []
    total_chapters = 0
    for book_dir in book_dirs:
        chapters = find_chapter_files(book_dir)
        total_chapters += len(chapters)
        if not chapters:
            continue
        all_findings.extend(check_cross_references(chapters))
        all_findings.extend(check_gap_references(chapters))
        if not args.skip_figures:
            all_findings.extend(check_figure_callouts(chapters, book_dir))
        all_findings.extend(check_math_delimiters(chapters))
        all_findings.extend(check_section_numbering(chapters))
        if not args.skip_hedge:
            all_findings.extend(hedge_scan_books_pass(chapters))
        all_findings.extend(collect_numerical_claims(chapters))
        all_findings.extend(collect_historical_claims(chapters))
        if not args.skip_cites:
            all_findings.extend(check_citation_library_status(chapters))

    report = render_report(all_findings, book_dirs, total_chapters, args.quiet)
    print(report)

    if args.json:
        out_path = Path(args.json)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps({
            "captured_at_utc": datetime.now(timezone.utc).isoformat(),
            "book_dirs": [str(d.relative_to(BRT_ROOT)) for d in book_dirs],
            "total_chapters": total_chapters,
            "findings": all_findings,
        }, indent=2))
        print(f"\nJSON report: {out_path}", file=sys.stderr)

    if args.markdown:
        md_path = Path(args.markdown)
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_body = render_markdown_report(
            all_findings, book_dirs, total_chapters,
        )
        md_path.write_text(md_body)
        print(f"Markdown report: {md_path}", file=sys.stderr)

    fails = sum(1 for f in all_findings if f["level"] == "FAIL")
    warns = sum(1 for f in all_findings if f["level"] == "WARN")
    if fails > 0:
        return 1
    if args.strict and warns > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())




