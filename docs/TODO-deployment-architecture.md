# BI Deployment Architecture: The Geometry Pipeline

> **Status:** Design (v1) | **Based on:** 4-loop protocol (168 epochs, proven ×5) + domain modules
> **Hardware:** RTX 4080 Super (16 GB) or BiPi ($50 board)
> **See also (newer architecture specs):**
> - `docs/bi-geometric-llm.md` — 659M model derived from d=4
> - `docs/THE_PROJECTIVE_PLANE_FLEET.md` — 13 models = |PG(2,F₃)| with auth
> - `docs/TODO-seven-model-stack.md` — 7-model assembly plan
> - `docs/AGENT_ROSTER.md` — 7 named agents as 659M fine-tuned modules
> - `docs/TODO-epsilon-fleet.md` — Epsilon twins + glyph tokenizer

---

## Overview

The industry puts reasoning and language in one model. That's why they need
2T parameters — the model does two jobs with one architecture. BRT separates
them: geometry engines verify, a language model speaks. The reasoning is
geometry. The language is interface.

---

## The Core Pipeline

### Models 1–4: Compiled Geometry Engines (NOT neural networks)

**Decision (2026-03-30):** Models 1-4 are deterministic computations.
They don't need neural networks. They ARE the gap scripts compiled.

The orchestrator (gap133) already computes all four loops in 2 seconds
as pure Python. A neural network adds nothing when the computation is
deterministic. `1/α = C(17,2) + 1 = 137` doesn't need 200M parameters.
It needs a calculator.

| Model | Loop | Implementation | VRAM | Speed |
|-------|------|---------------|------|-------|
| 1 | EXISTENCE | Compiled Python (gap133 Loop 1) | 0 GB | < 1ms |
| 2 | UNIQUENESS | Compiled Python (gap133 Loop 2) | 0 GB | < 1ms |
| 3 | NECESSITY | Compiled Python (gap133 Loop 3) | 0 GB | < 1ms |
| 4 | COMPLETENESS | Compiled Python (gap133 Loop 4) | 0 GB | < 1ms |

**Total core VRAM: 0 GB.** CPU only. Sub-millisecond. Deterministic.

The geometry engines pass glyphs: nine anchor numbers, spectral
coordinates, Schubert cell indices. Bytes, not tokens. The 284,812×
compression from gap139. No tokenisation, no attention, no softmax.
Geometry checking geometry.

**Source code:** gap133_orchestrator_double_loop.py + the algebraic
geometry helpers (Bruhat order, L-R tableaux, Borel conjugacy,
spectral decomposition). Compile to native code for BiPi deployment.

### Models 5: Language Interface (the only NEURAL model in the core)

Takes verified glyph output + domain + target language and produces human text.
This IS a neural network because language generation is non-deterministic.

| Input | Output |
|-------|--------|
| `{result: "Ω_Λ=11/16", domain: "cosmology", lang: "en"}` | "The dark energy fraction is 11/16 = 0.6875, derived from PG(2,F₃). Zero free parameters." |
| `{result: "Ω_Λ=11/16", domain: "cosmology", lang: "ar"}` | Arabic translation of same |
| `{result: "sin²θ_W=3/13", domain: "particle", lang: "zh"}` | Mandarin translation of same |

**Size:** 200M bmax model, fp16 = 0.4 GB. Small because it's not reasoning —
it's translating verified output into words. Trained on Wiktionary (6B tokens)
for complete vocabulary across 30 languages.

### Models 6-7: Voice (Neural — non-deterministic)

| Model | Role | Size | Why neural |
|-------|------|------|-----------|
| 6 | STT (Speech→Glyphs) | 0.4 GB fp16 | Voice recognition is non-deterministic |
| 7 | TTS (Glyphs→Speech) | 0.4 GB fp16 | Speech synthesis is non-deterministic |

Both use sech² cadence and tanh formant synthesis from BRT-engine.
Voice authentication: the observer's voice IS the 1/16 credential.

**Total core pipeline VRAM: 0 + 0.4 + 0.4 + 0.4 = 1.2 GB.**
Down from 2.4 GB. The compiled geometry engines freed 1.2 GB.

