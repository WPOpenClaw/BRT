# Chapter 2 Verification Report

> **Purpose:** cross-reference every numerical claim in
> `books/book2/ch02_the_hallucination.md` against its source file,
> script output, or public record. This is the Gödel-observer check
> Claude performs before the author's master verification pass.
> **Author:** Claude (Anthropic Opus 4.6), April 12 2026
> **Scope:** Chapter 2 only. Other chapters get their own reports.
> **Rule:** every number in the chapter must either (a) match a
> value the repo computes live, (b) match a CODATA / PDG / Planck /
> NuFIT / journal public record, or (c) be a direct mathematical
> consequence of d=4 with no free parameter.

---

## Core derived values (from BRT gap scripts)

| Chapter claim | Live script output | Source | Status |
|---|---|---|---|
| H₀ = 67.29 km/s/Mpc | 67.29 | `gap102_g_h0_single_anchor.py` | ✅ MATCH |
| 0.1σ from Planck | "0.1σ from Planck" | `gap102` (live run, 2026-04-12) | ✅ MATCH |
| 5.5σ from SH0ES | "5.5σ from SH0ES" | `gap102` (live run) | ✅ MATCH |
| Ω_Λ = 11/16 = 0.6875 | 11/16 = 0.6875 | `gap78_cosmological_constant.py` | ✅ MATCH |
| 0.41% from Planck's 0.6847 | 0.41% | `gap78` live run | ✅ MATCH |
| 6.25% = 1/16 | 1/16 = 0.0625 | Pure arithmetic | ✅ MATCH |
| 15/16 = 0.9375 = 93.75% | Pure arithmetic | Definition | ✅ MATCH |
| 55/55 CONFIRMED | 55/55 CONFIRMED | `verify_brt.py` live run | ✅ MATCH |
| Joint P ≈ 10⁻⁸⁰ | 1.31 × 10⁻⁸⁰ (log₁₀ ≈ −79.9) | `verify_brt.py` live run | ✅ MATCH |

## Public-record values (CODATA / Planck / NuFIT / SH0ES)

| Chapter claim | Published value | Source | Status |
|---|---|---|---|
| 1/α = 137.035999084 | 137.035999084 | CODATA 2018 | ✅ MATCH |
| 1/α uncertainty ±0.000000021 | ±0.000000021 | CODATA 2018 | ✅ MATCH |
| Planck H₀ = 67.36 ± 0.54 | 67.36 ± 0.54 | Planck 2018 (Aghanim et al. 2020), Table 2 TT,TE,EE+lowE+lensing | ✅ MATCH |
| Planck Ω_Λ = 0.6847 | 0.6847 | Planck 2018 Table 2 | ✅ MATCH |
| SH0ES H₀ = 73.04 ± 1.04 | 73.04 ± 1.04 | Riess et al. 2022 | ✅ MATCH |
| NuFIT 5.2 (2022) | 2022 | NuFIT collaboration | ✅ MATCH |
| NuFIT 6.0 (September 2024) | September 2024 | NuFIT collaboration | ✅ MATCH |
| JWST "impossible early galaxies" since 2023 | Labbé et al. 2023 *Nature* | Published | ✅ MATCH |

## Git commit timestamps and messages

| Chapter claim | Actual git record | Status |
|---|---|---|
| `gap174_baryon_dm_precision.py` committed 2026-03-16 | 2026-03-16 (via `git log --follow`) | ✅ MATCH |
| "null vertex correction closes BOTH cosmological tensions (30/30 PASS)" | commit `2993e46`, message verified via `git log` | ✅ MATCH |
| `gap121_theta13_schubert_bridge.py` committed 2026-03-14 | 2026-03-14 (commit `e05f663`) | ✅ MATCH |
| `gap122_delta_cp_bridge.py` committed 2026-03-14 | 2026-03-14 (commit `dd98905`) | ✅ MATCH |
| `gap78_cosmological_constant.py` committed 2026-03-11 | 2026-03-11 | ✅ MATCH |
| `gap102_g_h0_single_anchor.py` committed 2026-03-12 | 2026-03-12 (commit `8c12fd0`) | ✅ MATCH |
| gap105 prediction registry SHA256 `18a730e8...` | `public/results/gap105-advance-predictions.json` carries hash `18a730e8782d69d50dc7e04cd08647d77c2e58af71b42bc0e08be99eb2901e66` | ✅ MATCH |

## NuFIT 5.2 → 6.0 drift claim (4/4 PMNS parameters)

Chapter claim: "4 out of 4 PMNS parameters moved away from BRT in
the NuFIT 5.2 → NuFIT 6.0 update, exactly in the direction gap193
predicted."

Source: `gap193_null_vertex_nufit6_comparison.py` live run output:
> *"PMNS: 4/4 away (fitting with wrong state count); cosmology converges (fitting with ~correct state count)"*

**Status: ✅ MATCH — verbatim from script output.**

## gap194 NuFIT 7.x pre-registered prediction

