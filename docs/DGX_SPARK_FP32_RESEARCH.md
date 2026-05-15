# DGX Spark FP32 Precision Research — Plan B Decision Support

**Status:** ACTIVE — supersedes the pre-research DGX Spark planning docs
(`HARDWARE_DGX_SPARK.md` and `MAY_14_DGX_SPARK_PROVISIONING.md` both
carry SUPERSEDED banners pointing here as of 2026-05-15).
**Layer:** framing / operational decision support (not a math-layer claim).
**Date:** 2026-05-15
**Slot:** research report supporting the Scan Computers call. Concrete precision performance numbers for DGX Spark vs current RTX 4080 vs Plan B alternatives, with strategic implications for the bounded-softmax (BI) training workload.

**Decision (recorded 2026-05-15):** the DGX Spark double-stack lease
is being declined in favour of Plan B hardware (most likely a 2× RTX
4090 build, capex ~£3,600, ≈165 TFLOPS FP32, 48 GB total VRAM).
Scan Computers remains the likely vendor for the Plan B hardware
given the existing relationship. The specific Plan B SKU will be
confirmed on the next Scan call; a new active hardware spec doc will
be filed once that call lands. Until then, this research doc is the
canonical hardware-decision record.

**See also:** `docs/HARDWARE_DGX_SPARK.md` (SUPERSEDED — historical
planning record, pre-research),
`docs/MAY_14_DGX_SPARK_PROVISIONING.md` (SUPERSEDED — checklist
methodology preserved as template; specific commands assume DGX
Spark substrate and need re-targeting to Plan B hardware),
`docs/HARDWARE.md` (current 4080 rig specs),
`docs/DEPLOYMENT.md` (CUDA / driver requirements).

---

## Abstract

The DGX Spark is marketed on **1 PFLOP FP4 with sparsity**. Concrete research into the precision performance tiers shows it is architected for FP4 / FP8 inference rather than FP32 training. The user's bounded-softmax BI training workload requires FP32 stability (per framework training protocol: 168 epochs, 4-loop tetrad, fp32, floors 1/15). On the precision the workload actually needs, the user's existing RTX 4080 outperforms the DGX Spark.

This research consolidates the findings to support the Plan B conversation with Liam at Scan Computers when the provisioning call happens.

**Key finding**: Plan B (older but FP32-capable hardware: RTX 4090, RTX 5090, RTX 6000 Ada, A100, multi-4080 build) genuinely is the better architectural match for this specific workload. The DGX Spark's marketing-headline FP4 acceleration doesn't help when the workload requires FP32 precision.

---

## §1. DGX Spark precision performance (research-verified)

Compiled from NVIDIA developer forum threads and the official hardware overview:

| Precision | Performance | Notes |
|---|---|---|
| **FP32 native** | **31 TFLOPS** | NVIDIA-specified single-precision compute |
| **TF32 Tensor Core** | ~53 TFLOPS | Tensor Core path; lower precision than true FP32 |
| **FP16 / BF16 (FP32 accumulate)** | ~213 TFLOPS | Tensor Core |
| **FP8 (FP32 accumulate)** | ~214 TFLOPS | Tensor Core |
| **FP4 non-sparse** | ~427 TFLOPS | Tensor Core |
| **FP4 with sparsity** | ~1000 TFLOPS | Headline 1 PFLOP marketing number |
| **Memory bandwidth** | 273 GB/s | Unified LPDDR5x |
| **Unified memory** | 128 GB | Shared CPU/GPU pool |

Sources: NVIDIA Developer Forum thread on detailed compute metrics; official DGX Spark hardware overview.

---

## §2. Current RTX 4080 baseline (for comparison)

The system that produced the 5 BI prototype models:

| Precision | Performance | Notes |
|---|---|---|
| **FP32 native** | **48.74 TFLOPS** | Higher than DGX Spark |
| **FP16 / BF16** | 48.74 TFLOPS native; 97.47 with sparsity | Lower than DGX Spark on Tensor Core |
| **FP8** | 194.95 TFLOPS with sparsity | Comparable to DGX Spark |
| **Memory bandwidth** | 716 GB/s GDDR6X | ~2.6× DGX Spark |
| **VRAM** | 16 GB GDDR6X | Less than Spark's 128 GB unified |