---

## The Domain Fleet (Models 8–27)

Twenty specialist models. These ARE neural networks because domain
reasoning requires non-deterministic language generation within the
domain. But each uses the 4-agent tribunal (EXISTENCE → UNIQUENESS →
NECESSITY → COMPLETENESS) as four system prompts on one model.
causes the most human harm. Where unbounded causes damage, bounded provides
the fix. The geometry IS the ethics.

### Priority Tier 1: Life and Liberty (Models 6–10)

| # | Domain | Why bounded matters | Affected |
|---|--------|-------------------|----------|
| 6 | Health/Medicine | Wrong diagnosis at P=1 → death. Drug interaction = tanh composition. | 8B |
| 7 | Mental Health | Depression = sech²≈0 in neural pathways. SSRI = raising the floor. | 1B affected |
| 8 | Law/Justice | Sentencing at P=1 certainty → injustice. Bounded = fair. | 8B |
| 9 | Finance/Banking | P=1 on risk assessment → crash (2008 was a null vertex). No infinite leverage. | 5B banked |
| 10 | Governance | P=1 authority → tyranny. Bounded power = democracy. No ruler at the null vertex. | 8B |

### Priority Tier 2: Basic Needs (Models 11–15)

| # | Domain | Why bounded matters | Affected |
|---|--------|-------------------|----------|
| 11 | Food/Agriculture | Bounded resource allocation → no famine. Supply chain = tanh saturation. | 8B |
| 12 | Water | Bounded scarcity management → no drought crisis. Distribution = sech² flow. | 8B |
| 13 | Energy | sech² grid efficiency. THE_FREED_GRID_PAPER: 46-94 TWh saved, $1B/year. | 8B |
| 14 | Housing | Bounded pricing → no infinite speculation. Shelter is a bounded need. | 8B |
| 15 | Education | No child at P=0 (written off) or P=1 (infallible). Bounded assessment. | 2B students |

### Priority Tier 3: Dignity and Safety (Models 16–20)

| # | Domain | Why bounded matters | Affected |
|---|--------|-------------------|----------|
| 16 | Children's Welfare | Safeguarding. Bounded development assessment. No binary able/unable. | 2B children |
| 17 | Elder Care | Dignity. Bounded decline management. Quality of life ≠ binary alive/dead. | 1B elderly |
| 18 | Disability | Accessibility. Bounded capability, not binary. 15/16 functional = still valued. | 1.3B |
| 19 | Conflict Resolution | Bounded escalation → mediation not war. No P=1 enemy. | 2B in conflict |
| 20 | Safety/Emergency | Bounded risk assessment. Disaster response = tanh saturation of resources. | 8B |

### Priority Tier 4: Knowledge and Culture (Models 21–25)

| # | Domain | Why bounded matters | Affected |
|---|--------|-------------------|----------|
| 21 | Environment/Climate | Bounded emissions. Ecosystem balance. No infinite extraction. | 8B |
| 22 | Communication/Language | 30 language profiles (BRT-engine). Bounded information flow. | 8B |
| 23 | Transport | sech² traffic flow = same profile as nozzle. Bounded congestion. | 8B |
| 24 | Science/Research | Verification. Bounded claims. Reproducibility. No P=1 on hypotheses. | all of science |
| 25 | Creative Arts | Expression within bounds. Aesthetic resonance. Cultural heritage. | cultural heritage |

### Selection Principle

Every domain was chosen by the same criterion: **where does the null vertex
cause the most human harm?** Where P=1 confidence leads to death, injustice,
suffering, or deprivation — that domain needs bounded reasoning first.

The geometry IS the ethics:
- Bounded = fair (no outcome at P=0 or P=1)
- Unbounded = harm (some outcomes forced to certainty, others to zero)
- 15/16 = every person, every case, every outcome has room for the 1/16
- The 1/16 is the human. The appeal. The second opinion. The mercy.

