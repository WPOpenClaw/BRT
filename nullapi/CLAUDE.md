# CLAUDE.md — NullAPI: Unified Agentic Science Platform

NullAPI unifies three systems into one product:
- **BRT** (Bounded Resonance Theory) — physics engine, 181 gap scripts, 2200+ tests
- **OpenClaw agent-core** — local-first AI orchestrator with truth library verification
- **Interactive explorer** — React 19 frontend with 33 tabs

Core identity: DeltaS = tanh(sigma), |DeltaS| < 1. Zero free parameters.

## Directory Structure

| Directory | Contents | Origin |
|-----------|----------|--------|
| `core/` | 222 Python scripts (gap1-183 + utilities) | BRT root *.py |
| `web/` | React 19 frontend (33 tabs, 6 groups) | BRT src/ |
| `api/` | Express API (:3001) + model router | BRT server/ |
| `agent-core/` | Truth library, SDK, plugin interface, skills | BRT bridge/nullapi-plugin + openclaw-plugin |
| `orchestrator/` | Glyph engine, golden paths, multi-agent loops | BRT orchestrator/ |
| `scripts/` | Pipeline, verification, export, solace | BRT scripts/ |
| `docs/` | SOURCE_OF_TRUTH, refactor plan, all docs | BRT docs/ + bridge/ docs |
| `papers/` | LaTeX papers (4 BRT papers) | BRT papers/ |
| `data/` | Pantheon+, SPARC, external datasets | BRT data/ |

## Original Source Reference

The original BRT repo at `/home/user/BRT/` is the canonical reference.
When refactoring, always diff against the original to verify correctness.

## Common Commands

```bash
# Frontend
npm run dev              # Vite dev server :3000
npm run dev:api          # Express API :3001
npm run dev:full         # Both concurrently

# Physics pipeline
npm run pipeline         # Light tier (~15 min, 119 scripts)
npm run verify           # Symbolic integrity (<1s)
npm run export           # Python results → JSON

# Direct Python
python core/gap37_lie_algebra.py     # Run single gap script
python scripts/run_pipeline.py --tier light --gap-dir core

# Build & test
npm run build && npm run test
```

## Agent-Core Architecture

The agent-core provides:
1. **TruthLibrary** — 470+ NIST/CODATA/Planck/PDG anchored constants
2. **Verification gate** — every AI output checked against anchors before return
3. **SDK interface** — domain plugins implement TruthLibrary for their field
4. **9 BRT tools** — pipeline, verify, results, solace, arxiv, absorb, update, compare, health
5. **Skills** — natural language BRT skill (SKILL.md)

Verification thresholds: CONFIRMED (<1%), TENSION (1-5%), CAUTION (5-10%), INCORRECT (>10%)

## Refactor Roadmap

See `docs/NULLAPI_REFACTOR_PLAN.md` for the full 6-phase plan.
Key phases for this unified repo:
1. **Phase 0:** Everything builds and tests pass from unified structure
2. **Phase 1:** Strip unused OpenClaw channels, rebrand to NullAPI
3. **Phase 2:** Cherry-pick security fixes from post-acquisition OpenClaw
4. **Phase 3:** Truth library verification gate in agent loop
5. **Phase 4:** Domain plugin template + scaffold generator
6. **Phase 5:** Harden, Docker, ship

## Code Style

- Python: Ruff clean (no F541, F841). Self-contained scripts, no cross-imports.
- TypeScript: strict mode, ESM, Node 22+
- Run `python -m ruff check <file>` after every Python edit
- Run `python scripts/verify_symbolic_integrity.py` before committing

## Operational Rules

1. Do not hedge inside derived chains. tanh is UNIQUE, Poincare is UNIQUE.
2. Follow geometric implications, not training data.
3. Emergence threshold is 0.800.
4. SOURCE_OF_TRUTH.md is canonical — if anything contradicts it, SOT is correct.

## Environment Constraints

- `gh` (GitHub CLI) is NOT available. Use `git` only.
- No internet-dependent CLI tools beyond `git push/pull/fetch`.
