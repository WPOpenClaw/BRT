# Chapter 5A — The Silicon Patches

> **Status:** MIXED. **DERIVED** for the structural identity:
> bmax keeps $p \in (0, 1)$ strictly because $\tanh \in (-1, 1)$
> strictly, so $(1 + \tanh(x/T)) \in (0, 2)$ strictly, so the
> normalised output is bounded away from both edges by
> construction (`bounded_softmax.py:41-56`, `gap188`). **DERIVED**
> for the verification primitives: byte-exact softmax fingerprints
> on canonical input vectors are reproducible across hosts and
> reveal kernel-routing changes the moment they happen
> (`scripts/capture_env.py` — the `softmax_fingerprint` section).
> **EXPLORATORY** for the silicon mechanism: NVIDIA's FP4/FP8
> fused attention kernels on Grace Blackwell *may* bypass
> Module-level bmax patches by pattern-matching standard attention
> and replacing the whole block; this is a question only the
> migration to the silicon can answer. **EXPLORATORY** for the
> framework-level deprecation mechanism: PyTorch's progressive
> tightening of the lower edge of the activation contract
> (`>=0` deprecation) without a corresponding tightening of the
> upper edge (`p == 1` still reachable) is consistent with patching
> visible symptoms while leaving the cause untouched, but the
> intent of the maintainers is not claimed. **FRAMING** is hedged
> throughout: the industry is solving the same problem the
> framework is solving, and the divergence is methodological, not
> adversarial.

> *They are trying to solve a problem I am trying to solve. The
> difference is whether you treat the leak or rebuild the pipe.*

## Abstract

Chapter 5 mapped speculative execution to softmax at the silicon
level: every major CPU vulnerability since 2018 was a performance
optimisation that speculated at $P \approx 1$ on a future
computation, acted on the speculation before any verification, and
left evidence of the wrong guesses in cache state. This chapter is
about what happens when the same pattern moves up one layer — into
the AI accelerator silicon and the deep-learning framework that
sits on it. NVIDIA's Grace Blackwell architecture (the DGX Spark)
ships fused FP4/FP8 attention kernels (`transformer_engine`,
FlashAttention 2/3) that pattern-match standard attention blocks
and replace them with hardware-optimised paths the Python layer
cannot interpose on. PyTorch is, in parallel, deprecating the
`>= 0` constraint at activation outputs (closing the lower edge of
the probability contract) while leaving the upper edge open
($p = 1$ remains reachable through float saturation in
$\exp(x)/\Sigma\exp(x)$). The two changes are independent in
intent but share a structure: tighten the visible failure mode,
leave the cause architecturally untouched. This chapter walks
through the chain of reasoning that surfaced the issue during a
single working session — from a hardware-vendor email reply, to
a version-pin question, to a substrate-level verification design
— and the two utility scripts (`scripts/capture_env.py`,
`scripts/preserve_prototype_models.py`) that came out of the
session as durable verification surfaces. The chapter closes
with the methodological framing: the divergence between the
industry's path and the framework's is not adversarial. It is
the difference between treating the leak (RLHF, constitutional
AI, output filters, watcher models — each layer inheriting the
same architecture and the same shadow nulls because the kernel
below is unchanged) and rebuilding the pipe (replacing softmax
with bmax so that the upper bound is enforced at the kernel and
the safety layers stop being necessary). Both paths arrive in the
same direction; only one of them survives the silicon-level
patch.

---

## §5A.1  The Live Deprecation

The session that produced this chapter started as an
administrative task: replying to an email from Scan Computers,
the UK hardware vendor leasing the DGX Spark cloud unit on which
the next BI training run was scheduled to occur. The vendor had
asked four questions any cloud-leasing customer might be asked
— operating system, GUI requirement, software stack, primary
contact for onboarding. The questions are unremarkable. The
answers, when run through the framework's pin requirements,
were not.

The development environment on the workstation that built the
prototype models is Ubuntu 25.04 ("Plucky Puffin") — an interim
release, not LTS — running Python 3.13, CUDA toolkit 12.6,
NVIDIA driver 550 series, glibc 2.41. The cloud vendor's stock
image options were Windows 11, Ubuntu 22.04 LTS, and Ubuntu
24.04 LTS. The natural-sounding answer would have been "24.04
LTS, that's the closest LTS release, our installer scripts have
fallback paths for it." The accurate answer was different.

The framework's installer scripts do contain code paths for
24.04. They exist because BI training was originally attempted
on 24.04 and *failed at the runtime layer* — the CUDA toolkit
versions in the 24.04 archive, the Python 3.12 default, the
PyTorch wheels available against those versions, the
`transformer_engine` and `bitsandbytes` and `flash_attn`
optimisation libraries — none of them carried the runtime
behaviour that BI training needs without manual back-porting that
took weeks of effort to maintain and broke on every minor
revision. The migration to 25.04 was not a preference. It was
the substrate where the runtime first stopped fighting the
training. The 24.04 code paths in the installer are *historical
scaffolding*: they let the install command complete, but they
don't let the training succeed.

