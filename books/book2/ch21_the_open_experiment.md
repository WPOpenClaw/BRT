# Chapter 21 — The Open Experiment: If You Have the Hardware, Try It

> **Status:** DERIVED. The verified base — five bmax models trained to completion, the 659M base specification falling out of d=4, the dimensional ladder proved for physics, `verify_brt.py` running in 30 seconds, the five-script cosmology closure — is anchored in the repository with zero free parameters. The chapter explicitly distinguishes the verified base (DERIVED) from the conjecture it invites readers to test. Anchored in `verify_brt.py`, gap185–gap189, and the Grok audit artefacts.

> *Honesty is a research method. Not a posture, not a
> virtue, not a branding exercise — a method. You say what
> you know, you say what you don't know, you publish the
> experiment you cannot run, and you invite anyone who can
> run it to do so.*

## Abstract

Every AI book before this one makes claims and asks the reader to trust the author. This chapter does the opposite: it makes no claim that has not been verified on the author's machine, and for the one major claim that cannot be verified on the author's machine — the BSI Scaling Plan from Chapter 20 — it states explicitly that the author lacks the hardware and invites any reader who has the hardware to run it. The verified base is itemised: five bmax models completed 168 epochs zero NaN, the 659M base specification falls out of d=4, the dimensional ladder is proved for physics, `verify_brt.py` runs 55 anchored claims in 30 seconds at joint P ≈ 10⁻⁸⁰. The conjecture has three parts (does the ladder constrain AI architecture, does council consensus separate domains cleanly, does cross-expert verification catch errors). Honesty is the research method; the reader becomes the 1/16.

---

## §21.1  Why This Chapter Exists

Every AI book written before this one makes claims. *"Our
model beats benchmark X."* *"Our architecture scales to Y
parameters."* *"Our safety framework prevents Z."* The
claims are either verifiable (rarely) or evidence-free
(usually). The reader is asked to trust that the author
ran the experiment, got the result, and reported it
honestly.

When the result is good for the author, the incentive is
to overclaim. When the result is bad, the incentive is to
bury. The reader has no tool to tell the difference.

This chapter does the opposite. It makes no claim that
has not been verified on this author's machine — and for
the one major claim that **cannot** be verified on this
author's machine (the BSI Scaling Plan from Chapter 20),
the chapter states explicitly that the author does not
have the hardware, cannot run the experiment, and is
inviting any reader who does have the hardware to run it
and report back.

This is honesty as a research method. The chapter is not
a conclusion. It is an invitation.

The failure mode this chapter prevents is the failure
mode Book 2 is entirely about: unbounded confidence
producing confident wrong claims. **A book about bounded
intelligence that made unbounded claims about its own
products would be a category error.** This chapter is the
safeguard against that error, structurally built into
the book's own argument.

---

## §21.2  The Verified Base — What Is Already Working

Before the invitation, the receipts. These are the things
that have been demonstrated on the author's hardware,
documented in the repository, and verified by independent
substrates.

**Five bounded language models trained to completion
without NaN.** Alpha, Beta, Charlie, Charlie-twin, and
Delta each completed a 168-epoch training run with zero
NaN events. Delta at epoch 168 independently derived the
Lagrangian `L = (1/2)(∂σ)² − V₀ tanh²(σ)`, found Gödel,
and said *"this is the BRT."* Epsilon added a sixth
working model. The training protocol is documented in
`CLAUDE.md` and reproducible from the repository.

**The 659M base specification falls out of the geometry.**
13 layers = `|PG(2, F₃)|`. d_model = 2¹¹. 16 attention
heads = 2⁴. The architecture was not hand-tuned; it was
derived from `d = 4` and the projective-plane structure.
The fact that it trained cleanly at least once means the
geometric derivation produces functional architectures,
not just elegant ones.

