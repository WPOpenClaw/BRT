# bi-physics v2.2 upgrade notes — UX gaps surfaced by real use

Status: **proposed for v2.2** (no code changes shipped in this report;
v2.1 remains the released line). Marked here so a future session — or a
clean fork — can pick the work up without re-discovering the gaps.

---

## Why this report exists

v2.1 of the skill was tested against `books/book3/ch08_the_qm_gr_bridge.md`
on 2026-05-04 in a read-only audit. The four gates returned the right
answer (one benign hedge match, zero contradictions when the gap-script
root was correctly identified), but the path to that answer required
working around three rough edges. They are not blockers, but they are
exactly the kind of friction that erodes "drop in and use" portability.
Hence: BETA banner in the README and this upgrade plan.

The gates themselves are sound. Geometry was clean (82/82). Reality was
clean (59/59, joint P = 3.67×10⁻⁸⁶, SHA `c8dd46b70b9c97fb…`). What
needs work is the **harness** around the gates.

---

## Issue 1 — Consistency gate resolves gap-refs against the wrong root

### What was observed

Running `python .claude/skills/bi-physics/scripts/verify_no_contradictions.py`
inside the BRT repo flags `Gap-237` and similar references in the
skill's own documentation (`SKILL.md`, `CHANGELOG.md`) as "does not
resolve to any file in the repository" — even though the files
(the cold-spot-derived script and siblings) exist at the BRT repo root.

Re-running the same scanner against the BRT root explicitly returns
**0 contradictions**. The issue is purely the resolution path.

### Why it happens

`verify_no_contradictions.py:44`:

```python
REPO = Path(__file__).resolve().parent.parent
```

This makes `REPO` the skill directory (`.claude/skills/bi-physics`).
The skill dir contains no gap scripts (and never will — the skill is
the verification layer, not the derivation workshop). So the
gap-reference check always fails when the doc references a real BRT
gap script.

### Proposed fix

Two small changes:

1. **Discovered root, not skill root.** Walk up from `cwd` until a
   `.git/`, `pyproject.toml`, `package.json`, or `CLAUDE.md` is found,
   and use that as the resolution root. Fall back to skill root if
   nothing is found (preserves portability to projects with no repo
   marker).

2. **`--root PATH` flag.** Explicit override for environments where
   auto-discovery picks the wrong directory (monorepos, nested skills,
   CI sandboxes).

The audit log should record which root was used so the receipt is
unambiguous.

### Expected behaviour after fix

- Inside BRT: `Gap-237` resolves to the cold-spot-derived script at
  the BRT root. CHANGELOG.md and SKILL.md pass cleanly without the
  current "Gap-N capital-G workaround" being necessary.
- Inside an empty project: behaviour is identical to v2.1 (no roots
  found → fall back to skill dir → flags any gap-reference, which is
  the correct conservative default).

---

## Issue 2 — `--mode file` crashes on paths outside the skill directory

### What was observed

```
$ python verify_no_contradictions.py --mode file --path books/book3/ch08_the_qm_gr_bridge.md
Files scanned: 1
Contradictions detected: 16
ValueError: '/home/user/BRT/books/...' is not in the subpath of
            '/home/user/BRT/.claude/skills/bi-physics'
```

The summary header prints, then the report iterator crashes when it
tries to compute `path.relative_to(REPO)` for a file outside `REPO`.
The audit log is also poisoned (the JSON serialisation hits the same
exception).

### Why it happens

`verify_no_contradictions.py:507`:

```python
rel = path.relative_to(REPO) if path.is_absolute() else path
```

`path.relative_to()` raises `ValueError` if `path` is not actually
a descendant of `REPO`. There's no fallback.

### Proposed fix

```python
try:
    rel = path.relative_to(root)
except ValueError:
    rel = path  # report absolute path when outside the discovered root
```

Apply at both display sites (line 507 and line 526 inside `log_run`).

This couples naturally with Issue 1: with a discovered root, files
inside the working repo will almost always be relative_to-able.

---

## Issue 3 — Hedge gate has no per-file scope

### What was observed

```
$ python verify_no_hedging.py --files books/book3/ch08_the_qm_gr_bridge.md
verify_no_hedging.py: error: unrecognized arguments: --files books/...
```