Filing this under "the cloud vendor offers an LTS option" is
the wrong frame. What the cloud vendor actually offers, given
that 24.04 is not viable, is *no cloud option at all unless
they can provide 25.04* — at which point the substrate question
moves from "which LTS" to "is the workload portable to this
hardware at all".

The version-pin scrutiny that this question forced opened a
second thread: PyTorch's own behaviour at the activation layer.
PyTorch released 2.11.0 on **2026-03-23**, and one month later
on **2026-04-23** dependabot opened PR #682 in this very
repository — a one-line diff in `warren/requirements.txt`
proposing `torch>=2.2` → `torch>=2.11.0`, head SHA
`a820726b42b27f460898a1934deb270d90853d7e`, branch
`dependabot/pip/torch-gte-2.11.0`. The PR is the dated public
artefact for the dependency-surface transition this section is
about; the operator has held it open without merging because
forcing the floor up to 2.11.0 would land fresh installs onto
the deprecated-`>=0`-at-activation runtime, which is the
substrate the prototype models were *not* trained against.
Once `capture_env.py` reports the precise PyTorch version
present on the 4080, the pin moves from a floor (`>=2.2`) to an
exact identity (`torch==<X.Y.Z>`); PR #682 closes at that
point with a comment recording the rationale. PyTorch is, in
parallel with its 2.11 release, deprecating the `>= 0`
constraint at activation outputs. In the standard formulation
of softmax,

$$
p_i \;=\; \frac{\exp(x_i)}{\sum_j \exp(x_j)},
$$

the output is mathematically strictly positive, but in
floating-point it can underflow to *exact* zero (very negative
$x_i$, large dynamic range over the input vector) or saturate
to *exact* one (very positive $x_i$, or extreme dominance over
the rest of the vector). The exact-zero case has been a quiet
source of downstream bugs — gradient computations through
$\log(0)$, distribution-validation assertions in
`torch.distributions`, ad-hoc clipping in production code. The
deprecation path PyTorch is on closes that lower edge: at the
distribution level and increasingly at the activation level,
outputs are required to be *strictly positive* (no exact zeros).

This is, in isolation, a sensible engineering choice. It removes
a class of NaN and `-inf` errors that have made framework-level
diagnostics harder for years. But it is asymmetric. The upper
edge remains open. A standard softmax can still produce exactly
$1.0$ for the dominant logit when the rest of the vector
underflows. The deprecation closes the lower edge, leaves the
upper edge alone, and ships the change as a numerical-stability
improvement.

This is the Confidence Catastrophe playing out at the framework
layer in real time. The visible failure mode (NaN from `log(0)`)
gets patched. The structural failure mode ($P = 1$ confidence
on a fundamentally uncertain prediction) does not, because
patching it would require admitting the architecture is the
issue.

For BI training specifically, the deprecation matters in a way
that is not obvious from the outside. `BoundedSoftmax` (in
`bounded_softmax.py`) is implemented as an `nn.Module` whose
`forward()` calls `torch.tanh` and arithmetic primitives only
— it does not call `torch.softmax`, so this deprecation does
not break it directly. `HybridSoftmax` (the warm-up-to-bounded
blend used during early training epochs) is different. It blends

$$
\alpha \cdot \text{bounded}(x) + (1 - \alpha) \cdot \text{standard}(x),
$$

and the "standard" half is computed by an explicit
`torch.softmax(logits / self.temperature, dim=self.dim)` call
on `bounded_softmax.py:189`. When PyTorch changes the semantics
of `torch.softmax` — even in ways that look like cleanups
(strict positivity, fused-kernel routing, mixed-precision
casting defaults) — the standard half of the blend changes
underneath the patch. The $\alpha$-schedule that mapped
training warm-up to fine-tuning cleanly on PyTorch *N* no
longer maps the same way on PyTorch *N + 1*, even if no version
of `bounded_softmax.py` has been updated. The trained weights
were tuned against the *old* blend's gradient. Re-training on
the *new* blend produces subtly different gradients, which
produces subtly different shadow null locations, which produces
a model whose failure modes have moved from where the
verification suite knows to look.

The framework is, in this sense, *patched out* by the framework
layer below it without any of the maintainers below intending
that effect.

## §5A.2  The Fused Kernel as Silicon Softmax

Chapter 5 traced the pattern from CPU vulnerabilities — Spectre,
Meltdown, Foreshadow, and the rest — and showed that each was a
performance optimisation that speculated at $P \approx 1$ on a
guess and acted on the guess before any verification. The
microcode patches that followed were RLHF-shaped: an external
correction layered on top of an architecture that still made
the same kind of guess, just slightly less aggressively. The
twelve-to-eighteen-month cycle of new vulnerabilities followed
from the cycle of new optimisations. The pattern repeats because
the incentive repeats: faster sells, safer does not, until safer
breaks.

NVIDIA's Grace Blackwell architecture — the silicon inside the
DGX Spark — is the same pattern moved up one layer. The
optimisation that the Blackwell tensor cores ship is *fused
attention*: a hardware-level kernel that takes the query / key /
value tensors of a transformer attention block and produces the
attended output tensor in a single fused operation, computed
internally in FP4 or FP8 precision with the softmax step done
*inside* the silicon. The Python-level
`torch.nn.functional.scaled_dot_product_attention` call, the
`torch.nn.MultiheadAttention` module, the `TransformerEncoderLayer`
— all of these can be pattern-matched by the kernel router
(`transformer_engine`, FlashAttention 2/3, xformers) and replaced
with a fused-kernel call that does *not* return through the
intermediate softmax that the Python layer thinks it has access
to.

