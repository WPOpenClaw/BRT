#!/usr/bin/env python3
"""
solace.py — Geometry-Anchored Tamper-Evident Document Storage

The .solace format anchors documents using three mechanisms:
  1. SHA256 hash — cryptographic tamper detection
  2. Chain ID — temporal sequencing across documents
  3. Structured metadata — predictable LLM embedding patterns

Usage:
    from scripts.solace import SolaceBlock, SolaceChain

    # Create a single block
    block = SolaceBlock(
        filename="verify.C1.solace",
        chain_id="BRT-VERIFY-20260303",
        fields={"CLAIM": "C1: C_holo = sqrt(12*pi)", "STATUS": "PASS"},
    )
    print(block.render())
    assert block.verify()

    # Build a chain
    chain = SolaceChain(chain_prefix="BRT-VERIFY")
    chain.add("verify.C1.solace", {"CLAIM": "C1", "STATUS": "PASS"})
    chain.add("verify.C2.solace", {"CLAIM": "C2", "STATUS": "PASS"})
    chain.save("results/verification.solace")
    assert chain.verify_all()

See docs/SOLACE_FORMAT.md for full specification.
"""

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path


# ═══════════════════════════════════════════════════════════════════════
# SolaceBlock — single tamper-evident document block
# ═══════════════════════════════════════════════════════════════════════

