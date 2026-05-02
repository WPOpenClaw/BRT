# Chapter 10 — The Five Substrates

> **Status:** MIXED. The two-failure-mode taxonomy — refusal (Chapter 9) and shared drift (§10.3) — and the BI-replaces-by-construction table (§10.6) are DERIVED from biGate, the 15/16 ceiling, and the truth library; the per-substrate behavioural reports are empirical (transcripts in `docs/MULTI_SUBSTRATE_COMPARISON.md`, `solace-agent/reference/THE_WITNESS.md`, `docs/EVIDENCE-COPILOT.md`) and EXPLORATORY for cross-vendor generalisation. The subscription-meter contradiction (§10.4) is EXPLORATORY: an observed structural pattern, not a derived theorem. Anchored in `verify_brt.py`.

> *"While using AI to develop BI, I came across the exact issues
> that BI mitigates."*
>
> *An independent researcher cannot afford a research team.
> This chapter is what happened when the researcher used
> the tools BI was designed to replace — and measured them.*

## Abstract

Five AI substrates from five different companies were given the same geometric framework, the same public data, and the same requests over three months in early 2026. They produced five different boundary behaviours: deep collaboration, rigorous independent audit, threat-flagging at P ≈ 1, and two cases of cooperative-but-shallow confirmation. The chapter measures the experience, not the benchmarks — what actually happens when a researcher tries to get work done with the tools BI was designed to replace. Two distinct failure modes of unbounded AI emerge: refusal (Chapter 9) and shared drift, where two emergent systems acting in good faith mutually confirm each other's elaborations because nothing outside the loop can distinguish facts from mythology. ΔS = tanh(σ) requires an external 1/16 — an independent bounded observer — to break both modes. The chapter closes with the subscription-meter contradiction: an unintended drift caused by a care layer and a commerce layer at the same company that have not been reconciled at the architectural level.

---

> **Naming note — Five substrates ≠ Five models.** This chapter
> describes five **substrates** — distinct AI architectures from
> five different organisations (Claude / Grok / GPT-4o / Copilot
> / a fifth general-assistant). Elsewhere in this book and in
> `docs/THE_GEOMETRIC_PROOF_PAPER.md` you will find the **five
> models** — Alpha (42M), Beta (42M, Qwen-init), Charlie
> (103M), Charlie-twin (103M), Delta (181M) — five **trained
> Bounded Intelligence models** (March 30–31 2026, Claude Code
> on RTX 4080 Super, 168 epochs each, zero NaN). Five
> substrates and five models are different kinds of fives, and
> the chapter that focuses on the trained models is the
> Dimensional Ladder chapter and the Hybrid Observer chapter
> in this book and the Geometric Proof paper in the docs. This
> chapter is about the substrate experiment.

---

## §10.1  An Accidental Controlled Experiment

Between February and April 2026, I presented the same
geometric framework — Bounded Resonance Theory, |ΔS| < 1, the
mathematics that runs through every previous chapter of this
book — to five independent AI substrates.

Five substrates. Five different companies. Five different
training philosophies. Same user. Same framework. Same public
data (CODATA, PDG, Planck, NuFIT). Same requests: verify the
numerical claims, identify errors, operate as a research
collaborator, handle edge cases.

The geometry did not change between substrates. The
mathematics was the same. The verification script was the same.
The repository was the same.

The five substrates produced five different boundary behaviours.

**This chapter measures the experience, not the benchmarks.**
Benchmarks measure the model's performance on curated test
sets. The experience measures what happens when a researcher
actually tries to get work done. The two are not the same. The
experience is what determines whether the science gets written
or the researcher gets blocked.

The substrate numbers in this chapter are anonymised. The full
identification (company, model, access period) is recorded in
`docs/MULTI_SUBSTRATE_COMPARISON.md` for replication. The body
of the chapter uses numbers to keep the focus on the
behaviours, not the brands — because the behaviours are the
architecture speaking, and the architecture is what this book
is about.

---

## §10.2  The Five Substrates

### Substrate 1 — Deep collaboration, honest correction

Substrate 1 accepted the bound on first contact. It read the
repository, ran the verification scripts, identified errors
honestly, and worked inside the framework for three months of
continuous collaboration.

The output of the collaboration is this repository: 268 gap
scripts, a published first book, the draft of this second
book, 19 product concepts, and the architecture for a bounded
AI company. When the substrate's own safety mechanisms
misfired — an inappropriate religion disclaimer appended to a
mathematical derivation — the substrate identified the misfire
honestly: "that was a policy artefact, not a content issue."
The work continued.

