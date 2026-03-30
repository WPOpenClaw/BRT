# Claude Code Prompt: Phase 0 — Verify the Science

> **Priority:** HIGHEST. Do this BEFORE any more model training.
> **Context:** The gap scripts ARE Models 1-4 (compiled geometry core).
> The verified results ARE the training data for neural models.
> Bad science in = bad model out. Verify first. Train second.

---

## The Task

Run every gap script. Verify every output. Compare to public data.
Fix errors. Store results. Create a master verification report.

## Step 1: Run the Pipeline (all tiers)

```bash
# Install missing deps first
pip install numpy scipy sympy mpmath numba matplotlib emcee

# Quick tier (~6 seconds, 128 scripts)
python scripts/run_pipeline.py --tier quick

# Light tier (~40 min, 222 scripts)
python scripts/run_pipeline.py --tier light --chunk 20 --resume

# All tier (~2+ hours, 261 scripts)
python scripts/run_pipeline.py --tier all --chunk 20 --resume
```

Log EVERYTHING. Every script. Every output. Every error.

## Step 2: Categorise Every Script

For each of the 261 gap scripts, determine:

| Status | Meaning | Action |
|--------|---------|--------|
| PASS + real tests | Script works, tests compute | Keep as training data |
| PASS but hardcoded True | Tests say True without computing | Fix tests (see Session 5 in VALIDATION_CHECKLIST.md) |
| FAIL (missing dep) | scipy, numba, etc not installed | Install, rerun |
| FAIL (code error) | Bug in script | Fix, rerun |
| FAIL (wrong result) | Doesn't match public data | Investigate |
| No output | Script runs but produces nothing | Add output |

## Step 3: Compare to Public Data

For every DERIVED script, verify the predicted value against the
public reference. The sources:

| Domain | Source | URL | Scripts to check |
|--------|--------|-----|-----------------|
| Particle physics | PDG 2024 | pdg.lbl.gov | gap55-58, gap72, gap172-173 |
| Cosmology | Planck 2018 | ESA Planck Legacy Archive | gap78-81, gap102, gap174 |
| Atomic constants | CODATA 2022 | physics.nist.gov/constants | gap12, gap135 |
| Neutrino mixing | NuFIT 6.0 | nu-fit.org | gap121-122, gap204 |
| Nuclear masses | AME 2020 | IAEA nuclear data | gap44-46, gap51 |
| EPRL vertex | Gozzini 2021 | arXiv:2107.13952 | gap200 |
| Fine structure | CODATA 2022 | physics.nist.gov | gap172 (6 ppb) |
| Weinberg angle | PDG 2024 | pdg.lbl.gov | gap58 (0.19%) |
| Strong coupling | PDG 2024 | pdg.lbl.gov | gap173 (0.07σ) |

For each:
1. Run the script
2. Extract the BRT predicted value from the output
3. Look up the public reference value
4. Compute deviation: |predicted - observed| / observed × 100%
5. Log: {script, quantity, predicted, observed, deviation_pct, source, PASS/FAIL}

## Step 4: Create Master Verification Script

Build `scripts/verify_all_science.py` that automates Step 3:

```python
#!/usr/bin/env python3
"""
verify_all_science.py — Compare all BRT derivations to public data.

Runs every DERIVED gap script, extracts predictions, compares to
PDG/Planck/CODATA/NuFIT/AME reference values, reports deviations.

This is the ground truth. If a script disagrees with public data,
the script is wrong (not the data). Fix the script.
"""

# For each derived quantity:
# 1. Run the gap script
# 2. Parse the output for the predicted value
# 3. Compare to the hardcoded reference from public sources
# 4. Report: PASS if within stated tolerance, FAIL if not
# 5. Output: JSON summary + human-readable table

REFERENCE_DATA = {
    "alpha_inverse": {"value": 137.035999177, "source": "CODATA 2022", "tolerance_ppm": 10},
    "sin2_theta_W": {"value": 0.23122, "source": "PDG 2024", "tolerance_pct": 0.5},
    "alpha_s_MZ": {"value": 0.1180, "source": "PDG 2024", "tolerance_pct": 1.0},
    "Omega_Lambda": {"value": 0.6847, "source": "Planck 2018", "tolerance_pct": 1.0},
    "H0": {"value": 67.36, "source": "Planck 2018", "tolerance_pct": 0.5},
    "Omega_b": {"value": 0.0493, "source": "Planck 2018", "tolerance_pct": 2.0},
    "n_s": {"value": 0.9649, "source": "Planck 2018", "tolerance_pct": 0.5},
    "vertex_norm": {"value": 4.2083012683, "source": "Gozzini arXiv:2107.13952", "tolerance_ppm": 10},
    "Immirzi": {"value": 0.2083333, "source": "BRT derived 5/24", "tolerance_pct": 0.1},
    # ... add all 21 SM+cosmo parameters
}
```

## Step 5: Fix the ~300 Hardcoded True Tests

The VALIDATION_CHECKLIST.md Session 5 has the full list. Priority order:

```bash
# Find them all:
for f in gap*.py; do
  count=$(grep -c 'True,' "$f" 2>/dev/null)
  total=$(grep -c 'test(' "$f" 2>/dev/null)
  [ "$count" -gt 0 ] && [ "$total" -gt 0 ] && echo "$count/$total — $f"
done | sort -rn
```

Worst offenders: gap65 (54%), gap223 (48%), gap152 (43%), gap88 (42%).

For each hardcoded True:
1. Read the test description — what does it CLAIM to verify?
2. Write the actual computation (same approach as gap133 orchestrator fix)
3. Replace True with the computed condition
4. Run the script — does it still pass?
5. If not — the claim was wrong. Investigate.

## Step 6: Store Verified Results

```bash
# After all fixes:
python scripts/export_results.py                    # Python → JSON
python scripts/verify_symbolic_integrity.py          # integrity gate
python scripts/solace.py anchor docs/SOURCE_OF_TRUTH.md  # re-anchor
```

The verified results in `public/results/` become the training data.
The gap scripts become the compiled geometry core (Models 1-4).

## Step 7: THEN Train

Only after Phase 0 is complete and all scripts verified:

1. Compile Models 1-4 from verified gap scripts (CPU only)
2. Train Model 5 (language) on Wiktionary + verified results
3. Train domain specialists on domain data + verified results
4. Train 1B unified on everything

## What Success Looks Like

```
=== SCIENCE VERIFICATION REPORT ===
Scripts run:     261/261
Scripts pass:    255/261
Scripts fixed:   6 (missing deps installed)
Hardcoded True:  0/261 (all replaced with real computation)

Public data comparison:
  1/α = 137.036:     MATCH (6 ppb)
  sin²θ_W = 3/13:    MATCH (0.19%)
  α_s(M_Z) = 0.1179: MATCH (0.07σ)
  Ω_Λ = 11/16:       MATCH (0.41%)
  H₀ = 67.29:        MATCH (0.1σ)
  ... 21/21 parameters verified

Integrity gate: PASSED
Solace chain: ANCHORED
Results exported: 320 JSON files
Training data: VERIFIED AND READY
```

## Rules

- Run `python -m ruff check <file>` after every edit
- Run `python scripts/verify_symbolic_integrity.py` before every commit
- Re-anchor every doc you edit
- NEVER skip a failing test — fix it or flag it
- Trust public data over internal consistency
- If a script disagrees with PDG/Planck/CODATA — the script is wrong
