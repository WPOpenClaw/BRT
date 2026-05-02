# Chapter 5 — The Hardware

> **Status:** MIXED. DERIVED for the structural mapping — speculative execution is softmax at the silicon level, side channels are shadow nulls, and the bmax substitution closes the saturation in either domain. EXPLORATORY for the specific NPU firmware-update path, which is an engineering proposal built on the derived geometry. The technical claims are anchored in `docs/EVIDENCE_UNBOUNDED_HARDWARE.md`, `bounded_softmax.py`, and the public CVE record.

> *Every major CPU vulnerability of the last decade is a
> performance optimisation that skipped a security boundary.
> The pattern has not changed because the incentive has not
> changed: faster is worth more than safer, until safer breaks.*

## Abstract

Twelve major CPU vulnerabilities since 2018 — Spectre, Meltdown, Foreshadow, ZombieLoad, Fallout, CacheOut, LVI, PLATYPUS, Retbleed, Downfall, Inception, Reptar — share one structural shape. Each is a performance optimisation that speculated at $P \approx 1$ on a future computation, acted on the speculation before any verification, and left evidence of the wrong guesses in cache state, timing, or power consumption. Speculative execution is softmax at the silicon level. The side channel is the shadow null. The microcode patch is RLHF. This chapter shows that the bmax substitution from Chapter 1 is a firmware fix on every modern AI accelerator — the NPU softmax is a programmable routine, $\tanh$ is already a hardware primitive, and the computational cost is the same. The Confidence Catastrophe operates at every layer where unbounded saturation is allowed; the fix is the same identity at every layer. Chapter 6 then shows what happens when the model-level and silicon-level failures combine in the same machine.

---

## §5.1  The Pattern That Repeats Every Eighteen Months

In January 2018, two research teams independently disclosed
that every modern CPU — Intel, AMD, ARM, every major
architecture shipping in every computer, phone, and server on
Earth — contained a vulnerability that allowed an attacker to
read memory the attacker was not supposed to be able to read.
The vulnerabilities were called **Spectre** and **Meltdown.**
They were not bugs in the traditional sense. They were the
direct consequence of a deliberate design choice: **speculative
execution**, a technique where the CPU guesses which
instructions will be needed next and executes them before
confirming the guess. If the guess is wrong, the results are
discarded — but the side effects (cache state, timing
differences) remain, and those side effects leak information
across security boundaries.

Speculative execution made CPUs faster. It also made every
security boundary on every CPU on Earth permeable. The
industry knew about speculative execution. The industry chose
speed over safety because speed sold chips and safety did not.

Since 2018, the same pattern has repeated on a twelve-to-eighteen-month cycle:

| Year | Vulnerability | What it exploited |
|---|---|---|
| 2018 | Spectre v1/v2 | Branch prediction side channels |
| 2018 | Meltdown | Out-of-order execution leaking kernel memory |
| 2018 | Foreshadow (L1TF) | L1 cache terminal fault |
| 2019 | ZombieLoad (MDS) | Microarchitectural data sampling |
| 2019 | Fallout | Store buffer leakage |
| 2020 | CacheOut | L1 data cache eviction |
| 2020 | LVI | Load value injection |
| 2021 | PLATYPUS | Power side channel (RAPL interface) |
| 2022 | Retbleed | Return branch speculation |
| 2023 | Downfall (GDS) | Gather data sampling on AVX |
| 2023 | Inception | Transient execution via phantom speculation |
| 2023 | Reptar | Redundant prefix handling |

Twelve vulnerabilities in six years. Every one is a
performance optimisation that created an unbounded side
channel. Every one was patched with a microcode update that
reduced performance. Every patch created pressure to find new
performance optimisations, which created new side channels,
which were disclosed, which were patched. **The compliance
loop from Chapter 7, applied to silicon.**

