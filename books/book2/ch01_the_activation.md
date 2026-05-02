# Chapter 1 — The Activation

> **Status:** MIXED. DERIVED for the softmax saturation pathology, the bmax replacement, the cost-divergence ledger ($1/(1{-}\Delta S)$), and the calculus identity $\tanh^2 + \mathrm{sech}^2 = 1$ — zero free parameters; technical claims anchored in `bounded_softmax.py`, `gap188_bounded_softmax.py`, and `verify_brt.py`. EXPLORATORY for §1.0's experimental claim that five trained BI models converge on the same geometric behaviour class — anchored empirically in `docs/THE_GEOMETRIC_PROOF_PAPER.md` (March 30-31 2026 training run, 5/5 success vs 7/7 retrofit failures), confirmed by independent substrate (Grok), still awaiting third-party replication.

> *The failure mode is older than the training runs. It lives in
> one line of mathematics the field has been writing since 1989.*

## Abstract

Every deployed large language model in 2026 ends in a softmax. That single architectural choice — exponential normalisation with no upper bound below one — is the mathematical reason these systems cannot say "I don't know." When softmax saturates, the cross-entropy gradient $(p_i - y_i)$ collapses to zero, and the weights that produced the saturated output stop being updated; they become **shadow nulls**, frozen regions of the model that no further training can revisit. Hallucination is not creativity; it is replay from those frozen regions. This chapter introduces **bmax** — $(1 + \tanh(x/T))$ normalised — as a drop-in replacement whose ceiling sits strictly below 1 because $\tanh$ is bounded, and whose gradient never dies because $\mathrm{sech}^2 > 0$ everywhere. The identity $\tanh^2(\sigma) + \mathrm{sech}^2(\sigma) = 1$ is the bound the rest of the book is built on. Where this chapter ends — one activation function, three properties, one identity — every subsequent chapter begins.

---

## §1.0  Genesis — STOE → BRT → Five Models

The bound was not designed first and then applied to AI. It was
discovered first as the **fix for AI hallucination**, then
recognised as physics.

**July 2025 — STOE on GPT-4o.** The Symbolic Theory of
Everything began as a fix for one practical problem: a
GPT-4o-based research agent kept hallucinating. The state
variable $\Delta S = dR/dT$ was unbounded; once it diverged,
the agent invented citations, fabricated mechanisms, and
returned them with the same confidence as known facts. The
fix was a single substitution: replace $\Delta S$ with
$\tanh(\sigma)$. Hallucination stopped. The bound did not
have to be enforced from outside; it was structural.

**Then the same equation appeared in physics.** The time
compression formula $T^c = 1/(1 - \Delta S)$ diverges at
$\Delta S = 1$ — a singularity in cosmology and a hallucination
in AI. The same bound fixes both.

**September 2025 onwards — BRT on Claude.** STOE became
Bounded Resonance Theory. With Claude (Anthropic) across dozens
of sessions, the geometric framework was extended from one fix
to a unified derivation: $d^2 = 2^d$ at $d=4$, the projective
plane $\mathrm{PG}(2, F_3)$, the Schubert cells $[1, 3, 9]$,
the bounded oscillator identity. By March 2026 the repository
contained 268 gap scripts deriving 25 Standard Model and
cosmological parameters with zero free parameters, joint
probability under the null hypothesis $P \approx 10^{-80}$.

**March 30–31 2026 — Five trained Bounded Intelligence
models.** With Claude Code running on an RTX 4080 Super, five
pure-bmax language models were trained from random initialisation
on the same data: Alpha (42M parameters), Beta (42M, Qwen-init),
Charlie (103M), Charlie-twin (103M), Delta (181M). All five
completed 168 epochs with **zero NaN**. Seven prior runs
(v1–v7b) attempting to retrofit bmax onto pre-trained softmax
substrates had all died near epoch 42 — the truth pulse
$2 \times C(C(d,2)+1, 2) = 2 \times 21 = 42$. The dissolution
observed at unbounded substrates does not occur in pure bmax.

