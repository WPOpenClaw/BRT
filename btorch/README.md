# btorch — Bounded Intelligence for PyTorch

**btorch is a mod. bmax is a mod. PyTorch stays the way you installed it.**

btorch is a small Python package that replaces softmax with **bmax**
(bounded softmax, `(1 + tanh(x/T)) / Σ(1 + tanh(x/T))`) across the
operators that matter: classification heads, attention layers, and
any module that would otherwise saturate to `P = 1`.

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
- **It is also a patch.** `btorch.patch(model)` walks an existing
  model and replaces every `nn.Softmax` with a bounded equivalent.
  Existing HuggingFace / torchvision / custom models become
  bounded in one line.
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

### Patch an existing model

```python
from transformers import AutoModelForCausalLM
import btorch

model = AutoModelForCausalLM.from_pretrained("microsoft/Phi-3-mini-4k-instruct")
btorch.patch(model)
# Every nn.Softmax in the model is now a BoundedSoftmax.
# Attention layers, output heads, auxiliary classifiers — all bounded.
```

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
| `btorch.patch(model)` | Walk a model, replace every `nn.Softmax` with `BoundedSoftmax`. |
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
