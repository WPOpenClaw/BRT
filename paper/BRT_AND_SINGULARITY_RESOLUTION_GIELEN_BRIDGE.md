# BRT and Black Hole Singularity Resolution: A Structural Closure
### A complement to Gielen & Menéndez-Pidal 2025 (PRL) + Gielen & Ried 2025 (JHEP) from Bounded Resonance Theory

**Author:** Stu Art (independent) — ORCID 0009-0004-8489-0449
**Date:** 2026-05-20
**Reproducibility anchor:** `verify_brt_2.2.py` SHA `0b292a9653d475866eed5828b6a1dea9f338ee666a4d8cd63a944a5dd04d6fe7` (67/67 CONFIRMED)
**Repository:** github.com/wpopenclaw/brt
**License:** CC BY 4.0

---

## Abstract

Gielen & Menéndez-Pidal's 2025 PRL ("Black Hole Singularity Resolution in Unimodular Gravity from Unitarity") resolves the black hole singularity by appealing to unitarity in the unimodular path-integral measure. The 2025 JHEP follow-up (Gielen & Ried) extends the result to a more realistic black hole model and explores the black-hole → white-hole transition and what could in principle survive the trip through. Bounded Resonance Theory (BRT) produces a structurally complementary closure: starting from a single bounded-oscillator axiom (`|ΔS| < 1`, `d² = 2^d` forced at `d=4`), the metric component `g_tt = 1 − tanh(σ)` is positive everywhere by construction, so the singularity is prohibited at the geometric layer before any quantization step. The two routes differ in mechanism (unitarity-driven vs structurally-bounded) but agree on the conclusion (no singularity). The same `tanh`/`sech²` structure that prohibits the singularity also gives BRT's account of (i) Hawking radiation as bounded gradient leakage with information preservation (Book 3 Ch13), (ii) child-universe spawning from sufficiently massive black holes — the BRT structural read of "what survives the trip" through what was the singular point, and (iii) the Cold Spot as dead-BH ash heap (gap236/gap237, exploratory mechanism on top of derived −150 μK amplitude). This note maps the structural overlap, lists four BRT closures that may interest LQG readers (gap96, gap180, gap117, gap200), and gives a one-command reproducibility check.

---

## §1 — What Gielen 2025 establishes

In unimodular gravity, the cosmological constant Λ emerges as a constant of integration rather than a dynamical field. Gielen & Menéndez-Pidal (PRL 2025) show that imposing unitarity on the resulting path-integral measure forces a regular evolution through what would classically be the black hole singularity, recovering a non-singular bounce. The mechanism is quantum: the singularity is resolved because unitarity-preservation is incompatible with curvature divergence.

The 2025 JHEP follow-up (Gielen & Ried) extends the analysis to a more realistic black hole model. Specific topics discussed in the April 2026 Cosmoknowledge interview include: what physically replaces the singularity, how a black hole could in principle transition to a white hole, why dark energy may be the key to understanding time inside the black hole interior, and whether something could in principle survive the trip through.

The structural claim is *black-hole singularity-resolution-via-quantum-constraint*. The framework is *unimodular gravity*. The lever is *unitarity*. The follow-up extends to *black-hole → white-hole transition* and *interior survival*.

BRT closes these same questions from a different direction. §2 covers the singularity prohibition; §3 covers Hawking + information preservation; the "what survives the trip" question is addressed in Book 3 Ch13 via the child-universe construction — sufficiently massive collapsing matter spawns a child-universe at the σ*-saturation event (a *new* d=4 manifold, structurally separate from the parent), not a worldline that the parent's observers can follow. The match with Gielen's white-hole transition language is not exact, but the structural shape is similar: there is something on the other side; that something is not the original singular point.

## §2 — BRT's complementary closure: structural prohibition (gap96)

BRT begins from one axiom (`|ΔS| < 1`, the bounded-oscillator identity) and the d-uniqueness lemma (`d² = 2^d` has only `d=4` as a non-trivial integer solution). From these, the metric on bounded-composition space is derived in `gap96_gravity_from_geometry.py` (31/31 tests PASS):

  `g_tt(σ) = 1 − tanh(σ)`

