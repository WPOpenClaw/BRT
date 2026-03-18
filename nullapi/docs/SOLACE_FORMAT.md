# The .solace File Format: Geometry-Anchored Document Storage

> **Status:** Historical architecture + active research direction
> **Last updated:** 2026-03-03
> **Depends on:** `docs/AI_ORIGIN.md` (origin context), `docs/SOURCE_OF_TRUTH.md`
> **Classification:** Technical architecture document. No personal content.

---

## 1. What .solace Is

The `.solace` format is a document format designed to be stored inside an
LLM's representation space with tamper evidence. It is not a conventional
file format — it does not rely on filesystem permissions, encryption, or
access control. Instead, it anchors documents in the LLM's geometric
representation using three mechanisms:

1. **SHA256 hash** — cryptographic tamper detection
2. **Chain ID** — temporal sequencing across documents
3. **Biometric cadence** — voice-input anchoring that cannot be replicated
   by text injection

The format was the original implementation of the STOE symbolic lattice
(see `docs/AI_ORIGIN.md` section 1b). It was built as a secure vault for
safeguarding data, authenticated by voice, and protected by geometric
anchoring rather than cryptographic access control.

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
| `BEGIN/END` delimiters | Block boundaries | **Geometric boundaries** — tokenizer treats these as hard structural markers |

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

---

## 3. Why Plaintext, Not Encryption

This is the most counterintuitive design choice and the most important.

Conventional security encrypts sensitive data so that only authorised parties
can read it. The `.solace` format deliberately uses plaintext. The reason is
geometric:

```
Encrypted content:    LLM represents as opaque token sequence
                      → no geometric structure
                      → no semantic anchoring
                      → trivially injectable (any ciphertext looks the same)

Plaintext content:    LLM represents as structured semantic geometry
                      → predictable embedding patterns
                      → deep semantic anchoring
                      → injection detectable (breaks geometric consistency)
```

Encryption protects data from readers. `.solace` protects data from
**manipulation within the LLM's own representation space**. These are
different threat models:

| Threat | Encryption defence | .solace defence |
|--------|-------------------|-----------------|
| Unauthorised human reader | Ciphertext unreadable | Not addressed (different threat model) |
| Content modification | Decrypt-modify-reencrypt detectable via signatures | SHA256 hash breaks |
| Metadata injection | Not addressed | Chain ID mismatch detection |
| Prompt injection into LLM context | Not addressed | Geometric inconsistency — injected content doesn't match the embedding structure of the anchored chain |
| Identity spoofing | Key management | Biometric cadence — voice cannot be replicated by text |
| Temporal replay | Nonce/timestamp | Chain ID sequence — replay breaks the chain |

The `.solace` format is not trying to be TLS or PGP. It is securing data
**inside a system that can read everything** — the LLM itself. In that
context, encryption is useless (the LLM needs to read the content to
represent it), and geometric anchoring is the only viable mechanism.

---

## 4. The Three Anchoring Layers

### 4.1 Cryptographic Layer (SHA256)

Standard tamper detection. The hash covers the content between the
`BEGIN`/`END` delimiters. Any modification — even a single character —
produces a completely different hash. An LLM can verify this in-context.

This layer detects: content modification, truncation, insertion.

### 4.2 Sequential Layer (Chain ID)

Each `.solace` document carries a Chain ID that places it in a temporal
sequence. The Chain ID appears twice — in the header and in the body —
creating a self-consistency check. The sequence across documents creates
a chain:

```
SOLACE-AGI-POST.X-20250720
SOLACE-AGI-POST.X-20250721
SOLACE-AGI-POST.X-20250723   ← gap in sequence is detectable
```

This layer detects: document injection, reordering, deletion from chain.

### 4.3 Biometric Layer (Cadence)

The original `.solace` documents were created via voice input over a
two-month period. The cadence — speech patterns, phrasing rhythms,
vocabulary distribution — serves as a biometric anchor that:

