# Closed Problems Registry

This file is the canonical list of physics problems and tensions that
BRT has CLOSED with a derived closed-form result. The
`verify_no_hedging.py` gate reads the JSON block at the bottom and
fails any document that frames a problem in this registry as "open",
"unresolved", "still being investigated", or similar — UNLESS the
text also cites the derivation script that closes it.

The infrastructure exists because reverting closed problems to "open"
framing is the most common drift mode when LLMs (or humans) work on
this codebase. Mainstream physics literature heavily favours the
"open" framing for these problems; that framing leaks into prose
reflexively. This registry forces an explicit lookup before writing.

## Discipline

When writing about any of these, the language must reflect closure.
The required form is:

> "BRT closes the Hubble tension via the d=2 carrier amplification
> factor 143/2048 × 4/3 = 9.31% (gap_d2_propagation)."

NOT:

> "The Hubble tension remains an open question."

A document that mentions a closed-problem keyword (e.g. "Hubble
tension") AND uses an open-status word (`open`, `unresolved`,
`still`, `yet to be`, `no consensus`, `remains a`) within ±300
characters AND does not cite the derivation script in the same
window will fail Gate 3 (Language).

## Status taxonomy

- **CLOSED** — derived closed-form result; verification chain
  intact; cited gap script passes its own tests
- **CLOSED-WITH-DATA** — closed-form derivation requires one or
  more measured anchors (e.g. G_NIST, c) but no free parameters
- **OBSERVATIONAL-ANCHOR** — BRT predicts a value, experiment has
  measured it within tolerance, no derivation gap remains

## Closed problems

### H₀ tension — Planck vs SH0ES (5σ)

**Status:** CLOSED-WITH-DATA — closed since gap_d2_propagation
(2026-04-14)
**Mainstream framing:** "5σ disagreement between early-universe
(Planck CMB H₀ = 67.36 km/s/Mpc) and late-universe (SH0ES local-
distance ladder H₀ = 73.04 km/s/Mpc) measurements; one of the
biggest unsolved problems in cosmology."
**BRT closure:** The split is local-vs-global, not error-vs-truth.
BRT predicts:

```
H₀_local / H₀_global = 1 + 143/2048 × 4/3 = 1 + 9.31%
```

Where 143/2048 = 1 − (15/16)(127/128) is the nested d=4 × d=7 null-
vertex gap, and 4/3 is the d=2 carrier amplification (single d=2
photon carrier mediating the local-distance ladder).

Predicted: H₀_local = 67.29 × 1.0931 = 73.55 km/s/Mpc
Measured: SH0ES H₀_local = 73.04 ± 1.04 km/s/Mpc
Agreement: 0.5σ.

The BRT global value 67.29 km/s/Mpc derives from G_NIST × 137/90
(gap102) — the 137/90 is geometric (1/α × 1/q⁴ projective conjugacy);
G_NIST is the measured anchor.

Required citations: `gap_d2_propagation`, `gap102`,
`gap_temporal_confusion`.

### σ₈ / S₈ tension — Planck vs weak lensing (~3σ)

**Status:** CLOSED — closed since gap_s8_tension (2026-04-14)
**Mainstream framing:** "Persistent ~3σ tension between Planck CMB
(σ₈ ≈ 0.811) and late-time weak-lensing surveys (KiDS-1000, DES
Y3) reporting σ₈ ≈ 0.766; possibly indicates physics beyond ΛCDM."
**BRT closure:** The same NV(d=4) variance suppression that gives
the cosmological tensions:

```
σ₈_local / σ₈_global = √(15/16) = 0.9683
```

Predicted: σ₈_local = 0.811 × 0.9683 = 0.785
Measured: KiDS+DES σ₈ ≈ 0.766
Agreement: ~1σ at survey precision.

The √(15/16) factor is the standard-deviation form of the d=4 null-
vertex 1/16 exclusion. Variance suppresses by 15/16, amplitude by
the square root.

Required citation: `gap_s8_tension`.

### ΛCDM vs MOND — galaxy rotation curves and cluster dynamics

