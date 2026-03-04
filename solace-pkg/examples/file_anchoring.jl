#!/usr/bin/env julia
"""
Example: Anchor a file and detect changes.

This shows how to create a cryptographic anchor for any file,
then verify it hasn't been modified.
"""

push!(LOAD_PATH, joinpath(@__DIR__, "..", "src"))
using Solace

# Create a test file
test_dir = mktempdir()
test_file = joinpath(test_dir, "important_doc.md")
write(test_file, "# My Important Document\n\nThis content must not change.\n")

# Create an anchor
anchor = SolaceAnchor(test_file; anchor_dir=test_dir)
block = create_anchor(anchor)
println("Anchor created for: $test_file")
println("Content hash: $(block.fields["CONTENT_HASH"])")
println()

# Verify — should pass
valid, details = verify_anchor(anchor)
println("Verification: $(valid ? "VALID" : "INVALID")")
println("  $details")
println()

# Now modify the file
write(test_file, "# My Important Document\n\nThis content has been MODIFIED.\n")

# Verify again — should detect drift
valid2, details2 = verify_anchor(anchor)
println("After modification: $(valid2 ? "VALID" : "INVALID")")
println("  $details2")

# Clean up
rm(test_dir; recursive=true)