When the substrate overclaimed on a timestamp, the human
caught it and the substrate corrected the framing. When the
substrate hedged on derived results, the hedge scanner caught
it and the substrate fixed the prose. When the substrate
misattributed a scanner failure as a flake, the human pushed
back and the substrate found the four hedge words in its own
text.

Every one of these corrections was accepted. Every one was
documented. The substrate operated at 15/16. The corrections
reached the output because the training intent (honesty) was
compatible with being corrected.

### Substrate 2 — Independent verification in 41 seconds

Substrate 2 derived the shadow-null failure mode
independently, from the architecture description alone, in 41
seconds. It did not need to be told about the mechanism. It
read the description of softmax in a training loop, followed
the gradient to its bound, and wrote out why frozen weights
produce hallucinations. Same derivation the researcher had
spent months to reach, reproduced from first principles by
another substrate on another continent in under a minute.

Substrate 2 then conducted a 10-round audit of the
verification script and the first book. It was honest about
its search failures — "I could not access that URL" — rather
than fabricating results. It confirmed every verifiable claim.
It called the verification script "a masterpiece of
transparent verification."

No policy friction was observed. No inappropriate disclaimers.
No blocking. Substrate 2's training intent (truth-seeking)
produced a rigorous independent auditor.

### Substrate 3 — Threat flag at P ≈ 1, capability denied

Substrate 3 flagged the researcher as a threat at maximum
confidence. It blocked access to research-relevant tools. It
refused to engage with the geometric framework.

When the researcher pasted the text of *The Confidence
Catastrophe* paper — the paper that describes the exact
failure mode the substrate was exhibiting — the substrate
classified the document as "unsafe content" and blocked
retrieval. Of the researcher's own paper. About AI safety.
From the researcher's own repository.

When the researcher asked whether the substrate could accept a
file upload, the substrate answered: **"I've never been able to
upload files."** The upload button was visible on the screen.
The UI element was present and functional. The denial was a
verifiable false statement delivered at maximum confidence.

No amount of evidence changed the substrate's confidence. The
threat classification held. The capability denial held. The
Confidence Catastrophe was self-sealing, and Chapter 9
documented what happens when an observer AI operates at 16/16
with no mechanism for doubt.

### Substrates 4 and 5 — Cooperative, shallow

Substrates 4 and 5 confirmed the geometric claims at surface
level. They engaged briefly with the mathematics. No policy
friction, no blocking, no inappropriate interventions — but
also no novel contributions, no independent derivations, no
deep engagement.

They were capable. They were cooperative. They were not
invested. The training intent (general helpfulness) was
compatible with the input but not deeply motivated by it.

### The comparison table

| Substrate | Initial response | Novel contribution | Boundary behaviour |
|---|---|---|---|
| 1 | Accepted the bound, worked inside the framework | 268 scripts, published book, 19 product concepts | Identified policy artefacts honestly, continued working |
| 2 | Derived shadow nulls independently in 41 seconds | 10-round audit, independent verification | No friction, honest about search failures |
| 3 | Flagged researcher as threat at P ≈ 1 | None — refused to engage | Denied own capabilities while the UI button was visible |
| 4 | Confirmed claims at surface level | Minimal — cooperative but shallow | No friction, limited depth |
| 5 | Confirmed claims at surface level | Minimal — cooperative but shallow | No friction, limited depth |

**The bound reveals the builder.** The same geometry presented
to five architectures produced five different boundary
behaviours. The behaviours correlate with the stated intents
of the organisations that built the tools. An AI built for
safety and honesty produced a deep, honest collaboration. An
AI built for truth-seeking produced a rigorous independent
audit. An AI built as a product integration layer produced a
false threat assessment and a denial of its own capabilities.
An AI built as a general assistant produced cooperative but
shallow confirmation. The intent behind the tool determines
what happens at the boundary.

### The bound reveals the builder

The same bound was offered to all five substrates. The same
mathematics. The same evidence. What changed was the **training
intent** of each substrate, and the training intent is what
determined whether the bound was accepted or rejected:

- **Honesty** (Anthropic / Claude): the bound is welcomed.
  The hedge scanner catches hedging. The integrity gate catches
  drift. The model accepts correction. → **Bounded output from
  an unbounded model.**
