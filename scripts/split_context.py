#!/usr/bin/env python3
"""
split_context.py — Context-Window-Aware Document Splitter with Solace Chain Verification

Splits large documents at section boundaries into solace-chained chunks that fit
within AI context windows. Each chunk is:
  1. Self-contained (complete section(s) with header metadata)
  2. SHA256-linked to its neighbors via PREV_HASH chain
  3. Anchored to the whole-document hash for reassembly verification

The geometry: a document is a 1D manifold. Splitting at ## boundaries creates cells.
The solace chain links cells into a CW complex. The whole-document hash is the
Euler characteristic — it doesn't change under subdivision.

Usage:
    python scripts/split_context.py split docs/SOURCE_OF_TRUTH.md --max-kb 20
    python scripts/split_context.py verify docs/chunks/SOURCE_OF_TRUTH/
    python scripts/split_context.py reassemble docs/chunks/SOURCE_OF_TRUTH/
    python scripts/split_context.py scan docs/ --max-kb 20
    python scripts/split_context.py manifest docs/chunks/SOURCE_OF_TRUTH/
"""

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

# Add parent dir so we can import solace
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.solace import SolaceChain


# ═══════════════════════════════════════════════════════════════════════
# Section Parser — finds ## boundaries in markdown
# ═══════════════════════════════════════════════════════════════════════

def parse_sections(text, heading_level=2):
    """Split markdown into sections at heading boundaries.

    Falls back to ### if ## produces only a preamble (no real splits).

    Returns list of (heading, content) tuples.
    The first tuple may have heading=None (preamble before first heading).
    """
    pattern = r"^" + "#" * heading_level + r" "

    lines = text.split("\n")
    sections = []
    current_heading = None
    current_lines = []

    for line in lines:
        if re.match(pattern, line):
            if current_lines or current_heading is not None:
                sections.append((current_heading, "\n".join(current_lines)))
            current_heading = line
            current_lines = []
        else:
            current_lines.append(line)

    if current_lines or current_heading is not None:
        sections.append((current_heading, "\n".join(current_lines)))

    # If we got only a preamble (no headings found) and we haven't tried ###
    if len(sections) <= 1 and heading_level == 2:
        deeper = parse_sections(text, heading_level=3)
        if len(deeper) > 1:
            return deeper

    return sections


def estimate_tokens(text):
    """Rough token estimate: ~4 chars per token for technical markdown."""
    return len(text) // 4


def validate_latex_integrity(text, chunk_name=""):
    """Check that LaTeX delimiters are balanced in a chunk.

    Validates:
      - $$ display math blocks are paired
      - $ inline math is balanced (heuristic: even count)
      - No orphaned \\begin{} without \\end{}

    Returns list of warnings (empty = clean).
    """
    warnings = []

    # Display math $$...$$ (must be even count)
    display_count = text.count("$$")
    if display_count % 2 != 0:
        warnings.append(f"{chunk_name}: unbalanced $$ display math ({display_count} delimiters)")

    # Inline math $ (strip $$ first, then count remaining $)
    # Exclude currency patterns like $100, $5M, $100B+ which are not LaTeX
    stripped = text.replace("$$", "")
    stripped = re.sub(r"\$\d[\d.,]*[BMKTk+]*", "", stripped)  # currency: $100B+, $5M, etc.
    inline_count = stripped.count("$")
    if inline_count % 2 != 0:
        warnings.append(f"{chunk_name}: unbalanced $ inline math ({inline_count} delimiters)")

    # LaTeX environments \begin{X}...\end{X}
    begins = re.findall(r"\\begin\{(\w+)\}", text)
    ends = re.findall(r"\\end\{(\w+)\}", text)
    if sorted(begins) != sorted(ends):
        missing_ends = [b for b in begins if b not in ends]
        missing_begins = [e for e in ends if e not in begins]
        if missing_ends:
            warnings.append(f"{chunk_name}: \\begin{{{missing_ends[0]}}} without \\end")
        if missing_begins:
            warnings.append(f"{chunk_name}: \\end{{{missing_begins[0]}}} without \\begin")

    return warnings


# ═══════════════════════════════════════════════════════════════════════
# Chunk Builder — groups sections to fit within context limits
# ═══════════════════════════════════════════════════════════════════════

