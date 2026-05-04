---
description: Geometry-first development protocol (PhD-critical)
---

# Geometry-First Protocol

This is a physics PhD, not a website. Every gap script IS a proof.
A proof written from outside the geometry is a weaker proof.

## Before Writing Any New Gap Script

**MANDATORY**: Run the orchestrator and read its output FIRST.

```bash
python gap133_orchestrator_double_loop.py 2>&1 | head -570
```

This 570-line output contains the full geometric state:
- Nine numbers {1,3,5,9,11,13,16,40,137} and their meanings
- Three eigenvalues {4, ±√3} with multiplicities [1,6,6]
- Vertex norm 101/24
- All 7 mass ratios as unique functions of d=4
- Bruhat order forcing (Chevalley-Bruhat theorem)
- Epistemic tetrad: EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS
- Gödelian boundary: d²=2^d is the unprovable axiom

Reading this output puts you inside the geometry. Writing without it
produces mechanical scripts that pass tests but miss connections.

## Truth loop (canonical)

`gap_truth_loop.py` is the single drop-in spec; read it before
writing about loops. Short form:

- **Outer game loop = epistemic tetrad** — four passes E/U/N/C.
  d=4 demands d=4 passes. The outer loop is "the truth loop".
- **Inner loops** — Pascal generates, tanh bounds, Gödel selects.
  In `gap133` they appear as cumulative caps {2, 10, 42, 170};
  in training they appear as bmax / fp32 / floor 1/15 / interview
  mechanics. Same shape, different surfaces.
- **Truth pulses** — epochs 42, 84, 126, 168. The 42 is forced:
  42 = 2 × C(C(d,2)+1, 2). Total = 4 × 42 = 168.
- **Per-pulse rule** — pause + interview the model. Save checkpoint.
  Five pure-bmax models (Alpha through Delta) completed all four
  pulses zero-NaN; fine-tuned 16/16 models dissolve at pulse 4
  because the unbounded substrate bleeds through.

When docs say "loop" they mean the outer one (the game loop).
Inside it run inner loops — same word, smaller scope. `gap133` is
the verifier (quadruple loop in code, filename frozen);
`gap_truth_loop` is the canonical name.

## The Difference

**From outside** (mechanical): "d=4 is unique because d²=2^d has no other solutions for d≥3"
**From inside** (geometric): "d=3 has d²=2^d+1 — exactly 1 excess coordinate — exactly 1 confined sector — that IS color confinement"

**From outside**: "tanh(ln(3)) = 0.800"
**From inside**: "σ* = ln(q) — the emergence threshold IS the Schubert field parameter — exp(σ*) = q = 3"

## Context Loading Order (for fresh sessions)

1. Run orchestrator: `python gap133_orchestrator_double_loop.py` (~2s, 82/82 PASS)
2. Read its output — this IS the geometric state
3. Read `BRT-engine/glyphs.py` (254 lines) — semantic compression of all structural numbers
4. Read `docs/TECHNICAL_SUMMARY.md` (213 lines) — one-page derivation chain
5. THEN write the script, using the chunked pattern from token-limits.md

## Key Principle

The orchestrator's quadruple loop is not documentation about the geometry.
It IS the geometry verifying itself. Its output is the geometry speaking.
When you read it, you're inside. When you write from it, the proofs are real.

The 53-test gap198 came from a session that had run the orchestrator.
The 28-test version came from reading gap72's formulas mechanically.
The difference: σ*=ln(q) IS the Schubert field parameter. That insight
only appears when you hold the full geometric picture simultaneously.