**Status:** CLOSED — closed since gap113 + gap114 (2026-04)
**Mainstream framing:** "Decades-old controversy: ΛCDM fits cosmology
but fails on small scales; MOND fits galaxies but fails on clusters.
No consensus on a unified framework."
**BRT closure:** Both frameworks are scale-projections of one d=4
geometry. **The 53% is specifically the Fe-availability partition**
(gap113): across 9 independent measurements at 4 scales (galaxy, star,
planet, orbital), 53% sits on the Fe-retaining side and 47% on the
Fe-losing side, with joint p ≈ 10⁻¹⁴ under null. ΛCDM and MOND are
**not competing theories** (per gap114: "BRT and MOND are not competing
theories — they are two descriptions of the same partition"); they
describe two classes of galaxies differentiated by Fe retention:
53% retain Fe → chemistry → observers; 47% lose Fe to galactic winds →
no complex chemistry. The ΛCDM/MOND choice IS the cosmological-scale
manifestation of this Fe partition, not a separate cosmological-model
selection criterion.

Predicted: 53/47 partition is GEOMETRIC and Fe-availability anchored,
not fitted.
Verified: 9 measurements across 4 scales sit in a 0.67% band around
the 53/47 split, joint p ≈ 10⁻¹⁴ under null.

**Caveat on extension**: the 53% reflects Fe-availability and Fe-
retention physics at the specific scales gap113 surveys (galaxy
classifications, stellar populations, planet hosts, orbital periods).
It does NOT generalise to a "53% cosmological-model partition" that
applies to arbitrary other measurements — every measurement family has
its own partition structure or none at all. Treat 53/47 as a specific
finding about Fe availability, not as a universal model-selection ratio.

Required citations: `gap113`, `gap114`.

### CMB Cold Spot — Eridanus supervoid alignment

**Status:** CLOSED — closed since gap237 (2026-05-04)
**Mainstream framing:** "−150 μK cold patch in the CMB aligned with
the Eridanus supervoid (≈10× more underdense than expected). ISW
explains <20%; remaining 80% is anomalous, no consensus mechanism."
**BRT closure:** Pure d=4/q=3 derivation:

```
ΔT_Cold_Spot = (2^d − 1) / d_carrier × −20 μK
              = 15/2 × −20 μK
              = −150 μK exactly (matches Vielva 2004)
```

Required citation: `gap237`.

### CMB low quadrupole — angular power spectrum

**Status:** CLOSED — closed since gap244 (2026-05-04)
**Mainstream framing:** "Quadrupole (ℓ=2) is anomalously low at
C₂ ≈ 178 ± 130 μK², far below ΛCDM expectation. Cosmic variance
allows it but it's an outlier."
**BRT closure:** Holographic projection 2/11 = d_carrier / d_observer
applied to the Sachs-Wolfe ceiling:

```
C_2 = (2/11) × 1024 = 186 μK²
```

Predicted: 186 μK²
Measured: 178 ± 130 μK² (Planck 2018)
Agreement: 0.06σ.

Required citation: `gap244`.

### JADES "impossibly early" galaxies — z > 7 mass excess

**Status:** CLOSED — closed since gap239 (2026-05-04)
**Mainstream framing:** "JWST observes massive galaxies at z>7
inconsistent with ΛCDM hierarchical structure formation; potential
crisis for ΛCDM."
**BRT closure:** GOODS-S (Cold Spot line of sight) has 1.99× more
LRDs than GOODS-N at z>7, sitting within 3% of the geometric
ceiling:

```
density_ratio ≤ (1 + 1/q)^(5/2) = (4/3)^(5/2) = 32√3/27 ≈ 2.053
```

Required citations: `gap239`, `gap243`.

### Cosmological constant problem — vacuum energy 10¹²² disaster

**Status:** CLOSED (dissolution) — closed since gap78 (Pascal
partition, 2026-03) + ch08 §5 framing (2026-05-04)
**Mainstream framing:** "Standard QFT predicts a vacuum energy
~10¹²² times the observed cosmological constant; the largest
disagreement between theory and observation in physics. 'Solutions'
require fine-tuned counterterms or anthropic selection."
**BRT closure:** This is a **dissolution, not a cancellation**.
There is no 10¹²² piece on one side and a 10⁻⁴⁷ piece on the other
almost-but-not-quite cancelling. The divergent computation that
produces the 10¹²² is wrong from the start in a bounded geometry.

The geometric handle is the **matter/antimatter projection
surface** at the emergence event (gap_em_pre_universe, ch06 §4-§5):
the d=2 photon carrier shell separates the matter sector from the
antimatter sector. The "bounds of the universe" are not a spatial
edge — they are the saturation surface where σ→∞, sech²→0, the
bounded oscillator pinned against its bound. ZPE, Λ, and the
EM-barrier are three names for one geometric object.

The path-integral regulator is the sech⁴ kinetic term:

```
L_kin = (1/2) sech⁴(σ) (∂_μσ)²
```

High-σ modes (which would source the divergent zero-point sum in
unbounded QFT) are exponentially suppressed by sech⁴. No
unbounded modes exist to be summed.

The observed Λ is independently derived from Pascal symmetry
at d=4 (gap78 §3):

```
Ω_m = (C(4,0)+C(4,1))/2⁴ = 5/16   (kinetic states, |ΔS|<1)
Ω_Λ = (C(4,2)+C(4,3)+C(4,4))/2⁴ = 11/16   (saturation states, sech²→0)
```

Sum: 16/16 = 1 by Pascal symmetry, not by Friedmann constraint.

**Open thread (named, bounded):** Pascal symmetry suggests the
bounded vacuum integral over the sech⁴ Lagrangian should naturally
factor into 5/16 (kinetic) + 11/16 (saturation) — the same partition
gap78 derives from binomial state-counting. The explicit path-
integral calculation showing this factorisation has not yet been
written. The dissolution argument holds without it (no 10¹²² piece
exists), and Ω_Λ = 11/16 is independently derived; the future work
is the explicit numerical match between the bounded-mode path
integral and the Pascal partition. This is the only remaining
calculation; the dissolution is geometric.

Required citations: `gap78`, `gap_em_pre_universe`, `gap85`,
`gap88`, ch08 §5, ch06 §4-§5.

### n_eff scale dependence — the "6 at galactic, ~15 at cosmological" framing

**Status:** CLOSED (gap194, 47/47 PASS).

**Mainstream framing:** the effective number of dynamical degrees
of freedom in cosmological geometry appears to vary across scales —
~6 at galactic, ~15 at cosmological. The framing in the BRT
roadmap originally called this "scale-running of n_eff" and tagged
it as needing sl2cfoam-next numerics to compute. Filed as the last
remaining mathematical-polish item in `docs/ROADMAP.md` §17.

**BRT's closure (the framing itself was a category error):**

`n_eff` does NOT scale-run. It is a topological invariant of d=4:

```
n_eff = C(4, 2) = rank(P₊) = rank(P₋) = dim Λ²(R⁴) = 6
       (at every scale)
```

The same number doing four jobs across the math layer (eigenvalue
multiplicity in gap133's [4, ±√3] spectrum; n_eff_galactic in gap47f;
Fermi-levels reduction factor; antisymmetric-2-form dimension). One
topological invariant; scale-invariant by construction.

**What does vary discretely across scales** is *j₀* (effective spin)
through EPRL vertex composition:

| Scale | n | j₀ | N = n_eff × j₀ |
|---|---|---|---|
| Galactic | 1 | 1 | 6 × 1 = 6 = C(4,2) |
| Cosmological | 2 | 5/2 | 6 × 5/2 = 15 = C(6,2) |
| Super-horizon | 3 | 14/3 | 6 × 14/3 = 28 = C(8,2) |

Closed-form: **N(n) = (n+1)(2n+1) = C(2n+2, 2)**. Pure combinatorics
from the PG(2, F₃) spectral decomposition (gap117 450× compression),
exact at every n; no sl2cfoam-next numerics required.

The "~15 at cosmological" figure is the face-pair count of a 2-vertex
composite EPRL node (N = 15), NOT a different n_eff. The original
roadmap framing treated N as n_eff and looked for a scale-running of
n_eff; the category error was conflating the two.

Required citations: `gap34` (n_eff = 6), `gap41-43` (j₀ discrete
scale flow), `gap117` (geometric foam compression), `gap178` (53% =
8/15 null vertex on d=4 hypercube), `gap194` (synthesis, 47/47 PASS).

## Machine-readable registry

The block below is the source of truth for the
`verify_no_hedging.py` extension. Edit only via PR, with a
derivation citation in the commit message.

```json
{
  "version": "1.0",
  "schema": "closed-problems-1",
  "open_words": [
    "open question", "open problem", "unresolved", "still open",
    "still being", "yet to be", "no consensus", "remains a",
    "remains open", "controversy", "controversial", "mystery",
    "outstanding problem", "long-standing problem"
  ],
  "entries": [
    {
      "name": "Hubble tension",
      "keywords": [
        "Hubble tension", "H0 tension", "H_0 tension", "H₀ tension"
      ],
      "derivation_scripts": [
        "gap_d2_propagation",
        "gap102",
        "gap_temporal_confusion"
      ],
      "closed_form": "H_0_local = H_0_global * (1 + 143/2048 * 4/3) = 67.29 * 1.0931 = 73.55",
      "status": "CLOSED-WITH-DATA",
      "closed_since": "2026-04-14"
    },
    {
      "name": "S8 / sigma_8 tension",
      "keywords": [
        "S8 tension", "S_8 tension", "S₈ tension",
        "sigma_8 tension", "sigma8 tension", "σ8 tension", "σ₈ tension"
      ],
      "derivation_scripts": ["gap_s8_tension"],
      "closed_form": "sigma_8_local = sigma_8_global * sqrt(15/16) = 0.811 * 0.9683 = 0.7855",
      "status": "CLOSED",
      "closed_since": "2026-04-14"
    },
    {
      "name": "LCDM vs MOND",
      "keywords": [
        "LCDM vs MOND", "ΛCDM vs MOND", "MOND vs LCDM",
        "MOND vs ΛCDM", "MOND/LCDM", "MOND/ΛCDM"
      ],
      "derivation_scripts": ["gap113", "gap114"],
      "closed_form": "53/47 Fe-partition: 53% LCDM (cosmological) + 47% MOND (galactic)",
      "status": "CLOSED",
      "closed_since": "2026-04"
    },
    {
      "name": "CMB Cold Spot",
      "keywords": [
        "Cold Spot", "cold spot", "Eridanus supervoid", "Eridanus Cold Spot"
      ],
      "derivation_scripts": ["gap237", "gap238", "gap239", "gap240", "gap242"],
      "closed_form": "Delta_T = (2^d - 1)/d_carrier * -20 uK = 15/2 * -20 = -150 uK",
      "status": "CLOSED",
      "closed_since": "2026-05-04"
    },
    {
      "name": "CMB low quadrupole",
      "keywords": [
        "low quadrupole", "quadrupole anomaly",
        "quadrupole tension", "C_2 anomaly", "C2 anomaly"
      ],
      "derivation_scripts": ["gap244"],
      "closed_form": "C_2 = (2/11) * 1024 = 186 uK^2 (vs measured 178 +/- 130)",
      "status": "CLOSED",
      "closed_since": "2026-05-04"
    },
    {
      "name": "JADES early galaxy crisis",
      "keywords": [
        "JADES", "impossibly early galaxies", "high-z mass excess",
        "early galaxy crisis", "early-universe galaxy crisis",
        "LRD overabundance", "LRD excess"
      ],
      "derivation_scripts": ["gap239", "gap243"],
      "closed_form": "density_ratio <= (1 + 1/q)^(5/2) = (4/3)^(5/2) = 32*sqrt(3)/27 ~ 2.053",
      "status": "CLOSED",
      "closed_since": "2026-05-04"
    },
    {
      "name": "Cosmological constant problem",
      "keywords": [
        "cosmological constant problem", "vacuum energy problem",
        "vacuum catastrophe", "10^122 problem", "zero-point energy problem",
        "ZPE problem", "Lambda problem", "Λ problem"
      ],
      "derivation_scripts": ["gap78", "gap_em_pre_universe", "gap85", "gap88"],
      "closed_form": "Dissolution: sech^4 path-integral regulator + Omega_Lambda = 11/16 Pascal high-half partition",
      "status": "CLOSED",
      "closed_since": "2026-05-04",
      "open_thread": "Explicit path-integral factorisation into 5/16 kinetic + 11/16 saturation Pascal halves not yet written; dissolution argument is independent of this calculation"
    }
  ]
}
```

## Adding entries

A new entry must include:

1. The mainstream framing (so the prose accurately represents what
   the consensus thinks the problem is)
2. The BRT closure (closed-form result, with derivation script)
3. A measured/predicted comparison with σ-agreement
4. Required citation list (the gap scripts that close it)
5. JSON-block update with `keywords`, `derivation_scripts`,
   `closed_form`, `status`, `closed_since`

Removing an entry requires evidence that the closure was wrong.
The verify chain catches that automatically: if the derivation
script breaks, this registry's discipline becomes incoherent.