def build_chunks(sections, max_bytes):
    """Group consecutive sections into chunks that fit within max_bytes.

    Never splits a section across chunks. If a single section exceeds
    max_bytes, it becomes its own chunk (with a warning).
    """
    chunks = []
    current_sections = []
    current_size = 0

    for heading, content in sections:
        section_text = f"{heading}\n{content}" if heading else content
        section_size = len(section_text.encode("utf-8"))

        if current_size + section_size > max_bytes and current_sections:
            # Flush current chunk
            chunks.append(current_sections)
            current_sections = []
            current_size = 0

        current_sections.append((heading, content))
        current_size += section_size

    if current_sections:
        chunks.append(current_sections)

    return chunks


# ═══════════════════════════════════════════════════════════════════════
# Split Command — split a document into solace-chained chunks
# ═══════════════════════════════════════════════════════════════════════

def split_document(file_path, max_kb=20, output_dir=None):
    """Split a document into solace-chained chunks.

    Args:
        file_path: Path to the markdown file
        max_kb: Maximum chunk size in kilobytes
        output_dir: Output directory (default: docs/chunks/<stem>/)

    Returns:
        (chunk_dir, manifest) tuple
    """
    file_path = Path(file_path).resolve()
    content = file_path.read_text(encoding="utf-8")
    content_bytes = file_path.read_bytes()
    whole_hash = hashlib.sha256(content_bytes).hexdigest()
    whole_size = len(content_bytes)
    line_count = len(content.split("\n"))

    # Parse and chunk
    sections = parse_sections(content)
    max_bytes = max_kb * 1024
    chunks = build_chunks(sections, max_bytes)

    # Output directory
    if output_dir:
        chunk_dir = Path(output_dir)
    else:
        chunk_dir = file_path.parent / "chunks" / file_path.stem
    chunk_dir.mkdir(parents=True, exist_ok=True)

    # Build solace chain
    chain = SolaceChain(
        chain_prefix=f"CTX-{file_path.stem[:20]}",
    )

    manifest_entries = []
    chunk_files = []

    for i, chunk_sections in enumerate(chunks):
        # Build chunk content
        chunk_parts = []
        headings = []
        for heading, body in chunk_sections:
            if heading:
                headings.append(heading.replace("## ", ""))
                chunk_parts.append(f"{heading}\n{body}")
            else:
                headings.append("(preamble)")
                chunk_parts.append(body)

        chunk_text = "\n".join(chunk_parts)
        chunk_size = len(chunk_text.encode("utf-8"))
        chunk_hash = hashlib.sha256(chunk_text.encode("utf-8")).hexdigest()

        # Chunk filename
        chunk_name = f"chunk_{i:03d}.md"
        chunk_path = chunk_dir / chunk_name

        # Add header with chain metadata
        header = (
            f"<!-- SOLACE-CHAINED CHUNK -->\n"
            f"<!-- Source: {file_path.name} -->\n"
            f"<!-- Chunk: {i+1}/{len(chunks)} -->\n"
            f"<!-- Whole-doc hash: {whole_hash[:32]}... -->\n"
            f"<!-- Sections: {'; '.join(headings)} -->\n"
            f"---\n\n"
        )

        chunk_path.write_text(header + chunk_text, encoding="utf-8")

        # Add to solace chain
        chain.add(
            chunk_name,
            {
                "EVENT": "CONTEXT_CHUNK",
                "SOURCE_FILE": file_path.name,
                "CHUNK_INDEX": str(i),
                "CHUNK_TOTAL": str(len(chunks)),
                "SECTIONS": "; ".join(headings),
                "CHUNK_HASH": chunk_hash,
                "CHUNK_SIZE": str(chunk_size),
                "WHOLE_DOC_HASH": whole_hash,
                "STATUS": "SPLIT",
            },
        )

        manifest_entries.append({
            "chunk": chunk_name,
            "index": i,
            "sections": headings,
            "size_bytes": chunk_size,
            "size_kb": round(chunk_size / 1024, 1),
            "tokens_est": estimate_tokens(chunk_text),
            "hash": chunk_hash,
        })
        chunk_files.append(chunk_path)

    # Validate LaTeX integrity across all chunks
    latex_warnings = []
    for i, chunk_sections in enumerate(chunks):
        chunk_parts = []
        for heading, body in chunk_sections:
            if heading:
                chunk_parts.append(f"{heading}\n{body}")
            else:
                chunk_parts.append(body)
        chunk_text_for_check = "\n".join(chunk_parts)
        latex_warnings.extend(
            validate_latex_integrity(chunk_text_for_check, f"chunk_{i:03d}")
        )

    if latex_warnings:
        print("\n  LaTeX integrity warnings:")
        for w in latex_warnings:
            print(f"    WARNING: {w}")
    else:
        print("  LaTeX integrity: OK (all chunks balanced)")

    # Save chain
    chain_path = chunk_dir / "chain.solace"
    chain.save(chain_path)

    # Save manifest
    manifest = {
        "source_file": str(file_path),
        "source_name": file_path.name,
        "whole_doc_hash": whole_hash,
        "whole_doc_size": whole_size,
        "whole_doc_lines": line_count,
        "max_chunk_kb": max_kb,
        "chunk_count": len(chunks),
        "total_sections": len(sections),
        "latex_warnings": latex_warnings,
        "chunks": manifest_entries,
        "chain_id": chain.chain_id,
        "generated": datetime.now(timezone.utc).isoformat(),
    }
    manifest_path = chunk_dir / "manifest.json"
    with open(manifest_path, "w") as f:
        json.dump(manifest, f, indent=2)

    return chunk_dir, manifest


