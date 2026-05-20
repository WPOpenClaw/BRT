# arXiv endorsement outreach tracker

Tracking endorsement requests for arXiv hep-th / gr-qc / quant-ph submissions.
Live document — append entries; do not rewrite history.

## Context

- **Why endorsement:** arXiv requires endorsement from an existing arXiv author in the target category before a first-time submitter can post to hep-th, gr-qc, or quant-ph.
- **Repository:** github.com/wpopenclaw/brt
- **Reproducibility anchor:** `verify_brt_2.2.py` SHA `0b292a9653d475866eed5828b6a1dea9f338ee666a4d8cd63a944a5dd04d6fe7` (67/67 CONFIRMED)
- **AI-disclosure policy compliance:** `docs/AUTHORSHIP_AND_AI_STATEMENT.md`

## Submission sequence (per `paper/PAPER_SERIES.md` priority)

| # | Paper | File | Categories | Endorsement needed? |
|---|---|---|---|---|
| 1 | EPRL compression | `paper/symbolic_acceleration_draft.tex` | cs.NA (primary), gr-qc, math-ph | **NO** — cs.NA does not require LQG-specialist endorsement |
| 2 | Consolidation (BRT) | `paper/BRT_CONSOLIDATION_2026.md` (compile via pandoc) | hep-th (primary), gr-qc, astro-ph.CO | **YES** — hep-th endorsement required |
| 3-7 | Follow-ons | per PAPER_SERIES.md | various | TBD per category |

**Strategy:** Paper 1 to cs.NA first builds a citable arXiv record + credibility. Paper 2 then uses Paper 1 as the existing-publication anchor when requesting endorsement.

## Endorser shortlist (filed 2026-05-20)

Ordered by likelihood of fit. Each endorser identified from recent arXiv work in EPRL / sl2cfoam-next / spin foams / LQG / unimodular gravity.

| Priority | Name | Affiliation | Why they may engage | Specific BRT overlap to cite |
|---|---|---|---|---|
| 1 | Francesco Gozzini | Centre de Physique Théorique, Marseille | Author of sl2cfoam-next; gap200 directly tests his tool | gap200 (vertex norm 7.6 ppm match), gap117 (450× compression), gap181 (5 open questions resolved) |
| 2 | Pietro Donà | Centre de Physique Théorique | sl2cfoam-next co-author; spin foam community | gap181 / gap200, EPRL on PG(2,F₃) |
| 3 | Steffen Gielen | University of Sheffield | His PRL 2025 unimodular-singularity result has direct structural overlap with gap96 + Book 3 Ch13 | gap96 no-singularity, Ch13 Hawking, bridge note already drafted |
| 4 | Eugenio Bianchi | Penn State | LQG black holes, entropy counting | gap180 Immirzi derivation, gap96 horizon structure |
| 5 | Alejandro Perez | Centre de Physique Théorique | LQG cosmology, Immirzi parameter | gap180 (γ = 5/24 derived), early-universe overlaps |
| 6 | Carlo Rovelli | Centre de Physique Théorique | LQG core architect | broader framework overlap |
| 7 | Hal Haggard | Bard College | Spin foam community, EPRL extensions | gap117/181/200 |
| 8 | Simone Speziale | Centre de Physique Théorique | Spin foam community | gap181 5-question closure |

**Outreach order:** send 3-5 requests in parallel (priorities 1-5). Expect 1-2 responses. One endorsement is sufficient.

## Endorsement request template (~250 words)

```
Subject: arXiv endorsement request — gr-qc / hep-th (BRT consolidation paper)

Dear Dr. [Name],

I am writing to request your endorsement for an arXiv submission in
[category]. I'm an independent researcher with no university affiliation,
which means I rely on direct contact rather than institutional channels
for first-time submissions.

The paper consolidates Bounded Resonance Theory (BRT), a framework that
derives the Standard Model + cosmological parameters from a single
bounded-oscillator axiom (|ΔS|<1, d²=2^d forced at d=4). The specific
overlap with your published work is [SPECIFIC CITE]:

- [If Gozzini/Donà]: gap200 reproduces the sl2cfoam-next EPRL vertex
  norm to 7.6 ppm by an independent geometric reduction onto PG(2,F₃).
- [If Gielen]: gap96 gives g_tt = 1 − tanh(σ) > 0 everywhere — a
  structural complement to your PRL 2025 unitarity result.
- [If Bianchi]: gap180 derives the Immirzi parameter γ = (d+1)/d! = 5/24,
  closing the 30-year open question structurally.

Reproducibility (one command):
  pip install numpy && python solace-agent/reference/verify_brt_2.2.py
  Expected SHA: 0b292a9653d475866eed5828b6a1dea9f338ee666a4d8cd63a944a5dd04d6fe7
  67/67 claims CONFIRMED against CODATA/PDG/NuFIT/Planck/etc.

Full source + the AI-assistance methodology required by arXiv's 2026
policy: github.com/wpopenclaw/brt + docs/AUTHORSHIP_AND_AI_STATEMENT.md

I'm not asking you to endorse the framework's claims — only to verify
that the math reproduces and that the submission is plausible enough
for arXiv to consider. If the math fails, your endorsement should
fail too; that's the point of the SHA-anchored reproducibility.

Thank you for your time.

Stu Art (ORCID 0009-0004-8489-0449)
```

Customise the SPECIFIC CITE block per endorser. Keep the request under 250 words. Do not lead with framework claims; lead with the specific overlap with their published work.

## Log entries

### 2026-05-20 — Shortlist filed

- Eight-person shortlist drafted, ordered by likelihood of fit
- Template drafted (~250 words, customisable specific-overlap block)
- No requests sent yet — Phase 2 sequencing has Paper 1 (EPRL compression, no endorsement needed) going to cs.NA first; endorsement requests follow once Paper 1 is on arXiv as the existing-publication anchor

### Future entries (per-request appending)

When a request is sent, append a row to the outreach log below. When a response arrives (or doesn't), append outcome.

## Outreach log

| Date sent | Endorser | Response date | Outcome | Notes |
|---|---|---|---|---|
| — | — | — | — | No requests sent yet (awaiting Paper 1 on arXiv) |

## Decision log

| Date | Decision | Rationale | Reversible? |
|---|---|---|---|
| 2026-05-20 | Lead with Paper 1 (EPRL compression, cs.NA, no endorsement) | Build credibility before requesting hep-th endorsement | Yes |
| 2026-05-20 | Defer endorsement requests until Paper 1 arXiv-posted | Endorsers more likely to engage with existing arXiv record | Yes |
| 2026-05-20 | Shortlist priorities 1-5 for parallel outreach | Expect 1-2 responses from 5 sends; one endorsement sufficient | Yes |

## Related files

- `paper/PAPER_SERIES.md` — full 7-paper roadmap
- `paper/ARXIV_COMPLIANCE.md` — arXiv pre-submission checklist
- `paper/symbolic_acceleration_draft.tex` — Paper 1 source (LaTeX)
- `paper/BRT_CONSOLIDATION_2026.md` — Paper 2 source (Markdown master)
- `paper/BRT_AND_SINGULARITY_RESOLUTION_GIELEN_BRIDGE.md` — Gielen-specific bridge note (reusable across cosmoknowledge + direct contact + arXiv note)
- `paper/cosmoknowledge_engagement_log.md` — Phase 1 YouTube engagement tracking
- `docs/AUTHORSHIP_AND_AI_STATEMENT.md` — AI-disclosure compliance for arXiv 2026 policy
- `solace-agent/reference/verify_brt_2.2.py` — reproducibility anchor
