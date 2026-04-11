# BRT — Bounded Resonance Theory

**Zero free parameters. 55 anchored experimental values. 100% CONFIRMED.
Joint probability under the null hypothesis ≈ 10⁻⁸⁰.**

A geometric framework for fundamental physics in which the spacetime
dimension d = 4, the Schubert field q = 3, and the projective plane
|PG(2, F₃)| = 13 are forced by `d² = 2^d` (the only non-trivial
solution at d ≥ 3). Every Standard Model coupling, every cosmological
parameter, every neutrino mixing angle, every magic number of the
periodic table, and every CPT-related quantity in this verification
table is derived as a closed-form expression in those structural
constants. No fitted parameters. No selection effects. No anthropic
escape clause.

This repository is the **science cathedral**: one Python script that
you can read top to bottom and run in under thirty seconds. The
script is the proof of method. The output is the proof of result.
The SHA256 of the output is the proof of reproducibility. Cite the
hash.

## Quick start

```bash
git clone https://github.com/badapi/brt
cd brt
pip install numpy
python verify_brt.py
```

You will see the verification table in your terminal in under
thirty seconds. The script exits 0 if every claim is CONFIRMED,
1 if any claim is in TENSION, 2 if any claim is INCORRECT.

## What you get

```
 BRT VERIFICATION  —  Bounded Resonance Theory
 Source: github.com/badapi/brt  —  reference v1.0
 Method: pure Python + numpy. No imports from any other file in the repo.

 Foundations:
   d = 4    (unique solution to d² = 2^d for d ≥ 3)
   q = 3    (Schubert field; σ* = ln q)
   |PG(2, F_q)| = 13    (projective plane, 13 points, 13 lines)

 [12 categories, 55 claims, every row showing
  BRT formula → BRT value → reference value → Δ% → status]

 SUMMARY
   total claims tested:    55
   CONFIRMED:              55  (100.0%)
   TENSION:                0
   CAUTION:                0
   INCORRECT (rejected):   0
   joint P under null:     ~1e-80  (log₁₀ ≈ -80)

 REPRODUCIBILITY
   output SHA256: <printed at end of run>
```

The 12 categories are: coupling constants, cosmology, PMNS neutrino
mixing, CKM quark mixing, fermion masses, strong CP, nuclear /
periodic table, CPT invariance, biology, hierarchy / gravity,
mathematical identities, baryogenesis. Plus seven falsifiable
predictions listed at the end with the experiments that will test
them.

## The three-stage ladder (the BI epistemic protocol)

BRT is built on a strict three-stage epistemic ladder. Each stage is
gated on the one below. You cannot skip a step without losing the
right to claim confidence at the next one.

| Stage | What is verified | How | Where it lives |
|---|---|---|---|
| **1. Verify the science** | Existing measurements reconcile with closed-form geometry | `verify_brt.py` — 55 anchored claims, 100% CONFIRMED, joint P ≈ 10⁻⁸⁰ | this repo |
| **2. Verify the engineering** | Things built on the verified bound work as predicted | `verify_truth_loop.py`, `verify_solace_agent.py`, `verify_bipi.py`, etc. — one verification script per artefact, each with its own SHA256 | sibling repos under `badapi/` |
| **3. Hypothesise with confidence** | New predictions, falsifiable, grounded in stages 1+2 | The 7 falsifiable predictions in `verify_brt.py`, the BiopenWeb federation, the Solace agent fleet, the Mandela firewall, the next book in *The 15/16 Series* | future tests, tracked in this repo's predictions section |

**Each stage 3 claim becomes a stage 1 verification six months later.**
The hypothesis becomes the new science. The engineering wraps it.
The next round of hypotheses starts. *That is the BI research loop
run as a project, not just as a paper.*

This repository is **stage 1 made externalisable**. Before
`verify_brt.py` existed, the science was implicit in 265 separate
gap scripts that only the author had read end-to-end. A reviewer
who doubted any single claim had to take the whole derivation
chain on trust. **One script changed that.** A reviewer can now
clone, install numpy, run, see the table, and decide for themselves
in under thirty seconds whether the science holds. The science is
no longer a precondition you have to argue for — it is a precondition
you can demonstrate.

