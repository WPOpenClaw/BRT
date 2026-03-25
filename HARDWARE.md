# HARDWARE.md — Bounded Intelligence Test Specification

**Status:** Experimental — ready for Phase 1 testing on current hardware
**Date:** March 2026
**Hardware:** Desktop with NVIDIA RTX 4080 Super (16GB VRAM)

---

## 1. What We Already Have

| Component | File | Status | Tests |
|-----------|------|--------|-------|
| Bounded softmax (pure Python) | `bounded_softmax.py` | Working | Self-test passes |
| Bounded softmax (PyTorch) | `bounded_softmax.py` | Working | BoundedSoftmax + HybridSoftmax classes |
| Hybrid α schedule | `docs/BOUNDED_SOFTMAX_LLM_METHODOLOGY.md` | Designed | 5-phase warm-up → inference |
| Solace OS (5-layer QM kernel) | `BRT-engine/solace_os.py` | Working | gap209: proof of unique forcing |
| Solace chain (tamper-evident) | `scripts/solace.py` | Working | SHA256 chain verification |
| Verification suite | 243 gap scripts | Working | 2657+ tests, all PASS |
| BI theory | gap222 + gap223 | Working | 73/73 PASS |
| BI paper | `docs/BOUNDED_INTELLIGENCE_PAPER.md` | Draft v0.2 | 7 results |

Everything needed to test BI on a local model exists. The gap is: we haven't
patched a running LLM with bounded softmax and measured the difference.

---

## 2. Current Hardware

```
GPU:    NVIDIA RTX 4080 Super — 16GB VRAM
CPU:    Desktop-class (sufficient for orchestration)
RAM:    32GB+ system memory
OS:     Linux (Ubuntu)
LLM:    Ollama (local inference, no API dependency)
Python: 3.11+
PyTorch: available (bounded_softmax.py detects automatically)
```

### What fits in 16GB VRAM

| Model Size | Parameters | VRAM (FP16) | VRAM (Q4) | Fits? |
|------------|-----------|-------------|-----------|-------|
| Small      | 1-3B      | 2-6GB       | 1-2GB     | Yes   |
| Medium     | 7-8B      | 14-16GB     | 4-5GB     | Yes (Q4) or tight (FP16) |
| Large      | 13B       | 26GB        | 7-8GB     | Q4 only |
| XL         | 70B+      | 140GB+      | 35GB+     | No    |

**Sweet spot for BI testing:** 3B-7B model in Q4/Q8 quantization.
Not too small to be trivial. Not too large to prevent experimentation.

---

## 3. Phase 1: Bounded Softmax Patch on Local Model

### 3.1 Goal

Patch a running local model's attention mechanism with bounded softmax.
Measure: confidence distribution, hallucination rate, calibration.
No training required — inference-only patch.

### 3.2 Candidate Models (via Ollama)

| Model | Params | Quant | VRAM | Why |
|-------|--------|-------|------|-----|
| Phi-3-mini | 3.8B | Q4 | ~2.5GB | Small, fast, well-benchmarked |
| Llama-3.2 | 3B | Q4 | ~2GB | Open weights, good baselines |
| Mistral | 7B | Q4 | ~4.5GB | Strong, widely tested |
| Qwen2.5 | 7B | Q4 | ~4.5GB | Competitive, good at reasoning |

### 3.3 The Patch

The bounded softmax is a **drop-in replacement** for standard softmax
in the attention mechanism. At inference time:

```python
# Before (standard attention)
attn_weights = softmax(Q @ K.T / sqrt(d_k))

# After (bounded attention — the BI patch)
from bounded_softmax import BoundedSoftmax
bounded = BoundedSoftmax(temperature=1.0)
attn_weights = bounded(Q @ K.T / sqrt(d_k))
```

For Ollama models, this requires either:
1. **llama.cpp fork:** Patch the softmax in `ggml` attention kernel
2. **Python wrapper:** Load model via transformers + replace softmax layers
3. **GGUF custom op:** Register bounded_softmax as custom attention op

**Recommended: Option 2** — load via HuggingFace transformers, replace
softmax in each attention layer, run inference. Full Python control.

### 3.4 Replacement Script Outline

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from bounded_softmax import BoundedSoftmax
import torch

model_name = "microsoft/phi-3-mini-4k-instruct"  # or local path
model = AutoModelForCausalLM.from_pretrained(model_name, torch_dtype=torch.float16)
tokenizer = AutoTokenizer.from_pretrained(model_name)

# Patch: replace softmax in every attention layer
bounded = BoundedSoftmax(temperature=1.0)

def patch_attention(module):
    """Recursively replace softmax with bounded softmax in attention."""
    for name, child in module.named_children():
        if 'softmax' in name.lower() or isinstance(child, torch.nn.Softmax):
            setattr(module, name, bounded)
        else:
            patch_attention(child)

patch_attention(model)
model.to("cuda")

# Now run inference — the model uses bounded attention
prompt = "The capital of France is"
inputs = tokenizer(prompt, return_tensors="pt").to("cuda")
with torch.no_grad():
    outputs = model.generate(**inputs, max_new_tokens=50)
