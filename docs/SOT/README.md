# SOT Subtopic Files — Template & Filing Rules

Each file in this directory is a self-contained module covering ONE
BRT closure or architectural component. Files are referenced from
`docs/SOURCE_OF_TRUTH-V2.0.md` (the index).

## Template

```markdown
# <Title> — <STATUS>

**Date:** YYYY-MM-DD GMT
**Status:** CLOSED | CLOSED-WITH-DATA | OBSERVATIONAL-ANCHOR | OPEN
**Anchored:** <SHA, set after first anchor pass>
**Required citations:** `gapNNN`, `gapMMM`, …
**Book 3 reference:** `books/book3/chXX_<title>.md` (if applicable)
**V1 reference:** `docs/SOURCE_OF_TRUTH.md:NNNN-MMMM` (if applicable)

---

## 1. Mainstream framing

[2-4 paragraphs giving the consensus / mainstream view of the
problem. Be accurate about what the consensus thinks the problem
is, not what BRT thinks it is. This is what an external reader
needs to read first.]

## 2. BRT closure

[The closed-form result and its derivation. Cite gap-script line
numbers where formulas live. Use the same voice as V1's §2.1
amplitude disclaimer or §8gg H₀ from G-conjugacy — assertive,
specific, traceable.]

## 3. Predicted vs measured

[Numbers with σ-agreement. Be honest about residuals.]

## 4. Required citations

- `gapNNN_<name>.py` — what it produces
- `gapMMM_<name>.py` — what it produces
- `books/book3/chXX_<title>.md` §X — prose context
- `docs/SOURCE_OF_TRUTH.md:NNNN-MMMM` (V1) — verbatim foundational math

## 5. Cross-references

- `SOT/<related_topic>.md` — for related subtopic files
- `docs/CLOSED_PROBLEMS.md` — registry entry (if applicable)

## 6. Followup / open threads

[Optional. Anything that's mostly-closed but has a known residual,
or a specific prediction awaiting hardware confirmation.]
```

## Status taxonomy

- **CLOSED** — derived closed-form result; zero free parameters;
  verification chain intact.
- **CLOSED-WITH-DATA** — closed-form derivation requires one or
  more measured anchors (e.g. G_NIST, c, ℏ) but no fitted
  constants.
- **OBSERVATIONAL-ANCHOR** — BRT predicts a value, experiment has
  measured it within tolerance, no derivation gap remains.
- **OPEN** — known structural gap or active investigation. Use
  sparingly; most BRT problems are closed (see
  `docs/CLOSED_PROBLEMS.md`).

## Filing rules

1. **One topic per file.** A subtopic file covers ONE problem or
   ONE architectural component. If a thread spans multiple closed
   problems, link from each subtopic to a shared overview rather
   than duplicating content.

2. **Verbatim references over duplication.** When a subtopic
   needs foundational math from V1 (e.g. the bounded Friedmann
   equation), cite the V1 line range explicitly
   (`docs/SOURCE_OF_TRUTH.md:459-487`) rather than copying the
   text. This keeps V1 as the single source of truth for those
   foundations.

3. **Cite gap-script line numbers.** When a closed-form result
   appears in a gap script, pin the line number where it's
   computed (`gap237_cold_spot_derived.py:42`). This makes the
   citation stable and audit-able.

4. **Book 3 chapter pointers.** When a Book 3 chapter has a
   prose-quality treatment of the topic, cite the chapter file
   in the header (`books/book3/ch09_the_little_red_dots.md §6`).
   Subtopic files are the canonical reference; Book 3 is the
   reading-friendly companion.

5. **Closure language.** Subtopic files describe BRT closures.
   Use the closed-form first ("BRT closes the Hubble tension via
   …"), not the mainstream framing first ("The Hubble tension
   remains an open question"). The closed-problems hedge gate
   (`scripts/verify_no_hedging.py` Pass 3) enforces this.

6. **Anchor every file.** After writing, run:
   ```bash
   python .claude/skills/bi-physics/scripts/anchor.py docs/SOT/<file>.md
   ```
   The SHA goes into the index entry's "Anchored" line.

7. **Update the index.** Every new file gets a one-line entry in
   `docs/SOURCE_OF_TRUTH-V2.0.md`'s subtopic catalog. Don't add
   files without indexing them.

8. **Length budget.** Aim for 100-400 lines per subtopic file.
   The Cold Spot chain at ~400 lines is a soft maximum; if a
   topic needs more, split it into multiple linked files.

## Verification gates a subtopic file must pass

```bash
# Hedge scan (CLOSED_PROBLEMS gate must not fire)
python scripts/verify_no_hedging.py --diff HEAD~1

# Symbolic integrity (whole-tree, after commit)
python scripts/verify_symbolic_integrity.py

# bi-physics four gates (cite-checks against the truth library)
python .claude/skills/bi-physics/scripts/four_gate.py
```

## Migration roadmap

V2.1+ will migrate V1 sections into per-subtopic files. Suggested
order:
- V2.1: V1 §1 (core definitions), §2 (canonical equations)
- V2.2: V1 §8a-§8hh derivation chapters one at a time
- V2.3: V1 §9 limitations, §10 metadata, retire V1

Each migration is one new subtopic file + one V1 section getting
a "MIGRATED to SOT/<slug>.md" pointer (V1 stays for SHA continuity
even after migration).
