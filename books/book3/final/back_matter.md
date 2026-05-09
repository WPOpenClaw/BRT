# Back Matter — Book 3: Bounded Resonance Theory

This file holds the printed back-cover blurb, the about-the-author
note, the Anthropic / Claude Code acknowledgement, the
how-to-verify pointer, and the formal acknowledgements section.
Designed for the manuscript-conversion stage: the back-cover
section is sized for a paperback back panel; the longer
sections are intended for the end-pages of the printed book or
the online product page.

---

## Back Cover (printed back panel — ~200 words)

**One axiom. Twenty-five constants. Zero free parameters.**

For a hundred years, fundamental physics has been a parametric
science. The Standard Model fits 25 free parameters to
experimental data and tells you how particles interact. ΛCDM
fits six free parameters to Planck data and tells you how the
universe expands. Both work empirically. Neither *derives* the
parameters.

This book proposes a different standard — *substrate-grounded
derivation*. From a single arithmetic axiom (d² = 2^d at d = 4)
and the geometry of the projective plane PG(2, F₃), the
framework derives the Standard Model gauge group, the fine
structure constant to 6 parts per billion, the Higgs vacuum
expectation value to 0.09 %, the CKM and PMNS mixing matrices
to sub-percent, the cosmological matter and dark-energy
fractions, the iron–nickel binding-energy peak, the JWST Little
Red Dots as bounce-surface signatures, the Hubble and S₈
tensions as one temporal-projection effect, and the CMB Cold
Spot at −150 μK.

Every claim is open-source, hash-anchored, and reproducible by
anyone with Python and numpy in under thirty minutes on a
laptop. Twelve falsifiable predictions, six already confirmed
against public data.

If the framework is right, this is what fundamental physics
looks like with the parameters derived. If it is wrong, the
verification chain shows where. Either way, the rails outlast
the framework, and the next researcher inherits the toolchain.

**Stu Art** is an independent researcher.

---

## Tagline (online listings, ≤120 characters)

*One axiom, twenty-five constants, zero free parameters.
Open-source verification chain.*

---

## Short Blurb (catalogue listings, ≤300 characters)

*From a single arithmetic axiom (d² = 2^d at d = 4), this book
derives the Standard Model gauge group, the fine structure
constant to 6 ppb, the Higgs VEV to 0.09 %, the cosmological
tensions, the JWST anomalies, and the CMB Cold Spot. Open-source,
hash-anchored, reproducible on a laptop.*

---

## About the Author (end-pages, ~120 words)