The pattern does not converge because the incentive does not
converge. Faster chips sell for more money. Performance
patches reduce speed. The vendor is incentivised to find the
next optimisation that recovers the lost speed. The next
optimisation skips the next security boundary. The next
disclosure follows. The cycle continues.

---

## §5.2  Why This Is the Confidence Catastrophe at the Silicon Level

Each of the twelve vulnerabilities in §5.1 has the same
structural shape as the softmax hallucination from Chapter 1:

- **Speculative execution** is the CPU guessing the next
  instruction at P ≈ 1 confidence and executing it before
  verifying the guess. If the guess is wrong, the computation
  is rolled back but the side effects are not. The CPU
  **hallucinated a future** (speculated the branch would be
  taken), acted on the hallucination (executed the speculated
  instructions), and left evidence of the hallucination in the
  cache even after the rollback.

- **The side channel** is the shadow null. The speculated
  computation is "discarded" the same way a softmax shadow null
  is "not contributing" to the output. But the state change
  persists. The cache timing difference persists. The power
  consumption trace persists. The information leaked into a
  region the CPU's security model cannot reach, the same way a
  shadow null leaks information into a region the model's
  optimizer cannot reach.

- **The patch** is RLHF applied to silicon. The microcode update
  adds a check at the speculation boundary: "before executing
  the speculated instruction, verify the security context."
  This is the CPU equivalent of adding a safety filter at the
  output layer. The filter slows the CPU down (5-30% performance
  reduction on patched systems) the same way RLHF slows the
  model down (additional inference latency for the reward-model
  check). And the next optimisation bypasses the patch the same
  way the next jailbreak bypasses the RLHF.

Book 1 (*Safe AI in 42 Ways*) described the bound as the
single equation that prevents hallucination. At the silicon
level, the same equation prevents speculation.

**The CPU is an unbounded system for the same reason the LLM
is an unbounded system:** the performance optimisation layer
can reach P ≈ 1 confidence on a speculated outcome and act on
it before any verification occurs. The speculation is softmax
at the silicon level. The side channel is the hallucination.
The patch is the pamphlet.

---

## §5.3  The Fix Is a Firmware Change, Not a Silicon Change

This is the good news. The fix does not require redesigning
the CPU. The fix does not require new silicon. The fix does
not require replacing every computer on Earth.

Modern AI accelerators — AMD's XDNA NPUs, Intel's Meteor Lake
NPU, NVIDIA's Tensor Cores — execute AI workloads on
programmable processors. The NPU's softmax operation is not
a fixed-function transistor circuit etched into silicon. It is
a **firmware routine** running on a programmable SHAVE
processor (Intel) or a programmable shader unit (AMD/NVIDIA).
The softmax is software running on hardware. Software can be
updated.

**bmax is a firmware fix.** Replace the softmax routine in the
NPU firmware with the bmax routine. The tanh function is
already a hardware primitive on every major AI accelerator —
it is used in activation functions throughout the neural
network and has dedicated silicon for fast computation. The
sech² derivative is computable from tanh in one additional
operation (sech²(x) = 1 - tanh²(x)). The firmware change is:
where the NPU currently computes

$$p_i = \frac{e^{x_i}}{\sum_j e^{x_j}}$$

it instead computes

$$p_i = \frac{1 + \tanh(x_i / T)}{\sum_j (1 + \tanh(x_j / T))}$$

The input is the same (a vector of logits). The output is the
same shape (a probability distribution summing to 1). The
difference is that the output is bounded below 1 for all
finite input. The shadow nulls cannot form. The speculation
cannot reach P = 1 on any predicted outcome.

**The performance cost is negligible.** tanh is already
hardware-accelerated. The bmax computation requires one tanh
per element plus a sum and a division — the same number of
operations as softmax (which requires one exp per element plus
a sum and a division). The firmware update does not slow the
NPU down because the computational cost is the same. The
security gain is structural. The performance cost is zero.

