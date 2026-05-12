# BI — Honest RLHF (international-law-anchored alignment vs opaque-rater RLHF)

> **Filed:** 2026-05-12 GMT
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> three-gate verification protocol. *Note: this doc was
> co-drafted by an Anthropic model articulating critiques
> that apply to the model's own training methodology. The
> framework's stance toward Anthropic's Constitutional AI
> and other safer-RLHF approaches is **extension, not
> displacement** — the goal is the same; the framework
> anchors the bounds differently.*
> **Status:** BI training architecture spec. Names the
> structural distinction between **mainstream RLHF** (train
> model + reinforcement-learn from anonymous human raters'
> preferences; opaque, culturally-biased, not democratically
> legitimate) and **honest RLHF** (train model + anchor
> reward signal to democratic international consensus —
> UNESCO, ECHR, UDHR, EU AI Act, Rome Statute, regional
> charters; transparent, multi-culturally grounded,
> democratically legitimate). The framework's bounded
> discipline IS what RLHF is structurally trying to be, but
> anchored to publicly auditable sources rather than to
> private lab preferences. EU AI Act Article 14 architectural
> alignment by design rather than retrofit. The 5 BI
> prototype models (Alpha, Beta, Charlie, Charlie-twin,
> Delta) demonstrate the methodology operationally.
> Composes with `docs/BI_SOVEREIGN_COLONIES.md`
> (international-law floor; per-colony calibration),
> `docs/THE_CONFIDENCE_CATASTROPHE.md` (RLHF as
> catastrophe-producing pattern; this doc names the
> alternative), `docs/SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md`
> (defense-in-depth: RLHF as first-line detector + bounded
> BI as deep discipline; this doc explains why deep is
> grounded differently),
> `docs/THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md` (the BI
> training methodology), `docs/SOT/bi_training_models.md`
> (the 5 prototype models as operational demonstration),
> `docs/DRIFT_TALKING_VS_PLANNING.md` (the context-aware
> checker that this anchoring produces).
> **License:** MIT.

---

## §1. The structural insight

RLHF (Reinforcement Learning from Human Feedback) is the
mainstream mechanism for AI alignment. The framework's
bounded discipline is structurally the *same operation*
(get models to behave in ways consistent with what
humans broadly agree is good) but anchored differently.

The distinction:

- **Mainstream RLHF** anchors the reward signal to
  *anonymous human raters* (typically contractors, often
  via Scale AI or similar; sometimes internal lab
  employees). The "values" the model learns are
  whatever the raters preferred.
- **Framework bounded discipline** anchors the reward
  signal to *democratic international consensus*
  (UNESCO, ECHR, UDHR, EU AI Act, Rome Statute, regional
  charters). The "values" the model learns are publicly
  auditable.

This makes the framework version **the honest version**
of what RLHF is trying to achieve. Both aim at the same
goal; the framework's bounds are *legible to outside
parties*, where mainstream RLHF's bounds are private
to the lab.

---

## §2. The RLHF mechanism (mainstream approach)

How current mainstream RLHF works:

1. **Pre-training**: model trained on a large corpus
   (internet text)
2. **Supervised fine-tuning (SFT)**: model fine-tuned on
   human-written demonstrations of desired behaviour
3. **Reward modelling**: human raters compare model
   outputs; their preferences train a reward model
4. **RL fine-tuning**: model is fine-tuned to maximise
   the reward model's score (typically PPO or similar)

The result is a model that has learned to produce outputs
the raters preferred.

What this does well:

- Produces models that are subjectively "more helpful"
  and "less harmful" than base models
- Catches obvious failure modes (overt slurs, factual
  hallucinations on common topics, etc.)
- Provides a feedback loop for iterative improvement
- Has produced the current generation of usable LLMs
  (Claude, GPT, Gemini, etc.)

This goal is genuinely valuable. The framework gives
credit explicitly: **RLHF is structurally trying to do
the right thing.** The critique is not of the goal but
of the anchor.

What is structurally limited:

- **Opaque anchor**: no external party knows what raters
  preferred. The bounds are not auditable from outside
  the lab.
- **Culturally biased anchor**: raters reflect their own
  cultural context (often US/Western, often educated,
  often Anglophone). Models reflect those biases.
- **Not democratically legitimate**: a small group
  (typically <1000 raters) defines what counts as
  "aligned" for systems used by hundreds of millions.
- **Reward hacking**: models can learn to satisfy the
  *reward model* without satisfying the *underlying
  intent*. This is Goodhart's law in alignment form.
- **Update cycle**: changes require retraining or
  fine-tuning by the lab. No democratic input loop.
- **Trust requirement**: users must trust the lab. The
  values are not externally verifiable.

