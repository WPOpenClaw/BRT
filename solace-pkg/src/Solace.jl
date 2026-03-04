"""
    Solace

Tamper-evident document anchoring. Pure Julia.

The `.solace` format anchors documents using three mechanisms:
  1. SHA256 hash — cryptographic tamper detection
  2. Chain ID — temporal sequencing across documents
  3. Structured metadata — predictable field ordering

## Quick Start

```julia
using Solace

# Create a single block
block = SolaceBlock("my_file.solace", "MYAPP-20260303";
    fields=Dict("EVENT" => "TEST", "STATUS" => "PASS"))
println(render(block))
@assert verify(block)

# Build a chain
chain = SolaceChain(chain_prefix="MYAPP")
add!(chain, "step1.solace", Dict("EVENT" => "STEP_1", "STATUS" => "OK"))
add!(chain, "step2.solace", Dict("EVENT" => "STEP_2", "STATUS" => "OK"))
save_chain(chain, "output/provenance.solace")
valid, errors = verify_all(chain)

# Anchor a file
anchor = SolaceAnchor("important_doc.md")
create_anchor(anchor)
valid, details = verify_anchor(anchor)

# Author identity
author = SolaceAuthorAnchor("0000-0002-1234-5678", "Jane Doe"; github="janedoe")
create_author_anchor(author)
valid, details = verify_author_anchor(author)
```

See `spec/SOLACE_FORMAT.md` for the full format specification.
"""
module Solace

using OrderedCollections: OrderedDict
using JSON3
using Dates
using SHA

# Format constants
include("format.jl")

# SHA256 utilities
include("hash.jl")

# Core types and methods
include("block.jl")
include("chain.jl")
include("anchor.jl")
include("author.jl")
include("parse.jl")

# Public API — types
export SolaceBlock, SolaceChain, SolaceAnchor, SolaceAuthorAnchor

# Public API — block operations
export render, verify, to_dict, from_dict

# Public API — chain operations
export chain_id, add!, verify_all, save_chain, load_chain

# Public API — anchor operations
export anchor_path, anchor_json_path, compute_content_hash
export create_anchor, verify_anchor

# Public API — author operations
export orcid_uri, identity_hash, author_fields
export author_anchor_path, author_anchor_json_path
export create_author_anchor, verify_author_anchor

# Public API — parsing
export parse_block, parse_chain, inspect_file

end # module Solace
