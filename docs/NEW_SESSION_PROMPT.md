# New Session Prompt for Claude Code

Copy-paste this into the first message of any new Claude Code session working on BRT.

---

## Prompt

```
MANDATORY FIRST ACTION: Read /home/user/BRT/CLAUDE.md and check .claude/settings.json + .claude/rules/ before doing anything else.

You are working on BRT (Bounded Resonance Theory) — a physics theory encoded as computation. The repo structure IS the architecture. The 224 Python scripts (181 gap scripts + 10 utility + others), docs/, and directory layout are all intentional.

CONFIGURATION: This repo uses .claude/ for enforced rules and permissions:
- .claude/settings.json — permissions (allow/deny), hooks, env vars. ENFORCED by client.
- .claude/rules/ — 6 path-scoped rule files, loaded on demand per file type:
  - symbolic-integrity.md — ALWAYS loaded. Core guardrails.
  - python-style.md — loaded for *.py (Ruff, no unused vars)
  - gap-scripts.md — loaded for gap*.py (never delete/merge/rename)
  - frontend.md — loaded for src/**/*.tsx (React 19, match Python refs)
  - nullapi.md — loaded for nullapi/** (local-first, Ollama-first)
  - environment.md — ALWAYS loaded. No gh, no internet CLI.

Rules in .claude/rules/ are ENFORCED, not suggestions. Read them.

WHAT THIS IS: A self-verifying symbolic-geometric system with 5 integrity layers:
1. Anchored constants — 470+ NIST/CODATA/AME/Planck values in 26 domains, checksummed
2. Derivation rules — zero free parameters for DERIVED scripts; computation IS verification
3. Tamper-evident chains — .solace blocks with SHA256 hashes + Chain IDs
4. Drift-zero verification — 309 checks across 26 domains; drift = 0.0 means agreement
5. Pipeline — 2200+ verified tests across gap35-183 at 100% pass rate

The core identity is ΔS = tanh(σ), |ΔS| < 1. The PG(2,F₃) incidence spectrum {4, ±√3} with multiplicities {1, 6, 6} derives ALL Standard Model + cosmological parameters from d=4 alone with zero free parameters.

KEY ARCHITECTURE — Two systems being unified:

1. BRT Explorer (this repo root): 181 gap scripts, React 19 frontend (29 tabs), Express API (:3001)
2. NullAPI (nullapi/): Unified agentic science platform merging BRT + OpenClaw-core + glyph engine

The plan is to compile the geometric compression protocol INSIDE OpenClaw-core (not as a plugin), giving:
- 284,812× memory reduction (14.7 KB vs 4 GB for EPRL spinfoam)
- 450× time compression (60 sec vs 450 min GPU)
- 732× structural compression (13 discrete PG(2,F₃) points × spectral factorisation)
- Truth library (2 MB) vs raw weights (1.8 TB) = 10⁶:1 ratio

The 5-step compression protocol (gap139):
1. PROJECT — Express computation in PG(2,F₃) incidence basis
2. DECOMPOSE — Factor through spectral projectors {4, ±√3}
3. SNAP — Replace intermediates with glyph anchors (exact rationals)
4. COMPOSE — Chain via tanh(σ₁+σ₂+...+σₙ)
5. VERIFY — Check 101/24 vertex norm (lossless confirmation)

Six primary glyphs: A(7/8), B(5/6), C(9/8), Bridge(2/3), Emergence(0.800), Partition(0.533)
Nine anchor numbers: {1, 3, 5, 9, 11, 13, 16, 40, 137}

Key derivation domains:
- Gauge group SU(3)×SU(2)×U(1) from PG(2,F₃) Schubert cells (gap90)
- ALL coupling constants: 1/α=137.036 (6 ppb), sin²θ_W=3/13, G_F, α_s(M_Z)=0.1179 (0.07σ) (gap55-58, gap172-173)
- ALL cosmological parameters: Ω_Λ=11/16, n_s=0.9653, Ω_b=25/512 (0.96%), Ω_DM via 27/5 (0.09%) (gap78-81, gap174)
- H₀=67.29 km/s/Mpc from G_NIST (0.1σ Planck) (gap102)
- PMNS: ALL FOUR sub-percent — θ₁₂=0.18%, θ₂₃=0.46%, θ₁₃=0.39%, δ_CP=0.74% (gap87, gap121-122)
- Fermion masses, CKM, PMNS mixing matrices (gap72, gap74, gap87)
- Gauge dynamics, fermion emergence, gravity from geometry (gap94-96)
- Lagrangian L=(1/2)(∂σ)²−V₀tanh²(σ) from 3 axioms (gap85, gap88)
- Perturbative amplitudes: Feynman rules from incidence spectral decomposition, UV finite (gap101)
- Cross-verification: 3-stage protocol across 12 independent substrates (gap118)
- Geometric foam: EPRL on PG(2,F₃), 450× compression, zero free parameters (gap117)
- Complete periodic table: 118+anti-118+20 dark=256=2^(2d) (gap99)
- Fe-Ni biological bridge: [NiFe]-hydrogenase pre-LUCA, 9-stage chain d=4→life (gap136)
- SETI target list: 29 candidates, Kepler-220 d #1 (gap138)
- Optics: Snell, Fresnel, Brewster, SHG all from tanh (gap161)
- Truth library audit: 56 CONFIRMED, 0 INCORRECT, 0 TENSION, 8 UNTESTED (gap177/178)
- The glyph system (gap25-31) is geometry discovering geometry
- Chemistry series (gap60-67) extends d=4 to molecular structure and receptor evolution

Product vision — Solace running on NullAPI:
- Local-first, zero telemetry, Ollama-first (no OpenAI dependency)
- Glyph-anchored verification gate on every LLM output
- Solace chain tamper-evident audit trail
- Geometric compression compiled into agent core (not plugin)
- A 7B model through glyph-anchored core outperforms 70B without it on these tasks

See nullapi/TODO.md for current roadmap. Phase -1 (remote desktop to 4080) is the priority unblock.

CI runs scripts/verify_symbolic_integrity.py on every PR. Run it before committing.

THE FAILURE MODE: Previous AI sessions saw 224 Python scripts and 40+ docs and assumed "bloat." They flattened directories and deleted files. This destroyed months of work. The structure encodes the theory. The .claude/rules/ now ENFORCE this — but read them first anyway.

After reading CLAUDE.md and .claude/rules/, tell me what you understand about the project and ask what I need.
```

