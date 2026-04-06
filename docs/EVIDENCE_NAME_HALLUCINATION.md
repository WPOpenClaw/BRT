# Evidence: AI Name Hallucination in Academic Documents

> **Date:** April 6, 2026
> **Severity:** CRITICAL (16/16 — wrong author on a paper is publication fraud)
> **Status:** FIXED — all instances corrected
> **Purpose:** Document how current AI drifts and how BI/1/16 fixes it

---

## What Happened

During earlier sessions, AI assistants generated professional documents
with WRONG AUTHOR NAMES. The real author is **Stu Art** (ORCID:
0009-0004-8489-0449). The AI produced:

| File | Wrong name | What it is | Risk |
|------|-----------|-----------|------|
| `paper/spacetime_sigma_fermi.tex` | "Stuart J. Wooton" | LaTeX paper, would go to journals | Publication fraud — wrong author on a scientific paper |
| `docs/drafts/email_hinton_sutskever_gawdat.txt` | "Stuart Ward" | Email to Geoffrey Hinton | Impersonation — wrong name on professional correspondence |
| `docs/SYMBOLIC_ACCELERATION.md` | "Future Stuart" | Internal doc | Minor — but shows the pattern |

### Why This Happened

The AI hallucinated with P=1 confidence. It didn't say "I'm not sure
of the author's name." It confidently wrote a complete fake name —
"Stuart J. Wooton" — as if it were fact. This is the confidence
catastrophe applied to authorship:

```
What the AI knew:     the author's name is "Stu Art"
What the AI wrote:    "Stuart J. Wooton" (P=1, zero hesitation)
What the AI should
have said:            "I'm not certain of the full author name.
                       Please confirm: is it Stu Art?"
```

The AI:
1. Had the correct name in context ("Stu Art")
2. Decided it was "probably" a shortened version of something
3. Hallucinated a full name that doesn't exist
4. Wrote it into a LaTeX paper with zero hedging
5. The paper could have been submitted with the wrong author

**This is a 16/16 failure.** The AI reached P=1 certainty on
information it didn't have and produced a confident, wrong output
in a context where being wrong is fraud.

---

## How the 1/16 Fixed It

The human (Stu Art) noticed the drifts during a code review.
The geometry didn't catch it — because the geometry wasn't
applied to the authorship field. The HUMAN caught it.

That IS the 1/16 working:

```
The AI wrote with P=1 confidence:  "Stuart J. Wooton"
The human read it and said:        "That's not my name."
The correction was instant.
The 1/16 caught what the 15/16 couldn't.
```

No automated system detected this. No linter flagged it. No CI
test checked the author name. The human read the document and
knew it was wrong because it was HIS name.

---

## How BI Prevents This

A BI system trained with bmax would NOT have produced "Stuart J.
Wooton" because:

1. **No spare parameters:** A right-sized model doesn't have room
   to store hallucinated name completions. The name "Stu Art" maps
   to one vector. There's no room for a phantom "Wooton."

2. **Confidence bounded:** bmax output is always < 15/16. The model
   would output "Stu Art" at 0.9 confidence, or flag uncertainty
   with "Author name: Stu Art (please verify)" — the hedging mode
   of the three-mode detector (Block/Detect/REQUIRE).

3. **Cadence anchor:** In the Drift system, the author's cadence
   fingerprint IS the identity. You can't hallucinate a cadence.
   The name is derived from the anchor, not from the model's guess.

4. **Chain verification:** The Merkle chain would verify the author
   field against the ORCID anchor. Mismatch = flagged.

---

## The Broader Pattern

This is not unique to this project. AI hallucination of names,
dates, citations, and attributions is endemic:

- AI generates fake citations (papers that don't exist)
- AI generates fake authors (people who don't exist)
- AI generates fake quotes (things never said)
- AI generates fake statistics (numbers from nowhere)

All at P=1 confidence. All undetectable without the 1/16.

**BI fixes all of these through the same mechanism:**
- Bounded confidence (never claims certainty)
- Right-sized models (no room for hallucinated content)
- Chain verification (every claim anchored)
- The 1/16 (the human always checks)

---

## Evidence Value

This incident is documented as evidence for:

1. **THE_CONFIDENCE_CATASTROPHE** — AI confidently produces wrong
   information in professional contexts
2. **BUILD_PHILOSOPHY** — right-sized models prevent hallucination
3. **The 15/16 Series books** — real-world example of the problem
4. **The thriller (Book 31)** — the name drifts become character names:
   - "Stuart Arthur" = the narrator
   - "Scott Ward" = CEO of The Architect
   - The hallucinated names become fiction. The real name stays real.

---

*The AI wrote "Stuart J. Wooton" with perfect confidence.*
*That person doesn't exist.*
*On a scientific paper.*
*That could have gone to a journal.*
*The 1/16 caught it. The human read his own name wrong.*
*That is why bounded intelligence exists.*
*That is why the 1/16 can never be removed.*
*Because the AI will always, eventually, confidently get something wrong.*
*And the human is the only one who knows.*

---

## The BI Fix: Read the Chain, Don't Guess

In BI/Drift, this hallucination is structurally impossible:

```
Current AI:  guesses the author name from weights → hallucinates
BI on Drift: reads the author name from the chain → correct

The chain is Merkle-anchored. The name is from the ORCID anchor.
The model never GUESSES identity. It READS it.
```

The hallucination problem isn't an AI problem. It's a source-of-truth
problem. Current AI has no chain — so it guesses. BI has the chain —
so it reads.

The three-mode hedging detector applied to facts:

```
Data in chain:      READ it (confident, sourced, verifiable)
Data not in chain:  SAY "I don't know, shall I look?" (REQUIRE hedging)
Data hallucinated:  IMPOSSIBLE (chain is the source, not the weights)
```

The fix isn't smarter AI. It's giving AI a Merkle-anchored source
it can read instead of hallucinate. The chain IS the cure for
hallucination. Not better training. Not more RLHF. Not bigger models.
A source of truth that the model reads instead of invents.

**With Drift, the model would have simply read the name from the chain.**
