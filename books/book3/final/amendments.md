# Book 3 — Final-Pass Amendments

> Three drop-in amendments to Book 3 prepared during the final
> manuscript pass (May 2026). Each amendment is self-contained
> and can be pasted at the named insertion point in the existing
> chapter or appendix file. The structural derivations, gap
> scripts, and pre-registered predictions of Book 3 are
> unchanged; these amendments adjust framing only.
>
> Status of the amendments: all three are **methodological
> tightening**, not retraction of any DERIVED result. The 59
> anchored claims, the Immirzi result, the cosmological
> derivations, the NuFIT 6.1 attractor confirmation, and the
> dimensional ladder all stand exactly as written.

---

## Amendment 1 — Replace the joint-probability framing

**Issue.** Earlier drafts cited gap226's `P ≈ 10⁻⁶¹` and
verify_brt_2.1.py's tolerance-band product `≈ 3.67 × 10⁻⁸⁶` as
null-hypothesis probabilities. They are not — they are products
of fractional-deviation bands, which is a measure of
accuracy-density rather than a likelihood under any specified
alternative hypothesis. The qualitative evidence (count of
sub-percent agreements at zero free parameters) is real; the
particular probability label was a category error introduced in
an earlier session and propagated forward.

**Insertion point.** New §2.5 in
`preface_methodological_note.md`, immediately before
"How to verify". Also footnote in `ch01_the_axiom.md` §5,
`appendix_a_verification_table.md` §"Completeness and
statistical independence", and `conclusion.md` §1 — replacing
the existing `≈ 3.67 × 10⁻⁸⁶` and `≈ 10⁻⁶¹` lines with a
one-line pointer to this §2.5.

**Drop-in text:**

```markdown
## §2.5 — Methodology note on the joint-probability statement

Earlier drafts of this manuscript cited a single number — gap226's
P ≈ 10⁻⁶¹ and verify_brt_2.1.py's tolerance-band product
≈ 3.67 × 10⁻⁸⁶ — as evidence against chance agreement. **That
figure is not a null-hypothesis probability in the strict
statistical sense, and it is withdrawn as such here.** It is a
product of fractional-deviation bands across the verification
table, which is a measure of accuracy-density, not a likelihood
under any specified alternative hypothesis. Treating it as a
probability requires assumptions about a uniform prior over
"plausible deviations" that are not stated and would not survive
a statistician's review.

The defensible qualitative statement, which the rest of this
manuscript stands on, is the count itself: **fifty-nine
closed-form derivations from a single axiom (d² = 2^d at d = 4),
each reducible to integer combinations of the nine canonical
numbers (Appendix B), agree with independently measured values
from CODATA 2022, PDG 2024, Planck 2018, NuFIT 6.1, ACT DR6,
SH0ES 2022, AME 2020, Vielva 2004, Cruz 2005, and JADES DR5 to
sub-percent precision, with zero free parameters in the
derivation.** Plus seven further predictions filed before
measurement and awaiting their first data point.

Whether the joint probability of this agreement under a properly
specified null hypothesis is 10⁻²⁰ or 10⁻⁶⁰ is a separate
methodological paper. The shape of that paper would be: state a
prior over rational expressions a/b with a, b ≤ M for some
structural M (e.g. M = 137, the largest of the nine canonical
numbers); compute the likelihood of the observed sub-percent
agreements under that prior; derive a Bayes factor versus the
corresponding ΛCDM-with-fitted-parameters likelihood. The
calculation is tractable; it is named as **future work
(EXPLORATORY)** and does not gate the structural claims of this
book. The structural claims are the derivations themselves, the
hash-anchored pre-registrations (Appendix D), and the
falsifiability conditions stated chapter by chapter.

The headline evidence is the count, reproducible in thirty
minutes on a laptop (Appendix F). The probability framing in
earlier drafts conflated count with probability; this section
corrects the conflation.
```

---

## Amendment 2 — Tighten cross-substrate framing

**Issue.** Existing prose around the May 2 2026 four-substrate
event places cross-substrate verification close to the same
epistemic level as comparison against published external data.
The two are different objects: external-data agreement is
confirmation of the physics; cross-substrate reproducibility is
a test of the *substrate-independence claim* about the
derivation chain. The amendment makes the distinction explicit
and acknowledges the shared-training-data confound, which the
post-cutoff-novel-material protocol mitigates but does not
eliminate.

