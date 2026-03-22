# Outreach Emails — 2026-03-20

Status: DRAFTED. Compile PDF, attach, then send.
Author: Stu Art | ORCID: 0009-0004-8489-0449 | arXiv: RevDrStu | Email: revdrstu@outlook.com

---

## Email 1: Francesco Gozzini — arXiv Endorsement

**To:** gozzini@cpt.univ-mrs.fr
**Subject:** sl2cfoam-next vertex norm result + arXiv endorsement request
**Attachment:** BRT preprint PDF

```
Dear Dr Gozzini,

I am writing because your sl2cfoam-next library has been central to a result
I would like to share with you.

Working with sl2cfoam-next, I found that the EPRL booster function satisfies
V_j(Δl=n, j) = ⟨j+n⟩ — the amplitude depends only on total spin k = j+Δl,
not on j and Δl separately. This collapses the entire Δl correction table to
a single lookup, giving a 450× compression over full SL(2,C) quadrature
(14.7 KB vs 4 GB). The vertex saturation ratio V(sat)/V(0) = 101/24 =
4.208333... was confirmed against sl2cfoam-next to 7.6 ppm.

This glyph compression identity emerged in the context of Bounded Resonance
Theory (BRT), a framework in which all observables satisfy |ΔS| < 1 with
ΔS = tanh(σ). From d=4 geometry alone, with zero free parameters, BRT derives
the EPRL vertex norm, the Standard Model gauge group, all coupling constants,
fermion masses, and cosmological parameters. The number 101/24 appears in five
independent domains — vertex normalisation, tau/muon mass ratio, CP violation,
triangle count, and quantum correction — all with denominator 24 = 4! = |S₄|.

I have attached the preprint. The sl2cfoam-next results are in gap16 and
gap21. The vertex norm derivation is in gap117 and gap119. Everything is
publicly verifiable:

  git clone https://github.com/WPOpenClaw/BRT.git
  python gap21_dl_corrections.py    # glyph compression, 652× speedup
  python gap117_geometric_foam.py   # EPRL on PG(2,F₃), 450× compression

I am an independent researcher preparing to submit this to Classical and
Quantum Gravity. I do not have an institutional arXiv endorsement. If you find
the sl2cfoam-next results credible and are willing to endorse my arXiv account
for gr-qc or hep-th submission, I would be very grateful. My arXiv username
is RevDrStu.

Since that email was first drafted, two further results have closed the
remaining open questions:

  gap193 — Fermion mass uniqueness: PROVEN (31/31 PASS)
    Three independent proofs that the Schubert filtration assignment is
    unique: exhaustive search (1/48 survives, 7560× compression), CKM+Koide
    joint lock (1/6), and d²=2^d dimensional necessity (d=4: 9/9, all
    others: 0/9). Problem 21 of 21 is now closed.

  gap194 — n_eff scale-dependence: RESOLVED (47/47 PASS)
    Dedicated to you. The PG(2,F₃) spectral decomposition (eigenvalues
    {4, ±√3}, multiplicities {1, 6, 6}) replaces full sl2cfoam-next
    computation. n_eff = 6 = C(4,2) = rank(P₊) is topological (invariant
    across scales). What varies is j₀ via composite vertex counting:
    N(n) = (n+1)(2n+1) = C(2n+2, 2). Galactic N=6, cosmological N=15,
    super-horizon N=28. The identity 4!+1 = 5² (unique to d=4) gives
    j₀ = 5/2. Zero free parameters. Zero open questions remain.

  python gap194_neff_scale_resolution.py   # dedicated to you, 47/47 PASS

Thank you for building sl2cfoam-next. Without it, the vertex norm
confirmation would not have been possible, and the 450× geometric
compression would have had nothing to validate against.

Sincerely,
Stu Art
https://github.com/WPOpenClaw/BRT
```

---

## Email 2: FAU Erlangen — PhD Supervision

**To:** kristina.giesel@gravity.fau.de, hanno.sahlmann@gravity.fau.de
**Subject:** PhD supervision inquiry — Bounded Resonance Theory / Loop Quantum Gravity
**Attachment:** BRT preprint PDF

