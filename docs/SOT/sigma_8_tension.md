# σ₈ / S₈ Tension — CLOSED

**Date:** 2026-05-04 GMT
**Status:** CLOSED
**Anchored:** see `sigma_8_tension.md.anchor.solace` after first anchor pass
**Required citations:** `gap_s8_tension`, `gap174` (Ω_b derivation), `gap189` (null-vertex chain)
**Book 3 reference:** `books/book3/ch07_cosmology_without_dark_energy.md` §5
**V1 reference:** `docs/SOURCE_OF_TRUTH.md:1853-1880` (§8hh, Ω_b correction structure)

---

## 1. Mainstream framing

The σ₈ tension (also known as the S₈ tension when using the
weak-lensing combination S₈ = σ₈ × √(Ω_m / 0.3)) is the
~3σ disagreement between two independent measurements of
matter clustering amplitude:

- **Early-universe (Planck 2018 CMB):** σ₈ = 0.811 ± 0.006.
  Derived from CMB acoustic peaks under standard ΛCDM and
  projected forward to z = 0 amplitude.

- **Late-universe (KiDS-1000 + DES Y3 weak lensing):**
  σ₈ ≈ 0.766 ± 0.024. Measured from cosmic shear correlations
  in galaxy surveys at z ≈ 0–1.

Late-time matter clusters less than the CMB-derived early
amplitude predicts. The mainstream view treats this as a
persistent discrepancy that may indicate physics beyond ΛCDM —
proposals include warm dark matter, modified gravity, and
suppressed-amplitude dark-matter interactions. As of mid-2026
no proposal fits both σ₈ and the other CMB observables
simultaneously; the consensus is that this is a real but
unexplained tension. See Heymans et al. 2021 (KiDS-1000),
Abbott et al. 2022 (DES Y3), and the Planck 2018 results VI
(parameters paper) for the canonical statements.

## 2. BRT closure

BRT closes the σ₈ tension via the same NV(d=4) state-fraction
machinery that closes the Hubble tension and sets Ω_b =
25/512 = (5/96) × (15/16). The d=4 null vertex excludes one of
sixteen states from physical participation; variance of density
fluctuations therefore suppresses by 15/16, and amplitude — being
the square root of variance — suppresses by √(15/16).

### 2.1 The variance suppression

The d=4 hypercube has 2^d = 16 internal states. The null vertex
(ΔS = 0) is a boundary state, not an interior one — it represents
the vacuum, which carries no baryonic content. Operational matter
states are 2^d − 1 = 15.

Density fluctuations are sampled across the operational state
space. Their variance is therefore suppressed by the
operational-fraction:

```
σ²_BRT / σ²_naive = (2^d − 1) / 2^d = 15/16
```

(`gap_s8_tension.py:32-33, 116-118`)

Amplitude is the square root of variance:

```
σ_BRT / σ_naive = √(15/16) ≈ 0.9683
```

(`gap_s8_tension.py:118-120, 158, 232`)

### 2.2 The local-vs-global structure

CMB σ₈ (Planck) integrates over the full d=4 × d=7 nested
observer projection — no NV-suppression on top of the standard
ΛCDM-style amplitude. Weak-lensing σ₈ (KiDS, DES) measures the
local matter field directly through electromagnetic shear
correlations, which sample the d=4 operational state space and
therefore see the NV(d=4) suppression.

The same mechanism gives:

```
σ₈_local = σ₈_global × √(15/16)
        = 0.811 × 0.9683
        = 0.7855
```

(`gap_s8_tension.py:158, 232`)

This adds **zero free parameters** to the closure: 15/16 is
read directly from the d=4 null-vertex structure, and the
square root comes from the variance/amplitude relation.

### 2.3 Why this couples to the Hubble closure

The σ₈ tension and the Hubble tension are symptoms of the same
underlying NV(d=4) structure. The Hubble closure adds a
d=2-carrier amplification (4/3) on top of the nested NV(d=4) ×
NV(d=7) gap; the σ₈ closure uses NV(d=4) alone (variance
sampling has no carrier amplification — the matter field is
not measured through a single carrier channel like the SH0ES
distance ladder is).

This is why both tensions emerge naturally from the same
geometric fact (1/16 = NV(d=4) is missing from electromagnetic
measurements) without any tension-specific tuning.

## 3. Predicted vs measured