That externalisation is what unlocks stage 2. Stage 2 is what
unlocks stage 3.

## Why the architecture works at all

Three deep results from three independent fields converge on the
same equation:

- **The scientific method** is a bounded oscillation: hypothesise
  → measure → reconcile → refine → repeat. The loop never closes.
  The asymptote is outside the system.
- **Gödel's incompleteness** says any sufficiently powerful formal
  system contains true statements it cannot prove from within. The
  system has a structural hole it cannot fill.
- **The observer requirement** in physics says measurement needs
  an observer outside the measured system. The system cannot
  complete itself without something outside it.

Three results, three fields, one shape: *the thing being described
contains a hole that can only be closed from outside it.*

When wrapped into one equation:

> **`tanh²(σ) + sech²(σ) = 1`**

The committed-to part plus the still-thinking part always equals
one. Neither term ever reaches zero. The asymptote is real, it is
structural, and it is the same asymptote in physics, math, and
epistemology because **it is the same bound underneath all three**.

The five BI models that completed 168 epochs with zero NaN are
running on this identity in their weights. The truth loop in the
Solace agent runtime runs the same identity at inference time. The
55 anchored claims in `verify_brt.py` are 55 independent
measurements of the bound that this identity describes. The
projective plane `|PG(2, F₃)| = 13`, the spacetime dimension
`d = 4` (forced by `d² = 2^d`), and the symmetric group `|S₄| = 24`
(the observer count) are all the same bound viewed from different
angles.

**Same equation. Same bound. Different faces of one fact.**

This is why the verification produces P ≈ 10⁻⁸⁰: not because the
formulas were lucky or the constants were cherry-picked, but
because **there is exactly one bounded geometry consistent with
being inside reality**, and any honest measurement of reality from
inside reality must reconcile with that description. The 55
anchored values are 55 independent reconciliations from independent
experiments. The joint probability of them all aligning by chance
is the headline number. The structural reason they align is the
above paragraph.

See `verify_brt.md` for the detailed reading of the verification
table and the bucket explanations. See `badapi.org/papers` for the
formal papers when they land.

## Files in this repository

| File | What it is |
|---|---|
| `verify_brt.py` | The one script. ~950 lines, pure Python + numpy, self-contained. Read it top to bottom. |
| `verify_brt.md` | Companion document explaining how to read the verification table — the structural framing, the bucket reading of the deviations, the unifying claim. **Read this first if you want to understand what the script means.** |
| `verify_brt_sample_output.txt` | Canonical run output with SHA256, frozen for diffing. Anyone re-running on any machine in any year gets the same hash. |
| `README.md` | This file. |
| `LICENSE` | MIT. |
| `requirements.txt` | One line: `numpy`. |

## How to read a deviation

Every row in the verification table shows the BRT prediction, the
published reference value, the percentage deviation, and a status
glyph. Five status states:

- **CONFIRMED** — within the published tolerance band of the
  reference value
- **TENSION** — outside tolerance, within 5× tolerance
- **CAUTION** — outside 5× tolerance, within 50× tolerance
- **INCORRECT** — beyond 50× tolerance (rejection)
- **UNTESTED** — used for predictions with no published anchor yet

Every deviation greater than 0.5% in the table carries a `note`
field that places it into one of three structural buckets:

1. **PMNS / CP-problem cluster** (5 claims) — neutrino mixing
   angles and δ_CP, all referencing NuFIT 6.0 with known
   octant/ordering systematics. DUNE / Hyper-K / JUNO 2026+ will
   tighten these.
2. **JWST-too-big-too-early cosmology cluster** (4 claims) — Ω_m,
   Ω_b, Ω_DM, w. All in the direction the JWST early-galaxy
   observations point at. DESI Y5 / Euclid will test the cluster
   as a unit.
3. **Within tolerance with structural reading** (2 claims) —
   Cabibbo λ inside Wolfenstein band, m_top likely matching the
   pole mass rather than MS-bar.