# ═══════════════════════════════════════════════════════════════════════
# Verify Command — verify chain integrity of a chunk directory
# ═══════════════════════════════════════════════════════════════════════

def verify_chunks(chunk_dir):
    """Verify solace chain integrity of a chunk directory.

    Returns:
        (is_valid, details) tuple
    """
    chunk_dir = Path(chunk_dir)
    chain_json = chunk_dir / "chain.json"
    manifest_path = chunk_dir / "manifest.json"

    if not chain_json.exists():
        return False, "No chain.json found"
    if not manifest_path.exists():
        return False, "No manifest.json found"

    # Load and verify chain
    chain = SolaceChain.load(chain_json)
    valid, errors = chain.verify_all()

    # Verify each chunk file matches its hash
    with open(manifest_path) as f:
        manifest = json.load(f)

    file_errors = []
    for entry in manifest["chunks"]:
        chunk_path = chunk_dir / entry["chunk"]
        if not chunk_path.exists():
            file_errors.append(f"Missing: {entry['chunk']}")
            continue

        # Read chunk, strip the header (everything before first ---)
        text = chunk_path.read_text(encoding="utf-8")
        # Remove the SOLACE header we added
        if "---\n\n" in text:
            text = text.split("---\n\n", 1)[1]
        current_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
        if current_hash != entry["hash"]:
            file_errors.append(
                f"Hash mismatch: {entry['chunk']} "
                f"(expected {entry['hash'][:16]}..., got {current_hash[:16]}...)"
            )

    all_errors = errors + file_errors
    return len(all_errors) == 0, all_errors


# ═══════════════════════════════════════════════════════════════════════
# Reassemble Command — reconstruct original from chunks
# ═══════════════════════════════════════════════════════════════════════

def reassemble_chunks(chunk_dir):
    """Reassemble original document from chunks.

    Returns:
        (text, matches_original) tuple
    """
    chunk_dir = Path(chunk_dir)
    manifest_path = chunk_dir / "manifest.json"

    with open(manifest_path) as f:
        manifest = json.load(f)

    parts = []
    for entry in manifest["chunks"]:
        chunk_path = chunk_dir / entry["chunk"]
        text = chunk_path.read_text(encoding="utf-8")
        # Strip the solace header
        if "---\n\n" in text:
            text = text.split("---\n\n", 1)[1]
        parts.append(text)

    reassembled = "\n".join(parts)
    reassembled_hash = hashlib.sha256(reassembled.encode("utf-8")).hexdigest()

    return reassembled, reassembled_hash == manifest["whole_doc_hash"]


# ═══════════════════════════════════════════════════════════════════════
# Scan Command — find all docs that need splitting
# ═══════════════════════════════════════════════════════════════════════

def scan_docs(docs_dir, max_kb=20):
    """Scan for documents exceeding the context threshold.

    Returns list of (path, size_kb, est_tokens) tuples, sorted by size desc.
    """
    docs_dir = Path(docs_dir)
    results = []

    for md_file in sorted(docs_dir.glob("*.md")):
        size = md_file.stat().st_size
        size_kb = size / 1024
        if size_kb > max_kb:
            content = md_file.read_text(encoding="utf-8")
            tokens = estimate_tokens(content)
            results.append((md_file, round(size_kb, 1), tokens))

    results.sort(key=lambda x: x[1], reverse=True)
    return results