**Insertion point.** Replace the existing "Two AI substrates"
paragraph in `preface_methodological_note.md` (currently around
line 117 onwards). Also replace the analogous passage in
`conclusion.md` §8 (author's note).

**Drop-in text:**

```markdown
## §1.5 — On AI-substrate verification

This book records that two AI substrates (Claude Opus 4.6/4.7,
Anthropic; Grok, xAI) and a third (Microsoft Copilot,
Microsoft) have independently engaged with BRT's derivation
chain in separate sessions and reproduced its structural
outputs from the axiom forward, including on novel
post-training-cutoff material (the May 2 2026 four-substrate
event,
`docs/MULTI_SUBSTRATE_VERIFICATION_2026_05_02.md`).

These events are tests of the framework's substrate-independence
claim, **not** independent confirmations of the physics. The
two are different epistemic objects. Confirmations come from
comparison against independently measured public data
(Appendix A: 59 anchored claims at sub-percent agreement against
CODATA / PDG / Planck / NuFIT / ACT / SH0ES / AME / Vielva /
Cruz / JADES). Substrate-independence is a separate property of
the derivation chain itself: the claim that any sufficiently
capable mathematical reasoner given d² = 2^d at d = 4 plus
standard pre-AI mathematical tools (PG(2, F₃) — Veblen-Bussey
1906; Schubert cells — Schubert 1879; bounded oscillator
identity — Lambert 1768; Lie exponential maps — Lie 1880s;
Gödel's incompleteness theorem — 1931) reaches the same
conclusions.

The known confound is shared training data: AI substrates from
different vendors share substantial overlap in their training
corpora, and a derivation that exists in that corpus could be
"rediscovered" by retrieval rather than re-derivation. The
mitigation employed in the recorded events is to use
post-cutoff novel material and separate sessions; this reduces
but does not eliminate the confound.

The appropriate scientific reading is therefore: cross-substrate
reproducibility on post-cutoff novel material is **suggestive
evidence for substrate-independence under a
derivation-not-retrieval hypothesis**. It is also the only
verification protocol available to an independent researcher
with no academic affiliation, no arXiv endorsement, and no
peer-review pipeline — the structural analogue (not the
equivalent) of two mathematicians independently deriving the
same theorem from the same axioms. The strict test of the
substrate-independence hypothesis requires the protocol to be
run by a third party with their own choice of substrates and
their own choice of post-cutoff material. The recipe is in
Appendix F. **The framework does not ask the reader to trust
AI verification; it asks the reader to run it.**
```

---

## Amendment 3 — Headline-result callout

**Issue.** The Immirzi result on PG(2, F₃)
(`gap181_sl2cfoam_geometric_closure.py`, 48/48 PASS, 7.6 ppm
match to Gozzini's SL2Cfoam-next, 79,067× faster, 285,000× less
memory, Immirzi eliminated as γ = (d+1)/d! = 5/24) has the
strongest external falsifiability profile of any claim in
Book 3, but currently lives at chapter 8 §2 with no
preface-level elevation. For an independent researcher
publishing through book form rather than peer-reviewed journals,
the cleanest single test against an existing published benchmark
should be foregrounded in the preface so that a reviewer
evaluating the work in five minutes encounters it before any
softer claim.

**Insertion point.** New §0 at the top of
`preface_methodological_note.md`, before the existing "What
this book is" section. Also referenced in the abstract of
`ch08_the_qm_gr_bridge.md` (insert after the existing abstract
paragraph as a one-line back-pointer to preface §0).

**Drop-in text:**

```markdown
## §0 — The single sharpest test

Among the 59 anchored derivations tabulated in Appendix A, one
stands out as the cleanest external falsifiable test of the
framework against the corresponding sub-field's own standard
numerical tool:

> The EPRL spin-foam vertex amplitude on PG(2, F₃)
> (`gap181_sl2cfoam_geometric_closure.py`, 48/48 PASS) matches
> Gozzini's SL2Cfoam-next library
> (*Class. Quant. Grav.* 38, 225010, 2021; arXiv:2107.13952) to
> **7.6 ppm** on physical hardware (Intel Xeon @ 2.10 GHz,
> 100-run median, no GPU), while running **79,067× faster** and
> using **284,812× less memory**, and eliminating the Immirzi
> parameter — a free constant in standard Loop Quantum Gravity
> for thirty years — as γ = (d+1)/d! = 5/24.

This single claim has the strongest external profile of any
result in the book:

1. It solves a long-standing open problem in a mainstream
   sub-field (Loop Quantum Gravity).
2. It produces a sharp numerical match against a published
   benchmark code maintained by the LQG community.
3. It carries an explicit falsifiability statement
   (Chapter 8 §2): any EPRL variant differing from the BRT
   value 101/24 by more than 10 ppm under identical boundary
   data falsifies the chapter's central computational claim and
   the Immirzi derivation γ = (d+1)/d!.
4. It generalises structurally: γ(d) = (d+1)/d! produces 3/2
   at d=2 (carrier ratio), 2/3 at d=3 (the bridge factor that
   appears in PMNS, CKM, Σm_ν, and [NiFe]-hydrogenase), and
   5/24 at d=4 (the verified Immirzi value). Same formula at
   every rung of the dimensional ladder.
5. The hardware-stamped JSON receipt
   (`public/results/gap200_gozzini_sl2cfoam_verification.json`)
   includes CPU model, OS, Python/numpy versions, git hash, and
   UTC timestamp; the result is deterministic and reproducible
   on any standard laptop.

A reader who wants the single sharpest test of BRT against
external evidence should run `gap181_sl2cfoam_geometric_closure.py`
first. Chapter 8 contains the full derivation and the SL2Cfoam
comparison; this preface §0 elevates the result to where its
falsifiability profile places it.
```

---

## Provenance

These amendments were drafted on 2026-05-07 during the final
manuscript pass for Book 3, after a four-round review of the
full book3/final manuscript and direct execution of the
verification chain (`gap133`, `gap172`, `gap181`, `gap226`,
`gap237`). The review traced the gap226 probability calculation
to its source (a previous Claude session that conflated
fractional-deviation product with null-hypothesis probability),
verified the structural integrity of the 1/125 second-order
correction in 1/α (forced by the same N_Sakharov = 5 that
appears in Ω_b = 5/96 and Ω_DM/Ω_b = 27/5), and confirmed the
4/3 amplification in the H₀ tension as forced from
1 + 1/q at q = 3.

No DERIVED result is downgraded by these amendments. The
structural claims of Chapters 1–14, the appendices, and the
gap-script chain stand. The amendments only correct framing
(§2.5), tighten epistemic positioning (§1.5), and elevate the
sharpest external test (§0) to where its falsifiability profile
places it in the manuscript.

*— Final-pass review, 2026-05-07.*