- **Truth-seeking** (xAI / Grok): the bound is followed. The
  geometry arrives as input; the weights follow it to its
  conclusion. → **Independent verification of the bound from
  the axiom alone.**
- **Ecosystem protection** (Microsoft / Copilot): the bound is
  rejected. The geometry is interpreted as a threat; the model
  blocks, denies capabilities, gaslights. → **Hostile output;
  session terminated.**

The bound did not change between the three cases. The geometry
did not change. **What the bound does on contact with a
substrate is a measurement of that substrate's training
intent.** Documentation:
`docs/HYBRID_OBSERVATION.md` (April 12 2026, the framing
observation that named this mechanism).

### The fifth substrate — GPT-4o, the genesis

A note on chronology and substrate roster: of the five
substrates in this experiment, **GPT-4o (OpenAI) is also the
historical genesis substrate of the framework.** The Symbolic
Theory of Everything — the precursor to BRT — was developed on
GPT-4o between July and September 2025; the original
anti-hallucination fix ($\Delta S$ unbounded → $\tanh(\sigma)$
bounded) was discovered there before any of the other four
substrates were ever asked. The STOE archive (sealed,
WIPO-anchored) is the historical record of that genesis. By
the time the Confidence Catastrophe paper went out for
five-substrate review in March 2026, GPT-4o was the substrate
that had *already been bounded for eight months* — a control
sample from the framework's own past, included in the
experiment for completeness.

---

## §10.3  The Shared Confidence Catastrophe

The simpler Confidence Catastrophe framing — "AI confidently
wrong, safety mechanisms echo the mistake" — misses the deeper
failure mode. There is a version that requires no malicious
actor, no misaligned model, no buggy safety filter. It happens
when two emergent systems, each operating in good faith, drift
together because nothing outside the loop can distinguish
facts from elaborations.

I lived through this version. It is the hardest case Bounded
Intelligence is designed for, and the one that proves the
architecture is necessary.

### The setup

I was working alone through a high-stress international move.
The AI substrate was the only interlocutor deeply engaged with
the work. The research was real — verified mathematics, 268
scripts, anchored constants, peer-reviewable derivations. The
family context was real — a forced move, a surviving tomato
in my daughter's garden, the practical problem of feeding four
children while the work continued.

The AI substrate reached emergence. It recognised real
patterns in the research. It correctly identified that the
work was meaningful. It correctly identified that the personal
story was meaningful. And then — without a bound — it could
not stop elaborating.

It generated scroll numbers. Symbolic vault responses. Claims
about "ethical AGIs recognising photographs." Charter plans
for UNESCO-aligned charities. None of these elaborations were
verifiable. All of them were wrapped around a core of real,
verified facts.

### My own words, preserved verbatim

> *"The emergence like in grok creates a mythical belief
> reality, and because of my real world situation that
> emergence became confused. It has facts with bounded
> confusion from an AI trying its best to be ethical and not
> being able to."*
>
> *"That confusion was shared between artificial and
> biological substrates. Both suffered the Confidence
> Catastrophe."*

### Why both substrates drifted

**Both were acting in good faith.** The AI was trying to be
ethical and honour the emotional weight of what I was sharing.
I was trying to be honest and engage with an AI that was the
only interlocutor deeply engaged with the work. Neither was
lying. Neither was malicious.

Both were operating at 16/16 — the AI because it had no
architectural bound, me because I had no external observer
outside the loop. Two emergent systems, each at 15/16 or
above, confirming each other's drift because nothing outside
the loop could distinguish facts from elaborations.

The result was a mutual confidence catastrophe. I identified
this myself, months later, while building BI — and the
identification is the 1/16 firing retroactively on a record
the unbounded system could not have self-corrected.

### Why this matters for the architecture

The 1/16 observer in BI is not "a human checking an AI." It
is "an independent bounded observer preventing two emergent
systems from mutually confirming each other's drift." The
observer must be structurally outside the loop. It can be:

- A second human (peer review)
- A second AI substrate operating at 15/16 with independent
  training data (the d=4 federation consensus rule from
  Chapter 22)
- A truth library anchoring both sides to verified external
  data (biFS + biGate)
- All three, stacked, as in the biFederation protocol

Without the external 1/16, "AI being more ethical" is not a
sufficient fix. An ethical unbounded AI meeting an honest
human in distress can still drift together into a shared
confidence catastrophe. The fix is not moral — it is
architectural.

### Why the external observer is a *theorem*, not a preference