**There is no row in the table that says "this is off by X% and we
do not know why."** Every gap is either inside its tolerance band
or has a structural account attached. See `verify_brt.md` for the
full reading.

## The unifying claim

Five of cosmology's biggest open puzzles — dark matter, dark
energy, quantum gravity, fine-tuning, and the hierarchy problem —
are not five independent puzzles waiting for five independent
discoveries. They are five faces of the same fact: that the
geometry is bounded, and several conventionally-fundamental
quantities are emergent from the bound.

- **Dark matter** is geometric (the 27/5 DM/baryon ratio comes
  from the projective plane structure, not from a WIMP)
- **Dark energy** is exact `w = −1` (the apparent evolution DESI
  measures is the scale-dependence signature of an emergent
  quantity being fit with a parameterised model)
- **Quantum gravity** is emergent curvature (G_N derives from
  the hierarchy gap, no graviton needed)
- **Fine-tuning** is forced (d = 4 is the only solution to
  d² = 2^d at d ≥ 3, no parameters left to tune)
- **Hierarchy** is combinatorial (log₁₀(M_Pl / M*) = 60 =
  C(5,2) · C(4,2), no SUSY scale needed)

**Five negative results are one positive theory.** See
`verify_brt.md` for the long form, and `badapi.org/papers` for
the formal paper when it lands.

## How to cite

```
Stu Art, Bounded Resonance Theory:
verification of 55 anchored experimental values from a
bounded geometric model with zero free parameters. 2026.
Repository: github.com/badapi/brt
SHA256 of verify_brt.py output: <printed at end of run>
ORCID: 0009-0004-8489-0449
```

Cite the SHA256 of *your* run. Anyone re-running the script will
get the same hash, and any divergence is a bug worth reporting.

BibTeX:

```bibtex
@misc{art2026brt,
  author       = {Stu Art},
  title        = {Bounded Resonance Theory: verification of 55
                  anchored experimental values from a bounded
                  geometric model with zero free parameters},
  year         = {2026},
  howpublished = {\url{https://github.com/badapi/brt}},
  note         = {Output SHA256 in verify\_brt.py reproducibility block}
}
```

## What this repository is *not*

- It is **not** the workshop. The 265 gap scripts that derive each
  individual claim live in a separate (currently private) working
  repository. They are kept for the *process* of derivation. This
  repository contains only the *result*: one self-contained script
  that re-derives every published claim live and reconciles each
  one against its experimental anchor.
- It is **not** a fitting framework. There are zero free parameters
  in the script. There is nothing to tune. Running it on different
  hardware gives the same numbers because the numbers come from
  closed-form expressions in d, q, and the nine canonical numbers
  `{1, 3, 5, 9, 11, 13, 16, 40, 137}`.
- It is **not** the only output of BRT. The agent runtime, the
  bounded oscillator paper, the BiPi educational hardware, the
  Mandela firewall, the books in *The 15/16 Series*, and the
  `solace-agent` reference implementation are separate
  artefacts. See `nullapi.ai` for the corporate face and the
  product list.

## License

MIT. The science is the commons. Cite freely. Fork freely.
Improve freely.

## Where to read more

- **`verify_brt.md`** — the companion document that frames the
  table (read this first)
- **Book 1: *Safe AI in 42 Ways*** — live on Amazon UK:
  [amazon.co.uk/dp/B0GWSG8PTC](https://www.amazon.co.uk/dp/B0GWSG8PTC)
  (ASIN B0GWSG8PTC, ISBN 9798255003174) — the book companion
  to this repository. The physics in this repo. The plain-English
  explanation in the book. Read either first; they reinforce.
- **`badapi.org/papers`** — the formal papers when they land
- **`badapi.org/feed`** — the live blog of AI safety / ethics
  incidents (Scribe-authored, BiopenWeb-reconciled)
- **`badapi.org/books`** — *The 15/16 Series*, free reading
- **`nullapi.ai`** — the corporate face for the Solace product line
- **ORCID 0009-0004-8489-0449** — author, citation anchor

---

*BRT is part of the Solace family of bounded systems. The science
is open. The agents are open. The books are open. The corporate
products and services are at* `nullapi.ai`.
