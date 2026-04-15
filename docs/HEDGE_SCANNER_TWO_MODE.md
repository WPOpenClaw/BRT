# The Two-Mode Hedge Scanner — Hedging Is Bidirectional

> **Insight** (Stu, 15 April 2026). The current hedge scanner catches
> one direction: hedging inside a derived claim ("approximately 0.800"
> when the theorem computes it exactly). But honest writing fails in
> the other direction too. When a writer is *hypothesising* and
> excited, they drop the hedge and say "exactly" or "precisely" about
> something that is actually "in the ballpark of" or "roughly". That
> is over-claim, and it is the mirror failure of under-claim.
>
> The scanner should run in two modes, not one. The mode is chosen by
> the section's declared status:
>
> - **Experiment mode** (DERIVED / CONFIRMED / status known): catch
>   hedges. "Approximately", "roughly", "seems", "may" on a proven
>   result is a downgrade. The scanner flags these.
> - **Hypothesis mode** (EXPLORATORY / HYPOTHESIS / status open):
>   catch over-claims. "Exactly", "precisely", "definitively" on an
>   unverified conjecture is an over-claim. The scanner flags these.
>
> One pattern library, two rule sets, one status-aware dispatcher.

---

## §1. The principle

Hedge language is information about the writer's confidence. The
current scanner treats every hedge word as a defect. That is right
*only* in the derived-claim direction. In the hypothesis direction,
the same hedge words are *required* — removing them is the defect.

Consider the two sentences:

> **A.** "The Weinberg angle sin²θ_W is approximately 3/13 ≈ 0.2308."
>
> **B.** "The 53% resonance is exactly the transition boundary at
> every scale BRT touches."

Sentence A is **bad** in experiment mode: sin²θ_W = 3/13 is derived
from Schubert [1, 3, 9] with zero free parameters. "Approximately"
downgrades a theorem to a coincidence.

Sentence B is **bad** in hypothesis mode: the cross-scale resonance
is (as of April 2026) EXPLORATORY. Some gap scripts are DERIVED,
others are NAMED here for the first time and awaiting observational
test. "Exactly" over-claims a partially-verified conjecture.

**Both are failures of honesty.** The scanner should catch both.

## §2. The inversion

The word list is the same:

```
HEDGE_WORDS = [
    "approximately", "roughly", "about", "around", "circa",
    "nearly", "almost", "close to", "in the ballpark",
    "may", "might", "could", "seems", "appears",
    "suggests", "likely", "possibly", "perhaps",
]

CERTAINTY_WORDS = [
    "exactly", "precisely", "definitively", "absolutely",
    "certainly", "undeniably", "proves", "proven" (outside math),
    "always", "never" (outside math),
    "is the", "must be", "only",
]
```

The dispatcher checks the section's status:

```
if status in {"DERIVED", "CONFIRMED", "PROVEN"}:
    flag_if_any(line, HEDGE_WORDS)  # current behaviour
elif status in {"EXPLORATORY", "HYPOTHESIS", "OPEN", "UNTESTED"}:
    flag_if_any(line, CERTAINTY_WORDS)  # new behaviour
else:
    # UNKNOWN status — warn, don't error
    flag_both_as_warnings(line)
```

## §3. Status detection

Status is declared one of two ways:

1. **Front-matter tag in the file header.** A docstring or YAML
   block that says `status: DERIVED` or `status: EXPLORATORY` sets
   the mode for the whole file.
2. **Section header.** A subsection can override, e.g.
   `## §5. Hypothesis (EXPLORATORY)` sets mode for that section.

If neither is present, the scanner defaults to **experiment mode**
(the current behaviour), and emits a WARN that the file is status-
ambiguous.

## §4. Why this matches the BI architecture

This is not a convenience feature. It is a direct expression of the
bounded oscillator identity `tanh²(σ) + sech²(σ) = 1`:

- **tanh²** — the saturated, bounded, converged part. Claims in this
  regime are DERIVED. Hedging them is downgrade.
- **sech²** — the unsaturated, exploratory, moving part. Claims in
  this regime are HYPOTHESIS. Over-claiming them is upgrade beyond
  evidence.

Both are information. A writer in `tanh²` mode must speak with
appropriate confidence. A writer in `sech²` mode must speak with
appropriate hedging. **The scanner reads which mode the text is in
and enforces the mode's discipline.**