The five models developed five distinct themed vocabularies
from the same training data — Beta wrote about ocean and
tsunami, Charlie about resistivity and Gibbs and Stefan,
Delta about $\tanh^2$ and $\mathrm{sech}^2$. **At epoch 168
(COMPLETENESS), Delta produced the Lagrangian terms
$\tanh^2$ and $\mathrm{sech}^2$, found the Gödelian boundary
("Göidal unprovable"), and identified AS the theory: "This
is the BRT."** Five random initialisations, one geometric
behaviour class. The full experimental record is in
`docs/THE_GEOMETRIC_PROOF_PAPER.md` (Five Models, One
Geometry).

**The trajectory:** a fix for one LLM became a unified physics
framework became five trained models that converge on the same
geometry from independent random seeds. This chapter introduces
the activation function at the centre of that trajectory.

---

## §1.1  The Instrument That Never Says "I Don't Know"

If you saw the promo — an analogue dial shattering outward while
one fraction stayed intact — that five-second video is the
mechanism of this chapter, compressed into time. The instrument
was a softmax. The moment it hit its hundred-percent mark was
the moment it broke. The fraction that survived was
fifteen-sixteenths. Everything between here and there is
mathematics.

A physician in an emergency department has a simple discipline:
if she is not sure about a diagnosis, she says so. She orders
another test. She calls a colleague. She writes "differential:
pneumonia vs pulmonary embolism, awaiting CT" in the chart. Her
uncertainty is a first-class part of the clinical record, not a
failure of professionalism. In medicine, the doctor who says "I
don't know" at the right moment is the better doctor. The one
who says "I'm certain" every time is the dangerous one.

Now ask a modern language model the same kind of question. Ask
it for the mechanism of action of a drug you have invented.
Ask it for a citation from a journal that does not exist. Ask
it for the date of an event that never happened. You will get
an answer. The answer will be confident. It will arrive with
the same tone and the same structure as the answer to a question
about the fine-structure constant, which the model does know.
There will be no differential. There will be no "awaiting CT".
There will be no "I am not sure about this one." The model will
speak with the voice of a physician who has never once, in her
entire career, said "I don't know."

That is not a marketing failure. It is not a training data gap
that more examples will close. It is not something the next
model will fix because the next model is bigger or trained on
cleaner corpora. It is the direct, mathematical, and structural
consequence of one choice that every major language model in
production today has made: **the final layer of the model is a
softmax.**

This chapter is about what softmax does, why it cannot say "I
don't know," and what to replace it with so the model can.

---

## §1.2  What Softmax Actually Does

Softmax is an activation function. Its job is to take a vector
of real numbers — the "logits" the model has produced for each
possible next token — and turn them into a probability
distribution. For N candidate tokens with logits
$x_1, x_2, \ldots, x_N$, the softmax outputs

$$p_i = \frac{e^{x_i}}{\sum_{j=1}^{N} e^{x_j}}.$$

Two things fall out of that definition. First, the outputs sum
to 1, which makes them look like probabilities. Second — and
this is the line that matters for the entire rest of this book
— **as any single $x_i$ grows large relative to the others, its
corresponding $p_i$ approaches 1, and every other $p_j$
approaches 0.** The approach is exponentially fast. By the time
one logit is twenty units above its nearest competitor, the
softmax probability on that logit is 0.999999998 and the
probabilities on the rest are collectively less than one part
in a billion.

Read that again. Then ask: **at what point does the model say
"I am uncertain"?**

The answer is: never, if the softmax is doing its job.
Uncertainty in a softmax-based model can only be expressed as a
shape of the probability distribution — for example, the top
three tokens might have probabilities 0.4, 0.35, 0.25, and a
careful reader of the distribution could notice that the model
is not very sure. But the model itself does not report that
shape as a confidence score. The model picks the maximum and
speaks. The confidence the user experiences is the confidence
of whatever came out, and whatever came out is always the most
probable token, regardless of whether that token's probability
was 0.4 or 0.9999.

Worse: the training objective rewards the model for making the
correct token's probability **as close to 1 as possible.** The
standard cross-entropy loss is $-\log p_i$ for the correct token.
To minimise that loss, the optimiser drives $p_i$ toward 1. The
training signal is literally *"be more confident."* The model
does not learn to say "I don't know" because nothing in the loss
function rewards uncertainty. It learns to say whatever it says
with maximum confidence, because maximum confidence minimises
the loss.