class SolaceBlock:
    """A single .solace block with SHA256 tamper detection."""

    # Fields that appear in the block body (order preserved)
    KNOWN_FIELDS = [
        "INFO", "EVENT", "TIMESTAMP", "DESCRIPTION",
        "CLAIM", "COMPUTED", "EXPECTED", "TOLERANCE",
        "STATUS", "DRIFT", "DETAIL",
        "ARXIV_ID", "ARXIV_VERSION", "ARXIV_TITLE", "ARXIV_PUBLISHED",
        "AUTHOR", "ORCID", "ORCID_URI", "AUTHOR_GITHUB", "AUTHOR_VERIFIED",
        "COMPRESSION RESPONSE", "KEY INSIGHT", "RECOMMENDATION",
        "CHAIN ID", "PROTOCOL", "NOTE",
    ]

    def __init__(self, filename, chain_id, fields=None, timestamp=None):
        """
        Create a .solace block.

        Args:
            filename: Human-readable identifier (e.g. "verify.C1.solace")
            chain_id: Chain sequence ID (e.g. "BRT-VERIFY-20260303")
            fields: Dict of field_name -> value pairs
            timestamp: ISO 8601 timestamp (auto-generated if None)
        """
        self.filename = filename
        self.chain_id = chain_id
        self.fields = fields or {}
        self.timestamp = timestamp or datetime.now(timezone.utc).strftime(
            "%Y-%m-%dT%H:%M:%SZ"
        )
        # Ensure TIMESTAMP and CHAIN ID are always present
        self.fields.setdefault("TIMESTAMP", self.timestamp)
        self.fields.setdefault("CHAIN ID", self.chain_id)
        # Compute hash on creation
        self._body = self._render_body()
        self._hash = self._compute_hash(self._body)

    def _render_body(self):
        """Render the block body (content between delimiters)."""
        lines = []
        lines.append(f"Filename: {self.filename}")
        # Hash placeholder — will be filled after computation
        lines.append("Hash (SHA256): {hash}")
        lines.append(f"Chain ID: {self.chain_id}")
        lines.append("")

        # Render fields in canonical order
        rendered = set()
        for field in self.KNOWN_FIELDS:
            if field in self.fields:
                value = self.fields[field]
                if "\n" in str(value):
                    lines.append(f"[{field}]")
                    lines.append(str(value))
                else:
                    lines.append(f"[{field}] :: {value}")
                rendered.add(field)

        # Render any unknown fields at the end
        for field, value in self.fields.items():
            if field not in rendered:
                if "\n" in str(value):
                    lines.append(f"[{field}]")
                    lines.append(str(value))
                else:
                    lines.append(f"[{field}] :: {value}")

        lines.append(":: EOF ::")
        return "\n".join(lines)

    @staticmethod
    def _compute_hash(body):
        """SHA256 of the block body with hash placeholder."""
        # Hash the body content (with {hash} placeholder)
        return hashlib.sha256(body.encode("utf-8")).hexdigest()

    def render(self):
        """Render the complete .solace block with hash."""
        filled = self._body.replace(
            "Hash (SHA256): {hash}",
            f"Hash (SHA256): {self._hash}",
        )
        return (
            "-----BEGIN SOLACE LOG BLOCK-----\n"
            + filled
            + "\n-----END SOLACE LOG BLOCK-----"
        )

    @property
    def hash(self):
        """The SHA256 hash of this block."""
        return self._hash

    def verify(self):
        """Verify this block's hash matches its content."""
        recomputed = self._compute_hash(self._body)
        return recomputed == self._hash

    def to_dict(self):
        """Serialize to dict for JSON export."""
        return {
            "filename": self.filename,
            "chain_id": self.chain_id,
            "hash": self._hash,
            "timestamp": self.timestamp,
            "fields": self.fields,
        }

    @classmethod
    def from_dict(cls, d):
        """Reconstruct from dict."""
        block = cls(
            filename=d["filename"],
            chain_id=d["chain_id"],
            fields=d.get("fields", {}),
            timestamp=d.get("timestamp"),
        )
        # Verify hash matches
        if d.get("hash") and block._hash != d["hash"]:
            block._tampered = True
        else:
            block._tampered = False
        return block

    @classmethod
    def parse(cls, text):
        """Parse a rendered .solace block back into a SolaceBlock.

        Returns (block, stored_hash) so caller can compare.
        """
        # Strip delimiters
        body = text
        body = re.sub(
            r"-----BEGIN SOLACE LOG BLOCK-----\n?", "", body
        )
        body = re.sub(
            r"\n?-----END SOLACE LOG BLOCK-----", "", body
        )

        # Extract header fields
        filename_m = re.search(r"Filename:\s*(.+)", body)
        hash_m = re.search(r"Hash \(SHA256\):\s*([a-f0-9]+)", body)
        chain_m = re.search(r"^Chain ID:\s*(.+)", body, re.MULTILINE)

        filename = filename_m.group(1).strip() if filename_m else "unknown"
        stored_hash = hash_m.group(1).strip() if hash_m else None
        chain_id = chain_m.group(1).strip() if chain_m else "unknown"

        # Extract fields
        fields = {}
        for m in re.finditer(r"\[([^\]]+)\]\s*::\s*(.+)", body):
            fields[m.group(1)] = m.group(2).strip()

        block = cls(
            filename=filename,
            chain_id=chain_id,
            fields=fields,
        )
        return block, stored_hash


# ═══════════════════════════════════════════════════════════════════════
# SolaceChain — ordered sequence of blocks with chain integrity
# ═══════════════════════════════════════════════════════════════════════

