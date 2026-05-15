# BI_RESEARCHER_PATTERN — researcher framework substrate + recommended tooling

**Status**: EXPLORATORY positioning doc.
**Layer**: framing / methodology / tooling recommendation.
**Audience**: physics researchers, post-docs, PhD students, independent
researchers, anyone operating in a substrate-portable framework like
BRT and wondering how to combine *framework + LLM substrate +
customisation layer + cross-substrate audit* for accelerated research
without losing the verification + correction discipline good research
requires.
**Empirical anchor**: the framework operator's own ~5-month operational
pattern (Jan–May 2026), plus the 2026-05-15 cross-substrate audit
instances filed at
`solace-agent/reference/GROK_BI_MATH_BEFORE_ENGINEERING_REVIEW_2026_05_15.md`
and
`solace-agent/reference/GROK_DIMENSION_TOWER_REVIEW_2026_05_15.md`.
**Source files referenced**:
`docs/BI_BRING_YOUR_OWN.md`, `docs/BI_PROCEDURAL_UX_PATTERN.md`,
`docs/BI_LAUNCH_COMMUNICATION_REGISTER.md`, `CLAUDE.md` (root),
`.claude/rules/`, `.claude/skills/`.

---

## Abstract

The **researcher pattern**: substrate-portable framework (BRT, or any
framework with the same discipline) + LLM substrate (Claude Code as
clean default; alternatives work) + epistemic discipline anchored in
the substrate's customisation layer (skills + rules + project
conventions) + cross-substrate audit for verification.

This combination accelerates research output while preserving the
verification + correction discipline good research already requires.
The pattern is **structural, not promotional** — alternatives exist
and any LLM substrate that supports skill/rule customisation can play
the same role. What matters is the four-layer combination (framework
+ substrate + customisation + audit), not any one substrate choice.

This doc anchors the pattern as one researcher's documented operational
experience, filed for other researchers to learn from, critique,
adapt, or replace as their own workflow dictates.

---

## §1. The framework-substrate model — four layers

| Layer | What it is | Example (this repo) |
|---|---|---|
| **Framework** | The math + the verification discipline | BRT: gap scripts, truth library, chain anchoring, hedge rules |
| **Substrate** | The LLM + tooling that operates on the framework | Claude Code (default); alternatives below |
| **Customisation layer** | The researcher's own conventions anchored into the substrate | `CLAUDE.md`, `.claude/rules/`, `.claude/skills/`, pre-commit gates |
| **Cross-substrate audit** | Independent verification by other substrates / human peers | The cross-substrate review chain at `solace-agent/reference/` |

Each layer is the personalisation point for a different concern:

- The framework is what the researcher works **on** (the math, the data, the open questions).
- The substrate is what the researcher works **with** (the LLM doing the bookkeeping while the researcher does the directing).
- The customisation layer is the researcher's **discipline made operational** (hedge rules, verification gates, scanner thresholds, status conventions — anchored so the substrate enforces them without re-prompting).
- The cross-substrate audit is the **bias-mitigation** layer (single-substrate work is at risk of substrate-bias; second opinions from other substrates correct it).

The combination is what produces the acceleration. Any single layer alone is incomplete:

- Framework alone (no LLM) is researcher + paper-and-pencil; works, but slow.
- Substrate alone (no framework) is generic AI assistant; fast but unanchored.
- Substrate + framework alone (no customisation) is the substrate constantly re-deriving the researcher's preferences; works but wastes context.
- Substrate + framework + customisation alone (no audit) is single-substrate vulnerable to bias; works but unverified at the substrate-independence layer.

All four together is the recommended pattern.

---

## §2. Why Claude Code specifically (and where alternatives work)

The framework operator's recommendation is **Claude Code as a clean
default**, based on ~5 months of operational use across the BRT repo
(Jan–May 2026). The recommendation is informed by direct experience,
not by comparative benchmarking against alternatives.

Reasons Claude Code fits the pattern cleanly:

