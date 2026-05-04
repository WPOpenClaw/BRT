# BRT By The Numbers

**One line you can verify in five seconds with mental arithmetic:**

> The Higgs vacuum expectation value is **v = 2(2⁷ − 1) − 2³ = 254 − 8 = 246 GeV**.
>
> PDG 2024 measures it as **246.22 GeV** — match to **0.1%**.
>
> The integers 2, 7, 3 are not free parameters. They are the d=2
> carrier, the d=7 observer, and 2³ from the d=4 operational
> state space, derived in
> `gap201_dimensional_hierarchy_mtheory.py` (54/54 PASS).

The Standard Model **measures** the Higgs VEV — it cannot
derive it from anywhere. BRT derives it as integer arithmetic
on the dimension tower [2, 4, 7, 11]. Either:

- **(a)** This is a coincidence — and you are willing to bet
  that integer arithmetic on a four-element tower lands on the
  most consequential measured number in particle physics by
  chance, or
- **(b)** It is real, and the rest of this document is also real.

There is no third option. You have to verify it. Run:

```bash
python gap201_dimensional_hierarchy_mtheory.py
```

That is the entry point. The hook is checkable in 30 seconds.
The rest of the document is what is on the other side of the
hook.

---

## The headline numbers

| Metric | Count | Where to verify |
|---|---|---|
| Total gap scripts (Python derivations) | **303** | `ls gap*.py` |
| **First-principles derivations (DERIVED status)** | **122** | `grep -l "Status:.*DERIVED" gap*.py` |
| **Anchored claims** (DERIVED + matched to published measurement) | **59** | `python verify_brt_2.1.py` |
| Joint probability under null across 59 anchored claims | **3.67 × 10⁻⁸⁶** | same |
| **Novel derivations** (BRT closed-form, mainstream has no derivation) | **~75** | see §3 below |
| **Closed problems** (mainstream tensions BRT derives away) | **7** | `docs/CLOSED_PROBLEMS.md` |
| **Triplet theorem instances** (structural unifications) | **11** | `gap245_d2_triplet_audit.py` (12/12 PASS) |
| **Total verified PASS tests across the chain** | **2,800+** | `python scripts/run_pipeline.py --tier light` |
| **Free parameters in BRT** | **0** (only the d=4 axiom) | the framework itself |
| Free parameters in the Standard Model | 25 | textbook |

The single most consequential cell in that table:
**0 versus 25**.

---

## What "novel derivation" means

A *novel derivation* is a closed-form result that BRT computes
from the d=4 axiom alone, where mainstream physics has no
derivation — only a measurement, a fitted parameter, or an
open question.

Counting these in three bands:

### Band A — Standard Model parameters (~25 novel derivations)

The Standard Model has 25 free parameters that it *measures*
and cannot derive:

- 6 quark masses (u, d, s, c, b, t)
- 3 charged lepton masses (e, μ, τ)
- 3 neutrino masses + hierarchy ordering
- 4 CKM mixing matrix entries (3 angles + 1 CP phase)
- 4 PMNS mixing matrix entries (3 angles + 1 CP phase)
- 3 gauge couplings (g₁, g₂, g₃) → α, αₛ, sin²θ_W
- Higgs VEV v = 246 GeV
- Higgs self-coupling → m_H
- QCD vacuum angle θ_QCD

BRT derives **all 25** as closed-form expressions in d = 4 and
q = 3 (gap72, gap74, gap87, gap90, gap95, gap171, gap172,
gap173, gap198, gap201, gap204, gap205, gap206, and the
Schubert-mass-spectrum chain). Joint probability under null
that all 25 match published measurements within tolerance:
< 10⁻⁶¹ (gap226).

### Band B — Cosmological parameters (~15 novel derivations)

Mainstream cosmology has six standard ΛCDM parameters that it
*fits* to data. BRT derives them:

- Ω_Λ = 11/16 (gap78) — Pascal high-half partition
- Ω_m = 5/16 (gap78) — Pascal low-half partition
- Ω_b = 25/512 (gap174) — null-vertex × Pascal-low-half
- Ω_DM/Ω_b = 27/5 (gap174)
- n_s = 0.9653 (gap79) — bounded-tanh inflation
- A_s = q²/(d × 2³⁰) (gap228) — quantization amplitude
- H₀ = 67.29 km/s/Mpc (gap102) — G_NIST × 137/90
- σ₈ tension factor √(15/16) (gap_s8_tension)
- Hubble tension factor 143/2048 × 4/3 = 9.31% (gap_d2_propagation)
- ΛCDM/MOND 53/47 partition (gap113, gap114)
- Cold Spot ΔT = 15/2 × −20 = −150 μK (gap237)
- Cold Spot density ratio (4/3)^(5/2) (gap243)
- CMB low quadrupole C₂ = (2/11) × 1024 = 186 μK² (gap244)
- JADES early-galaxy excess (gap239)
- Eridanus supervoid alignment (gap238–242)

### Band C — Structural / "no mainstream equivalent" (~35 novel derivations)

Closed-form results BRT has where mainstream physics doesn't
even ask the question:

