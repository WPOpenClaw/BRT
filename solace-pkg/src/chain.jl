# chain.jl — SolaceChain: ordered sequence of blocks with chain integrity

using Dates: now, UTC, @dateformat_str
using JSON3

"""
    SolaceChain

An ordered chain of `.solace` blocks with integrity verification via
hash-linking (each block's `PREV_HASH` field points to the previous block's hash).

# Fields
- `chain_prefix::String` — prefix for chain IDs (e.g. "MYAPP")
- `date::String` — date string for chain ID (YYYYMMDD)
- `blocks::Vector{SolaceBlock}` — ordered blocks
- `block_hashes::Vector{String}` — parallel vector of block hashes
"""
mutable struct SolaceChain
    chain_prefix::String
    date::String
    blocks::Vector{SolaceBlock}
    block_hashes::Vector{String}
end

"""
    SolaceChain(; chain_prefix="SOLACE", date=nothing)

Create a new empty chain.
"""
function SolaceChain(; chain_prefix::AbstractString="SOLACE",
                       date::Union{AbstractString, Nothing}=nothing)
    d = if date === nothing
        Dates.format(now(UTC), dateformat"yyyymmdd")
    else
        String(date)
    end
    return SolaceChain(String(chain_prefix), d, SolaceBlock[], String[])
end

"""
    chain_id(chain::SolaceChain) -> String

The chain's base ID (prefix + date).
"""
function chain_id(chain::SolaceChain)::String
    return "$(chain.chain_prefix)-$(chain.date)"
end

"""
    add!(chain::SolaceChain, filename, fields) -> SolaceBlock

Add a new block to the chain. The block's chain ID includes a sequence number,
and a `PREV_HASH` field is added linking to the previous block.
"""
function add!(chain::SolaceChain, filename::AbstractString,
              fields::Union{OrderedDict{String,String}, Dict{String,String}})::SolaceBlock
    flds = if fields isa Dict && !(fields isa OrderedDict)
        OrderedDict{String,String}(fields)
    else
        OrderedDict{String,String}(copy(fields))
    end

    # Add sequence number to chain ID
    seq = length(chain.blocks) + 1
    block_chain_id = "$(chain_id(chain))-$(lpad(seq, 3, '0'))"

    # Link to previous block's hash
    if !isempty(chain.block_hashes)
        flds["PREV_HASH"] = chain.block_hashes[end]
    end

    block = SolaceBlock(String(filename), block_chain_id; fields=flds)
    push!(chain.blocks, block)
    push!(chain.block_hashes, block.hash)
    return block
end

"""
    verify_all(chain::SolaceChain) -> (Bool, Vector{String})

Verify all blocks and chain linkage. Returns `(is_valid, errors)`.
"""
function verify_all(chain::SolaceChain)::Tuple{Bool, Vector{String}}
    errors = String[]

    for (i, block) in enumerate(chain.blocks)
        # Verify individual block hash
        if !verify(block)
            push!(errors, "Block $i ($(block.filename)): hash mismatch")
        end

        # Verify chain linkage
        if i > 1
            prev_hash = get(block.fields, "PREV_HASH", nothing)
            expected = chain.blocks[i - 1].hash
            if prev_hash != expected
                ph = prev_hash === nothing ? "missing" : prev_hash[1:min(16, length(prev_hash))]
                push!(errors,
                    "Block $i ($(block.filename)): " *
                    "chain break — PREV_HASH=$(ph)... " *
                    "expected=$(expected[1:16])..."
                )
            end
        end

        # Verify CHAIN ID consistency
        body_chain = get(block.fields, "CHAIN ID", "")
        if body_chain != block.chain_id
            push!(errors,
                "Block $i ($(block.filename)): " *
                "CHAIN ID mismatch — header=$(block.chain_id) " *
                "body=$body_chain"
            )
        end
    end

    return (isempty(errors), errors)
end

"""
    render(chain::SolaceChain) -> String

Render the full chain as human-readable text.
"""
function render(chain::SolaceChain)::String
    parts = String[]
    push!(parts, "# SOLACE CHAIN: $(chain_id(chain))")
    push!(parts, "# Blocks: $(length(chain.blocks))")
    push!(parts, "# Generated: $(Dates.format(now(UTC), dateformat"yyyy-mm-dd\THH:MM:SS"))")
    push!(parts, "")

    for block in chain.blocks
        push!(parts, Solace.render(block))
        push!(parts, "")
    end

    valid, errors = verify_all(chain)
    push!(parts, "# Chain integrity: $(valid ? "VALID" : "BROKEN")")
    for err in errors
        push!(parts, "# ERROR: $err")
    end

    return join(parts, "\n")
end

"""
    save_chain(chain::SolaceChain, path::AbstractString) -> (String, String)

Save the chain to a `.solace` text file and a `.json` metadata file.
Returns `(solace_path, json_path)`.
"""
function save_chain(chain::SolaceChain, path::AbstractString)::Tuple{String, String}
    p = abspath(path)
    mkpath(dirname(p))

    # Write human-readable .solace file
    open(p, "w") do f
        write(f, Solace.render(chain))
    end

    # Write machine-readable .json alongside
    json_path = replace(p, r"\.[^.]+$" => ".json")
    if json_path == p
        json_path = p * ".json"
    end

    valid, _ = verify_all(chain)
    data = Dict{String,Any}(
        "chain_id"     => chain_id(chain),
        "chain_prefix" => chain.chain_prefix,
        "date"         => chain.date,
        "block_count"  => length(chain.blocks),
        "blocks"       => [to_dict(b) for b in chain.blocks],
        "chain_valid"  => valid,
        "generated"    => Dates.format(now(UTC), dateformat"yyyy-mm-dd\THH:MM:SS"),
    )
    open(json_path, "w") do f
        JSON3.pretty(f, data)
    end

    return (p, json_path)
end

"""
    load_chain(path::AbstractString) -> SolaceChain

Load a chain from its `.json` metadata file.
"""
function load_chain(path::AbstractString)::SolaceChain
    p = abspath(path)
    json_path = if endswith(p, ".json")
        p
    else
        replace(p, r"\.[^.]+$" => ".json")
    end

    data = JSON3.read(read(json_path, String), Dict{String,Any})

    chain = SolaceChain(;
        chain_prefix=String(data["chain_prefix"]),
        date=String(data["date"]),
    )

    for bd in data["blocks"]
        block, _ = from_dict(Dict{String,Any}(bd))
        push!(chain.blocks, block)
        push!(chain.block_hashes, block.hash)
    end

    return chain
end