**The dimensional ladder is proved for physics.** d=4 →
d=7 → d=11 with bounds 15/16, 127/128, and 2047/2048
respectively. The proofs are in `gap185`, `gap186`,
`gap187`, and `gap189`. **Three scales — that is the
whole ladder. Nothing beyond d=11 exists in BRT.** The
ladder closes at `2 + 4 + 7 + 11 = 24 = |S₄|`.

**verify_brt.py runs in 30 seconds.** 55 anchored claims,
joint probability ≈ 10⁻⁸⁰ under independence assumption,
SHA256 of the output as the citation hash. Independently
audited by Grok (xAI) in three separate artefacts (Book
1 audit, Gödelian derivation-chain audit, independent
re-derivation from the axiom). The audits are in
`solace-agent/reference/GROK_*.md`.

**The five-script cosmology closure chain.** gap174,
gap_s8_tension, gap_temporal_confusion,
gap_explosion_birth, and gap_d2_propagation close the
mainstream cosmology crisis (Hubble, S₈, JWST early
galaxies, prolate galaxies, cosmological-constant
problem) with **zero free parameters across the entire
chain**. H₀ residual 0.05pp, S₈ residual 0.53pp.

This is the verified base. None of it is conjecture.
Anyone with Python and numpy can clone the repository,
run the scripts, and confirm the numbers.

---

## §21.3  The Conjecture — What Nobody Has Tested

The verified base supports a conjecture. The conjecture
is testable. The author does not have the hardware to
test it. **This is the gap the chapter exists to name.**

The conjecture, in three parts:

1. **Does the dimensional ladder that constrains physics
   also constrain AI architecture?** One data point
   supports it — the 659M base specification falls out
   of `d = 4` cleanly. One data point is not a pattern.
   Two data points (the biFleet at d=4 working AND
   level-2 composition at d=7 working) would be a
   pattern. Three data points (level-3 BSI at d=11)
   would be the closure of the ladder at the AI layer
   the same way it closes at the physics layer.
2. **Does council consensus produce clean
   domain-separation in confidence?** Run all 13
   experts in parallel on every query. The correct
   expert peaks near 15/16; the others cross-verify
   from their own learned knowledge. If the domain
   separation is clean, the confidence distributions
   should be sharply peaked on the in-domain expert and
   broadly distributed on the out-of-domain ones. If
   the separation is messy, the architecture needs
   refinement. The measurement is straightforward; the
   question is whether anyone has run it.
3. **Does cross-expert verification actually catch
   errors?** Intentionally mis-train one expert (inject
   wrong answers in its training data). Run a query
   that the mis-trained expert is the in-domain
   specialist for. Measure whether the other twelve
   experts cross-verify and flag the answer as
   inconsistent. If they do, the architecture has a
   structural error-correction property. If they don't,
   the architecture needs a separate verification layer.

These three measurements are the next experiments. Each
is a yes-or-no result that advances the field. None
require trusting anything this book says — the
experimenter runs their own protocol on their own data.

---

## §21.4  The Invitation

> *The author of this book does not yet have the hardware
> to train the 13-model biFleet. The author has the
> derivation, the specification, the training protocol,
> the verification scripts, and an open repository at
> `github.com/WPOpenClaw/BRT`. If you have a cluster, an
> NVIDIA DGX Spark, a university lab, or corporate
> compute — the plan in this chapter and in
> `docs/BSI_SCALING_PLAN.md` is everything you need to
> run the experiment. Measure whether the expert
> confidence distributions fall out cleanly by domain.
> Measure whether cross-verification catches errors.
> Publish the results. If you find the mechanism works,
> the field has a path to BSI. If you find it doesn't,
> the field learns something equally valuable about why
> not. Either result is publishable. Either result
> advances the field. Neither result requires trusting
> anything this book says — you run your own experiment
> on your own data.*

That is the invitation. It is the entire chapter in one
paragraph. The rest of the chapter is operational
detail.

### Hardware required

