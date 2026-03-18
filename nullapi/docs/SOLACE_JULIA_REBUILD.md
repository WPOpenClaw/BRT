# Solace.jl — Reconstruction Reference

> **Purpose:** Memory file for rebuilding the Julia package if needed.
> The package was extracted to `WPOpenClaw/solace` (private repo) on 2026-03-04.
> This file preserves the architecture so it can be reconstructed from scratch.

---

## Package Identity

- **Name:** Solace.jl
- **Repo:** `WPOpenClaw/solace` (private)
- **Language:** Julia >= 1.11
- **License:** MIT (core) + Commercial placeholder
- **Dependencies:** SHA (stdlib), Dates (stdlib), JSON3, OrderedCollections

---

## Directory Structure

```
solace/
├── Project.toml               # uuid: d4e7f8a0-1b2c-3d4e-5f6a-7b8c9d0e1f2a
├── LICENSE                    # MIT
├── LICENSE-COMMERCIAL         # Placeholder
├── README.md
├── .gitignore
├── plan.md                    # Implementation plan
├── src/
│   ├── Solace.jl              # Module root — exports public API
│   ├── format.jl              # KNOWN_FIELDS, BLOCK_BEGIN/END, BLOCK_EOF, HASH_PLACEHOLDER
│   ├── hash.jl                # solace_sha256(str), solace_sha256_bytes(bytes)
│   ├── block.jl               # SolaceBlock struct + render/verify/to_dict/from_dict
│   ├── chain.jl               # SolaceChain + add!/verify_all/save_chain/load_chain
│   ├── anchor.jl              # SolaceAnchor + create_anchor/verify_anchor
│   ├── author.jl              # SolaceAuthorAnchor + create_author_anchor/verify_author_anchor
│   └── parse.jl               # parse_block/parse_chain/inspect_file
├── bin/
│   └── solace.jl              # CLI entry point (anchor/verify/inspect commands)
├── examples/
│   ├── pipeline_integration.jl
│   ├── file_anchoring.jl
│   └── author_anchoring.jl
├── spec/
│   └── SOLACE_FORMAT.md       # Generic format spec (no BRT-specific sections)
├── test/
│   ├── runtests.jl
│   ├── test_block.jl
│   ├── test_chain.jl
│   ├── test_anchor.jl
│   ├── test_author.jl
│   └── test_parse.jl
└── .github/
    └── workflows/
        └── ci.yml             # Julia 1.11/1.12, Linux/macOS/Windows
```

## Key Design Decisions

1. **Byte-compatible with Python reference** (`scripts/solace.py`):
   - Same hash computation: SHA256 of body with `{hash}` placeholder
   - Same KNOWN_FIELDS ordering
   - Same block delimiters: `-----BEGIN SOLACE LOG BLOCK-----` / `-----END SOLACE LOG BLOCK-----`
   - Same EOF marker: `:: EOF ::`
   - Same field format: `[FIELD] :: value` (inline) or `[FIELD]\nvalue` (multiline)

2. **SolaceBlock is immutable** (Julia `struct`, not `mutable struct`):
   - Hash computed at construction time
   - Body stored alongside hash for verification

3. **SolaceChain is mutable** (`mutable struct`):
   - Blocks added via `add!()` which auto-links `PREV_HASH`
   - Chain ID format: `PREFIX-YYYYMMDD-NNN`

4. **No BRT-specific references** in any file:
   - No hardcoded ORCID, author name, or GitHub username
   - No `BRT-VERIFY` or `BRT-PIPELINE` chain prefixes
   - All examples use placeholder values

5. **Chain linking**: Each block (except first) has `PREV_HASH` field
   pointing to previous block's SHA256, creating a hash-linked chain.

## Reconstruction Command

```bash
# If you need to rebuild from scratch, ask Claude to:
# "Rebuild the Solace.jl package using docs/SOLACE_JULIA_REBUILD.md as reference
#  and scripts/solace.py as the Python reference implementation"
```

## Related Files in BRT

| File | Relationship |
|------|-------------|
| `scripts/solace.py` | Python reference implementation (750 lines, stays in BRT) |
| `docs/SOLACE_FORMAT.md` | BRT's version of format spec (includes Section 6: BRT integration) |
| `docs/SOLACE_JULIA_REBUILD.md` | This file — reconstruction reference |

## Session Reference

Built in Claude Code session `session_01StnUA4LkM2wZY89RNXivC8` on 2026-03-04.
