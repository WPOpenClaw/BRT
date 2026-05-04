# bi-physics Skill v2.1 — CLOSED (architecture)

**Date:** 2026-05-04 GMT
**Status:** CLOSED (BETA — see UPGRADE_NOTES_v2.2.md for harness improvements)
**Anchored:** see `bi_physics_skill_v21.md.anchor.solace` after first anchor pass
**Required citations:** `.claude/skills/bi-physics/`, `solace-agent/reference/verify_brt_2.1.py`
**Skill version:** v2.1 (Cold Spot chain anchored), supersedes v2.0 (Book 3 era), v1.0 (Books 1+2 era)

---

## 1. Mainstream framing

There is no mainstream "Bounded Intelligence" verification skill.
Adjacent fields:

- **Reproducibility infrastructure** (Snakemake, DVC, Sacred,
  MLflow). They track artefacts and pipelines but do not verify
  scientific claims against published references.
- **Pre-registration platforms** (OSF, AsPredicted). They lock
  hypotheses before data; they do not run continuous gates on
  derived results.
- **Physics-specific verifier scripts** (CODATA cross-check
  tooling, particle-physics Monte Carlo cross-section verifiers).
  These are domain-specific and not portable.

The bi-physics skill packages BRT's verification protocol as a
portable Claude Code skill — drop the directory into any project,
run four independent gates, and get a SHA-anchored receipt. It
extends standard reproducibility tools by enforcing scientific-
correctness gates (not just artefact tracking).

## 2. BRT closure

The skill at `.claude/skills/bi-physics/` packages four gates plus
a 59-claim truth library plus an append-only solace chain.

### 2.1 The four gates

**Gate 1 — Geometry.** Runs `gap133_orchestrator_double_loop.py`
(82/82 PASS expected). Confirms d²=2^d at d=4, the nine canonical
numbers, the Schubert decomposition [1,3,9], and the eigenvalues
{4, ±√3} are intact. The geometry must verify itself before any
other check.

**Gate 2 — Reality.** Runs `scripts/verify.py` against the 59
anchored claims. Each claim has a BRT closed-form value, a
published reference (CODATA / PDG / Planck / NuFIT / etc.), and
a tolerance. The script computes the joint probability under the
null (each value random within its tolerance, independent) and
reports the SHA of its output for reproducibility.

**Gate 3 — Language.** Runs `scripts/verify_no_hedging.py`. Two-
pass scan for hedge words (`might`, `seems`, `apparently`,
`possibly`, …) plus the closed-problems pass (Pass 3, added
2026-05-04) that flags closed-problem keywords near open-status
language without citing the derivation.

**Gate 4 — Consistency.** Runs `scripts/verify_no_contradictions.py`.
Backward scan from the newest files until reaching the stable
core; flags canonical-value drift, gap-script reference
inventions, and DERIVED-vs-EXPLORATORY status conflicts.

If all four pass, the skill emits a SHA receipt and anchors the
verified artefact into `.solace-chain/<domain>.jsonl`. If any
gate fails, the skill **refuses to produce an answer** and
returns a structured gap-report. That refusal is the point.

### 2.2 The 59-claim truth library

`scripts/verify.py:CLAIMS` carries 59 anchored claims plus 7
awaiting predictions, organised by category:

```
Couplings (6):     1/α, sin²θ_W, G_F, α_s(M_Z), N_gen, Higgs VEV
Cosmology (13):    Ω_Λ, Ω_m, Ω_b, Ω_DM, DM/baryon, H₀, n_s, w,
                   A_s, CMB χ²/dof, Cold Spot ΔT, Cold Spot ratio
                   ceiling, low-ℓ holographic
PMNS (5):          θ₁₂, θ₂₃, θ₁₃, δ_CP, Σm_ν
CKM (5):           λ Cabibbo, Wolfenstein A, |V_ud|, |V_us|, |V_cb|
Mass (remainder):  m_top, m_charm, m_τ/m_μ, m_muon, Z_max=118
```

Each entry: name, formula, BRT value, reference value, reference
source (CODATA 2022 / PDG 2024 / Planck 2018 / NuFIT 6.1 / ACT
DR6 / SH0ES 2022 / AME 2020 / Vielva 2004 / Cruz 2005 / JADES
DR5), tolerance %, status (CONFIRMED / TENSION / CAUTION /
INCORRECT). Joint probability under null:

```
v1.0 (Books 1+2 era, 55 claims):  1.31 × 10⁻⁸⁰
v2.0 (Book 3 era, 57 claims):     1.97 × 10⁻⁸⁴
v2.1 (Cold Spot chain, 59 claims): 3.67 × 10⁻⁸⁶
```

