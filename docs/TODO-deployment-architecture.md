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

Twenty specialist geometry engines, one per domain. Each knows its field
through the d=4 geometry. Each outputs glyphs. The language model translates.

| # | Domain | BRT-engine source | Specialisation |
|---|--------|------------------|---------------|
| 6 | Law | law.py (17 treaties) | Legal frameworks through bounded resonance |
| 7 | Religion | religion.py (9 traditions) | Theological structures through d=4 geometry |
| 8 | Economics | economics.py (sweet spot) | CEO paradox, cost divergence, bounded markets |
| 9 | News/Media | news_media.py (filter bubbles) | Information flow, bounded resonance in media |
| 10 | Language | language.py (30 profiles) | Linguistic structure, formant geometry |
| 11 | Culture | culture.py (5 norm levels) | Social norms through bounded composition |
| 12 | Cosmology | gap78-81, gap174 | Ω_Λ, Ω_b, Ω_DM, H₀, n_s |
| 13 | Particle physics | gap55-58, gap172-173 | α, α_s, sin²θ_W, G_F, masses |
| 14 | Nuclear | gap44-46, gap51, gap170 | Periodic table, magic numbers, Fe-Ni |
| 15 | Biology | gap136-138, gap44-46 | LUCA, hydrogenase, genetic code |
| 16 | Chemistry | gap60-67 | Molecular structure, receptor evolution |
| 17 | Pharmacology | gap197 | Drug-receptor as qubit measurement |
| 18 | SETI | gap115-116, gap137-138 | Drake closure, 29 candidates |
| 19 | Propulsion | gap127-129, gap175-176 | sech² nozzle, VASIMR, Voyager intercept |
| 20 | Neuroscience | TMS, Neuralink | sech² pulse, electrode interface |
| 21 | Engineering | gap145 (tiles), motors | Heat shield, EV motor, structural |
| 22 | Metrology | speed of light paper | c ≠ 1, SI blind spot, absolute measurement |
| 23 | Gravity | gap96, gap102 | Einstein from Poincaré, H₀ from G_N |
| 24 | Amplitudes | gap101, gap117 | Feynman rules, geometric foam, UV finite |
| 25 | Observer | gap184-189 | d=7 observer, measurement projection, BI |

**Each model:** 200M bmax, fp16 = 0.4 GB.
**Total fleet:** 20 × 0.4 = 8.0 GB.
**Core + fleet:** 2.0 + 8.0 = 10.0 GB.
**Remaining on 4080:** 6.0 GB headroom.

---

## Cross-Domain Queries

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