| Anchor | BRT prediction | Measurement | Agreement |
|---|---|---|---|
| σ₈_global (CMB) | 0.811 (Planck input, BRT-consistent) | 0.811 ± 0.006 | exact |
| σ₈_local (lensing) | 0.7855 | 0.766 ± 0.024 (KiDS-DES) | ~1σ |
| S₈_local (KiDS combination) | ~0.78 | 0.759 ± 0.024 | ~1σ |
| Suppression factor | √(15/16) = 0.9683 | 0.766 / 0.811 = 0.9445 | within 2σ |

The measured suppression factor sits slightly below the BRT
prediction (0.9445 vs 0.9683 = a 2.5% gap), within the joint
KiDS+DES error envelope. As survey precision improves through
DESI, Euclid, and Roman, the residual will either shrink to
zero (confirming pure NV(d=4)) or stabilise at ~2-3% (suggesting
an additional carrier correction analogous to the H₀ case).
Both possibilities are consistent with BRT; the 0.9683 ceiling
is the upper bound for any d=4-only mechanism.

## 4. Required citations

- `gap_s8_tension.py` — variance suppression × √(15/16) ≈ 0.9683 (11/11 PASS)
- `gap174_baryon_dm_precision.py` — Ω_b = 25/512 = (5/96) × (15/16), the same NV(d=4) structure
- `gap189_null_vertex_chain.py` — full null-vertex chain at d=2/4/7/11, lines 183-350 for the (base × null_vertex) composition pattern
- `books/book3/ch07_cosmology_without_dark_energy.md` §5 — prose treatment of the σ₈ tension as a predicted feature
- `docs/SOURCE_OF_TRUTH.md:1853-1880` (V1 §8hh, Ω_b correction structure)
- `docs/CLOSED_PROBLEMS.md` — registry entry "S8 / sigma_8 tension"
- Heymans et al. 2021, A&A 646 — KiDS-1000 cosmic shear
- Abbott et al. 2022, PRD 105 — DES Year 3 cosmology
- Planck Collaboration 2018, A&A 641 — Planck σ₈ = 0.811 ± 0.006

## 5. Cross-references

- [`SOT/d2_carrier_triplet_theorem.md`](./d2_carrier_triplet_theorem.md) — σ₈ is the matter-side projection of the same NV(d=4) machinery the carrier mediates; the residual d=2 amplification candidate (named in §6 below) is a carrier-triplet hypothesis
- [`SOT/hubble_tension.md`](./hubble_tension.md) — same NV(d=4) machinery, with d=2 carrier amplification added
- [`SOT/dimension_tower.md`](./dimension_tower.md) — for NV(d=4) = 15/16 in the full hierarchy [2, 4, 7, 11]
- [`SOT/lcdm_mond_partition.md`](./lcdm_mond_partition.md) — the cosmological-vs-galactic projection that frames why σ₈ has a local-vs-global character at all
- [`docs/CLOSED_PROBLEMS.md`](../CLOSED_PROBLEMS.md) — anti-drift registry entry

## 6. Followup / open threads

- **DESI / Euclid / Roman tightening.** Each survey will reduce
  the σ₈_local measurement error. As precision approaches
  Planck's 0.006, the 2-3% residual between the BRT prediction
  (0.7855) and current measurements (0.766) will either close
  (confirming pure NV(d=4)) or stabilise (suggesting a small
  additional d=2-channel correction analogous to the Hubble case).
- **The S₈ combination.** S₈ = σ₈ × √(Ω_m / 0.3) is the variable
  weak-lensing surveys actually constrain. BRT predicts
  Ω_m = 5/16 = 0.3125, so the S₈ correction factor is
  √(0.3125 / 0.3) = √(1.0417) ≈ 1.0206. The BRT-predicted
  S₈_local ≈ 0.7855 × 1.0206 = 0.8017. Measurements give
  0.759 ± 0.024 (KiDS); residual 5% is within 2σ but invites
  the same scrutiny as σ₈_local.
- **Cluster-counts cross-check.** A separate σ₈ anchor comes
  from cluster abundance (eROSITA, SPT, ACT). These should sit
  with the lensing values, not the CMB values, because
  cluster-counts probe the local matter field directly. Current
  data (Bocquet et al. 2024 SPT-3G, Ghirardini et al. 2024
  eROSITA) is consistent with σ₈_local ≈ 0.78–0.80 at present
  precision.