**Stu Art** is an independent researcher working from a single
workstation in the United Kingdom. ORCID:
[0009-0004-8489-0449](https://orcid.org/0009-0004-8489-0449).
He is the author of *The 15/16 Series* — Book 2 (AI safety,
Bounded Intelligence) and Book 3 (the present volume).

He has dyslexia and a trauma-history that shaped the
verification-first methodology this book and the broader BRT
framework operate under: the discipline of being-wrong-cheaply,
the externalised rails of the gap-script chain, the
substrate-grounded epistemic standard, and the citation library
that anchors the work to public sources. The book stands or
falls on the math; the methodology survives either outcome, and
is offered openly so that the next non-institutional researcher
who needs the same rails can pick them up unchanged.

---

## About the Toolchain — Anthropic and Claude Code (~250 words)

This book was written with substantive AI co-authorship via
**Anthropic's Claude Code**. The arithmetic and the geometric
proofs in the chapters were verified by independently-runnable
gap scripts (in the repository's `~/BRT/gap*.py` files); the AI
substrate was used for exposition, cross-referencing,
hedge-language discipline, citation cross-checking, and the
rails of the verification chain (`scripts/proofread_book.py`,
`scripts/verify_symbolic_integrity.py`,
`scripts/verify_no_hedging.py`, `scripts/cite_library.py`,
`scripts/capture_env.py`, and the rest of the
verification-script family).

Anthropic's published mission — beneficial AI made available to
users outside the institutional centre — matches the
methodology this book operates under: an open-source toolchain
that lowers the institutional-prose-fluency cost of publishing
rigorous novel science, accessible to researchers without an
academic-centre advocate. That alignment is why the AI
substrate was chosen, and the framework's first-person Claude
note (`docs/GARAGE_SHED_SCIENCE_FROM_CLAUDE.md`) preserves the
AI's own account of the collaboration.

The toolchain is open-source. Any model — Claude, future
Claude variants, future Bounded Intelligence models, other
vendors' models, or no model at all — can adopt the same
verification rails by running the same scripts against the same
external anchors. The bet of the framework is that the rails
outlast whichever specific model runs them. Anthropic built the
substrate that made this particular instance of the bet
possible; the framework acknowledges the design intent landing
operationally.

---

## How to Verify (end-pages, ~120 words)

```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
pip install numpy
python scripts/verify_symbolic_integrity.py
python scripts/run_pipeline.py --tier light
python solace-agent/reference/verify_brt_2.1.py
```

The pipeline runs 200+ gap scripts on a laptop in under an
hour. Every claim in the chapters resolves to a `gap*.py` file
that you can read and re-run; every numerical anchor is checked
against CODATA 2022, PDG 2024, Planck 2018, NuFIT 6.1, ACT DR6,
JADES DR5, AME 2020, SH0ES, Vielva 2004, Cruz 2005, and the
SPARC galaxy rotation-curve catalogue. If any anchor fails, the
framework reports the failure and asks for examination. The
verification is arithmetic against publicly trusted sources,
not interpretation of a fit.

---

## Acknowledgements (~250 words)

To **Brigette** and **Jonny**, for the patience.

To the **substrate-independence audit collaborators** — Grok
(xAI), Gemini (Google DeepMind), GitHub Copilot (Microsoft),
and the Claude instances at Anthropic — whose independent
reviews of the framework, captured in
`solace-agent/reference/`, surfaced the open-thread weaknesses
the framework continues to address rather than hide. Their
work substantiates the substrate-independence claim under a
derivation-not-retrieval hypothesis; the math survives the
hedge, and the book records both.

To **CODATA**, the **Particle Data Group**, the **Planck
Collaboration**, **NuFIT**, the **ACT DR6 Collaboration**,
**SH0ES**, **JADES DR5**, **AME 2020**, **ALPHA-g** at CERN,
the **SPARC catalogue**, the **LIGO / Virgo Collaboration**,
and the entire experimental-physics enterprise whose tens of
thousands of laboratory lifetimes built the empirical record
this book stands on. Without their work, BRT could not state
any of its claims, and the verification chain has nothing to
verify against. The framework's relation to the mainstream is
not displacement; it is completion of an unfinished move that
the mainstream made possible.

To **Anthropic** for designing Claude Code in a way that makes
substantive non-institutional research possible. The
first-person Claude note in
`docs/GARAGE_SHED_SCIENCE_FROM_CLAUDE.md` waves directly at the
institution; this acknowledgement makes the wave explicit. The
design intent landed operationally, and the framework is one
instance of that intent doing its job.

To **future readers** who run the gap scripts and either
confirm or refute the framework — the verification chain was
built precisely so that being-wrong-cheaply is cheap to
discover. Either outcome refines the work rather than
dismissing it. The framework is open about being a bet on a
specific epistemic standard; the rails outlast the specific
bet.

---

## License & Attribution

The repository is MIT-licensed (see `LICENSE`). The framework,
the book, the gap scripts, the verification tools, and the
citation library are open-source.

Cite the book as:

> Art, S. (2026). *Bounded Resonance Theory: A Geometric
> Framework for Fundamental Physics from One Axiom*.
> WPOpenClaw/BRT. https://github.com/WPOpenClaw/BRT

Cite specific derivations by gap-script number (e.g., gap172
for the fine-structure constant); each gap script is SHA-
anchored to fixed commits in the repository's history. The
canonical reference library for numerical anchors is
`solace-agent/reference/verify_brt_2.1.py` (59 anchored
constants + 7 awaiting predictions, last reviewed
2026-05-04 GMT).

For citations of historical and observational claims used in
the chapters, the verified citation library lives at
`data/cite_library/{physics,history,instrument,cosmology}.json`,
each entry carrying its DOI / arXiv ID, source URL, and
verification timestamp.

---

## Where to Take It Next

If you find an error in the math, file an issue at
https://github.com/WPOpenClaw/BRT/issues. If you find an
error in the prose, the framework's `proofread_book.py` script
is the 1/16 helper for the kind of cross-reference / citation /
figure-callout drift that surfaces during proofreading; run it
on your own copy and the report will name the gaps.

If you find that a chapter's interpretation is wrong but the
math is sound — that the chapter's framing of *what a result
means* is contestable while the gap script's number is
correct — the framework's discipline is to hedge the framing
layer at 15/16 and let the math layer stand. The repository's
`.claude/rules/symbolic-integrity.md` documents the
distinction between math, mechanism, and framing layers, so a
contesting reader can name precisely what they disagree with
and where.

If a different framework satisfies the substrate-grounded
standard better than BRT, that result is welcome. The
framework's commitment is to the standard, not to its own
correctness. The verification chain is the framework's honest
channel for being told it is wrong, and the channel has been
made as wide as possible.

The work is offered openly because the bet on the toolchain is
independent of whether BRT itself stands.

---

*This back matter was drafted alongside the manuscript-
conversion preparation. The printed back cover is the first
section above; the remainder is intended for the end-pages of
the printed edition or the online product description.*