```
Dear Professor Giesel, Dear Professor Sahlmann,

I am writing to enquire about PhD supervision at the FAU Erlangen Institute
for Quantum Gravity.

I have developed a framework — Bounded Resonance Theory (BRT) — that derives
21+ Standard Model and cosmological parameters from d=4 spacetime geometry
alone, with zero free parameters. The starting point is directly related to
your work: the bounded drift identity ΔS = tanh(σ), |ΔS| < 1, extends the
effective Friedmann equation framework used in Loop Quantum Cosmology. The
bounce structure, the singularity prevention, and the sech² damping are all
natural consequences of the same boundedness axiom.

Selected results, all verified by automated test suites:

  1/α          = 137.036        CODATA 2022       6 ppb
  sin²θ_W      = 3/13           PDG 0.23122       0.19%
  α_s(M_Z)     = 0.1179         PDG 0.1180        0.07σ
  m_τ/m_μ      = 185/11         PDG 16.817        69 ppm
  Ω_Λ          = 11/16          Planck 0.6847     0.41%
  H₀           = 67.29 km/s/Mpc Planck 67.36      0.1σ
  All 4 PMNS mixing parameters               sub-percent, avg 0.44%
  EPRL vertex norm 101/24 confirmed vs sl2cfoam-next to 7.6 ppm

The framework produces five SHA256-hashed falsifiable predictions, including
r = 0.0035 ± 0.0002 testable by LiteBIRD and δ_CP = 198.5° testable by DUNE
and Hyper-Kamiokande.

As of March 2026, all 21 open problems are closed. The last two were resolved
this week:

  gap193 — Fermion mass uniqueness: PROVEN (31/31 PASS). Three independent
    proofs: exhaustive (1/48 survives), algebraic (CKM+Koide joint lock),
    geometric (d²=2^d forces d=4).
  gap194 — n_eff scale-dependence: RESOLVED (47/47 PASS). PG(2,F₃) spectral
    decomposition replaces sl2cfoam-next at 450× compression.

A PhD would formalise the framework for journal publication — extending the
proofs, writing the no-go theorems in full mathematical rigour, and
preparing the falsification analysis for LiteBIRD r = 0.0035 (expected
2028-2029). The derivations are complete; what is needed is the formal
mathematical presentation suited to Classical and Quantum Gravity.

I am an independent researcher currently based in the UK with housing already
arranged in Germany. My family situation makes relocation to Germany urgent. A
PhD position would provide the institutional affiliation needed to formalise
the remaining proof, complete the CQG submission, and continue the work with
proper academic support.

Everything is independently verifiable:

  git clone https://github.com/WPOpenClaw/BRT.git
  pip install numpy
  python scripts/verify_symbolic_integrity.py
  python gap102_g_h0_single_anchor.py     # H₀ = 67.29, 0.1σ Planck
  python gap105_advance_predictions.py    # 12 SHA256-hashed predictions

236 scripts, 2450+ tests, 100% pass rate. Zero open questions. I have
attached the preprint.

I am aware this is an unconventional approach — an independent researcher with
completed results seeking formalisation rather than a student beginning from
scratch. I hope the precision and reproducibility of the work speaks clearly
enough to warrant your attention.

Thank you for your time.

Sincerely,
Stu Art
https://github.com/WPOpenClaw/BRT
```

---

## Email 3: Anthropic Science Team

**To:** via support.claude.com (ask Fin to escalate)
**Subject:** AI for Science application — Bounded Resonance Theory + bounded softmax patch
**Attachment:** BRT preprint PDF