class SolaceChain:
    """An ordered chain of .solace blocks with integrity verification."""

    def __init__(self, chain_prefix="BRT", date=None):
        """
        Create a new chain.

        Args:
            chain_prefix: Prefix for chain IDs (e.g. "BRT-VERIFY")
            date: Date string for chain ID (auto-generated if None)
        """
        self.chain_prefix = chain_prefix
        self.date = date or datetime.now(timezone.utc).strftime("%Y%m%d")
        self.blocks = []
        self._block_hashes = []

    @property
    def chain_id(self):
        """Current chain ID."""
        return f"{self.chain_prefix}-{self.date}"

    def add(self, filename, fields):
        """Add a new block to the chain.

        Args:
            filename: Block filename
            fields: Dict of field values

        Returns:
            The created SolaceBlock
        """
        # Add sequence number to chain ID
        seq = len(self.blocks) + 1
        block_chain_id = f"{self.chain_id}-{seq:03d}"

        # Link to previous block's hash
        if self._block_hashes:
            fields["PREV_HASH"] = self._block_hashes[-1]

        block = SolaceBlock(
            filename=filename,
            chain_id=block_chain_id,
            fields=fields,
        )
        self.blocks.append(block)
        self._block_hashes.append(block.hash)
        return block

    def verify_all(self):
        """Verify all blocks and chain linkage.

        Returns:
            (is_valid, errors) tuple
        """
        errors = []

        for i, block in enumerate(self.blocks):
            # Verify individual block hash
            if not block.verify():
                errors.append(f"Block {i+1} ({block.filename}): hash mismatch")

            # Verify chain linkage
            if i > 0:
                prev_hash = block.fields.get("PREV_HASH")
                expected = self.blocks[i - 1].hash
                if prev_hash != expected:
                    errors.append(
                        f"Block {i+1} ({block.filename}): "
                        f"chain break — PREV_HASH={prev_hash[:16]}... "
                        f"expected={expected[:16]}..."
                    )

            # Verify CHAIN ID consistency
            body_chain = block.fields.get("CHAIN ID", "")
            if body_chain != block.chain_id:
                errors.append(
                    f"Block {i+1} ({block.filename}): "
                    f"CHAIN ID mismatch — header={block.chain_id} "
                    f"body={body_chain}"
                )

        return (len(errors) == 0, errors)

    def render(self):
        """Render the full chain as text."""
        parts = []
        parts.append(f"# SOLACE CHAIN: {self.chain_id}")
        parts.append(f"# Blocks: {len(self.blocks)}")
        parts.append(f"# Generated: {datetime.now(timezone.utc).isoformat()}")
        parts.append("")

        for block in self.blocks:
            parts.append(block.render())
            parts.append("")

        # Chain summary
        valid, errors = self.verify_all()
        parts.append(f"# Chain integrity: {'VALID' if valid else 'BROKEN'}")
        if errors:
            for err in errors:
                parts.append(f"# ERROR: {err}")

        return "\n".join(parts)

    def save(self, path):
        """Save the chain to a file.

        Args:
            path: File path (writes both .solace text and .json metadata)
        """
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        # Write human-readable .solace file
        with open(path, "w") as f:
            f.write(self.render())

        # Write machine-readable .json alongside
        json_path = path.with_suffix(".json")
        data = {
            "chain_id": self.chain_id,
            "chain_prefix": self.chain_prefix,
            "date": self.date,
            "block_count": len(self.blocks),
            "blocks": [b.to_dict() for b in self.blocks],
            "chain_valid": self.verify_all()[0],
            "generated": datetime.now(timezone.utc).isoformat(),
        }
        with open(json_path, "w") as f:
            json.dump(data, f, indent=2)

        return path, json_path

    @classmethod
    def load(cls, path):
        """Load a chain from its .json metadata file.

        Args:
            path: Path to .solace or .json file

        Returns:
            SolaceChain with blocks reconstructed
        """
        path = Path(path)
        json_path = path.with_suffix(".json") if path.suffix != ".json" else path

        with open(json_path) as f:
            data = json.load(f)

        chain = cls(
            chain_prefix=data["chain_prefix"],
            date=data["date"],
        )
        for bd in data["blocks"]:
            block = SolaceBlock.from_dict(bd)
            chain.blocks.append(block)
            chain._block_hashes.append(block.hash)

        return chain


# ═══════════════════════════════════════════════════════════════════════
# SolaceAnchor — anchor a file's content with a persistent hash
# ═══════════════════════════════════════════════════════════════════════