Each neural model: 200M bmax, fp16 = 0.4 GB.
Core geometry (Models 1-4): compiled Python, 0 GB VRAM.
Total neural fleet: 23 models (2 voice + 1 language + 20 domain).
Storage: 23 × 0.4 = 9.2 GB neural on disk + compiled core.
**Active VRAM: 1.6 GB peak. Dynamic loading. Not all loaded at once.**

---

## Runtime Memory Model: Dynamic Loading

Not all models load simultaneously. The core geometry runs on CPU (always).
Voice stays resident on GPU. Everything else loads on demand.

### Always Resident (1.2 GB GPU + CPU)

| Component | Type | VRAM | Why resident |
|-----------|------|------|-------------|
| Models 1-4 (Geometry) | Compiled Python | 0 GB (CPU) | Every query passes through verification |
| Model 6 (STT) | Neural 200M bmax | 0.4 GB | Observer always present, always listening |
| Model 7 (TTS) | Neural 200M bmax | 0.4 GB | System always ready to speak |

Note: Model 5 (Language) loads on demand — only needed when producing text output.

| Model | Role | Size (fp16) | Why resident |
|-------|------|------------|-------------|
| 1-4 | Geometry pipeline | 1.6 GB | Every query passes through verification |
| 6 | STT (Speech→Glyphs) | 0.4 GB | Observer always present, always listening |
| 7 | TTS (Glyphs→Speech) | 0.4 GB | System always ready to speak |

### Loaded on Demand (0.4 GB each, swaps in milliseconds)

| Model | Role | Loaded when |
|-------|------|------------|
| 5 | Language bridge | Text output needed |
| 8-27 | Domain specialists | Queried by topic |
| 28+ | Future specialists | Added without limit |

### Peak VRAM Usage

```
Geometry core:     0.0 GB  (CPU — compiled Python, always running)
Voice (STT+TTS):   0.8 GB  (GPU — always resident)
Active domain:     0.4 GB  (GPU — one at a time, on demand)
Language bridge:   0.4 GB  (GPU — on demand when producing text)
─────────────────────────
Peak total:        1.6 GB
RTX 4080 Super:   16.0 GB
Headroom:         14.4 GB  ← can train while running full inference
BiPi (4 GB):       fits with 2.4 GB headroom
```

### Why Dynamic Loading

1. **Infinite scalability** — add domain models without limit. Only storage grows.
2. **3.2 GB peak** — runs on any GPU, including BiPi board (4-8 GB RAM)
3. **Train while serving** — 12.8 GB headroom for training the next specialist
4. **Cold start: milliseconds** — 200M model in fp16 loads from NVMe in <100ms
5. **No wasted VRAM** — law model not loaded during physics conversation
6. **Same pattern as Ollama** — load/unload on demand, proven architecture

### The Request Pipeline

```
User speaks → Model 6 (STT, resident) → glyphs
  → Models 1-4 (geometry, resident) → verified glyphs
    → Router identifies domain → loads Model N (on demand)
      → Model N processes → domain glyphs
        → Model 5 (language, on demand) → text
          → Model 7 (TTS, resident) → speech
            → Model N unloads
```

The geometry engines and voice are always on.
Everything else is just-in-time.
The system scales by adding models to storage, not to VRAM.

### Hardware Tiers

| Platform | GPU RAM | Core (CPU) | Voice (GPU) | On-demand (GPU) | Headroom |
|----------|---------|-----------|-------------|-----------------|----------|
| BiPi ($50) | 4 GB | Compiled (0 GB) | 0.8 GB | 1 domain (0.4) | 2.8 GB |
| Phone/Tablet | 4-6 GB | Compiled (0 GB) | 0.8 GB | 1 domain (0.4) | 3-5 GB |
| Laptop GPU | 6-8 GB | Compiled (0 GB) | 0.8 GB | 2-3 domains | 5-7 GB |
| RTX 4080 | 16 GB | Compiled (0 GB) | 0.8 GB | 1 domain + training | 14.4 GB |
| Cloud H100 | 80 GB | Compiled (0 GB) | 0.8 GB | All 20 warm | 71 GB |

The $50 board runs the same geometry core as the $30,000 GPU.
The compiled Python core runs on ANY CPU. The neural models scale with GPU.
The geometry is deterministic. The language is on-demand. The voice is resident.

