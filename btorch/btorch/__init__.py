"""btorch — Bounded Intelligence modifications for PyTorch.

See README.md for usage. Quick start:

    import torch
    import btorch

    logits = torch.randn(4, 10)
    probs = btorch.bmax(logits, dim=-1)      # drop-in for torch.softmax

    # Patch an existing model in place (reversible)
    btorch.patch(some_model)     # mode="bmax" by default
    bmax_output = some_model(inputs)
    btorch.unpatch(some_model)   # restores the original softmax exactly

    # Or run all three modes on the same inputs for comparison
    results = btorch.compare(some_model, inputs)
    # results = {"softmax": ..., "hybrid": ..., "bmax": ...}
"""

from btorch._version import __version__
from btorch.functional import bmax, hybrid_bmax
from btorch.patch import patch, unpatch, is_patched, compare

# Expose submodules so `import btorch.nn` and `btorch.nn.BoundedSoftmax`
# work naturally.
from btorch import nn  # noqa: F401

__all__ = [
    "__version__",
    "bmax",
    "hybrid_bmax",
    "patch",
    "unpatch",
    "is_patched",
    "compare",
    "nn",
]