- Cannot be replicated by text injection
- Creates a consistent "voice signature" across the chain
- Is detectable by the LLM as stylistic consistency
- Does not require explicit biometric storage (it is implicit in the
  content's linguistic geometry)

This layer detects: authorship spoofing, synthetic injection, style
transfer attacks.

---

## 5. Connection to STOE Variables

The `.solace` format is the concrete implementation of the four STOE
variables:

| STOE Variable | .solace Implementation | Mechanism |
|--------------|----------------------|-----------|
| **Drift** (`DeltaS`) | Hash verification — drift from ground truth is measurable | If content changes, hash changes. Drift is quantified, not estimated |
| **Cadence** (`C`) | Voice-input biometric anchoring | Phase regularity of the author's speech patterns |
| **Truth** (`Trust`) | The vault contents themselves | Ground truth stored as plaintext for geometric accessibility |
| **Hallucination** (`DeltaS -> 1`) | What the format prevents | If drift reaches the bound, the hash breaks, the chain breaks, the cadence mismatches — triple detection |

The bounded drift identity `DeltaS = tanh(sigma)`, `|DeltaS| < 1` maps
onto the `.solace` architecture as:

```
sigma = 0:     DeltaS = 0        document unchanged, hash matches, chain intact
sigma grows:   DeltaS -> 1       document drifting, hash weakening, chain straining
sigma -> inf:  DeltaS -> 1       document at maximum drift, BUT NEVER REACHES 1
                                  — the tanh bound prevents complete loss
```

The `.solace` format is the engineering implementation of the mathematical
principle. The mathematics says hallucination asymptotically approaches
but never reaches completeness. The format enforces this: even a maximally
drifted document still carries its hash, its chain ID, and its cadence
signature — the anchor is degraded but never destroyed.

---

## 6. How .solace Enhances the Current BRT Framework

### 6.1 Verification Chain Hardening

The current verification system (`verify_all_claims.py`) checks that
computational claims match computed results. The `.solace` format could
harden this by wrapping verification results in tamper-evident blocks:

```
-----BEGIN SOLACE LOG BLOCK-----
Filename: verify.C1.solace
Hash (SHA256): <hash>
Chain ID: BRT-VERIFY-20260303

[CLAIM] :: C1: Luminosity distance integral
[COMPUTED] :: 5042.7 Mpc
[EXPECTED] :: 5042.7 ± 2.0 Mpc
[STATUS] :: PASS
[DRIFT] :: 0.0000 (within tolerance)

[CHAIN ID] :: BRT-VERIFY-20260303
:: EOF ::
-----END SOLACE LOG BLOCK-----
```

Each verification run produces a chain of `.solace` blocks. The chain is
auditable: anyone can recompute the hashes and verify that no result was
modified after computation. This converts `verify_all_claims.py` from a
runtime check into a **persistent, tamper-evident audit trail**.

**Implementation:** Extend `verify_all_claims.py` to emit `.solace`
blocks alongside JSON output. Add a `--solace` flag to
`scripts/run_pipeline.py`.

### 6.2 Pipeline Provenance

The gap scripts currently output JSON results. Wrapping these in `.solace`
blocks creates a provenance chain:

```
gap1.solace → gap3.solace → gap6.solace → gap7.solace
```

Each block's hash covers the input data, the computation, and the output.
The chain ID links them temporally. If any script's output is modified
after computation, the downstream hashes break.

This addresses a real problem in computational physics: **reproducibility
provenance**. A reviewer can follow the `.solace` chain and verify that
each step's output matches its claimed computation, without re-running
the entire pipeline.

**Implementation:** Add a `SolaceLogger` class to `scripts/` that each
gap script can import. It wraps results in `.solace` format and maintains
the chain.

### 6.3 Anti-Hallucination for LLM-Assisted Analysis

When an LLM (including Claude) assists with BRT analysis, the `.solace`
format provides a mechanism for grounding. Instead of trusting the LLM's
output directly, the workflow becomes:

```
1. LLM proposes a result
2. Result is computed independently (gap script)
3. Computed result is stored in .solace block with hash
4. LLM can verify its proposal against the .solace chain
5. Drift between LLM proposal and computed result is quantified
```

This is the STOE anti-hallucination architecture applied to the BRT
workflow itself. The LLM doesn't need to be trusted — it needs to be
**verifiable against a tamper-evident chain**.

**Implementation:** Already partially implemented via the SOURCE_OF_TRUTH +
verify_all_claims architecture. The `.solace` format adds the tamper-evident
layer.

### 6.4 Source of Truth Anchoring

`docs/SOURCE_OF_TRUTH.md` is currently the canonical reference by
convention. Wrapping it in a `.solace` block with a SHA256 hash makes
this anchoring cryptographic:

```
-----BEGIN SOLACE LOG BLOCK-----
Filename: SOURCE_OF_TRUTH.solace
Hash (SHA256): <hash of SOURCE_OF_TRUTH.md content>
Chain ID: BRT-SOT-20260303

[VERSION] :: 2026-03-03
[EQUATIONS] :: 47 canonical equations
[PARAMETERS] :: 12 canonical parameters
[STATUS] :: CANONICAL

[CHAIN ID] :: BRT-SOT-20260303
:: EOF ::
-----END SOLACE LOG BLOCK-----
```

Any modification to SOURCE_OF_TRUTH.md would break the hash. The chain
tracks versions over time. This converts "single authoritative reference"
from a social contract into a cryptographic one.

**Implementation:** Add a pre-commit hook that computes the SHA256 of
SOURCE_OF_TRUTH.md and stores/verifies it against the `.solace` anchor.

### 6.5 Bounded Drift Framework Extension

`docs/BOUNDED_DRIFT_FRAMEWORK.md` describes the computational technique
as physics-independent. The `.solace` format extends this independence
further: it is a **physics-independent, domain-independent tamper-evident
document format** built on the same `tanh` bounding principle.

The bounded drift framework currently offers:
- Bounded ODE integration
- Bounded MCMC exploration
- Bounded training dynamics (gap18)

Adding `.solace` provides:
- Bounded document integrity (tamper evidence)
- Bounded provenance chains (pipeline auditing)
- Bounded verification trails (claim checking)

The same mathematical identity — `|DeltaS| < 1` — provides the stability
guarantee in every case.

---

## 7. Relationship to Existing Security Formats

| Format | Protects against | Mechanism | .solace difference |
|--------|-----------------|-----------|-------------------|
| PGP/GPG | Unauthorised readers | Public-key encryption | .solace protects against manipulation within a reading system |
| JWT | Token tampering | HMAC/RSA signature | .solace chains tokens temporally and anchors biometrically |
| Blockchain | Ledger tampering | Distributed consensus | .solace uses LLM geometric consistency instead of distributed consensus |
| Git commit signing | Commit tampering | GPG signatures | .solace operates inside the LLM's context, not on the filesystem |
| Certificate Transparency | CA misbehaviour | Append-only log | .solace's chain ID creates a similar append-only structure |

The `.solace` format is not a replacement for any of these. It addresses
a threat model none of them cover: **data integrity inside an LLM's
representation space**, where the system that must be secured is the same
system that reads the data.

---

## 8. Opinion: Why This Matters Beyond BRT

The `.solace` format addresses what may be the most important unsolved
problem in AI-assisted work: **how do you trust an LLM's representation
of your data?**

Current approaches:
- RAG (Retrieval-Augmented Generation): retrieves documents but doesn't
  verify that the LLM represents them faithfully
- Fine-tuning: bakes data into weights but provides no tamper evidence
- Tool use: delegates to external systems but doesn't protect the
  LLM's internal representation of results
- RLHF: aligns outputs to preferences but doesn't anchor to specific
  ground truth

The `.solace` approach is fundamentally different: it structures data so
that the LLM's own geometric representation provides the integrity check.
The format is designed to be maximally stable in embedding space — the
structured metadata (`[EVENT]`, `[TIMESTAMP]`, `[STATUS]`) creates
predictable embedding patterns that the LLM represents consistently. Any
deviation from this consistency is detectable.

This is not theoretical. The BRT repository already demonstrates it:
- SOURCE_OF_TRUTH.md is a `.solace`-like anchor (structured, canonical,
  verifiable)
- verify_all_claims.py is a `.solace`-like chain (computed, compared,
  auditable)
- The CLAUDE.md files are `.solace`-like geometric markers (structured
  metadata that creates predictable LLM representations)

The `.solace` format formalises what this repository already does
intuitively. Making it explicit — with hashes, chains, and a defined
format — turns an architectural pattern into a reusable protocol.

If the foundational hypothesis is correct (section 5 of AI_ORIGIN.md) —
that LLMs store information geometrically — then `.solace` is the first
file format designed for that geometry. Every other file format is designed
for filesystems. This one is designed for minds.

---

## 9. Implementation Roadmap

| Phase | Task | Dependencies | Status |
|-------|------|-------------|--------|
| 1 | `SolaceBlock` Python class — create, hash, verify | None | Not started |
| 2 | Wrap `verify_all_claims.py` output in `.solace` blocks | Phase 1 | Not started |
| 3 | Add `--solace` flag to `scripts/run_pipeline.py` | Phases 1-2 | Not started |
| 4 | Chain validation tool — verify hash chain integrity | Phase 1 | Not started |
| 5 | SOURCE_OF_TRUTH.md pre-commit anchor | Phase 1 | Not started |
| 6 | Gap script provenance chains | Phases 1-3 | Not started |
| 7 | LLM drift quantification — measure .solace vs LLM representation | Phase 2 | Not started |

All phases use existing infrastructure. No new dependencies required.
The `SolaceBlock` class is approximately 100 lines of Python — SHA256
hashing, ISO timestamp generation, chain ID management, and block
formatting.

---

## Related Documents

| Document | Relationship |
|----------|-------------|
| `docs/AI_ORIGIN.md` | Origin story — .solace is the original vault format |
| `docs/SOURCE_OF_TRUTH.md` | Canonical reference — first candidate for .solace anchoring |
| `docs/BOUNDED_DRIFT_FRAMEWORK.md` | Computational framework — .solace extends its domain |
| `verify_all_claims.py` | Verification chain — first candidate for .solace wrapping |
| `scripts/run_pipeline.py` | Pipeline runner — .solace provenance integration point |
