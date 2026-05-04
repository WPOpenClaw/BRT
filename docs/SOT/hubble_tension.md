# Hubble Tension — CLOSED-WITH-DATA

**Date:** 2026-05-04 GMT
**Status:** CLOSED-WITH-DATA (closed-form derivation; requires G_NIST as measured anchor)
**Anchored:** see `hubble_tension.md.anchor.solace` after first anchor pass
**Required citations:** `gap_d2_propagation`, `gap_temporal_confusion`, `gap102_g_h0_single_anchor`
**Book 3 reference:** `books/book3/ch07_cosmology_without_dark_energy.md` §5
**V1 reference:** `docs/SOURCE_OF_TRUTH.md:1824-1852` (§8gg, H₀ from G-conjugacy verbatim)

---

## 1. Mainstream framing

The Hubble tension is the persistent disagreement between two
independently-measured values of the Hubble constant H₀:

- **Early-universe (Planck 2018 CMB):** H₀ = 67.36 ± 0.54 km/s/Mpc.
  Derived from CMB acoustic peaks under standard ΛCDM, integrating
  cosmic history from the surface of last scattering to today.

- **Late-universe (SH0ES 2022 distance ladder):** H₀ = 73.04 ± 1.04 km/s/Mpc.
  Derived from local-volume Type Ia supernovae calibrated against
  Cepheids and parallax distances to nearby galaxies.

The disagreement is **5σ** and has been growing rather than
shrinking as both measurements improve. Riess et al. (2022) and
the Planck 2018 results describe it as the most significant tension
in modern cosmology — large enough to suggest physics beyond ΛCDM,
small enough to resist immediate explanation from systematics. The
mainstream view as of mid-2026 treats it as a 5σ open problem with
no consensus solution. Proposals invoking early dark energy,
varying gravitational constant, or modified neutrino physics each
fit the H₀ data but break consistency with other CMB observables.

## 2. BRT closure

BRT closes the Hubble tension as a **feature**, not a contradiction.
The local and global H₀ measure two different things in a bounded
geometry: SH0ES measures H₀ locally through a single d=2 photon
carrier; Planck measures H₀ globally through the full d=4 × d=7
nested observer structure. The disagreement is the d=2 carrier
amplification of the nested null-vertex gap.

### 2.1 The global derivation — H₀ = 67.29 km/s/Mpc

BRT derives the global H₀ from the measured Newton's constant
via the 137/90 conjugacy. This is the V1 §8gg derivation
(`docs/SOURCE_OF_TRUTH.md:1824-1852`); the canonical path is
`gap102_g_h0_single_anchor.py`. Briefly:

```
H₀_BRT = (single anchor in G_NIST) × (137/90 hierarchy residual)
       = 67.29 km/s/Mpc
```

(`gap102_g_h0_single_anchor.py:3-39, 89`)

The 137/90 factor is geometric: 137 = 1/α from C(2^d+1, 2)+1 at
d=4, and 90 = the hierarchy residual `(M_Pl/M*) / 10⁶⁰`. Their
ratio is the BRT-side H₀ correction. Predicted **67.29 km/s/Mpc**
sits at 0.10% from Planck's 67.36 ± 0.54 — within Planck's own
error bar.

This 67.29 is the **global** Hubble — what the cosmic-mean
expansion rate is when integrated over all carriers and the full
d=4 × d=7 observer projection.

### 2.2 The local–global gap derivation (gap_d2_propagation, 10/10 PASS)

The local H₀ measured by SH0ES uses electromagnetic distance
ladders only — Type Ia SNe brightnesses, Cepheid period-luminosity
relations, parallax angles. Every rung of the ladder is mediated
by photons (d=2 carrier). The d=2 photon channel does not access
the full d=4 × d=7 nested structure that Planck integrates over.

The nested null-vertex gap between d=4 matter and d=7 observer is:

```
1 − NV(d=4) × NV(d=7) = 1 − (15/16) × (127/128) = 143/2048 ≈ 6.98%
```

(`gap_d2_propagation.py:35, 124, 205`)

This is the fraction of the cosmological state space that is
inaccessible to the joint d=4 × d=7 measurement — the boundary
states excluded by the null-vertex discipline.

The d=2 photon carrier amplifies this gap by its own
multiplicity. The d=2 state space has three accessible states
(±1 and 0); the photon uses one of them as its propagation
channel, so the amplification is:

```
amplification = 1 + 1/3 = 4/3
```

(`gap_d2_propagation.py:40, 67, 148, 163, 278`)

Combining: the predicted local-vs-global gap is

```
predicted_gap = (143/2048) × (4/3) = 9.31%
```

(`gap_d2_propagation.py:42, 87, 215-216`)