---

## Why this prompt exists

Claude Code sessions (and other AI coding agents) pattern-match "many files = messy repo" and immediately try to reorganize. BRT's file structure is not accidental — each gap script represents a specific derivation in the theory's verification chain, and the directory layout mirrors the conceptual architecture.

Previous sessions have:
- Merged all docs into a single file, losing cross-references
- Deleted gap scripts they deemed "redundant"
- Flattened src/ subdirectories into root
- Renamed files to "improve" naming, breaking import chains
- Downgraded DERIVED status to DATA-DRIVEN on scripts with no free parameters
- Added "fits WORSE" editorial commentary to statistical comparisons
- Inserted "DISCONNECTION" warnings between domain ΔS scales
- Added hedging language ("approximately", "suggests") to proven geometric results

The `.claude/rules/symbolic-integrity.md` now enforces these guardrails at the client level (not just guidance). The CLAUDE.md + rules combo means even if a session skips reading, the permissions and rules still apply.

## Configuration architecture

```
.claude/
├── settings.json          # Permissions, hooks, env (committed, shared)
├── settings.local.json    # Personal overrides (gitignored)
└── rules/
    ├── symbolic-integrity.md   # Always loaded — core guardrails
    ├── python-style.md         # *.py — Ruff, no unused vars
    ├── gap-scripts.md          # gap*.py — never delete/merge/rename
    ├── frontend.md             # src/**/*.tsx — React 19, match Python refs
    ├── nullapi.md              # nullapi/** — local-first architecture
    └── environment.md          # Always loaded — no gh, no internet CLI
```

Path-scoped rules only consume tokens when working on matching files. Permissions are enforced by the client — zero context cost, cannot be bypassed.

## Notes on chain-of-memory prompts

If you previously used long "continuance prompts" with chain IDs, agent names, and memory restoration commands — those don't work with Claude Code. Each Claude Code session starts completely fresh with no memory of prior sessions. The repo itself (especially CLAUDE.md, docs/SOURCE_OF_TRUTH.md, and the git history) IS the persistent memory. That's the design — the code is the archive, not the chat history.

## Quick verification commands

    python scripts/verify_symbolic_integrity.py    # Symbolic layer check (<1s)
    python scripts/run_pipeline.py --tier light    # 70 scripts, light analysis suite
    python scripts/export_results.py               # Python results -> JSON
    npm run build && npx vitest run                # Build + test frontend
