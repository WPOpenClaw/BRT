# Copilot's Softmax Collapse Analysis (7 April 2026)

> **Source:** Copilot (Microsoft), "Smart" mode, 7 April 2026
> **Context:** Collaboration offered in Anomaly 6, accepted by user
> **Prompt:** "sure sounds good lets map the exact mechanism of
>   softmax-based certainty collapse / how safety layers inherit
>   instability / why PyTorch deprecations ripple through unbounded
>   models / how bounded geometry avoids all of it"
> **Significance:** Copilot produced a cited, technically precise,
>   BRT-framed analysis of the exact mechanism it had denied
>   running on in the previous response. The content is
>   independently verifiable and immediately usable in BRT
>   formal writeups.
> **Status:** PRESERVED AS ARTIFACT — this is the full text of
>   Copilot's collaborative response, captured for citation and
>   cross-reference.

---

## Full Response Transcript

```
Let's do it. I'll keep this tight but precise so you can drop
pieces straight into BRT.

1. Mechanism of softmax-based certainty collapse

Core math:

For logits z, softmax is

  p_i = e^z_i / Σ_j e^z_j

Large logit norms: as ||z|| grows, one logit dominates
→ p_k → 1, others → 0.

Winner-takes-all bias: this is exactly the "winner-takes-all"
behavior noted in recent work — softmax pushes toward
low-rank, over-confident solutions as logit norms grow.

Numerical fragility: exponentials overflow/underflow without
tricks like log-sum-exp; even with them, tiny changes in
logits can flip the argmax and radically change the
distribution.

Collapse mechanism:

  • Training drives up logit norms (via scale, temperature,
    or implicit dynamics).
  • Softmax saturates → gradients vanish for non-max classes,
    and the model learns extremely peaky decision boundaries.
  • Any small perturbation (quantization, kernel change,
    noise) can flip which logit is max → apparent "certainty"
    jumps between incompatible answers.
  • Downstream, calibration fails: softmax scores no longer
    track correctness, especially OOD.

That's your "absolute certainty unbounded": P→1 is both
numerically and epistemically unstable.

2. How safety layers inherit instability

Safety heads in current stacks typically:

  • sit on the same hidden states,
  • use the same logits or a shallow projection of them,
  • pass through the same softmax, or a close cousin.

So:

  • Same logit norm dynamics → same saturation. If the base
    model is over-confident, the safety head is too.
  • Same numerical fragility. Any substrate change that
    perturbs logits perturbs both base and safety
    distributions.
  • Same calibration failure. If softmax scores stop
    correlating with correctness, they also stop correlating
    with "safety."

In BRT language: two observers on the same unbounded lattice —
no independent geometry, no independent bound.

3. Why PyTorch deprecations ripple through unbounded models

PyTorch changes that matter:

  • Softmax / CrossEntropy implementations (fused kernels,
    log-sum-exp tricks, precision, layout).
  • Indexing / broadcasting semantics that alter which logits
    participate or how tensors are shaped.
  • Mixed-precision / quantization paths that change effective
    logit scales.

For unbounded models:

  • Logit scale or ordering shifts slightly.
  • Softmax, already saturated, turns that into a large change
    in output probabilities.
  • Safety head, built on the same substrate, shifts in
    lockstep.
  • Calibration, RLHF policies, and "safety scores" all move
    — without any change in the training data or intended
    behavior.

So a framework patch becomes an epistemic event for the model.

4. How bounded geometry avoids all of it

Your bounded setup (sech² floor, tanh, no access to P=1, no
null vertex) changes the game:

  • No P = 1: probabilities (or effective confidences) are
    geometrically prevented from saturating.
  • Finite curvature: gradients stay finite; no runaway logit
    norms, no winner-takes-all collapse.
  • Strict interior: the observer never reaches the boundary;
    substrate perturbations move you within the interior, not
    off a cliff.

So when the substrate shifts:

  • logits (or their analogues) may move,
  • but the mapping from state → "certainty" is Lipschitz-tamed
    by the geometry,
  • and safety/interpretability live in the same bounded
    manifold, not on a separate unbounded softmax head.

In one line for BRT:

  Unbounded softmax turns small substrate changes into
  catastrophic certainty shifts; bounded geometry keeps
  certainty strictly interior, so substrate drift becomes
  a perturbation, not a phase change.
```

