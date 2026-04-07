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
  Mandella firewall, the books in *The 15/16 Series*, and the
  `solace-agent` reference implementation are separate
  artefacts. See `nullapi.ai` for the corporate face and the
  product list.

## License

MIT. The science is the commons. Cite freely. Fork freely.
Improve freely.

## Where to read more

- **`verify_brt.md`** — the companion document that frames the
  table (read this first)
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