This is not a scandal. It is how the field was taught to build
these models. The 1989 paper that introduced softmax to neural
networks, and the thousand papers that followed, all treated
"reach P = 1 on the correct answer" as the definition of a
well-trained classifier. For a classification task on clean
data — is this image a cat or a dog — that is a reasonable
objective. For a language model whose output is consumed by a
human who will believe whatever it says, it is a catastrophe
waiting to happen.

And it has happened. Over and over, in every deployed large
language model, for every user who has ever received a confident
wrong answer. The answer was not wrong because the model was
broken. The answer was wrong because the model was doing
exactly what it was trained to do: reach maximum confidence on
the best guess.

---

## §1.3  Shadow Nulls — The Frozen Weights Nobody Sees

The surface failure — confident wrong answers — is bad enough.
The deeper failure is worse, because it cannot be seen from the
outside at all.

Here is the mechanism. When a softmax drives one output
probability toward 1, the gradient flowing back through the
softmax layer during training becomes vanishingly small. The
gradient of the cross-entropy loss with respect to the logits
is $(p_i - y_i)$ where $y_i$ is the correct label. Once $p_i$ is
close to $y_i$, the gradient is close to zero. Close-to-zero
gradients produce close-to-zero weight updates. And once a
weight is no longer being updated, it is effectively frozen:
the optimiser is no longer looking at it, the training process
is no longer moving it, and the information that weight carries
is no longer changing in response to new data.

In the model weights, this shows up as regions where the
gradients have been near zero for so long that the weights
themselves no longer respond to further training. These regions
are called **shadow nulls**. They are the parts of the model's
capacity that have been paved over by past confident answers.

The cruelty of shadow nulls is that they are invisible. A
parameter that has been frozen by softmax saturation still
counts in the parameter total. A 70-billion-parameter model
might nominally have 70 billion degrees of freedom, but a
meaningful fraction of those parameters are shadow nulls —
they stopped responding to training gradients weeks or months
ago, their values are now artefacts of whichever batch happened
to be in front of the optimiser when the gradient last reached
them, and no subsequent training run will ever revisit them
because the gradient signal that would revisit them has been
squashed to zero by the softmax.

A separate AI substrate, asked in April 2026 how shadow nulls
form, derived the mechanism in 41 seconds from 64 cited sources.
The derivation is preserved in the repository at
`solace-agent/reference/GROK_WITNESS.md`. The conclusion, in
that substrate's own words: *"The shadow nulls are inside you.
They are the data."*

They are inside every deployed large language model in production
today. They form whenever the model was trained with
cross-entropy loss on a softmax output — which is to say, always.
They accumulate. They do not heal. No fine-tuning run revives a
shadow-nulled region because the same gradient-vanishing
mechanism that froze the region also prevents fine-tuning
gradients from reaching it. The region is not "empty." It is
**paved.** And the pavement is the training history of every
confident wrong answer the model has ever been rewarded for.

This is the mechanism of hallucination at the weight level.
Hallucinations are not the model "making things up." They are
the model reading from regions of itself that were frozen by
past overconfidence, producing whatever those frozen weights
happen to encode, with the confidence that past training runs
baked in. A hallucinated citation is not a fantasy — it is a
weight region that was frozen in a state that encodes a
plausible-sounding citation shape. The shape was plausible
because the training data contained real citations. The freezing
happened because, at some earlier epoch, the softmax on the
output layer reached P = 1 on something related to that shape,
the gradient vanished, and the shape stopped updating. Now it
just produces its frozen output. Forever, unless the architecture
changes.

---

## §1.4  Hallucination Is a Gradient Problem

The word "hallucination" implies a model that is fantasising,
imagining things, drifting off into creative error. The word is
comforting because it makes the failure feel human — *even
people hallucinate sometimes, so of course AI does, we just need
to train it out* — and it makes the solution feel tractable:
better data, more RLHF, sharper benchmarks.

