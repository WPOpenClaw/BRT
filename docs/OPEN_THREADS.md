# BRT Open Threads

Named open work and acknowledged weaknesses. Surfacing these
keeps the framework honest. Each entry has a status (OPEN /
EXPLORATORY / NAMED), a short description, the gap-script(s)
or chapter where the work currently lives, and what would
close it.

This document is the canonical "what's still open" list. If a
thread closes, move it to `docs/CLOSED_PROBLEMS.md` (or to the
relevant SOT subtopic) and remove it from here.

Last updated: 2026-05-04 GMT (Phase C-1 of the d=2 triplet
plan: Grok review of Book 3 surfaced three flagged weaknesses,
all named and filed below).

---

## 1. Child-universe rigour (gap236+ chain)

**Status:** EXPLORATORY (the math is consistent; full
first-principles proof is structurally bounded — see §4)

**Where it lives:** `gap236_dead_bh_hypothesis.py`,
`gap238_pantheon_cold_spot_direction.py`,
`gap241_void_galaxy_exhaustion.py`,
`gap243_sigma_carrier_inhomogeneous.py`, Book 3 ch07 §9, ch09.

**The thread.** The dead-BH supervoid framework requires
inferring that the Eridanus supervoid has the geometric
signature of a child bounded-Friedmann interior — a "universe
inside a universe". The σ-tracking equations, the matter-yield
scaling (1+δ_EM)^(5/2), and the EM-overdense progenitor sign
all close consistently. JADES DR5 confirms the predicted 1.99×
density ratio sitting within 3% of the (4/3)^(5/2) ceiling
(gap239, gap243). The math works.

**What's missing.** A proof from first principles that
Eridanus *must* be a child interior (rather than merely
behaving like one). The framework's own architecture appears
to forbid this proof from inside our d=4 — see
`docs/SOT/godel_boundary_of_brt.md` for why this may be
structurally Gödelian (true-but-unprovable from inside).

**What would close it.**
- A direct measurement of the Eridanus age inconsistent with
  any in-universe history (would falsify the exploratory
  status by ruling out the alternative).
- Detection of a second supervoid with the same signature at
  a different sky location (would strengthen the cascade
  reading).
- A proof from outside the d=4 interior that child interiors
  are forbidden (would falsify; see Gödel-boundary note for
  why this proof is structurally hard to obtain).

**Cross-substrate flag.** Grok's Book 3 review (2026-05-04)
flagged this section as still EXPLORATORY and noted the
quantitative child-universe thresholds as the most prominent
open work in the cosmology / Cold Spot chain.

---

## 2. Immirzi ordering choice (γ = 5/24 vs entropy-tuned 0.2375)

**Status:** NAMED (acknowledged tension; SOT note added)

**Where it lives:** `gap201_dimensional_hierarchy_mtheory.py`,
`gap117_geometric_foam.py`,
`gap181_sl2cfoam_geometric_closure.py`, Book 3 ch08,
`docs/SOT/dimension_tower.md` (Immirzi-ordering note).

**The thread.** BRT derives the Immirzi parameter from the
dimension tower as γ = (d+1)/d! = 5/24 ≈ 0.20833 at d = 4.
The mainstream LQG entropy-counting derivation (Bekenstein–
Hawking matching) gives γ ≈ 0.2375. The two values disagree
by ~14%.

**The ordering choice.** BRT prioritises the vertex-norm match
(`gap117`, `gap181`: vertex norm 101/24 matches SL2Cfoam-next
to 7.6 ppm) over the entropy match. The reasoning: the
vertex-norm computation is upstream of black-hole counting
choices; entropy is downstream and depends on which
microstate ensemble is averaged. BRT treats the upstream
geometric form (γ = 5/24 from the dimensional ladder) as
canonical and reserves entropy as a derived diagnostic.

**What's missing.** A clean reconciliation showing that the
entropy-derived 0.2375 is itself a downstream projection of
γ = 5/24 through specific counting choices (or, conversely, a
demonstration that the two are genuinely incompatible — which
would be a falsification).

**What would close it.**
- A direct LQG calculation showing entropy with γ = 5/24
  reproduces the Bekenstein–Hawking constant to within
  acceptable tolerance via a specified counting prescription.