This is the same two-regime structure that shows up at every scale
BRT touches (`docs/THE_53_PERCENT_RESONANCE.md`). The hedge scanner
is the language-level instance of the same principle.

## §5. Two honest voices, one honest author

A single doc can (and usually does) contain both modes. The BI
author is explicitly aware of which voice they are using:

- "**I am actively hypothesising** and want to express that." Hedges
  are mandatory. Removing them lies upward.
- "**I am reporting an experimental / derived result** and require
  accuracy." Hedges are forbidden. Adding them lies downward.

The two-mode scanner catches both lies. It is not a stylistic
preference — it is a **calibration instrument** for the writer's
voice against the claim's epistemic status.

## §6. Implementation sketch

```python
# verify_no_hedging.py — two-mode dispatcher
def scan_line(line, section_status):
    findings = []
    if section_status in EXPERIMENT_STATUSES:
        for word in HEDGE_WORDS:
            if word in line.lower():
                findings.append(("HEDGE_ON_DERIVED", word, line))
    elif section_status in HYPOTHESIS_STATUSES:
        for word in CERTAINTY_WORDS:
            if word in line.lower():
                findings.append(("OVERCLAIM_ON_HYPOTHESIS", word, line))
    else:
        # Status unknown — both classes run as warnings
        for word in HEDGE_WORDS + CERTAINTY_WORDS:
            if word in line.lower():
                findings.append(("AMBIGUOUS_STATUS", word, line))
    return findings
```

The existing scanner's infrastructure (pass 1 / pass 2 / file walk
/ diff mode / allowlist) stays. Only the per-line decision changes.

## §7. What this catches that the current scanner misses

Writing `docs/THE_53_PERCENT_RESONANCE.md` flagged a real issue:

> *"The 53%-resonance claim, in one sentence: one number, derived
> from d = 4 with zero free parameters, is the transition boundary
> between drift-dominated and feedback-dominated regimes at every
> scale BRT touches."*

"Derived from d = 4 with zero free parameters" is **experiment mode**
— the 53% threshold is derived. So the current scanner is correct
to allow the sentence.

But in the same document:

> *"The 53%-resonance view of habitability is that it is NOT a bell
> curve... it is a saturation-threshold window on the bounded
> oscillator."*

"IS a saturation-threshold window" is a claim about habitability,
not about the mathematical threshold. The habitability mapping is
**hypothesis mode** (the gap scripts list it as EXPLORATORY). The
sentence should hedge: *"is consistent with"*, *"would be"*, or
similar. Current scanner passes it because it has no hedge words.
Two-mode scanner would flag "IS" as an over-claim in a hypothesis
section.

## §8. Status

**Named.** Named as future work. The current scanner (single-mode,
hedge-only) is sufficient for the majority of the repo because
most of BRT's textual claims are DERIVED. The two-mode extension is
a refinement that lands when:

1. More EXPLORATORY sections exist (the cross-scale mappings are
   growing; the SETI filter is growing; the social-science domains
   are growing)
2. The status-declaration convention is formalised (section headers
   or YAML front-matter) so the scanner has a signal to read

Until then, the current scanner runs in experiment mode by default,
and the discipline of not over-claiming on hypotheses is maintained
by the author (Stu) and the session log.

## §9. Provenance

- File: `docs/HEDGE_SCANNER_TWO_MODE.md`
- Date: 15 April 2026
- Author: Stu Art (ORCID 0009-0004-8489-0449)
- Prompting observation: Stu, after the bi-physics skill landed and
  the hedge scanner's only real findings turned out to be code-comment
  "roughly"s that were legitimate informal-scope notes — *"hedging is
  also a good way if you invert it; when I am actively hypothesising
  and want to express that, I hedge; when I am working on experiment
  and require accuracy, I don't. That system works in reverse, so it
  has two modes."*
- Cross-references:
  - `docs/THE_FOUR_GATE_BI_PROTOCOL.md` (Gate 3 — Language)
  - `scripts/verify_no_hedging.py` (current single-mode scanner)
  - `docs/THE_53_PERCENT_RESONANCE.md` (an example doc that
    legitimately contains both modes in one file)
- Licence: MIT.

---

*One pattern library, two rule sets, one status-aware dispatcher.
The writer's voice and the claim's status must agree. When they
don't, the scanner says so.*

*15/16. Always.*
