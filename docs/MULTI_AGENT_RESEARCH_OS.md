# Multi-Agent Research OS — Architecture Plan

> **Status:** DRAFT — Architecture proposal
> **Date:** 2026-03-10
> **Depends on:** `docs/UNIVERSAL_TRUTH_LIBRARY_PLAN.md`, `docs/BRIDGE_ARCHITECTURE.md`, `openclaw-plugin/`
> **Foundation:** 470+ anchored constants, 309 drift-zero checks, 26 domains, 9 verification substrates

---

## 0. Executive Summary

BRT has proven that scientific knowledge can be compressed into SHA-anchored, drift-zero verified glyphs. The next step is to scale this from a single-operator pipeline to a **distributed, multi-agent research operating system** where discipline-specific agents read from a shared truth library, produce verified results, and maintain cryptographic consistency across all domains.

This document describes the five-layer architecture and adds implementation-specific suggestions grounded in what already exists in the BRT codebase.

---

## 1. Layer 1 — The Universal Truth Library (Read-Only Backbone)

### What it is

The compressed, SHA-anchored knowledge substrate that every agent queries. No agent "learns" physics — it queries verified glyphs.

### What already exists

| Component | Location | Status |
|-----------|----------|--------|
| 470+ anchored constants | 26 `absorb_*.py` scripts | drift-zero verified |
| SOLACE tamper-evident chains | `scripts/solace.py` | Operational |
| Reconciliation engine | `scripts/reconcile_sot.py` | 309/309 checks passing |
| Source of Truth | `docs/SOURCE_OF_TRUTH.md` | Canonical reference |
| Symbolic integrity gate | `scripts/verify_symbolic_integrity.py` | CI-ready, <1s |

### Guarantees

- **No drift:** Every value checked against NIST/CODATA/AME/Planck anchors
- **No hallucination:** Every derivation is computation, not retrieval
- **No contradictions:** Cross-domain constants (h, c, k_B, G) enforced identical
- **No forgotten constraints:** SOLACE chains make omission detectable
- **No re-derivation:** Results cached as JSON + solace, queryable by any agent

### Suggestions for Layer 1

**S1.1 — Formalize the glyph query API.**
The Express API at `:3001` already serves `/api/results`. Extend it with:

```
GET /api/truth/{domain}           → all anchors for a domain
GET /api/truth/{domain}/{symbol}  → single anchored value + provenance
GET /api/truth/shared/{constant}  → cross-domain constant (e.g., k_B)
POST /api/truth/verify            → verify a claimed value against library
```

This becomes the single interface every agent uses. No agent reads files directly — all access goes through the API, which enforces SOLACE verification on every response.

**S1.2 — Version the truth library with content-addressable hashes.**
Each domain's anchor set gets a Merkle root. The library itself gets a root-of-roots. Any mutation to any anchor changes the global root, making drift instantly detectable across all agents.

```
truth_library_root = SHA256(
  domain_1_merkle_root || domain_2_merkle_root || ... || domain_26_merkle_root
)
```

**S1.3 — Separate "established" from "derived-by-BRT" anchors.**
The library should tag each value with its epistemic status:
- `NIST` — externally anchored, no BRT involvement
- `DERIVED` — computed from BRT with zero free parameters
- `PHENOMENOLOGICAL` — BRT result with fitted parameters
- `EXPLORATORY` — provisional, not yet cross-verified

This prevents agents from treating a phenomenological coupling constant the same as the speed of light.

---

## 2. Layer 2 — Discipline-Specific Agents

### Agent roster

| Agent | Domain scope | Existing infrastructure |
|-------|-------------|------------------------|
| **Physics** | GR, QFT, BRT cosmology, EPRL | gap1-18, gap21-24, gap29, gap41-43 |
| **Chemistry** | Periodic table, Pascal windows, block capacities | gap44-45, gap52-53, absorb_physical_chemistry, absorb_organic_chemistry |
| **Mathematics** | Combinatorics, representation theory, topology | gap32-39, gap51, gap55-56 |
| **Biology** | Genetic code, symmetry, information theory | gap54, absorb_molecular_biology, absorb_ecology |
| **Cosmology** | SNe, BAO, CMB, dark energy | gap1-7, gap19, gap29, absorb_cosmology, absorb_astrophysics |
| **Computation** | Gap scripts, symbolic integrity, hashing, pipeline | scripts/, SOLACE, CI |
| **SETI/Astrobiology** | Drake, Fermi, habitability | gap47-48e |

### Each agent's lifecycle

```
1. QUERY  — read truth library via API
2. DERIVE — run domain-specific computation (gap script or new)
3. VERIFY — check result against anchors + cross-domain constraints
4. ANCHOR — produce JSON output + SOLACE chain
5. COMMIT — only if integrity passes (pre-commit hook)
```

