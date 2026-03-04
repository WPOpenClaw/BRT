# block.jl — SolaceBlock: single tamper-evident document block

using OrderedCollections: OrderedDict
using Dates: DateTime, now, UTC, @dateformat_str

"""
    SolaceBlock

A single `.solace` block with SHA256 tamper detection.

# Fields
- `filename::String` — human-readable identifier (e.g. "verify.C1.solace")
- `chain_id::String` — chain sequence ID (e.g. "MYCHAIN-20260303-001")
- `fields::OrderedDict{String,String}` — field name → value pairs
- `timestamp::String` — ISO 8601 timestamp
- `body::String` — rendered body (with hash placeholder)
- `hash::String` — SHA256 hex digest of `body`
"""
struct SolaceBlock
    filename::String
    chain_id::String
    fields::OrderedDict{String,String}
    timestamp::String
    body::String
    hash::String
end

"""
    SolaceBlock(filename, chain_id; fields=OrderedDict{String,String}(), timestamp=nothing)

Create a new `.solace` block. The hash is computed automatically from the rendered body.
"""
function SolaceBlock(filename::AbstractString, chain_id::AbstractString;
                     fields::Union{OrderedDict{String,String}, Dict{String,String}, Nothing}=nothing,
                     timestamp::Union{AbstractString, Nothing}=nothing)
    flds = if fields === nothing
        OrderedDict{String,String}()
    elseif fields isa Dict
        OrderedDict{String,String}(fields)
    else
        copy(fields)
    end

    ts = if timestamp === nothing
        Dates.format(now(UTC), dateformat"yyyy-mm-dd\THH:MM:SS\Z")
    else
        String(timestamp)
    end

    # Ensure TIMESTAMP and CHAIN ID are always present
    get!(flds, "TIMESTAMP", ts)
    get!(flds, "CHAIN ID", String(chain_id))

    body = _render_body(String(filename), String(chain_id), flds)
    h = solace_sha256(body)

    return SolaceBlock(String(filename), String(chain_id), flds, ts, body, h)
end

"""
    _render_body(filename, chain_id, fields) -> String

Render the block body content (between delimiters) with a hash placeholder.
This must produce byte-identical output to the Python reference implementation.
"""
function _render_body(filename::String, chain_id::String,
                      fields::OrderedDict{String,String})::String
    lines = String[]
    push!(lines, "Filename: $filename")
    push!(lines, "Hash (SHA256): {hash}")
    push!(lines, "Chain ID: $chain_id")
    push!(lines, "")

    # Render fields in canonical KNOWN_FIELDS order
    rendered = Set{String}()
    for field in KNOWN_FIELDS
        if haskey(fields, field)
            value = fields[field]
            if occursin('\n', value)
                push!(lines, "[$field]")
                push!(lines, value)
            else
                push!(lines, "[$field] :: $value")
            end
            push!(rendered, field)
        end
    end

    # Render any unknown fields at the end
    for (field, value) in fields
        if field ∉ rendered
            if occursin('\n', value)
                push!(lines, "[$field]")
                push!(lines, value)
            else
                push!(lines, "[$field] :: $value")
            end
        end
    end

    push!(lines, BLOCK_EOF)
    return join(lines, "\n")
end

"""
    render(block::SolaceBlock) -> String

Render the complete `.solace` block with delimiters and computed hash.
"""
function render(block::SolaceBlock)::String
    filled = replace(block.body, "Hash (SHA256): {hash}" => "Hash (SHA256): $(block.hash)")
    return BLOCK_BEGIN * "\n" * filled * "\n" * BLOCK_END
end

"""
    verify(block::SolaceBlock) -> Bool

Verify that the block's stored hash matches a recomputation of its body.
"""
function verify(block::SolaceBlock)::Bool
    return solace_sha256(block.body) == block.hash
end

"""
    to_dict(block::SolaceBlock) -> Dict{String,Any}

Serialize a block to a Dict for JSON export.
"""
function to_dict(block::SolaceBlock)::Dict{String,Any}
    return Dict{String,Any}(
        "filename"  => block.filename,
        "chain_id"  => block.chain_id,
        "hash"      => block.hash,
        "timestamp" => block.timestamp,
        "fields"    => Dict{String,String}(block.fields),
    )
end

"""
    from_dict(d::Dict) -> (SolaceBlock, Bool)

Reconstruct a SolaceBlock from a Dict. Returns `(block, tampered)` where
`tampered` is `true` if the stored hash doesn't match the recomputed hash.
"""
function from_dict(d::Dict)::Tuple{SolaceBlock, Bool}
    flds = OrderedDict{String,String}()
    for (k, v) in get(d, "fields", Dict())
        flds[String(k)] = String(v)
    end

    block = SolaceBlock(
        String(d["filename"]),
        String(d["chain_id"]);
        fields=flds,
        timestamp=get(d, "timestamp", nothing),
    )

    stored_hash = get(d, "hash", nothing)
    tampered = stored_hash !== nothing && block.hash != stored_hash

    return (block, tampered)
end
