---
description: Python code style rules
globs:
  - "*.py"
  - "core/*.py"
  - "scripts/*.py"
---

# Python Code Style

- No empty f-strings (Ruff F541)
- Self-contained scripts, no cross-imports between gap scripts
- NEVER introduce unused variables. No walrus operators (`:=`) unless the variable is read later
- No `_` or temp vars that aren't consumed. Ruff F841 must pass
- Before writing any assignment, confirm the variable is referenced downstream
- Run `python -m ruff check <file>` after every edit. Fix violations before committing.