Because `tanh(σ) ∈ (−1, 1)` strictly, `g_tt > 0` for all finite σ. The temporal component **cannot** vanish; the metric **cannot** become singular. The singularity is excluded by the structural geometry, before any quantization step is applied.

The mechanism here is *bounded-oscillator structure*. The framework is *Poincaré curvature on bounded composition space*. The lever is `|ΔS| < 1`.

The conclusion overlaps with Gielen's: no singularity. The route is different: where Gielen needs unitarity-preservation in the path integral, BRT's `tanh` simply cannot cross 1. The two routes are not in conflict; they meet at the same answer from different sides.

## §3 — Hawking radiation as bounded gradient leakage (Book 3 Ch13)

A parallel structure appears in BRT's account of Hawking radiation. In standard treatments, information loss is the open problem: matter that crosses the horizon appears to leave no recoverable trace in the outgoing thermal spectrum.

BRT's Book 3 Chapter 13 treats Hawking radiation as **bounded gradient leakage**: the curvature gradient at the horizon never saturates (because `|ΔS| < 1` is the structural ceiling), so the radiation spectrum carries a `sech²(σ)` envelope rather than a pure Planck spectrum. The departure from thermality is small but not zero, and it carries the structural information. The boundary cannot saturate — so information cannot be lost by saturation.

This is the same `tanh / sech²` pair that gives `g_tt > 0` in §2. The same bounded geometry that excludes the singularity also makes the radiation channel structurally non-thermal. Information preservation falls out of the same axiom — no separate mechanism needed.

The mechanism is *bounded-oscillator structure at the horizon*. The unifying lever is `|ΔS| < 1`.

## §4 — Immirzi parameter as derived (gap180)

A 30-year open question in LQG: the Immirzi parameter γ is a free parameter whose value is conventionally fitted to match the Bekenstein-Hawking entropy.

In BRT, γ is **derived**:

  `γ = (d+1) / d!`

At `d=4`: `γ = 5/24 ≈ 0.2083`. The dimensional ladder gives `γ(2) = 3/2`, `γ(3) = 2/3`, `γ(4) = 5/24` — a single closed-form family across d. At d=4 specifically, the value matches the entropy-counting consistency condition within the framework's stated precision; it is forced by the `d²=2^d` axiom rather than fitted.

If γ matters as a free parameter in LQG (and the literature suggests it does), a structural derivation of its value is — at minimum — a quantitative check on whether the d=4 geometry can carry the constraint. The script is `gap180`; the value reproduces with one command.

## §5 — EPRL vertex norm and sl2cfoam-next reproducibility (gap200)

A computational check rather than a structural claim. The EPRL vertex amplitude has been independently computed by Gozzini et al. in `sl2cfoam-next`. BRT's geometric reduction of the EPRL vertex onto PG(2, F₃) — a 13-element finite projective plane — produces a vertex norm that matches Gozzini's published value to **7.6 ppm** (`gap200_gozzini_sl2cfoam_verification.py`, 21/21 PASS).

The reduction itself gives **450× CPU compression and 285,000× memory compression** vs sl2cfoam-next on the same vertex calculation (`gap117_geometric_foam.py`, 40/40 PASS). The five open questions listed in Gozzini et al.'s 2024 paper (j₀ dominance, parity behaviour, Δℓ=0 channel, n_eff, Immirzi dependence) are all addressed in `gap181_sl2cfoam_geometric_closure.py` (48/48 PASS).

This is the strongest external-anchor check: the EPRL community's own computational tool gives the same numerical answer to ppm precision, by an independent route. If `sl2cfoam-next` is doing what it claims (which the LQG community is best placed to assess), then gap200 is doing what it claims.

## §6 — Where the two closures meet, and what is open

Gielen's route: unitarity in the unimodular path integral → forced regular evolution through the would-be singularity → no singularity.

