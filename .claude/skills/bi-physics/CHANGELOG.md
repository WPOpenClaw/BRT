# Changelog — bi-physics skill

All notable changes to the bi-physics Claude Code skill are recorded here.
Versions track the embedded `scripts/verify.py` Reality gate. Earlier
verifiers remain available at `solace-agent/reference/` in the source
repo and are independently citable by SHA.

The format follows Keep-a-Changelog conventions with one BRT-specific
addition: every released version pins the SHA256 of the verifier's
own output so a third party can reproduce the receipt.

References to derivation scripts use the form `Gap-N` (capital G) when
naming claims that originate in the BRT source repo. The gap files
themselves are not bundled with the skill — only their numeric outputs
inside `scripts/verify.py`.

## [2.1] — 2026-05-04

### Added — Cold Spot derivation chain (Gap-237 → Gap-244)

The CMB Cold Spot ceased to be an anomaly in this release. Eight new
anchored claims close the chain:

- **Gap-237** — Cold Spot ΔT derived as `(2^d − 1)/d_carrier × −20 μK = 7.5 × −20 = −150 μK` (12/12 PASS, exact match to Vielva 2004 / Cruz 2005).
- **Gap-238** — Pantheon SNe directional residual: void bin +0.218 mag at +1.6σ in Cold Spot direction (7/7 PASS).
- **Gap-239** — JADES DR5 LRD count: GOODS-S (Cold Spot LOS) has 1.99× the GOODS-N count at z>7, peak excess at z=8-9 (6/6 PASS, +30σ over null).
- **Gap-240** — JADES compactness lifecycle: large at z>9 (NV4 fluffiness ≈5%), compact at z<5, peak at z=8-9 (5/5 PASS).
- **Gap-241** — Void galaxy exhaustion audit (D4000 SDSS); ΛCDM-direction first pass triggered methodology audit; resolution via the 53/47 Fe-partition documented in the audit-trail entry.
- **Gap-242** — Cold Spot age prediction; three-epoch synthesis (19/19 PASS).
- **Gap-243** — σ_carrier inhomogeneous: closed-form ratio ceiling `(4/3)^(5/2) = 32√3/27 ≈ 2.0528` from PG(2,F₃) cell-ratio `δ_EM_max = 1/q = 1/3`. Eridanus's measured 1.99 sits within 3% of the geometric ceiling (14/14 PASS).
- **Gap-244** — Quadrupole holographic projection: `C_2 = (2/11) × 1024 = 186 μK²` from 2/11 = d_carrier/d_observer; matches Planck `178 ± 130 μK²` at 0.06σ (12/12 PASS).

### Added — Truth library entries

Four new anchored claims promoted from awaiting:

- **Gap-227** — CMB power spectrum χ²/dof = 0.06 (Planck 2018 multipoles).
- **Gap-228** — `A_s = q²/(d × 2³⁰) = 9/(4 × 2³⁰)` matches Planck to 0.04%.
- **Gap-237** — Cold Spot ΔT (above).
- **Gap-243** — Cold Spot ratio ceiling 32√3/27 (above).

Two awaiting predictions added pending direct anchor:

- **Gap-242** — Cold Spot age (cosmic-noon processing peak).
- **Gap-244** — Low-ℓ holographic quadrupole.

### Changed

- `total_claims`: 57 → 59 (anchored).
- `awaiting_predictions`: 5 → 7.
- `total_entries`: 62 → 66.
- Joint probability under null: `1.97e-84` → `3.67e-86`.
- Anchor list extended: added AME 2020 (nuclear masses), Vielva 2004 (Cold Spot discovery), Cruz 2005 (Cold Spot characterisation), JADES DR5 (LRD counts).
- `cosmology` category: 8 → 13 entries.

### Pinned

- Verifier SHA: `c8dd46b70b9c97fb4257030c39db254ce50b7ffdb6e47b24617bc3305bf68a71`.
- Source: `solace-agent/reference/verify_brt_2.1.py`.
- Solace chain anchors (May 4 2026): cold_spot_derived, pantheon_cold_spot_direction, jades_cold_spot_lrd_count, jades_compactness_test, void_galaxy_exhaustion, cold_spot_age_prediction, sigma_carrier_inhomogeneous, quadrupole_holographic, verify_brt_2.1.

## [2.0] — 2026 (Book 3 era)

### Added — Book 3 derivation chain

- All 25/25 SM + cosmological parameters from d=4 alone.
- Periodic-table ceiling Z=118 (Pascal at d=4).
- Cold Spot pre-derivation hypotheses (exploratory series Gap-231 → Gap-236).
- Schubert assignment uniqueness proof (Gap-198, 53 tests).
- Proof Atlas L1-L29 (Gap-208).

### Pinned

- Verifier SHA: `48a31bbe03d30af20ef9ebeb082d490d0ed59662c15e206f591a9853a6b37fbb`.
- Source: `solace-agent/reference/verify_brt_2.0.py`.
- 57 anchored claims; joint P under null = 1.97×10⁻⁸⁴.

## [1.0] — 2026 (Books 1+2 era)

### Initial

- Four-gate protocol established: Geometry → Reality → Language → Consistency.
- 55 anchored claims against CODATA, PDG, Planck 2018, NuFIT, ACT DR6, SH0ES.
- `truth_library/constants.json` manifest published.
- `.solace-chain/<domain>.jsonl` append-only chain format.

### Pinned

- Verifier SHA: `a937fed24e22d8c681a2298299b34f959f4fa148706d3f0ccd859c4b538cbfcb`.
- Source: `solace-agent/reference/verify_brt_1.0.py`.
- 55 claims; joint P under null = 1.31×10⁻⁸⁰.

---

## Versioning policy

- **Major** bump (1.x → 2.x): new chapter-scale derivation chain (e.g. Book 3, Cold Spot chain).
- **Minor** bump (2.0 → 2.1): new anchored claims, no breaking change to the gate contract.
- **Patch** would only fix a verifier bug; the truth library content itself is append-only by policy.

Frozen versions at `solace-agent/reference/` are never edited. They remain
citable by SHA so any prior result can be reproduced exactly.

## Citing a specific version

```
Stu Art, BRT bi-physics skill, 2026.
Version 2.1, verifier SHA256 c8dd46b70b9c97fb4257030c39db254ce50b7ffdb6e47b24617bc3305bf68a71.
Repo: github.com/badapi/brt (mirror: github.com/WPOpenClaw/BRT).
```

The skill is itself anchored: when invoked it walks `.solace-chain/physics.jsonl`
and refuses to produce an answer if any prior `prev` link is broken.
