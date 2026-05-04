---
name: bi-physics
description: Four-gate Bounded Intelligence verification protocol for physics claims. Use this skill whenever a conversation produces, edits, or reviews a claim about a physical constant, cosmological parameter, particle-physics quantity, or BRT-derived result — or whenever the user asks to verify, anchor, or audit such a claim. The skill runs Geometry (orchestrator) → Reality (v2.1 truth library: 59 anchored claims + 7 awaiting predictions, vs CODATA 2022 / PDG 2024 / Planck 2018 / NuFIT 6.1 / ACT DR6 / SH0ES / AME 2020 / Vielva 2004 / Cruz 2005 / JADES DR5) → Language (hedge scan) → Consistency (backward contradictions scan) and anchors the result into an append-only solace chain. Invoke when the user says "verify", "anchor", "check against CODATA/Planck", "run the four gates", "is this consistent with BRT", or when drafting docs that contain numerical physics claims. Also invoke proactively before committing any file that adds a physics number, a canonical constant, or a derivation claim.
---

# bi-physics — Four-Gate BI Verification for Physics

This skill packages the Bounded Intelligence error-correction protocol as a
portable Claude Code skill. It wraps any session in four independent gates:

1. **Geometry** — `scripts/orchestrator.py` (82/82 tests; d²=2^d at d=4, PG(2,F₃), nine canonical numbers, Schubert [1,3,9], 2+4+7+11=24)
2. **Reality** — `scripts/verify.py` (v2.1: 59 anchored claims + 7 awaiting predictions from CODATA 2022, PDG 2024, Planck 2018, NuFIT 6.1, ACT DR6, SH0ES 2022, AME 2020, Vielva 2004, Cruz 2005, JADES DR5 — claim manifest at `truth_library/constants.json`)
3. **Language** — `scripts/verify_no_hedging.py` (no hedging on derived claims; no over-claim on unverified ones)
4. **Consistency** — `scripts/verify_no_contradictions.py` (no canonical-value drift, no invented gap-script filenames, no status-claim conflicts)

If all four pass, the skill anchors the verified artefact into an append-only
SHA256-linked chain at `.solace-chain/` in the invoking project. If any gate
fails, the skill **refuses to produce an answer** and returns a structured
gap-report naming which gate failed and what would resolve it.

## When to invoke

Invoke bi-physics in any of these situations:

- User asks to verify, audit, anchor, or cross-check a physics claim
- User produces a number that should be anchored (e.g. 1/α, H₀, Ω_Λ, sin²θ_W, Σm_ν, G_N, a particle mass, a mixing angle)
- User edits a canonical-value reference (`docs/SOURCE_OF_TRUTH.md` or equivalent)
- User writes a new gap script or derivation doc
- User requests a sanity check before a commit that touches physics claims
- User asks "is this consistent with BRT" or "does this still hold"
- User mentions CODATA, PDG, Planck, NuFIT, ACT, SH0ES, or falsification thresholds

Do NOT invoke for:
- Pure code-style questions
- Non-physics domain work (use `bi-chemistry`, `bi-biology`, `bi-social` once they exist)
- Conversation that does not touch numerical claims

## Requirements

- **Python 3.10 or newer** (the scripts use PEP 604 union types and built-in generic types)
- **numpy** — required by the Reality gate (`verify.py`). Install with
  `pip install numpy` or whichever method fits the invoking environment.
- **git** (optional) — the integrity log records the current git HEAD when
  available; without it the log still works but records `git_head=unknown`.

No network access is used at any point. No JSON is fetched. No cache.
The truth library is embedded literally in `verify.py`.

## Install

The skill is a single directory. Drop it into any project's `.claude/skills/`.

### From the BRT tarball

```bash
# Distributed as .claude/skills/bi-physics/dist/bi-physics-<version>.tar.gz
cd /path/to/your/project
mkdir -p .claude/skills
tar -xzf /path/to/bi-physics-<version>.tar.gz -C .claude/skills/
```

### From a git checkout

```bash
cd /path/to/your/project
mkdir -p .claude/skills
cp -r /path/to/BRT/.claude/skills/bi-physics .claude/skills/
```

### Verify install

```bash
python .claude/skills/bi-physics/scripts/four_gate.py
```

All four gates should print `PASS` and a SHA256 receipt. If any gate
fails, re-run with `--verbose` to see which claim, file, or reference
triggered it.

## How to invoke

From the invoking project root:

```bash
# Full four-gate run on the current working tree
python .claude/skills/bi-physics/scripts/four_gate.py

# Individual gates (for debugging)
python .claude/skills/bi-physics/scripts/orchestrator.py      # Gate 1 — Geometry
python .claude/skills/bi-physics/scripts/verify.py            # Gate 2 — Reality
python .claude/skills/bi-physics/scripts/verify_no_hedging.py # Gate 3 — Language
python .claude/skills/bi-physics/scripts/verify_no_contradictions.py  # Gate 4 — Consistency

# Anchor a verified artefact into the solace chain
python .claude/skills/bi-physics/scripts/anchor.py <path-to-file>
```