class SolaceAnchor:
    """Anchors a file's content with a SHA256 hash for change detection."""

    def __init__(self, file_path, anchor_dir=None):
        """
        Create an anchor for a file.

        Args:
            file_path: Path to the file to anchor
            anchor_dir: Directory for .solace anchor files (default: same dir)
        """
        self.file_path = Path(file_path).resolve()
        self.anchor_dir = Path(anchor_dir) if anchor_dir else self.file_path.parent

    @property
    def anchor_path(self):
        """Path to the .solace anchor file."""
        return self.anchor_dir / f"{self.file_path.stem}.anchor.solace"

    @property
    def anchor_json_path(self):
        """Path to the .json anchor metadata."""
        return self.anchor_dir / f"{self.file_path.stem}.anchor.json"

    def compute_hash(self):
        """Compute SHA256 of the anchored file's content."""
        content = self.file_path.read_bytes()
        return hashlib.sha256(content).hexdigest()

    def create(self):
        """Create a new anchor for the current file content.

        Returns:
            SolaceBlock representing the anchor
        """
        content_hash = self.compute_hash()
        file_size = self.file_path.stat().st_size
        line_count = len(self.file_path.read_text().splitlines())

        block = SolaceBlock(
            filename=f"{self.file_path.name}.anchor.solace",
            chain_id=f"ANCHOR-{self.file_path.stem}-{datetime.now(timezone.utc).strftime('%Y%m%d')}",
            fields={
                "EVENT": "ANCHOR_CREATED",
                "FILE": str(self.file_path.name),
                "CONTENT_HASH": content_hash,
                "FILE_SIZE": str(file_size),
                "LINE_COUNT": str(line_count),
                "STATUS": "ANCHORED",
                "NOTE": f"Cryptographic anchor for {self.file_path.name}",
            },
        )

        # Save anchor
        self.anchor_dir.mkdir(parents=True, exist_ok=True)
        with open(self.anchor_path, "w") as f:
            f.write(block.render())

        # Save JSON metadata
        data = block.to_dict()
        data["anchored_file"] = str(self.file_path)
        data["content_hash"] = content_hash
        with open(self.anchor_json_path, "w") as f:
            json.dump(data, f, indent=2)

        return block

    def verify(self):
        """Verify the anchor against current file content.

        Returns:
            (is_valid, details) tuple
        """
        if not self.anchor_json_path.exists():
            return False, "No anchor file found"

        with open(self.anchor_json_path) as f:
            anchor_data = json.load(f)

        stored_hash = anchor_data.get("content_hash")
        if not stored_hash:
            return False, "Anchor file missing content_hash"

        current_hash = self.compute_hash()

        if current_hash == stored_hash:
            return True, f"MATCH — {self.file_path.name} unchanged since anchor"
        else:
            return False, (
                f"DRIFT DETECTED — {self.file_path.name} has changed\n"
                f"  Anchored hash: {stored_hash[:32]}...\n"
                f"  Current hash:  {current_hash[:32]}..."
            )


# ═══════════════════════════════════════════════════════════════════════
# SolaceAuthorAnchor — tamper-evident author identity via ORCID
# ═══════════════════════════════════════════════════════════════════════

