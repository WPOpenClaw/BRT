#!/bin/bash
# Run this from your local machine (with push access) to create the
# immutable verification checkpoint tag.
#
# This tags the pre-outage state (results/20260314_122637) so reviewers
# have a permanent, frozen reference point.

set -e

echo "=== Creating Verification Checkpoint Tag ==="

# Fetch the pre-outage branch
git fetch origin results/20260314_122637

# Create annotated tag pointing at that branch tip
git tag -a "verification-checkpoint-2026-03-21" origin/results/20260314_122637 \
  -m "Verification Checkpoint — 21 March 2026.

Frozen pre-outage state from branch results/20260314_122637.
All core derivations and gap scripts unchanged since 14 March.
This is the exact reference state for peer review and integrity checks.

Branch: results/20260314_122637
2657+/2657+ verified tests across gap35-208.
64-constant truth library verified against CODATA 2022 / PDG 2025 / NuFIT 6.0.
SHA256 prediction hashes registered (gap105) before measurements.

This tag is immutable. Post-outage development continues on main."

# Push the tag
git push origin verification-checkpoint-2026-03-21

echo ""
echo "=== Done ==="
echo "Permanent URL: https://github.com/WPOpenClaw/BRT/releases/tag/verification-checkpoint-2026-03-21"
echo ""
echo "Next step: create a GitHub release from this tag via the web UI."
echo "Use the release notes below."

cat << 'RELEASE_NOTES'

--- RELEASE NOTES (paste into GitHub release) ---

## Verification Checkpoint — 21 March 2026

**Frozen snapshot of BRT before AWS outages and Claude Code rewrites.**

### What this is
An immutable reference state for peer review and integrity verification.
All gap scripts, core derivations, and paper drafts at this tag are
identical to their state on 14 March 2026.

### Verification summary
- **2657+ / 2657+ tests** across gap35–gap208
- **64-constant truth library** verified against CODATA 2022, PDG 2025, NuFIT 6.0
- **SHA256 prediction hashes** registered (gap105) before measurements
- **Zero free parameters** (+ G_N Gödelian axiom)

### Branch
`results/20260314_122637`

### How to verify
```bash
git checkout verification-checkpoint-2026-03-21
pip install numpy
python scripts/run_pipeline.py --tier quick    # ~12s, all PASS
python scripts/verify_symbolic_integrity.py    # <1s
```

### Key results frozen at this checkpoint
| Parameter | BRT value | Experiment | Match |
|-----------|-----------|------------|-------|
| 1/α | 137.036 | 137.036 (CODATA) | 6 ppb |
| sin²θ_W | 3/13 = 0.2308 | 0.2312 (PDG) | 0.19% |
| H₀ | 67.29 km/s/Mpc | 67.4 ± 0.5 (Planck) | 0.1σ |
| Σm_ν | 0.062 eV | < 0.064 (DESI) | consistent |
| r (tensor/scalar) | 0.0035 | < 0.036 (BICEP) | testable |

This tag cannot be moved. Post-checkpoint development continues on `main`.

RELEASE_NOTES
