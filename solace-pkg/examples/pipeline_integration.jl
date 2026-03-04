#!/usr/bin/env julia
"""
Example: Integrate .solace provenance into any pipeline.

This shows how to create a chain of tamper-evident blocks as your
pipeline runs, then save and verify the chain.
"""

push!(LOAD_PATH, joinpath(@__DIR__, "..", "src"))
using Solace

# Create a chain for this pipeline run
chain = SolaceChain(chain_prefix="MYPIPELINE")

# Step 1: data ingestion
add!(chain, "ingest.solace", Dict(
    "EVENT"  => "DATA_INGESTED",
    "STATUS" => "OK",
    "DETAIL" => "Loaded 1000 records from input.csv",
))

# Step 2: processing
add!(chain, "process.solace", Dict(
    "EVENT"  => "PROCESSING_COMPLETE",
    "STATUS" => "OK",
    "DETAIL" => "Transformed 1000 records, 0 errors",
))

# Step 3: output
add!(chain, "output.solace", Dict(
    "EVENT"  => "OUTPUT_WRITTEN",
    "STATUS" => "OK",
    "DETAIL" => "Wrote results to output.json",
))

# Save the chain
solace_path, json_path = save_chain(chain, "/tmp/solace_example/provenance.solace")
println("Chain saved:")
println("  .solace: $solace_path")
println("  .json:   $json_path")

# Verify chain integrity
valid, errors = verify_all(chain)
println("\nChain integrity: $(valid ? "VALID" : "BROKEN")")
if !isempty(errors)
    for err in errors
        println("  ERROR: $err")
    end
end

# Print the full chain
println("\n" * "="^60)
println(Solace.render(chain))
