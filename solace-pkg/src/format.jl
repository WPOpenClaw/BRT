# format.jl — Constants and format specification for .solace files

"""
    KNOWN_FIELDS

Canonical field ordering for .solace block bodies. Fields are rendered in this
order; any fields not in this list are appended at the end.
"""
const KNOWN_FIELDS = [
    "INFO", "EVENT", "TIMESTAMP", "DESCRIPTION",
    "CLAIM", "COMPUTED", "EXPECTED", "TOLERANCE",
    "STATUS", "DRIFT", "DETAIL",
    "ARXIV_ID", "ARXIV_VERSION", "ARXIV_TITLE", "ARXIV_PUBLISHED",
    "AUTHOR", "ORCID", "ORCID_URI", "AUTHOR_GITHUB", "AUTHOR_VERIFIED",
    "COMPRESSION RESPONSE", "KEY INSIGHT", "RECOMMENDATION",
    "CHAIN ID", "PROTOCOL", "NOTE",
]

const BLOCK_BEGIN = "-----BEGIN SOLACE LOG BLOCK-----"
const BLOCK_END   = "-----END SOLACE LOG BLOCK-----"
const BLOCK_EOF   = ":: EOF ::"
const HASH_PLACEHOLDER = "{hash}"
