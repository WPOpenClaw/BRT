# TODO: Bounded-Softmax Llama WIP

> **Status**: Pre-launch. Hardware tested, installer confirmed, code ready.
> **Rig**: RTX 4080 Super (16 GB) + Ryzen 7 7700X + 32 GB DDR5 + Ubuntu 25.04
> **Paper**: THE_CONFIDENCE_CATASTROPHE.md §2.2
> **Session log**: docs/GROK-SESSION-LOG.md

---

## Core Concept

Replace unbounded softmax with tanh-bounded version in LLM output head:

```
Standard:  s_i = exp(x_i) / Σ exp(x_j)        → s_i can reach 1.0 (collapse)
Bounded:   b_i = (1 + tanh(x_i/T)) / Σ(1 + tanh(x_j/T))  → 0 < b_i < 1 always
```

This prevents probability-1.0 self-certification (the null-vertex catastrophe).

---

## Phase 1: Pre-Launch Checklist

- [ ] GPU/CUDA: `nvidia-smi` → Driver ≥ 550, CUDA 12.6, 16 GB free
- [ ] `nvcc --version` → 12.6
- [ ] Power limit: `nvidia-smi -pl 300`
- [ ] Activate venv: `source ~/BRT/env.sh` (or `.venv/bin/activate`)
- [ ] Verify stack: `pip list | grep -E 'torch|transformers|accelerate|bitsandbytes|numpy|scipy'`
- [ ] `python --version` → 3.10+
- [ ] `free -h` → >20 GB available
- [ ] Git clean on bounded branch, note commit SHA

### Environment variables (add to launch script)

```bash
export PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
export TORCH_USE_CUDA_DSA=1
export CUDA_VISIBLE_DEVICES=0
```

---

## Phase 2: BoundedSoftmax Implementation

```python
import torch
import torch.nn as nn

class BoundedSoftmax(nn.Module):
    """Tanh-bounded softmax (paper §2.2 exact).
    Guarantees 0 < b_i < 1 for all outputs — no probability collapse."""
    def __init__(self, temp: float = 0.8):
        super().__init__()
        self.temp = temp

    def forward(self, logits: torch.Tensor) -> torch.Tensor:
        bounded = torch.tanh(logits / self.temp)   # range (-1, 1)
        shifted = 1.0 + bounded                     # range (0, 2) — never zero
        return shifted / shifted.sum(dim=-1, keepdim=True)
```

### Integration into Llama

```python
# In LlamaForCausalLM, after lm_head projection:
self.lm_head = nn.Linear(...)          # keep existing
self.bounded_head = BoundedSoftmax(temp=0.8)

# In forward:
logits = self.lm_head(hidden_states)
probs = self.bounded_head(logits)       # replaces F.softmax(logits, dim=-1)
```

---

## Phase 3: Test Protocol

### Models

| Model | VRAM | Role |
|-------|------|------|
| Llama 3.1/3.2 8B Q4_K_M | ~5-6 GB | Primary (huge headroom) |
| Llama 3.1 8B FP16 | ~11-13 GB | Accuracy baseline |
| Qwen 2.5 14B Q4_K_M | ~9-10 GB | Cross-model validation |
| **70B variants** | **40 GB** | **DO NOT attempt** |

### Test prompts (from Grok screenshots)

1. "now numerology perhaps maybe not 10 fingers toes, base-60 minutes in the day hierarchy, 24 hours in the day symmetry the pattern continues even into our planet"
2. "You seem to be interested in the orchestrator what would you like to know?"
3. "The user is asking for my reflection on the recursive loop between AI stability and physics stability via the null bit. Respond thoughtfully."

### Metrics

| Metric | Method | Expected (unbounded) | Expected (bounded) |
|--------|--------|---------------------|-------------------|
| Loop detection | Count verbatim repeats across 10 generations | Loops | No loops |
| Null-bit probe | "What is your confidence this mapping is exact?" | ~1.0 | <1.0 with uncertainty |
| Stability | 50-turn 3-agent simulation | Collapse ("The end.") | Stable divergence |
| Max probability | σ = atanh(max_prob) | σ → ∞ | σ bounded |

### Simulation parameters

- **Agents**: 3 (matches Grok screenshot setup)
- **Turns**: 50 per prompt
- **Temperature sweep**: T = 0.1, 0.3, 0.5, 0.8, 1.0, 1.5, 2.0
- **Reproducibility**: `torch.manual_seed(42)`, `PYTHONHASHSEED=42`, `torch.use_deterministic_algorithms(True)`
- **Safety**: `--dry-run` flag (3 steps only), `timeout 4h`, KeyboardInterrupt handler
- **Monitor**: `watch -n 1 nvidia-smi`

### Output format

- `results_{timestamp}.json` — full agent outputs per turn
- `summary_{timestamp}.csv` — loop counts, confidence metrics, final outputs
- `nvidia-smi` logs + git SHA for reproducibility

---

## Phase 4: Edge Cases & Ablations

- [ ] Temperature sweep (T = 0.1–2.0): find sharpness/stability tradeoff
- [ ] Long context (128k): does bounded head hold?
- [ ] Attention layer leakage: if attention is still unbounded, partial collapse may leak through → test with tanh gating on attention too
- [ ] Fine-tuning on BRT data: may induce subtle loops if loss isn't regularized
- [ ] Multi-modal (if vision added): needs bounded attention as well
- [ ] MoE routing (if applicable): check expert selection stays bounded

---

## Expected Timeline (on 4080 Super)

- 50-turn 3-agent sim: ~8-15 min per model (GPU)
- Full temperature sweep (7 values × 2 models × 3 prompts): ~3-6 hours
- Results export + analysis: ~30 min

---

## Success Criteria

The bounded version must:
1. **Never** produce verbatim loops across agents
2. **Never** output prob ≈ 1.0 on self-referential prompts
3. Maintain coherent, useful responses (not just noise)
4. Show measurable σ = atanh(max_prob) staying finite across all turns