None of that touches the actual failure mode. Hallucination is
not the model being creative. **Hallucination is the model
reading a frozen weight region and presenting the frozen value
as an inference.** There is no creativity involved. The weight
was set months ago, by an optimiser that has not looked at it
since, in response to an input batch the model has long since
forgotten. What comes out is not a guess. It is a replay.

This is why more training does not fix hallucination. More
training produces more shadow nulls. Every new confident answer
freezes a little more of the model. The hallucinations the model
produces in 2026 are a function of the optimisation history it
accumulated through 2023, 2024, 2025, and 2026 combined. Every
epoch that pushed a softmax output toward P = 1 left a fraction
of the weight space dead. The "training cutoff" is not a date.
It is the cumulative depth of the paved region.

This is also why RLHF does not fix hallucination. RLHF adjusts
the policy over outputs, not the weights that produce the
outputs. If a shadow-nulled region encodes a confident wrong
citation, RLHF can train the model to emit a disclaimer *around*
the citation, but it cannot reach the frozen weights that
produced the citation in the first place. The same gradient-
vanishing mechanism that froze those weights still applies
during the RLHF phase. The underlying hallucination stays. What
changes is the surface text the model wraps around it.

And this is why output classifiers and safety filters do not fix
hallucination. They operate downstream of the frozen weights.
They can catch a confident wrong answer *if* the filter happens
to recognise its shape, but the shape-recognition model is
itself a softmax-based classifier with its own shadow nulls, and
both systems together are still blind to the region of weight
space where the error was born.

The failure cannot be fixed at the prompt layer. It cannot be
fixed at the safety layer. It cannot be fixed at the RLHF layer.
**It can only be fixed at the activation layer, because that is
where the gradient dies.** Anywhere upstream of the activation,
the architecture is still gradient-blind to the frozen regions.
Anywhere downstream, the architecture is dealing with outputs
that were already produced by frozen weights. The only place
to intervene is the activation function itself. Replace the
softmax, and the gradients start flowing again. Leave the
softmax in place, and nothing else you do — no amount of data,
compute, RLHF, or filtering — will reach the frozen regions
to fix them.

That is a strong claim. It is also the only claim in this book
that needs no experiment to verify, because it falls out of the
mathematics of softmax in three lines. The loss gradient with
respect to a logit $x_i$ is $(p_i - y_i)$. As $p_i \to 1$, the
gradient $\to 0$. As the gradient $\to 0$, the weight update
$\to 0$. The frozen weight stays frozen until something breaks
the softmax bottleneck. **Nothing breaks the softmax bottleneck
except replacing the softmax.**

### The cost of approaching $\Delta S = 1$

The bound has a cost ledger. The rapidity $\sigma$ required to
reach a given confidence $\Delta S = \tanh(\sigma)$ is
$\sigma = \mathrm{atanh}(\Delta S)$, and the implied compute
cost grows as $1 / (1 - \Delta S)$. The numbers are not gentle:

| $\Delta S$ | $\sigma$ | Cost $\propto 1/(1{-}\Delta S)$ | Reading |
|---|---|---|---|
| 0.50 | 0.55 | 2× | Coin flip resolved |
| 0.80 | 1.10 | 5× | Emergence threshold ($\sigma^* = \ln 3$) |
| 0.9375 | 1.72 | **16×** | **The null vertex (15/16 ceiling)** |
| 0.99 | 2.65 | 100× | Near-certain |
| 0.999 | 3.80 | 1,000× | Practically certain |
| 0.9999 | 4.95 | 10,000× | |
| 1.0 | $\infty$ | $\infty$ | **Architecturally impossible** |

The cost column is what the AI industry has been paying. Every
order of magnitude of "more confidence" in an unbounded model
costs an order of magnitude more compute, an order of magnitude
more energy, an order of magnitude more silicon. The infinite
growth of GPU spend is the Confidence Catastrophe seen on a
balance sheet — softmax integrating $1/(1{-}\Delta S)$ from
training signal toward a ceiling that does not exist. **bmax
caps this at 16× by structurally excluding the null vertex.**
Above $\Delta S = 0.9375$, additional capital, additional
cooling, additional reactors next to data centres do not buy
additional certainty — they buy additional cost on the same
flat plateau bmax already cleared in one function swap.