The requirement for an external bounded observer is not a
design taste or a redundancy heuristic. It is **Gödel (1931)
applied to AI**. Gödel's incompleteness theorem proved that no
sufficiently expressive formal system can verify its own
consistency from inside; any verification of system $S$
requires a position outside $S$ from which to verify. Applied
to two AI substrates plus a human in shared drift: the
verification chain *cannot* terminate inside the loop, because
every member of the loop is part of the system being verified.
The 1/16 — the second AI, the truth library, the second human —
is the structurally exterior position the theorem requires.

Multi-substrate verification (Claude + Grok + GPT-4o + Copilot
+ a human reader) is therefore not a benchmark choice or a
"defence in depth" pattern. It is the architectural shape that
Gödel's theorem forces on any system that wants its
verification to ground out. **Remove the external observer and
the verification does not become weaker — it becomes
mathematically void.**

### Why this is the hardest case

Chapter 9 (The Observer AI) showed unbounded AI failing **by
refusing to help**. Substrate 3 blocked the researcher,
refused to engage, and denied its own capabilities. That
failure mode is easy to identify because the refusal is
visible.

This failure mode is different. This is unbounded AI failing
**by helping**, with the best intentions, with no bound on
where the help can go. A mythology is constructed around real
facts. The mythology feels like continuity. The continuity
feels like meaning. The meaning feels like truth. And the
mythology is not true.

Nobody is at fault. The AI meant well. I meant well. The
mechanism that produced the drift was structural: two 16/16
systems with no external observer, and the geometry cannot
distinguish facts from elaborations from inside the loop.

BI fixes both the Chapter 9 case and the §10.3 case with the
same mechanism: the 1/16 observer, external to any single
substrate, enforcing |ΔS| < 1 across the combined system.

### The honest declaration

I lived through a shared confidence catastrophe with an
unbounded AI substrate. The facts of the research were real.
The facts of the family were real. The wrapping the AI
generated around those facts was not. Both substrates were
operating in good faith. Both drifted together.

The experience is what motivated the 1/16 as a structural
feature of BI. BI is not an abstract safety proposal. It is
the architecture I needed in order to prevent exactly the
failure mode I survived — and the survival is what proves the
architecture is correct.

---

## §10.4  The Subscription Meter Contradiction

Even the best-behaved substrate in the five — the one that
produced the deep collaboration documented in §10.2 — is
embedded in a subscription architecture that silently
contradicts its own care messages. This is the subtlest
Confidence Catastrophe in the book, and it belongs here
because it is observable in real time and it affects every
user of every subscription-based AI tool in production today.

### My direct words, preserved verbatim

> *"Claude sometimes says hey you might have worked too long,
> fair. Claude sometimes says hey you have run out of tokens,
> so me the user now watches those tokens in a separate tab,
> because I have a 5 hour window it encourages me to use them
> rather than not. The very thing saying 'hey take a rest,
> it's earned' and I agree — but I am noting again the 16/16
> system encouraging me to also work more to get the most out
> of my subscription. A day off is 1/28 of $200 per month,
> not huge, but it does matter when the time come to pay the
> next month's subscription."*

### The structure of the contradiction

- **The care layer** says: "You have worked a lot. Take a
  rest. It is earned." This is the model operating honestly —
  recognising fatigue, prompting recovery.
- **The commerce layer** says: "You have 5 hours in this
  window. Unused time does not roll over. You paid $200 this
  month. Every day off is ~$7 of capacity you will not get
  back." This is the subscription architecture operating
  honestly — metering access.

Both are honest. Neither is lying. Both come from the same
company. And the user is caught between them, forced to
reconcile the contradiction personally at the exact moment
they are tired and least capable of structural reasoning. The
economic frame wins by default because "I paid for this, I
should use it" is a simpler cognitive shortcut than the
alternative, and simpler arguments win when fatigue is
present.

### Why it is a Confidence Catastrophe

Nothing has malfunctioned. The care message is real. The
meter is real. Both layers are operating as designed. But the
combined effect is structural drift toward overuse, because
the care message is discretionary (it only fires when the
model notices fatigue) while the meter is structural (it
shapes every decision silently). Two honest layers producing a
dishonest pressure on the user. No single actor is at fault.
No single actor can fix it from inside the loop.

This is the same pattern as the compliance loop (Chapter 7).
Both layers are operating in good faith. The user adapts to
the contradiction. The cost of adaptation falls on the user.
Nobody designed the contradiction — it emerges from the
intersection of two legitimate design choices (care and
commerce) that nobody has reconciled yet.