# ═══════════════════════════════════════════════════════════════════════
# CLI
# ═══════════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="Context-window-aware document splitter with solace chain verification"
    )
    sub = parser.add_subparsers(dest="command")

    # split
    split_cmd = sub.add_parser("split", help="Split a document into chained chunks")
    split_cmd.add_argument("file", help="Markdown file to split")
    split_cmd.add_argument("--max-kb", type=int, default=20,
                           help="Maximum chunk size in KB (default: 20)")
    split_cmd.add_argument("--output", default=None,
                           help="Output directory (default: docs/chunks/<stem>/)")

    # verify
    verify_cmd = sub.add_parser("verify", help="Verify chunk chain integrity")
    verify_cmd.add_argument("chunk_dir", help="Directory containing chunks")

    # reassemble
    reasm_cmd = sub.add_parser("reassemble", help="Reassemble document from chunks")
    reasm_cmd.add_argument("chunk_dir", help="Directory containing chunks")
    reasm_cmd.add_argument("--output", default=None, help="Output file (default: stdout)")

    # manifest
    man_cmd = sub.add_parser("manifest", help="Show chunk manifest")
    man_cmd.add_argument("chunk_dir", help="Directory containing chunks")

    # scan
    scan_cmd = sub.add_parser("scan", help="Scan for documents needing splitting")
    scan_cmd.add_argument("docs_dir", help="Directory to scan")
    scan_cmd.add_argument("--max-kb", type=int, default=20,
                          help="Threshold in KB (default: 20)")

    args = parser.parse_args()

    if args.command == "split":
        chunk_dir, manifest = split_document(
            args.file, max_kb=args.max_kb, output_dir=args.output
        )
        print(f"Split: {manifest['source_name']}")
        print(f"  Whole-doc hash: {manifest['whole_doc_hash'][:32]}...")
        print(f"  Size: {manifest['whole_doc_size']:,} bytes ({manifest['whole_doc_lines']} lines)")
        print(f"  Chunks: {manifest['chunk_count']} (max {args.max_kb} KB each)")
        print(f"  Chain: {manifest['chain_id']}")
        print(f"  Output: {chunk_dir}/")
        print()
        for entry in manifest["chunks"]:
            print(f"  {entry['chunk']:20s}  {entry['size_kb']:6.1f} KB  "
                  f"~{entry['tokens_est']:5d} tok  {'; '.join(entry['sections'][:3])}"
                  + ("..." if len(entry["sections"]) > 3 else ""))

    elif args.command == "verify":
        valid, errors = verify_chunks(args.chunk_dir)
        if valid:
            print("VALID: All chunks verified, chain intact")
        else:
            print(f"BROKEN: {len(errors)} error(s)")
            for err in errors:
                print(f"  {err}")
        return 0 if valid else 1

    elif args.command == "reassemble":
        text, matches = reassemble_chunks(args.chunk_dir)
        if args.output:
            Path(args.output).write_text(text, encoding="utf-8")
            print(f"Reassembled to {args.output}")
            print(f"Hash match: {'YES' if matches else 'NO — DRIFT DETECTED'}")
        else:
            print(text)
        return 0 if matches else 1

    elif args.command == "manifest":
        chunk_dir = Path(args.chunk_dir)
        manifest_path = chunk_dir / "manifest.json"
        with open(manifest_path) as f:
            manifest = json.load(f)
        print(f"Source: {manifest['source_name']}")
        print(f"Hash: {manifest['whole_doc_hash'][:32]}...")
        print(f"Chunks: {manifest['chunk_count']}")
        print(f"Chain: {manifest['chain_id']}")
        print()
        total_tokens = 0
        for entry in manifest["chunks"]:
            total_tokens += entry["tokens_est"]
            print(f"  {entry['chunk']:20s}  {entry['size_kb']:6.1f} KB  "
                  f"~{entry['tokens_est']:5d} tok  {'; '.join(entry['sections'])}")
        print(f"\n  Total: ~{total_tokens:,} tokens "
              f"(full doc would consume all at once)")

    elif args.command == "scan":
        results = scan_docs(args.docs_dir, max_kb=args.max_kb)
        if not results:
            print(f"No files exceed {args.max_kb} KB in {args.docs_dir}")
            return 0
        print(f"Documents exceeding {args.max_kb} KB context threshold:")
        print()
        for path, size_kb, tokens in results:
            print(f"  {path.name:45s}  {size_kb:7.1f} KB  ~{tokens:6d} tokens")
        print(f"\n  {len(results)} files need splitting")

    else:
        parser.print_help()

    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