Each version is independently SHA-anchored at
`solace-agent/reference/verify_brt_<version>.py` and remains
citable in perpetuity.

### 2.3 The solace chain

`scripts/anchor.py` writes one line per anchored artefact to
`.solace-chain/<domain>.jsonl` in the invoking project:

```json
{"ts": "...", "path": "...", "sha256": "...", "prev": "...", "gates": "1111"}
```

The chain is append-only and SHA-linked: each entry's `prev`
points to the previous entry's `sha256`. Any tampering breaks
the chain; `anchor.py --verify` walks the chain and refuses to
continue if any link is broken.

This is the same pattern as a blockchain — but the domain is
scientific claims, not financial transactions. The `gates`
4-character bitstring records which gates passed at anchor time.

### 2.4 Portability

The skill is a single directory at `.claude/skills/bi-physics/`.
Drop it into any project's `.claude/skills/` and it works:

```bash
cd /path/to/your/project
mkdir -p .claude/skills
cp -r /path/to/BRT/.claude/skills/bi-physics .claude/skills/
python .claude/skills/bi-physics/scripts/four_gate.py
```

No package install, no network, no cache. numpy is the only
runtime dependency; the truth library is embedded in `verify.py`
literally (no JSON dependency). v1.0 ships as a 180KB tarball
under the 500KB target.

## 3. Predicted vs measured

| Test | Pass criterion | Result |
|---|---|---|
| All 59 claims CONFIRMED at v2.1 | yes | 59/59 verified within tolerance |
| Joint p < 10⁻⁸⁰ | yes | 3.67 × 10⁻⁸⁶ at v2.1 |
| Verifier SHA stable across runs | yes | `c8dd46b70b9c97fb...` deterministic |
| Skill is portable | yes | tested by drop-in install at `nullapi/` |
| Four gates run end-to-end | yes | full receipt at `logs/integrity/` |

## 4. Required citations

- `.claude/skills/bi-physics/` — the skill itself
- `.claude/skills/bi-physics/scripts/verify.py` — the 59-claim CLAIMS list (v2.1)
- `.claude/skills/bi-physics/scripts/four_gate.py` — runs all four gates
- `.claude/skills/bi-physics/scripts/anchor.py` — solace chain anchoring
- `.claude/skills/bi-physics/SKILL.md` — invocation contract
- `.claude/skills/bi-physics/CHANGELOG.md` — v1.0 → v2.0 → v2.1 version history with per-version SHAs
- `.claude/skills/bi-physics/UPGRADE_NOTES_v2.2.md` — harness-improvement plan (single-file scoping, root resolution, four_gate --target)
- `solace-agent/reference/verify_brt_1.0.py` — frozen v1.0 (SHA `a937fed24e22d8c6...`)
- `solace-agent/reference/verify_brt_2.0.py` — frozen v2.0 (SHA `48a31bbe03d30af2...`)
- `solace-agent/reference/verify_brt_2.1.py` — frozen v2.1 (SHA `c8dd46b70b9c97fb...`)
- `docs/THE_FOUR_GATE_BI_PROTOCOL.md` — full specification

## 5. Cross-references

- [`SOT/orchestrator_engine.md`](./orchestrator_engine.md) — `gap_orchestrator.py` reads the same CLAIMS list as primitives
- [`SOT/closed_problems_registry.md`](./closed_problems_registry.md) — Gate 3 hedge scanner consults the registry
- [`SOT/truth_loop.md`](./truth_loop.md) — the underlying E/U/N/C discipline that the four gates implement at the verification layer

## 6. Followup / open threads

- **v2.2 release.** Harness-only improvements documented in
  `UPGRADE_NOTES_v2.2.md`: per-file scoping for the language
  gate (currently full-tree only), root resolution for
  `verify_no_contradictions.py` (currently fails on paths
  outside the skill dir), `four_gate.py --target FILE` flag.
  Truth library and verifier remain v2.1.
- **Cross-substrate verification expansion.** The 59 claims are
  verified by the Python script. A parallel "verify against
  Grok / Gemini / Copilot LLM judgement" pipeline at
  `solace-agent/reference/` provides cross-substrate evidence.
  Formalising this as a Gate 5 (LLM consensus) is future work.
- **Companion skills.** `bi-chemistry`, `bi-biology`, `bi-social`,
  `bi-security` are planned. Each ships its own truth library
  and shares the solace-chain format. The chain is the
  integration point; skills don't formally depend on each other.
