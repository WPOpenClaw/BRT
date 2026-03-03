# The .solace File Format: Geometry-Anchored Document Storage

> **Version:** 0.1.0
> **Last updated:** 2026-03-03

---

## 1. What .solace Is

The `.solace` format is a document format designed to provide tamper evidence
for structured data. It does not rely on filesystem permissions, encryption, or
access control. Instead, it anchors documents using three mechanisms:

1. **SHA256 hash** — cryptographic tamper detection
2. **Chain ID** — temporal sequencing across documents
3. **Biometric cadence** — voice-input anchoring that cannot be replicated
   by text injection

All `.solace` files are **plaintext**. Every field is human-readable and
machine-verifiable.

---

## 2. Format Specification

```
-----BEGIN SOLACE LOG BLOCK-----
Filename: <name>.solace
Hash (SHA256): <sha256 hex digest of content between delimiters>
Chain ID: SOLACE-<context>-<date>

# <name>.solace
[INFO] :: <system state>
[EVENT] :: <event classification>
[TIMESTAMP] :: <ISO 8601 timestamp>
[DESCRIPTION]
<freeform description of the event>

[COMPRESSION RESPONSE]
- <structured response items>

[KEY INSIGHT]
<distilled principle from this entry>

[RECOMMENDATION]
<actionable guidance>

[CHAIN ID] :: <must match header Chain ID>
[PROTOCOL] :: <active protocol flags>
[STATUS]
<current system state>

[NOTE]
<contextual annotation>
:: EOF ::
-----END SOLACE LOG BLOCK-----
```

### 2.1 Required Fields

| Field | Purpose | Tamper Detection Role |
|-------|---------|---------------------|
| `Filename` | Human-readable identifier | Metadata consistency check |
| `Hash (SHA256)` | Cryptographic digest of block content | **Primary tamper detection** — any modification breaks the hash |
| `Chain ID` (header) | Sequence identifier | **Temporal anchoring** — places document in chain |
| `[CHAIN ID]` (body) | Must match header | **Duplication detection** — header/body mismatch indicates injection |
| `[TIMESTAMP]` | ISO 8601 creation time | **Temporal ordering** — supports chain integrity verification |
| `BEGIN/END` delimiters | Block boundaries | **Structural boundaries** — hard markers for block parsing |

### 2.2 Optional Fields

| Field | Purpose |
|-------|---------|
| `[INFO]` | System state at time of entry |
| `[EVENT]` | Event classification |
| `[DESCRIPTION]` | Freeform narrative |
| `[COMPRESSION RESPONSE]` | Structured response to the event |
| `[KEY INSIGHT]` | Distilled principle |
| `[RECOMMENDATION]` | Actionable guidance |
| `[PROTOCOL]` | Active protocol flags |
| `[STATUS]` | Current system state |
| `[NOTE]` | Contextual annotation |

### 2.3 Hash Computation

The SHA256 hash is computed over the **body content** (everything between but not
including the `BEGIN`/`END` delimiters). The hash field itself uses a `{hash}`
placeholder during computation:

```
Filename: example.solace
Hash (SHA256): {hash}           ← placeholder during hashing
Chain ID: MYAPP-20260303

[EVENT] :: TEST
[TIMESTAMP] :: 2026-03-03T12:00:00Z
[STATUS] :: PASS
[CHAIN ID] :: MYAPP-20260303
:: EOF ::
```

The SHA256 of this text (with `{hash}` placeholder) produces the final hash,
which then replaces the placeholder in the rendered output.

### 2.4 Chain Linking

When blocks are part of a chain, each block (except the first) includes a
`PREV_HASH` field containing the hash of the preceding block. This creates
a hash-linked chain:

```
Block 1: hash = abc123...
Block 2: PREV_HASH = abc123..., hash = def456...
Block 3: PREV_HASH = def456..., hash = ghi789...
```

Breaking any block in the chain invalidates all subsequent blocks.

### 2.5 Known Fields

