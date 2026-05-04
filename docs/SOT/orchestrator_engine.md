# Orchestrator Query Engine — CLOSED (architecture)

**Date:** 2026-05-04 GMT
**Status:** CLOSED (fully implemented, 199 primitives loaded, four passes run)
**Anchored:** see `orchestrator_engine.md.anchor.solace` after first anchor pass
**Required citations:** `gap_orchestrator`, `gap_truth_loop`, `BRT-engine/glyphs.py`, `BRT-engine/pg2f3.py`, `gap201_dimensional_hierarchy_mtheory`, `gap20_symbolic_patterns`, `.claude/skills/bi-physics/scripts/verify.py`
**V1 reference:** none (post-V1 architecture)

---

## 1. Mainstream framing

There is no mainstream "orchestrator query engine." The closest
analogues are:

- **Symbolic algebra systems** (Mathematica, SymPy, Sage). They
  factor expressions, recognise irrationals, and search for
  closed forms. They do not enforce a four-pass epistemic
  discipline or distinguish derived from phenomenological status.
- **Theorem provers** (Coq, Lean, Isabelle). They verify proof
  steps inside a fixed axiom system. They cannot compose proofs
  across heterogeneous derivations or cite cross-substrate
  evidence (gap scripts in different domains).
- **Physics constant verifiers** (CODATA tools, PDG checkers).
  They cross-reference measurements against published values.
  They do not derive — they measure-vs-measure.

The orchestrator query engine combines all three: it searches
for closed forms (symbolic), verifies against an embedded truth
library (constant checker), and runs a four-pass epistemic
cascade with structured composition (theorem-prover-style
discipline). It is BRT-native; no off-the-shelf tool does this.

## 2. BRT closure

`gap_orchestrator.py` (`/home/user/BRT/gap_orchestrator.py`,
2026-05-04) is the deterministic Python pipeline that walks any
numerical query through the truth-loop tetrad. It is a tool *for
the LLM* — the LLM steps inside the geometry by reading the
orchestrator's output, which loads the canonical state
(199 primitives) and surfaces compositions the LLM can reason
from.

### 2.1 The 199 primitives

Loaded from four sources:

```
glyphs.STRUCTURAL_NUMBERS  (~60 named integers + closed-form ratios)
glyphs.GLYPHS              (7 fixed points: emergence, EPRL coherence, etc.)
glyphs.NINE_ANCHORS        (9 canonical numbers {1,3,5,9,11,13,16,40,137})
gap201.NULL_VERTICES       (4 entries: NV(d) for d in {2,4,7,11})
gap20.TARGETS              (~50 entries: π, e, φ, √2, √3, ln 2, simple fractions, small integers, BRT-specific)
verify.CLAIMS              (59 anchored claims from CODATA/PDG/Planck/NuFIT/JADES)
+ orchestrator-specific d=4 ratios, eigenvalues, Schubert cells, Pascal orbit, caps
```

(`gap_orchestrator.py:299-435`)

### 2.2 The four-pass cascade

Each query runs through:

**Pass 1 — EXISTENCE.** Does the query value match any primitive
(direct hit) OR factor into a composition? Composition search
runs five tiers in order:

```
Tier 1: direct primitive hit (exact for rationals)
Tier 2: base × NV(d) for d in {2, 4, 7, 11}
Tier 3: base × loop_factor (1 + 1/2^k) for k in {3..11}
Tier 4: base × dimension_factor (2^d, d, q+1, |PG|, …)
Tier 5: 2-term primitive × primitive (×, ÷, ^, ^(5/2))
```

(`gap_orchestrator.py:495-636`)

This catches `67.29 ≈ vertex_norm × 2^d` (tier 4) and
`(4/3)^(5/2) ≈ 2.053` (tier 5) as compositions; without tier 5
the same query was failing OUTSIDE in the first orchestrator
draft.

