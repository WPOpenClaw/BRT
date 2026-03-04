# anchor.jl — SolaceAnchor: file content anchoring with hash persistence

using Dates: now, UTC, @dateformat_str

"""
    SolaceAnchor

Anchors a file's content with a SHA256 hash for change detection.

# Fields
- `file_path::String` — absolute path to the file to anchor
- `anchor_dir::String` — directory for `.solace` anchor files
"""
struct SolaceAnchor
    file_path::String
    anchor_dir::String
end

"""
    SolaceAnchor(file_path; anchor_dir=nothing)

Create an anchor for a file. If `anchor_dir` is not specified, anchor files
are placed in the same directory as the file.
"""
function SolaceAnchor(file_path::AbstractString; anchor_dir::Union{AbstractString, Nothing}=nothing)
    fp = abspath(file_path)
    ad = anchor_dir === nothing ? dirname(fp) : abspath(anchor_dir)
    return SolaceAnchor(fp, ad)
end

"""
    anchor_path(a::SolaceAnchor) -> String

Path to the `.solace` anchor file.
"""
function anchor_path(a::SolaceAnchor)::String
    stem = splitext(basename(a.file_path))[1]
    return joinpath(a.anchor_dir, "$(stem).anchor.solace")
end

"""
    anchor_json_path(a::SolaceAnchor) -> String

Path to the `.json` anchor metadata file.
"""
function anchor_json_path(a::SolaceAnchor)::String
    stem = splitext(basename(a.file_path))[1]
    return joinpath(a.anchor_dir, "$(stem).anchor.json")
end

"""
    compute_content_hash(a::SolaceAnchor) -> String

Compute SHA256 of the anchored file's raw bytes.
"""
function compute_content_hash(a::SolaceAnchor)::String
    data = read(a.file_path)
    return solace_sha256_bytes(data)
end

"""
    create_anchor(a::SolaceAnchor) -> SolaceBlock

Create a new anchor for the current file content. Writes both the `.solace`
anchor file and the `.json` metadata file.
"""
function create_anchor(a::SolaceAnchor)::SolaceBlock
    content_hash = compute_content_hash(a)
    file_size = filesize(a.file_path)
    line_count = countlines(a.file_path)
    fname = basename(a.file_path)
    stem = splitext(fname)[1]

    block = SolaceBlock(
        "$(fname).anchor.solace",
        "ANCHOR-$(stem)-$(Dates.format(now(UTC), dateformat"yyyymmdd"))";
        fields=OrderedDict{String,String}(
            "EVENT"        => "ANCHOR_CREATED",
            "FILE"         => fname,
            "CONTENT_HASH" => content_hash,
            "FILE_SIZE"    => string(file_size),
            "LINE_COUNT"   => string(line_count),
            "STATUS"       => "ANCHORED",
            "NOTE"         => "Cryptographic anchor for $fname",
        ),
    )

    mkpath(a.anchor_dir)
    open(anchor_path(a), "w") do f
        write(f, render(block))
    end

    data = to_dict(block)
    data["anchored_file"] = a.file_path
    data["content_hash"] = content_hash
    open(anchor_json_path(a), "w") do f
        JSON3.pretty(f, data)
    end

    return block
end

"""
    verify_anchor(a::SolaceAnchor) -> (Bool, String)

Verify the anchor against current file content.
Returns `(is_valid, details)`.
"""
function verify_anchor(a::SolaceAnchor)::Tuple{Bool, String}
    jp = anchor_json_path(a)
    if !isfile(jp)
        return (false, "No anchor file found")
    end

    anchor_data = JSON3.read(read(jp, String), Dict{String,Any})
    stored_hash = get(anchor_data, "content_hash", nothing)
    if stored_hash === nothing
        return (false, "Anchor file missing content_hash")
    end

    current_hash = compute_content_hash(a)
    fname = basename(a.file_path)

    if current_hash == stored_hash
        return (true, "MATCH — $fname unchanged since anchor")
    else
        return (false,
            "DRIFT DETECTED — $fname has changed\n" *
            "  Anchored hash: $(stored_hash[1:min(32, length(stored_hash))])...\n" *
            "  Current hash:  $(current_hash[1:min(32, length(current_hash))])..."
        )
    end
end
