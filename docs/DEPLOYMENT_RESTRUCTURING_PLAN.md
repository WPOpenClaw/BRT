# BRT AI-Workable Deployment Restructuring Plan

**Date:** 2026-03-22
**Status:** DRAFT — implementation after core science and emails
**Orchestrator evaluation:** See `docs/ORCHESTRATOR_PLAN_EVALUATION.md`

## Context

BRT is a rigorously designed science pipeline with 229 gap scripts, a React frontend, and a product layer (nullapi). Working with AI assistants repeatedly hits three walls:

1. **Context window** — Files over ~5K lines can't be fully read/edited in one pass
2. **Timeouts** — AI tool execution caps at 2min default, 10min max; some scripts take longer
3. **Duplication** — Same JSON data exists 5-7x across public/, dist/, nullapi/, backups/

The science (gap scripts) is frozen — self-contained by design, never cross-import, never rename. But the *product side* (nullapi, frontend data, truth library, SOT, CLAUDE.md) needs restructuring so AI can actually work on it without losing context or timing out.

---

## Part A: File Size Discipline

### Hard Limits
| Type | Max lines | Action if exceeded |
|------|-----------|-------------------|
| Source (.py, .ts, .tsx) | 5,000 | Split into modules/chunks |
| JSON data | 3,000 | Split by domain or paginate |
| Markdown docs | 2,000 | Split into linked sections |
| CLAUDE.md | 150 | Move tables to index files |

### Current Violations
| File | Lines | Status |
|------|-------|--------|
| `docs/SOURCE_OF_TRUTH.md` | 2,366 | OVER — split by section |
| `src/data/python-results/truth-library.json` | 2,734 | OVER — split by domain |
| `src/data/python-results/constraint-contours.json` | 12,326 | WAY OVER — split or compress |
| `public/results/BRT_FULL_CHAIN.json` | 4,451 | OVER — split |
| `server/api.ts` | 1,273 | OVER — split into route modules |
| `gap5_ms_bounce.py` | 2,107 | OVER (science — add nav aids only) |
| `gap133_orchestrator_double_loop.py` | 1,685 | OVER (science — add nav aids only) |
| 18 more gap scripts | 1,000-1,264 | OVER (science — add nav aids only) |

### Gap Script Strategy (science — read-only structure)
Cannot modify structure, but CAN add at the top of each 1000+ line script:
```python
# === SECTION INDEX ===
# Line  50: Constants & imports
# Line 120: Core derivation
# Line 450: Verification tests
# Line 800: Summary output
# === END INDEX ===
```
This lets AI read just the section it needs via `offset`/`limit` on the Read tool.

---

## Part B: Deduplication

### Current Duplication Map
```
constraint-contours.json (12,326 lines) exists in:
  1. src/data/python-results/          <- FRONTEND SOURCE (keep)
  2. public/results/                    <- BUILD OUTPUT (symlink or generate)
  3. public/backups/2026-03-21/results/ <- BACKUP (gitignore)
  4. dist/results/                      <- BUILD OUTPUT (already gitignored)
  5. dist/backups/                      <- BUILD OUTPUT (already gitignored)
  6. nullapi/public/results/            <- NULLAPI COPY (symlink)
  7. nullapi/web/data/python-results/   <- NULLAPI COPY (symlink)
```