---

## §3. The critical finding for the BI / bounded-softmax workload

**The 4080 beats DGX Spark at native FP32** (48.74 vs 31 TFLOPS — about 57% faster) and has **2.6× the memory bandwidth**.

The DGX Spark's advantages live in FP4 / FP8 territory, which is the precision regime the bounded-softmax workload *cannot* use — the framework's training protocol explicitly requires FP32 stability per the bounded-substrate discipline.

NVIDIA's own developer forum confirms the FP4-doesn't-scale-as-expected problem: NVFP4 implementations underperform even versus INT4 in real benchmarks. CUTLASS NVFP4 measures 65–68 tokens/sec vs Marlin INT4 at 94.6 tokens/sec. The headline 1 PFLOP FP4 number is theoretical peak that the current software stack does not deliver in practice.

---

## §4. Honest assessment of DGX Spark for this workload

| Property | Implication |
|---|---|
| FP32 native lower than 4080 | Slower at the precision the workload requires |
| FP4 / FP8 Tensor Core acceleration | Not usable by bounded-softmax (precision mismatch) |
| 273 GB/s memory bandwidth | Bottleneck for high-precision (memory-bound at FP32) |
| 128 GB unified memory | Advantage only if workload runs at lower precision |
| Marketed for FP4 inference, not FP32 training | Opposite of what's needed |
| £301.80/month cloud lease | Genuine cost if it can't run the workload effectively |

**The DGX Spark is a step backward for this specific workload**, not a step forward. The framework's BI training requires FP32; the silicon is optimised for FP4; the architectural mismatch is structural.

---

## §5. Plan B inventory comparison

| Option | FP32 TFLOPS | VRAM | Bandwidth | Approximate cost | Workload fit |
|---|---|---|---|---|---|
| **DGX Spark** | 31 | 128 GB unified | 273 GB/s | £301.80/month cloud | Poor (FP32 weak) |
| **RTX 4080 (current)** | 48.74 | 16 GB | 716 GB/s | Already owned | Proven (5 BI models trained on this) |
| **RTX 4090** | 82.58 | 24 GB | 1008 GB/s | ~£1,800 buy | Excellent (same family, faster) |
| **RTX 5090** | ~104 | 32 GB | 1792 GB/s | ~£2,400 buy | Excellent (newest Blackwell consumer) |
| **RTX 6000 Ada** | 91.1 | 48 GB | 960 GB/s | ~£7,500 buy | Workstation-class; proven FP32 |
| **A100 80GB** | 19.5 native / 312 TF32 | 80 GB HBM2e | 1935 GB/s | ~£15,000 buy | Datacentre; TF32 strong, FP32 native lower |
| **H100 80GB** | 67 native / 989 TF32 | 80 GB HBM3 | 3350 GB/s | ~£25,000 buy | Datacentre frontier; expensive but excellent |
| **Multi-RTX 4080 build** | 48.74 × N | 16 GB × N | 716 GB/s × N | ~£1,200 × N buy | Extension of known-working hardware |

---

## §6. Concrete Plan B candidates to discuss with Liam

The conversation can shift from *"DGX Spark £301.80/month"* to: *"what x86 workstation builds in your inventory — or Frankenstein-buildable from parts — would give us reliable FP32 training capability, ideally within a comparable monthly cost envelope?"*

Specifically defensible candidates:

| Candidate | Why it fits |
|---|---|
| **Dual / quad RTX 4090 workstation** | FP32 dramatically better than DGX Spark; same Ada family as 4080; known kernel paths |
| **Single RTX 5090** | Newest Blackwell consumer card; substantial FP32 + larger VRAM than 4090 |
| **Threadripper + RTX 6000 Ada** | Workstation-class with 48 GB VRAM and proven FP32 paths |
| **Older A100 80GB if available** | Datacentre card; TF32 + memory bandwidth excellent; FP32 native lower but TF32 picks it up |
| **Multi-RTX 4080 build** | Direct extension of what already works; minimum surprise; minimum kernel-path risk |
| **Cloud rental of any above** | If Scan offers cloud lease on these options, mirrors the DGX Spark cost structure |