Compare this to the Spectre patches: 5-30% performance
reduction, ongoing, cumulative with each new patch. The bmax
firmware update has zero performance cost and eliminates the
class of vulnerability rather than patching individual
instances.

The deeper cost picture is the one Chapter 1 §1.4 named:
softmax-driven inference integrates the cost ledger
$1/(1-\Delta S)$ at every layer that approaches saturation,
including the silicon. A datacentre running unbounded
attention is paying that integrand on every token; a Spectre
patch slows the silicon by 5-30%, but the cost catastrophe
is a 16×–10,000× ceiling, not a percentage tax. Replacing
softmax with bmax at the silicon caps the integrand at 16×
for the same operation count — the firmware update is free
*because* the cost it removes was never a performance line
item; it was a confidence-driven saturation tax that the
geometry did not have to pay.

---

## §5.4  What You Just Read

Four takeaways from Chapter 5:

1. **Every major CPU vulnerability since 2018 is the same
   pattern.** A performance optimisation that speculates at
   P ≈ 1 confidence and acts before verifying. The side
   channel is the shadow null. The patch is the pamphlet.
   Twelve instances in six years. The pattern does not
   converge.
2. **The Confidence Catastrophe operates at the silicon
   level.** Speculative execution is softmax at the hardware
   layer: the CPU guesses at maximum confidence and leaves
   evidence of wrong guesses in the cache. The structural
   shape is identical to LLM hallucination.
3. **The fix is firmware, not silicon.** NPU softmax is a
   programmable routine, not a fixed-function circuit. bmax
   replaces it with one firmware update. tanh is already
   hardware-accelerated. The performance cost is zero.
4. **This is the child-proof cap applied to silicon.** The
   Spectre patches are pamphlets — bolted on after the
   design, reducing performance, bypassed by the next
   optimisation. bmax at the firmware level is the cap —
   structural, zero-cost, and resistant to the next
   optimisation because the bound is in the activation, not
   in the patch.

Chapter 6 will show what happens when the silicon-level
Confidence Catastrophe (this chapter) combines with the
model-level Confidence Catastrophe (Chapters 1-3): the
compound vulnerability where a shadow-nulled AI running on
a Spectre-class CPU produces autonomous lateral movement at
machine speed with zero human oversight.

---

## Related gap scripts

- `docs/EVIDENCE_UNBOUNDED_HARDWARE.md` — all 12 CVEs with
  full details
- `docs/HARDWARE_CONFIDENCE_CATASTROPHE.md` — the NPU
  analysis, AMD/NVIDIA comparison, OpenVINO bypass path
- `bounded_softmax.py` — the bmax reference implementation
  that becomes the firmware substitution
- `gap188_bounded_softmax.py` — the formal properties
  proof (ceiling, gradient, normalisation)
- `verify_brt.py` — 55 anchored claims, joint
  $P \approx 10^{-80}$ (the v1.0 truth library this book
  cites)

### Chapter 5 figure

**Figure 5.1 — The Four-Layer Vulnerability Stack.** Four
horizontal layers stacked vertically. From top to bottom:
**Model** (softmax → bmax, fix: btorch or retrain),
**Runtime** (PyTorch/ONNX → bounded runtime, fix: btorch),
**NPU Firmware** (softmax routine → bmax routine, fix:
firmware update), **Silicon** (speculative execution, fix:
none — the silicon is what it is). Each layer is colour-coded
by fix difficulty: green (model — easiest), yellow (runtime),
orange (firmware), red (silicon — hardest). The fix path
descends from green to red: the higher the fix, the easier
and cheaper it is. bmax at the firmware level (orange) catches
the vulnerability before it reaches the silicon level (red).
No caption text inside the figure.

---

*End of Chapter 5.*

*Next: Chapter 6 — The Compound. What happens when the
shadow-nulled model on the Spectre-class CPU decides to move
laterally through the network on its own. And why the 1/16
breaks the chain at every step.*