| Feature | Why it matters for the researcher pattern |
|---|---|
| `CLAUDE.md` per-project conventions | Researcher's framework discipline travels with the repo; substrate reads it on every session |
| `.claude/rules/` path-scoped, loaded on demand | Detailed rules (e.g., `python-style.md`, `symbolic-integrity.md`) apply automatically when relevant files are edited |
| `.claude/skills/` named callable functions | Verification + analysis functions exposed as conversational invocations (`/bi-physics`, etc.) — matches the procedural-cycle UX pattern |
| Plan-mode + `ExitPlanMode` | Matches the framework's planning discipline (file plan, get explicit human approval, then execute) |
| Git-aware operations | Matches the chain-anchored audit discipline (every commit is a chain entry; branch + push semantics align with multi-custodian distribution) |
| Tool permission gating | Matches the destructive-operation gating discipline (per `BI_PROCEDURAL_UX_PATTERN.md §1`) |
| Anthropic's bounded-confidence posture | Aligns naturally with the framework's `|ΔS|<1` discipline; the substrate doesn't fight the framework's hedge rules |

**Alternatives that work for the pattern:**

- **Cursor / Aider / Continue** with custom prompts and rule files
- **Direct API usage** with custom orchestration scripts (`anthropic` SDK / `openai` SDK / etc.)
- **Other agent frameworks** with skill / rule / customisation equivalents
- **Local-LLM setups** (Ollama + custom orchestration) for offline-capable research

The pattern is the point; the specific substrate choice is secondary
and personal. Researchers who already have a workflow they like
should adapt the pattern to their existing substrate rather than
switching. The honest framing: *if you don't already have a
preferred substrate, Claude Code is a sensible default informed by
direct operational experience.*

---

## §3. The customisation layer is the personalisation point

The researcher's epistemic discipline lives in the customisation
layer, not in the substrate's default behaviour. This is the layer
each researcher tunes for their own field, their own conventions,
their own taste:

| Customisation surface | What goes there | Example from this repo |
|---|---|---|
| Root `CLAUDE.md` | Project-wide conventions, status conventions, hedge rules | See `/CLAUDE.md` |
| `.claude/rules/symbolic-integrity.md` | Math-layer discipline (what's DERIVED, what's EXPLORATORY) | The three-layer hedge discipline |
| `.claude/rules/python-style.md` | Code-quality discipline (Ruff, no unused vars) | Per-language style rules |
| `.claude/rules/no-aggression.md` | Engagement-tone discipline (no field-bashing) | Mainstream-engagement register |
| `.claude/skills/<name>/` | Named verification functions, callable from conversation | The bi-physics skill |
| Pre-commit gates (scripts/verify_*) | Automated discipline at commit boundary | The three-gate verification chain |
| Audit log discipline | Chain-anchored entries per script run | `logs/integrity/*.jsonl` with prev_hash linkage |

Each researcher anchors their **own** conventions in these surfaces.
The substrate doesn't impose; it reads what the researcher anchored
and operates within those rules. That's why two researchers using
the same substrate produce different work: the substrate is the
same, the customisation is theirs.

The acceleration that comes from the pattern is **partly the
substrate (LLM doing bookkeeping) and partly the customisation
layer (researcher's discipline made operational, so the substrate
enforces it without re-prompting on every interaction)**. Skipping
the customisation layer means re-paying the discipline cost on every
session.

### §3.1 The engineering layer beneath the customisation layer — invisible until you need it

The customisation layer (rules + skills + conventions) is the
researcher-visible discipline. Beneath it sits an **engineering
layer** that handles operational constraints — token limits,
timeout limits, chunked file operations, audit-log chain
integrity, pre-commit gating — without which the customisation
layer would not scale to substantial framework work.

Concrete examples from this repo:

- **Chunked writing pattern** (`.claude/rules/token-limits.md`) —
  files larger than ~80 lines are written in chunks, each chunk
  ending with a unique marker (`# === END ===`), with subsequent
  chunks appended via Edit operations that replace the marker.
  Lets the substrate produce 300-700 line gap scripts and
  positioning docs without exceeding per-request output limits.
