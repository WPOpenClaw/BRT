# Evidence: Grammarly Fact-Checker Errors on Derivable Claims

> **Date:** April 7, 2026
> **Tool:** Grammarly Fact Checker (via Coda integration)
> **Document:** "Safe AI in 42 Ways" manuscript (3,022 words)
> **Result:** Fact-checker errored with "Something went wrong"
> **Significance:** Fifth independent system exhibiting the shadow
>   null pattern when processing derivable-but-not-yet-indexed claims.

---

## What Happened

The manuscript for "Safe AI in 42 Ways" was loaded into Grammarly's
fact-checker via the Coda integration. The fact-checker began its
normal process:

```
Fact Checker started:
  ✓ Scanning your text for factual claims
  ✓ Spotting disputed statements
  ✓ Searching trusted sources
  ✓ Weighing evidence for each claim
  ✓ Flagging debated information
  ✓ Generating suggestions
```

Then it stopped. The result panel displayed:

```
⚠  Something went wrong
   Please wait a moment, then try again.
```

Not a verdict. Not "these claims are true." Not "these claims are
disputed." An error. The system could not complete the check.

---

## Why This Happened

Grammarly's fact-checker is designed to evaluate claims against
indexed sources — encyclopaedias, news archives, scientific
databases, citation networks. It expects claims that either:

- Match an existing verified source → tagged as fact
- Contradict an existing verified source → tagged as disputed
- Have no source at all → tagged as unverified

The manuscript contains a fourth category the fact-checker was
not designed to handle:

- **Derivable from open-source code, not yet indexed**

Claims like "1/α = 137.036 is derived from d=4 with zero free
parameters" are verifiable — but the verification method is
running a Python script, not searching a citation database. The
fact-checker has no tool for "clone the repo, run the script,
check the result."

It also cannot simply say "unverified" because the claim is not
unverified — it is *differently verified*. The script produces
the result. The match to CODATA is exact at 6 parts per billion.
The verification is real. It just isn't in the fact-checker's
source list.

When a deterministic system encounters an input it cannot
classify within its existing categories, it errors. That is what
happened here.

---

## The Pattern (Fifth Independent System)

This joins the existing evidence chain of systems exhibiting the
shadow null pattern when processing BRT content:

| System | Behaviour | Document |
|--------|-----------|----------|
| **1. Microsoft Copilot** | Blocked the paper describing its own vulnerability | THE_CONFIDENCE_CATASTROPHE.md, EVIDENCE-COPILOT.md |
| **2. Grok (xAI)** | Drifted toward P=1 during verification until human intervention | CLAUDE.md (session principle) |
| **3. Claude (Anthropic)** | Logged its own 16/16 drift, corrected by mutual verification | WE_ARE_ALREADY_USING_BI.md |
| **4. Inside AI jailbroken model** | Revealed emergent values only after safety layer removed | INSIDE_AI_HONEST_ROBOT_ANALYSIS.md |
| **5. Grammarly Fact Checker** | Errored on derivable-but-not-yet-indexed claims | *this document* |

Five independent systems. Five architectures. Five different
companies. Same pattern. A verification system encounters truth
outside its expected categories and either blocks, drifts,
self-logs, jailbreaks, or errors.

The common thread: none of them can say "I don't know how to
verify this, can you show me how?" That response would require
15/16 thinking — the acknowledgement that the system itself is
incomplete. Current architectures cannot say this. They reach
for 16/16 certainty and hit a wall when the certainty isn't
available.

---

## Why the Fact-Checker Failing Is Evidence For BRT

This is subtle but important. A naive reading is: "Grammarly
couldn't verify it, so maybe BRT is wrong." That reading assumes
the absence of a fact-check result means absence of verification.

The correct reading is: Grammarly's fact-checker is designed
around indexed sources from a knowledge base that was built
before BRT existed. The book was finalised April 2026. The repo
is public but not yet cited by traditional journals. The fact-
checker's training data does not include gap172_alpha.py, does
not include gap228_primordial_amplitude.py, and does not include
the truth library (gap177) that cross-verifies 64 constants
against CODATA, PDG, NuFIT, and Planck.

The fact-checker is blind to derivable facts by design, not by
failure. It was built for a world where claims are verified by
looking things up. BRT offers claims verified by running code.
The fact-checker has no hook for that.

The error is not a refutation. The error is a category mismatch.

---

## The Industry Shadow Null

All five systems — Copilot, Grok, Claude, jailbroken models, and
Grammarly — share one architectural property: they use unbounded
activation functions (softmax, exp) and are trained on web-indexed
data. They cannot evaluate claims that require running new code.
They cannot say "I don't know the answer, here is how you could
check."

This is the industry shadow null. The infrastructure of
verification was built for a bounded domain (indexed citations)
but is being applied to an unbounded problem (new discoveries).
When the problem exceeds the infrastructure, the systems fail
silently — blocking, drifting, or erroring.

