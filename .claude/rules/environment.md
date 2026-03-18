---
description: Environment constraints
---

# Environment Constraints

- **`gh` (GitHub CLI) is NOT available.** Do not attempt `gh` commands. Use `git` for all version control.
- **No internet-dependent CLI tools** beyond `git push/pull/fetch`. Do not assume `curl`, `wget`, or `gh` will work against external services.
- If a GitHub API interaction is needed, ask the user to do it manually.