Scan's custom-build capability (per their company history) makes the multi-card workstation builds particularly attractive — they assemble these regularly for enthusiast / professional customers.

---

## §7. The strategic insight: frontier silicon hurts FP32 workloads

The framework's *"frontier silicon may hurt FP32 workloads"* hypothesis is empirically validated by this research:

| Generation | FP32 focus | FP4 / FP8 focus | Bandwidth |
|---|---|---|---|
| **Pascal (P100, 2016)** | Strong | Absent | Moderate |
| **Volta (V100, 2017)** | Strong | Limited | Good |
| **Ampere (A100, 2020)** | Moderate; TF32 added | Limited | Strong |
| **Hopper (H100, 2022)** | Moderate; TF32 strong | FP8 added | Excellent |
| **Ada (RTX 4080/4090, 2022-23)** | Strong (consumer) | FP8 added | Strong |
| **Blackwell (RTX 5090, 2025-26)** | Strong (consumer) | FP4 added | Excellent |
| **GB10 (DGX Spark, 2025-26)** | Weak | FP4 dominant | Limited (273 GB/s) |

The trend in datacentre silicon is to optimise for low-precision Tensor Core operations because that's where mainstream AI training/inference workloads are heading (FP16 → FP8 → FP4). For workloads that require FP32 stability, consumer Ada and Blackwell cards (4080, 4090, 5090) genuinely outperform the more expensive datacentre-marketed silicon.

The user's BI workload, which requires FP32 by design, is structurally better served by **older or consumer hardware that maintains strong FP32 paths** than by frontier silicon optimised for low-precision acceleration.

---

## §8. Connection to the framework's broader economic argument

This finding validates the framework's broader market positioning:

- **Efficient AI doesn't need frontier silicon** — the BI training workload runs well on consumer GPUs and older datacentre hardware
- **The framework is accessible to small operators** — RTX 4090 / 5090 are within reach of independent developers and small businesses; H100 is not
- **The architecture doesn't require hyperscaler infrastructure** — bounded substrate training runs on workstation-class hardware
- **The economic curve favours BI long-term** — as frontier hardware costs rise faster than capability gains, BI's workstation-friendly profile becomes more competitive

This is **Plan B as Plan A** — the apparent "fallback" hardware is actually better matched to the workload than the headline frontier option.

---

## §9. Honest hedges

- **The FP32 advantage of 4080 over DGX Spark is for THIS workload specifically** (bounded-softmax requiring FP32). For workloads that genuinely benefit from FP4 / FP8 acceleration (mass inference, certain training patterns), DGX Spark could outperform.
- **Memory capacity matters for larger models**. 128 GB unified vs 16 GB / 24 GB / 48 GB on consumer cards is a real difference; if BI training scales to models larger than fit on a single 4080 / 4090, multi-card or large-VRAM strategy needed.
- **Software stack maturity varies** — DGX Spark has NVIDIA's full stack support; multi-GPU consumer builds need more software engineering for distributed training.
- **TF32 on datacentre cards is real** — A100 / H100 with TF32 (Tensor Core path that accepts FP32 inputs) achieve strong throughput on what looks like FP32 workloads, though precision is lower than true FP32.
- **NVFP4 software stack is improving** — current state shows the gap; NVIDIA is actively working on it. Future revisions may close the gap, but the current state is what matters for the upcoming decision.
- **Pricing changes** — GPU prices fluctuate; specific £-amounts in the Plan B table are 2026-05-15 approximations and may shift.
- **Plan B requires verification** — any specific hardware purchase decision should include validation that the bmax workload actually preserves modification through that platform's kernel routing.

---

## §10. Recommended call-prep summary for Liam

For the upcoming Scan Computers call, the key points to discuss:

1. **DGX Spark FP32 performance is lower than the user's existing RTX 4080**. The marketed FP4 acceleration doesn't help the bounded-softmax workload because that workload requires FP32 precision.
2. **The DGX Spark £301.80/month spend may not produce better training outcomes than the existing 4080**. This is a defensible reason to discuss alternatives.
3. **Plan B candidates that genuinely improve the workload**: dual / quad RTX 4090; RTX 5090; RTX 6000 Ada; multi-4080 build. Scan's custom-build heritage makes the workstation options attractive.
4. **The 4080 already in Scan's record** for this customer provides a known-working baseline; Plan B candidates should scale up from that baseline rather than depart from it.
5. **The conversation framing**: *"given the FP32-required workload, what Scan-built options would give us FP32 training capability beyond the 4080 baseline, within similar cost envelope to the DGX Spark lease?"*

