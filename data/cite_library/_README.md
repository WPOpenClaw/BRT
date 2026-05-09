# `data/cite_library/` — verified citation library

This directory holds the **citation library** for narrative and
historical claims made in BRT's published material — chiefly book2
and book3 chapters, but designed to scope to any docs or scripts
that cite external work.

It is **not** a duplicate of `data/experimental_refs.json` (which
holds the *numerical* anchor values used by `verify_brt_2.1.py` and
`gap177*` truth-library scripts) or of
`data/experimental_refs_citations.md` (which provides the source
context for those numerical values). Those exist for measurement
anchoring; this library exists for narrative citation re-use.

## What lives here

Each domain JSON file holds verified citations, bibliographic
metadata, the chapter back-references, and per-entry verification
state. The library grows over time. New cites added to a chapter
are looked up in the library first; matched cites are reused
(timestamp incremented, chapter back-reference appended). Unmatched
cites are queued as `PENDING` and verified through the hybrid
pipeline (Crossref/arXiv API → AI-assisted reading → user
confirmation; the automated portion is deferred to OPEN_THREADS
#11 in this iteration).

## Domain files

- `physics.json` — particle physics, fundamental constants, gauge
  structure, SSB / Higgs, CKM/PMNS history, antimatter experiments
- `history.json` — historical figures and methodology references
  (Newton, Faraday, Mendel, Ramanujan, Tesla, etc.)
- `instrument.json` — experimental instruments and clock /
  measurement-physics experiments (LIGO, Planck, JWST, SPARC,
  Hafele–Keating, GPS, NIST optical clocks, ALPHA-g)
- `cosmology.json` — cosmology surveys and observations (Hubble
  1929, Planck PR3, ACT DR6, JADES DR5, Pantheon, Vielva/Cruz Cold
  Spot, Luminet dodecahedron)

A claim that crosses domains is filed under the **primary** domain
of the claim; if the same paper is cited for a separate purpose
elsewhere, that becomes a second `cited_by` entry on the same
record rather than a duplicate record.

## Per-entry schema

```json
{
  "cite_id": "higgs-1964-prl",
  "claim_key": "Higgs 1964 — Broken Symmetries",
  "authors": ["Higgs, Peter W."],
  "year": 1964,
  "title": "Broken Symmetries and the Masses of Gauge Bosons",
  "venue": "Physical Review Letters",
  "volume": "13",
  "pages": "508-509",
  "doi": "10.1103/PhysRevLett.13.508",
  "arxiv_id": null,
  "claim_text": "First proposed the Higgs mechanism for SSB",
  "cited_by": ["books/book3/final/ch04_masses_and_mixing.md§7"],
  "verification_status": "VERIFIED",
  "verification_method": "manual",
  "verification_source": "https://doi.org/10.1103/PhysRevLett.13.508",
  "last_verified_utc": "2026-05-08T18:00:00+00:00",
  "verifier_signature": "Stu Art (manual confirmation)",
  "first_added_utc": "2026-05-08T18:00:00+00:00"
}
```

### Field reference

| Field | Type | Notes |
|---|---|---|
| `cite_id` | string | Stable kebab-case key, suffixed with venue abbrev or year. Never edited once written. |
| `claim_key` | string | Human-readable key used for lookup matching (normalised). |
| `authors` | list[string] | Surname, Given-name format. |
| `year` | int | Publication year. |
| `title` | string | Full paper / work title. |
| `venue` | string | Journal name, conference, publisher, or "preprint". |
| `volume`, `pages` | string | Bibliographic detail. |
| `doi` | string \| null | DOI when available. |
| `arxiv_id` | string \| null | arXiv identifier when applicable. |
| `claim_text` | string | What this work is being cited *for* in BRT prose. |
| `cited_by` | list[string] | Where the cite appears: `path§section`. |
| `verification_status` | enum | `VERIFIED`, `PENDING`, `FAILED`, `CONTESTED`. |
| `verification_method` | enum | `manual`, `crossref_api`, `arxiv_api`, `ai_assisted`. |
| `verification_source` | string | URL or stable reference where verification happened. |
| `last_verified_utc` | ISO 8601 | Timestamp of most recent successful verification. |
| `verifier_signature` | string | Who verified this entry. |
| `first_added_utc` | ISO 8601 | Timestamp this entry was first created. |

## Conventions

1. **Never edit `cite_id` after creation.** It is the stable join key
   for chapter back-references; renaming breaks every chapter that
   cites the entry.
2. **Edits to `last_verified_utc` and `verifier_signature` are
   permitted** — these reflect the most recent re-check.
3. **Edits to `claim_text`, `authors`, `title`, etc. require
   re-verification.** If the bibliographic content changes, the entry
   must be re-anchored via the verification pipeline.
4. **A failed verification flips `verification_status` to `FAILED`
   but does not delete the entry.** History is preserved for audit.
5. **Append-only `cited_by`.** New chapter references are added; old
   ones are not removed when the cite is moved within the chapter
   (deduplication is by exact path§section match).

## Verification pipeline (Phase 3 / first iteration)

This iteration uses **manual** verification only. Each bootstrap entry
was confirmed by the user against the cited source (DOI link, arXiv
abstract, or canonical reference page) and signed.

The hybrid pipeline (Crossref/arXiv API → AI-assisted → user fallback)
plus the random/oldest-first re-check cycle is filed as
`docs/OPEN_THREADS.md` #11 for Phase 4 implementation.

## Loading the library

The Python registry is at `scripts/cite_library.py`. It lazy-loads
domain JSONs on demand and exposes `lookup(claim_key)`,
`add_entry(domain, entry)`, `link_chapter(cite_id, chapter_ref)`,
and `mark_verified(cite_id, method, source, signature)`. The
proofread script (`scripts/proofread_book.py` Section I) consumes
the registry to report VERIFIED / PENDING / UNKNOWN / FAILED counts
per chapter.

## Reading the library directly

Each domain JSON is human-editable in a pinch. Stable invariants:

- The top-level keys are `domain`, `schema_version`,
  `last_modified_utc`, and `entries`.
- `entries` is a JSON array; `cite_id` is unique within a domain
  and globally unique across domains by convention.
- Schema version increments on field additions; entries from older
  schema versions remain valid (additive-only).
