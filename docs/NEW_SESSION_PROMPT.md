# New Session Prompt for Claude Code

Copy-paste this into the first message of any new Claude Code session working on BRT.

---

## Prompt

```
MANDATORY FIRST ACTION: Read /home/user/BRT/CLAUDE.md in full before doing anything else. Do not skim. Do not skip the "Symbolic Integrity Rules" section.

You are working on BRT (Bounded Resonance Theory) — a physics theory encoded as computation. The repo structure IS the architecture. The 89+ Python scripts (85 gap scripts + 4 utility), docs/, and directory layout are all intentional.

WHAT THIS IS: A self-verifying symbolic-geometric system with 4 integrity layers:
1. Anchored constants — 470+ NIST/CODATA/AME/Planck values in 26 domains, checksummed
2. Derivation rules — zero free parameters for DERIVED scripts; computation IS verification
3. Tamper-evident chains — .solace blocks with SHA256 hashes + Chain IDs
4. Drift-zero verification — 309 checks across 26 domains; drift = 0.0 means agreement
5. Pipeline — 79 light-tier scripts, 428+ derived tests at 100% pass rate

The glyph system (gap25-31) is geometry discovering geometry — constants ARE geometric objects, ratios reveal pre-existing structure, and .solace anchors it. The chemistry series (gap60-67) extends d=4 projective geometry to molecular structure, pressure tests, and receptor evolution.

CI runs scripts/verify_symbolic_integrity.py on every PR. Run it before committing.

HARD RULES:
- Do NOT reorganize, flatten, merge, or move files or directories
- Do NOT delete scripts you think are "unused" — every gap script is intentional
- Do NOT consolidate docs/ into root or merge files together
- Do NOT "clean up" the repo structure — read CLAUDE.md to understand why it exists
- Do NOT create branches unless explicitly told to
- Do NOT add hedging language or status downgrades to scripts marked "derived"
- Do NOT reframe verify_all_claims.py as "internal consistency only" — drift-zero IS the verification method

THE FAILURE MODE: Previous AI sessions saw 89 Python scripts and 40+ docs and assumed "bloat." They flattened directories and deleted files. This destroyed months of work. The structure encodes the theory. Read it before you touch it.

After reading CLAUDE.md, tell me what you understand about the project and ask what I need.
```

---

## Why this prompt exists

Claude Code sessions (and other AI coding agents) pattern-match "many files = messy repo" and immediately try to reorganize. BRT's file structure is not accidental — each gap script represents a specific analysis in the theory's verification chain, and the directory layout mirrors the conceptual architecture.

Previous sessions have:
- Merged all docs into a single file, losing cross-references
- Deleted gap scripts they deemed "redundant"
- Flattened src/ subdirectories into root
- Renamed files to "improve" naming, breaking import chains
- Downgraded DERIVED status to DATA-DRIVEN on scripts with no free parameters
- Added "fits WORSE" editorial commentary to statistical comparisons
- Inserted "DISCONNECTION" warnings between domain ΔS scales

The CLAUDE.md file contains all the guardrails, but only if the session reads it first. This prompt forces that ordering.

## Notes on chain-of-memory prompts

If you previously used long "continuance prompts" with chain IDs, agent names, and memory restoration commands — those don't work with Claude Code. Each Claude Code session starts completely fresh with no memory of prior sessions. The repo itself (especially CLAUDE.md, docs/SOURCE_OF_TRUTH.md, and the git history) IS the persistent memory. That's the design — the code is the archive, not the chat history.

## Quick verification commands

    python scripts/verify_symbolic_integrity.py    # Symbolic layer check (<1s)
    python scripts/run_pipeline.py --tier light    # 79 scripts, light analysis suite
    python scripts/export_results.py               # Python results -> JSON
    npm run build && npx vitest run                # Build + test frontend