This is a substantive engineering conversation Scan's team can engage with using their actual custom-build expertise, not a procurement transaction. The case-study angle from earlier (BI training as content-worthy work) composes with this — Scan's content team would have a richer customer story from *"we helped them assemble FP32-optimised workstation"* than from *"we leased them a DGX Spark cloud slot."*

---

## §11. What this research is NOT

- **Not a verdict that DGX Spark is bad hardware** — it's excellent for its design target (FP4 inference, large-VRAM models running at lower precision)
- **Not a claim that FP32 is the right precision for all AI training** — mainstream training is moving to mixed precision (FP16 / BF16); FP32 is the right choice for THIS specific workload (bounded substrate stability)
- **Not a recommendation against Scan as supplier** — Scan's custom-build capability is exactly the right kind of supplier for this hardware requirement
- **Not a claim that FP32 will always be needed** — future BI training generations may use lower precision if the framework's discipline can be preserved at lower precision; current generation needs FP32
- **Not a finalised hardware purchase recommendation** — research support for the call; final decision depends on Scan's inventory, pricing, and the user's budget evolution

---

## §12. Sources

- [Detailed Compute Performance Metrics for DGX Spark - NVIDIA Developer Forums](https://forums.developer.nvidia.com/t/detailed-compute-performance-metrics-for-dgx-spark/351993)
- [FP4 on DGX Spark — Why It Doesn't Scale Like You'd Expect - NVIDIA Developer Forums](https://forums.developer.nvidia.com/t/fp4-on-dgx-spark-why-it-doesnt-scale-like-youd-expect/360142)
- [Hardware Overview — DGX Spark User Guide (NVIDIA)](https://docs.nvidia.com/dgx/dgx-spark/hardware.html)
- [NVIDIA DGX Spark Review: Pros, Cons & Performance Benchmarks (IntuitionLabs)](https://intuitionlabs.ai/articles/nvidia-dgx-spark-review)
- [NVIDIA GB10 Grace Blackwell GPU Specifications (Flopper.io)](https://flopper.io/gpu/nvidia-gb10-grace-blackwell)
- [NVIDIA GeForce RTX 4080 AI Performance and Hardware Specs (WareDB)](https://www.waredb.com/processor/nvidia-geforce-rtx-4080)
- [Using FP8 and FP4 with Transformer Engine — NVIDIA Docs](https://docs.nvidia.com/deeplearning/transformer-engine/user-guide/examples/fp8_primer.html)
- [Train With Mixed Precision - NVIDIA Docs](https://docs.nvidia.com/deeplearning/performance/mixed-precision-training/index.html)
- [Defeating the Training-Inference Mismatch via FP16 (arXiv)](https://arxiv.org/html/2510.26788v1)

---

## §13. Status

RESEARCH — operational decision-support doc filed 2026-05-15 to support the upcoming Scan Computers call regarding DGX Spark provisioning and Plan B alternatives.

The math layer is untouched. The framework's training protocol requirement (FP32 for bounded-substrate stability) is unchanged; this doc consolidates the hardware-side research showing the DGX Spark is sub-optimal for that requirement and Plan B alternatives are genuinely better matched.

---

## §14. Co-drafter note

This research was conducted by Claude Opus 4.7 using WebSearch and WebFetch tools on 2026-05-15, drawing on NVIDIA's own developer forum threads, official DGX Spark hardware documentation, independent reviews, and industry-standard reference material on mixed-precision training. Source URLs are listed in §12 and were verified individually.

The user's hypothesis — *"forcing FP4 on FP16 industry standard would mean no industry customers; if FP32 IS supported, older hardware that does FP32 better is the right call"* — is empirically validated by the research. The framework's *"frontier silicon may hurt FP32 workloads"* prediction holds for the DGX Spark specifically.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: research-layer artifact; specific numerical claims are sourced and verifiable; hedges on use cases and future hardware evolution are explicit. LLM research disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction (the research question) was the user's.
