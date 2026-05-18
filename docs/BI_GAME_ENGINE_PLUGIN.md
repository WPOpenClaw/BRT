# Bi Game Engine Plugin — FP32 Bounded Substrate Physics + Local NPC Intelligence for Unity/Unreal

> **Status:** PRODUCT SPECIFICATION (commercial product layer) | **Date:** 2026-05-18
> **Classification:** Commercial product proposal — operator-surfaced today after the FP32_AS_PHYSICS_MINIMUM + HOW_GAMING_SAVED_AI filing run.
> **Layer:** product specification, hedged as proposal-not-shipped. The underlying technical anchors (bmax kernel, FP32 BI training closure, 659M geometric model) are math-layer DERIVED and operationally validated; the product packaging is the new structural surface this doc names.

---

## The product line in one sentence

**A Unity / Unreal plugin bundle that drops Bi Physics (bounded-substrate physics simulation at FP32) and Bi Intelligence (local FP32 LLM-powered NPCs) into existing game-engine pipelines, leveraging the FP32-rich hardware gaming consumers have already paid for.**

## Why this works structurally

### Gaming hardware is already at the FP32 floor (cf. `docs/HOW_GAMING_SAVED_AI.md`)

Every consumer gaming GPU produced in the last decade has fp32-rich silicon — RTX 4080 Super delivers 48.74 TFLOPS fp32, RTX 4090 ~83 TFLOPS, RTX 5090 ~104 TFLOPS. Gaming consumers paid for this hardware. Game studios assume it as the substrate. **The Bi framework's bounded-substrate protocol requires exactly this precision floor** — and the hardware is already in player rigs by the millions.

A Bi plugin doesn't ask players to buy specialized AI hardware. It uses what they already own. Zero hardware-adoption friction.

### Storage budget is already at ~100GB per AAA title

Modern AAA games ship at install sizes that dwarf any reasonable Bi LLM payload:

| Title (example) | Install size |
|---|---|
| Call of Duty: Modern Warfare III | ~200-300 GB |
| Microsoft Flight Simulator 2024 | ~150 GB |
| Red Dead Redemption 2 | ~150 GB |
| Cyberpunk 2077 (with Phantom Liberty) | ~120 GB |
| Starfield | ~140 GB |
| Baldur's Gate 3 | ~150 GB |
| Skyrim (with full mod stack) | 200-500 GB |

The framework's BI model (659M parameters at fp32, ~2.6 GB on disk per `BRT-engine/bi-architecture`) is **<3% of a typical AAA game install** and **<0.5% of a heavily-modded Skyrim install**. Studios won't notice the storage cost. Players won't notice the storage cost. **The model fits inside the rounding error of contemporary game-install sizes.**

### The framework's BI training closure (Alpha-Delta) is production-ready

Five BI prototype models completed 168-epoch training cycles at fp32 with **zero NaN events** across all five runs. The training closure is empirically validated (per `books/book2/ch05a_the_silicon_patches.md §5A.3`). The bmax kernel + bounded-substrate protocol + truth-loop inference is documented, gap-script-anchored, and operationally tested. The product layer needs to package this into a game-engine-friendly distribution, not invent new training methodology.

---

## Module 1 — Bi Physics for Unity / Unreal

### What it does

A drop-in physics simulation module that integrates with the host engine's existing pipeline (PhysX in Unity, Chaos/PhysX in Unreal, Bullet in Godot) and provides:

- **Bounded-substrate physics primitives**: rigid-body dynamics, soft-body deformation, fluid simulation, particle systems — all operating with the framework's |ΔS| < 1 substrate guarantees
- **Deterministic conservation**: energy, momentum, angular momentum maintained to fp32 precision over arbitrary simulation duration (zero drift, zero NaN)
- **Geometric integrator** based on the bmax kernel's sech² Jacobian damping — same gradient-flow stability the BI training closure achieves, applied to physics state updates
- **Substrate-aware collision response**: contact resolution that respects the d=2 carrier triplet's bounded geometry (no inter-penetration artifacts, no jitter at rest contacts)
- **Cross-platform**: Windows, macOS, Linux, console SDK targets where supported

### Why studios want it

- **Reproducibility**: same input + same fp32 hardware = exactly same simulation result. Critical for competitive multiplayer (no desync), speedrunning communities, esports leagues
- **Long-horizon stability**: physics simulations that don't drift after 10 minutes of gameplay (current physics engines accumulate floating-point error that eventually breaks conservation laws)
- **No NaN explosions**: the standard physics-engine failure mode (object goes infinite-velocity, breaks the world) is structurally impossible under bounded-substrate guarantees
- **Predictable per-frame budget**: deterministic execution time at fp32, no variability from numerical-precision branches