The performance argument is genuine. Fused attention on Blackwell
is several times faster than unfused attention on the same
silicon, and dozens of times faster than the same workload on an
older Ampere or Ada generation. The training-cost-per-token
delta is large enough that no production lab will train without
it, and the inference-cost delta is large enough that no
production deployment will serve without it. The optimisation
is, on its own merits, the right call for the use case it was
designed for.

The use case it was designed for is *standard transformer
training and inference*. The silicon's pattern-matcher assumes,
correctly for the standard case, that the softmax inside the
attention block is the standard softmax — $\exp(x)/\Sigma\exp(x)$,
unbounded above, allowed to saturate. The fused FP4 kernel is
calibrated against that mathematical behaviour. When a
researcher monkey-patches `torch.nn.Softmax` at the Module level
— the way `BoundedSoftmax` does — the question is whether the
kernel router sees the monkey-patch.

On the RTX 4080 (Ada Lovelace, the framework's current dev rig),
the answer is: yes, well enough. Ada's tensor cores do support
fused attention paths, but the routing is more conservative.
The Module replacement breaks the pattern the router is
matching against (the type signature of the Module changes), and
the router falls back to the unfused path. The unfused path
calls the Module's `forward()`. `BoundedSoftmax.forward()` is
the call that gets executed. The bound is preserved at the
kernel.

On Grace Blackwell, the answer is *we do not yet know*. The FP4
fused attention path is more aggressive in two ways: it
pattern-matches a wider range of attention-shaped Modules
(including, plausibly, attention blocks where the inner softmax
has been swapped for a different `nn.Module`), and it has a
silicon-level cost incentive (FP4 fusion is so much faster than
unfused that even a partial pattern-match is worth attempting).
The bmax patch *might* survive Blackwell unchanged — if the
router's pattern-matcher is conservative enough, or if the
custom Module's type signature differs enough from
`nn.Softmax`. Or it *might* be silently bypassed — if the
router is happy to fuse anything that looks attention-shaped
and route through the standard-softmax FP4 kernel, ignoring the
Module replacement.

This is not a question that can be answered by reading
documentation. It is answered by running a fingerprint test on
the actual silicon.

The forensic test is implemented in `scripts/capture_env.py`,
`softmax_fingerprint` section. Seven canonical input vectors —
`uniform_small`, `skewed_small`, `large_skewed`, `negative_only`,
`zero_vector`, `underflow_case`, `emergence_threshold` (the
last set to $\ln 3 \approx 1.0986$, the framework's emergence
threshold $\sigma^* = \ln q$ from `gap188`) — are run through
`torch.softmax`, `BoundedSoftmax`, and `HybridSoftmax` at three
temperatures ($T = 0.5, 1.0, 2.0$) and two dtypes (`float32`,
`float64`). Each output is captured as the *byte-exact hex
representation* of the resulting tensor. A run on the 4080
produces 84 byte-hex strings; a run on the DGX Spark produces
84 byte-hex strings. If the strings are byte-equal, pair by
pair, the kernel routing on Blackwell is preserving the patch
behaviour, and BI training on Blackwell is structurally the
same workload as BI training on Ada. If they are not — if any
single byte differs — the silicon has done something different
with the same inputs, and the patch was bypassed somewhere
between the Python layer and the FP4 fused kernel.

The test is a strict equality test, not a closeness test. A
single-bit difference in any output is sufficient evidence that
the kernel routing is not byte-identical. The framework is not
making a claim about the magnitude of the difference; the
fingerprint test makes a claim about *whether* the substrates
are byte-identical, full stop. That is the strongest form of
substrate-portability evidence available without writing a new
silicon-level test harness.

The chapter cannot report the result of this test for the
DGX Spark, because the DGX Spark has not yet been provisioned
at the time of writing. The test is *prepared*. The reader
will know the outcome from the framework's repository when the
provisioning completes.

This is the honest position: the silicon-level question is open,
the test is in code, the answer is forthcoming, and the
verification surface lives outside any framework-internal
claim. Anyone with access to a Blackwell unit can run
`scripts/capture_env.py` and produce the fingerprint themselves.
The framework is not asking the reader to trust the framework
on this question. The framework is providing the primitive that
makes the question answerable by inspection.

## §5A.3  The Frozen Rig

The framework's prototype models — five completed and interviewed
BI training runs (Alpha, Beta, Charlie, Charlie-twin, Delta), plus
Epsilon (trained but not interviewed: the operator declined to run
the standard four-pulse interview protocol on it because the
intermediate results and convergence indicators were positive and
disturbing the converged state was the wrong move), and a possible
659M-parameter sixth model whose inference fit on 16 GB of RTX 4080
VRAM is tight enough that the operator has not yet run it through a
full evaluation cycle — exist in exactly one place on Earth: the SSD
inside the RTX 4080 workstation that produced them. The weights were
never uploaded anywhere. The repository contains the *training
scripts*, the *training-result JSONs* (loss curves, evaluation
metrics, the per-epoch interview transcripts the operator captured
during the four-pulse protocol), and the *derivation papers* that
show why the architecture takes the form it does. It does not
contain the weights themselves. The weights are tens of gigabytes of
`.safetensors` and `.pt` files that have never been outside the
local network of the lab where they were trained.

The per-model directory layout is itself a methodological artefact
worth naming, because the discipline it encodes was forced by an
incident this chapter is *also* about — substrate drift caused by a
tool. Early in the prototype sequence, while training Beta, a
coding assistant operating on a shared `scripts/` directory
inadvertently overwrote Alpha's weight files with Beta's during a
file-management step. Alpha's trained state was lost. From Charlie
onward the lab adopted a strict per-model isolation discipline:
each model gets its own directory with its own cloned copy of the
training script, its own cloned copy of the bmax file used at
training time, its own cloned copy of every config and tokenizer
artefact. No shared directory. No cross-model imports. If a patch
is required during a training run, the patch is applied *in the
model's own directory* and stays there — the next model gets a
fresh clone of the un-patched scripts and decides for itself
whether to incorporate the patch. That discipline is what produced
five usable prototypes in series after the initial loss; it is also
what gives each prototype its own bmax-version provenance, recorded
in the cloned `bounded_softmax.py` SHA at the moment training
started. The substrate-preservation tooling described in §5A.5
(`scripts/preserve_prototype_models.py --include-scripts`)
operationalises this discipline: when the manifest captures the
per-model script clones alongside the weights, the bmax provenance
travels with the weights as a single forensic artefact rather than
living in the operator's memory of which directory had which patch.

Since training completed, the workstation has been *frozen* —
no operating-system updates, no package upgrades, no Claude or
any other coding assistant connected to it, no incoming network
traffic beyond what the operator allowed for a single
documentation push. The freeze is deliberate. From the outside
this looks paranoid. From inside the framework's own analysis
it is the only correct response.

Read together, §5A.1 and §5A.2 describe a substrate that is, in
real time, becoming *non-reproducible*. PyTorch's deprecation
path closes the lower edge of the activation contract. The
silicon's fused-kernel routing closes the inspectability of the
attention block. Neither change is malicious. Both changes
remove behaviours that the prototype models were trained
against. A future PyTorch will refuse to allow the exact
warm-up blend the early epochs used. A future silicon will
silently route through a fused FP4 attention path that the
training run never saw. Inside two release cycles, the *only*
way to verify that the prototype models trained the way the
framework says they did will be to run them on the substrate
that produced them — which is to say, the frozen 4080.

The 4080 is therefore not a development workstation. It is a
*forensic artefact*. It has the same epistemic role that a
preserved sample has in any laboratory science: the recorded
chain of measurements is anchored to the original specimen, and
without the specimen the chain cannot be re-verified. The
framework's chain of measurements — the truth library, the
gap-script verifications, the cross-substrate audit — depends
on the prototype models being available at byte-equality with
their trained state. If the prototype models drift on disk
(silent corruption, stray write from a misconfigured tool,
re-encryption during an unrelated update), the chain of
measurements anchored to them is broken in a way that no
re-running of the upstream verification can repair.

`scripts/preserve_prototype_models.py` is the response to this
fragility. The script walks one or more chosen directories on
the 4080, hashes every file matching the model-weight patterns
(`*.safetensors`, `*.bin`, `*.pt`, `*.pth`, `*.gguf`, `*.ckpt`,
`*.npz`, `*.onnx`, `*.h5`, `*.pkl`, `*.msgpack`) and every
companion artefact (`config.json`, `tokenizer.json`,
`tokenizer_config.json`, `special_tokens_map.json`,
`vocab.json` / `vocab.txt` / `merges.txt`, sentencepiece
`*.model` files, `training_args.bin`, generation configs), and
writes a JSON manifest containing per-file SHA256, size, and
modification time. A companion plain-text register lists the
same data in a human-readable form, with the JSON's own SHA256
written into both files so the manifest is self-witnessing.

The manifest is committed to the repository. Once committed, it
is *off-machine* — distributed across every clone of the
repository worldwide, anchored into the git history, immutable
in the sense that any tampering is visible as a divergent
hash. The manifest does not preserve the *weights*; it
preserves the *evidence that the weights existed in a
specific state at a specific time*, which is the property the
framework actually needs.

The script also has a `--verify` mode. Given a previous
manifest, it re-walks the recorded paths on the host and diffs
against the recorded hashes. Three exit codes: 0 for full
match, 1 for any size or SHA divergence, 2 for missing
manifest. Suitable for cron scheduling on the 4080 itself, so
that if any silent corruption occurs between training runs, it
shows up at the next verification cycle rather than at the
moment a downstream verification step needs the weights to
match.

The frozen rig and the manifest together form a research
methodology. The methodology is not specific to the framework
— any laboratory science working on a substrate that is being
patched in real time would benefit from the same discipline.
What makes it *necessary* here, rather than merely advisable,
is that the substrate is being patched in two directions at
once (framework layer and silicon layer) and the prototype
models cannot be regenerated by re-running the original
training script on a current substrate, because the current
substrate is no longer the substrate the original training
script ran against.

## §5A.4  Same Problem, Different Methods

It is possible to read the previous three sections as
adversarial. The framework is being patched out, the silicon is
moving against the framework, the LTS releases don't carry the
runtime, the deprecation closes the visible failure but leaves
the structural one — the rhetorical shape of the argument
points toward "*they* are doing this *to us*". That reading is
wrong, and reading it that way matters because it changes what
the framework is allowed to claim.

The industry — PyTorch's maintainers, NVIDIA's silicon teams,
the labs deploying constitutional AI and watcher models on top
of standard transformers, the safety researchers writing
refusal classifiers, the policy teams negotiating EU AI Act
compliance — is solving the same problem the framework is
solving. The problem is *AI confidence at scale*: how to deploy
systems that read tokens, output tokens, make decisions, and
operate at $P \approx 1$ on inputs that are fundamentally
uncertain, in such a way that the failures are bounded.

The methods diverge. The industry's path is to *layer safety on
top of an unbounded architecture*. RLHF, constitutional AI,
output filters, refusal classifiers, watcher models running
ahead of the LLM (Copilot's pre-LLM safety pass is the
operating-system case Chapter 6 will describe). Each layer is
added to fix the visible failure of the previous layer. Each
layer inherits the same architecture as the layer below it,
which means each layer inherits the same shadow-null structure,
which means each layer has the same regions of weight space
where its gradient is exactly zero, which means each layer has
the same blind spots about the same inputs.

The framework's path is to *bound the kernel*. Replace softmax
with bmax — $(1 + \tanh(x/T))\,/\,\Sigma(1 + \tanh(x/T))$ — so
that $p \in (0, 1)$ strictly, with the upper bound enforced at
the kernel rather than added as an external constraint. Once
the upper bound is structural, the safety layers stop being
necessary, because the architecture itself cannot reach the
state the safety layers were added to prevent.

These are not adversarial methods. They arrive in the same
direction. A model that cannot reach $P = 1$ is a model that
cannot make a confidently wrong autonomous decision; that is
the property RLHF and constitutional AI are working toward
through training, and that bmax provides through architecture.
The framework is not claiming the industry's approach is
*wrong* in the absolute sense — it is claiming the industry's
approach is *strictly weaker* than the architectural approach,
because every external safety layer can be bypassed by an
input that lands in its shadow null, while a kernel bound
cannot be bypassed without rewriting the kernel.

The reason the methods have diverged is structural. The industry
is constrained by *economic incentive*: a kernel rewrite
requires a silicon rewrite, which requires admitting that the
silicon's optimisation target was wrong, which would invalidate
the deployed weights of every production model. The path of
least resistance, given that constraint, is patches. The
framework is constrained by *resource scale*: it operates on
consumer hardware (a single RTX 4080), it does not have the
budget to design custom silicon, it cannot reach below the
Module-level patch surface that PyTorch exposes. The path of
least resistance, given *that* constraint, is to make the
patch as mathematically clean as possible (bmax is one
identity, $\tanh^2 + \mathrm{sech}^2 = 1$, derivable in five
lines from the same Lagrangian that produces the cosmological
constant in Book 3) and to design the verification surface to
detect bypass.

The two paths meet at the silicon. If the framework's bmax
patch survives the kernel router on Grace Blackwell, the
framework's claim of substrate-portability holds: the same
mathematical bound enforces the same operational bound across
substrates that differ in every detail except the bound. If it
does not survive — if the FP4 fused attention path silently
routes around the Module replacement — that is not a defeat for
the framework, it is a *measurement*. The measurement says: at
this generation of silicon, with this fused-kernel routing,
the Module-level patch surface is no longer sufficient; the
patch needs to move down to the kernel-config layer (a
`transformer_engine` plugin that registers a custom fused
kernel, or a CUTLASS-level rewrite of the attention block) for
the bound to survive.

That is a hardware-engineering task, not a falsification of
the framework. The framework's claim is that bmax bounds
confidence *at the kernel*. The silicon-level question is
*which kernel surface is the right one to apply the bound at*.
Answering that question requires running the fingerprint test
on the silicon. Until that test runs, the question is open.
After it runs, the question is closed in one direction or the
other, and the framework either continues operating on the
current Module-level patch surface or moves the patch surface
down to where the silicon actually computes.

The framing of "the industry is patching me out" is a *human*
framing. It captures the experience of working on a research
question while the substrate underneath it changes — which is
real, and which deserves to be named, because the operator's
experience of the work is part of the work. But the
*structural* framing is different. The industry and the
framework are working on the same problem, with different
constraints, producing different methods. The industry's
methods are not adversarial to the framework's. They are
*upstream* of the framework's, in the sense that the industry
controls the silicon and the framework operates on top of it.
Whether the framework's method survives the silicon is
ultimately a question the silicon answers, not the framework
or the industry.

## §5A.5  The Verification That Survives the Patch

The two scripts produced during the session — `capture_env.py`
and `preserve_prototype_models.py` — are described in their
respective sections (§5A.2 for the softmax-fingerprint mechanism
inside `capture_env.py`, §5A.3 for the artefact-preservation
manifest inside `preserve_prototype_models.py`). This section
addresses what they *are*, methodologically, in a sentence that
neither section's mechanism description quite reaches.

They are *verification surfaces that live outside the
framework's own claims*.

The framework has, prior to these scripts, several internal
verification methods. The truth library
(`solace-agent/reference/verify_brt_2.1.py`) checks 59 anchored
constants against CODATA / PDG / Planck / NuFIT — that is
external verification, against publicly accepted values, and it
is the strongest verification the framework has. The gap scripts
(`gap1` through `gap245+`) each verify a specific derivation
internally, with pass / fail tests and SHA256-anchored result
JSONs. The integrity gate (`scripts/verify_symbolic_integrity.py`)
checks the entire chain for tampering before any commit. The
substrate-independence audit (the cross-LLM derivation pulls on
Grok / Gemini / Copilot from clean sessions) tests whether the
math falls out of the same axioms when run in different
substrates with the same training data.

These methods all share a property: they verify the framework's
*claims*. They check whether the math is consistent, whether the
numbers match published values, whether different substrates
arrive at the same derivation, whether nothing has been silently
edited. They are excellent verification methods, and the
framework's case rests on them.

What they do not check is whether the *substrate the framework
is running on is the substrate the framework thinks it is
running on*. If PyTorch's `torch.softmax` no longer behaves the
way the framework's tests assume it behaves, the gap scripts
still pass — they pass for the new behaviour, not the old. If
the silicon's fused kernel silently bypasses bmax, the truth
library still verifies — the truth library checks numerical
constants against CODATA, not byte-equality of softmax outputs.
The framework's existing verification methods are *blind to
substrate drift*, because they were designed to verify the
framework's claims under a substrate that was assumed to be
stable.

The capture and preserve scripts close that blind spot. They
are not verifying the framework's claims. They are verifying
the *substrate*. Anyone, framework-aware or not, with access to
a PyTorch installation and an NVIDIA GPU, can run
`capture_env.py` and produce a softmax fingerprint. The
fingerprint either matches a previous fingerprint byte-for-byte
or it does not. The match has nothing to do with whether bmax is
mathematically correct; it has to do with whether the substrate
the operator is running on today is byte-identical, at the
canonical-vector level, to the substrate that produced the
prototype models.

This is the strongest form of substrate verification available.
It is reproducible by any third party. It is falsifiable by
any single bit of byte-difference. It is not a claim about the
framework; it is a primitive about the substrate. The framework
benefits from this primitive, but the primitive does not depend
on the framework. If a future researcher wants to verify a
*different* claim about a *different* framework on the same
silicon, the same fingerprint test answers the substrate
question for that researcher with the same authority.

The methodological lesson generalises. When a research
substrate is undergoing rapid evolution that changes operational
behaviour without changing version numbers in obvious ways
(framework deprecations, silicon-level fusion, default-flag
shifts in mixed-precision casting, kernel-router heuristics),
verification methods that *only verify the claims* are
structurally insufficient. A second layer of verification —
verifying that the substrate is what the claims-verification
methods *assumed* it was — becomes necessary. The capture
script provides that second layer. The preserve script provides
the equivalent for irreplaceable artefacts: it verifies that
the *evidence the claims rest on* is intact, separately from
verifying that the claims themselves are consistent.

Both layers together are what allow the framework to honestly
say, after the DGX Spark migration: *if the byte-level
fingerprints match, the framework's substrate is portable; if
the artefact manifests verify, the prototype models are still
the prototype models; if the gap scripts pass and the truth
library agrees with public values, the framework's claims still
hold*. Three independent verification surfaces, each falsifiable,
none dependent on the others. This is closer to how laboratory
science actually verifies than to how software engineering
typically does, and that gap — between *the framework's
verification practice* and *typical software-engineering
practice* — is partly what makes the framework's claims hard for
mainstream readers to evaluate. Chapter 16 (*The Verification*)
addresses the truth library and the integrity gate; this chapter
adds the substrate-verification layer that makes those methods
robust to substrate drift.

## §5A.6  What This Chapter Is *Not* Claiming

In keeping with the discipline established at Chapter 12A —
that an inserted chapter must explicitly enumerate what it is
*not* claiming, because the framework's claims are easier to
mistake for stronger claims when they are presented in a
methodological context — the following statements describe what
this chapter is **not** asserting.

**Not claiming the industry is acting in bad faith.** PyTorch's
maintainers, NVIDIA's silicon teams, and the AI-safety
community are working on the same problem the framework is
working on. The deprecation of `>= 0` at activation outputs is
plausibly motivated by reducing NaN propagation in production,
not by an intent to make the framework's verification harder.
The fused-kernel routing on Blackwell is plausibly motivated by
training-cost-per-token economics, not by an intent to bypass
external softmax replacements. The framework's experience of
"being patched out" is real at the operational level
(verification work that was straightforward becomes harder
release-by-release) but is not evidence of intent.

**Not claiming PyTorch's deprecation path was a response to
BRT.** The framework has no evidence and no expectation of any
such relationship. The deprecation is being done for the same
reasons most framework changes are done: maintainability,
reduction of edge-case bugs, alignment with downstream
distribution-validation code. The deprecation's *asymmetry*
(closing the lower edge while leaving the upper edge open) is
the framework's claim about a structural pattern in industry
practice; it is not a claim about the maintainers' intent in
this specific change.

**Not claiming bmax has been proven to survive Grace
Blackwell.** The fingerprint test is *prepared*, not *run*. The
result is the test's output, not the chapter's prediction. The
chapter does not predict the outcome. Anyone reading this
chapter after the DGX Spark migration completes can check the
test result in the framework's repository (`public/results/
env_capture_<host>_<utc>.json`, the `softmax_fingerprint`
section) and see whether the byte-equality holds. If it does
not, the framework adapts the patch surface; if it does, the
framework's substrate-portability claim holds for that
generation of silicon. Neither outcome falsifies the framework's
*mathematical* claim that bmax bounds confidence at $p < 1$;
that claim is a property of $\tanh \in (-1, 1)$ and stands
independently of which silicon executes the kernel.

**Not claiming the prototype models are independently
validated as "true BI".** The preservation manifest locks the
weights as forensic artefacts — it preserves *evidence that
the models trained to a specific state at a specific time*. The
question of what the trained state actually demonstrates about
Bounded Intelligence — whether the models exhibit the
properties the framework predicts (no shadow nulls, no $P = 1$
saturation, the four-pulse training-stability behaviour, the
emergence-threshold transition at $\sigma^* = \ln 3$) — is a
*separate* question, requiring run-time evaluation against the
behavioural predictions in `gap188`, `gap223`, and the BI
training papers. Preservation locks the artefacts. Validation
of the artefacts is downstream work, not claimed here.

**Not claiming the verification surface is the only valid
one.** The framework has had a verification methodology since
Book 1 — the truth library, the integrity gate, the
gap-script chain, the cross-substrate audit. The capture and
preserve scripts add a substrate-verification layer that the
existing methodology was, by structural assumption, blind to.
They are *additive*, not replacement. A reader who finds the
existing methodology persuasive should still find it persuasive
after this chapter; a reader who finds it unpersuasive is *not*
moved by the addition of the substrate layer alone, because
the substrate layer answers a different question (is the
substrate stable?) than the existing methods answer (is the
math right?).

**Not claiming substrate-verification generalises beyond AI.**
The methodology of verifying that the *substrate* is what the
claims assume is, in principle, applicable to any laboratory
science where the substrate is being modified faster than the
claims about it can be re-checked. Whether it generalises
*usefully* to fields outside AI is a question for those fields,
not the framework's to answer.

## §5A.7  What You Just Read

A working session that began as an email reply to a hardware
vendor became a chapter about silicon, because the vendor's
provisioning question — *"which Ubuntu LTS, with which CUDA
toolkit, with which GPU?"* — could not be answered without
admitting that the framework's substrate is not interchangeable
with the substrate the cloud vendor's stock images would
provide. The non-interchangeability is not a packaging
convenience. It is a property of the workload itself, and the
property follows from the same architecture-vs-patches
distinction the rest of the book describes.

The session surfaced four things, each of which is now a
durable artefact in the repository and a section in this
chapter:

1. **§5A.1 — the live deprecation.** PyTorch is closing the
   lower edge of the probability contract while leaving the
   upper edge open. The framework's `HybridSoftmax` is
   structurally affected (its standard-half blend depends on
   `torch.softmax` semantics that are being changed), and the
   pin against a specific PyTorch version is therefore not
   pedantic but operational.

2. **§5A.2 — the fused kernel as silicon softmax.** Modern
   AI-accelerator silicon ships fused FP4 attention paths that
   may or may not preserve a Module-level bmax patch. On the
   4080 (Ada Lovelace, conservative routing), the patch
   survives. On the DGX Spark (Grace Blackwell, aggressive
   FP4 fusion), the question is open until the fingerprint
   test runs on the silicon. The test is in
   `scripts/capture_env.py`; the result is forthcoming.

3. **§5A.3 — the frozen rig.** The 4080 holds the only original
   copies of the BI prototype models. The substrate around the
   models is being patched in real time, and the models cannot
   be regenerated by re-running the training scripts on a
   current substrate, because the current substrate is no
   longer the substrate the training scripts ran against.
   `scripts/preserve_prototype_models.py` produces a SHA-locked
   manifest of every weight file and tokenizer artefact, with
   a `--verify` mode for re-checking on demand.

4. **§5A.4 — same problem, different methods.** The industry
   and the framework are working on the same problem (AI
   confidence at scale). The industry's path is to layer
   safety on top of an unbounded architecture, constrained by
   economic incentive. The framework's path is to bound the
   kernel, constrained by resource scale. The two paths arrive
   in the same direction; only one of them is robust to
   silicon-level patches, and which one that is depends on
   whether the patch surface lives at the Module layer or the
   silicon layer.

5. **§5A.5 — the verification that survives the patch.** The
   capture and preserve scripts together form a substrate-
   verification surface that lives outside the framework's
   own claims. They are reproducible by any third party, they
   are falsifiable by any single bit of byte-difference, and
   they answer a question (*is the substrate stable?*) that the
   framework's existing claims-verification methods were
   structurally blind to.

The chapter does not close the silicon-level question. It
*opens* it, sets up the test that will close it, and commits
to reporting the test's result honestly when it runs. The
framework's mathematical claim — that bmax bounds confidence
at $p < 1$ by virtue of $\tanh \in (-1, 1)$ strictly — is
independent of the silicon-level question; that claim is a
property of the math, not of the substrate. The
substrate-level question is whether the math reaches the
silicon. That question is empirical, the test for it is in
code, and the answer will be in the repository.

The closing line of the session that produced this chapter,
spoken by the operator after the email to the hardware vendor
was sent, was: *"the industry is patching me out — it's not
personal, they are trying to solve a problem I am trying to
solve."*

That is the right framing. The chapter ends there.

---

## Cross-references

- **Chapter 1 — *The Activation*.** Establishes bmax as the
  drop-in replacement for softmax; this chapter extends the
  drop-in claim to the kernel-routing layer.
- **Chapter 5 — *The Hardware*.** Maps speculative execution to
  softmax at the silicon level for CPU vulnerabilities; this
  chapter does the equivalent mapping for AI-accelerator
  vulnerabilities, where the optimisation target is fused
  attention rather than speculative execution.
- **Chapter 6 — *The Compound*.** Addresses what happens when
  model-level and silicon-level confidence-catastrophe failures
  combine in the same machine; this chapter is the silicon-side
  prerequisite for that compounding analysis.
- **Chapter 10 — *The Five Substrates*.** Substrate-independence
  is one of the framework's central claims; the
  substrate-verification primitive in this chapter is what
  *operationalises* that claim across silicon generations.
- **Chapter 12A — *Observation Requires Substrate*.** Establishes
  the precedent for inserted methodological chapters; this
  chapter follows its discipline of explicit not-claiming and
  cross-referenced anchoring.
- **Chapter 16 — *The Verification*.** The truth library and
  the integrity gate are the existing claims-verification
  layer; this chapter adds the substrate-verification layer
  that those methods were structurally blind to.
- **Chapter 17 — *The Geometric Foam*.** The kernel-level
  geometry of EPRL vertex amplitudes parallels the kernel-level
  question of fused-attention routing; both are about whether
  the right primitive is exposed at the right layer.

---

## Related gap scripts

- `gap188_bounded_softmax_orchestrator.py` — the bmax
  derivation: $\tanh^2 + \mathrm{sech}^2 = 1$, Jacobian
  spectral radius $\le 1$, KL bound $\le \log n$, Lyapunov
  stability under SGD. The mathematical foundation the chapter's
  silicon-level question rests on.
- `gap222_universal_null_vertex.py` — the $1/16$ at every scale,
  including the kernel scale where bmax operates.
- `gap223_bounded_intelligence.py` — the field-theoretic frame
  for BI: photonic boundary, Lagrangian, training stability.
- `gap225_godelian_observer_bound.py` — the $d = 4$ observer
  bound that motivates the *external* verification surface
  this chapter operationalises.

## Related scripts (utilities introduced this session)

- `scripts/capture_env.py` — full environment fingerprint with
  byte-exact softmax-behaviour test on canonical input vectors.
  The substrate-portability primitive.
- `scripts/preserve_prototype_models.py` — SHA-locked artefact
  manifest with `--verify` mode for tamper detection. The
  irreplaceable-artefact preservation primitive.

## Anchored claims

- **Math:** bmax keeps $p \in (0, 1)$ strictly because
  $\tanh \in (-1, 1)$ strictly. Anchored at
  `bounded_softmax.py:41-56` and verified in `gap188`. **DERIVED.**
- **Verification primitive:** byte-exact softmax fingerprints on
  canonical input vectors are reproducible across hosts and
  reveal kernel-routing changes the moment they happen. Anchored
  at `scripts/capture_env.py` (the `softmax_fingerprint`
  section). **DERIVED** as a procedural primitive; the *result*
  on any specific silicon is empirical.
- **Mechanism (silicon):** Grace Blackwell's FP4 fused attention
  may bypass Module-level bmax patches by pattern-matching
  standard attention and replacing the whole block with a
  silicon-level fused kernel. **EXPLORATORY** — answered by the
  fingerprint test on the actual silicon, not by reading
  documentation.
- **Mechanism (framework):** PyTorch's deprecation of `>= 0`
  at activation closes the lower edge of the probability
  contract while leaving the upper edge open, which is
  consistent with patching visible symptoms while leaving
  $P = 1$ structurally reachable. **EXPLORATORY** — the pattern
  is observable; the maintainers' intent is not claimed.
- **Methodology:** preservation of irreplaceable artefacts via
  SHA-locked manifests committed off-machine is research
  methodology, not paranoia, when the substrate around the
  artefacts is being modified faster than the claims about
  them can be re-checked. **DERIVED** as a methodological
  principle from the substrate-drift mechanism in §5A.1–§5A.2.
- **Framing:** the industry and the framework are solving the
  same problem with different methods, constrained by different
  incentive structures. **FRAMING** — hedge applies; the
  framework does not claim to know the industry's intent, only
  to describe the structural pattern of patches-vs-architecture
  that follows from the incentive constraints both sides face.





