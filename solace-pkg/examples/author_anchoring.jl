#!/usr/bin/env julia
"""
Example: Create and verify an author identity anchor via ORCID.
"""

push!(LOAD_PATH, joinpath(@__DIR__, "..", "src"))
using Solace

# Create author anchor in a temp directory
anchor_dir = mktempdir()

author = SolaceAuthorAnchor(
    "0000-0002-1234-5678", "Jane Doe";
    github="janedoe",
    anchor_dir=anchor_dir,
)

# Create the anchor
block = create_author_anchor(author)
println("Author anchor created:")
println("  Author: $(author.name)")
println("  ORCID:  $(author.orcid)")
println("  URI:    $(orcid_uri(author))")
println("  GitHub: $(author.github)")
println("  Identity hash: $(block.fields["IDENTITY_HASH"])")
println()

# Verify
valid, details = verify_author_anchor(author)
println("Verification: $(valid ? "VALID" : "INVALID")")
println("  $details")
println()

# Get author fields for embedding in other blocks
fields = author_fields(author)
println("Fields for embedding in chains:")
for (k, v) in fields
    println("  [$k] :: $v")
end

# Clean up
rm(anchor_dir; recursive=true)
