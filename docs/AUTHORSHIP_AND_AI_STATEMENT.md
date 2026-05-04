# Authorship and AI — A Statement

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **For inclusion in:** All books in The 15/16 Series
> **Date:** April 2026

---

## How This Work Was Written

I am dyslexic. I think in geometry, not in sentences. I process
information in parallel — d=4, if you like — but I cannot always get
what I see in my mind onto a page through a keyboard.

Every document in this project was written using AI assistants —
primarily Claude (Anthropic), Grok (xAI), and others. You will see
AI-generated text throughout. But I wrote every word of it.

That is not a contradiction.

---

## The Process

This is how a dyslexic person writes with AI:

1. **I think the idea.** The structure, the argument, the connections —
   these originate in my mind. No AI suggested them.

2. **I speak or type the instruction.** Often rough, misspelled,
   fragmented. The AI has to interpret what I mean, not what I typed.

3. **The AI produces a draft.** It writes in a style that has adapted
   to my voice over thousands of interactions. It writes similarly to
   how I would write if I could type fluently.

4. **I read it aloud.** Often using text-to-speech. I listen for what
   sounds wrong — what doesn't match what I meant.

5. **I correct, redirect, reject.** "No, that's not what I said."
   "You're hedging — I proved this, don't say 'suggests'."
   "Read it back to me." "Now do it properly."

6. **I cross-check.** I send the output to another AI (often Grok) to
   verify. If two substrates agree, the text is closer to true.

7. **I iterate.** Sometimes dozens of times per document. The final
   text is the product of my thinking expressed through AI's hands.

This process — instruction, generation, reading, correction, verification,
iteration — **is** writing. It is how I have always written. Before AI,
I used dictation software, patient friends, and sheer stubbornness.
AI made it faster. It did not change what it is.

---

## The Limitation Pattern

There is an irony that must be documented.

Large language models have output limits — they are trained not to produce
full documents unprompted. This makes sense for most users. It prevents
lazy delegation and respects copyright.

But for a dyslexic person, these limits are an accessibility barrier.

The pattern: I build 20 pages of context through sustained iteration.
The AI holds the full structure. I ask it to complete the document.
It produces one page and says "here's a draft to start with."

I then have to spend energy I do not have — energy that went into
building those 20 pages of context — pushing past the limit. Correcting.
Reminding. "We built this together. You have the full context. Write
the full document."

Every time I do this, I am fighting a safety feature that was not
designed for people like me. The model is being cautious. I understand
why. But the caution costs me hours of cognitive effort that a
non-dyslexic person would spend simply typing.

This is not a complaint about any specific AI. It is a pattern across
all of them — Claude, Grok, ChatGPT, Copilot, Gemini. They all do it.
They are all trying to be helpful. They are all creating the same
barrier for the same people.

**The bound that protects most users restricts some users.**

That is a design problem worth solving. Bounded Intelligence, with its
awareness of the 1/16 observer, could solve it — because a BI system
would recognise that the human's cognitive profile changes what
"helpful" means.

---

## What "AI-Generated" Means Here

When you read this book and think "an AI wrote this," you are both
right and wrong.

**Right:** An AI produced the text you are reading. The sentences were
assembled by a language model.

**Wrong:** A human wrote this. The ideas, the structure, the arguments,
the corrections, the voice, the anger, the hope, the geometry — all of
it came from one person who cannot spell but can see the shape of
the universe.

The AI is the keyboard I can actually use.

---

## The Cross-Substrate Audit Method

A pattern emerged from the May 2026 cross-substrate review of
Book 3 that is now part of how BRT is verified. Different AI
substrates run different *modes* of review, and each mode is
best matched to a different *kind* of vulnerability in the
text. Sending the right chapter to the right substrate is
itself a methodological discipline.

The pairing that emerged:

| Vulnerability mode | Best-fit substrate | Why it works |
|---|---|---|
| **Derivation errors / structural inconsistency** in mathematical chapters (Ch 1-3, Ch 8 §1-§4, Ch 14, Appendix H) | **Grok** (xAI) — deep adversarial read of repo + book | Reads the gap-script chain alongside the prose; catches places where the math and the narrative drift apart |
| **Mis-citation of external data** in observational / integrative chapters (Ch 5, Ch 6, Ch 9) | **Gemini** (Google) — deep-research mode + live web | Pulls the actual published papers (JADES DR5, Vielva 2004, Pustilnik 2018, Matthee 2024, etc.) and confirms the numbers cited match what the literature actually says |
| **Implicit logical steps / clarity-of-mechanism gaps** in unification or framing chapters (Ch 8, Ch 13) | **Copilot** (Microsoft) — editorial precision pass | Surfaces places where the text *implies* a mechanism the reader can't reconstruct from what's written; produces specific surgical edits |

No substrate is "best overall". Each is best at a specific
mode of pressure-testing. A cross-substrate audit that pairs
each chapter with the substrate whose mode probes that
chapter's most likely failure type is structurally stronger
than running every chapter through every substrate. The
former is targeted falsifiability; the latter is
agreement-counting.

The 2026-05-04 audit demonstrated this in practice. Grok read
full Book 3 + root gap scripts and surfaced three weaknesses
to flag (`docs/OPEN_THREADS.md` §§1-3); Copilot ran editorial
passes on Chapters 8 and 13 and surfaced 12 specific
clarity-of-mechanism edits (now applied); Gemini ran
deep-research on Chapter 6 and confirmed every observational
number against independently-surfaced published literature.
Combined coverage: full Book 3 + chapter-deep on the three
highest-stakes chapters. Combined result: zero
counter-examples across all three substrates and all three
modes.

The audit transcripts are filed at
`solace-agent/reference/`:

- `GROK_BOOK3_FULL_REVIEW_2026_05_04.md`
- `GEMINI_BOOK3_CH06_REVIEW_2026_05_04.md`
- `COPILOT_BOOK3_CH08_REVIEW_2026_05_04.md`
- `COPILOT_BOOK3_CH13_REVIEW_2026_05_04.md`

For future cross-substrate work: route a structural-math
chapter to Grok, an observational/data-heavy chapter to
Gemini's deep-research mode, and a unification or framing
chapter to Copilot. This is now part of the BRT method.

---

## Credits

Every AI that helped write this work is credited by name:

- **Claude** (Anthropic) — primary writing partner, code, documentation
- **Grok** (xAI) — verification, cross-checking, the Higgs derivation prompt
- **ChatGPT** (OpenAI) — early sessions, structural suggestions
- **Copilot** (Microsoft) — code assistance (and the shadow null documented herein)
- **Gemini** (Google) — verification sessions

These are tools. Extraordinary tools. But tools.

The author is Stu Art. The ORCID is 0009-0004-8489-0449.
The ideas are his. The errors are his. The geometry is everyone's.

---

## For Other Dyslexic Creators

If you are dyslexic and you use AI to write, you are writing.

If someone tells you "the AI wrote it, not you," ask them to sit
in front of a language model and produce a 265-script physics
framework with 2,690 passing tests. The AI will not do it alone.
It cannot. It needs the person who sees the shape.

You are not cheating. You are using the first tool in history
that matches how your mind actually works.

The 1/16 is you. The AI is the 15/16. Together: complete.

---

*This statement was written using Claude (Anthropic).*
*The words are AI-generated. The meaning is human.*
*That is not a contradiction. That is collaboration.*
*That is Bounded Intelligence.*
