# Solace

Tamper-evident document anchoring. Pure Julia.

## What is .solace?

The `.solace` format anchors documents using three mechanisms:

1. **SHA256 hash** — cryptographic tamper detection
2. **Chain ID** — temporal sequencing across documents
3. **Structured metadata** — predictable field ordering for machine readability

All `.solace` files are **plaintext**. No encryption, no binary formats, no opaque containers. Every field is human-readable and machine-verifiable.

## Install

```julia
] add Solace
```

**Requires Julia >= 1.11**

## Quick Start

```julia
using Solace

# Create a tamper-evident block
block = SolaceBlock("report.solace", "MYAPP-20260303";
    fields=Dict("EVENT" => "REPORT_GENERATED", "STATUS" => "COMPLETE"))
println(render(block))

# Verify it hasn't been tampered with
@assert verify(block)
```

### Chains

Build ordered sequences of blocks with hash-linking:

```julia
chain = SolaceChain(chain_prefix="MYAPP")
add!(chain, "step1.solace", Dict("EVENT" => "STEP_1", "STATUS" => "OK"))
add!(chain, "step2.solace", Dict("EVENT" => "STEP_2", "STATUS" => "OK"))

# Save to disk (.solace text + .json metadata)
save_chain(chain, "output/provenance.solace")

# Verify chain integrity
valid, errors = verify_all(chain)
```

### File Anchoring

Anchor any file's content with a persistent hash:

```julia
anchor = SolaceAnchor("important_doc.md")
create_anchor(anchor)

# Later: check if the file has changed
valid, details = verify_anchor(anchor)
# => (true, "MATCH — important_doc.md unchanged since anchor")
```

### Author Identity

Anchor author identity via ORCID:

```julia
author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe"; github="janedoe")
create_author_anchor(author)

# Verify identity
valid, details = verify_author_anchor(author)
```

## CLI

```bash
julia bin/solace.jl anchor myfile.md
julia bin/solace.jl verify-anchor myfile.md
julia bin/solace.jl verify-chain provenance.solace
julia bin/solace.jl author-anchor 0000-0002-1234-5678 "Jane Doe" --github janedoe
julia bin/solace.jl verify-author 0000-0002-1234-5678 "Jane Doe" --github janedoe
julia bin/solace.jl inspect provenance.solace
```

## Dependencies

| Package | Type | Purpose |
|---------|------|---------|
| SHA | stdlib | SHA256 hashing |
| Dates | stdlib | Timestamps |
| JSON3 | registered | JSON serialization |
| OrderedCollections | registered | Ordered field dictionaries |

**2 external dependencies.** Everything else ships with Julia.

## Format Specification

See [`spec/SOLACE_FORMAT.md`](spec/SOLACE_FORMAT.md) for the complete format specification.

## License

Dual licensed under MIT (open-source core) and a Commercial License (enterprise features). See [LICENSE](LICENSE) and [LICENSE-COMMERCIAL](LICENSE-COMMERCIAL).