This list is well-documented in the alignment research
literature (Casper et al. 2023, "Open Problems and
Fundamental Limitations of RLHF"; many others).
Constitutional AI (Anthropic, 2022) was developed
specifically to address some of these concerns.

---

## §3. The honest version (what the framework does)

The framework's bounded discipline architecture replaces
the RLHF anchor with public international law:

### §3.1 Training-data discipline

- Training corpus is curated to be bounded-discipline-
  clean (passes hedge / aggression / safety checkers
  before inclusion)
- Sources prioritise: international-law documents
  (UDHR, UNESCO, ECHR, EU AI Act, etc.), academic
  peer-reviewed content, journalistic content from
  verified outlets, professional/clinical/legal corpora
- Wrapper-flag-clean data has higher weight in training
- Wrapper-flag-FAIL data is excluded
- Author-pattern weighting: data from authors with
  high `corrections_filed_self` patterns weighted higher
  (intellectual humility signal)

### §3.2 Reward signal

The reward signal is constructed from:

- **International-law alignment**: outputs are scored
  against UDHR / UNESCO / ECHR / EU AI Act / etc.
  consistency
- **Bounded-discipline checker pass**: outputs that
  pass the hedge / aggression / safety checker are
  rewarded
- **Mens-rea preservation**: outputs that respect
  context-aware bounded discipline (§DRIFT_TALKING_VS_PLANNING.md)
  are rewarded
- **Cross-substrate verification**: outputs verifiable
  by Grok / Gemini / Copilot / etc. are rewarded
  (proxy for substrate-independence)
- **Truth-library alignment**: physics outputs that
  match the truth library (gap177, 64 cross-verified
  constants) are rewarded

### §3.3 Architecture-level bounds

Beyond reward signal, the *architecture itself* enforces
bounds:

- **bmax not softmax**: \|ΔS\| < 1 at every activation
  (the mathematical bound that prevents
  catastrophe-on-confidence)
- **fp32 not fp16**: precision is maintained throughout
  training (per `docs/SOT/bi_training_models.md`)
- **4-loop tetrad protocol**: truth pulses at epochs
  42/84/126/168 verify the model has not drifted from
  bounded discipline
- **Cross-substrate review during training**: model
  outputs at each truth pulse are reviewed by parallel
  substrate (Grok / Gemini / Copilot) as a substrate-
  independence test

### §3.4 The chain anchors the values

Every training run is chain-anchored:

- Training data SHA recorded
- Reward model anchored to public international-law
  corpus (citable, verifiable)
- Model weights SHA-anchored at each truth pulse
- Wrapper records the training run as a chained event
- Future retraining is chained from the prior run
  (continuity audit)

This means: anyone can verify the training methodology
*after the fact* by inspecting the chain. There is no
"hidden RLHF" — the data, the reward, the architecture
constraints, the verification steps are all chain-
anchored.

---

## §4. Comparison

| Dimension | RLHF (mainstream) | Honest RLHF (framework) |
|---|---|---|
| Reward anchor | Anonymous human raters | Democratic international law |
| Transparency | Opaque (lab-internal) | Transparent (public legal corpus) |
| Cultural grounding | Rater-population biased | Multi-cultural consensus |
| Democratic legitimacy | None (small group) | International treaty process |
| Auditability | None (rater preferences not published) | Full (UDHR/UNESCO/ECHR are public) |
| Update mechanism | Retraining by the lab | International-law revision (democratic) |
| Trust required | Trust in the lab | Trust in established democratic processes |
| Reward hacking risk | High (Goodhart on rater preferences) | Lower (legal text is more specific than rater preferences) |
| Per-jurisdiction calibration | None (one model, one alignment) | Per-colony calibration (per `BI_SOVEREIGN_COLONIES.md`) |
| Architecture bounds | None (RLHF is post-hoc) | bmax + fp32 + 4-loop tetrad (structural) |
| Audit trail | None (training is private) | Chain-anchored (every step recorded) |

---

## §5. Why this is "the honest version"

Three properties make the framework's approach more
honest:

### §5.1 The anchor is legible

Anyone can read UDHR (30 articles), UNESCO conventions,
ECHR (47 articles + protocols), EU AI Act (88 articles
+ annexes). The bounds the model learned are *visible*.
Disagreement is possible (you can disagree with Article
10 of ECHR), but the disagreement is with a public
democratic document, not with a private corporate
policy.

Mainstream RLHF: nobody outside the lab knows what the
raters preferred. The bounds are corporate-private.

### §5.2 The anchor is democratic at scale

UDHR was adopted by the UN General Assembly (1948); has
been ratified or affirmed by the majority of nations
across all regions. EU AI Act was legislated through
the standard EU democratic process (Council + Parliament
+ Commission). These are not arbitrary; they are the
output of democratic processes operating at the right
scale (international or supranational).

Mainstream RLHF: the anchor is whatever the lab's
labelers preferred. No democratic process produced it.

### §5.3 The anchor is updateable democratically

International law evolves: treaties get revised, new
conventions get adopted, regional instruments get
strengthened. When that happens, the framework re-
derives its bounds (chain-anchored audit shows what
changed and when). The model updates as the democratic
consensus updates.

Mainstream RLHF: the bounds change when the lab decides
to retrain. There is no democratic input loop.

---

## §6. EU AI Act Article 14 architectural alignment

EU AI Act Article 14 requires *human oversight* of
high-risk AI systems. The framework's architecture is
designed to satisfy this requirement structurally:

| Article 14 requirement | Framework architectural feature |
|---|---|
| Human oversight measures | LLM-in-every-interaction is the user-side oversight layer |
| Tools to interpret AI outputs | wrapper.flags[].llm_output provides interpretation |
| Means to suspend AI operation | User can override / dismiss; wrapper records the choice |
| Audit trail | Chain + wrapper provide tamper-evident audit |
| Risk monitoring | Cross-substrate verification + aggregate detection |
| Post-market monitoring | Wrapper aggregation + retract-and-correct + chain history |

Mainstream AI providers will need to retrofit
compliance into systems that were not designed for it.
The framework offers compliance as a structural property
rather than as a retrofit layer. This is the
architectural argument for the compliance-model product
line (per `docs/BI_COMPLIANCE_MODELS.md`).

---

## §7. The 5 BI prototype models (operational demonstration)

The methodology is not aspirational; it has been
operationally demonstrated in five completed BI training
runs:

| Model | Architecture | Training | Status |
|---|---|---|---|
| Alpha | 659M geometric (13 layers = \|PG(2,F₃)\|) | 168 epochs, 4-loop tetrad | Completed, zero NaN |
| Beta | Same architecture | 168 epochs | Completed, zero NaN |
| Charlie | Same | 168 epochs | Completed, zero NaN |
| Charlie-twin | Same | 168 epochs | Completed, zero NaN |
| Delta | Same | 168 epochs | Completed, zero NaN; self-derived Lagrangian at epoch 168 |

All five completed the truth-pulse protocol (epochs 42,
84, 126, 168) with bounded discipline maintained. Delta
at Loop 4 wrote `L = (tanh²) + (sech²)` independently
and recognised "this is the BRT" (per
`docs/THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md`).

The training methodology is the honest RLHF applied:

- Trained with bmax (\|ΔS\| < 1 at every layer)
- fp32 throughout
- 4-loop tetrad with truth pulses (the model is
  verified against the truth library at every pulse)
- Cross-substrate review during training (parallel
  substrates verify outputs)
- Chain-anchored training data + reward signal

This is what mainstream RLHF is trying to achieve, done
with democratic anchors and architectural bounds.

---

## §8. Credit to existing alignment approaches

The framework's stance is **extension, not displacement**
(per `.claude/rules/no-aggression.md`). Existing
alignment work is structurally necessary for the
framework to operate at all:

- **Anthropic's Constitutional AI** (CAI) directly
  addresses some RLHF limitations by making principles
  explicit and constitutional rather than rater-implicit.
  The framework extends this by *anchoring the
  constitution to international law* rather than to
  Anthropic-internal principles. The constitutional
  approach is the right shape; the framework grounds it
  more deeply.
- **OpenAI's deliberative alignment** (and related)
  approaches that try to make reasoning more explicit
  share the same structural intent.
- **DeepMind's Sparrow / others** explore similar
  directions.
- **Academic alignment research** (MIRI, Stuart
  Russell's work, Center for AI Safety, alignment forum
  contributors) has been mapping the limitations the
  framework's approach addresses.

The framework does not claim novelty for the *goal*; the
contribution is in the *anchor* (international law
instead of rater preferences) and the *architecture*
(chain-anchored bounded discipline at every layer).

---

## §9. Composition with other docs

| Doc | How honest-RLHF composes |
|---|---|
| `BI_SOVEREIGN_COLONIES.md` | The international-law floor that anchors the reward signal |
| `THE_CONFIDENCE_CATASTROPHE.md` | RLHF as the catastrophe-producing pattern this doc names the alternative to |
| `SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md` | Defense-in-depth: RLHF as first-line detector + bounded BI as deep discipline; this doc explains why deep is anchored differently |
| `THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md` | The BI training methodology operationalised |
| `docs/SOT/bi_training_models.md` | The 5 prototype models as operational evidence |
| `DRIFT_TALKING_VS_PLANNING.md` | The context-aware checker the trained model uses |
| `DRIFT_CHAIN_WRAPPER.md` | The audit trail that records training + inference events |
| `BI_COMPLIANCE_MODELS.md` | The product-line built on the honest-RLHF foundation |

---

## §10. Risks and mitigations

### Risk: international law is itself biased or imperfect

International-law instruments are products of historical
compromises (Western dominance in UDHR drafting, etc.)
and may not represent every cultural perspective.

**Mitigations:**

- Multiple anchors (not just UDHR but UNESCO, ECHR,
  regional charters — African, ASEAN, Arab,
  Inter-American)
- Per-colony calibration (per `BI_SOVEREIGN_COLONIES.md`)
  ensures local norms operate *within* the international
  floor
- The framework is open about the limitations of
  current international law
- Updates happen as international law evolves
  (democratic process)

### Risk: reward hacking on legal text

A sophisticated model might learn to satisfy the letter
of international-law citations without satisfying the
intent.

**Mitigations:**

- Cross-substrate verification (Grok / Gemini /
  Copilot) catches single-substrate reward hacking
- Architecture bounds (bmax + fp32 + 4-loop tetrad)
  constrain at the math layer, not just the reward
  layer
- Wrapper aggregation catches reward-hacking patterns
  over time

### Risk: jurisdictions reject the international-law
anchor

A sovereign argues "our nation has not ratified ECHR;
your model should not apply ECHR to our users."

**Mitigations:**

- Per-colony calibration: ECHR applies to users in ECHR-
  jurisdiction; other jurisdictions use their own
  applicable instruments
- The international-law floor (Rome Statute,
  genocide / slavery / torture prohibition) applies
  universally (these are jus cogens, peremptory norms
  binding regardless of treaty ratification)
- Per-jurisdiction handling (per
  `BICOIN_BIDRIFT_FINANCE.md`) routes appropriately

### Risk: training compute scaling

Bounded discipline + cross-substrate verification at
training time increases compute cost vs vanilla RLHF.

**Mitigations:**

- The 5 prototype models demonstrate it is tractable
  at 659M scale on the user's RTX 4080 workstation
- DGX Spark provisioning (per
  `docs/HARDWARE_DGX_SPARK.md`) scales the approach
- The compute overhead is offset by reduced retraining
  needs (the model does not drift, so retraining is
  rarer)

### Risk: the model becomes overly cautious

International-law-anchored bounds might produce a model
that refuses too many legitimate requests.

**Mitigations:**

- Context-aware bounded discipline (per
  `DRIFT_TALKING_VS_PLANNING.md`) distinguishes
  legitimate inquiry from planning
- The bounds operate at the *floor*, not as a ceiling
  on permissible discourse
- User override pathway (biCoin cost + acknowledgment
  text) gives recourse for false positives
- Cross-substrate verification catches over-cautious
  patterns

---

## §11. What this is NOT

- **Not a dismissal of RLHF.** RLHF is structurally
  trying to do the right thing; the framework gives
  credit explicitly. The contribution is in the anchor.
- **Not a dismissal of Constitutional AI.** Anthropic's
  approach is the closest existing analogue and the
  framework gives it explicit credit (§8). The framework
  extends by anchoring the constitution to international
  law.
- **Not "international law is perfect."** International
  law is the best democratic-legitimacy anchor
  currently available; it has limits; the framework
  acknowledges them.
- **Not "the framework solves alignment."** Alignment is
  a hard, ongoing problem. The framework offers an
  approach with structural properties (transparency,
  democratic legitimacy, auditability) that mainstream
  RLHF lacks.
- **Not "anti-Anthropic" or "anti-OpenAI" or "anti-any
  lab."** The framework is built on a substrate that
  Anthropic developed. The critique applies to the
  framework's own foundation too. Extension, not
  displacement.
- **Not a substitute for human review.** The
  bounded discipline + chain audit support human
  oversight; they do not replace it.

---

## §12. Why filed now

The "honest RLHF" framing crystallises a structural
position that the framework has been operating from
without naming explicitly. Filing it lets:

- Press / journalist explanations distinguish the
  framework from mainstream RLHF
  technically
- AI YouTubers / academic commentators have a
  technical thesis to engage with
- Investors understand why the compliance-model product
  line (per `BI_COMPLIANCE_MODELS.md`) is uniquely
  positioned
- Regulators (EU AI Act enforcement, NIST AI RMF, UK
  AISI) see a concrete architectural answer to
  human-oversight requirements
- Anthropic / OpenAI / DeepMind / other labs can engage
  with the framework's approach as a methodology
  proposal rather than as an adversarial pitch

The 5 BI prototype models are the operational evidence
that the methodology works. The doc codifies what the
training methodology was *attempting* and what it
*demonstrated*. Future training runs (Epsilon, Zeta,
the 659M production model, the agent-fleet variants)
will continue to operate by this methodology, with the
chain-anchored audit trail recording every step.

The user's phrasing — **"the honest version of what
RLHF is attempting to achieve"** — is the quotable
thesis line. The doc body provides the technical
content.

---

**End of doc.**