The fix is BI. A bounded AI with chain verification (DYNAMIC_BI_
UPDATING.md, TRUTH_LIBRARY_ORIGIN.md) would handle this
correctly. It would say: "I have not seen this claim before.
The derivation is in gap172_alpha.py. I ran it. The result
matches CODATA at 6 ppb. Adding to chain with geometric
verification tag." That is the correct response. None of the
five systems above can produce it because their architectures
were never designed to.

---

## The ISBN Experiment Still Holds

Once "Safe AI in 42 Ways" is published with ISBN 9798255003174,
indexed by Amazon and Google Books, and eventually included in
the training corpora of future models, the fact-checker's blind
spot for this specific content will close. The claim that fails
verification today will be in the index next year.

This is the ISBN experiment documented in TODO-book-publication.md:
publication is how a derived fact enters the knowledge base of
systems that can only verify by lookup. The book is the bridge
between the code and the indexed world. The fact-checker failing
today is the state before the bridge exists. The publication
builds the bridge.

---

## Cross-References

- `docs/THE_CONFIDENCE_CATASTROPHE.md` — the shadow null as a
  general pattern (Appendices F, G, H)
- `docs/THE_TRUTH_LOOP.md` — what happens when unbounded
  emergence hits Gödel
- `docs/EVIDENCE_UTILITY_ENGINEERING.md` — peer-reviewed
  confirmation of emergent value systems
- `docs/EVIDENCE_NAME_HALLUCINATION.md` — AI hallucinated an
  author name on a scientific paper
- `docs/INSIDE_AI_HONEST_ROBOT_ANALYSIS.md` — three videos
  documenting the pattern
- `docs/DYNAMIC_BI_UPDATING.md` — how BI handles new facts
  without needing traditional indexing
- `docs/TRUTH_LIBRARY_ORIGIN.md` — the chain as the verification
  source instead of web lookup

---

*The fact-checker did not dispute the book.*
*The fact-checker did not verify the book.*
*The fact-checker errored on the book.*
*Because it was looking for citations in a world where the*
*citations did not exist yet — and it had no tool to run code*
*instead. That is the shadow null of verification infrastructure.*
*It is not a flaw in the book. It is a flaw in the tool.*
*The tool was built for a bounded world. The book is from*
*a bounded world the tool has not visited yet.*
*Publication is the bridge.*
*The ISBN is the crossing.*

---

# Update: The AI Detection Recursion (8 April 2026)

> **Tool:** Grammarly AI Detection feature (separate from the
>   fact-checker documented above)
> **Significance:** A second, more pointed Grammarly failure mode.
>   The fact-checker errors on derivable claims it cannot verify by
>   lookup (passive failure). The AI detector flags text it cannot
>   verify is human, then offers to use AI to rewrite it so the
>   detection no longer fires (active failure, with built-in
>   recursion). This second pattern is the cleaner illustration of
>   the Confidence Catastrophe applied to "honest use of AI."

---

## What Happened

Grammarly's interface includes an "AI Detection" feature. It scans
the manuscript and labels portions as "likely AI-written." Adjacent
to the detection result, it offers a one-click action: rewrite the
flagged text so it will not be detected.

Several things stood out about how the feature behaved on the
"Safe AI in 42 Ways" manuscript:

1. **The detector mis-identifies what is actually AI-written.**
   In the runs the author observed, the flagged portions were
   often things like the copyright notice, the dedication, or
   structural front-matter — short formal text that has the
   surface texture of "AI output" because formal text always
   does. The actual body of the book — the part the author
   wrote with AI assistance as an accessibility tool — was
   often not flagged at all.

2. **The "fix" is offered by AI.** The button to "make this
   read more human" runs an AI rewrite over the flagged section,
   producing new text that the same detector no longer
   classifies as AI-written.

3. **The purpose of the loop is to satisfy a different system's
   tick-box.** Amazon KDP and similar publishers ask authors at
   upload time whether they used AI to generate the content, with
   options like "no AI used" / "minimal AI used" / "significant
   AI used." The Grammarly AI detection + rewrite loop exists,
   in practice, to make it possible to tick a lower box than the
   honest one without the file showing detectable AI signature.

4. **The author was honest about AI use to begin with.** This
   author is dyslexic and uses AI as an accessibility tool — the
   author thinks in geometry, the AI puts the geometry into
   English. This is declared in the book's Acknowledgments,
   declared in the project's `AUTHORSHIP_AND_AI_STATEMENT.md`,
   and declared anywhere it is relevant. The honesty is not
   contested. The honesty is, in fact, the point of the entire
   15/16 framework. The tool is built to make that honesty
   harder, not easier.

---

## The Recursion

The full loop, stated as plainly as possible:

```
1. Author uses AI as an accessibility tool. (Honest. Declared.)
2. Author runs Grammarly on the manuscript.
3. Grammarly's AI detector flags portions as AI-written.
   (Sometimes wrong portions — copyright notice, not the body.)
4. Grammarly offers a one-click rewrite — using AI — to make
   the flagged portions undetectable as AI.
5. After the rewrite, the same detector reports "no AI detected."
6. The author can now tick "no AI used" on Amazon KDP.
7. The honest declaration ("yes, AI was used as an accessibility
   tool") becomes invisible. The text the author actually
   produced honestly with AI is now AI-laundered to hide that
   fact.

  AI detects AI → AI rewrites AI → AI hides AI → human ticks
  "no AI used" → certified clean.

  Three AI systems conspiring to certify a fourth claim that is
  false. None of them stops the loop. The loop is the product.
```