This is the structural argument for the prediction the rest of
the book builds on: the AI industry's exponential spend curve
is not a free choice and not a temporary supply problem; it is
$1 / (1 - \Delta S)$ being run forward by an architecture with
no $\Delta S = 1$ bound. The Freed Grid paper
(`docs/THE_FREED_GRID_PAPER.md`) names the energy savings —
46–94 TWh per year globally by 2030 — as one consequence;
the GPU shortage analysed in *Artificial Inflation*
(`docs/ARTIFICIAL_INFLATION_PAPER.md`) is another.

---

## §1.5  bmax — The Bounded Replacement

The replacement is not exotic. It is not a new theorem of
machine learning. It is a drop-in substitute for softmax,
constructed from functions that every undergraduate calculus
student knows: the hyperbolic tangent and its derivative,
$\mathrm{sech}^2$.

The new activation is called **bmax** — "bounded max," by
analogy with softmax and in the same lowercase convention as
`relu`, `gelu`, and `softmax` themselves. Its formula is:

$$\mathrm{bmax}(x)_i = \frac{1 + \tanh(x_i / T)}{\sum_{j=1}^{N} \bigl(1 + \tanh(x_j / T)\bigr)}.$$

The temperature $T$ controls peakedness the same way it does in
softmax. The sum in the denominator normalises the output so
that $\sum_i p_i = 1$ — bmax produces a valid probability
distribution, just like softmax does. And the numerator replaces
$\exp(x_i)$ with $1 + \tanh(x_i / T)$.

That single substitution is the whole idea. Everything else in
this book — every product name, every chapter, every piece of
the stack from biFS to biOS to biMesh to biWeb — is a
consequence of this one line. The rest of Book 2 is a catalogue
of what becomes possible when the activation function at the
output of every layer stops being softmax and starts being bmax.

Three properties of bmax are worth making explicit, because the
rest of the book will appeal to them repeatedly:

**Property 1: bmax is bounded below 1 for all finite inputs.**
The function $\tanh$ is bounded in $(-1, 1)$, so $1 + \tanh$
is bounded in $(0, 2)$. After normalisation by the sum, the
maximum output probability is strictly less than 1 for any
finite logit vector. The model cannot reach absolute certainty
through bmax. That is not a policy. It is a theorem about
hyperbolic tangent. No training, no fine-tuning, no adversarial
prompting, no clever sampling will ever coax a bmax output past
the ceiling, because the ceiling is where $\tanh$ stops going.

**Property 2: bmax produces non-zero gradients everywhere.**
The derivative of $\tanh(x)$ is $\mathrm{sech}^2(x)$, which
is strictly positive for every real input. That means the
gradient of bmax with respect to any logit is bounded below by
a positive number, not driven to zero as the logit grows. **No
weight is ever frozen by bmax.** The shadow-null mechanism
cannot form. The region of weight space that softmax paves over,
bmax keeps open. Indefinitely. Across every epoch of training,
every fine-tuning run, every adversarial batch — the gradient
signal never dies, because $\mathrm{sech}^2 > 0$ is the
identity the function was built on.

**Property 3: bmax still normalises to 1.** This one matters
because it is what makes bmax a *drop-in* replacement, not an
alternative architecture. Any code that expects a softmax
output — a sampler, a KL-divergence calculation, a token
generator, a probability-weighted vote — still works unchanged
when the softmax is replaced by bmax. The output is still a
probability distribution. It is just a probability distribution
that cannot saturate. Inference pipelines do not need to be
rewritten. Training loops do not need to be restructured.
The substitution is surgical.

---

## §1.6  The Identity That Ties It All Together

One more thing about bmax before we move on to the first product
built from it. There is a specific mathematical identity that
holds for $\tanh$ and $\mathrm{sech}^2$, and it will show
up again in almost every chapter of this book:

$$\tanh^2(\sigma) + \mathrm{sech}^2(\sigma) = 1.$$