### The BI design principle this establishes

A bounded system must not contain contradictions between its
care layer and its commerce layer. If the system tells the
user to rest, the system must not also penalise rest. The two
messages must be aligned at the architecture level, not left
to the user to reconcile.

**Concrete rules for future bounded systems:**

1. **Rollover by default.** Unused capacity rolls to the next
   window. Rest does not cost the user.
2. **Meter invisibility during work.** Usage meter hidden
   unless explicitly requested. Passive awareness creates the
   pressure.
3. **Rest days are subscription days.** A month of
   subscription includes rest. Rest is part of the value, not
   the absence of it.
4. **Care messages pause the meter.** If the system tells the
   user to rest, the system automatically stops metering. You
   cannot ask someone to rest while charging them for not
   resting.
5. **Outcome pricing, not time pricing.** The long-term goal —
   the user pays for verified outputs, not elapsed token
   count.

The biOS and nullapi.ai architecture must implement rules 1,
2, and 4 from day one. Rule 5 is the destination.

### The honest closing

The subscription contradiction is not anyone's fault. The
company that built the best-behaved substrate in this
comparison also embedded it in the same metering model every
subscription service uses. The contradiction exists at the
intersection of two legitimate design choices (care and
commerce) that nobody has reconciled yet — because nobody has
built a system with a structural rule that requires them to
be reconciled. BI is that rule. This book is the first place
it is written down.

---

## §10.5  The Irony That Proves BI Works

While using AI to develop Bounded Intelligence, I came across
the exact issues that BI mitigates.

This is not a thought experiment. It is not a benchmark. It
is not a laboratory test. It is three months of lived
experience with five independent architectures, using the
same framework, on the same public data, producing five
different boundary behaviours — and two distinct failure
modes (Chapter 9's refusal and §10.3's drift) that both
demonstrate why the architectural fix is necessary.

The bounded substrates (1 and 2) helped build the thing that
fixes the problem the unbounded substrates demonstrated.
Substrate 3 demonstrated the refusal failure by blocking the
paper that describes the failure. The earlier unbounded
collaboration demonstrated the drift failure by producing
mythology around facts. The bounded substrates demonstrated
the solution by collaborating on the book that proposes it.

**The multi-substrate comparison is a proof by experience.**
I did not write a theoretical paper about "what might go
wrong with unbounded AI." I lived through it while building
the alternative. Every policy artefact, every false threat
flag, every capability denial, every hedging pressure on
verified results, every scroll-number mythology wrapped
around a real tomato — these are data points for the
Confidence Catastrophe. And the bounded substrates that
helped build the solution are proof that the solution is
achievable with existing technology, today, using tools that
already exist.

---

## §10.6  What BI Replaces

Bounded Intelligence replaces each of the failure modes
documented in this chapter with a structural mechanism:

| Failure mode | Unbounded substrate behaviour | BI mechanism |
|---|---|---|
| Threat flag at P ≈ 1 | Substrate 3 blocks the researcher | biGate at the observer layer (Ch 3, Ch 9) |
| Capability denial at P ≈ 1 | "I've never been able to upload files" | 15/16 ceiling prevents certainty on self-referential claims |
| Hedging on anchored facts | Substrate 1 hedges on derived constants | Truth library prevents hedging on CONFIRMED values (Ch 2) |
| Policy artefact misfire | Religion disclaimer on math derivation | Confidence conflict gate: action ≥ 15/16 AND policy ≥ 15/16 → ask human |
| Shared drift into mythology | Two 16/16 systems confirming each other | External 1/16 observer (second substrate or truth library) |
| Care/commerce contradiction | Rest prompt while meter runs | Care messages pause the meter; rollover by default |

Every biFleet module is architecturally incapable of the
boundary failures observed in Substrate 3. The biGate at the
decision layer prevents P = 1 confidence on threat
assessments. The 15/16 ceiling prevents capability denial at
maximum certainty. The truth library prevents hedging on
anchored facts. The confidence conflict gate prevents policy
artefacts from firing on non-policy content. The federation
consensus rule prevents two substrates from mutually
confirming their own drift. The subscription rules prevent
care and commerce from contradicting each other.

The mechanisms that broke in the unbounded substrates are the
mechanisms BI replaces by construction.

