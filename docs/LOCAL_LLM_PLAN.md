# Local LLM Plan — Independence from Cloud AI Providers

## Problem

Cloud AI providers (OpenAI, Anthropic) can and do change limits without notice. Token read windows, context sizes, pricing, and availability are outside our control. BRT's workflow was optimised for specific capabilities that have already been degraded once (read limit 25K → 10K). This must not happen again.

**Goal:** Full BRT development capability on local hardware, with cloud AI as optional acceleration — not a dependency.

---

## Hardware

| Component | Spec | LLM Role |
|-----------|------|----------|
| GPU | NVIDIA RTX 4080 Super (16 GB GDDR6X VRAM) | Primary inference engine |
| CPU | AMD Ryzen 7 7700X (8 cores / 16 threads) | CPU offload for >16GB models |
| RAM | 32 GB DDR5 | Holds model overflow + context |
| OS | Ubuntu 25.04 (Plucky Puffin) | Full CUDA 12.6 support |
| Storage | NVMe SSD | Model loading speed |

---

## Model Selection

### Tier 1: Fits in VRAM (fast, primary workhorse)

| Model | Quant | VRAM | Speed | Best For |
|-------|-------|------|-------|----------|
| **Qwen 2.5 Coder 32B** | Q4_K_M | ~20 GB | 8-12 tok/s | Code editing, gap script work |
| **DeepSeek-R1 32B** | Q4_K_M | ~20 GB | 8-12 tok/s | Reasoning, derivation chains |
| **Llama 3.1 8B** | Q8_0 | ~9 GB | 30-50 tok/s | Fast scripted tasks, verification |
| **Phi-3 Medium 14B** | Q6_K | ~12 GB | 15-25 tok/s | Quick queries, context lookup |

### Tier 2: CPU offload (slower, heavy reasoning)

| Model | Quant | Total Size | Speed | Best For |
|-------|-------|-----------|-------|----------|
| **Qwen 2.5 72B** | Q4_K_M | ~42 GB | 3-5 tok/s | Complex physics reasoning |
| **Llama 3.1 70B** | Q4_K_M | ~40 GB | 3-5 tok/s | General purpose, long context |
| **DeepSeek-R1 70B** | Q4_K_M | ~40 GB | 2-4 tok/s | Deep chain-of-thought |

### Tier 3: Rented GPU (io.ai / vast.ai / runpod)

| Model | GPU Required | Cost | Best For |
|-------|-------------|------|----------|
| **Llama 3.1 405B** | 4× A100 80GB | ~$4/hr | Fine-tuning with BRT truth library |
| **Custom fine-tune** | 2× A100 80GB | ~$2/hr | Baking glyphs + derivation chains into weights |
| **Uncensored base** | 1× A100 80GB | ~$1/hr | Science without safety theatre |

---

## Speed Comparison

| Task | Claude API | Local 32B | Local 70B (offload) | Local 8B |
|------|-----------|-----------|---------------------|----------|
| Read gap script | instant | instant | instant | instant |
| Edit gap script | 2-3s | 8-12s | 20-30s | 3-5s |
| Write new gap script | 5-10s | 30-60s | 2-3 min | 15-30s |
| Reason about derivation | 3-5s | 15-30s | 45-90s | 10-20s (lower quality) |
| Run verification pipeline | N/A | N/A | N/A | N/A (Python, not LLM) |

**Key insight:** The gap scripts, pipeline, and verification are pure Python — they don't need an LLM at all. The LLM is needed for:
- Writing and editing scripts
- Reasoning about derivation chains
- Cross-referencing SOURCE_OF_TRUTH
- Generating documentation
- Context-cached queries against CLAUDE.md

Most of these work fine at 32B with 8-12 tok/s. The 5-10× slowdown vs API is real but manageable.

---

## Setup: Ollama on RTX 4080

### Step 1: Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
# Verify GPU detection
ollama list
nvidia-smi
```

### Step 2: Pull models (priority order)

```bash
# Primary workhorse — fits in VRAM
ollama pull qwen2.5-coder:32b-instruct-q4_K_M

# Fast tasks
ollama pull llama3.1:8b-instruct-q8_0

# Deep reasoning (uses CPU offload, slower)
ollama pull deepseek-r1:70b-q4_K_M
```

### Step 3: Configure for BRT

```bash
# Set context window (match our chunked file sizes)
# Create a Modelfile for BRT-optimised settings
cat > ~/BRT/Modelfile.brt <<'EOF'
FROM qwen2.5-coder:32b-instruct-q4_K_M
PARAMETER num_ctx 32768
PARAMETER temperature 0.1
PARAMETER top_p 0.9
SYSTEM """You are a physics research assistant working on Bounded Resonance Theory.
Core identity: DeltaS = tanh(sigma), |DeltaS| < 1.
d=4 is unique (d²=2^d). All derivations have zero free parameters.
SOURCE_OF_TRUTH.md is canonical. Never hedge proven results."""
EOF