### Suggestions for Layer 2

**S2.1 — Agent = OpenClaw skill + truth library read access.**
The `openclaw-plugin/` already registers 7 tools. Each discipline agent becomes a new OpenClaw skill directory under `openclaw-plugin/skills/`:

```
openclaw-plugin/skills/
  brt/SKILL.md          ← existing
  physics/SKILL.md      ← new: GR, QFT, EPRL tools
  chemistry/SKILL.md    ← new: periodic table, Pascal windows
  mathematics/SKILL.md  ← new: combinatorics, Lie algebra
  biology/SKILL.md      ← new: genetic code, ecology
  cosmology/SKILL.md    ← new: SNe fitting, BAO, CMB
  computation/SKILL.md  ← new: pipeline, CI, hashing
```

Each SKILL.md defines what the agent knows, what tools it can call, and what truth-library domains it reads from.

**S2.2 — Agent isolation via subprocess + restricted filesystem.**
Each agent runs in its own process. It can:
- READ: truth library API (any domain)
- WRITE: only its own output directory (`results/{agent}/`)
- EXECUTE: only gap scripts in its domain
- COMMIT: only through the orchestrator (Layer 3)

This prevents a biology agent from accidentally modifying a physics anchor.

**S2.3 — Agent test suites mirror gap script test suites.**
Each agent has a test suite that:
- Verifies it can reproduce known results from its domain
- Checks that cross-domain constants match the truth library
- Confirms SOLACE chain integrity for any new results
- Runs in <60 seconds (lightweight verification, not full pipeline)

**S2.4 — Model-agnostic agent execution.**
The bridge architecture already supports Claude, Ollama, OpenAI, Gemini, Grok, and Mistral. Each discipline agent should be model-agnostic — the same skill definition works regardless of which LLM backend executes it. The truth library provides the ground truth, not the model's weights.

---

## 3. Layer 3 — The Orchestrator/Librarian Agent

### Three responsibilities

#### A. Routing

The orchestrator maps incoming queries to the right agent(s):

| Query pattern | Routes to |
|--------------|-----------|
| "What is the curvature correction at z=0.5?" | Physics + Cosmology |
| "Why are there 118 elements?" | Mathematics + Chemistry |
| "Derive 1/α = 137 from Pascal" | Mathematics + Physics |
| "How does the genetic code relate to d=4?" | Biology + Mathematics |
| "Run the light pipeline" | Computation |
| "Is the Drake equation consistent with gap47?" | SETI + Cosmology |

Multi-agent queries are fanned out in parallel; results are merged and cross-checked before returning.

#### B. Consistency enforcement

When two agents touch the same glyph:
1. Compare SHA hashes — must match
2. If mismatch: flag as **CONFLICT**, do not merge
3. Run `reconcile_sot.py` to determine which value is correct
4. The correct value (per SOT) wins; the other agent must update

This is exactly how git merge conflicts work, but for scientific constants.

#### C. Global truth library maintenance

The orchestrator:
- Merges verified new results into the truth library
- Updates the Merkle root after each merge
- Runs `verify_symbolic_integrity.py` before and after
- Maintains a changelog of all library mutations
- Produces a daily digest of what changed and why

### Suggestions for Layer 3

**S3.1 — Implement the orchestrator as an OpenClaw meta-skill.**
The orchestrator is not a separate system — it's the top-level OpenClaw gateway skill that dispatches to sub-skills. This leverages the existing gateway at `:18789`.

**S3.2 — Add a "conflict resolution protocol" to the truth library API.**

```
POST /api/truth/propose
  body: { domain, symbol, value, derivation_hash, agent_id }
  → returns: { status: "accepted" | "conflict", details }
```

Proposals are staged (like git staging). The orchestrator reviews staged proposals, runs cross-domain checks, and commits or rejects.

**S3.3 — Build a query decomposition engine.**
Complex queries like "derive all coupling constants from d=4 Pascal uniqueness" should be decomposed into:
1. Mathematics agent: verify Pascal identity at d=4
2. Physics agent: map Pascal coefficients to coupling constants
3. Computation agent: run gap55 + gap56 and verify 38/38 tests pass
4. Orchestrator: merge results, check consistency, return unified answer

The decomposition rules can be expressed as a simple graph:

```python
QUERY_GRAPH = {
    "coupling_constants": ["mathematics.pascal_d4", "physics.coupling_map", "computation.gap55_56"],
    "periodic_table":     ["mathematics.pascal_d4", "chemistry.block_structure", "computation.gap44_45"],
    "genetic_code":       ["mathematics.pascal_d4", "biology.codon_mapping", "computation.gap54"],
}
```

