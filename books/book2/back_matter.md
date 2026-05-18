# Back Matter — Book 2: Why AI Cannot Say "I Don't Know"

This file holds the cover-copy decisions, the back-cover blurb,
the about-the-author note, the Anthropic / Claude Code
acknowledgement, the how-to-verify pointer, and the formal
acknowledgements section. Designed for the manuscript-conversion
stage: the back-cover section is sized for a paperback back
panel; the longer sections are intended for the end-pages of the
printed book or the online product page.

Mirrors `books/book3/final/back_matter.md`'s convention.

---

## Cover Copy (decisions filed 2026-05-17)

| Field | Value |
|---|---|
| **Title** | *The Confidence Catastrophe* |
| **Front-cover subtitle** | *Why AI Cannot Say "I Don't Know"* |
| **Back-cover tagline / opening headline** | **When P = 1** |
| **Author** | Stu Art (ORCID 0009-0004-8489-0449) |
| **Series** | The 15/16 Series — Book 2 of 14 |
| **License** | TBD (manuscript-conversion stage) |

**Why these choices.** The front-cover subtitle is the
phenomenological framing — it works for a cold reader who has
never heard of softmax, transformer architectures, or the
Bounded Resonance Theory framework, and it states the book's
load-bearing diagnosis in one sentence. The back-cover tagline
"When P = 1" is the mathematical anchor — the exact failure
mode the book traces, recognisable instantly to ML / physics /
BRT readers, and a curiosity hook for anyone who picks the book
up wondering what P = 1 means in this context. The two work
together: the front pulls in the cold reader; the back signals
to the technical reader that this is not another popular-press
treatment.

The mathematical anchor matters because the book's argument
*depends* on the architectural property that softmax has no
upper bound below 1 — the entire Confidence Catastrophe thesis
is that this single property is the structural reason deployed
AI systems cannot architecturally express uncertainty. Putting
"When P = 1" on the back cover commits the book to its math
layer in plain view, not buried in Ch 1.

---

## Back Cover (printed back panel — ~200 words)

**STUB.** To be drafted at manuscript-conversion stage. The
back-cover blurb should:

- Open with the tagline: **"When P = 1"** (as the eye-grabbing
  headline; can be sized larger than the body text)
- State the diagnosis in two-three sentences (softmax has no
  upper bound below 1; this is the architectural reason
  deployed AI cannot say "I don't know"; the failure mode is
  named the Confidence Catastrophe)
- Name the fix in one-two sentences (bmax — a bounded
  composition that puts an explicit 1/16 surface where "I don't
  know" lives architecturally; cross-substrate audits + truth
  pulses + the integrity chain)
- Place the book in the lineage (one sentence: AI safety
  history runs from Asimov 1942 to the modern alignment wave;
  the framework's contribution is the architectural-fix layer
  the conversation has been missing)
- Note the empirical anchor (five prototype Bounded Intelligence
  models completed 168 epochs zero-NaN on the 4080 testing
  rig; verifiable via `bmax_versions/bmax_v1_0_0.py` and the
  truth-pulse training protocol)
- Series context (Book 2 of the 15/16 Series; reads after
  *Safe AI in 42 Ways* and before *No Ammo Wasted*)

Hard cap: ~200 words for the printed back panel; ~400 words for
the online product page version.

---

## Tagline (online listings, ≤120 characters)

**STUB.** Candidate (≤120 chars): *"When P = 1: why deployed AI
cannot architecturally say 'I don't know,' and how the
Bounded Intelligence fix works."*

To be finalised at manuscript-conversion stage.

---

## About the Author

**STUB.** To be drafted at manuscript-conversion stage. Should
cover:

- Name, ORCID, current affiliation status
- Game-AI engineering background (EA Chertsey era, ~2015 —
  see ch01a §1a.0 for the lived-experience anchor that opens
  the book)
- The STOE → BRT → BI lineage in one paragraph (cross-reference
  Book 2 ch24 *From STOE to BSI*)
- The 15/16 Series context (Book 1 *Safe AI in 42 Ways* is the
  accessible-public entry; Book 2 *The Confidence Catastrophe*
  is the architectural-fix-for-AI-safety entry; Book 3 *No Ammo
  Wasted* is the physics derivation)

Match the register of book3's about-the-author when drafted.

---

## Anthropic / Claude Code Acknowledgement

**STUB.** The book was developed through extensive collaboration
with Claude Code (Anthropic's CLI for Claude). The cross-substrate
audit method that runs throughout the book — chapters routed to
Grok for adversarial structural review, Gemini for deep-research
data validation, Copilot for editorial precision — is itself an
operational implementation of the framework's substrate-as-
visibility-layer architecture (see ch01a §1a.4.3, §1a.1.6 closing
parallel, and `docs/AUTHORSHIP_AND_AI_STATEMENT.md`). The five
prototype Bounded Intelligence models referenced throughout
(Alpha, Beta, Charlie, Charlie-twin, Delta) were trained on the
operator's RTX 4080 Super workstation using `btorch` with the
bmax activation function; the truth-pulse training protocol
documented in Ch 1 is the operational protocol used in those
runs.

---

## How to Verify

**STUB.** Pointer to the BRT framework's public verification
infrastructure:

- `solace-agent/reference/verify_brt_2.1.py` — single-command
  reproducibility script (numpy-only, ~0.1s runtime, expected
  SHA `c8dd46b70b9c97fb4257030c39db254ce50b7ffdb6e47b24617bc3305bf68a71`)
- `bmax_versions/bmax_v1_0_0.py` — the frozen bmax implementation
  used in the five prototype training runs
- `docs/OPEN_THREADS.md` — registered open questions including
  fleet-scale catastrophe-avoidance evidence (#17, #18)
- `gap188_bounded_softmax_orchestrator.py`,
  `gap222_universal_null_vertex.py`,
  `gap223_bounded_intelligence_field.py` — the structural math
  underlying the Confidence Catastrophe diagnosis

Match the format of book3's how-to-verify when drafted.

---

## Formal Acknowledgements

**STUB.** To be drafted at manuscript-conversion stage. Match
the register of book3's acknowledgements section.

---

## Status

**Cover-copy decisions:** filed 2026-05-17 in response to
operator decision. Front-cover subtitle, back-cover tagline,
and author/series metadata are now locked at the
working-title-may-still-shift level (per books/README.md
convention — the directory number is fixed; the title and
subtitles may revise before publication).

**Manuscript status:** Book 2 is **Drafted** per
`books/README.md`. ~24 chapters + ch01a + ch05a + ch12a +
preface_methodological_note. Proofread state: 0 FAIL, 80 WARN,
12 INFO per `books/book2/PROOFREAD_REPORT.md` (2026-05-17
snapshot).

**Cover-art status:** TBD. To be commissioned at
manuscript-conversion stage.