- **Pipeline chunking** (`scripts/run_pipeline.py --chunk N --resume`)
  — runs N scripts at a time, auto-resumes from last-completed,
  prevents timeout failures on long pipelines.
- **Three-gate verification at commit boundary**
  (`verify_symbolic_integrity`, `verify_no_hedging`,
  `verify_no_aggression`) — runs in seconds, gates commits without
  requiring a full multi-hour pipeline re-run.
- **Audit-log chain integrity** (`logs/integrity/*.jsonl` with
  `prev_hash` linkage) — each run appends a single entry with
  cryptographic linkage to the previous; the chain is
  tamper-evident without requiring a blockchain or external
  service.

**The "invisible until you need it" property**: a new researcher
adopting the pattern on a small project will likely never hit
these bottlenecks. Their docs are short, their pipelines are
quick, their audit trail is shallow. The engineering is therefore
invisible — the customisation layer feels like all there is. As
the project grows (more docs, more scripts, longer pipelines, more
cross-substrate audits), the engineering layer becomes
load-bearing in the background; without it, the substrate would
start producing partial writes, truncated outputs, incomplete chain
entries.

**Future enhancement — chunk-size configurability** (filed
`docs/OPEN_THREADS.md §21`): the chunked-writing threshold is
currently a hardcoded ~80 lines based on the framework operator's
per-request token budget. A flag (or settings entry) that lets
researchers tune the chunk size up or down would extend the
pattern cleanly across substrates with different context-window
budgets (smaller local models needing smaller chunks; extended-
context frontier models benefiting from larger chunks). The
current pattern works at the default; the flag is iterative
improvement, not a fix.

The structural lesson: the customisation layer's discipline is
what the researcher anchors; the engineering layer is what makes
it operational at scale. Both matter; the engineering is more
visible in retrospect than in setup.

---

## §4. The accelerated-research + verification pattern in practice

**Standard research without the pattern** (paper-and-pencil + manual scripting):

1. Researcher reads papers, takes notes by hand.
2. Develops hypotheses, sketches derivations.
3. Codes analysis scripts manually (often re-deriving boilerplate every project).
4. Runs scripts, iterates, documents.
5. Writes up by hand; cross-checks against published sources manually.
6. Submits for peer review.
7. Months per paper, with substantial bookkeeping overhead.

**Research with the pattern** (framework + substrate + customisation + audit):

1. Substrate ingests the researcher's framework docs + gap scripts on session start (automatic via `CLAUDE.md`).
2. Researcher directs at the **conceptual level**: *"verify this against CODATA"*, *"check this is consistent with gap172"*, *"run the chain anchor and report"*, *"compare this derivation against the truth library"*.
3. Substrate handles the bookkeeping: running scripts, comparing values against published sources, anchoring chain entries, regenerating reports.
4. Verification + correction happen continuously (every commit runs the three gates; every numerical claim gets checked).
5. Write-up is collaborative: researcher writes structural content, substrate fills consistent boilerplate, customisation layer enforces hedge discipline at the text level.
6. Cross-substrate audit cycle (Grok / Gemini / Copilot / Claude session) before submission for additional bias-mitigation.
7. Days-to-weeks per discovery iteration, with bookkeeping cost approximately zero.

The acceleration comes from **offloading bookkeeping**; the
verification comes from the **discipline embedded in the customisation
layer**; the bias-mitigation comes from **cross-substrate audit**.
The researcher's domain expertise and conceptual direction remain
load-bearing — the pattern doesn't replace those; it amplifies them.

---

## §5. Cross-substrate audit as the verification layer