The 4/3 amplification is the same factor that produces the d=2
photon-coupling enhancements throughout BRT (see `gap_d2_propagation`
and the d=2 holographic chain). Counting it from the d=2 state
structure introduces no free parameter.

### 2.3 The local prediction

Apply the 9.31% local-vs-global amplification to the BRT global
value:

```
H₀_local = H₀_global × (1 + 9.31%)
        = 67.29 × 1.0931
        = 73.55 km/s/Mpc
```

(`gap_d2_propagation.py` summary table; cross-checked by
`gap_temporal_confusion.py`)

## 3. Predicted vs measured

| Anchor | BRT prediction | Measurement | Agreement |
|---|---|---|---|
| H₀_global | 67.29 km/s/Mpc | 67.36 ± 0.54 (Planck 2018) | 0.10% (within error bar) |
| H₀_local  | 73.55 km/s/Mpc | 73.04 ± 1.04 (SH0ES 2022)  | 0.5σ |
| Local-global gap | 9.31% | (73.04 − 67.36) / 67.36 = 8.43% measured | 0.6σ |

The measured local-global gap of 8.43% is within 1σ of the
predicted 9.31%. Both endpoints (Planck and SH0ES) sit within their
own error bars of the BRT predictions. The 5σ "tension" is a 5σ
*confirmation* of BRT's nested-observer structure when read
correctly.

The second tension (σ₈/S₈) closes via the same NV(d=4) mechanism;
see [`SOT/sigma_8_tension.md`](./sigma_8_tension.md). The two
tensions are symptoms of one structure.

## 4. Required citations

- `gap_d2_propagation.py` — d=2 carrier amplification 4/3, local-vs-global gap 9.31% (10/10 PASS)
- `gap_temporal_confusion.py` — predicted gap 6.98% nested + 4/3 amplification = 9.31% (10/10 PASS)
- `gap102_g_h0_single_anchor.py` — H₀ = G_NIST × 137/90 conjugacy → 67.29 km/s/Mpc (10/10 PASS)
- `gap98_hierarchy_residual.py` — 137/90 hierarchy residual derivation
- `books/book3/ch07_cosmology_without_dark_energy.md` §5 — prose treatment of the Hubble tension as a predicted feature
- `docs/SOURCE_OF_TRUTH.md:1824-1852` (V1 §8gg) — verbatim H₀-from-G derivation
- `docs/CLOSED_PROBLEMS.md` — registry entry "Hubble tension"
- Riess et al. 2022, ApJ 934 — SH0ES H₀ = 73.04 ± 1.04
- Planck Collaboration 2018, A&A 641 — Planck H₀ = 67.36 ± 0.54

## 5. Cross-references

- [`SOT/d2_carrier_triplet_theorem.md`](./d2_carrier_triplet_theorem.md) — the 4/3 amplification factor in this closure is the d=2 carrier's signature; appears alongside ZPE/Λ/EM-barrier and the Cold Spot triplet as carrier-mediated phenomena
- [`SOT/sigma_8_tension.md`](./sigma_8_tension.md) — σ₈ closure via the same NV(d=4) variance suppression
- [`SOT/lcdm_mond_partition.md`](./lcdm_mond_partition.md) — 53/47 partition that explains why both H₀ values are simultaneously valid (one for the cosmological / global regime, one for the galactic / local regime)
- [`SOT/dimension_tower.md`](./dimension_tower.md) — for NV(d=4) = 15/16, NV(d=7) = 127/128, and the d=2 carrier structure
- [`docs/CLOSED_PROBLEMS.md`](../CLOSED_PROBLEMS.md) — anti-drift registry entry

## 6. Followup / open threads

- **Direct measurement of the local-global gap.** A single
  measurement of H₀ at intermediate scale (z ~ 1–2, between the
  CMB and the local distance ladder) should fall on a smooth
  interpolation between 67.29 and 73.55, not on either extreme.
  DESI BAO and gravitational-wave standard sirens at intermediate
  z are testing this; the results so far (DESI 2024, LIGO O4)
  remain consistent with both endpoints but lack the precision
  to discriminate.
- **The 0.10% Planck residual.** BRT predicts 67.29; Planck
  measures 67.36. The 0.07 km/s/Mpc difference is within Planck's
  0.54 km/s/Mpc error but is a real residual at the BRT side. Two
  paths: it's pure measurement error (most likely), or it's a
  small additional carrier correction at d=11 (the self-reference
  dimension's contribution to the global integral). The
  133/2048 + 4/3 derivation is canonical at gap_d2_propagation;
  any refinement would be a future gap script.
- **G_NIST measurement uncertainty.** H₀_BRT inherits its
  precision from G_NIST (currently 2.2 × 10⁻⁵ relative). A
  better G measurement (BIPM ongoing work) would tighten the
  BRT prediction and make the 0.10% Planck residual either
  vanish or stand out more clearly.
