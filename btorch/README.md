# btorch — Bounded Intelligence for PyTorch

**btorch is a mod. bmax is a mod. PyTorch stays the way you installed it.**

btorch is a small Python package that replaces softmax with **bmax**
(bounded softmax, `(1 + tanh(x/T)) / Σ(1 + tanh(x/T))`) across the
operators that matter: classification heads, attention layers, and
any module that would otherwise saturate to `P = 1`.

More importantly, btorch is a **playground**. You keep your existing
`torch` install. You keep your existing models. You load a model once
and then run the same inputs through it in three modes — standard
softmax, hybrid blend, pure bmax — and see exactly what changes. No
retraining. No fine-tuning. No losing your working environment. The
bound is applied and removed at runtime, reversibly, so you can
compare the behaviours on the same model in the same session.

The key facts:

- **It is not a fork.** It imports PyTorch as a normal dependency.
  Your existing `torch` install is untouched.
- **It is version-pinned.** `torch>=2.0,<3.0`. Works with whatever
  PyTorch you already have. Bump the pin when you've tested a new
  version.
- **It is a drop-in replacement.** `btorch.bmax` has the same
  signature as `torch.softmax`. `btorch.nn.BoundedSoftmax` is a
  `nn.Module`. `btorch.nn.MultiheadAttention` is a bounded
  `nn.MultiheadAttention`.
- **It is also a reversible patch.** `btorch.patch(model)` walks an
  existing model and replaces every `nn.Softmax` with a bounded
  equivalent. `btorch.unpatch(model)` restores the originals exactly.
  Existing HuggingFace / torchvision / custom models can be bounded
  and unbounded in one line each.
- **It is a comparison framework.** `btorch.compare(model, inputs)`
  runs the same inputs through the same model in all three modes
  and returns the outputs side by side. This is the research
  workflow: load Qwen once, compare the three modes, see which
  prompts change, which don't, and by how much.