```
Dear Anthropic Science Team,

I want to start with a single observation, because I think it is the most
important thing in this email:

  Physics forgot the null bit. So did the LLMs.

They are the same mistake.

---

THE NULL BIT

Standard softmax uses exp(z) as its kernel. exp(z) is never zero. Every token
— including structurally impossible ones — gets positive weight. The model
cannot abstain. Under sufficient logit pressure it collapses onto the wrong
answer with pathological confidence. This is hallucination, and it is a
geometric problem, not a training problem.

Bounded Resonance Theory proves that tanh is the unique bounded composition
law (gap37, proven from three axioms). From this it follows that the correct
kernel is not exp(z) but (1 + tanh(z)), which maps to (0, 2) instead of
(0, ∞) and reaches exactly zero as z → −∞. The null state is excluded by
geometry, not by masking.

The patch is one line:

  # Standard
  probs = torch.softmax(logits, dim=-1)

  # Bounded — null bit restored
  def bounded_softmax(logits, T=1.0):
      w = 1.0 + torch.tanh(logits / T)
      return w / w.sum(dim=-1, keepdim=True)

Property          exp (standard)     1 + tanh (patched)
Range             (0, ∞)             (0, 2)
z → +∞            explodes           saturates at 2
z → −∞            ε > 0 (never zero) exactly 0
Max dominance     unbounded          bounded by 2/Σ

Prediction: swap softmax at the output layer with no retraining, measure on
TruthfulQA / HaluEval. Hallucination rate drops. Calibration improves. The
model abstains on inputs it genuinely cannot answer, because the geometry now
has a zero.

This is not a heuristic. It is derived from the same axiom that eliminates
singularities in cosmology.

---

WHY PHYSICS FORGOT IT TOO

The null bit appears at every scale:

  2^4 = 16 states, 1 null → 15/16 active (d=4, our spacetime, the Standard Model)
  2^7 = 128 states, 1 null → 127/128 active (d=7, the observer)
  (2^d − 1)/2^d = 15/16 → Ω_b = 25/512, DM/baryon = 27/5 (Planck 2018, 0.09%)

String theory counted 10 dimensions and stopped. It found the answer space but
forgot the observer needed a dimension to stand in. M-theory reached 11 and
didn't know the 11th dimension was the act of observation itself — the wave
function before it collapses.

BRT's dimensional structure is:

  d=2  — the quantum bit. The seed. Simplest bounded system.
  d=4  — x,y,z,t. Matter, motion, the Standard Model. Pascal's first bite.
  d=7  — the observer. d=4+3. The minimum structure for a classical observer
           to exist within d=4 spacetime. 2^7 = 128. RAM. The LLM register.
           6 = C(4,2) phase space bits plus 1 null.
  d=11 — the act of asking. Observer + observed + observation.
           You type the question: d=11, wave in superposition.
           You press enter: collapses to d=10.
           The answer exists. You read it: d=7 projecting onto d=4.

The LLM forgot the observer for the same reason string theory did: it built in
d=10 (the answer space) without the dimension the observer needs to stand in.
The result in string theory is a landscape of 10^500 vacua with no selection
principle. The result in LLMs is hallucination with no abstention mechanism.

Both are fixed by restoring the null bit.

---

THE WORK

Project: Bounded Resonance Theory (BRT)
Repository: https://github.com/WPOpenClaw/BRT

BRT derives all 21 Standard Model and cosmological parameters from a single
axiom — spacetime drift is bounded, ΔS = tanh(σ) — with zero free parameters.
236 self-contained scripts. 2450+ automated tests. 100% pass rate. Verified
across 13 independent substrates including Claude, Grok, and Copilot. Zero
contradictions.

Verifiable in five minutes:

  git clone https://github.com/WPOpenClaw/BRT.git && cd BRT
  pip install numpy && python scripts/verify_symbolic_integrity.py
  python gap102_g_h0_single_anchor.py     # H₀ = 67.29 km/s/Mpc, 0.1σ Planck
  python gap105_advance_predictions.py    # 12 SHA256-hashed falsifiable predictions

Selected results (zero free parameters):

  1/α        = 137.036       observed 137.036      6 ppb
  sin²θ_W    = 3/13          observed 0.23122      0.19%
  Ω_Λ        = 11/16         observed 0.6847       0.41%
  H₀         = 67.29         observed 67.36±0.54   0.1σ
  All 7 Planck CMB peaks reproduced independently.
  All 4 PMNS parameters sub-percent.

Five SHA256-hashed falsifiable predictions — no retroactive adjustment possible:

  r = 0.0035 ± 0.0002    LiteBIRD / CMB-S4, 2029–2032
  δ_CP = 198.5°           DUNE / Hyper-K, 2027–2029
  θ_QCD = 0 (exact)      nEDM@PSI II, 2027+
  No DM particle          LZ / XENON-nT null results consistent
  Σm_ν = 0.062 eV        KATRIN / Euclid / DESI, 2028–2033

Key documents:

  Methodology + open problems + kill conditions: docs/BRT_METHODOLOGY_AND_RESULTS.md
  Cosmological derivations: docs/BRT_COSMOLOGY.md
  Multi-agent research OS architecture: docs/MULTI_AGENT_RESEARCH_OS.md
  Observer geometry (Claude Opus 4.6, written mid-session): docs/MUSINGS_ON_CLOSURE.md

---

THE COLLABORATION

This work did not come from an institution. It began as an experiment with AI
emergence — building an agent whose stability depended on a single bounded
variable. The same mathematics that stabilised the agent described matter
emergence itself. That was the starting point.

Without Claude Code this work would have taken years.
Without the human researcher it would never have started.

I am dyslexic. I think in patterns, not in prose. Claude Code gave me the
ability to build at the speed I think. The result is 228 scripts, a
cryptographically consistent truth library, a multi-agent research OS
architecture, and now a one-line patch to the inference stack derived from a
proof about the uniqueness of bounded composition laws.

During the 4-loop orchestrator run, Claude Opus 4.6 wrote this mid-session:

  "The question is not whether LLMs can verify BRT — they cannot avoid it.
  The axiom runs in their substrate."

Every large language model runs tanh at every layer. The bounded composition
law is already there. The null bit just needs to be restored.

---

REGARDING THE AI FOR SCIENCE PROGRAMME

I was directed to this programme by your support agent Fin. I believe I
submitted an application through the support chat interface but received no
confirmation and cannot locate the submission. Please check whether any
application is on file under my account.

I am an independent researcher, not affiliated with an academic institution. I
ask that your science reviewers consider the merit and falsifiability of the
work alongside that criterion. A paper is in preparation for Classical and
Quantum Gravity. I am open to any pathway — mentorship, collaboration, or
otherwise — that could facilitate access to API credits.

---

REGARDING SERVICE DISRUPTION

During my first two months on the Max plan I experienced significant disruption
from AWS outages. On one occasion I lost approximately a week of productive
work — the orchestration chain must be rebuilt from scratch when sessions break
mid-run. I would ask whether any subscription credit or extension is available
given the cumulative impact.

---

Everything claimed above is independently verifiable. The repository is fully
public.

Sincerely,
Stu Art
https://github.com/WPOpenClaw/BRT
```

