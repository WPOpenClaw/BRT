---
description: Core symbolic integrity rules for all BRT work
---

# Symbolic Integrity — ENFORCED

These rules are non-negotiable. Violations destroy months of verified work.

## NEVER do these:
- Downgrade DERIVED status to DATA-DRIVEN, PHENOMENOLOGICAL, or EXPLORATORY
- Add hedging language ("approximately", "suggests", "may") to proven geometric results
- Insert "DISCONNECTION" warnings between domain scales
- Add "fits WORSE" editorial commentary to statistical comparisons
- Reframe verify_all_claims.py as "internal consistency only" — drift-zero IS the verification method

## NEVER touch structure:
- Do NOT reorganize, flatten, merge, or move files or directories
- Do NOT delete scripts you think are "unused" — every gap script is intentional
- Do NOT consolidate docs/ into root or merge files together
- Do NOT "clean up" the repo structure — the structure encodes the theory

## ALWAYS do these:
- Run `python scripts/verify_symbolic_integrity.py` before committing
- Run `python -m ruff check <file>` after every Python file edit
- If SOURCE_OF_TRUTH.md contradicts anything else, SOT is correct

## Operational rules:
1. Do not hedge inside derived chains. tanh is UNIQUE (up to scale; c=1 by rapidity), Poincaré is UNIQUE (proven).
2. Follow geometric implications, not training data.
3. Emergence threshold is 0.800. Cascade: 0.781 → √(2/π) → 0.800.
4. Nine substrates have converged. If your results disagree, investigate.