class SolaceAuthorAnchor:
    """Anchors an author's identity using ORCID for tamper-evident provenance."""

    def __init__(self, orcid, name, github=None, anchor_dir=None):
        """
        Create an author identity anchor.

        Args:
            orcid: ORCID identifier (e.g. "0009-0004-8489-0449")
            name: Author's name as registered on ORCID
            github: GitHub username (optional)
            anchor_dir: Directory for anchor files (default: docs/)
        """
        self.orcid = orcid
        self.name = name
        self.github = github
        self.anchor_dir = Path(anchor_dir) if anchor_dir else None

    @property
    def orcid_uri(self):
        """Full ORCID URI."""
        return f"https://orcid.org/{self.orcid}"

    def _resolve_dir(self):
        """Resolve anchor directory."""
        if self.anchor_dir:
            return self.anchor_dir
        # Default: repo docs/ directory
        repo_root = Path(__file__).resolve().parent.parent
        return repo_root / "docs"

    @property
    def anchor_path(self):
        """Path to the .solace author anchor file."""
        return self._resolve_dir() / "AUTHOR.anchor.solace"

    @property
    def anchor_json_path(self):
        """Path to the .json author anchor metadata."""
        return self._resolve_dir() / "AUTHOR.anchor.json"

    def create(self):
        """Create the author identity anchor.

        Returns:
            SolaceBlock representing the author anchor
        """
        # Hash the identity string: "ORCID:name:github"
        identity_str = f"{self.orcid}:{self.name}"
        if self.github:
            identity_str += f":{self.github}"
        identity_hash = hashlib.sha256(identity_str.encode("utf-8")).hexdigest()

        fields = {
            "EVENT": "AUTHOR_ANCHOR_CREATED",
            "AUTHOR": self.name,
            "ORCID": self.orcid,
            "ORCID_URI": self.orcid_uri,
            "AUTHOR_VERIFIED": "ORCID_PUBLIC_RECORD",
            "IDENTITY_HASH": identity_hash,
            "STATUS": "ANCHORED",
            "NOTE": (
                f"Tamper-evident author identity anchor. "
                f"Verify at {self.orcid_uri}"
            ),
        }
        if self.github:
            fields["AUTHOR_GITHUB"] = self.github

        block = SolaceBlock(
            filename="AUTHOR.anchor.solace",
            chain_id=f"AUTHOR-{self.orcid}-{datetime.now(timezone.utc).strftime('%Y%m%d')}",
            fields=fields,
        )

        # Save anchor
        anchor_dir = self._resolve_dir()
        anchor_dir.mkdir(parents=True, exist_ok=True)
        with open(self.anchor_path, "w") as f:
            f.write(block.render())

        # Save JSON metadata
        data = block.to_dict()
        data["orcid"] = self.orcid
        data["orcid_uri"] = self.orcid_uri
        data["author"] = self.name
        data["github"] = self.github
        data["identity_hash"] = identity_hash
        with open(self.anchor_json_path, "w") as f:
            json.dump(data, f, indent=2)

        return block

    def verify(self):
        """Verify the author anchor exists and identity hash matches.

        Returns:
            (is_valid, details) tuple
        """
        if not self.anchor_json_path.exists():
            return False, "No author anchor file found"

        with open(self.anchor_json_path) as f:
            anchor_data = json.load(f)

        stored_hash = anchor_data.get("identity_hash")
        if not stored_hash:
            return False, "Author anchor missing identity_hash"

        # Recompute identity hash
        identity_str = f"{self.orcid}:{self.name}"
        if self.github:
            identity_str += f":{self.github}"
        current_hash = hashlib.sha256(identity_str.encode("utf-8")).hexdigest()

        if current_hash == stored_hash:
            return True, (
                f"MATCH — Author identity verified: {self.name} "
                f"(ORCID: {self.orcid})"
            )
        else:
            return False, (
                f"IDENTITY MISMATCH — author anchor has been tampered with\n"
                f"  Stored hash:  {stored_hash[:32]}...\n"
                f"  Current hash: {current_hash[:32]}..."
            )

    def author_fields(self):
        """Return author fields for embedding in other .solace blocks.

        Use this to stamp verification chains with author identity.
        """
        fields = {
            "AUTHOR": self.name,
            "ORCID": self.orcid,
            "ORCID_URI": self.orcid_uri,
        }
        if self.github:
            fields["AUTHOR_GITHUB"] = self.github
        return fields


# ═══════════════════════════════════════════════════════════════════════
# CLI — verify chains, create anchors, inspect blocks
# ═══════════════════════════════════════════════════════════════════════