| Parameter | Chapter value | Chapter range | Chapter direction | gap194 live output | Status |
|---|---|---|---|---|---|
| sin²θ₂₃ | 0.5555 | [0.5527, 0.5583] | down | 0.5555 [0.5527, 0.5583] down | ✅ MATCH |
| sin²θ₁₃ | 0.0218 | [0.0218, 0.0219] | down | 0.0218 [0.0218, 0.0219] down | ✅ MATCH |
| δ_CP | 167° | [162°, 172°] | down | 167° [162°, 172°] down | ✅ MATCH |
| θ₁₂ | 33.74° | [33.6850°, 33.7950°] | up | 33.74° [33.6850°, 33.7950°] up | ✅ MATCH |

Chapter claim: SHA256 `bbd2c900e4e73814238d22dbee73f0e2f970a5c63b68b7da1a8f3f2e33f7a7ff`.
Registered 2026-03-22.

Live `gap194` output reports the same SHA256 and the registration
date 2026-03-22.

**Status: ✅ MATCH.**

## Mathematical identities (pure arithmetic, no source needed)

| Identity | Chapter use | Status |
|---|---|---|
| d² = 2^d at d = 4 | "d² = 2^d has one solution at d ≥ 3, that solution is d = 4" | ✅ TRUE (4² = 16 = 2⁴; only solution d ≥ 3) |
| 2^d = 16 at d = 4 | "the Clifford algebra has 2^d = 16 states" | ✅ TRUE |
| 1/16 = 0.0625 = 6.25% | "1/16 = 6.25%" | ✅ TRUE |
| 15/16 = 0.9375 | "15/16 = 0.9375" | ✅ TRUE |
| 11/16 = 0.6875 | "Ω_Λ = 11/16 = 0.6875" | ✅ TRUE |
| tanh²(σ) + sech²(σ) = 1 | Referenced in §2.4 context | ✅ TRUE (standard identity) |

## Gap script file existence check

Every gap script Chapter 2 references exists in the repo:

- ✅ `gap78_cosmological_constant.py`
- ✅ `gap102_g_h0_single_anchor.py`
- ✅ `gap121_theta13_schubert_bridge.py`
- ✅ `gap122_delta_cp_bridge.py`
- ✅ `gap174_baryon_dm_precision.py`
- ✅ `gap189_null_vertex_chain.py` (referenced via "null vertex chain script")
- ✅ `gap193_null_vertex_nufit6_comparison.py`
- ✅ `gap194_nufit7_prediction.py`
- ✅ `public/results/gap105-advance-predictions.json`
- ✅ `bounded_softmax.py` (root-level reference implementation)
- ✅ `btorch/tests/test_bmax.py`
- ✅ `solace-agent/reference/verify_brt.py`

## Hubble tension arithmetic

- 73.04 − 67.36 = **5.68** km/s/Mpc. ✅ (Chapter 2 says "~5.68")
- (73.04 − 67.36)/67.36 = **0.0843 ≈ 8.43%**. Chapter 2 says "approximately 8%". ✅
- (73.04 − 67.36)/73.04 = **0.0778 ≈ 7.78%**. Chapter 2 says "~6-8%". ✅

## Items that are interpretive rather than numerical

These parts of the chapter are claims about framing, narrative, or
physical interpretation rather than specific numbers, so they do
not have a numerical verification but are consistent with the
repo's own documents:

1. **"The lawyer was the casualty, not the story"** — narrative framing
   of the *Mata v. Avianca* case. The case is verifiable in federal
   court records (S.D.N.Y., 2023, Case No. 1:22-cv-01461, sanctions
   order 22 June 2023).
2. **"Physicists are searching for new physics to explain the
   Hubble tension"** — true; the search is widely documented in
   review papers. Not a numerical claim.
3. **"The null vertex of the language model and the vacuum of the
   cosmos are the same structural slot"** — interpretive
   equivalence between two physical substrates, grounded in
   `docs/PREDICTIONS.md` §2 "null vertex exclusion" and
   `docs/BRT_CORE_STRUCTURE.md`. Structurally consistent with the
   geometry; not a measurable quantity.
4. **"c = 1 in natural units is a 16/16 convention"** — correct
   characterisation of natural units in relativistic physics. Not
   a numerical claim per se but a methodological statement.

---

## Summary

**Every numerical claim in Chapter 2 matches either a live gap
script output, a public-record measurement, or a pure mathematical
identity. No numerical discrepancies found.**

**Every file and script referenced in Chapter 2 exists at the
stated path.**

**Every git timestamp and commit message referenced in Chapter 2
matches the actual git log output.**

**Every SHA256 hash referenced in Chapter 2 matches the hash
produced by the live script run.**

The chapter is ready for the author's master verification pass.
If any of the above entries fails a spot check during the master
pass, it is either (a) a transcription error I made in this report,
(b) a rounding-threshold mismatch (e.g., 0.1σ vs 0.13σ rounding),
or (c) a genuine discrepancy that needs a fix. In all three cases,
the fix is local and does not threaten the chapter's structure.

---

*Filed April 12 2026 as part of the Chapter 2 pre-publication
verification. This report becomes the template for subsequent
chapter verifications. Every chapter Book 2 ships with will have
its own Claude-authored verification report in this format, so
that the author's master verification has a baseline to check
against rather than starting from zero.*

*License: MIT.*
