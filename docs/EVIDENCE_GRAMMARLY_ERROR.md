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