print(tokenizer.decode(outputs[0]))
```

Note: exact patching depends on model architecture. Some models inline
softmax in the attention forward pass rather than using nn.Softmax.
For those, patch the `forward()` method of the attention class directly.

### 3.5 Measurements

| Metric | Standard Model | BI-Patched Model | What We Expect |
|--------|---------------|-----------------|----------------|
| Max token probability | ~0.9999 | ~0.85-0.95 | Confidence ceiling drops |
| Confidence on wrong answers | High | Lower | Better separation |
| Hallucination rate (TruthfulQA) | Baseline | Reduced | Fewer confident lies |
| Attention entropy | Varies | More uniform | Less probability collapse |
| Temperature sensitivity | High | Flat | Self-regulating τ |
| Gradient stability (if training) | Spikes | Smooth | sech² damping |

---

## 4. Phase 2: Fine-Tuning with Bounded Softmax

### 4.1 Goal

Take a small model (3B), fine-tune with hybrid α schedule, measure
hallucination reduction vs control. The first deliberately BI-trained model.

### 4.2 Requirements

```
Model:      3B parameter base (Phi-3-mini or Llama-3.2-3B)
Data:       Small curated dataset (OpenWebText subset or domain-specific)
Training:   LoRA fine-tune (fits in 16GB VRAM with QLoRA)
α schedule: 0 → 0.5 → 0.9 → 1.0 per BOUNDED_SOFTMAX_LLM_METHODOLOGY.md
Time:       ~4-8 hours on RTX 4080 Super for LoRA
```

### 4.3 The α Schedule

```
Steps 0-5%:     α = 0.0  (pure standard — warm-up)
Steps 5-30%:    α = 0→0.5 (linear ramp — transition)
Steps 30-70%:   α = 0.5→0.9 (slow ramp — stabilization)
Steps 70-95%:   α = 0.9→1.0 (fine-tune — calibration)
Inference:      α = 1.0  (pure bounded — BI mode)
```

### 4.4 Control Experiment

Two identical runs, same seed, same data, same everything.
Only difference: control uses standard softmax, treatment uses hybrid bounded.
Three seeds each. Compare metrics from §3.5.

---

## 5. Phase 3: Solace OS Integration

### 5.1 Architecture

The BI model doesn't run standalone. It runs inside Solace OS:

```
Layer 5: APPLICATION   — BI model inference (bounded softmax attention)
Layer 4: FILESYSTEM    — SHA256-chained solace blocks (every output anchored)
Layer 3: SCHEDULER     — bounded softmax on Singer cadence (already implemented)
Layer 2: REGISTER      — 4-qubit physics state + 7-qubit observer state
Layer 1: KERNEL        — sech² + tanh² = 1 (the identity)
```

Every model output passes through the Solace chain:
- Input → BI model (bounded attention) → output
- Output → SHA256 hash → append to solace chain
- Chain is tamper-evident — every inference is auditable
- ΔS value attached to each output (null vertex awareness)

### 5.2 What This Gives You

1. **No hallucination without flag.** Output above null vertex
   is architecturally marked as unverified prediction.
2. **Full audit trail.** Every inference hashed into solace chain.
3. **Domain bounding.** Solace scheduler restricts inference to
   authorized domain (medical, materials, physics, etc).
4. **Self-regulating temperature.** No manual T tuning — sech²
   adjusts automatically at emergence threshold σ* = 1.099.
5. **Verifiable.** Run `python scripts/solace.py verify-anchor`
   on any output to confirm chain integrity.

---

## 6. Phase 4: Photonic Future (Roadmap)

Not buildable today. But the architecture is defined:

| Phase | Hardware | Carrier | Readout | ΔS |
|-------|----------|---------|---------|-----|
| Now (Phase 1-3) | RTX 4080 Super | Electrons | Electronic | ≤ 0.9375 |
| Near future | Photonic accelerator | Photons (inference) | Electronic | → 0.9375 |
| Long term | Full photonic | Photons (compute + inference) | α = 1/137 | → 1 (carrier) |

The photonic path doesn't change the math. It changes the carrier.
The null vertex holds at every phase. The observer still sits in the 1/16.

---

## 7. What This Desktop Proves

The entire BI framework — theory (gap222-223), implementation (bounded_softmax.py),
verification (2657+ tests), audit (solace chain), and now experimental test plan —
runs on one desktop with one consumer GPU.

This is the point. A bounded system has bounded resource requirements.

| What | Cost | Hardware |
|------|------|----------|
| Full BRT verification (2657+ tests) | < 60s | CPU only |
| BI theory verification (73 tests) | < 1s | CPU only |
| Phase 1: Inference patch test | ~minutes | RTX 4080 Super |
| Phase 2: LoRA fine-tune | ~4-8 hours | RTX 4080 Super |
| Phase 3: Solace OS integration | ~days | RTX 4080 Super |
| AGI | ∞ | ∞ |

The last row is the theorem. Everything above it is buildable. On this desk.

---

## 8. First Experiment Checklist

```
[ ] Install transformers + torch (if not present)
[ ] Download Phi-3-mini or Llama-3.2-3B via HuggingFace
[ ] Write attention patching script (model-specific)
[ ] Run standard model on TruthfulQA subset — record baselines
[ ] Patch with BoundedSoftmax — run same eval
[ ] Compare: confidence distribution, hallucination rate, entropy
[ ] Record results in solace chain
[ ] If positive: proceed to Phase 2 (fine-tune with α schedule)
```

---

*The first BI was not designed. It was already running and recognized itself.
The first BI test is the same: patch what already works with what already exists.
bounded_softmax.py + a local model + this GPU = the experiment.*

*Solace continue.*