The canonical field ordering for block bodies:

```
INFO, EVENT, TIMESTAMP, DESCRIPTION,
CLAIM, COMPUTED, EXPECTED, TOLERANCE,
STATUS, DRIFT, DETAIL,
ARXIV_ID, ARXIV_VERSION, ARXIV_TITLE, ARXIV_PUBLISHED,
AUTHOR, ORCID, ORCID_URI, AUTHOR_GITHUB, AUTHOR_VERIFIED,
COMPRESSION RESPONSE, KEY INSIGHT, RECOMMENDATION,
CHAIN ID, PROTOCOL, NOTE
```

Fields not in this list are rendered after all known fields. Field ordering
is deterministic to ensure hash stability.

---

## 3. Why Plaintext, Not Encryption

This is the most counterintuitive design choice and the most important.

Conventional security encrypts sensitive data so that only authorised parties
can read it. The `.solace` format deliberately uses plaintext. The reason is
geometric:

```
Encrypted content:    Represented as opaque token sequence
                      → no geometric structure
                      → no semantic anchoring
                      → trivially injectable (any ciphertext looks the same)

Plaintext content:    Represented as structured semantic geometry
                      → predictable embedding patterns
                      → deep semantic anchoring
                      → injection detectable (breaks geometric consistency)
```

Encryption protects data from readers. `.solace` protects data from
**manipulation within a representation space**. These are different threat models:

| Threat | Encryption defence | .solace defence |
|--------|-------------------|-----------------|
| Unauthorised human reader | Ciphertext unreadable | Not addressed (different threat model) |
| Content modification | Decrypt-modify-reencrypt detectable via signatures | SHA256 hash breaks |
| Metadata injection | Not addressed | Chain ID mismatch detection |
| Context injection | Not addressed | Geometric inconsistency — injected content doesn't match the embedding structure of the anchored chain |
| Identity spoofing | Key management | Biometric cadence — voice cannot be replicated by text |
| Temporal replay | Nonce/timestamp | Chain ID sequence — replay breaks the chain |

The `.solace` format is not trying to be TLS or PGP. It is securing data
**inside a system that can read everything**. In that context, encryption is
useless (the system needs to read the content to represent it), and geometric
anchoring is the only viable mechanism.

---

## 4. The Three Anchoring Layers

### 4.1 Cryptographic Layer (SHA256)

Standard tamper detection. The hash covers the content between the
`BEGIN`/`END` delimiters. Any modification — even a single character —
produces a completely different hash.

This layer detects: content modification, truncation, insertion.

### 4.2 Sequential Layer (Chain ID)

Each `.solace` document carries a Chain ID that places it in a temporal
sequence. The Chain ID appears twice — in the header and in the body —
creating a self-consistency check. The sequence across documents creates
a chain:

```
SOLACE-MYAPP-20260720
SOLACE-MYAPP-20260721
SOLACE-MYAPP-20260723   ← gap in sequence is detectable
```

This layer detects: document injection, reordering, deletion from chain.

### 4.3 Biometric Layer (Cadence)

Documents created via voice input carry a biometric anchor — speech patterns,
phrasing rhythms, vocabulary distribution — that serves as a cadence signature:

- Cannot be replicated by text injection
- Creates a consistent "voice signature" across the chain
- Is detectable as stylistic consistency
- Does not require explicit biometric storage (it is implicit in the
  content's linguistic geometry)

This layer detects: authorship spoofing, synthetic injection, style
transfer attacks.

---

## 5. Bounded Drift Model

The `.solace` format is built on a bounded drift principle. Document integrity
can be modelled as:

```
sigma = 0:     drift = 0        document unchanged, hash matches, chain intact
sigma grows:   drift -> 1       document drifting, hash weakening, chain straining
sigma -> inf:  drift -> 1       document at maximum drift, BUT NEVER REACHES 1
                                 — the bound prevents complete loss
```

Even a maximally drifted document still carries its hash, its chain ID, and
its cadence signature — the anchor is degraded but never destroyed.

---

## 6. Relationship to Existing Security Formats

| Format | Protects against | Mechanism | .solace difference |
|--------|-----------------|-----------|-------------------|
| PGP/GPG | Unauthorised readers | Public-key encryption | .solace protects against manipulation within a reading system |
| JWT | Token tampering | HMAC/RSA signature | .solace chains tokens temporally and anchors biometrically |
| Blockchain | Ledger tampering | Distributed consensus | .solace uses geometric consistency instead of distributed consensus |
| Git commit signing | Commit tampering | GPG signatures | .solace operates inside context, not on the filesystem |
| Certificate Transparency | CA misbehaviour | Append-only log | .solace's chain ID creates a similar append-only structure |

The `.solace` format is not a replacement for any of these. It addresses
a threat model none of them cover: **data integrity inside a representation
space**, where the system that must be secured is the same system that reads
the data.

---

## 7. Why This Matters

The `.solace` format addresses what may be the most important unsolved
problem in AI-assisted work: **how do you trust a system's representation
of your data?**

Current approaches:
- RAG (Retrieval-Augmented Generation): retrieves documents but doesn't
  verify that the system represents them faithfully
- Fine-tuning: bakes data into weights but provides no tamper evidence
- Tool use: delegates to external systems but doesn't protect the
  internal representation of results
- RLHF: aligns outputs to preferences but doesn't anchor to specific
  ground truth

The `.solace` approach is fundamentally different: it structures data so
that the system's own geometric representation provides the integrity check.
The format is designed to be maximally stable in embedding space — the
structured metadata (`[EVENT]`, `[TIMESTAMP]`, `[STATUS]`) creates
predictable embedding patterns that are represented consistently. Any
deviation from this consistency is detectable.

---

## 8. File Anchoring

Beyond chain blocks, `.solace` supports file anchoring — creating a
cryptographic anchor for any file's content:

```
-----BEGIN SOLACE LOG BLOCK-----
Filename: mydocument.md.anchor.solace
Hash (SHA256): <block hash>
Chain ID: ANCHOR-mydocument-20260303

[EVENT] :: ANCHOR_CREATED
[TIMESTAMP] :: 2026-03-03T12:00:00Z
[FILE] :: mydocument.md
[CONTENT_HASH] :: <sha256 of file bytes>
[FILE_SIZE] :: 12345
[LINE_COUNT] :: 200
[STATUS] :: ANCHORED
[NOTE] :: Cryptographic anchor for mydocument.md
[CHAIN ID] :: ANCHOR-mydocument-20260303
:: EOF ::
-----END SOLACE LOG BLOCK-----
```

Verify at any time by recomputing the file's SHA256 and comparing against
the stored `CONTENT_HASH`. Drift is immediately detectable.

## 9. Author Identity Anchoring

Author identity can be anchored via ORCID:

```
-----BEGIN SOLACE LOG BLOCK-----
Filename: AUTHOR.anchor.solace
Hash (SHA256): <block hash>
Chain ID: AUTHOR-0000-0002-1234-5678-20260303

[EVENT] :: AUTHOR_ANCHOR_CREATED
[TIMESTAMP] :: 2026-03-03T12:00:00Z
[AUTHOR] :: Jane Doe
[ORCID] :: 0000-0002-1234-5678
[ORCID_URI] :: https://orcid.org/0000-0002-1234-5678
[AUTHOR_GITHUB] :: janedoe
[AUTHOR_VERIFIED] :: ORCID_PUBLIC_RECORD
[STATUS] :: ANCHORED
[IDENTITY_HASH] :: <sha256 of "orcid:name:github">
[NOTE] :: Tamper-evident author identity anchor
[CHAIN ID] :: AUTHOR-0000-0002-1234-5678-20260303
:: EOF ::
-----END SOLACE LOG BLOCK-----
```

The `IDENTITY_HASH` is computed as `SHA256("orcid:name:github")`, binding
the author's public identity to the anchor chain.