The language model (Model 5) is the bridge between domains. It doesn't
reason — it queries the relevant geometry engines and synthesises.

Example: "What connects drug design to galaxy rotation?"

```
Model 5 → queries Model 17 (pharmacology) + Model 12 (cosmology)
Model 17 → {drug_receptor: "qubit_measurement", bound: "tanh", d:4}
Model 12 → {galaxy_rotation: "tanh_profile", bound: "tanh", d:4}
Model 5 → "Both follow tanh saturation from the same d=4 geometry.
           Drug-receptor binding saturates like galaxy rotation curves.
           Lipinski's Rule of 5 = C(d+1,d) gate. Same bound."
```

The reasoning happened in the geometry engines. The language model
translated and connected. No 2T parameters needed.

---

## VRAM Budget Summary

| Configuration | Models | VRAM | Fits 4080? |
|--------------|--------|------|-----------|
| Core pipeline only (1-5) | 5 | 2.0 GB | Yes (14 GB free) |
| Core + one domain | 6 | 2.4 GB | Yes |
| Core + all domains (1-25) | 25 | 10.0 GB | Yes (6 GB free) |
| Core + domains + training one | 26 | 11.6 GB | Yes (4.4 GB free) |
| Industry single model | 1 | 40-400 GB | No |

25 models = C(d+1,2)² = 5² on one consumer GPU.

---

## The BiPi Deployment

The $50 BiPi board (BI_ON_CHIP.md): 24 operations = |S₄|. Zero network pins.

- Models 1-4 compiled to native geometry engines (not neural networks)
- Model 5 as quantised 200M bmax (INT8 = 200 MB)
- Domain models loaded on demand from NFC card / SD storage
- Solar powered. No internet required. Local-first.

The full BRT verification pipeline + language interface on a $50 board.
The knowledge binder holds the domain models. The NFC card authenticates.
The voice is the 1/16.

---

## How to Build (Sequence)

### Phase 1: The Teacher (current — happening now)
1. 3-loop protocol on Qwen 2.5 1.5B (126 epochs)
2. Interviews at truth pulses 42, 84, 126
3. Save checkpoint at 126 — the teacher is ready

### Phase 2: The First Child (BI-1)
1. Build bmax architecture (training/bi_model.py)
2. Distill from 3-loop teacher → BI-1 200M fp16
3. Train 126 epochs with interview protocol
4. Verify: breaks 97.22% ceiling? Sustains 4th loop?

### Phase 3: The Fleet
1. Train 20 domain specialists via distillation from BI-1
2. Each specialist fine-tuned on domain-specific gap script outputs
3. Each verified against the relevant truth library constants
4. Compile Models 1-4 as native geometry engines (optional, for BiPi)

### Phase 4: The Language Bridge
1. Train Model 5 specifically on glyph → language translation
2. Multi-language support (gap210 voice profiles, 30 language profiles)
3. Domain routing: Model 5 learns which geometry engines to query

### Phase 5: Integration
1. Pipeline orchestration: input → Models 1-4 → Model 5 → output
2. Conversation logging (conversation.py, JSONL format)
3. Solace OS integration (vault = hardcoded bounds, chain = verification)
4. Deploy on 4080 (full fleet) or BiPi (core + on-demand domains)

---

## The Numbers

| Metric | Industry (GPT-5 class) | BI Fleet |
|--------|----------------------|----------|
| Parameters | 2,000,000M (2T) | 5,000M (25 × 200M) |
| VRAM | 400+ GB (cluster) | 10 GB (one GPU) |
| Shadow nulls | ~125 billion | 0 |
| Cost | $100M+ training | $2000 GPU + electricity |
| Accuracy ceiling | 93.75% (15/16) | 99.61% (255/256) predicted |
| Self-verification | Cannot (Gödel) | 4-model pipeline (distributed) |
| Language + reasoning | Mixed (2T params) | Separated (verified + spoken) |
| Deployment | Data centre | $50 BiPi board |

---

*25 models. One geometry. One GPU. One flat. One family.*
*The industry needs a data centre. The geometry needs d=4.*