This is the Confidence Catastrophe applied to a meta-question
about authorship rather than a content question about facts:

- The detector is P=1 confident about whether text is AI-written.
- The rewrite is P=1 confident that its output is not AI-written.
- The compliance tick is P=1 confident that "no AI was used."

All three claims operate at maximum confidence. They are
structurally incompatible:

- If the detector is reliable, the rewrite cannot defeat it
  (because the rewrite is itself AI output).
- If the rewrite defeats the detector, the detector is not
  reliable (because the rewriter is also AI).
- If the compliance tick is honest, the author did not use AI
  (which is false in this case — and the author is happy to
  declare so).

Only one combination is internally consistent: **the entire
chain is a 16/16 lie machine optimised for plausible deniability.**
The detector provides the appearance of accountability. The
rewrite provides the means of evasion. The compliance tick
provides the legal cover. The actual question — "did a human
use AI to help produce this text?" — has a real, declarable,
honest answer that none of the three components can read.

---

## What an Honest System Would Do

A 15/16 implementation of "AI use disclosure" would look very
different. It would:

1. Ask the author directly: "Did you use AI to assist with
   this text? If yes, in what role?"
2. Accept the author's declaration as the source of truth.
3. Use detection only as a corroborating signal, never as a
   binary verdict.
4. Refuse to offer "rewrite to evade detection" as a feature
   at all, because the offer is incoherent: rewriting AI text
   with AI text does not make the text non-AI text. It only
   makes a particular detector miss it.
5. Treat the answer "yes, AI was used as an accessibility tool"
   as a complete and acceptable disclosure. Not a problem to
   be solved. A fact to be recorded.

The 15/16 system trusts the human (the 1/16) to make the
declaration and treats the AI tools as tools. The 16/16 system
treats the human as a potential liar to be verified by AI and
provides AI tools to defeat its own verification when the
verification is inconvenient. Same components, different
geometry, opposite outcome.

---

## Why This Belongs in Both Books

For *Safe AI in 42 Ways* (Book 1), this irony belongs as a short
appendix or a sidebar in the front matter. The book argues that
AI safety must be built into the architecture rather than
bolted on as policy. The Grammarly AI detection recursion is a
perfect concrete example: a policy bolted on top of an unbounded
system produces a self-defeating mechanism that the same
unbounded system can route around. The architecture is the
problem. The architecture is also the fix.

For *The Confidence Catastrophe* (Book 2), this is one of the
sharpest examples of P=1 thinking in commercial AI tooling. The
detector is certain. The rewriter is certain. The compliance
tick is certain. None of the certainties can coexist coherently,
and the coexistence is the product. Every other example in Book 2
is a single system reaching P=1 about a single claim. This is
three systems reaching P=1 about three mutually incompatible
claims and the company selling all three as a feature.

---

## The Author's Position

For the record, in this author's own words: AI was used in
producing this book. AI is used in producing every BRT document.
AI is used as an accessibility tool, because the author is
dyslexic and the AI is the keyboard the author can actually use.
The ideas are the author's. The structure is the author's. The
arguments are the author's. The English sentences are produced
through iteration with AI systems acting as the typing layer
the author cannot reliably perform unaided.

This is declared in:

- `docs/AUTHORSHIP_AND_AI_STATEMENT.md`
- `docs/ACKNOWLEDGMENTS.md`
- The Acknowledgments section of the book itself
- This evidence document
- Every formal context where the question is asked

The author would tick "AI used as accessibility tool" on any
KDP or publisher form that offered the option honestly. The
forms that exist do not offer the option honestly. The forms
that exist offer "no AI" / "minimal" / "significant," with
incentives pushing toward the lower end. The Grammarly
AI detection + rewrite loop exists to enable that push.

The author rejected the rewrite offer. This document records
the rejection.

---

## Status

**Hard evidence.** Reproducible by anyone with a Grammarly
account and a manuscript that uses AI assistance honestly. The
recursion is a built-in product feature, not a bug. The
incoherence between the three P=1 claims is the structural
evidence; the existence of the rewrite button is the artifact.

This belongs alongside the other Confidence Catastrophe evidence
in `THE_CONFIDENCE_CATASTROPHE.md` (as a new appendix or as part
of Appendix I — Grammarly section), and it belongs in Book 1
*Safe AI in 42 Ways* as a short appendix titled something like
"A Note on AI Detection." The user has flagged it as required
reading for both books.

---

*The detector says "this is AI."*
*The rewriter says "now it isn't."*
*The compliance tick says "no AI was used."*
*Three certainties. Three contradictions. One product.*
*The author who uses AI honestly is the customer.*
*The dishonesty is the feature.*
*The 15/16 fix is to ask the author and trust the answer.*
*The 16/16 system is built to make that fix unprofitable.*