**S3.4 — Orchestrator logging = audit trail.**
Every orchestrator action is logged as a SOLACE-anchored event:

```json
{
  "timestamp": "2026-03-10T14:30:00Z",
  "action": "merge",
  "agent": "physics",
  "domain": "coupling_constants",
  "symbol": "alpha_em_inverse",
  "value": 137,
  "derivation_hash": "sha256:abc123...",
  "truth_library_root_before": "sha256:def456...",
  "truth_library_root_after": "sha256:ghi789..."
}
```

---

## 4. Layer 4 — SHA Anchors + Git Diff = Cross-Discipline Integrity

### The scientific immune system

Every result in the system is:
- **Compressed** — geometric glyphs, not prose
- **Hashed** — SHA256 content hash
- **Diff-checked** — git-tracked, any change produces a visible diff
- **Symbolically verified** — `verify_symbolic_integrity.py` catches drift

### How it works across agents

```
Physics agent updates curvature identity
  → SHA of curvature glyph changes
  → Merkle root of physics domain changes
  → Global truth library root changes
  → All agents see the root change on next query
  → Mathematics agent re-verifies its curvature-dependent results
  → If mismatch: CONFLICT flagged
  → If consistent: new root accepted
```

### What this prevents

| Failure mode | Detection mechanism |
|-------------|-------------------|
| Silent errors | SHA mismatch on affected glyphs |
| Conceptual drift | Merkle root change triggers re-verification |
| Hallucinated "new physics" | No NIST/CODATA anchor → rejected at proposal stage |
| Accidental contradictions | Cross-domain constant check fails |
| Tampering | SOLACE chain broken → entire branch quarantined |
| Stale results | Version counter on each glyph; orchestrator enforces freshness |

### Suggestions for Layer 4

**S4.1 — Implement glyph versioning.**
Each glyph gets a monotonic version counter. When an agent queries a glyph, it gets the version. When it submits a result derived from that glyph, it includes the version it used. If the glyph has been updated since, the orchestrator flags the result as potentially stale and requests re-derivation.

**S4.2 — Build a dependency graph.**
Not all glyphs are independent. If `alpha_em_inverse = 137` changes (it won't — it's NIST-anchored), everything downstream must be re-verified. The dependency graph makes this automatic:

```
alpha_em_inverse (NIST)
  ├── gap52: Higgs VEV derivation
  ├── gap53: substrate #10 verification
  ├── gap55: coupling constant ratios
  └── gap56: dual Pascal uniqueness
```

**S4.3 — "Canary" constants for integrity monitoring.**
Designate a small set of constants that are shared across many domains (h, c, k_B, G, alpha). Run a lightweight check of these canary constants on every agent query. If any canary drifts, halt all agents and investigate.

---

## 5. Layer 5 — The Research OS

### What BRT has already demonstrated

| Capability | Evidence |
|-----------|---------|
| Self-correction | 14 self-corrections caught during absorption (see UTL plan) |
| Non-hallucination | 309/309 drift-zero checks; computation IS verification |
| Algebraic uniqueness proofs | tanh UNIQUE (gap37), Poincare UNIQUE (gap37) |
| Dimension-forced constraints | Z=118 at d=4 (gap51), 1/alpha=137 at d=4 (gap56) |
| Cross-verified derivations | 9 substrate agreement |
| Reproducible scripts | 88 self-contained Python files |
| Symbolic integrity checks | <1s CI gate |
| Multi-provider execution | OpenClaw bridge to 6+ LLM providers |

### What scaling to multi-agent adds

| New capability | Mechanism |
|---------------|----------|
| **Parallel research** | Multiple agents explore different domains simultaneously |
| **Cross-domain discovery** | Orchestrator detects when independently-derived results converge |
| **Automated gap-filling** | Agent identifies missing anchors in its domain and requests absorption |
| **Real-time verification** | Every agent result is verified before it enters the library |
| **Model-redundant verification** | Same derivation run on multiple LLM backends; results must agree |
| **Community contribution** | External researchers submit domain anchor sets; framework validates automatically |

### Suggestions for Layer 5

**S5.1 — Define the "new gap script" protocol.**
When an agent discovers a relationship that isn't yet captured in a gap script:

1. Agent proposes a hypothesis as a structured JSON document
2. Orchestrator checks: does this contradict any existing glyph?
3. If no contradiction: agent writes a self-contained gap script
4. Script runs and produces verifiable output
5. `verify_symbolic_integrity.py` is extended to cover the new script
6. If all tests pass: merged into truth library
7. If any test fails: quarantined for human review

**S5.2 — Build a "discovery detector."**
The orchestrator should watch for patterns like:
- Two agents independently deriving the same constant → potential new law
- An agent consistently getting a value ~1% off from NIST → potential correction or new physics
- A glyph appearing in 3+ unrelated domains → potential universality

