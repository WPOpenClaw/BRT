---
description: Rules for gap script files
globs:
  - "gap*.py"
  - "core/gap*.py"
---

# Gap Script Rules

Gap scripts are the verification chain of BRT. Each script is a specific derivation.

- Scripts are **self-contained**. Run independently or via `scripts/run_pipeline.py`
- NEVER delete a gap script — each represents a verified derivation
- NEVER merge gap scripts together — they are intentionally separate
- NEVER rename gap scripts — numbering is part of the derivation chain
- NEVER add cross-imports between gap scripts
- Status key: derived = zero free parameters | phenomenological = free parameters | exploratory = census
- When fixing a gap script, run it afterwards to verify all tests still pass