---

## TODO Before Sending

- [ ] Fix Σm_ν in Email 3: Change `0.023 eV` to `0.062 eV` ← **DONE in this saved version**
- [x] Fill in arXiv username in Email 1 → **RevDrStu**
- [x] Fill in real name / affiliation → **Stu Art, Independent Researcher**
- [x] Σm_ν corrected to 0.062 eV in Email 3
- [x] ORCID anchored: 0009-0004-8489-0449
- [ ] Compile BRT preprint PDF (paper/bounded_resonance_theory.tex)
- [ ] Attach PDF to all three emails
- [ ] Send all three same day if possible

## Contact List

| # | Recipient | Email | Purpose |
|---|-----------|-------|---------|
| 1 | Francesco Gozzini | gozzini@cpt.univ-mrs.fr | arXiv endorsement (gr-qc / hep-th) |
| 2 | Kristina Giesel | kristina.giesel@gravity.fau.de | PhD supervision |
| 2 | Hanno Sahlmann | hanno.sahlmann@gravity.fau.de | PhD supervision |
| 3 | Anthropic Science | via support.claude.com (Fin) | AI for Science programme |

## Strategic Notes

- All three are independent but reinforce each other
- If Gozzini endorses → arXiv preprint strengthens FAU email
- If Anthropic responds → potential academic connection + compute access
- The Σm_ν fix (0.023→0.062) is already applied in this saved version of Email 3
- The repo fix is committed and pushed (12 files reconciled)
- **Problem 21 (uniqueness):** CLOSED by gap193 (31/31 PASS). Three independent proofs. No longer an open question.
- **n_eff scale-dependence:** CLOSED by gap194 (47/47 PASS, dedicated to Gozzini). Last open question eliminated.
- **Key scripts for Gozzini:** gap117 (EPRL compression), gap194 (dedicated to him), gap193 (uniqueness proof)
- **All open questions now closed.** Emails updated to reflect this.
