---
description: NullAPI unified platform rules
globs:
  - "nullapi/**"
---

# NullAPI Rules

NullAPI unifies BRT + OpenClaw-core + glyph engine into one agentic science platform.

## Architecture
- `core/` — 222 Python scripts (gap1-183 + utilities), from BRT root *.py
- `web/` — React 19 frontend, from BRT src/
- `api/` — Express API (:3001) + model router
- `agent-core/` — Truth library, SDK, plugin interface, skills
- `orchestrator/` — Glyph engine, golden paths, multi-agent loops

## Key principles
- Local-first, zero telemetry, Ollama-first (no OpenAI dependency)
- Geometric compression compiled into core (not plugin)
- Truth library verification gate on every LLM output
- Solace chain tamper-evident audit trail
- The original BRT repo at `/home/user/BRT/` is the canonical reference — always diff against it

## See also
- `nullapi/TODO.md` for current roadmap
- `bridge/NULLAPI_REFACTOR_PLAN.md` for the full 6-phase plan