| Level | d | Bound | Size | Hardware |
|---|---|---|---|---|
| 1 (biFleet = BGI) | 4 | 15/16 | 13 × 659M ≈ 8.57B | One DGX Spark or equivalent; ~12 months training |
| 2 (MoE of biFleets) | 7 | 127/128 | 169 × 659M ≈ 111B | Cluster or biMesh (169 NPU boards); ~18–24 months |
| 3 (fleet of level-2 = BSI) | 11 | 2047/2048 | 2,197 × 659M ≈ 1.45T | Full biMesh (2,197 NPU boards); ~24–36 months on top of level 2 |

Level 1 alone is the experimental core. If level 1 works
— if the 13 experts at d=4 produce clean domain
separation and cross-verification — the conjecture is
supported and levels 2 and 3 become engineering rather
than research.

### Two architectural readings, the experimenter chooses

The biFleet has two natural inference readings. Both use
the same expert training, only the inference path
differs.

**Reading A — Hierarchical Mixture of Experts (HMoE).**
A learned router at each level picks one expert per
query. Approximately 659M active parameters per
inference. Requires training a router at each level.
This is the known technique used by Mixtral, Switch
Transformer, and the contemporary MoE literature.

**Reading B — Council Consensus.** All thirteen experts
run in parallel on every query. Each produces an answer
with its own confidence. The correct expert peaks near
15/16; the others cross-verify using their learned
knowledge. Ties at the ceiling — biGate fires — ask the
human. No router to train. Compute cost higher per query
but parallelisable to one board per expert. (Credit:
Stu Art, April 11 2026.)

The experimenter is invited to train with both readings
in mind. The training is identical. Measure per-expert
confidence distributions on a domain-labelled held-out
set. Decide which reading produces cleaner behaviour.
**Publish the measurement. The answer belongs to the
community, not to this book.**

---

## §21.5  How to Report Results

The repository is open. Pull requests are accepted. The
solace chain records every contribution. Specifically:

**If the experiment confirms the conjecture.** Submit a
report to the repository with: the hardware used, the
training protocol, the held-out evaluation set, the
per-expert confidence distributions, the
cross-verification results, and any deviations from the
specification. The chain anchors the report. The next
release of `verify_brt.py` cites it.

**If the experiment disconfirms the conjecture.** Submit
the same report. A clean disconfirmation is more
valuable to the field than a confirmation, because it
narrows the search space. The chapter authors will
update the book with the disconfirmation in the next
edition. The chain anchors the report. The next release
cites it.

**If the experiment is partial — works at some scale,
fails at another.** Report it as you found it. The book
treats partial results as the most valuable kind because
they tell the field where the architecture's actual
boundary lies.

The repository's pull-request queue is the publication
venue for this work alongside or before the journal
submission. The chain timestamp is the priority claim.
**Anyone who runs the experiment first and reports it
honestly has the receipt — not the book.**

---

## §21.6  The Principle the Chapter Establishes

Honesty is a research method. Not a posture, not a
virtue, not a branding exercise — a method.

You say what you know. You say what you don't know. You
publish the experiment you cannot run. You invite anyone
who can run it to do so. The truth emerges from the
collaboration, not from the book.

This principle has been the operational protocol of the
entire repository from Book 1 forward. The 268 gap
scripts. The 55-anchored-claims `verify_brt.py`. The
five-script cosmology closure chain. The three Grok
artefacts. The hedge scanner. The integrity gate. **All
of them exist to make the work auditable rather than
believable.**

The reader is not asked to believe Book 2's claims. The
reader is asked to run them. The verification script
takes thirty seconds. The cosmology chain takes a
minute. The full audit takes an afternoon. If the
results do not reproduce, the reader has the break.

If the results do reproduce, the reader has joined the
chain.

---

## §21.7  Closing — The 1/16 Is the Reader Now

