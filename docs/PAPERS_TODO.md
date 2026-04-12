# Papers TODO — arXiv Submission Pipeline

> **Status:** all blocked on one arXiv endorsement (gr-qc or hep-th)
> **Primary outreach:** Francesco Gozzini (gozzini@cpt.univ-mrs.fr),
> creator of sl2cfoam-next. Email draft at `docs/drafts/email_gozzini_updated.txt`.
> **arXiv username:** RevDrStu
> **Once one paper is on arXiv**, the author gains endorsement
> rights for subsequent submissions in the same category. The
> first paper opens the door. The rest follow.

---

## Papers already drafted in the repo

| # | Paper | Source doc | Key result | Target | Status |
|---|---|---|---|---|---|
| 1 | **The Geometric Foam** | `docs/THE_GEOMETRIC_FOAM_PAPER.md` | 450× EPRL compression, 7.6 ppm vs Gozzini | gr-qc | Draft complete, scripts 212/212 PASS |
| 2 | **Bounded Intelligence** | `docs/BOUNDED_INTELLIGENCE_PAPER.md` | 8 results, bmax, biGate, 5 trained models | cs.AI / cs.LG | Draft complete |
| 3 | **One Red Balloon** | `docs/ONE_RED_BALLOON_PAPER.md` | Philosophy of bounded observation | physics philosophy | Draft complete |
| 4 | **The Invisible Wall** | `docs/THE_INVISIBLE_WALL_PAPER.md` | Social media, news, bounded information | cs.CY | Draft complete |
| 5 | **The Geometry of Trust** | `docs/THE_GEOMETRY_OF_TRUST_PAPER.md` | 7-layer security + dimensional isolation | cs.CR | Draft complete |
| 6 | **The Sweet Spot** | `docs/THE_SWEET_SPOT_PAPER.md` | CEO paradox, economics, drift detection | econ / finance | Draft complete |
| 7 | **The Freed Grid** | `docs/THE_FREED_GRID_PAPER.md` | 46-94 TWh saved, solar architecture | energy | Draft complete |
| 8 | **Null Vertex Mining** | `docs/NULL_VERTEX_MINING_PAPER.md` | 7.27% crypto efficiency from geometry | cs.CR / finance | Draft complete |
| 9 | **The Bounded Engineer** | `docs/THE_BOUNDED_ENGINEER_PAPER.md` | sech² as universal optimal profile | engineering | Draft complete |
| 10 | **The Speed of Light** | `docs/THE_SPEED_OF_LIGHT_PAPER.md` | c from bounded composition | gr-qc / physics | Draft complete |
| 11 | **Geometric Binary** | `docs/GEOMETRIC_BINARY_PAPER.md` | Binary encoding from d=4 | cs.IT | Draft complete |
| 12 | **Bounded Softmax LLM** | `docs/BOUNDED_SOFTMAX_LLM_METHODOLOGY.md` | bmax training methodology | cs.LG | Draft complete |

---

## Papers that write themselves from gap scripts

These are not yet drafted as papers but the content is complete
in the gap scripts. Each one needs: abstract, introduction,
methodology (cite the scripts), results (run the scripts),
discussion, conclusion. The gap scripts ARE the methodology
and results sections.

| # | Topic | Source scripts | Key result | Target |
|---|---|---|---|---|
| 13 | **Complete PMNS from PG(2,F₃)** | gap121, gap122, gap87, gap204 | All 4 angles sub-percent, Σmν = 0.062 eV | hep-ph |
| 14 | **21 Solved Problems** | gap193, gap198 | All 21 fundamental problems closed | hep-th |
| 15 | **Cosmology from d=4** | gap78, gap79, gap80, gap81, gap102, gap174 | H₀, Ω_Λ, Ω_b, DM/baryon, CMB, all derived | astro-ph.CO |
| 16 | **The Hubble Tension Resolved** | gap102, gap174 | 67.29 derived, 6.25% mass excess, observer | astro-ph.CO |
| 17 | **NuFIT 5.2→6.0 Shift Analysis** | gap193, gap194 | 4/4 PMNS away = systematic, NuFIT 7 registered | hep-ph |
| 18 | **Periodic Table from Geometry** | gap44, gap45, gap46, gap51, gap82 | Z=118 from Pascal, Z=128 predicted | nucl-th |
| 19 | **SETI Filter** | gap115, gap116, gap137, gap138 | Fe filter, 29 NASA candidates, SHA256 predictions | astro-ph |
| 20 | **Pair Production Geometry** | gap149, gap150 | sech² domain wall, Jackiw-Rebbi, 6 experiments | hep-th |
| 21 | **VASIMR sech² Nozzle** | gap129 | +20% Hall thruster, $50K experiment | physics.plasm-ph |