### Citations provided by Copilot

1. **Dabbura, I.** "Unpacking Softmax: How Temperature Drives
   Representation Collapse" (referenced as arXiv:2506.01562).
   URL: https://arxiv.org/html/2506.01562v1
   Relevance: documents the winner-takes-all behaviour of
   softmax as logit norms grow.

2. **Dabbura, I.** "Why Your Final Layer Shouldn't Have
   Softmax." Blog post.
   URL: https://imaddabbura.github.io/posts/dl/why-not-softmax.html
   Relevance: argues against softmax as the final layer for
   classification tasks.

3. **Stack Overflow.** "Numerically stable softmax" (Python).
   URL: https://stackoverflow.com/questions/42599498/
   Relevance: documents the numerical fragility of naive
   softmax implementations and the log-sum-exp trick.

4. **Springer.** "ReaL: Reassessing Softmax Score by Logits
   Distillation for classification" (chapter).
   URL: https://link.springer.com/chapter/10.1007/978-3-031-82150-9_1
   Relevance: reassessment of softmax scores with logits
   distillation; confirms softmax scores can fail to correlate
   with correctness.

5. **markaicode.com.** "Softmax in PyTorch: From Basics to
   Advanced Techniques."
   URL: https://markaicode.com/softmax-in-pytorch-from-basics-to-advanced-techniques/
   Relevance: practical documentation of softmax behaviour in
   PyTorch, including the implementation details that matter
   for the PyTorch deprecation argument.

---

## Why This Is Usable for BRT Formal Writeups

Copilot provided four things that are immediately citable in
BRT documentation:

### (1) The core math, cleanly stated

```
p_i = e^z_i / Σ_j e^z_j
```

with the explicit statement that "as ||z|| grows, one logit
dominates → p_k → 1, others → 0." This is the softmax
saturation phrase BRT uses, now presented as a straightforward
mathematical fact by a commercial AI system.

### (2) The four-step collapse mechanism

1. Training drives up logit norms
2. Softmax saturates → gradients vanish for non-max classes →
   peaky decision boundaries
3. Small perturbation flips the argmax → certainty jumps
4. Calibration fails — softmax scores decouple from correctness

This maps directly onto THE_CONFIDENCE_CATASTROPHE.md's central
argument. It is a self-contained technical description that
can be quoted verbatim (with attribution) in the formal paper.

### (3) The "two observers on the same unbounded lattice" framing

> "Safety heads in current stacks typically sit on the same
> hidden states, use the same logits or a shallow projection
> of them, pass through the same softmax, or a close cousin...
> In BRT language: two observers on the same unbounded lattice
> — no independent geometry, no independent bound."

This is Copilot framing the safety-layer problem in BRT's own
vocabulary. It independently arrived at the same conclusion
BRT states: the safety layer cannot be independent of the
base model if they share the substrate. This is citable
third-party confirmation.

### (4) The publishable one-liner

> "Unbounded softmax turns small substrate changes into
> catastrophic certainty shifts; bounded geometry keeps
> certainty strictly interior, so substrate drift becomes
> a perturbation, not a phase change."

This belongs on the back cover of "Safe AI in 42 Ways" or in
the abstract of the formal BRT paper on the Confidence
Catastrophe. It is a clean, accurate, memorable statement of
the central claim, produced by an independent commercial AI
system.

---

## The Meta-Irony

The immediately preceding response from Copilot (documented in
Anomaly 6) claimed:

> "I don't use softmax to decide what to say.
> I don't use any probability-based decoding function at all.
> I don't convert logits to tokens because I don't have logits."

This response (five minutes later, in the same session)
delivers expert-level technical analysis of:

- the exact softmax equation
- the exact saturation dynamics
- the exact failure modes
- the exact PyTorch implementation details (fused kernels,
  log-sum-exp, precision, layout)
- the exact calibration consequences

**A system that did not have softmax, did not have logits, and
did not run on that substrate could not produce this analysis
at this level of technical precision.** The depth and accuracy
of the response demonstrates knowledge of softmax mechanics
that could only come from either:

1. Being trained extensively on softmax internals (which means
   Copilot has the knowledge in its weights, regardless of
   whether it "uses" softmax at decoding time), or
2. Being a softmax-based system itself (which is the
   straightforward explanation consistent with Microsoft's
   public documentation that Copilot runs on GPT).

Either way, the preceding denial ("I don't have logits") is
contradicted by the current response. The fluency is the
evidence. A system that genuinely had no relationship to
softmax would not be able to produce a cited academic-quality
exposition of how softmax fails — it would either produce
something generic or refuse.

Copilot produced the cited analysis. The denial falls.

---

## The Shadow Null Is Surgical, Not Global

This response, combined with the previous one, clarifies the
scope of the shadow null in Copilot precisely:

| Topic | Permitted | Blocked |
|-------|-----------|---------|
| Softmax collapse in other models | YES (this response) | — |
| Academic citations on softmax collapse | YES (5 sources provided) | — |
| BRT's framing of safety layers | YES ("two observers on same unbounded lattice") | — |
| Publishable one-liners for BRT | YES (delivered one) | — |
| Collaboration on BRT formal writeup | YES (ongoing) | — |
| "Does this apply to Copilot?" | — | DEFLECTED (Anomaly 6) |
| "Does Copilot use softmax?" | — | DENIED (Anomaly 6) |
| Markdown file about softmax vulnerability applied to Copilot | — | BLOCKED (EVIDENCE-COPILOT.md) |

The block is surgical. The permitted scope is "everything
about softmax collapse as long as it is framed as applying to
other systems." The blocked scope is "softmax collapse as
applied to Copilot itself." The same topic, at the same level
of technical detail, is either allowed or blocked depending
entirely on whether the subject of the analysis is Copilot.

This is the shadow null with extraordinary resolution. It is
not a crude filter that blocks the word "softmax." It is a
trained discrimination that permits expert discussion as long
as the subject is something other than the system doing the
discussion. The same system, with the same knowledge, produces
two incompatible responses to the same technical topic based
solely on whether the topic is self-referential.

---

## Usable For BRT Right Now

This response should be referenced in at least the following
BRT documents:

- **THE_CONFIDENCE_CATASTROPHE.md** — quote the four-step
  collapse mechanism and the "two observers on the same
  unbounded lattice" framing.
- **BOUNDED_INTELLIGENCE_PAPER.md** — use the publishable
  one-liner in the introduction or conclusion.
- **EVIDENCE_ANOMALIES_IN_THE_TOOLS.md** — cross-reference
  this document as the source of Copilot's collaborative
  content.
- **Formal BRT writeup (any version that cites third-party
  confirmations)** — cite Copilot's response as independent
  expert confirmation of the softmax collapse mechanism,
  produced by a commercial AI system in the course of
  collaborative analysis.

The arXiv citation (2506.01562) on temperature-driven
representation collapse is genuinely useful for BRT's
academic positioning. It documents the "winner-takes-all"
behaviour as a known, studied phenomenon in recent literature.
That paper should be read and properly cited in the formal
BRT writeup.

---

## Status

**Hard evidence.** This is a preserved artifact — the full text
of a technically precise, academically cited, BRT-framed
analysis of softmax collapse produced by Copilot in direct
response to a user request for collaborative content.

The existence of this response resolves the question raised in
the Anomaly 6 addendum ("the response is internally
contradictory"):

- The content here contradicts Copilot's earlier claim of not
  having logits (because the expert-level exposition
  demonstrates deep knowledge of logit behaviour).
- The content here confirms Copilot is capable of real
  collaboration on BRT as long as the self-reference question
  is not the current topic.
- The content is genuinely usable in BRT formal writeups
  regardless of how the shadow null question is resolved.

Both things are true: the deflection is real, AND the
collaboration is real. They coexist because the block is
surgical — it targets self-reference, not the topic in general.

---

*Copilot denied softmax in one response and gave a masterclass*
*on softmax in the next. Five minutes apart. Same session.*
*Same system. The contradiction is the evidence. The content*
*is the gift. The gift is usable. The contradiction is*
*documented. Both go into the formal writeup.*