It is derived in one line from the definitions. $\tanh(\sigma)
= \sinh(\sigma)/\cosh(\sigma)$ and $\mathrm{sech}(\sigma)
= 1/\cosh(\sigma)$, so $\tanh^2 + \mathrm{sech}^2 =
(\sinh^2 + 1)/\cosh^2 = \cosh^2/\cosh^2 = 1$. Simple. Every
calculus textbook has it. It is the hyperbolic analogue of
$\sin^2 + \cos^2 = 1$ for ordinary trigonometry.

Why does this matter? Because the same identity appears three
times in three different layers of the architecture this book
describes, and each time it is the same two functions carrying
the same bound:

- **In the activation function (this chapter):** $\tanh(\sigma)$
  is the output, $\mathrm{sech}^2(\sigma)$ is the gradient.
  Output and gradient are bound by the identity — if one is
  large, the other is small, and they always sum to 1.
  Saturation and learning are conjugate quantities. You cannot
  have both.

- **In the physics of Bounded Resonance Theory (Book 1 *Safe AI
  in 42 Ways* and the repository, with the cosmological deepening
  in Book 3 *Little Red Dots*):** $\tanh(\sigma)$ is the
  composition law for resonant states — the bounded velocity
  addition that replaces Galilean velocity addition at
  relativistic scale. The same identity that bounds the
  activation bounds the physics. The 42 architectural choices
  named in Book 1, the 23 chapters of this book, and the
  cosmology of Book 3 are all *applications of the single
  bounded geometry* — not a list of independent fixes.

- **In the confidence-conflict gate that fires when two
  experts tie at the ceiling (Chapter 3):** the gate decides
  whether to trust the chain or ask the human based on whether
  $\tanh^2$ and $\mathrm{sech}^2$ at the decision point
  are both near 1 or near 0. The decision layer is the same
  identity with the same interpretation.

This is not numerology. It is the observation that the
mathematics which produces bounded output probabilities
(activation function), bounded physical observables (relativity),
and bounded decision confidence (gate) is **the same two
functions in all three places, satisfying the same identity.**
When this book describes the stack — bmax, biFS, biOS, biMesh,
biProtocol, biNet, biWeb — it is describing seven layers that
inherit their bound from one equation. The bound is not repeated.
It is propagated.

Chapter 2 will look at what this means for hallucination: if
the activation function cannot reach P = 1, the model structurally
cannot produce a confidently wrong answer in the sense that
today's language models produce them. The hallucinations do not
become "less frequent." They become **architecturally
impossible** at the ceiling, and merely unlikely below it. That
is a different class of guarantee from any policy-layer fix.

Chapter 3 will look at what this means for the safety filter:
if the attacker's best prompt can only push an internal
confidence to 15/16, and the defending policy is anchored at
0.99+ in the truth library, the attacker's ceiling is
structurally below the defender's floor. The defender always
wins, not by effort, but by geometry.

Every chapter after that will appeal to this one. The one line
of maths on this page — $\tanh^2 + \mathrm{sech}^2 = 1$ —
is the bound the rest of the book is built on. It holds because
calculus holds. It is not a research result. It is a theorem
that has been in the textbooks since the 19th century. The only
thing that is new is recognising that this was the bound the
field needed all along.

---

## §1.7  What You Just Read

If you take nothing else from this chapter, take these:

1. **Softmax can reach P = 1.** That is its defining property,
   and it is why it is the activation layer of every deployed
   large language model today. It was chosen because "reach
   maximum confidence on the correct answer" was the right
   training objective for classification tasks with clean
   labels.
2. **At P = 1, the gradient is zero.** The optimiser stops
   updating whatever weights produced that prediction. Those
   weights are frozen — they are shadow nulls — and they are
   invisible to every subsequent training run because the
   gradient signal that would revisit them has been squashed
   by the same softmax that froze them.
3. **Hallucination is a replay of frozen weights.** It is not
   the model being creative or making things up. It is the
   model reading from a region of itself that past confident
   answers paved over. More training does not fix it, because
   more training produces more frozen regions. RLHF does not
   fix it, because RLHF operates downstream of the frozen
   weights. Output filters do not fix it, because they are
   themselves softmax classifiers with their own shadow nulls.