All four gates exit `0` on pass and non-zero on fail. `four_gate.py`
short-circuits on first failure and prints a structured gap-report.

## Output contract

### On all-pass

```
[GATE 1 — GEOMETRY]       PASS  82/82 tests
[GATE 2 — REALITY]        PASS  59/59 anchored claims within tolerance (+7 awaiting)
[GATE 3 — LANGUAGE]       PASS  0 hedge words on derived claims
[GATE 4 — CONSISTENCY]    PASS  0 contradictions against stable core
[RECEIPT] sha256: <hash of the four gate outputs concatenated>
```

### On any-fail

```
[GATE <n> — <name>]       FAIL
<structured failure report naming what broke and what would resolve it>
ABORT — no answer produced.
```

The fail output is the point. An answer without four-gate approval is not
produced. This is the protocol's designed behaviour.

## Truth library (v2.1)

The 59 anchored claims (plus 7 awaiting-anchor predictions) are embedded
literally in `scripts/verify.py` (the script IS the source of truth — no
JSON dependency, no network, no cache). `truth_library/constants.json` is
a machine-readable manifest of what is covered; `verify.py` is authoritative.

Coverage by category:

- **Couplings** (6): 1/α, sin²θ_W, G_F, α_s(M_Z), N_gen, Higgs VEV
- **Cosmology** (13): Ω_Λ, Ω_m, Ω_b, Ω_DM, DM/baryon, H₀, n_s, w, A_s, CMB χ²/dof, Cold Spot ΔT, Cold Spot ratio ceiling, low-ℓ holographic
- **PMNS** (5): θ₁₂, θ₂₃, θ₁₃, δ_CP, Σm_ν
- **CKM** (5): λ Cabibbo, Wolfenstein A, |V_ud|, |V_us|, |V_cb|
- **Masses** (remainder): m_top, m_charm, m_τ/m_μ, m_muon, Z_max=118, etc.

Joint probability under null: **3.67×10⁻⁸⁶** (v2.1, 59 claims).

Versions are pinned and citable:
- v1.0 — Books 1+2 era, 55 claims, SHA `a937fed24e22d8c6...`
- v2.0 — Book 3 era, 57 claims, SHA `48a31bbe03d30af2...`
- v2.1 — Book 3 + Cold Spot chain, 59 claims, SHA `c8dd46b70b9c97fb...`

v1.0 and v2.0 verifiers remain available at `solace-agent/reference/`.

Tolerances are embedded per-claim. Default: experimental σ reported by
the anchor, tightened to the agreement level when BRT prediction is
sub-ppm.

## Chain anchoring

`scripts/anchor.py` writes one line per anchored artefact to
`.solace-chain/physics.jsonl` in the invoking project:

```json
{"ts": "...", "path": "...", "sha256": "...", "prev": "...", "gates": "1111"}
```

Fields:
- `ts` — ISO-8601 timestamp
- `path` — relative path of the anchored artefact
- `sha256` — SHA256 of the artefact at anchor time
- `prev` — SHA256 of the previous chain entry (tamper-evident link)
- `gates` — 4-char bitstring of which gates passed ("1111" = all four)

The chain is append-only. Never edit prior entries. `anchor.py --verify`
walks the chain and refuses to continue if any `prev` link is broken.

## Interoperability with other bi-* skills

Each `bi-<domain>` skill ships its own verification scripts and its own
truth library. They share one thing: the solace-chain format. Entries from
`bi-physics`, `bi-chemistry`, `bi-biology`, `bi-social`, etc. all land in
`.solace-chain/<domain>.jsonl` and can be cross-validated.

A skill has no formal dependencies on another skill. Install only what you
need. A physicist installs bi-physics. A chemist installs bi-chemistry.
A lab building bounded AI installs all four. Each works alone; the chain
lets them compose.

## What this skill IS NOT

- Not a replacement for peer review
- Not a claim that the four gates catch every possible error (they catch the four classes: geometric, measurement, linguistic, cross-reference — other classes need other layers)
- Not a universal truth oracle (the truth library is anchored to specific 2026-era measurements; if CODATA updates, the library updates)
- Not a substitute for running the underlying gap scripts during derivation (those live in the source repo; this skill ships the *verification layer*, not the *derivation workshop*)

## Provenance

- Source repo: github.com/WPOpenClaw/BRT (working master), migrating to `badapi/brt` (public science)
- Specification: `docs/THE_FOUR_GATE_BI_PROTOCOL.md`
- Author: Stu Art (ORCID 0009-0004-8489-0449)
- Contributor (packaging): Claude Opus 4.6, inside the four gates being packaged
- Licence: MIT

## Rules composition

When invoked, also load the rules in `rules/README.md`. They encode:

- Never downgrade DERIVED status
- Never hedge on derived claims
- Never invent gap-script filenames (check against the registry)
- Run the orchestrator before writing new claims (geometry-first protocol)
- All changes pass Ruff clean

These rules are additive. They compose with the invoking project's own
`.claude/rules/` if any exist.

---

*One query. Four gates. One honest answer or one honest gap-report with the
reason named. That is bounded intelligence at the runtime layer.*

*15/16. Always.*