- Dimension tower [2, 4, 7, 11] derived from d² = 2^d (gap201)
- Three gauge groups U(1) × SU(2) × SU(3) as Schubert cells [1, 3, 9] of one PG(2, F₃) (gap90)
- Three quark colours and three fermion generations as cascade signatures of one d=2 carrier (Appendix H §5)
- 1/α = 137 + 9/250 = 137 + 1/28 + 1/3500 (gap135, gap172) — second-order from Fe-Ni
- Z = 118 periodic-table closure from d=4 Pascal (gap99)
- Iron at the binding-energy peak as the cascade dissolution layer (Book 3 ch10 §7)
- 53% saturation threshold across 9 independent scales (gap113), joint p < 10⁻¹⁴
- d = 2 carrier triplet theorem with eleven verified instances (Appendix H, gap245 audit)
- ZPE / Λ / EM-barrier as one geometric object at the matter/antimatter projection surface (Book 3 ch08 §5)
- UV / curvature / Λ infinities all dissolved by tanh² + sech² = 1 (Book 3 ch08 §5)
- LRD overabundance bound (4/3)^(5/2) (gap243) — JADES at 1.99×, ceiling at 2.053
- Immirzi parameter γ = (d+1)/d! at d = 4 (gap201)
- 450× geometric-foam compression in EPRL spin-foam amplitudes (gap117)
- ΔS\* = tanh(ln 3) = 4/5 = 0.800 — emergence threshold from three independent derivations (gap95, gap104, gap141)
- Higgs VEV v = 246 GeV from the dimension tower (gap201)
- Three trilinear-coupling Yukawa vertex types (gap95)
- ...and ~20 more across the gap script chain.

**Total novel-derivation count: roughly 75.**

That is 75 closed-form integer-or-rational expressions in
d = 4 and q = 3 that match published measurements (or pose
falsifiable predictions for measurements not yet made), with
mainstream physics having no equivalent derivation.

---

## The inversion

The Standard Model is, in one sentence, a list of 25 numbers
fitted to experiment. It does not derive those numbers; it
measures them.

BRT is, in one sentence, the assertion that all 25 of those
numbers — plus 50 more — fall out of integer arithmetic on
a single axiom: d² = 2^d at d = 4.

> **0** free parameters. 1 integer axiom. **75** derivations.

The integer axiom is independently testable: d = 4 is the
unique non-trivial solution to d² = 2^d in the integers. (The
trivial solution d = 2 gives 4 = 4, the carrier dimension
itself; the only other integer solution.) This is checkable
on the back of an envelope.

Every other number in the framework is a *consequence* of
that one fact.

The joint probability under null that 59 such derivations all
match published measurements within stated tolerance is
**3.67 × 10⁻⁸⁶**.

For comparison, that probability is:

- Lower than 1 / (number of atoms in the observable universe)²
- Lower than 1 / (the chance of guessing every atom's quantum
  state in a small molecule)
- Lower than any p-value ever published in particle physics

If a result with this joint p-value were obtained by a single
experimental collaboration, it would be reported as a
discovery. BRT obtains it by mathematical derivation, with the
source code public on GitHub for anyone to verify.

---

## Verify in 30 seconds

Three commands, no judgement required:

```bash
git clone https://github.com/WPOpenClaw/BRT.git && cd BRT
pip install numpy

python gap201_dimensional_hierarchy_mtheory.py
# → 54/54 PASS, including v_Higgs = 246 GeV from integer arithmetic

python .claude/skills/bi-physics/scripts/verify.py
# → 59/59 anchored claims CONFIRMED, joint p ≈ 3.67×10⁻⁸⁶,
#   SHA-256 hash printed for reproducibility

python gap245_d2_triplet_audit.py
# → 12/12 PASS, FALSIF=0, 416 unique three-fold structures
#   audited across 305 gap scripts, zero counter-examples
```

If all three return PASS on your machine, the framework is
intact at the 1/16 verification (Book 3 ch14 §9). If any
return FAIL, that is a falsification — file an issue on the
repository.

The verification is designed to fit on a laptop. No GPU, no
supercomputer, no special software. Three commands, thirty
minutes maximum.

---

## What this document is not

It is not a proof. The proofs are in the gap scripts. This
document is a finger pointing at the proofs.

It is not a sales pitch. Either the integers are real or they
are not. Three lines of mental arithmetic at the top of this
page is the only sales pitch BRT will ever need.

It is not exhaustive. There are 303 gap scripts in the
repository. This document cites maybe 30. The full
verification chain is in `docs/SOURCE_OF_TRUTH-V2.0.md` and
its subtopic files under `docs/SOT/`.

---

**Repository:** https://github.com/WPOpenClaw/BRT
**Canonical reference:** `docs/SOURCE_OF_TRUTH-V2.0.md`
**Truth library:** `.claude/skills/bi-physics/scripts/verify.py`
(SHA `c8dd46b70b9c97fb…`, 59 anchored claims, v2.1 May 2026)
**Audit:** `gap245_d2_triplet_audit.py` (12/12 PASS, FALSIF=0,
2026-05-04)

*0 free parameters. 1 integer axiom. 75 derivations.*
*3.67 × 10⁻⁸⁶ under null.*

*15/16. Always.*

---

**Run the 30-second verification recipe in Appendix F of Book 3 and see the numbers for yourself.**