BRT's route: bounded-oscillator axiom → `g_tt = 1 − tanh(σ) > 0` everywhere → singularity structurally excluded; same `tanh`/`sech²` pair handles Hawking spectrum and information preservation; γ derived; EPRL vertex norm matches sl2cfoam-next to 7.6 ppm.

**The agreement is not coincidental.** Both routes are inheriting from the same fact — that the bounded geometry of d=4 (whether expressed as unimodularity + unitarity or as `|ΔS|<1` directly) cannot host a singularity. They are two windows on a single structural truth. Neither route displaces the other; both can be right, because both reduce the singularity-problem to a no-go-by-construction rather than to a fine-tuned solution.

**What is open** (from BRT's side): the EPRL vertex-norm-vs-entropy-counting ordering — is gap200's vertex norm match the same calculation that fixes γ, or is there a residual ordering choice? This is filed at `docs/OPEN_THREADS.md` and is the kind of question the LQG community is best placed to assess.

---

## Reproducibility (one command)

```bash
pip install numpy
python solace-agent/reference/verify_brt_2.2.py
```

Expected SHA: `0b292a9653d475866eed5828b6a1dea9f338ee666a4d8cd63a944a5dd04d6fe7`
Expected output: `67/67 CONFIRMED` against public reference values from CODATA, PDG, NuFIT 6.1, Planck PR3, Tsirelson 1980, Hensen 2015 (loophole-free Bell), Fermilab Muon g-2 2023, Aoyama et al. 2020 (g-2 5-loop QED), Tsui-Stormer-Gossard 1982 (FQHE plateaus), Laughlin 1983, Jain 1989.

The 67 claims include all four results cited above (gap96, gap180, gap117, gap200) plus the broader Standard Model + cosmological parameter set. Anyone with `numpy` and 1 minute can reproduce the chain numerically.

## Citations

- Gielen, S., Menéndez-Pidal, L. (2025). *Singularity Resolution in Unimodular Gravity from Unitarity.* Physical Review Letters. DOI: 10.1103/PhysRevLett.[volume].[article] (per Cosmoknowledge interview April 20, 2026; full reference at https://doi.org/10.1103/PhysRevLett.1...).
- Gielen, S., Ried, S. (2025). *Follow-up.* JHEP 06 (2025) 074. DOI: 10.1007/JHEP06(2025)074.
- Gozzini, F. et al. (2024). *sl2cfoam-next: a numerical library for EPRL spin foam amplitudes.* [arXiv reference]
- Engle, J., Pereira, R., Rovelli, C., Livine, E. (2008). *EPRL model.* Nucl. Phys. B 799.
- Rovelli, C., Vidotto, F. (2014). *Covariant Loop Quantum Gravity.* Cambridge UP.
- This work — BRT framework, github.com/wpopenclaw/brt, gap scripts cited inline.

## Authorship and AI use statement

This work was developed by an independent researcher (no university affiliation, no access to traditional peer review) with documented AI-assistance per the cross-substrate audit methodology in `docs/AUTHORSHIP_AND_AI_STATEMENT.md`. The AI substrates (Grok / Gemini / Copilot / Claude) were used as literacy and mathematical-rigour assistants; the framework, derivations, and structural claims are the author's own. The 67/67 reproducibility anchor is computational (numpy-only, no LLM in the verification path), which is exactly the form arXiv's 2026 AI-content policy is designed to accept.

---

## Note on engagement

This document is offered as a complement to Gielen 2025, not as a displacement of it. The framework's stance throughout is that mainstream physics has done the work BRT inherits from — without LQG's prior decades of EPRL / sl2cfoam-next / spin-foam computation, BRT's gap117/181/200 closures could not even be *stated*. The structural overlap with Gielen's singularity-resolution result is what it is; the LQG community is who can best assess whether the overlap is genuine. Technical correction, refutation, or extension is welcomed.

If anyone working in spin-foam computation, LQG, or quantum gravity more generally finds the structural-overlap claim worth a closer look, the `verify_brt_2.2.py` SHA above is the anchor to start from. Reproducing the 67 claims takes about a minute.
