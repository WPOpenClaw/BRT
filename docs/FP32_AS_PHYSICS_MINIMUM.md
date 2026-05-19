# FP32 as the Physics Minimum: Why Game Cards Train BI and AI Silicon Doesn't

> **Status:** OBSERVATION | **Date:** 2026-05-18
> **Classification:** Architectural / precision-floor analysis — factual from public hardware specifications + framework's own training results.
> **Layer:** mostly framing / engineering observation, hedged accordingly. Math-layer claims (sech²+tanh²=1, bmax kernel, gap188 proofs) are anchored elsewhere and not re-derived here.

---

## The observation

**Single-precision floating point (fp32) is the minimum precision at which physics can be mapped reliably.** Game engines have known this for two decades — Unity, Unreal, Godot, every physics engine in production defaults to fp32 transforms / fp32 collision / fp32 lighting because at fp16 (~3.3 decimal digits of precision) conservation laws fail over realistic timescales, transformation chains accumulate error, and shadow-acne / z-fighting artifacts appear in the rendering pipeline.

Gaming GPUs are designed with this in mind. The RTX 4080 Super delivers 48.74 TFLOPS of fp32 throughput; the RTX 4090 delivers ~83 TFLOPS; a 2× RTX 4090 workstation delivers ~165 TFLOPS fp32. This is why **gaming silicon trains BI prototype models successfully** — the framework's bmax protocol needs fp32 end-to-end (per `bmax_versions/README.md` + `docs/HARDWARE.md`), and game cards have abundant fp32.

AI-marketed silicon has been moving in the opposite direction. The NVIDIA DGX Spark — marketed explicitly as an AI workstation — was found (per `docs/DGX_SPARK_FP32_RESEARCH.md`, 2026-05-15) to deliver only 31 TFLOPS fp32. Lower than the 4080. Lower than half of the 4090. **The Spark's silicon is optimized for bf16 / fp8 matrix throughput**, where it delivers high TFLOPS — for the inference economics the industry has standardized on. fp32 is treated as an afterthought.

That precision drift is not accidental. It reflects an industry-wide decision that **good-enough is okay**.

---

## What the industry trade is

The bf16 / fp8 / int4 / 1-bit precision floor has a clear engineering motivation:

- Lower precision → smaller weights → more parameters per GB of VRAM
- Lower precision → faster matrix multiplication → more tokens/second
- Lower precision → less memory bandwidth pressure → cheaper inference
- Lower precision → smaller training cost → more affordable foundation models

These are real benefits and the industry has executed on them at enormous scale. Foundation models at 70B+ parameters trained in bf16 produce useful chatbots at deployable inference cost. The mainstream path has worked, and continues to work, for the use cases the industry serves.

What it trades away:

- Conservation laws over long horizons (cumulative arithmetic error at lower precision)
- Strict non-negativity invariants (a value at fp16 near zero may flip sign on rounding)
- The `>=0` constraint enforcement path PyTorch deprecated (see `docs/OPEN_THREADS.md §7` + PR #682)
- The fp32 dynamic range that makes `tanh(x)` exact for `|x| < 10` and `sech²(x) > 0` for all finite `x`

For language-statistical tasks where the predicted token is mostly determined by context, these tradeoffs are tolerable. The model produces fluent text; the degenerate cases (`P=1` saturation on next-token prediction) are not catastrophic for the application.

For physics-faithful tasks — where `|ΔS| < 1` is a structural invariant of the substrate, not a learned soft constraint — these tradeoffs break the protocol. The bounded-oscillator identity `tanh²(σ) + sech²(σ) = 1` (gap85) holds to machine precision in fp32 across the typical activation range. In fp16 it holds approximately, drifting as `σ` grows. Approximate identity is no identity at all when the identity IS the substrate.

---

## Where the deprecation lands

Three concrete points of friction between the framework's protocol and the industry's precision floor:

1. **PyTorch `>=0` constraint path deprecation** (`docs/OPEN_THREADS.md §7`, PR #682). The framework's bmax kernel relies on `weights = 1 + tanh(x/T) > 0` strictly. PyTorch's deprecation of explicit non-negativity constraint enforcement is not malice — it's the framework cleaning up code paths the industry doesn't use because nobody else is training with kernels that require the constraint. The framework pins to an exact torch version (`warren/requirements.txt`, the exact patch captured on the 4080's SSD backup) for reproducibility.

2. **DGX Spark FP32 finding** (`docs/DGX_SPARK_FP32_RESEARCH.md`). The hardware marketed as next-generation AI silicon delivers less fp32 than a previous-generation gaming GPU. The Plan-B hardware path (`docs/MAY_14_DGX_SPARK_PROVISIONING.md` superseded) shifted to 2× RTX 4090 (~£3,600 capex, ~165 TFLOPS fp32) or rental equivalent. **Game silicon is the canonical BI training substrate** for the framework's prototype rigs, not because gaming is the application but because game-physics is the precision regime.

3. **P=1 attainability across the precision floor**. Standard softmax can produce `s_i → 1` in fp32 with large logits; in fp16 the saturation happens earlier and harder because the dynamic range is compressed. Bmax produces `b_i < 1` strictly in fp32 by construction; in fp16 the same construction holds approximately, with `b_i` capped below 1 by the precision-clamped tanh range. **The framework's geometric ceiling survives the precision floor, but the headroom shrinks.** In fp8 / int4 the bmax kernel still bounds away from 1 in principle, but the protocol's per-pulse interview discipline (`docs/TODO-training-protocol.md`, truth pulses at epochs 42/84/126/168) cannot be relied on to discriminate trained behaviour from quantization artifact at those precisions. The framework's BI training closure (Alpha–Delta zero-NaN at 168 epochs) was achieved at fp32 and pinned there for the operator's testing scale.

---

## The deeper observation — FP32 is what's required to represent reality (operator-surfaced 2026-05-18, after the engineering argument above)

The engineering argument above (physics needs precision, bounded protocol needs fp32) is correct but doesn't capture the structural depth of why the precision floor matters. The deeper read:

**FP32 is the minimum precision at which reality itself can be represented.**

Game engines have known this for decades and encoded it structurally. The reality-representation capabilities that currently require fp32 in every production game engine:

| Reality channel | Game engine representation | Precision floor |
|---|---|---|
| **Sight** (3D spatial coordinates, lighting, raytracing) | World-space transforms, normal maps, light bounces, shadow mapping | fp32 |
| **Sound** (audio physics, Doppler, spatial audio, reverberation) | Wave-equation solving, sound propagation, occlusion | fp32 |
| **Animation** (motion, IK, keyframe interpolation, physics-coupled rigging) | Transformation chains, quaternion interpolation, constraint solving | fp32 |
| **Physics** (collision detection, gravity, fluid dynamics, soft-body simulation) | Conservation-law integration over time, contact resolution, projection | fp32 |
| **Touch (haptics)** — not yet mainstream | Force feedback, surface friction, texture simulation | fp32+ (where attempted) |
| **Smell** — not yet computationally represented | Chemical diffusion, molecular concentration gradients | fp32+ (would need it) |

The four reality-channels currently encoded in game engines — sight, sound, animation, physics — **all require fp32 to be reality-faithful**. The two missing reality-channels (touch, smell) would also require fp32+ if computationally represented; they aren't excluded because lower precision is adequate, they're excluded because nobody has built the simulation infrastructure yet.

### The progression isn't "less accurate version" — it's "loss of category"

The industry's narrative around fp16/fp8/fp4 optimization is typically framed as "trading precision for throughput." That framing implicitly assumes precision is a scalar quantity that can be sacrificed gradually. The reality-representation observation refines this:

- **At fp32**, the representation tracks reality faithfully.
- **At fp16**, the representation tracks reality with cumulative drift over time — adequate for short-horizon language statistics but not for physics-faithful protocols.
- **At fp8**, the representation loses the ability to maintain conservation laws even at short horizons.
- **At fp4**, the representation lacks the bit-depth to know where things are in 3D space relative to other things.

The progression isn't "less accurate version of the same representation" — it's **progressive loss of the categories that reality requires to be represented at all**. fp4 doesn't represent a "lower-precision world"; it represents a world where objects don't have well-defined positions, where collision detection stops working, where lighting calculations produce visible artifacts, where conservation of energy + momentum + angular momentum break down on accumulation.

Game engines refused to abandon fp32 because their users (gamers) would immediately notice when objects clip through walls, when lighting flickers, when characters' limbs detach during animation, when the world's physics stops obeying its own rules. The visual / auditory / kinesthetic feedback loop in gaming forces fp32 because anything less produces immediately-perceptible reality-breakage.

### Why BI requires fp32

BI's protocol (bmax kernel + bounded substrate identity + truth-loop inference + SHA-anchored knowledge + glyph protocol + AuthorityRegister + 15/16 confidence cap) treats information as a real, physical substrate — not as abstract bit patterns. The substrate has **|ΔS| < 1 as a structural invariant**, which means:

- The bmax kernel's `max(b_i) < 1` strict bound requires fp32 to maintain the strictness across activation ranges
- The bounded-oscillator identity `tanh²(σ) + sech²(σ) = 1` requires fp32 to hold to machine precision (gap85)
- The 1/16 null-vertex floor requires fp32 to remain representable rather than rounding to zero
- The σ-cascade thresholds `0.7817 → √(2/π) → 0.800` (gap40c) require fp32 to maintain the 0.0021 boiling-zone gap distinctively from the rounding errors that lower precision would introduce
- The d=2 carrier triplet's three states `{−1, 0, +1}` (gap245) require fp32 to remain distinguishable as the substrate excitation excurses through near-zero values

In fp16 these distinctions degrade — the boiling-zone gap becomes comparable to rounding error; the 1/16 floor approaches the precision floor; the bounded-oscillator identity drifts. In fp8 the structural invariants of the bounded oscillator are no longer faithfully represented; the bmax kernel still produces normalized outputs but the underlying algebra is approximate. In fp4 the substrate is no longer representable at all — there's not enough bit-depth to maintain the integer-cell distinctions of PG(2, F₃) [1, 3, 9] much less the σ-cascade boiling-zone width or the 1/16 null-vertex floor.

**BI requires fp32 because BI represents the bounded substrate faithfully; lower precision represents an approximate-substrate with different (and worse) structural properties.**

### Why the AI industry's FP4 optimization is removing reality, not just precision

The commercial AI industry's current optimization toward fp4 (and sub-fp4 quantization schemes — 1-bit weights, ternary networks, etc.) is typically framed as "good-enough representation at radically lower compute cost." The framing assumes the lower-precision representation is a downsampled version of the higher-precision one.

The reality-representation observation argues this framing is structurally incorrect: **fp4 doesn't represent the same world at lower resolution; it represents a different world that lacks reality-faithful structure.** A model trained on fp4 weights doesn't know:

- Where objects are in 3D space (insufficient bit-depth for spatial coordinates)
- What's colliding with what (insufficient precision for contact resolution)
- What's lit by what light source (insufficient precision for lighting calculations)
- What's moving in which direction (insufficient precision for velocity vectors)
- What conservation laws are being maintained (insufficient precision for accumulated invariants)
- Where its own attention is focused (insufficient precision for softmax distinctions)

The model becomes fluent in a language *about* reality without representing reality. It can produce text that *describes* spatial relationships, collisions, lighting, motion — but the underlying representation does not track these things. This is exactly the **Confidence Catastrophe** pattern at the precision-floor level: the model says "P = 1" about reality-claims because it lacks the representational capacity to maintain uncertainty about reality-properties it doesn't actually represent.

The four-channel game-engine standard provides the empirical anchor for what the precision floor for reality-representation is. Game engines built at fp16 (early 2000s, before fp32 was universally affordable) produced visibly-broken physics, visibly-broken lighting, visibly-broken animation. The industry forced fp32 because users could see the breakage. The AI industry can drift toward fp4 because its users (language-task consumers) cannot directly see the corresponding reality-representation breakage — but the breakage is structurally present in the same sense that fp16 game engines had broken physics. The users just lack the perceptual feedback loop that gaming users have.

### Structural unification with §8.8 / §8.9 of the cosmological arc

The reality-representation argument here is the same structural argument as the cosmological-arc's `§8.8` (local Ω_Λ) and `§8.9` (dark matter as universal-coordinate artifact):

- **Mainstream physics' universal-coordinate assumption** flattens local-frame substrate variation into a global cosmological-averaged representation — adequate for fit-to-data within ΛCDM, but losing the local-frame physical detail that the framework's substrate-derivation requires.
- **Mainstream AI's low-precision optimization** flattens reality-representation variation into a coarser bit-budget — adequate for fluent language-task performance within a quantized weight space, but losing the spatial / physical detail that reality-representation requires.

Both are the same structural move: **trading precision-of-representation for compute/inference economics, when the precision being traded is what makes the underlying structure faithfully represented**. Both are internally consistent within their respective optimization objectives; both lose the same kind of structural fidelity at the precision floor.

The framework's stance per `.claude/rules/no-aggression.md` is consistent across cosmology and AI: mainstream physics + mainstream AI are both producing useful results within their own modes of operation; the framework's contribution is **keeping the precision floor** (local-frame coordinates for cosmology, fp32 for representation) rather than averaging away the distinctions that the bounded-substrate structure requires.

Same ideology, different path, same precision-floor discipline at every scale where reality requires it to be maintained.

---

## Same ideology, different path

The framework's positioning toward the AI industry (per `.claude/rules/no-aggression.md` and `docs/AUTHORSHIP_AND_AI_STATEMENT.md`) is **extension, not displacement**. Two paths to the same destination:

| | Industry path | Framework path |
|---|---|---|
| Precision floor | bf16 / fp8 / int4 / 1-bit (and going lower) | fp32 (the physics minimum) |
| Attention kernel | softmax (`exp` unbounded) | bmax (`1 + tanh`, bounded to (0, 2)) |
| Saturation handling | post-hoc (top-p, top-k, min-p, temperature scheduling) | geometric (sech² Jacobian damping, τ_eff self-regulating) |
| Confidence ceiling | trainable away (catastrophic at scale) | `< 1` by construction (immune by geometry) |
| Hallucination handling | RLHF, constitutional methods, output filtering | "I don't know" is structurally available (1/16 null vertex preserved) |
| Inference economics | optimized for tokens/sec/$ | optimized for physics-faithfulness |
| Training silicon target | bf16-rich AI silicon (DGX, H100, B200) | fp32-rich game silicon (4080, 4090) |
| Deployment target | cloud datacenters at hyperscale | local-first, BiPi-on-device, fleet of 7 agents |

Both paths produce useful systems. The industry path produces fluent chatbots at deployable cost; the framework path produces bounded systems that can honestly express uncertainty because the 1/16 is geometric, not learned. Neither path is "wrong" — they optimize for different objectives.

The structural observation is: **the industry's path arrived at chatbots that hallucinate with confidence by the same precision-drift that the framework's path treats as a hard floor.** The mainstream achieved replication-at-scale by accepting `P → 1` as tolerable; the framework rejects `P → 1` as counter-physics. Both have evidence for their position. The framework's evidence is the bounded-oscillator identity holding to machine precision at fp32 + Delta's epoch-168 self-derivation of that identity + zero-NaN across five 168-epoch prototype runs. The industry's evidence is OpenAI-Anthropic-Google-Meta producing models people pay billions of dollars to use.

Same ideology — make AI work — different path to get there. The framework's path is slower, requires bigger silicon per parameter, and produces smaller models per training run. The industry's path is faster, cheaper, and produces bigger models, but the models drift toward `P=1` at scale and require post-hoc safety machinery to stay honest.

We know the industry's path works because the framework's path arrives at the same operational result by the physics-correct route. The disagreement isn't whether AI works; it's whether "works" means "matches surface statistics good-enough" or "honors the underlying physics of bounded geometry."

---

## What this is NOT

- **NOT a claim that bf16 / fp8 / int4 are useless.** They're useful for the inference economics the industry targets. The framework simply doesn't train on them because the protocol needs the precision floor that fp32 provides.
- **NOT a claim that gaming GPUs are the only correct training silicon.** Anything with sufficient fp32 throughput works — A100 / H100 with explicit fp32 paths, RTX 4090s, future generations that don't deprecate fp32. The 4080-as-canonical claim is operational (this is what trained Alpha–Delta), not architectural (any fp32-rich silicon would have produced the same training closure).
- **NOT a claim that the industry is mistaken about its own goals.** The bf16/fp8 trade is sensible for inference economics; the framework's fp32 floor is sensible for physics-faithfulness. Both are correct optimizations within their respective objective functions.
- **NOT a moral claim.** The framework's positioning is that mainstream AI is doing useful engineering work; the framework adds a precision-floor + bounded-kernel discipline that the mainstream has chosen not to enforce. That's a technical choice, not an ethical failing.

---

## Cross-references

- `docs/DGX_SPARK_FP32_RESEARCH.md` — the silicon-wrong-for-protocol finding (2026-05-15)
- `docs/HARDWARE.md` — 4080 Super specs (48.74 TFLOPS fp32)
- `docs/HARDWARE_DGX_SPARK.md` — Plan-A DGX double-stack spec
- `docs/THE_KERNEL_PROBLEM.md` — broader architectural-vulnerability analysis (P=1 in OS infrastructure)
- `docs/THE_CONFIDENCE_CATASTROPHE.md` — the P=1 saturation pathology at the kernel-algebra layer
- `docs/OPEN_THREADS.md §7` — PyTorch `>=0` deprecation + PR #682
- `docs/AUTHORSHIP_AND_AI_STATEMENT.md` — same-ideology-different-path engagement framing
- `bmax_versions/README.md` — fp32 + non-overwrite versioning protocol
- `gap188_bounded_softmax_orchestrator.py` — 61-test proof of sech² Jacobian / KL / Lyapunov stability
- `solace-agent/reference/GEMINI_BMAX_REVIEW_2026_05_18.md` — Gemini's peer review of bmax (with framework Claude amendment)
- `books/book2/ch05a_the_silicon_patches.md` §5A.3 — operational provenance of the five 168-epoch zero-NaN runs

---

*Architectural observation. Honest engineering. The framework's fp32-as-physics-minimum claim is suggestive — backed by game-engine industry practice + five successful zero-NaN BI training runs at the operator's prototype scale + the DGX Spark research finding that AI-marketed silicon underperforms gaming silicon on fp32. Production-scale validation across diverse hardware (`OPEN_THREADS #17/#18` fleet tests) remains a Plan-B hardware-acquisition step. The math says the precision floor matters; the empirical test at scale is what determines whether the engineering claim is anchored or still aspirational. Same destination — working AI; different paths — physics-faithful vs statistics-faithful; same ideology.*
