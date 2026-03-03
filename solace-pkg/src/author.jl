# author.jl — SolaceAuthorAnchor: tamper-evident author identity via ORCID

using Dates: now, UTC, @dateformat_str

"""
    SolaceAuthorAnchor

Anchors an author's identity using ORCID for tamper-evident provenance.

# Fields
- `orcid::String` — ORCID identifier (e.g. "0000-0002-1234-5678")
- `name::String` — author's name as registered on ORCID
- `github::Union{String, Nothing}` — GitHub username (optional)
- `anchor_dir::Union{String, Nothing}` — directory for anchor files
"""
struct SolaceAuthorAnchor
    orcid::String
    name::String
    github::Union{String, Nothing}
    anchor_dir::Union{String, Nothing}
end

"""
    SolaceAuthorAnchor(orcid, name; github=nothing, anchor_dir=nothing)

Create an author identity anchor.
"""
function SolaceAuthorAnchor(orcid::AbstractString, name::AbstractString;
                            github::Union{AbstractString, Nothing}=nothing,
                            anchor_dir::Union{AbstractString, Nothing}=nothing)
    return SolaceAuthorAnchor(
        String(orcid), String(name),
        github === nothing ? nothing : String(github),
        anchor_dir === nothing ? nothing : abspath(anchor_dir),
    )
end

"""
    orcid_uri(a::SolaceAuthorAnchor) -> String

Full ORCID URI.
"""
orcid_uri(a::SolaceAuthorAnchor)::String = "https://orcid.org/$(a.orcid)"

"""
    _resolve_author_dir(a::SolaceAuthorAnchor) -> String

Resolve anchor directory. Falls back to current working directory.
"""
function _resolve_author_dir(a::SolaceAuthorAnchor)::String
    if a.anchor_dir !== nothing
        return a.anchor_dir
    end
    return pwd()
end

"""
    author_anchor_path(a::SolaceAuthorAnchor) -> String

Path to the `.solace` author anchor file.
"""
author_anchor_path(a::SolaceAuthorAnchor)::String =
    joinpath(_resolve_author_dir(a), "AUTHOR.anchor.solace")

"""
    author_anchor_json_path(a::SolaceAuthorAnchor) -> String

Path to the `.json` author anchor metadata file.
"""
author_anchor_json_path(a::SolaceAuthorAnchor)::String =
    joinpath(_resolve_author_dir(a), "AUTHOR.anchor.json")

"""
    identity_hash(a::SolaceAuthorAnchor) -> String

Compute SHA256 of the identity string: "ORCID:name[:github]".
"""
function identity_hash(a::SolaceAuthorAnchor)::String
    identity_str = "$(a.orcid):$(a.name)"
    if a.github !== nothing
        identity_str *= ":$(a.github)"
    end
    return solace_sha256(identity_str)
end

"""
    create_author_anchor(a::SolaceAuthorAnchor) -> SolaceBlock

Create the author identity anchor. Writes both `.solace` and `.json` files.
"""
function create_author_anchor(a::SolaceAuthorAnchor)::SolaceBlock
    id_hash = identity_hash(a)

    fields = OrderedDict{String,String}(
        "EVENT"           => "AUTHOR_ANCHOR_CREATED",
        "AUTHOR"          => a.name,
        "ORCID"           => a.orcid,
        "ORCID_URI"       => orcid_uri(a),
        "AUTHOR_VERIFIED" => "ORCID_PUBLIC_RECORD",
        "IDENTITY_HASH"   => id_hash,
        "STATUS"          => "ANCHORED",
        "NOTE"            => "Tamper-evident author identity anchor. Verify at $(orcid_uri(a))",
    )
    if a.github !== nothing
        fields["AUTHOR_GITHUB"] = a.github
    end

    block = SolaceBlock(
        "AUTHOR.anchor.solace",
        "AUTHOR-$(a.orcid)-$(Dates.format(now(UTC), dateformat"yyyymmdd"))";
        fields=fields,
    )

    dir = _resolve_author_dir(a)
    mkpath(dir)
    open(author_anchor_path(a), "w") do f
        write(f, render(block))
    end

    data = to_dict(block)
    data["orcid"] = a.orcid
    data["orcid_uri"] = orcid_uri(a)
    data["author"] = a.name
    data["github"] = a.github
    data["identity_hash"] = id_hash
    open(author_anchor_json_path(a), "w") do f
        JSON3.pretty(f, data)
    end

    return block
end

"""
    verify_author_anchor(a::SolaceAuthorAnchor) -> (Bool, String)

Verify the author anchor exists and identity hash matches.
Returns `(is_valid, details)`.
"""
function verify_author_anchor(a::SolaceAuthorAnchor)::Tuple{Bool, String}
    jp = author_anchor_json_path(a)
    if !isfile(jp)
        return (false, "No author anchor file found")
    end

    anchor_data = JSON3.read(read(jp, String), Dict{String,Any})
    stored_hash = get(anchor_data, "identity_hash", nothing)
    if stored_hash === nothing
        return (false, "Author anchor missing identity_hash")
    end

    current_hash = identity_hash(a)

    if current_hash == stored_hash
        return (true, "MATCH — Author identity verified: $(a.name) (ORCID: $(a.orcid))")
    else
        return (false,
            "IDENTITY MISMATCH — author anchor has been tampered with\n" *
            "  Stored hash:  $(stored_hash[1:min(32, length(stored_hash))])...\n" *
            "  Current hash: $(current_hash[1:min(32, length(current_hash))])..."
        )
    end
end

"""
    author_fields(a::SolaceAuthorAnchor) -> OrderedDict{String,String}

Return author fields for embedding in other `.solace` blocks.
Use this to stamp verification chains with author identity.
"""
function author_fields(a::SolaceAuthorAnchor)::OrderedDict{String,String}
    fields = OrderedDict{String,String}(
        "AUTHOR"   => a.name,
        "ORCID"    => a.orcid,
        "ORCID_URI" => orcid_uri(a),
    )
    if a.github !== nothing
        fields["AUTHOR_GITHUB"] = a.github
    end
    return fields
end
