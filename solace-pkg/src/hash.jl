# hash.jl — SHA256 utilities

using SHA: sha256

"""
    solace_sha256(data::AbstractString) -> String

Compute the SHA256 hex digest of a UTF-8 string.
"""
function solace_sha256(data::AbstractString)::String
    return bytes2hex(sha256(Vector{UInt8}(codeunits(data))))
end

"""
    solace_sha256_bytes(data::Vector{UInt8}) -> String

Compute the SHA256 hex digest of raw bytes.
"""
function solace_sha256_bytes(data::Vector{UInt8})::String
    return bytes2hex(sha256(data))
end