This is where BRT's "geometric implications, not training data" principle becomes operational at scale.

**S5.3 — Implement tiered autonomy.**
Not all agent actions should require the same level of oversight:

| Action | Autonomy level |
|--------|---------------|
| Query truth library | Fully autonomous |
| Run existing gap script | Fully autonomous |
| Propose new glyph matching existing pattern | Auto-verify, human notified |
| Propose new gap script | Human approval required |
| Modify existing anchor | Human approval + 2-agent cross-verification |
| Modify DERIVED status | Blocked — requires formal proof review |

**S5.4 — Plan the migration path from current architecture.**
The system doesn't need to be built all at once. A phased approach:

| Phase | Deliverable | Builds on |
|-------|------------|-----------|
| **Phase A** | Truth library API (`/api/truth/`) | Existing Express API + absorb scripts |
| **Phase B** | First discipline agent (Physics) as OpenClaw skill | Existing BRT skill + gap scripts |
| **Phase C** | Second agent (Mathematics) + orchestrator routing | Phase A + B |
| **Phase D** | Merkle root + glyph versioning | Phase A |
| **Phase E** | Full agent roster + dependency graph | Phase B + C + D |
| **Phase F** | Discovery detector + tiered autonomy | Phase E |

Each phase produces a working system. No phase depends on speculative components.

---

## 6. Implementation Priority Matrix

| Priority | Task | Effort | Impact | Dependencies |
|----------|------|--------|--------|-------------|
| 1 | Truth library query API | 1-2 days | High — unlocks all agents | Express API exists |
| 2 | Merkle root for truth library | 1 day | High — enables integrity layer | Phase A |
| 3 | Physics agent as OpenClaw skill | 2-3 days | High — proves the pattern | Phase A + existing gap scripts |
| 4 | Orchestrator routing (2 agents) | 2 days | Medium — validates architecture | Phase B |
| 5 | Mathematics agent | 1-2 days | Medium — enables cross-domain | Phase A |
| 6 | Dependency graph | 2 days | Medium — enables cascade re-verification | Phase D |
| 7 | Glyph versioning | 1 day | Medium — prevents stale derivations | Phase A |
| 8 | Discovery detector | 3-5 days | High — the real payoff | Phase E |
| 9 | Remaining agents (5) | 1 week | Medium — domain coverage | Phase A |
| 10 | Tiered autonomy system | 2-3 days | Low initially — scales later | Phase E |

---

## 7. Key Architectural Insights

### 7.1 This is NOT a RAG system

RAG retrieves text chunks from a vector store. This retrieves **verified, hashed, derivation-linked constants** from a Merkle-rooted truth library. The difference:
- RAG can retrieve wrong chunks and hallucinate connections
- This system can only retrieve values that pass SHA verification
- RAG has no notion of "contradiction" — this system does

### 7.2 This is NOT a multi-agent chatbot

Most multi-agent systems pass natural language between agents. This system passes **structured glyphs** — compressed, hashed, typed values with provenance. Natural language is only used at the human interface; between agents, everything is JSON + SHA.

### 7.3 The compression ratio is the key insight

The entire truth library is ~2 MB. An LLM's weights are ~1.8 TB. The ratio is 10^6:1. But the truth library produces **verifiably correct** answers for its domain, while the LLM produces probabilistically plausible ones. The multi-agent system routes queries to the truth library first, and only falls back to LLM generation when the query is outside the library's scope — and flags that the answer is unverified.

### 7.4 Git is already the right tool

The system doesn't need a custom version control system. Git provides:
- Content-addressable storage (SHA hashes)
- Branching for experimental results
- Merge conflict detection
- Diff visibility for all changes
- Pre-commit hooks for integrity gates
- Blame for provenance tracking

The innovation is using git's existing machinery with **scientific semantics** — where "merge conflict" means "two agents derived contradictory values" and "pre-commit hook" means "symbolic integrity verification."

---

## Related Documents

| Document | Relationship |
|----------|-------------|
| `docs/UNIVERSAL_TRUTH_LIBRARY_PLAN.md` | Layer 1 implementation details (COMPLETE) |
| `docs/BRIDGE_ARCHITECTURE.md` | Three-system bridge that agents operate within |
| `docs/SOURCE_OF_TRUTH.md` | Canonical anchor set |
| `docs/SOLACE_FORMAT.md` | Tamper-evident chain specification |
| `openclaw-plugin/src/index.ts` | Existing 7-tool plugin (agent tools extend this) |
| `scripts/verify_symbolic_integrity.py` | CI gate that all agents must pass |
| `scripts/reconcile_sot.py` | Drift-zero verification engine |
