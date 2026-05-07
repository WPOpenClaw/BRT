# bmax_versions — versioned bmax implementations

This directory holds **frozen historical versions** of the bounded
softmax (bmax) implementation. The live shim at
`<repo_root>/bounded_softmax.py` re-exports from the currently active
version. Historical models pin to specific versions explicitly.

## The rule

**Never edit a file in this directory in place** if the change would
alter mathematical behaviour. To change behaviour:

1. Copy the current live file to a new version: e.g. `cp bmax_v1_0_0.py
   bmax_v1_1_0.py` (semver-style with underscores so the filename is a
   valid Python identifier).
2. Edit the new file.
3. Update `bmax_versions/__init__.py` so `LIVE_MODULE =
   "bmax_versions.bmax_v1_1_0"` and `LIVE_VERSION = "1.1.0"`.
4. Update `bounded_softmax.py` (the shim) to import from the new module
   if any names changed.
5. Commit. The old version remains importable forever.

The cost of creating a new version file is one filesystem copy and a
two-line `__init__.py` edit. The cost of editing the old file in place
is that every prototype model trained against that file loses its
provenance — the SHA the model's preservation manifest recorded no
longer matches anything on disk.

## Why this matters

PyTorch released **2.11.0 on 2026-03-23** with a deprecation thread
that closes the lower edge of the activation contract (the `>= 0` →
strictly-positive transition). The dated public artefact recording
the moment this entered *this repository's* dependency surface is
**WPOpenClaw/BRT PR #682** (opened 2026-04-23 by dependabot, branch
`dependabot/pip/torch-gte-2.11.0`, head SHA
`a820726b42b27f460898a1934deb270d90853d7e`, single-line diff in
`warren/requirements.txt`: `torch>=2.2` → `torch>=2.11.0`). The PR
is held open, not merged, while the framework moves from a floor
pin to an exact pin against the version captured on the 4080.

When the deprecation lands operationally, the standard half of
`HybridSoftmax`'s blend (which calls `torch.softmax` explicitly)
will change semantics. The fix is `bmax_v1_1_0.py` with the new
blend behaviour. Models trained against `bmax_v1_0_0.py` must
continue to import from that file — same seed, same input, same
output, byte equality preserved across the framework upgrade. PR
#682 is the timeline anchor for "when the framework first had to
choose between forward-pinning and substrate-preservation".

The substrate-verification primitive in `scripts/capture_env.py`
captures the byte-exact softmax fingerprint on canonical input vectors;
running it before and after a version bump should produce the same
bytes from `bmax_v1_0_0.py` (no math changed) but different bytes
from the new live shim (math changed).

## Historical lineage

| Version | File | Status | Trained models |
|---|---|---|---|
| 1.0.0 | `bmax_v1_0_0.py` | LIVE | Alpha, Beta, Charlie, Charlie-twin, Delta, Epsilon |

When 1.1.0 is created, this table extends. The "trained models" column
is descriptive: which prototype models in the preservation manifests
recorded a SHA matching this file at training time.

## How models pin to versions

Each prototype model's preservation manifest records the SHA256 of the
bmax file present in its cloned `scripts/` directory at preservation
time. To re-run a historical model deterministically:

1. Look up the bmax SHA in the model's preservation manifest.
2. Match it to a `bmax_v*.py` file in this directory.
3. Either: (a) `from bmax_versions.bmax_v1_0_0 import BoundedSoftmax`
   directly in the model's training/inference script; or (b) check out
   the git ref at which `bounded_softmax.py` (the shim) re-exported
   from that version.

Method (a) is preferred. It is explicit and survives shim drift.