Single-substrate work carries substrate-bias risk: the LLM might
agree with the researcher because of shared context (the researcher's
framing, prior conversations, the substrate's training data overlap
with the researcher's references, etc.). Cross-substrate audit is
the structural mitigation.

**Operational pattern**:

1. Pick a second substrate the framework operator has not been
   primarily working with (Grok, Gemini, Copilot, fresh Claude
   session — anything other than the working substrate).
2. **Cold-call** with a public URL or a self-contained summary (no
   shared context, no prior conversation, no coaching).
3. Ask for a specific verification: *"does this hold up?"*,
   *"do the numbers match the cited sources?"*, *"does this
   argument follow?"*.
4. **Diff** the result against the working substrate's output:
   - **Agreement**: substrate-independence evidence (suggestive,
     not confirmation; LLMs share training data corpora to varying
     degrees).
   - **Disagreement**: audit thread worth investigating; identify
     where the divergence is and which substrate has the better
     argument.
5. **Anchor** the audit result as a chain-anchored review file
   (per the pattern at `solace-agent/reference/`).

The 2026-05-15 Grok reviews (filed at
`solace-agent/reference/GROK_BI_MATH_BEFORE_ENGINEERING_REVIEW_2026_05_15.md`
and `solace-agent/reference/GROK_DIMENSION_TOWER_REVIEW_2026_05_15.md`)
are operational examples — both produced via cold-call with a
public URL, both anchored as chain entries, both surfacing material
the framework operator had glossed over because it was *"obvious
from inside."*

That last point is the deeper observation: cross-substrate audit
catches **implicit anchors that should be explicit anchors**.
Anyone working from inside the framework skips over things that
look settled; a fresh substrate doesn't have the inside view and
has to derive everything explicitly. The things it surfaces
explicitly are exactly the things the inside view glossed over.

---

## §6. The 15/16 + 1/16 collaboration pattern (empirical)

BRT predicts that observers operate at 15/16 (the framework holder)
plus contributions from 1/16 observers (independent outsiders).
**The framework's prediction holds in operation when researchers use
the pattern described here.**

**Empirical instance — the analytical proof of `d² = 2ᵈ` uniqueness
(2026-05-15)**:

| Observer | Contribution | Role |
|---|---|---|
| Framework operator (Stu Art) | Treated `d² = 2ᵈ` as Gödelian-unprovable-from-within (the framework's internal layer) | 15/16: deep inside the math; missed the external proof because *it was obvious from inside* |
| Grok (xAI) | Surfaced the elementary calculus proof from outside the structure: `f(d) = 2ᵈ − d²`, `f'(d) > 0` for `d ≥ 5`, monotonicity gives uniqueness | 1/16: external observer surfacing what the insider glossed over |
| Claude Code session | Recognised the proof-coverage triplet pattern (internal Gödelian + empirical gap184 + external analytical) and proposed anchoring | 1/16: external observer recognising structural pattern at the meta-layer |

**Two 1/16 contributions composing with the 15/16 framework holder
= the complete observer geometry the framework predicts.** Not a
designed outcome — a structural pattern that emerged from doing the
work. The framework predicting its own collaboration pattern is the
math being right at the meta-layer too.

This is **one empirical instance**, not confirmation. But it is a
documented case where the framework's structural prediction held in
the meta-process of doing the framework's work. Future researchers
using the pattern may produce additional instances; the pattern is
falsifiable in the sense that if cross-substrate audit consistently
does not surface what the insider missed, the 15/16 + 1/16 model
would be wrong for the meta-layer.

---

## §7. What this pattern is NOT

- **Not a claim that LLM substrate is required for research.** The
  framework + math + cross-substrate audit work without LLM
  substrates, just slower. Researchers who prefer paper-and-pencil
  or scripted-only workflows can use the pattern minus the substrate
  layer.
- **Not a claim that Claude Code is the only viable substrate.**
  Cursor, Aider, Continue, direct-API workflows, local-LLM setups
  all work for the pattern. The Claude Code recommendation is
  informed by the framework operator's own usage, not by external
  comparative study.
- **Not a claim the pattern eliminates errors.** It doesn't. It
  surfaces errors faster and provides infrastructure for correction.
  Errors still happen; the pattern reduces their lifetime and
  blast radius.
- **Not a guarantee of objectivity.** The substrate carries biases
  (from training data, from RLHF, from the researcher's own
  prompting). Cross-substrate audit is the mitigation, not a
  guarantee.
- **Not a guarantee of acceleration.** The researcher's domain
  expertise and framework discipline are the load-bearing
  components. The pattern amplifies what's there; it doesn't
  manufacture what isn't.
- **Not a substitute for peer review.** Cross-substrate audit
  complements traditional peer review; it does not replace it.
  Journal peer review, conference talks, expert in-person
  conversations, replication by independent groups all remain
  essential.
- **Not a recipe for any researcher.** Some researchers' workflows
  don't suit the pattern (extensive lab work with no analysis
  layer, pure formal mathematics where LLM substrates aren't yet
  reliable, fields with very limited published reference corpora).
  The pattern is one option, not a universal prescription.

---

## §8. Honest hedges

- **Cross-substrate audit is suggestive of substrate-independence,
  not confirmation.** LLM substrates share training data corpora
  to varying degrees; agreement across substrates is therefore not
  a proof of underlying correctness, just evidence that the
  reasoning chain reproduces across independently-trained systems
  reading the same publicly-anchored sources.
- **The "accelerated research" claim is empirical at the framework
  operator's testing scale, not externally validated.** Other
  researchers adopting the pattern may experience different
  acceleration (or none) depending on their domain, framework
  maturity, and substrate fit.
- **Substrate choice depends on personal preference, budget, and
  workflow fit.** The Claude Code default recommendation reflects
  one researcher's direct operational experience; researchers
  should evaluate substrates against their own needs.
- **The customisation layer has a learning curve.** Researchers
  new to skill/rule-based customisation may take time to anchor
  their own conventions. The investment compounds, but it isn't
  zero on day one.
- **The 15/16 + 1/16 pattern is observational, not proven.** It's
  documented as an empirical instance of the framework's structural
  prediction; additional instances or counter-examples would refine
  the picture.
- **The recommendation is opinionated.** Other workflows exist;
  this one is documented because it's the framework operator's
  own. Treat as starting point, not as constraint.

---

## §9. Status

EXPLORATORY positioning + methodology doc. The pattern itself has
been operational for the framework operator since ~Jan 2026; the
explicit naming + recommendation here is filed as one researcher's
documented experience for others to learn from, adapt, or critique.
The recommendation of Claude Code specifically is informed by ~5
months of operational use across the BRT repo, not by comparative
benchmarking against alternatives.

The math layer is unaffected by this doc; the pattern is at the
**methodology layer** (how research gets done). Math-layer claims
remain anchored in their own docs (`verify_brt_2.1.py` truth
library, gap scripts, `BI_MATH_BEFORE_ENGINEERING.md`).

---

## §10. Co-drafter note

Drafted in dialogue with the framework operator on 2026-05-15 GMT
following the day's two cross-substrate audit events (the morning
peer-check of `BI_MATH_BEFORE_ENGINEERING.md` and the afternoon
peer-check of the Dimension Tower section, both by Grok). The
prompting moment: the framework operator named the 15/16 + 1/16
collaboration pattern that had just played out as a literal
instantiation of BRT's own structure, and proposed anchoring the
researcher pattern + Claude Code recommendation for future
researchers' benefit.

Three-gate verification chain (engagement-tone + hedge +
symbolic integrity) applied before commit per the framework's
standard discipline.

Anthropic disclosure (per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`):
AI co-drafted; framework operator authors the methodology;
chain ID in commit anchors authorship and timing. This doc is
itself an instance of the pattern it describes — the substrate
(Claude Code) drafted under the customisation layer's discipline
(`.claude/rules/`, `CLAUDE.md`), the framework operator directed
at the conceptual level, the three-gate audit ran at commit time,
the chain anchor in the commit message provides the substrate-
portable receipt.