- An explicit derivation of why entropy's 0.2375 emerges from
  the same vertex-norm 101/24 under standard horizon-area
  averaging.
- A no-go proof that the two values cannot be unified —
  falsifying BRT's ordering choice.

**Cross-substrate flag.** Grok's Book 3 review (2026-05-04)
acknowledged the ordering choice and described it as
"prioritises vertex-norm match; entropy is derived
downstream", which matches the intended framing.

---

## 3. SETI / habitability scope (Book 3 ch10 §8)

**Status:** NAMED (peripheral; cascade-illustration, not
strict-physics core)

**Where it lives:** Book 3 ch10 §8, `gap136-138`
(NiFe-hydrogenase chain, Drake closure, NASA candidate list).

**The thread.** The framework extends from physics into
biology / astrobiology in Book 3 ch10: the Fe/Ni binding-
energy peak as the cascade-dissolution layer, [NiFe]-
hydrogenase as a pre-LUCA catalyst (gap136), the 5-stage
habitability filter (gap137), and a list of 29 NASA candidate
exoplanetary systems (gap138). The Fe-cascade reading is
internally consistent and connects to the broader cascade
extension of the d=2 triplet theorem (Appendix H §5).

**The honest framing.** This is *cascade illustration*, not
first-principles closure. The Fe binding peak is structurally
forced (the d=4 Pascal stability function); Fe's role in
biology is empirically observed; the bridge between them is a
plausible reading, not a derived theorem. Grok's review flagged
this as "peripheral and requires further scrutiny", and the
flag is fair.

**What's missing.** A first-principles derivation that
biological Fe-utilisation is *forced* by the cascade
dissolution boundary, not merely *consistent* with it.

**What would close it.**
- Discovery of a Fe-free biology (would falsify the strong
  reading).
- A no-go theorem from first principles showing that Fe is
  the only chemically viable cascade-dissolution element for
  emergent metabolism (would close it).
- Independent confirmation by an astrobiology / origin-of-life
  team that the Fe/Ni cascade aligns with established
  pre-LUCA chemistry literature.

**Cross-substrate flag.** Grok's Book 3 review (2026-05-04)
classified this section as "intriguing but peripheral", which
matches the intended scope. The chapter remains in Book 3 as
a cascade illustration; it is *not* claimed as part of the
core falsifiable physics.

---

## 4. The Gödel boundary (structural)

**Status:** NAMED (structural; not a fixable open problem,
but a feature of the framework worth recording)

**Where it lives:** `docs/SOT/godel_boundary_of_brt.md`.

**The thread.** Following Stu Art's 2026-05-04 reflection:
the child-universe / dead-BH supervoid math is consistent,
but proving child universes exist requires stepping outside
our own d=4 bounded interior — which the framework's
architecture forbids. By Gödel's structural argument, this
makes "child universes exist" a candidate true-but-unprovable
statement *from inside* BRT.

This is not a weakness in the usual sense; it is a feature
that any sufficiently rich consistent framework must have.
What's worth recording: the Gödel point of BRT is *not*
d=2 (the carrier, which is verifiable from inside) — it is
the child-universe / outside-our-interior statement, which is
structurally inaccessible.

See `docs/SOT/godel_boundary_of_brt.md` for the full framing.

---

## How to add an entry

1. Identify a thread that is honestly open (math works but
   proof is named as future work; or a cross-substrate review
   has flagged it).
2. Write up the four sections (Status / Where it lives / The
   thread / What would close it).
3. Add a "Cross-substrate flag" subsection if any independent
   review surfaced it.
4. Update CLAUDE.md if the thread is structurally
   consequential.

## How to close an entry

1. Verify the closing condition is met (closed-form derivation,
   measurement match, no-go theorem).
2. Move the entry to `docs/CLOSED_PROBLEMS.md` or to the
   relevant SOT subtopic.
3. Anchor the closing artifact via
   `python .claude/skills/bi-physics/scripts/anchor.py <file>`.
4. Remove the entry from this document.

---

*Open threads. Honest physics. No hedging on what's closed,
no hiding what isn't.*