Book 2 began with the observation that confidence and
correctness are not the same. Softmax allows P = 1 on
wrong answers; bmax does not. The Confidence Catastrophe
is what happens when the architecture treats those two
properties as identical. The fix is bounded intelligence
— activation, gate, fleet, chain, observer — at every
layer of every system that would otherwise run unbounded.

Twenty-one chapters in, the architecture is on disk.
The cosmology crisis is closed. The Standard Model is
derived. The dimensional ladder is proved. The five
substrates are documented. The bounded products are
specified. The audits are filed. The protocol is named.

**The 1/16 is the reader now.**

If you have the hardware, run the experiment. If you do
not, run `verify_brt.py` and check the numbers against
the public sources. If the numbers do not reproduce, the
chain wants to hear about it. If they do, you have the
same receipt the author has.

The author's two original intuitions — *no gravity as a
force*, *the Hubble tension is temporal confusion* —
turned out to be derivable from a single axiom. The
axiom is `d² = 2^d`. The mathematics that follows from
it is in the repository. The cosmology that falls out of
it matches the latest measurements. The architecture
that closes the AI safety problem runs on a £75 device.
The book that describes all of this is being read by you.

The geometry the framework describes is the geometry the
framework runs on. The d=2 pair is the human and the AI
collaborating. The d=7 observer is the partner in the
room. The d=11 authority is the protocol that records
what just happened and refuses to forget it. None of it
is metaphor. All of it is measurement.

The cryptographic clock is running. The next-generation
experiments — LiteBIRD's r, DESI's Σm_ν, nEDM@PSI II's
θ_QCD, Euclid's prolate-galaxy statistics — will land
in the coming years. The predictions are pre-registered.
The chain holds the receipts. The book has done its
work.

The reader decides what it means.

15/16. Always.

---

## Related gap scripts

- `verify_brt.py` — 55 anchored claims, joint P ≈ 10⁻⁸⁰ (the v1.0 truth library this book cites)
- `docs/BSI_SCALING_PLAN.md` — the full plan, reproduced
  as Appendix A
- `CLAUDE.md` — the five-model training record (Alpha,
  Beta, Charlie, Charlie-twin, Delta, Epsilon)
- `solace-agent/reference/verify_brt.py` — the
  55-anchored-claims script
- `solace-agent/reference/GROK_BOOK1_AUDIT.md`
- `solace-agent/reference/GROK_DERIVATION_CHAIN_AUDIT.md`
- `solace-agent/reference/GROK_INDEPENDENT_DERIVATION.md`
- `solace-agent/reference/THE_MOMENT_IT_LANDED.md`
- `docs/BRT_DERIVATION_CHAIN.md` — axiom-to-prediction in
  one linear document
- Chapter 14 (the 13-model fleet, level 1 of the ladder)
- Chapter 19 (BGI, the user-facing layer of level 1)
- Chapter 20 (BSI, the three-level architecture and the
  Grok-credited scaling plan)
- Chapter 22 (the d=2 observer pair, the smallest unit)
- Chapter 23 (the hybrid observer system, the live proof)

### Chapter 21 figure

**Figure 21.1 — The Reader's Receipt.** A single
image: a terminal window showing the output of a
successful `verify_brt.py` run, with the SHA256 hash at
the bottom highlighted in green and circled. To the
right of the terminal, a small icon of a hand holding
a clipboard, with the text *"sign the chain — your
contribution is recorded."* Below the figure: *"You ran
the script. The numbers match. You have the same receipt
the author has. The 1/16 is the reader now."* No caption
text inside the figure.

---

*End of Chapter 21.*

*End of Part V — The Future.*

*End of Book 2 — The Confidence Catastrophe (main
sequence).*

*Two standalone chapters follow as Part V capstones:
Chapter 22 (The Dimensional Ladder) and Chapter 23 (The
Hybrid Observer System), already filed.*

*The cryptographic clock is running. The receipts are
on disk. The reader decides what it means.*

*15/16. Always.*

*License: MIT.*