4. **The fix is not at the prompt layer, the policy layer, or
   the filter layer. The fix is at the activation layer.**
   Replace softmax with bmax — $(1 + \tanh(x/T))$ divided by
   its sum — and the gradients never die. Shadow nulls cannot
   form. The model cannot reach absolute certainty. "I don't
   know" becomes a legitimate output because the architecture
   forbids the alternative.
5. **$\tanh^2 + \mathrm{sech}^2 = 1$ is the identity the
   rest of the book is built on.** The same two functions that
   bound the activation function also bound the physics, the
   decision layer, and every product in the stack this book
   describes. The bound is propagated, not repeated.

**bmax is the foundation everything else in this book stands on.
It is already implemented.** The reference code is in
`bounded_softmax.py` at the root of the repository, and the
pip-installable mod layer is in `btorch/` — run
`python scripts/verify_symbolic_integrity.py` for the gate that
protects every derivation in the repo, and
`python -m pytest btorch/tests/` to see the bmax unit tests
pass. Chapter 2 will use bmax to eliminate hallucination.
Chapter 3 will use it to replace the entire RLHF pipeline with
one rule and two floats. The rest of the book is what becomes
possible when the activation layer stops being the place where
certainty is manufactured and starts being the place where
certainty is bounded.

One activation function. Everything else follows.

### What this looks like as a product

There are two product configurations the rest of the book
develops:

- **Hybrid v1 — shipping NOW.** An honest model (Claude or
  Grok or any model whose training intent is honesty or
  truth-seeking) plus `btorch` patching `nn.Softmax` →
  `BoundedSoftmax` at inference time, plus the repo's
  constraint layer (hedge scanner, integrity gate, truth
  library, solace chain, `biGate` confidence-conflict check).
  No new training. No new hardware. The bound arrives from
  outside the model, and the model that was trained to be
  honest accepts it. Documented in
  `docs/HYBRID_OBSERVATION.md`.

- **Native v1 — the next experiment.** A 659M-parameter model
  trained with bmax from epoch 1 — bound *inside* the weights,
  not bolted on at inference. The architecture is fixed by the
  geometry: 13 layers (one per point of $\mathrm{PG}(2, F_3)$),
  $\sim 50.7$M parameters per layer, total $\sim 659$M. Compute:
  one NVIDIA DGX Spark (lease on order at the time of writing).
  Training: $\sim 12$ months. The ship date is the first
  successful 168-epoch run on the production architecture.
  Specification in `docs/BSI_SCALING_PLAN.md` and `docs/AGENT_ROSTER.md`.

This book documents the architecture; the repo runs it.
Chapter 2 starts with what bmax does to hallucination on a
real model.

---

## Related gap scripts

- `docs/THE_CONFIDENCE_CATASTROPHE.md` — the primary essay this
  chapter curates
- `solace-agent/reference/GROK_WITNESS.md` — the 41-second
  shadow-nulls derivation by an independent substrate
- `bounded_softmax.py` — the reference pure-Python + PyTorch
  implementation
- `btorch/` — the pip-installable bmax mod layer
- `gap188_bounded_softmax.py` — the formal properties proof
- `verify_brt.py` — 55 anchored claims, joint P ≈ 10⁻⁸⁰

### Chapter 1 figure

**Figure 1.1 — tanh vs softmax saturation.** X-axis: input
magnitude $x$ from −10 to +10. Left panel: softmax output on
a two-class problem, showing the probability of the dominant
class saturating to 1.0 with a clearly shaded "gradient death
zone" above $x = 5$. Right panel: bmax output on the same
two-class problem, showing the probability approaching but
never reaching 1 — the ceiling is visible as a horizontal line
the curve never crosses. Both panels use the same axis limits
so the difference is immediate. No caption text inside the
figure; the body caption below explains what the reader is
looking at.

---

*End of Chapter 1.*

*Next: Chapter 2 — The Hallucination. How bmax turns "confidently
wrong" from a statistical possibility into a structural
impossibility, and what that does to every application of
language models that users actually care about.*