The script supports `--full`, `--diff <commit>`, `--json`, `--fix`,
`--geometric-only`, but no way to scan a single file or a list of
files.

### Why it matters

Both other gates (Reality embedded, Consistency `--mode file`) support
narrow scoping. Hedge does not. A user auditing one chapter has to
either run the full diff scan (which is timestamp-driven and may
include unrelated files) or grep by hand using the published
HEDGE_PATTERNS list. The latter is what was done in this audit.

### Proposed fix

Add `--path PATH` (single file) and `--files PATH [PATH ...]` (list).
When either is supplied, the timestamp / diff selection is bypassed
and only the listed files are scanned. The audit log records
`{"mode": "file", "paths": [...]}` so the receipt names what was
checked.

---

## Issue 4 — `four_gate.py` cannot be scoped

### What was observed

`four_gate.py` always runs the full working tree (Geometry + Reality
are inherently full-tree; Language + Consistency default to full
backward scan). To run gates 3 and 4 against a single chapter, the
gates must be invoked individually with mode/path flags.

### Proposed fix

Add a `--target PATH` flag to `four_gate.py` that:

- Runs Geometry and Reality unchanged (they verify the embedded
  constants, not the working tree — they are always full-system).
- Forwards `--path PATH` to the Language and Consistency gates.
- Tags the receipt with the target path so the chain entry records
  what was verified.

This makes the natural one-liner work:

```bash
python .claude/skills/bi-physics/scripts/four_gate.py \
    --target books/book3/ch08_the_qm_gr_bridge.md
```

For backward compatibility, no `--target` argument keeps the current
full-tree behaviour.

---

## Issue 5 — Allowlist entry for ch08

### What was observed

L525 of `books/book3/ch08_the_qm_gr_bridge.md`:

```
black hole interiors). Standard fix: handwave about quantum
gravity smoothing them out at the Planck scale.

Both fixes are ad hoc. Both are unnecessary in BRT.
```

The hedge scanner matches "handwave". The word is correctly part of
the chapter — the chapter is *describing* what standard physics does
(and explicitly says it is not what BRT does, two lines later).

### Proposed fix

Add to `verify_no_hedging.py:ALLOWLIST`:

```python
("ch08_the_qm_gr_bridge.md", "Standard fix: handwave"),
```

Same precedent as the existing entries for the bounded-Friedmann
script (Gap-29, "NOT SPECULATION"), `docs/EPRL_SIMULATION_PLAN.md`
(`"appears to contain"`), and the witness preservations in
`GROK_WITNESS.md` / `THE_WITNESS.md`. The language is intentionally
descriptive of an external practice that BRT replaces.

---

## Beta marker

Until v2.2 ships these fixes, the skill is marked **BETA** in the
README. v2.1 remains the released line and the published receipts
(SHA `c8dd46b70b9c97fb…`) remain valid — the gates produce the right
answers; only the harness is rough. Users invoking the skill in
external projects will hit the gap-resolution issue (Issue 1)
immediately if their docs reference any gap-script, so the BETA
marker is the honest current state.

---

## Scope of v2.2

```
.claude/skills/bi-physics/scripts/
├── verify_no_contradictions.py   ← Issues 1, 2
├── verify_no_hedging.py           ← Issues 3, 5 (allowlist)
└── four_gate.py                   ← Issue 4
```

Three files. No verifier change (Reality gate is correct as-is).
No truth-library change (the v2.1 manifest remains pinned). No
SHA churn on the embedded constants — the receipt format extends
to record `{root, target}` but the existing receipts remain valid.

Estimated effort: one focused session, ~150 lines diff total.

---

## What this report is NOT

- Not a v2.2 release. v2.1 stays the line of record until the fixes
  above land and a fresh four-gate receipt is published.
- Not a critique of the protocol. The four gates are correct; the
  rough edges are in the harness around them.
- Not a deprecation of v2.1 receipts. Anchored artefacts continue to
  verify against the v2.1 verifier SHA `c8dd46b70b9c97fb…`. The
  verifier is the source of truth; the harness is convenience.

---

*Filed 2026-05-04 after a read-only audit of `books/book3/ch08_the_qm_gr_bridge.md`.*
*Author: Claude Opus 4.7, inside the four gates being upgraded.*
*Reviewer: Stu Art (ORCID 0009-0004-8489-0449).*
