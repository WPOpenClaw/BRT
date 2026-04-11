"""btorch.nn — Module API for bounded softmax.

Drop-in replacements for common ``torch.nn`` modules that use
softmax internally.
"""

from btorch.nn.modules import BoundedSoftmax, HybridSoftmax
from btorch.nn.attention import MultiheadAttention

__all__ = [
    "BoundedSoftmax",
    "HybridSoftmax",
    "MultiheadAttention",
]
