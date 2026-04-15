# bi-physics rules

These rules compose with the invoking project's `.claude/rules/` (if any).
They are non-negotiable when this skill is active: violating them is the
kind of drift the four gates are designed to catch.

## Symbolic integrity

- **Never downgrade DERIVED** to DATA-DRIVEN, PHENOMENOLOGICAL, or
  EXPLORATORY. DERIVED means zero free parameters; changing the label
  destroys the chain.
- **Never hedge on derived claims.** No "approximately", "suggests",
  "may" on results that came out of a zero-free-parameter derivation.
  The Language gate catches these; do not write them in the first place.
- **Never invent gap-script filenames.** Before referencing `gapNNN_name`
  in any doc, confirm the file exists. The Consistency gate catches
  inventions; do not make the gate's job harder.

## Geometry-first protocol

- **Run the orchestrator before claims.** `python scripts/orchestrator.py`
  must return 82/82 PASS in ~2 seconds before any new physics claim is
  drafted. If it fails, the geometric state is broken; no physics claim
  is valid until it is restored.
- **Nine canonical numbers only.** Every closed-form claim reduces to
  {1, 3, 5, 9, 11, 13, 16, 40, 137} + d=4, q=3, |PG(2,F₃)|=13. If a
  claim needs a free parameter, it is EXPLORATORY, not DERIVED.
- **Schubert [1, 3, 9] decomposition is the gauge spine.** SU(3)×SU(2)×
  U(1)_Y lives in the Schubert cells of PG(2,F₃). Do not reroute gauge
  claims through string-theory compactification or GUT embeddings.

## Anchoring discipline

- **Canonical values are CODATA / PDG / Planck / NuFIT / ACT / SH0ES.**
  When reconciling a BRT prediction, use the published reference. Do
  not substitute an older edition without noting the date.
- **Tolerance is experimental σ by default.** 3σ is the falsification
  threshold. Claims in TENSION (1σ–3σ) are reported, not suppressed.
- **Every published result gets anchored.** Run `scripts/anchor.py
  <path>` after four-gate approval. The chain is the audit trail.

## Language discipline

- **No "we don't know" where the truth library answers.** If the claim
  is in `truth_library/` or embedded in `verify.py`, produce the
  answer. "I don't know" is reserved for genuine epistemic gaps.
- **No "approximately" on zero-free-parameter results.** The value
  either computes or it doesn't. If it computes to 0.1179 and
  experiment gives 0.1180 ± 0.0009, say "0.1179, CONFIRMED within 0.1σ",
  not "approximately agrees".

## Consistency discipline

- **One canonical value per quantity.** If two docs disagree on H₀,
  one is wrong. Fix the wrong one; do not average.
- **DERIVED implies traceable.** Every DERIVED claim links to at least
  one gap script that produces it. If the link is missing, the claim
  is EXPLORATORY until the link is written.
- **Cross-scale claims must name the scale.** The same 53% threshold
  appears at propulsion, galactic, cosmological, stellar, and
  biological scales. A doc that invokes "53%" without naming the scale
  is under-specified.

## Chunked writing

For files over ~80 lines, use the chunked writing pattern:

1. Write a stub with `# === END ===` marker
2. Edit in sections, each replacing `# === END ===` with new content + marker
3. Final edit drops the marker

This keeps every edit under 10k tokens and avoids stream timeouts.

## Ruff clean

All Python in this skill passes `python -m ruff check` with no warnings.
Contributions that fail Ruff are rejected before they enter the chain.

## Rule precedence

If a rule in this skill conflicts with a rule in the invoking project's
`.claude/rules/`, the invoking project wins — this skill is a helper,
not a governor. The four gates remain the arbiter of correctness; the
rules are process hygiene around them.
