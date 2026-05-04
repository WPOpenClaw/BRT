# bi-physics — **BETA**

A Claude Code skill that wraps any session in BRT's four-gate Bounded
Intelligence verification protocol.

> **Status: BETA (v2.1).** The four gates produce correct answers and
> the truth library (59 anchored claims, joint P under null = 3.67×10⁻⁸⁶,
> verifier SHA `c8dd46b70b9c97fb…`) is pinned and citable. The harness
> around the gates has known rough edges — single-file scoping in the
> Language gate, root resolution in the Consistency gate, and a
> top-level `--target` for `four_gate.py`. See `UPGRADE_NOTES_v2.2.md`
> for the upgrade plan. Use the skill; expect to invoke individual
> gates directly for narrow audits until v2.2 lands.

## What it does

Runs four independent gates over the invoking project:

| Gate | Script | Question answered |
|---|---|---|
| 1. Geometry    | `scripts/orchestrator.py`              | Does d²=2^d at d=4 still hold? (82/82 tests) |
| 2. Reality     | `scripts/verify.py` (v2.1)             | Do the 59 BRT predictions match CODATA 2022 / PDG 2024 / Planck 2018 / NuFIT 6.1 / ACT DR6 / SH0ES / AME 2020 / Vielva 2004 / Cruz 2005 / JADES DR5? (+7 awaiting anchor) |
| 3. Language    | `scripts/verify_no_hedging.py`         | Are derived claims stated without hedging? |
| 4. Consistency | `scripts/verify_no_contradictions.py`  | Do new artefacts agree with the stable core? |

If all four pass, the skill can anchor the verified artefact into an
append-only SHA256-linked chain via `scripts/anchor.py`. If any gate
fails, the skill returns a structured gap-report and does not produce
an answer. That refusal is the point: the protocol's designed output
when verification is incomplete.

See `SKILL.md` for the full invocation contract.

## Install

Copy this directory into the invoking project:

```bash
cp -r /path/to/bi-physics /your/project/.claude/skills/bi-physics
```

That is all. No package install, no network fetch, no dependency
resolution. Numpy is the only runtime requirement:

```bash
pip install numpy
```

## Quick start

```bash
cd /your/project
python .claude/skills/bi-physics/scripts/four_gate.py
```

Expected output on a clean project:

```
[GATE 1 — GEOMETRY]       PASS
[GATE 2 — REALITY]        PASS
[GATE 3 — LANGUAGE]       PASS
[GATE 4 — CONSISTENCY]    PASS

================================================================
[RECEIPT] sha256: <hash>
All four gates passed. Answer may be produced.
================================================================
```

Anchor a verified artefact:

```bash
python .claude/skills/bi-physics/scripts/anchor.py docs/MY_NEW_CLAIM.md
```

Verify the chain:

```bash
python .claude/skills/bi-physics/scripts/anchor.py --verify
```

## Layout

```
.claude/skills/bi-physics/
├── SKILL.md                       ← skill frontmatter + Claude instructions
├── README.md                      ← this file
├── SKILL.md                       ← skill frontmatter + Claude instructions
├── README.md                      ← this file
├── CHANGELOG.md                   ← version history (v1.0 → v2.0 → v2.1)
├── scripts/
│   ├── orchestrator.py            ← Gate 1: geometry (82/82)
│   ├── verify.py                  ← Gate 2: reality (v2.1, 59 anchored + 7 awaiting)
│   ├── verify_no_hedging.py       ← Gate 3: language
│   ├── verify_no_contradictions.py ← Gate 4: consistency
│   ├── four_gate.py               ← runs all four, short-circuits on fail
│   └── anchor.py                  ← solace chain (append-only, SHA256-linked)
├── truth_library/
│   ├── constants.json             ← manifest of 59 anchored + 7 awaiting (66 total)
│   ├── nine_numbers.json          ← {1,3,5,9,11,13,16,40,137}
│   └── schubert.json              ← PG(2,F₃) cell decomposition [1,3,9]
└── rules/
    └── README.md                  ← discipline rules (compose with project rules)
```

Total size: ~180 KB. Well under the 500 KB target.

## Interoperability with other bi-* skills

The chain format (`.solace-chain/<domain>.jsonl`) is shared across all
bi-* skills. When the companion skills ship, they land in parallel:

| Skill | Domain | Status |
|---|---|---|
| bi-physics   | physics (this skill)                              | shipped |
| bi-chemistry | molecular geometry, Lipinski, hydrogenase         | planned |
| bi-biology   | Fe/Ni metabolism, LUCA, five-stage SETI filter    | planned |
| bi-social    | 22 social-science domains, EU q³=27, Brexit       | planned |
| bi-security  | Mandela firewall, d=11 authority                  | planned |

No skill depends on another. Each ships complete. The chain is the
integration point.

## Licence

MIT. © Stu Art 2026.

Cite as:
```
Stu Art, Bounded Resonance Theory, 2026.
Skill: bi-physics, four-gate BI verification.
SHA256 of verified artefact: <hash from anchor.py>
```

## Related

- Specification: `docs/THE_FOUR_GATE_BI_PROTOCOL.md` in the source repo
- Source repo: github.com/WPOpenClaw/BRT (migrating to badapi/brt)
- Contact: see ORCID 0009-0004-8489-0449

---

*One query. Four gates. One honest answer or one honest gap-report
with the reason named.*

*15/16. Always.*
