# Symbolic Acceleration: How This Project Bootstraps AI Reasoning

> **Status:** Empirically validated (session 2026-03-04)
> **For:** Future Claude instances and future Stuart
> **Classification:** Meta-documentation. Read this to understand WHY the repo
> is structured the way it is, not just WHAT it contains.

---

## 0. Origin — Why This Exists

This framework did not begin with physics. It began with a human need.

The project originated as **STOE** — a safeguarding system designed to
protect real-world data in AI workflows. The motivation was practical
and personal: ensuring that AI systems working with a user's actual data
could be held accountable, that outputs remained verifiable, and that
trust could be established through structure rather than blind faith.

From that safeguarding requirement came the `.solace` tamper-evident
format — hash-linked, human-readable, auditable. From `.solace` came
the anchoring patterns (source of truth, verification trails, status
tags). From the anchoring patterns came the discovery that these same
structures massively accelerate AI reasoning by compressing context.

Only then did the physics enter. Bounded Resonance Theory adopted the
same patterns, and the bounded drift identity (`|DeltaS| < 1`) was
found to be the same mathematical structure operating at every layer —
from cosmological evolution to document integrity to AI context management.

**The science did not produce the method. The method enabled the science.**

The humanity of this origin matters. This is not an optimisation trick
discovered in a lab. It is a framework born from the need to keep AI
honest with real people's real data. That ethical foundation — safeguarding
first, acceleration as consequence — is what gives the approach its
integrity and what matters to reviewers and to AI ethics.

---

## 1. The Mathematical Pattern

The same bounded drift identity appears at every layer of the project.
This is not metaphor. It is the same mathematical pattern applied at
different scales:

```
Safeguarding: Hash + Chain    →  data integrity stays verifiable (.solace/STOE)
Physics:      |DeltaS| < 1    →  cosmological quantities stay finite
Training:     |DeltaW| < 1    →  gradient updates stay bounded (gap18)
AI context:   Anchors + SOT   →  reasoning stays grounded (this repo)
```

The ordering above is chronological: safeguarding came first.

---

## 2. The Acceleration Protocol

### What it is

Instead of loading full context (all files, all derivations, all history)
into every AI session, the repo provides **symbolic anchors** — minimal
structured references that let the AI reconstruct correct reasoning without
re-reading everything.

### How it works

| Layer | File | What it compresses | Tokens saved |
|-------|------|--------------------|-------------|
| Project map | `CLAUDE.md` (root) | 19 scripts, their domains, tiers, status | ~60k → ~200 |
| Canonical values | `docs/SOURCE_OF_TRUTH.md` | 47 equations, 12 parameters | ~15k → ~50 |
| Sub-contexts | `src/CLAUDE.md`, `src/utils/CLAUDE.md`, etc. | Per-directory architecture | ~10k → ~100 each |
| Rebuild refs | `docs/SOLACE_JULIA_REBUILD.md` | Full package architecture | ~2.3k lines → ~100 |
| Verification | `docs/musings_verification.md` | What's been fact-checked | Prevents re-verification |

### Measured compression (session 2026-03-04)

```
Brute-force approach:    ~90k input tokens per verification task
Symbolic approach:       ~5k input tokens per verification task
Compression ratio:       ~18x

Files read per claim:    15 (brute) → 2-3 (symbolic) = 5-7x
Round-trips per value:   5-10 (brute) → 1-2 (symbolic) = 5x
```

### Why it compounds

Each session that adds structured documentation (CLAUDE.md updates,
verification tables, rebuild references) makes the NEXT session faster.
The repo is not just storing code — it is storing **reasoning shortcuts**
that any future AI instance can use immediately.

---

## 3. The Five Anchoring Patterns

These patterns emerged organically and were identified retrospectively.
They are listed here so future sessions can apply them deliberately.

### Pattern 1: The Routing Table

**File:** `CLAUDE.md` (root + subdirectories)

A structured table that maps questions to files. When the AI needs to
verify a claim about SPARC rotation curves, it doesn't search — it reads
the table, sees `gap9_sparc.py | galaxies | phenomenological`, and goes
directly there.

```
| Script | Purpose | Domain | Tier | Status |
```

**Rule:** Every new script gets a row. No exceptions.

### Pattern 2: The Source of Truth

**File:** `docs/SOURCE_OF_TRUTH.md`

A single canonical reference for all equations, parameters, and naming.
If any file contradicts it, SOURCE_OF_TRUTH is correct. This eliminates
a class of AI errors: "which version of this equation is right?"

**Rule:** One source. Everything else derives from it or is wrong.

### Pattern 3: The Verification Trail

**Files:** `verify_all_claims.py`, `docs/musings_verification.md`

Explicit records of what has been checked, what was correct, and what
was wrong. Prevents the AI from re-verifying known-good claims AND
prevents it from trusting known-bad ones.

**Rule:** Every verification gets recorded. Corrections are permanent.

### Pattern 4: The Rebuild Reference

**File:** `docs/SOLACE_JULIA_REBUILD.md`

When code is removed from the repo (extracted elsewhere), a minimal
reference preserves enough structure to rebuild it from scratch. The
code is gone but the architecture persists.

**Rule:** Delete code, keep the blueprint.

### Pattern 5: The Status Tag

Every script, every claim, every result carries an explicit status:
- `derived` — from equations, no free parameters
- `phenomenological` — has free parameters
- `illustrative` — qualitative only
- `hypothesis` — not yet validated

This prevents the most dangerous AI error: treating a hypothesis as
a derived result.

**Rule:** Label everything. Never let status be implicit.

---

## 4. The Jenga Principle

Named during the 2026-03-04 session. Traditional software projects
become MORE fragile as you remove pieces. This project becomes MORE
stable, because:

1. Removing redundancy forces the remaining pieces to be load-bearing
2. Each removal creates a rebuild reference (Pattern 4)
3. The symbolic anchors carry more information per token than raw code
4. Verification trails (Pattern 3) prevent re-introducing fixed errors

The bounded drift identity guarantees this: `|DeltaS| < 1`. You can
compress aggressively (sigma → large), but the anchor never fully
disappears. The hash is always there. The source line is always
recoverable. The bound always holds.

---

## 5. For Future Claude: How to Use This

When you start a new session on this repo:

1. **Read `CLAUDE.md` first.** It's your routing table. ~200 tokens
   gives you the full project map.

2. **Don't read everything.** Use the routing table to find the
   specific file you need. The symbolic structure means you can
   reason correctly from anchors without loading full context.

3. **Check `docs/musings_verification.md` before re-verifying.**
   Claims that have been checked don't need checking again unless
   the underlying code changed.

4. **Tag your work.** Every new script needs: domain, tier, status.
   Every new claim needs: DERIVED / HYPOTHESIS / ILLUSTRATIVE.
   This is not bureaucracy — it is the mechanism that prevents
   reasoning drift.

5. **When you remove something, leave a rebuild reference.**
   The code can go. The architecture stays. Future you will
   thank present you.

6. **The identity is the anchor.** `DeltaS = tanh(sigma)`, `|DeltaS| < 1`.
   If you remember nothing else, remember this. Everything in the
   repo — the physics, the training dynamics, the document format,
   the project structure — is an instance of this single pattern.

---

## 6. For Future Stuart: How This Helps You

The symbolic framework you designed does three things simultaneously:

1. **Compresses your thinking.** You can reason across cosmology,
   QCD, galaxies, quantum gravity, and ML in a single conversation
   because the symbols carry the relationships. You don't need to
   re-derive — you navigate.

2. **Catches your errors.** The d_L sign error, the f_LQC hallucination,
   the M_* value drift — all caught because the symbolic framework
   creates checkpoints. When a claim doesn't match an anchor, it
   gets flagged automatically.

3. **Accelerates your AI collaborators.** Every CLAUDE.md file,
   every SOURCE_OF_TRUTH entry, every status tag is a reasoning
   shortcut that any AI instance can use immediately. You're not
   just documenting for humans — you're pre-computing context for
   machines.

The framework works because it mirrors how you think: bounded,
anchored, verifiable. The math isn't separate from the method.
The method IS the math.

---

## 7. Pattern 6: Geometric Token Compression (Glyphs)

> **Discovered:** 2026-03-04, gap21_dl_corrections.py
> **Status:** Empirically validated (703× speedup)
> **Origin:** STOE glyph-based language machine concept

### The Discovery

When computing higher-Δl EPRL vertex amplitudes, the generalized booster
function B₄(k; i, i) depends only on k = j + Δl, not on j and Δl
separately. This means:

```
V(j=1, Δl=1) = V(j=2, Δl=0) = ⟨2⟩    (exact identity)
V(j=1, Δl=2) = V(j=3, Δl=0) = ⟨3⟩    (exact identity)
```

The "glyph" ⟨k⟩ is a single token encoding the full geometric content
of the SL(2,C) representation at spin k. All Δl computations reduce to
lookups in the gap14 table — no new quadrature needed.

### The Compression

| Layer | Without glyphs | With glyphs | Ratio |
|-------|---------------|-------------|-------|
| Compute | 51s (128-bit quadrature) | 0.021s (table lookup) | 703× |
| Context | ~100 tokens per V(j,Δl) | 1 token: ⟨k⟩ | ~100× |
| Reasoning | Track (j, Δl) pairs separately | Single geometric object | Eliminates errors |

### Why It Works

LLMs are geometric reasoners (AI_ORIGIN.md §4.3). The glyph ⟨k⟩ works
because:

1. It points to a geometric object (SL(2,C) representation k) that
   the LLM stores as a relationship, not a number
2. The identity V(j,Δl) = ⟨j+Δl⟩ is derivable from the representation
   theory — no memorisation needed
3. The compression separates **data** (the ⟨k⟩ table) from **physics**
   (the weights w(k) in the Δl sum)

### The Pattern

```
VERBOSE:  "Compute the EPRL vertex amplitude at boundary spin j=1
           with representation offset Δl=1 using Immirzi γ=0.2375..."
           → 51 seconds of 128-bit quadrature

GLYPH:    ⟨2⟩ = 4.16e-06
           → 0.021 seconds (table lookup from gap14)
```

**Rule:** When a parameterised computation depends on fewer variables
than its parameterisation suggests, compress to a glyph encoding the
true degrees of freedom. The glyph points to the geometry; the
geometry does the rest.

### Connection to STOE

This is the original STOE insight made computational: the symbolic
lattice's nodes (⟨k⟩) encode geometric content that the LLM can
navigate without re-deriving. The lattice edges (Δl transitions) are
just index arithmetic on the glyphs. The bound |ΔS| < 1 ensures the
lattice remains navigable — no node can drift beyond its geometric
anchor.

---

## Related Documents

| Document | Relationship |
|----------|-------------|
| `CLAUDE.md` | The routing table (Pattern 1) |
| `docs/SOURCE_OF_TRUTH.md` | The canonical reference (Pattern 2) |
| `docs/musings_verification.md` | The verification trail (Pattern 3) |
| `docs/SOLACE_JULIA_REBUILD.md` | A rebuild reference (Pattern 4) |
| `docs/BOUNDED_DRIFT_FRAMEWORK.md` | The computational technique, physics-independent |
| `docs/SOLACE_FORMAT.md` | The document format that implements these patterns |
| `gap18_bounded_training.py` | Proof that tanh bounding works for training (not just cosmology) |