### Action Plan
1. **Single source**: `src/data/python-results/` is the source of truth for all JSON data
2. **public/results/**: Vite copies this at build time — no git duplication needed. Add to `.gitignore` or generate via `scripts/export_results.py`
3. **public/backups/**: Add to `.gitignore` — backups should not be in git
4. **nullapi/**: Replace duplicated files with symlinks to root equivalents, OR add a sync script that runs at build time
5. **nullapi/core/**: 214 gap scripts duplicated from root. Replace with symlinks or a manifest that references `../../gap*.py`

### Estimated Savings
- JSON dedup: ~60MB across all copies
- nullapi/core/ dedup: ~15MB of duplicated Python
- backups/ gitignore: ~10MB
- **Total: ~85MB removed from tracked files**

---

## Part C: Domain-Split Truth Library

### Current State
- `docs/SOURCE_OF_TRUTH.md` (2,366 lines) — monolithic, 10 sections
- `src/data/python-results/truth-library.json` (2,734 lines) — 26 domains, 455 anchors
- `scripts/constants.py` (310 lines) — already loads by domain from absorption JSONs
- 26 domain absorption JSONs already exist in `public/results/`

### Proposed Structure
```
docs/
  SOURCE_OF_TRUTH.md              <- GENERATED: concatenation of domain files + header
  sot/
    00_core_definitions.md        <- Section 1: DeltaS=tanh(sigma), trust metrics
    01_canonical_equations.md     <- Section 2: 19 equations
    02_global_parameters.md       <- Section 3.1: H0, Omega_m, etc.
    03_domain_parameters.md       <- Section 3.2: domain-specific
    04_domain_status.md           <- Section 4: derivation status table
    05_naming_conventions.md      <- Section 5
    06_data_sources.md            <- Section 6: external datasets
    07_derivation_chains.md       <- Section 7: 5 sigma generators
    08_numerical_precision.md     <- Section 8: 128-bit, Fe, Friedmann
    09_goedelian_completion.md    <- Section 9: d=2+4+7+11
    10_metadata.md                <- Section 10: author, ORCID

src/data/truth-library/
    index.json                    <- Master: lists domains, counts, checksums
    cosmology.json                <- Omega_Lambda, H0, n_s, r, Omega_b, Omega_DM, sigma_8
    electroweak.json              <- 1/alpha, sin2theta_W, G_F, v=246
    fermion-masses.json           <- 9 masses, tau/mu ratio
    neutrino.json                 <- PMNS angles, sum_m_nu, delta_CP
    gauge.json                    <- SU(3)xSU(2)xU(1), 12 bosons, alpha_s
    ckm-mixing.json               <- Wolfenstein, |V_ij|
    nuclear.json                  <- magic numbers, Fe-Ni, exotic magic
    structural.json               <- d=4, PG(2,F3), nine anchors, glyphs
    observers.json                <- d=7, d=11, Born rule, measurement
```

### Build Script
```bash
# scripts/build_sot.py — concatenates domain files into monolithic SOT
# scripts/build_truth_library.py — merges domain JSONs into single truth-library.json
```

The monolithic files become BUILD ARTIFACTS, not sources. AI edits domain files (small, focused). Build produces the monolithic versions for backward compatibility.

---

## Part D: CLAUDE.md Compression

### Current: 239 lines (expands to ~400+ with script table in system prompt)

### Proposed: ~120 lines
Keep in CLAUDE.md:
- Core identity (1 line)
- Project status summary (5 lines — just totals, not per-script)
- Directory index (10 lines)
- Rules summary (10 lines — point to .claude/rules/)
- Common commands (10 lines)
- Open research questions summary (10 lines)

Move to separate files:
- **Script series table** -> `docs/SCRIPT_INDEX.md` (~150 lines)
- **Detailed status per script** -> each script's own docstring or JSON sidecar
- **Open research details** -> `docs/OPEN_QUESTIONS.md`

### Why This Matters
Every time Claude Code starts a session, CLAUDE.md is loaded into context. 239 lines of script table wastes ~3K tokens per message. Moving it to a referenced file saves context for actual work.

---

## Part E: AI Navigation Aids

### For 1000+ Line Gap Scripts (20 scripts)
Add section index comment block at top (lines 1-10). Does NOT modify script logic.

### For Directories
Create `INDEX.md` files:
```
src/components/tabs/INDEX.md     <- lists all tabs, line counts, what they display
scripts/INDEX.md                 <- lists all scripts, what they do, runtime
docs/INDEX.md                    <- lists all docs, what they contain
```

### JSON Sidecar Metadata (optional)
For each gap script, a `.meta.json` sidecar:
```json
{
  "script": "gap51_z118_pascal_identity.py",
  "lines": 650,
  "tests": 20,
  "status": "DERIVED",
  "domain": "nuclear",
  "key_results": ["Z=118", "d=4 unique"],
  "sections": {"imports": 1, "derivation": 50, "tests": 400, "summary": 600}
}
```
This lets AI navigate without reading the script. Pipeline can auto-generate these.

---

## Part F: Timeout-Resistant Execution

### Already Working
- `scripts/run_pipeline.py --chunk 20 --resume` — handles AI timeout limits
- Docker multi-stage build with incremental validation

### Additions Needed
1. **Per-script timeout config**: Add estimated runtime to pipeline registry (already partially there). AI can skip scripts over 5min and flag them.
2. **Checkpoint wrapper**: For the 3 heavy-tier scripts (gap5, gap7, gap19), add checkpoint-to-disk between MCMC iterations so a killed run can resume.
3. **Progress reporter**: Scripts that take >60s should print periodic status (e.g., "Step 3/7 complete") so AI can monitor via `run_in_background`.

---

## Part G: NullAPI Product Architecture

### Current Problem
nullapi/ is a copy of BRT root with different directory layout. Changes to root require manual sync.

### Proposed Architecture
```
nullapi/
  core/          -> symlinks to ../../gap*.py (not copies)
  web/           -> symlinks to ../../src/* (not copies)
  api/           -> Express endpoints, independent (keep as-is)
  agent-core/
    truth-library.ts   <- reads from src/data/truth-library/*.json
    sdk.ts             <- independent
    tools/             <- 9 BRT tools (keep as-is)
  orchestrator/        <- independent (keep as-is)
  scripts/       -> symlinks to ../../scripts/* (not copies)
  docs/          -> symlinks to ../../docs/* (not copies)
```

### Domain-Based Truth Library in TypeScript
Replace hardcoded 15 anchors in `nullapi/agent-core/truth-library.ts` with:
```typescript
import cosmology from '../../src/data/truth-library/cosmology.json'
import electroweak from '../../src/data/truth-library/electroweak.json'
// ...per-domain imports
```

Each domain JSON is small enough (~200-400 lines) for AI to read and edit in one pass.

---

## Part H: Deployment Package

### Minimal Deployable Unit
```
gap*.py                    <- 229 scripts (read-only, self-contained)
scripts/                   <- pipeline, verify, export, solace, constants
src/                       <- React frontend source
server/                    <- Express API
docs/sot/                  <- domain-split SOT source files
src/data/truth-library/    <- domain-split truth library JSONs
CLAUDE.md                  <- compressed (~120 lines)
.claude/rules/             <- 6 rule files (121 lines total)
package.json               <- build config
pyproject.toml             <- Python config
docker/                    <- Dockerfile + compose
```

### Generated at Build Time (NOT in git)
```
docs/SOURCE_OF_TRUTH.md    <- from docs/sot/*.md
src/data/python-results/truth-library.json  <- from src/data/truth-library/*.json
public/results/            <- from scripts/export_results.py
dist/                      <- from npm run build
nullapi/core/              <- symlinks, not copies
```

### Build Pipeline
```bash
python scripts/build_sot.py              # domain files -> monolithic SOT
python scripts/build_truth_library.py    # domain JSONs -> monolithic JSON
python scripts/export_results.py         # gap outputs -> frontend JSONs
npm run build                            # React frontend
```

---

## Part I: Compression Opportunities

### Machine-Readable-Only Files
| File | Lines | Compression |
|------|-------|------------|
| constraint-contours.json | 12,326 | Minify (-80%) or binary (msgpack) |
| BRT_FULL_CHAIN.json | 4,451 | Minify (-60%) |
| gap20_symbolic_patterns.json | 3,319 | Minify (-60%) |
| absorption JSONs (26 files) | ~500 each | Already reasonable |

### Approach
- JSON files consumed ONLY by frontend: minify in build, keep readable in source
- JSON files consumed by AI: keep readable, split by domain
- Binary assets (PDFs, images): already small (~6MB total), no action needed

---

## Part J: Standalone Orchestrator Evaluation Script

### Problem
The orchestrator (`orchestrator/glyph_engine.py`) works — it dispatches gap scripts, verifies assertions, chains audit hashes, and detects convergent glyphs. But running an epistemic evaluation (like the quadruple-loop tetrad applied to this plan) currently requires manual inline construction of glyph sequences and manual interpretation of results.

### Proposed Script
```
orchestrator/
  evaluate_plan.py          <- Standalone: runs any plan/document through the epistemic tetrad
```

**What it does:**
1. Takes a plan document (markdown or JSON) as input
2. Extracts referenced scripts (gap numbers, domains) from the document
3. Constructs glyph sequences automatically for each domain mentioned
4. Runs 4 orchestrator passes: EXISTENCE -> UNIQUENESS -> NECESSITY -> COMPLETENESS
5. Aggregates results into a structured evaluation report
6. Writes output to `orchestrator/logs/` with SHA256 chain

**Usage (standalone):**
```bash
python orchestrator/evaluate_plan.py docs/DEPLOYMENT_RESTRUCTURING_PLAN.md
python orchestrator/evaluate_plan.py --domains cosmology,electroweak,gauge
python orchestrator/evaluate_plan.py --scripts gap51,gap56,gap102 --tetrad
```

**Usage (inline — faster for interactive AI sessions):**
```bash
# Quick single-domain check
python orchestrator/evaluate_plan.py --inline "COSMOLOGY gap78 gap79 gap102"

# Tetrad on specific scripts
python orchestrator/evaluate_plan.py --inline --tetrad "gap134 gap177 gap178"

# Pipe a plan fragment directly
echo "Check truth library and core couplings" | python orchestrator/evaluate_plan.py --stdin
```

The inline mode is the primary workflow for AI-assisted sessions — it skips file parsing and takes glyph sequences or script lists directly from stdin/arguments. Standalone file mode is for CI/CD and batch evaluation.

### Supporting Scripts
```
orchestrator/
  glyph_engine.py           <- Already exists: core dispatch + audit
  evaluate_plan.py           <- NEW: plan evaluation wrapper
  tetrad.py                  <- NEW: EXISTENCE/UNIQUENESS/NECESSITY/COMPLETENESS logic
  DESIGN.md                  <- Already exists: architecture
  GOLDEN_PATHS.md            <- Already exists: acceptance criteria
  logs/                      <- Already exists: audit chain storage
  pseudocode/                <- Already exists: reference implementations
```

### Key Design Points
- `tetrad.py` encodes the four epistemic passes as a reusable module, not hardcoded in gap133
- `evaluate_plan.py` is self-contained — imports only from `orchestrator/` and `scripts/`
- No modifications to existing gap scripts or glyph_engine.py
- Output is both human-readable (stdout) and machine-readable (JSON in `orchestrator/logs/`)
- Audit chain links to existing solace infrastructure via `scripts/solace.py`

### Why This Matters
Any future plan or document can be evaluated by the orchestrator without manual glyph construction. The epistemic tetrad becomes a repeatable verification gate, not a one-off conversation artifact.

---

---

## Part K: Bounded Science Agent Deployment

### Context

The bounded science agent (see `docs/BOUNDED_SCIENCE_AGENT.md`) is the application
layer of Solace OS deployed as a dual-agent LLM system. The kernel (L1-L4) is
verified (69/69 PASS). The underlying physics is verified (24/24 experimental
anchors CONFIRMED, 0 INCORRECT). This phase integrates them into a deployable agent.

### Architecture

```
┌────────────────────────────────────────────────────────┐
│  USER (natural language, mode selection)               │
├────────────────────────────────────────────────────────┤
│  INTERFACE AGENT (outer)                               │
│    - Expert mode: α=1.0, glyph protocol, verified     │
│    - Hypothesis mode: α<1.0, NL, creative             │
│    - User controls mode switch                         │
├─────────────────────┬──────────────────────────────────┤
│  GLYPH PROTOCOL     │  ~10× inter-agent compression   │
├─────────────────────┴──────────────────────────────────┤
│  ORCHESTRATOR AGENT (inner)                            │
│    - Speaks glyph only, α=1.0 always                   │
│    - Engine: gap199 (320 bytes → 21 parameters)        │
│    - Verifier: gap133 (82/82 quadruple loop)           │
│    - Truth gate: gap177 (56 CONFIRMED, 0 INCORRECT)    │
├────────────────────────────────────────────────────────┤
│  SOLACE OS KERNEL (L1-L4)                              │
│    - L1: sech² + tanh² = 1                             │
│    - L2: 4-qubit (15/16) + 7-qubit (127/128) registers│
│    - L3: Bounded softmax scheduler                     │
│    - L4: Solace chain filesystem                       │
└────────────────────────────────────────────────────────┘
```

### Token Compression Metrics

| Metric | Standard LLM | Bounded Agent | Ratio |
|--------|-------------|---------------|-------|
| Knowledge base | ~260 GB physics text | 320 bytes engine seed | 812,500× |
| Per-query tokens | ~145,200 | ~694 | 209× |
| Inter-agent comms | ~80 tokens NL | ~12 tokens glyph | 7× |
| Multi-step derivation | ~2000 tokens | ~8 tokens glyph chain | 250× |
| Effective (combined) | — | — | ~2000× |

Comparable to geometric foam compression (gap117): 450× time, 272× memory on
the same physics. The same principle: spectral decomposition over finite geometry
replaces brute-force enumeration over continuous space.

### Integration with NullAPI

The bounded science agent integrates into the existing NullAPI architecture:

```
nullapi/
  agent-core/
    bounded-agent.ts        <- NEW: dual-agent orchestration
    orchestrator-agent.ts   <- NEW: glyph-only inner agent
    interface-agent.ts      <- NEW: NL outer agent with mode switch
    truth-library.ts        <- EXISTING: verification gate
    sdk.ts                  <- EXISTING: agent SDK
  api/
    routes/
      science.ts            <- NEW: bounded science query endpoint
  orchestrator/
    glyph_engine.py         <- EXISTING: glyph dispatch
    evaluate_plan.py         <- Phase 1: plan evaluator
```

### Falsifiable Predictions (from BOUNDED_SCIENCE_AGENT.md §6)

B1-B8: domain accuracy, token compression, phase transition at σ*=1.099,
zero hallucination within domain, calibration ECE<0.05, automatic mode switch,
compression ≥200×, expansion without retraining.

### What Already Exists

Everything needed is built and verified:
- `bounded_softmax.py` (274 lines, pure Python + PyTorch)
- `gap199_geometric_engine.py` (23/23 PASS, 21 parameters from 320 bytes)
- `gap133_orchestrator_double_loop.py` (82/82 PASS, Q4 CLOSED)
- `gap177_reanchor_truth_library.py` (46/46 PASS, 56 CONFIRMED)
- `BRT-engine/solace_os.py` (69/69 PASS, full OS lifecycle)
- `BRT-engine/glyphs.py` (35-entry compression table)

The agent is the composition. The deployment is connecting them.

---

## Implementation Order

This work happens AFTER science is complete and emails are sent.

1. **Phase 1: Orchestrator standalone** — `evaluate_plan.py` + `tetrad.py` in `orchestrator/` (zero-risk, new files only)
2. **Phase 2: Dedup** — gitignore backups, remove nullapi copies, add symlinks
3. **Phase 3: Split SOT** — create docs/sot/ domain files, build script
4. **Phase 4: Split truth library** — create src/data/truth-library/ domain JSONs
5. **Phase 5: Compress CLAUDE.md** — move script table to SCRIPT_INDEX.md
6. **Phase 6: Navigation aids** — section indexes in 1000+ line scripts, INDEX.md files
7. **Phase 7: Build pipeline** — build_sot.py, build_truth_library.py, verify round-trip
8. **Phase 8: NullAPI symlinks** — replace copies with symlinks; split server/api.ts into route modules
9. **Phase 9: Timeout hardening** — checkpoint wrapper for heavy scripts
10. **Phase 10: Bounded science agent** — dual-agent integration (Part K above)

Phase 1 goes first because it gives us the evaluation tool to verify every subsequent phase through the orchestrator. Phase 10 goes last because it composes everything built in Phases 1-9.

### Verification
After each phase:
```bash
python scripts/verify_symbolic_integrity.py    # must still pass
python scripts/run_pipeline.py --tier quick    # must still pass
npm run build                                   # must still build
```

The monolithic SOT reconstructed from domain files must SHA256-match the original (or be a documented improvement). Zero science regression allowed.

---

## Measured Baseline

| Metric | Current Value |
|--------|---------------|
| Total repo (excl .git, node_modules) | 128 MB |
| Git-tracked duplicates | ~85 MB |
| nullapi/ size | 29 MB (214 duplicated scripts + copies) |
| Files over 500 lines | 222 |
| Files over 1000 lines | 20 gap scripts + server/api.ts |
| constraint-contours.json copies | 7 |
| CLAUDE.md | 239 lines |
| SOURCE_OF_TRUTH.md | 2,366 lines |
| truth-library.json | 2,734 lines |
| Gap scripts total | 229 scripts, 161K lines |
| Frontend components | 63 files, 14.7K lines |

### Expected After Restructuring
| Metric | Target |
|--------|--------|
| Git-tracked size | ~55 MB (-38%) |
| nullapi/ tracked | ~5 MB (unique code only) |
| Max single-file AI read | <2,000 lines (any file) |
| CLAUDE.md | ~120 lines |
| SOT per-domain file | ~200-350 lines |
| Truth library per-domain | ~100-400 lines |
| constraint-contours.json copies | 2 (source + build) |