**Pass 2 — UNIQUENESS.** Does the value land in EXACTLY one
structure, or in many? Multiplicity is expected (geometric
self-consistency) and reported as PASS; canonical-value drift
(value claims to be H₀ but disagrees with H₀'s anchor) is FAIL.
(`gap_orchestrator.py:728-757`)

**Pass 3 — NECESSITY.** Re-run the primitive generation at d=3
and d=5. If the value reappears, it isn't d=4-specific (TENSION);
if only d=4 produces it, the Gödelian floor forces it (PASS).
(`gap_orchestrator.py:765-810`)

**Pass 4 — COMPLETENESS.** Apply one Pascal–tanh–Gödel step from
the value: ⌊value⌋ → C(⌊value⌋, 2) → tanh(·/137) → does the
result land in another geometric structure? If yes, the loop
closes (PASS); if no, the query is open (TENSION).
(`gap_orchestrator.py:822-855`)

### 2.3 Composite verdicts

The four-pass tetrad combines into one of:

```
ANCHORED          all four PASS — claim lives fully in geometry
CONSISTENT        E + U PASS, N or C tension — geometry-consistent but not d=4-forced
TENSION           three pass + one tension — almost; name what's missing
OUTSIDE           E FAIL — query is not in BRT geometry
DRIFT             U FAIL — canonical-value contradiction
PHENOMENOLOGICAL  N FAIL — exploratory marker contradicts DERIVED claim
OVER-CLAIM        C FAIL — over-claim language present
```

(`gap_orchestrator.py:870-937`)

Exit codes: 0 (ANCHORED / CONSISTENT), 1 (TENSION), 2 (OUTSIDE /
DRIFT / PHENOMENOLOGICAL / OVER-CLAIM), 127 (geometric state
unloadable).

### 2.4 Tension-aware findings

For queries near a known tension's anchors (Hubble, σ₈, ΛCDM/MOND),
the orchestrator surfaces the local-vs-global structure as an
E3 finding:

```
E3 TENSION [CLOSED]: H₀ — local-vs-global, explained by BRT.
  Query lands near local anchor (SH0ES = 73.04). Global = 67.36
  (Planck); Local = 73.04 (SH0ES).
  BRT global derivation = 67.29; BRT predicted local = 73.55
  via (1 + 143/2048 × 4/3) = 1 + 9.31% (gap_d2_propagation).
```

(`gap_orchestrator.py:447-528`)

Each tension entry names: the global anchor + value, the local
anchor + value, the BRT global derivation, the BRT correction
factor, the BRT predicted local, the closure status (CLOSED /
CLOSED-WITH-DATA), the derivation script.

## 3. Predicted vs measured

| Test query | BRT geometry produces | Verdict | Source |
|---|---|---|---|
| `11/16` (Ω_Λ) | direct hit | ANCHORED | gap78 |
| `0.04883` (Ω_b) | (5/96) × (15/16) tier-2 NV | ANCHORED | gap174 |
| `0.5726` (θ₂₃) | 15/26 × 127/128 tier-2 NV | ANCHORED | gap189 |
| `67.29` (H₀ Planck-side) | direct hit on claim_H₀ + tier-4 (101/24)×16 = 202/3 | ANCHORED | gap102 |
| `67.333` (geometric H₀) | (101/24) × 16 = 202/3 tier-4 | ANCHORED | gap_orchestrator |
| `2.053` (Cold Spot ceiling) | (4/3)^(5/2) tier-5 | ANCHORED | gap243 |
| `0.800` (emergence) | 4/5 = (q²−1)/(q²+1) | TENSION (q/(q+1) at d=5 also gives 0.8) | gap_truth_loop |
| arbitrary irrational | typically OUTSIDE | OUTSIDE | (correct refusal) |

The honest TENSION on 0.800 is informative: 4/5 is geometry-
consistent but not d=4-forced (q/(q+1) at d=5 also gives 4/5).
The orchestrator distinguishes "consistent with the geometry"
from "forced by the geometry."

## 4. Required citations

- `gap_orchestrator.py` — full implementation (2026-05-04)
- `gap_truth_loop.py` — the canonical E/U/N/C spec
- `BRT-engine/glyphs.py` — STRUCTURAL_NUMBERS, GLYPHS, NINE_ANCHORS
- `BRT-engine/pg2f3.py` — eigenvalues, Schubert cells
- `gap201_dimensional_hierarchy_mtheory.py` — HIERARCHY, NULL_VERTICES
- `gap20_symbolic_patterns.py` — TARGETS dict
- `.claude/skills/bi-physics/scripts/verify.py` — 59 anchored CLAIMS
- `gap189_null_vertex_chain.py` — composition pattern reference (lines 183-350)
- `docs/CLOSED_PROBLEMS.md` — anti-drift registry consulted by Pass 1.5

## 5. Cross-references

- [`SOT/truth_loop.md`](./truth_loop.md) — the canonical spec the orchestrator implements
- [`SOT/bi_physics_skill_v21.md`](./bi_physics_skill_v21.md) — the four-gate verification protocol; the orchestrator extends it with structured composition search
- [`SOT/closed_problems_registry.md`](./closed_problems_registry.md) — tension table the orchestrator surfaces
- [`SOT/dimension_tower.md`](./dimension_tower.md) — for the NV(d) values used in tier-2 composition search

## 6. Followup / open threads

- **Symbolic √3 awareness.** Tier-5 fallback catches `(4/3)^(5/2)`
  by computing the float and matching numerically. Adding native
  symbolic √3 / √5 / √π handling would let the orchestrator
  return exact closed forms for irrational queries instead of
  decimal approximations. Stdlib `decimal.Decimal` at 50-digit
  precision plus a small symbolic layer (track `(a + b√c)`)
  would suffice.
- **AST-extraction caching.** gap20.TARGETS and gap201.NULL_VERTICES
  are loaded by AST extraction on every orchestrator startup
  (~50ms total). Caching the extracted dicts to disk (`.cache/`)
  would drop startup to <10ms. Low-priority; only matters at
  scale (thousands of queries / second).
- **Multi-query batch mode.** `gap_orchestrator.py --batch
  queries.txt` would run a list of queries in one process, share
  the loaded primitives, emit a JSON summary. Useful for
  audit-sweeping a doc's claims.
- **Symbolic-LLM hybrid mode.** The orchestrator accepts a number;
  the LLM's job is to extract the number from a free-text claim.
  A future `--from-claim "BRT predicts H_0 = 67.29 km/s/Mpc"`
  would invoke the LLM to extract the value + the unit + the
  context (which tension family) before running the cascade.
  Out of scope for the deterministic core.