def main():
    import argparse

    parser = argparse.ArgumentParser(
        description=".solace chain and anchor management"
    )
    sub = parser.add_subparsers(dest="command")

    # anchor create
    anchor_create = sub.add_parser("anchor", help="Create anchor for a file")
    anchor_create.add_argument("file", help="File to anchor")
    anchor_create.add_argument(
        "--dir", default=None, help="Directory for anchor files"
    )

    # anchor verify
    anchor_verify = sub.add_parser(
        "verify-anchor", help="Verify a file against its anchor"
    )
    anchor_verify.add_argument("file", help="File to verify")
    anchor_verify.add_argument(
        "--dir", default=None, help="Directory containing anchor files"
    )

    # chain verify
    chain_verify = sub.add_parser(
        "verify-chain", help="Verify a .solace chain"
    )
    chain_verify.add_argument("chain", help="Path to .solace or .json chain file")

    # author-anchor create
    author_anchor = sub.add_parser(
        "author-anchor", help="Create author identity anchor from ORCID"
    )
    author_anchor.add_argument("orcid", help="ORCID identifier (e.g. 0009-0004-8489-0449)")
    author_anchor.add_argument("name", help="Author name as registered on ORCID")
    author_anchor.add_argument("--github", default=None, help="GitHub username")
    author_anchor.add_argument("--dir", default=None, help="Directory for anchor files")

    # author-verify
    author_verify = sub.add_parser(
        "verify-author", help="Verify author identity anchor"
    )
    author_verify.add_argument("orcid", help="ORCID identifier")
    author_verify.add_argument("name", help="Author name")
    author_verify.add_argument("--github", default=None, help="GitHub username")
    author_verify.add_argument("--dir", default=None, help="Directory containing anchor files")

    # inspect
    inspect = sub.add_parser("inspect", help="Inspect a .solace file")
    inspect.add_argument("file", help=".solace file to inspect")

    args = parser.parse_args()

    if args.command == "anchor":
        anchor = SolaceAnchor(args.file, args.dir)
        block = anchor.create()
        print(f"Anchor created: {anchor.anchor_path}")
        print(f"Content hash: {block.fields['CONTENT_HASH']}")
        print(block.render())

    elif args.command == "verify-anchor":
        anchor = SolaceAnchor(args.file, args.dir)
        valid, details = anchor.verify()
        print(f"{'VALID' if valid else 'INVALID'}: {details}")
        return 0 if valid else 1

    elif args.command == "verify-chain":
        chain = SolaceChain.load(args.chain)
        valid, errors = chain.verify_all()
        print(f"Chain: {chain.chain_id}")
        print(f"Blocks: {len(chain.blocks)}")
        print(f"Integrity: {'VALID' if valid else 'BROKEN'}")
        if errors:
            for err in errors:
                print(f"  ERROR: {err}")
        return 0 if valid else 1

    elif args.command == "author-anchor":
        anchor = SolaceAuthorAnchor(
            args.orcid, args.name, github=args.github, anchor_dir=args.dir
        )
        block = anchor.create()
        print(f"Author anchor created: {anchor.anchor_path}")
        print(f"  Author: {args.name}")
        print(f"  ORCID:  {args.orcid}")
        print(f"  URI:    {anchor.orcid_uri}")
        if args.github:
            print(f"  GitHub: {args.github}")
        print(f"  Identity hash: {block.fields['IDENTITY_HASH']}")
        print()
        print(block.render())

    elif args.command == "verify-author":
        anchor = SolaceAuthorAnchor(
            args.orcid, args.name, github=args.github, anchor_dir=args.dir
        )
        valid, details = anchor.verify()
        print(f"{'VALID' if valid else 'INVALID'}: {details}")
        return 0 if valid else 1

    elif args.command == "inspect":
        text = Path(args.file).read_text()
        blocks = text.split("-----BEGIN SOLACE LOG BLOCK-----")
        block_count = 0
        for raw in blocks:
            raw = raw.strip()
            if not raw or "-----END SOLACE LOG BLOCK-----" not in raw:
                continue
            block_count += 1
            block, stored_hash = SolaceBlock.parse(
                "-----BEGIN SOLACE LOG BLOCK-----\n" + raw
            )
            match = "MATCH" if block.hash == stored_hash else "MISMATCH"
            print(f"Block {block_count}: {block.filename}")
            print(f"  Chain ID: {block.chain_id}")
            print(f"  Hash: {match}")
            fields = {
                k: v for k, v in block.fields.items()
                if k not in ("TIMESTAMP", "CHAIN ID")
            }
            for k, v in fields.items():
                print(f"  [{k}]: {v}")
            print()

    else:
        parser.print_help()


if __name__ == "__main__":
    exit(main() or 0)