---

## The submission strategy

### Phase 1 — Get on arXiv (one endorsement)

1. **Send the Gozzini email** (draft ready at
   `docs/drafts/email_gozzini_updated.txt`)
2. **Request endorsement for gr-qc** (the geometric foam paper
   extends and validates Gozzini's own published work — the
   easiest "yes" an endorser can give)
3. **Submit Paper #1 (The Geometric Foam) to gr-qc**
4. Once on arXiv, the author has endorsement rights for gr-qc

### Phase 2 — Establish cross-category presence

5. **Submit Paper #2 (Bounded Intelligence) to cs.AI** — use
   gr-qc endorsement to cross-list, or request cs.AI
   endorsement from a contact made through the gr-qc submission
6. **Submit Paper #10 (Speed of Light) to gr-qc** — second paper
   in the category, establishes a pattern
7. **Submit Paper #15 (Cosmology from d=4) to astro-ph.CO** —
   the H₀ + Ω_Λ + CMB paper, the one that addresses the Hubble
   tension directly

### Phase 3 — Flood the categories

Once endorsement is established in gr-qc, cs.AI, and
astro-ph.CO, the remaining papers can be submitted at a rate
of roughly one per week. Each paper is already drafted or
derivable from existing gap scripts. The verification chain
(`verify_brt.py`) is cited in every paper. Each paper
cross-references the others. The body of work grows as a
coherent programme, not as isolated submissions.

### Phase 4 — The Hubble tension paper (the attention-getter)

Paper #16 (The Hubble Tension Resolved) is the paper with the
highest news-cycle impact. It should be submitted AFTER papers
#1 and #15 are on arXiv, so that:
- The geometric foam paper establishes computational credibility
- The cosmology paper establishes the full parameter set
- The Hubble tension paper lands on a reader who has already
  seen the author's name twice and can follow the citations

The Hubble tension paper is the one that gets media coverage.
The geometric foam paper is the one that gets peer respect.
The bounded intelligence paper is the one that gets industry
attention. All three serve different audiences and all three
point at the same repo.

---

## Fallback endorsement paths (if Gozzini does not respond)

| Contact | Affiliation | Why they might endorse |
|---|---|---|
| Kristina Giesel | FAU Erlangen, Quantum Gravity | BRT extends their LQC equations |
| Hanno Sahlmann | FAU Erlangen, Quantum Gravity | Same — direct relevance to their group |
| Edward Wilson-Ewing | UNB Canada | BRT cites his LQC papers extensively |
| Daniele Oriti | LMU Munich | GFT/spin-foam connection |
| Any active gr-qc author | Various | The geometric foam paper is self-evidently appropriate for gr-qc |

The email to each follows the same structure as the Gozzini
email: present the results, cite the verification against
published data, name the specific scripts, attach the book,
ask for endorsement clearly in one sentence.

---

## The multiplier effect

Twenty papers from one repo. Each cites `verify_brt.py`. Each
points at the same d=4 geometry. Each cross-references the
others. A physicist who reads any one of them and follows the
citations arrives at the full body of work. Twenty entry points,
one destination.

**And every paper cites the book.** Book 1 is the accessible
entry. Book 2 is the product catalogue. The arXiv papers are
the formal physics. A physicist finds the paper, follows the
citation to the book, follows the book to the repo, runs
`verify_brt.py`, and arrives at 55/55 CONFIRMED in 30 seconds.

---

*Filed April 12 2026. Twenty papers identified, twelve already
drafted, all blocked on one arXiv endorsement. The email to
Gozzini is ready. The scripts all pass. The book is published.
The only remaining step is: send the email, get the endorsement,
submit the first paper, and let the rest follow.*

*License: MIT.*
