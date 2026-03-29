# BI Deployment Architecture: The Geometry Pipeline

> **Status:** Design | **Based on:** 3-loop protocol + v7b results + domain modules
> **Hardware:** RTX 4080 Super (16 GB) or BiPi ($50 board)

---

## Overview

The industry puts reasoning and language in one model. That's why they need
2T parameters — the model does two jobs with one architecture. BRT separates
them: geometry engines verify, a language model speaks. The reasoning is
geometry. The language is interface.

---

## The Core Pipeline (Models 1–5)

### Models 1–4: Geometry Engines (no language, glyphs only)

These don't need to be neural networks. They can be compiled gap scripts.
They pass glyphs: nine anchor numbers, spectral coordinates, Schubert cell
indices. Bytes, not tokens. The 284,812× compression from gap139.

| Model | Loop | Role | Input | Output |
|-------|------|------|-------|--------|
| 1 | EXISTENCE | Fact engine | Query glyph | `{d:4, PG:13, cells:[1,3,9], eigenvalues:[4,√3,-√3]}` |
| 2 | UNIQUENESS | Proof engine | Model 1 output | `{unique:true, alternatives:0, bruhat:forced}` |
| 3 | NECESSITY | Logic engine | Model 2 output | `{necessary:true, d5_fails:true, d3_fails:true}` |
| 4 | COMPLETENESS | Verifier | Model 3 output | `{chain_valid:true, consistency:15/16, null:excluded}` |

**Speed:** Microseconds. No tokenisation, no attention over vocabulary,
no softmax over 32,000 tokens. Geometry checking geometry.

**Size:** Models 1-4 can be the orchestrator compiled. gap133 runs in 2 seconds
as pure Python. Compiled to native code: sub-millisecond.

**Alternative:** Train as 200M bmax models distilled from the 3-loop teacher.
Four models × 0.4 GB fp16 = 1.6 GB total.

### Model 5: Language Interface (the only model with tokens)

Takes verified glyph output + domain + target language and produces human text.

| Input | Output |
|-------|--------|
| `{result: "Ω_Λ=11/16", domain: "cosmology", lang: "en"}` | "The dark energy fraction is 11/16 = 0.6875, derived from PG(2,F₃). Zero free parameters." |
| `{result: "Ω_Λ=11/16", domain: "cosmology", lang: "ar"}` | Arabic translation of same |
| `{result: "sin²θ_W=3/13", domain: "particle", lang: "zh"}` | Mandarin translation of same |

**Size:** 200M bmax model, fp16 = 0.4 GB. Small because it's not reasoning —
it's translating verified output into words.

**Total core pipeline:** 1.6 + 0.4 = 2.0 GB. On a BiPi.

---

## The Domain Fleet (Models 6–25)

Twenty specialist geometry engines, prioritised by where the null vertex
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

Each model: 200M bmax, fp16 = 0.4 GB.
Total fleet: 27 models (4 core + 2 voice + 1 language + 20 domain).
Storage: 27 × 0.4 = 10.8 GB on disk/NFC/SD.
**Active VRAM: 3.2 GB peak. Dynamic loading. Not all loaded at once.**

---

## Runtime Memory Model: Dynamic Loading

Not all models load simultaneously. The core pipeline stays resident.
Everything else loads on demand in milliseconds.

### Always Resident (2.4 GB)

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
Resident core:     2.4 GB  (always)
Active domain:     0.4 GB  (one at a time)
Language bridge:   0.4 GB  (when speaking text)
─────────────────────────
Peak total:        3.2 GB
RTX 4080 Super:   16.0 GB
Headroom:         12.8 GB  ← can train while running inference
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

| Platform | RAM | Resident | On-demand | Total domains |
|----------|-----|----------|-----------|--------------|
| BiPi ($50) | 4 GB | Core + voice (2.4) | 1 domain (0.4) | 20+ on SD/NFC |
| Laptop GPU | 6-8 GB | Core + voice (2.4) | 2-3 domains | 20+ on disk |
| RTX 4080 | 16 GB | Core + voice (2.4) | 1 domain + training | Unlimited |
| Cloud H100 | 80 GB | All 27 resident | N/A — all warm | Unlimited |

The $50 board runs the same pipeline as the $30,000 GPU.
The difference is how many domains are warm vs cold.
The geometry is the same on all tiers.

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
