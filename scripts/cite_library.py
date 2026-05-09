#!/usr/bin/env python3
"""cite_library.py — citation library registry for BRT.

Lazy-loaded, per-domain JSON storage of verified citations. Mirrors the
cross-domain registry pattern in BRT-engine/domain_registry.py: domains
are loaded on demand, entries are status-bounded
(VERIFIED / PENDING / FAILED / CONTESTED), and the library scopes
context by domain rather than holding all citations in memory at once.

The library lives at `data/cite_library/{domain}.json`. Domains
currently registered: physics, history, instrument, cosmology.

This module is the registry. The verification pipeline (Crossref API,
arXiv API, AI-assisted, user fallback) is deferred to Phase 4 per
docs/OPEN_THREADS.md #11; the first iteration uses manual verification
only and exposes the storage / lookup / link surface needed by
scripts/proofread_book.py Section I.

Usage (Python):
  from scripts.cite_library import CiteRegistry
  reg = CiteRegistry()
  entry = reg.lookup("Higgs 1964 — Broken Symmetries")
  reg.link_chapter("higgs-1964-prl",
                   "books/book3/final/ch04_masses_and_mixing.md§7")

Usage (CLI):
  python scripts/cite_library.py --list-domains
  python scripts/cite_library.py --lookup "Higgs 1964 — Broken Symmetries"
  python scripts/cite_library.py --domain physics --count
  python scripts/cite_library.py --stats
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

BRT_ROOT = Path(__file__).resolve().parent.parent
LIBRARY_ROOT = BRT_ROOT / "data" / "cite_library"

KNOWN_DOMAINS = ("physics", "history", "instrument", "cosmology")
VALID_STATUSES = {"VERIFIED", "PENDING", "FAILED", "CONTESTED"}
VALID_METHODS = {"manual", "crossref_api", "arxiv_api", "ai_assisted"}


def normalise_claim_key(text: str) -> str:
    """Normalise a claim_key for lookup matching.

    Lowercase, collapse whitespace, strip punctuation that varies
    between citations (em-dash variants, smart quotes, etc.).
    """
    text = text.lower()
    text = text.replace("—", "-").replace("–", "-").replace("−", "-")
    text = text.replace("‘", "'").replace("’", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = re.sub(r"\s+", " ", text).strip()
    return text


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


class CiteRegistry:
    """Lazy-loading citation registry across per-domain JSON files."""

    def __init__(self, library_root: Path | None = None) -> None:
        self._root = library_root or LIBRARY_ROOT
        self._loaded: dict[str, dict] = {}

    def domains(self) -> list[str]:
        """Return the list of domain JSON files actually present."""
        if not self._root.is_dir():
            return []
        return sorted(
            f.stem for f in self._root.glob("*.json")
            if not f.name.startswith("_")
        )

    def load_domain(self, domain: str) -> dict:
        """Lazy-load a single domain JSON, cache the result."""
        if domain in self._loaded:
            return self._loaded[domain]
        path = self._root / f"{domain}.json"
        if not path.is_file():
            return {
                "domain": domain,
                "schema_version": 1,
                "last_modified_utc": utc_now_iso(),
                "entries": [],
            }
        try:
            data = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError) as e:
            raise RuntimeError(f"failed to load {path}: {e!r}") from e
        self._loaded[domain] = data
        return data

    def save_domain(self, domain: str) -> None:
        """Persist a loaded domain back to disk atomically."""
        if domain not in self._loaded:
            return
        data = self._loaded[domain]
        data["last_modified_utc"] = utc_now_iso()
        path = self._root / f"{domain}.json"
        tmp = path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        tmp.replace(path)

    def all_entries(self) -> list[tuple[str, dict]]:
        """Return [(domain, entry), ...] across all loaded domains."""
        out: list[tuple[str, dict]] = []
        for domain in self.domains():
            data = self.load_domain(domain)
            for entry in data.get("entries", []):
                out.append((domain, entry))
        return out

    def lookup(self, claim_key: str) -> tuple[str, dict] | None:
        """Find an entry by claim_key (normalised), across all domains."""
        target = normalise_claim_key(claim_key)
        for domain, entry in self.all_entries():
            if normalise_claim_key(entry.get("claim_key", "")) == target:
                return domain, entry
        return None

    def lookup_by_id(self, cite_id: str) -> tuple[str, dict] | None:
        """Find an entry by cite_id (exact match), across all domains."""
        for domain, entry in self.all_entries():
            if entry.get("cite_id") == cite_id:
                return domain, entry
        return None

    def add_entry(self, domain: str, entry: dict) -> None:
        """Append an entry to a domain. Validates required fields."""
        required = ("cite_id", "claim_key", "year", "claim_text",
                    "verification_status")
        missing = [k for k in required if k not in entry]
        if missing:
            raise ValueError(f"entry missing required fields: {missing}")
        if entry["verification_status"] not in VALID_STATUSES:
            raise ValueError(
                f"verification_status must be one of {VALID_STATUSES}"
            )
        data = self.load_domain(domain)
        existing_ids = {e["cite_id"] for e in data.get("entries", [])}
        if entry["cite_id"] in existing_ids:
            raise ValueError(
                f"cite_id {entry['cite_id']!r} already exists in {domain}"
            )
        entry.setdefault("first_added_utc", utc_now_iso())
        entry.setdefault("cited_by", [])
        data.setdefault("entries", []).append(entry)
        self._loaded[domain] = data
        self.save_domain(domain)

    def link_chapter(self, cite_id: str, chapter_ref: str) -> bool:
        """Append a chapter back-reference to an existing entry. Dedupes."""
        result = self.lookup_by_id(cite_id)
        if result is None:
            return False
        domain, entry = result
        cited_by = entry.setdefault("cited_by", [])
        if chapter_ref not in cited_by:
            cited_by.append(chapter_ref)
            self.save_domain(domain)
        return True

    def mark_verified(self, cite_id: str, method: str, source: str,
                      signature: str) -> bool:
        """Update verification_status to VERIFIED with the given method."""
        if method not in VALID_METHODS:
            raise ValueError(f"method must be one of {VALID_METHODS}")
        result = self.lookup_by_id(cite_id)
        if result is None:
            return False
        domain, entry = result
        entry["verification_status"] = "VERIFIED"
        entry["verification_method"] = method
        entry["verification_source"] = source
        entry["verifier_signature"] = signature
        entry["last_verified_utc"] = utc_now_iso()
        self.save_domain(domain)
        return True

    def stats(self) -> dict:
        """Aggregate counts across all domains by status."""
        out: dict = {"total": 0, "by_domain": {}, "by_status": {}}
        for domain in self.domains():
            data = self.load_domain(domain)
            entries = data.get("entries", [])
            domain_stats: dict = {"total": len(entries)}
            for entry in entries:
                status = entry.get("verification_status", "UNKNOWN")
                domain_stats[status] = domain_stats.get(status, 0) + 1
                out["by_status"][status] = out["by_status"].get(status, 0) + 1
            out["by_domain"][domain] = domain_stats
            out["total"] += len(entries)
        return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list-domains", action="store_true",
                        help="list domains present on disk")
    parser.add_argument("--domain", type=str, default=None,
                        help="restrict subsequent ops to this domain")
    parser.add_argument("--count", action="store_true",
                        help="count entries (in --domain or all)")
    parser.add_argument("--lookup", type=str, default=None,
                        help="find entry by claim_key (normalised)")
    parser.add_argument("--lookup-id", type=str, default=None,
                        help="find entry by cite_id (exact)")
    parser.add_argument("--stats", action="store_true",
                        help="aggregate stats across the library")
    parser.add_argument("--list-cites", action="store_true",
                        help="list cite_id and claim_key for each entry")
    args = parser.parse_args()

    reg = CiteRegistry()

    if args.list_domains:
        for d in reg.domains():
            print(d)
        return 0

    if args.lookup:
        result = reg.lookup(args.lookup)
        if result is None:
            print(f"not found: {args.lookup}", file=sys.stderr)
            return 1
        domain, entry = result
        print(f"[{domain}]")
        print(json.dumps(entry, indent=2, ensure_ascii=False))
        return 0

    if args.lookup_id:
        result = reg.lookup_by_id(args.lookup_id)
        if result is None:
            print(f"not found: {args.lookup_id}", file=sys.stderr)
            return 1
        domain, entry = result
        print(f"[{domain}]")
        print(json.dumps(entry, indent=2, ensure_ascii=False))
        return 0

    if args.count:
        if args.domain:
            data = reg.load_domain(args.domain)
            print(len(data.get("entries", [])))
        else:
            print(reg.stats()["total"])
        return 0

    if args.stats:
        print(json.dumps(reg.stats(), indent=2))
        return 0

    if args.list_cites:
        domains = [args.domain] if args.domain else reg.domains()
        for d in domains:
            data = reg.load_domain(d)
            for entry in data.get("entries", []):
                print(f"[{d}]  {entry['cite_id']}  ::  {entry['claim_key']}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
