"""btorch — Bounded Intelligence modifications for PyTorch.

See README.md for usage. Quick start:

    import torch
    import btorch

    logits = torch.randn(4, 10)
    probs = btorch.bmax(logits, dim=-1)      # drop-in for torch.softmax
    model_bounded = btorch.patch(some_model)  # replace every nn.Softmax
"""

from btorch._version import __version__
from btorch.functional import bmax, hybrid_bmax
from btorch.patch import patch, is_patched

# Expose submodules so `import btorch.nn` and `btorch.nn.BoundedSoftmax`
# work naturally.
from btorch import nn  # noqa: F401

__all__ = [
    "__version__",
    "bmax",
    "hybrid_bmax",
    "patch",
    "is_patched",
    "nn",
]