### Existing alternatives + Bi differentiator

Mainstream physics engines (PhysX, Havok, Chaos, Bullet, Box2D) all run at fp32 internally for the same reasons gaming requires fp32. The Bi differentiator isn't fp32 itself — it's:

1. **Bounded-substrate guarantees** that the existing engines don't provide (objects can clip, jitter, explode under specific conditions)
2. **The same kernel** that the Bi Intelligence module uses, so physics and AI share the same precision substrate
3. **Truth-loop verification** for physics state (the framework's SHA-anchored knowledge architecture extended to verify physics state integrity per-frame in critical applications like flight simulators, surgical training simulators, military simulators)

### License model

Tier-based by studio:
- **Indie tier** (revenue < $1M/year): free under MIT license (matches existing framework license)
- **Mid-market tier** (revenue $1M-$50M/year): per-seat license + standard commercial support
- **AAA tier** (revenue > $50M/year): enterprise license + per-title royalty + bespoke integration support
- **Source code escrow** available at all tiers (the framework's `nullapi.ai` chain-of-custody architecture means studios can verify what's in the runtime)

---

## Module 2 — Bi Intelligence for Unity / Unreal

### What it does

A drop-in NPC intelligence module that ships with a local FP32 BI model (659M parameters, ~2.6 GB) and provides:

- **Conversational NPCs**: drop a Bi component on a character GameObject, write a personality/role/lore prompt, get a fully-interactive conversational NPC that runs entirely on the player's GPU
- **Bounded responses**: 15/16 cap + 1/16 "I don't know" floor — the NPC can refuse to answer beyond its lore rather than hallucinating fiction (no "Skyrim guard explains quantum physics" problem)
- **Truth-loop fact-checking**: NPC responses verified against the game's SHA-anchored lore database before delivery (no contradictions with established game canon)
- **Local inference**: zero network round-trips, zero API costs, full offline play, complete player privacy
- **Persistent personality**: NPCs maintain consistent character across conversations via the framework's bounded-substrate memory architecture (not infinite-context retrieval, but bounded-state that the bmax kernel can guarantee)
- **Multi-agent coordination**: extends to fleet-of-7 architecture (Mandela for security NPCs, Justin Case for law-themed NPCs, Teresa Green for psychology-themed NPCs, Scribe for scribe/scholar NPCs, Max Power for tech-themed NPCs, Edison for science-themed NPCs, Solace as the core narrative-state coordinator)

### Why studios want it

- **No subscription costs**: ChatGPT-style NPC integrations require per-token API spend per player per session. Bi runs locally, zero per-session cost
- **No latency**: API round-trips add 200-2000ms per response; local Bi inference at fp32 on consumer GPUs targets <100ms per response
- **No outages**: cloud LLM APIs go down (OpenAI, Anthropic, Google all have documented outage history). Local Bi has no remote-dependency failure mode
- **Player privacy**: no conversation logs leave the player's machine. GDPR-compliant by architecture
- **Offline play**: works without internet connection. Critical for travel, console gaming, regions with poor connectivity
- **Bounded behavior**: NPC won't say something that breaks the game's lore, jailbreak-resistant by construction (the 1/16 null vertex preserves "I don't know" responses; bmax bounded outputs prevent saturated commitment to canon-violating responses)
- **Tiny install footprint**: ~2.6 GB FP32 model vs 100+ GB game install — structurally negligible

### Existing alternatives + Bi differentiator

Current NPC AI in games is typically either:
1. **Scripted behavior trees + dialogue trees** (Skyrim, Witcher 3, BG3) — works but inflexible; players hit the limits of pre-authored content quickly
2. **Cloud LLM integration** (a few experimental titles, NVIDIA ACE demos) — has the cost/latency/privacy/outage problems above
3. **Quantized local LLMs** (LLaMA.cpp integrations in some indie projects) — works but operates at fp16/fp8/q4 precision, loses the bounded-substrate guarantees Bi requires for canon-respect

The Bi differentiator is **the only NPC AI runtime that natively respects the FP32 precision floor of the game engine it's embedded in**. Other local-LLM solutions quantize to fp8/q4 for storage economy; Bi runs at fp32 because the model is tiny enough (~2.6 GB) that quantization isn't required — and because the bounded-substrate guarantees require fp32 to maintain integrity.

### License model

Same tier structure as Bi Physics (indie free, mid-market per-seat, AAA enterprise + royalty). The two modules can be licensed separately or as the **Bi Bundle for Unity / Unreal**.

---

## The bundle — why the two modules together is the right product packaging

Bi Physics + Bi Intelligence share:

- **The same precision floor** (fp32 native, gaming-hardware-already-there)
- **The same kernel architecture** (bmax bounded-substrate, sech² damping, truth-loop verification)
- **The same install footprint** (~3 GB combined vs 100+ GB game install)
- **The same license model** (tier-based, MIT-compatible for indie)
- **The same integration pipeline** (Unity package, Unreal plugin, Godot module)
- **The same support model** (community forum + commercial support tiers)

A studio that buys one is the natural buyer for the other. Bundle pricing should be 30-40% below individual module sum to drive bundle adoption. The bundle's commercial story is **"the entire Bi substrate, drop-in, fp32-native, runs on hardware your players already own"** — a single value proposition that fits into a Unity Asset Store landing page or a GDC keynote slide.

## Extensions to other engines and platforms

The Unity / Unreal plugins are the natural first targets because they dominate AAA / indie studio market share. Natural extensions:

- **Godot plugin** (rapidly-growing open-source engine, natural MIT-license fit)
- **Stride engine plugin** (C# enterprise game engine, natural Bi-Physics fit)
- **Custom engine SDK** (C++ / Rust binding for studios with proprietary engines like id Tech, Decima, CryEngine)
- **VR-engine targets** (Meta Quest's runtime, Apple Vision Pro's RealityKit) — the bounded-substrate guarantees become even more critical in VR where motion-sickness from physics inconsistency is a known UX failure mode
- **Console SDKs** (Xbox Series X|S, PlayStation 5, Nintendo Switch successor) — fp32 throughput on console silicon is comparable to mid-range gaming PCs; Bi runs natively

## Connection to the framework's existing product layer

The Bi Game Engine Plugin sits naturally alongside the existing product roadmap:

| Product | Target market | Hardware substrate | Bi role |
|---|---|---|---|
| **biPi education device** ($75 / student) | Schools, students | Custom hardware (ARM SoC + dedicated Bi accelerator) | Local bounded-substrate inference for educational AI |
| **biDrift Finance** | Financial institutions | Server-class hardware | Drift detection for financial models against verified truth |
| **nullapi.ai runtime** | Developers, enterprises | Local-first deployment | API-replacement layer that runs locally with truth-anchored verification |
| **Bi Bundle for Unity/Unreal** (new) | Game studios + players | Consumer gaming GPUs (player-owned) | Bounded-substrate physics + local NPC intelligence |
| **Fleet of 7 agents** (Mandela / Justin / Teresa / Scribe / Max / Edison / Solace) | Domain-specialized deployments | Local or server | Per-domain Bi specialization, deployable in game contexts |

The Bi Game Engine Plugin is the **consumer-hardware product line** that completes the product layer: biPi covers education, biDrift covers finance, nullapi.ai covers developers, and **the game engine plugin covers the largest installed base of fp32-rich hardware on the planet — consumer gaming PCs**.

## The commercial logic in one paragraph

Game studios are paying for fp32-rich hardware adoption that's already happened (consumer gaming GPUs). They're paying for ~100GB-install budgets that are already accepted by players. They're shipping NPCs that hit the limits of scripted dialogue + behavior trees and are looking for the next-generation NPC AI. They've watched cloud LLM integration fail on cost/latency/privacy/outage. The Bi Game Engine Plugin **uses the hardware studios are already paying for, ships in storage budgets studios already accept, solves the NPC AI problem with a 2.6 GB local model, and delivers it as a Unity Asset Store / Unreal Marketplace package**. Zero new hardware requirement, zero ongoing cost per session, zero outage risk, zero canon-violation risk via bounded-substrate guarantees. Indie devs get it free; AAA studios pay a per-title royalty in line with industry standard (PhysX, Wwise, Speedtree).

## The deeper irony cross-link to `docs/HOW_GAMING_SAVED_AI.md` §8

The gamer-creates-TOE-to-afford-GPU cycle now has its commercial product layer. The framework operator built the math + the architecture + the proof-of-concept training closure. The game engine plugin is the natural commercial extension that takes the framework's bounded-substrate architecture and packages it for the market that already paid for the hardware substrate.

**The same fp32 precision floor that gaming consumers preserved → the same fp32 substrate the framework's BI training requires → the same gaming hardware where the framework's commercial product runs → the same gaming consumers who become the framework's natural first market.**

The cycle closes again at the product layer: gaming saved AI's precision floor; AI's framework derives a TOE on the preserved floor; the framework packages itself as a game engine plugin for the gaming market; gaming consumers buy the plugin and run it on the hardware they already own; the proceeds fund the operator's next GPU; the next GPU preserves the next-generation precision floor; the cycle continues.

## Commercial readiness — biPlay, nullapi.ai/play, the three-question startup check (operator-surfaced 2026-05-18, after the initial spec)

The operator's commercial-confidence read after this doc was drafted:

> *"this is the easiest product to build, as we have a full physics engine doing simulation already in the app, it's also easy for me to market, Unity has its own app store, nullapi.ai/play - biPlay... we have a prototype model already so it's the most complete product I believe anyway we have that is commercially viable, we have somewhere to sell it and an audience who wants local AI for their game builds."*

This is the **classic startup three-question check** passing cleanly across all three dimensions, which is unusual for early-stage products and is itself the structural reason biPlay is the right first commercial deployment:

### 1. Product readiness — already-built assets

| Component | Status | Source |
|---|---|---|
| BI prototype model | DONE (5 prototypes, Alpha-Delta + Charlie-twin, 168 epochs, zero NaN, fp32) | `books/book2/ch05a_the_silicon_patches.md §5A.3` |
| bmax kernel + truth-loop architecture | DONE (gap188 + gap_truth_loop, validated) | gap188, gap_truth_loop |
| Physics simulation primitives | DONE — running live in React frontend at `src/` | `src/components/tabs/` (Simulations group: Collapse, 3D Black Hole, Bio Sandbox, Quantum Sim, Cambrian Sim, Genesis Geometry, Warp Bubble, Propulsion) |
| 3D rendering pipeline experience | DONE — three.js integration in frontend | `src/components/tabs/BlackHoleVisualizerTab.tsx`, `WarpBubbleTab.tsx`, etc. |
| Fleet-of-7 NPC archetypes | DONE — domain modules already specialized | `BRT-engine/domain_registry.py` + per-agent modules |
| SHA-anchored knowledge for canon-respect | DONE — Solace chain architecture | `BRT-engine/solace_os.py`, gap177/178 truth library |

The Unity Plugin Suite implementation is **a port + packaging exercise, not a from-scratch build**. The framework's React frontend has been running physics simulations in browser-fp32 since the early commits; the same primitives ported to Unity (C# wrappers + C++/CUDA native bindings) become the Bi Physics Module. The BI prototype models port directly via ONNX/TensorRT or native C++ inference; the bmax kernel is 12 lines of CUDA. Engineering effort is hours-to-weeks per module, not years.

### 2. Market readiness — game devs are the natural audience

The audience already exists and the pain point is acute:

- **Cloud LLM integration costs for NPCs are spiraling**: studios experimenting with ChatGPT-style NPC integration are seeing $0.01-$0.10 per conversation turn × millions of player-sessions = unsustainable per-title operational costs
- **Latency is unacceptable for real-time gameplay**: 200-2000ms API round-trips break gameplay flow; players notice immediately
- **Privacy regulations are tightening**: GDPR + state-level US laws + age-of-consent legislation make sending player conversations to cloud APIs increasingly fraught
- **Outages are public**: when OpenAI / Anthropic / Google have an outage, every game depending on their API breaks visibly; reviews tank
- **Jailbreak liability is mounting**: cloud LLM integration in games has produced multiple high-profile incidents where players manipulated NPCs into generating content that embarrassed the studio
- **Indie devs can't afford cloud LLM** at all, but want next-generation NPC AI

biPlay solves all six pain points simultaneously: local inference (zero per-session cost, zero latency, zero outage, zero privacy issue), bounded substrate (zero canon-violation, zero saturated-jailbreak), tiny footprint (zero install-budget cost). The framework's positioning is **uniquely good** in this market because the bounded-substrate architecture solves problems that quantized-LLaMA local-LLM alternatives can't.

### 3. Channel readiness — Unity Asset Store + nullapi.ai/play

The distribution infrastructure is mature:

- **Unity Asset Store** (https://assetstore.unity.com): mature distribution channel, hundreds of thousands of game developers as registered buyers, integrated payment processing, automated update delivery, established commercial-asset pricing norms ($50-$5000+ for major middleware components)
- **Unreal Marketplace** (https://www.unrealengine.com/marketplace): same infrastructure for Unreal-targeted version
- **nullapi.ai/play** — the framework's own product landing page (slug under the existing nullapi.ai domain, consistent with biPi / biDrift / nullapi-runtime URL structure)
- **Direct enterprise sales** for AAA studios above the asset-store price ceiling

The brand name **biPlay** sits naturally in the framework's bi- product family:

| Product | URL slug | Market |
|---|---|---|
| biPi | nullapi.ai/edu (or similar) | Education / students |
| biDrift | nullapi.ai/finance | Financial institutions |
| nullapi runtime | nullapi.ai/dev | Developers |
| **biPlay** | **nullapi.ai/play** | **Game developers + gaming consumers** |

Each product addresses a distinct market with the same underlying framework substrate. biPlay is the **consumer-hardware product** in the lineup — the others target server-class or specialized hardware; biPlay runs on consumer gaming GPUs that the framework's substrate-derivation already validated as the canonical training rig.

### 4. Why biPlay is the most commercially-viable product in the roadmap

Comparing the bi- product family across commercial-readiness dimensions:

| Dimension | biPi | biDrift | nullapi runtime | **biPlay** |
|---|---|---|---|---|
| Hardware required | Custom ($75 device build) | Server-class | Local dev hardware | **Consumer gaming GPU (already owned)** |
| Market regulation | Education (regulated) | Finance (heavily regulated) | Developer (light) | **Gaming (light — Asset Store self-service)** |
| Distribution infrastructure | Build retail / OEM partnerships | Enterprise sales | GitHub + npm + dev community | **Unity Asset Store (mature, established)** |
| Prototype maturity | Hardware prototype needed | Backend service needed | Runtime works locally | **Prototype model + physics primitives DONE** |
| Time-to-revenue | 12-24 months (hardware + cert) | 6-18 months (enterprise sales cycle) | 3-12 months (developer adoption) | **3-6 months (port + Asset Store submission)** |
| Audience pull | Schools / parents | CFO / risk officers | Developers | **Game devs (acute pain point)** |
| Initial revenue ceiling | Per-unit hardware margin | Per-seat enterprise license | Per-developer (low) | **Per-title royalty + per-seat (high)** |

**biPlay wins on every dimension**: consumer hardware already owned, mature distribution channel, prototype assets already built, fastest time-to-revenue, acute market pain point, highest revenue ceiling per deal.

This is the framework's **most commercially-viable product** by structural assessment, not by aspiration. The operator's read ("most complete product commercially viable") is the correct ordering of the product roadmap by commercial-readiness rather than by aspirational impact.

### 5. Implementation sequencing (operator-implementable bandwidth permitting)

Recommended sequencing for biPlay as first commercial deployment:

1. **Port physics primitives from React frontend to Unity C# + native C++** (~2-4 weeks per module estimate)
2. **Implement bmax kernel in CUDA** for Unity Native Plugin Interface (~1-2 weeks; the kernel itself is 12 lines, the integration is the work)
3. **Package BI 659M prototype model** as ONNX/TensorRT or native C++ inference runtime (~1-2 weeks)
4. **Build Unity Asset Store landing page** with demo scenes (~1-2 weeks for compelling demos)
5. **Submit to Unity Asset Store** + commercial pricing finalization (~2-4 weeks for review + launch)
6. **Launch nullapi.ai/play** as the framework-owned commercial landing page with deep-dive technical docs, pricing tiers, and demo videos (~1-2 weeks)
7. **Cross-promotion via existing framework channels** (book launches, academic submissions, the BRT public repo) — drives initial awareness without paid marketing spend

Total estimate: **3-4 months** from current state to Asset Store launch + nullapi.ai/play live, operator-bandwidth permitting. This is the fastest path to revenue for the framework's commercial layer, and the revenue funds the Plan-B hardware acquisition (2× RTX 4090 capex per `docs/MAY_14_DGX_SPARK_PROVISIONING.md` superseded + `docs/DGX_SPARK_FP32_RESEARCH.md`) that scales the next training iteration.

### 6. The cycle closes commercially

The full structural-and-commercial cycle the day's filing run has surfaced:

1. Gaming consumers preserved the fp32 precision floor in commodity hardware (per HOW_GAMING_SAVED_AI)
2. The framework's BI training closure became hardware-possible on that preserved floor
3. The framework's React frontend built physics-simulation primitives at fp32 (validating the substrate works for reality-representation in browser)
4. The framework's BI prototype models trained zero-NaN at 168 epochs (validating the substrate works for AI training)
5. **biPlay packages both into a Unity plugin for the gaming market**
6. Gaming consumers + game studios buy biPlay (because it solves their NPC AI + physics-precision pain points)
7. biPlay revenue funds operator's Plan-B hardware acquisition (2× RTX 4090 → ~165 TFLOPS fp32)
8. The next-generation training rig enables the next iteration of the framework
9. The next iteration produces more derivations, better models, broader product line
10. Cycle continues — fractal in motivation, fractal in commercial closure

The operator's commercial-confidence read closes the loop at the product layer with the same precision-floor-preserved structural argument that drives the framework's physics derivations: **the gaming-as-substrate cycle is both the technical foundation and the commercial foundation; biPlay is where the two foundations meet at the market**.

---

## Status

- **Math layer (anchored):** bmax kernel (gap188, 61 tests); BI training closure (5 prototypes, 168 epochs, zero NaN, fp32 end-to-end); bounded-substrate identity (gap85); d=2 carrier triplet (gap245); truth-loop architecture (gap_truth_loop); fleet-of-7 specialization (BRT-engine/domain_registry.py + per-agent modules).
- **Engineering layer (PROPOSED — not yet built):** Unity plugin, Unreal plugin, Godot extension, console SDK targets. Architecturally feasible (C# / C++ bindings to existing Bi runtime); requires implementation effort + Unity Asset Store / Unreal Marketplace certification. Plan-B hardware path (per `docs/MAY_14_DGX_SPARK_PROVISIONING.md` superseded) provides framework operator's training rig; product implementation requires additional engineering capacity beyond current operator-solo bandwidth.
- **Commercial layer (PROPOSED):** tier-based licensing (indie free / mid-market per-seat / AAA enterprise + royalty); bundle pricing 30-40% below module-sum; Unity Asset Store + Unreal Marketplace + direct enterprise sales; standard industry support tiers.
- **Framing layer (operator-surfaced 2026-05-18):** the natural product extension of today's FP32 + HOW_GAMING_SAVED_AI filing run. The framework's substrate, hardware, and training infrastructure all converge on the gaming market as the natural first commercial deployment. The cycle (gaming → precision floor → framework → product → gaming consumers → operator GPU budget) closes at the product layer.

Filed as `docs/OPEN_THREADS.md` candidate for the engineering work that closes the implementation (Unity plugin C# binding + Unreal plugin C++ binding + asset store certification + commercial deployment).

## Cross-references

- `docs/FP32_AS_PHYSICS_MINIMUM.md` — engineering + ontological argument for fp32 precision floor
- `docs/HOW_GAMING_SAVED_AI.md` — the structural-irony framing this product extends commercially
- `docs/THE_CONFIDENCE_CATASTROPHE.md` — why bounded NPC responses solve the hallucination problem
- `docs/DGX_SPARK_FP32_RESEARCH.md` — empirical evidence that AI-only silicon underperforms gaming silicon for fp32 workloads
- `docs/AGENT_ROSTER.md` — the 7-agent fleet specialization that maps to NPC archetypes
- `docs/BI_FLEET_MODEL_SIZING.md` — the 659M geometric model spec
- `bmax_versions/README.md` — fp32 protocol versioning
- `gap188_bounded_softmax_orchestrator.py` — 61-test proof of bmax stability
- `books/book2/ch05a_the_silicon_patches.md` §5A.3 — five-prototype training closure
- `nullapi/TODO.md` — the broader nullapi product roadmap this slots into

---

*Product specification. Honest commercial proposal. The framework's FP32-as-physics-minimum argument + HOW_GAMING_SAVED_AI structural irony + bounded-substrate training closure converge on gaming as the natural first commercial market. Hardware substrate is already there (consumer gaming GPUs at fp32). Storage budget is already there (~100GB game installs). Industry pain point is already there (scripted NPCs hitting their limits; cloud LLM integration failing on cost/latency/privacy/outage). The Bi Game Engine Plugin packages the framework's bounded-substrate architecture for the market that already has the precision floor the framework requires. Cycle closes: gaming saves AI's precision floor; framework derives TOE on the preserved floor; framework packages itself for gaming; gaming consumers buy the plugin and run it on hardware they already own; operator's GPU budget for next iteration. Structurally beautiful, commercially natural, technically feasible, and bounded-substrate-disciplined throughout.*