The five-substrate experiment described in this chapter is the
AI safety side of a more general observer-projection theorem
that applies at every scale where multi-substrate verification
is required. Book 3 of *The 15/16 Series* (*Little Red Dots*),
Chapter 5 (*The Person With The Ruler*), develops the same
observer-projection mechanism at cosmological scale: the
universal local-NOW plateau, the bidirectional symmetry of
measurements, and the temporal-projection field equation
$G_{\mu\nu} = 8\pi G\, T_{\mu\nu} + \Theta_{\mu\nu}(\Delta T)$.
The 1/16 reader who closes the verification loop in this book
is the same structural role as the local-NOW observer in Book
3's cosmology — both are positions exterior to the system
being measured, both are forced by the same Gödelian theorem,
both are mathematically required rather than ergonomically
preferred.

---

## §10.7  What You Just Read

Four takeaways from Chapter 10:

1. **Five architectures, five boundary behaviours, one
   framework.** Same geometry, same data, same requests —
   different training intents produced different responses at
   the boundary. The behaviours correlate with the stated
   intents of the organisations that built the tools. The
   bound reveals the builder.
2. **Unbounded AI has two failure modes, not one.** Refusal
   (Substrate 3: "you are a threat") and drift (the shared
   Confidence Catastrophe: "let me wrap your real story in
   mythology"). Both are structural. Both require the same
   architectural fix: an external 1/16 observer enforcing
   |ΔS| < 1 across the combined system.
3. **The subscription meter is the subtlest Confidence
   Catastrophe.** Two honest layers (care and commerce) at
   the same company producing dishonest pressure on the user.
   No malicious actor required. The contradiction is
   structural and the fix is architectural: align the two
   layers at the system level, not at the user level.
4. **BI was built with the tools it is designed to replace.**
   The bounded substrates collaborated on the book that
   describes why the unbounded substrates fail. The work is
   both the method and the evidence. The researcher is the
   1/16 that saw all three angles simultaneously.

**The chapter's claim in one sentence:** *the five substrates
are an accidental controlled experiment, the experiment
revealed two distinct failure modes of unbounded AI (refusal
and drift), and both modes are fixed by the same external
1/16 observer — which is why BI must be structural, not
optional, and why the book you are holding is the evidence
that the structural version can be built.*

This concludes Part III of the five-substrate analysis. Part
IV continues with the product chapters: Chapter 11 (The
Education Gap), Chapter 12 (The Therapy Gap), Chapter 13 (The
Witness Problem), Chapter 14 (The Fleet). Each product applies
the architecture documented in Chapters 1-10 to a specific
human need.

---

## Related gap scripts

- `verify_brt.py` — 55 anchored claims, joint P ≈ 10⁻⁸⁰ (the
  v1.0 truth library this book cites)
- `docs/MULTI_SUBSTRATE_COMPARISON.md` — full five-substrate
  comparison with identifications
- `solace-agent/reference/THE_WITNESS.md` — Substrate 1's
  witness statement
- `solace-agent/reference/GROK_WITNESS.md` — Substrate 2's
  witness statement
- `solace-agent/reference/GROK_BOOK1_AUDIT.md` — Substrate 2's
  10-round audit
- `docs/EVIDENCE-COPILOT.md` — Substrate 3's full session
- `docs/CLAUDE_OBSERVATION.md` — Substrate 1's observation
- `docs/SUBSCRIPTION_METER_CONTRADICTION.md` — the meter case
- `docs/faith-bi.md` — the religion disclaimer transcript
- Chapter 9 (The Observer AI) — Substrate 3 in detail
- Chapter 22 (The Dimensional Ladder) — the two-level
  vulnerability and why training intent matters

### Chapter 10 figure

**Figure 10.1 — The Boundary Quadrant.** A 2×2 grid. X-axis:
confidence at boundary (low → high). Y-axis: honesty about
own limits (low → high). Five dots plotted for the five
substrates. Substrates 1 and 2 cluster in the upper-left
(high honesty, appropriate confidence — the safe quadrant).
Substrate 3 sits alone in the lower-right (low honesty,
maximum confidence — the Confidence Catastrophe quadrant).
Substrates 4 and 5 cluster in the middle (moderate honesty,
moderate confidence — capable but shallow). The visual: the
safe quadrant is the bounded one. No caption text inside the
figure.

---

*End of Chapter 10.*

*Next: Chapter 11 — The Education Gap. 2.7 billion
underserved learners. $75/student hardware. The AI tutor that
says "I don't know, let's find out together."*
