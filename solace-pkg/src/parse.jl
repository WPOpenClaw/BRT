# parse.jl — Parser for .solace files (single block and chain)

"""
    parse_block(text::AbstractString) -> (SolaceBlock, Union{String, Nothing})

Parse a rendered `.solace` block back into a SolaceBlock.
Returns `(block, stored_hash)` so the caller can compare.
"""
function parse_block(text::AbstractString)::Tuple{SolaceBlock, Union{String, Nothing}}
    body = text

    # Strip delimiters
    body = replace(body, r"-----BEGIN SOLACE LOG BLOCK-----\n?" => "")
    body = replace(body, r"\n?-----END SOLACE LOG BLOCK-----" => "")

    # Extract header fields
    filename_m = match(r"Filename:\s*(.+)", body)
    hash_m = match(r"Hash \(SHA256\):\s*([a-f0-9]+)", body)
    chain_m = match(r"^Chain ID:\s*(.+)"m, body)

    filename = filename_m !== nothing ? strip(filename_m.captures[1]) : "unknown"
    stored_hash = hash_m !== nothing ? strip(hash_m.captures[1]) : nothing
    chain_id_val = chain_m !== nothing ? strip(chain_m.captures[1]) : "unknown"

    # Extract fields
    fields = OrderedDict{String,String}()
    for m in eachmatch(r"\[([^\]]+)\]\s*::\s*(.+)", body)
        fields[String(m.captures[1])] = strip(String(m.captures[2]))
    end

    block = SolaceBlock(String(filename), String(chain_id_val); fields=fields)
    return (block, stored_hash === nothing ? nothing : String(stored_hash))
end

"""
    parse_chain(text::AbstractString) -> Vector{Tuple{SolaceBlock, Union{String, Nothing}}}

Parse a `.solace` chain file containing multiple blocks.
Returns a vector of `(block, stored_hash)` tuples.
"""
function parse_chain(text::AbstractString)::Vector{Tuple{SolaceBlock, Union{String, Nothing}}}
    results = Tuple{SolaceBlock, Union{String, Nothing}}[]
    parts = split(text, BLOCK_BEGIN)

    for raw in parts
        raw = strip(raw)
        if isempty(raw) || !occursin(BLOCK_END, raw)
            continue
        end
        block_text = BLOCK_BEGIN * "\n" * raw
        push!(results, parse_block(block_text))
    end

    return results
end

"""
    inspect_file(path::AbstractString; io::IO=stdout)

Inspect a `.solace` file and print a summary of each block.
"""
function inspect_file(path::AbstractString; io::IO=stdout)
    text = read(path, String)
    parsed = parse_chain(text)

    for (i, (block, stored_hash)) in enumerate(parsed)
        match_status = if stored_hash === nothing
            "NO HASH"
        elseif block.hash == stored_hash
            "MATCH"
        else
            "MISMATCH"
        end

        println(io, "Block $i: $(block.filename)")
        println(io, "  Chain ID: $(block.chain_id)")
        println(io, "  Hash: $match_status")

        for (k, v) in block.fields
            if k ∉ ("TIMESTAMP", "CHAIN ID")
                println(io, "  [$k]: $v")
            end
        end
        println(io)
    end
end