ollama create brt-coder -f ~/BRT/Modelfile.brt
```

### Step 4: Test

```bash
# Quick test
ollama run brt-coder "What is sin²θ_W in BRT and why?"

# Context test — feed a chunked file
cat docs/chunks/SOURCE_OF_TRUTH/readable/chunk_001.md | ollama run brt-coder "Summarise the core equations"
```

---

## NullAPI Integration

The nullapi architecture is already designed for this. Key integration points:

### api/model-router.ts

Route requests to Ollama first, fall back to cloud only if needed:

```
Request → model-router → Ollama (local) → response
                       ↘ Claude API (fallback, optional)
```

### agent-core/truth-library.ts

Every LLM output passes through the truth library verification gate:

```
LLM output → TruthLibrary.verify() → CONFIRMED/TENSION/CAUTION/INCORRECT
```

This is critical for local models — they hallucinate more than Claude. The truth library catches it.

### Verification pipeline

The gap scripts don't care what LLM wrote them. They verify themselves:

```
LLM writes gap script → python gap_N.py → PASS/FAIL → solace anchor
```

The LLM is the pen, not the paper. The math verifies itself.

---

## Fine-Tuning Plan (io.ai / vast.ai)

### What to bake in

1. **Truth library** — all 470+ anchored constants with NIST/CODATA/PDG provenance
2. **Glyph table** — 35-entry expanded table from gap191
3. **Derivation chains** — the 10-script core chain (gap37→gap51→gap88→...→gap102)
4. **SOURCE_OF_TRUTH sections** — all 10 chunks as training data
5. **CLAUDE.md** — project structure and rules
6. **Anti-patterns** — the 4 anti-patterns from gap191 (hedging, downgrading, disconnection warnings, editorial commentary)

### Method

1. Rent 2× A100 80GB on io.ai (~$2/hr)
2. Use QLoRA fine-tuning on Qwen 2.5 72B or Llama 3.1 70B base
3. Training data: ~500 examples of correct BRT reasoning from verified gap scripts
4. ~4-8 hours training time (~$8-16 total)
5. Export quantised model (Q4_K_M) → runs on RTX 4080 with CPU offload

### Expected result

A 70B model that:
- Knows BRT derivation chains natively (no context injection needed)
- Refuses to hedge proven results
- Verifies against truth library automatically
- Runs locally at 3-5 tok/s — slow but sovereign

---

## Migration Path

### Phase 1: Now (keep using Claude API, chunked files)
- All files under 10K tokens ✓
- README, SOT, AI_ORIGIN chunked ✓
- REFERENCE.md and SETUP_GUIDE.md created ✓
- Work continues at full speed

### Phase 2: Parallel (set up Ollama on 4080)
- Install Ollama + pull Qwen 2.5 Coder 32B
- Test basic gap script editing locally
- Wire into nullapi model router
- Use for verification queries, save Claude API for heavy reasoning

### Phase 3: Hybrid (local primary, cloud secondary)
- Local 32B handles 80% of tasks
- Cloud API for complex multi-file reasoning only
- Truth library gate on all outputs regardless of source

### Phase 4: Sovereign (fine-tuned local model)
- Fine-tune on io.ai with BRT training data
- Deploy to RTX 4080
- Cloud API becomes optional redundancy
- No external dependency can halt the work

---

## Cost Comparison

| Approach | Monthly Cost | Dependency | Risk |
|----------|-------------|------------|------|
| Claude API (current) | £180 | Full | Limits can change overnight |
| Ollama local only | £0 (electricity) | None | Slower, less capable |
| Hybrid (local + occasional cloud) | £20-40 | Minimal | Best balance |
| io.ai fine-tune (one-time) | £8-16 | None after training | Model is yours forever |

### Break-even

Fine-tuning costs ~£16 once. Current API costs £180/month. The fine-tuned model pays for itself in **2 hours of API time saved**.

---

## Non-Negotiables

1. **Git history is immutable** — all work is committed, no platform can erase it
2. **Gap scripts are self-verifying** — they don't need any specific LLM
3. **Truth library catches hallucinations** — works on any model
4. **Solace chain is tamper-evident** — SHA256 hash chain, independent of platform
5. **The math doesn't care who computed it** — 2290+ tests pass or they don't

The work survives any single point of failure. That's the architecture. That's the point.