- **It is MIT licensed** and lives at
  [github.com/WPOpenClaw/BRT](https://github.com/WPOpenClaw/BRT) as
  part of the Bounded Resonance Theory (BRT) repository.

## Why bmax instead of softmax?

Softmax can reach `P = 1`. When it does, the gradient to the
losing classes vanishes, those weights stop updating, and the
model develops "shadow nulls" — frozen regions of the weight
space that are invisible to every optimizer that ever touches
the model again. This is the structural origin of hallucination,
gaslighting, and the Confidence Catastrophe.

bmax is the tanh-based replacement:

```
    bmax(x)_i = (1 + tanh(x_i / T)) / Σ_j (1 + tanh(x_j / T))
```

- `|ΔS| < 1` structurally (tanh is bounded)
- `sech²(σ) > 0` everywhere (gradient always flows)
- No shadow nulls (no weight is ever frozen)
- Sums to 1 (still a valid probability distribution)
- Temperature `T` works the same way it does in softmax

Full mathematical proof lives in `gap188_bounded_softmax.py` in
the BRT repository.

## Install

From the BRT repository root:

```bash
pip install -e btorch/
```

Or from anywhere:

```bash
pip install git+https://github.com/WPOpenClaw/BRT.git#subdirectory=btorch
```

## Quick start

### Functional API — drop-in replacement for `torch.softmax`

```python
import torch
import btorch

logits = torch.randn(4, 10)
probs = btorch.bmax(logits, dim=-1, temperature=1.0)
# Same signature as torch.softmax. Output sums to 1 on `dim`.
# Max probability is structurally less than 1.
```

### Module API — drop-in replacement for `nn.Softmax`

```python
import torch.nn as nn
import btorch.nn as bnn

# Build a classifier with bounded output
model = nn.Sequential(
    nn.Linear(768, 10),
    bnn.BoundedSoftmax(dim=-1, temperature=1.0),
)
```

### Patch an existing model (reversibly)

```python
from transformers import AutoModelForCausalLM
import btorch

model = AutoModelForCausalLM.from_pretrained("microsoft/Phi-3-mini-4k-instruct")

# Install the bound
btorch.patch(model, mode="bmax")
bounded_output = model(**inputs)

# Remove the bound — model is now back to its original state
btorch.unpatch(model)
original_output = model(**inputs)

# Both outputs came from the same model weights, same input, same
# forward pass. The only difference is the softmax operator.
```

### The playground: compare three modes on the same model

This is the core research workflow of btorch. Load a model once,
run it in all three modes on the same inputs, compare.

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import btorch

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B")
model = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B")

inputs = tokenizer("The speed of light is", return_tensors="pt")

# Runs the model three times: softmax, hybrid(α=0.5), bmax.
# Restores the original state after each run automatically.
results = btorch.compare(model, inputs.input_ids)

# results = {
#     "softmax": tensor(...),  # original Qwen
#     "hybrid":  tensor(...),  # 50/50 blend
#     "bmax":    tensor(...),  # pure bounded
# }

# Now compute whatever comparison metrics you care about:
softmax_max = results["softmax"].softmax(-1).max().item()
bmax_max    = results["bmax"].softmax(-1).max().item()
print(f"softmax max prob: {softmax_max:.4f}")
print(f"bmax max prob:    {bmax_max:.4f}")
```

**What you're measuring:** how a working, trained model (Qwen
in the example) behaves when you swap its softmax for bmax. Some
models barely change — they were already operating away from the
P=1 boundary. Some models change dramatically — they were
relying on saturation. **Either result is informative.** A
production model that changes dramatically is giving you a
fingerprint of where it was silently drifting.

### Hybrid (training warm-up)

Use standard softmax during warm-up for gradient flow, then
transition to bounded softmax for the rest of training and for
inference. This prevents convergence issues in models that expect
softmax initially:

```python
import btorch.nn as bnn

layer = bnn.HybridSoftmax(temperature=1.0, alpha=0.0)
# alpha=0 → pure standard softmax
# Later during training:
layer.set_alpha(0.5)   # 50/50 blend
layer.set_alpha(1.0)   # pure bmax
```

## What's in the box

| Symbol | What it is |
|---|---|
| `btorch.bmax(logits, dim, temperature)` | Functional bmax. Drop-in for `torch.softmax`. |
| `btorch.hybrid_bmax(logits, alpha, ...)` | Blend of standard softmax and bmax. |
| `btorch.nn.BoundedSoftmax` | `nn.Module` drop-in for `nn.Softmax`. |
| `btorch.nn.HybridSoftmax` | `nn.Module` with a training-time alpha. |
| `btorch.nn.MultiheadAttention` | Attention layer using bmax in score normalisation. |
| `btorch.patch(model, mode=...)` | Walk a model, replace every `nn.Softmax` with `BoundedSoftmax` (mode=`"bmax"`) or `HybridSoftmax` (mode=`"hybrid"`). Reversible. |
| `btorch.unpatch(model)` | Restore the original softmax modules exactly. |
| `btorch.compare(model, inputs)` | Run the model in all three modes on the same inputs and return the outputs. |
| `btorch.is_patched(model)` | Return True if any module in `model` is a `BoundedSoftmax`. |
| `btorch.__version__` | Current package version. |

## What's NOT in the box (yet)

- Custom CUDA kernels for fused bmax-attention. Coming in v0.2.
  Current v0.1 uses pure PyTorch ops, which means it runs on CPU
  and GPU and every device PyTorch supports, but is not maximally
  fast on GPU attention.
- ONNX export support. Coming when the pytorch-side extension is
  more settled.
- Quantised inference kernels. Later.

## License

MIT. Copyright © Stu Art 2026. Part of the Bounded Resonance
Theory repository at github.com/WPOpenClaw/BRT.

## Citation

```bibtex
@misc{btorch2026,
  author = {Stu Art},
  title  = {btorch: Bounded Intelligence modifications for PyTorch},
  year   = {2026},
  url    = {https://github.com/WPOpenClaw/BRT},
  note   = {Book 1: Safe AI in 42 Ways, ISBN 9798255003174 (Amazon UK, ASIN B0GWSG8PTC)}
}
```
