#!/usr/bin/env python3
"""bounded_softmax.py — versioned re-export shim.

The actual bmax implementation lives in `bmax_versions/`. This shim
re-exports the *currently live* version so existing imports continue to
work unchanged. Historical models pin to a specific version explicitly:

    from bmax_versions.bmax_v1_0_0 import BoundedSoftmax  # historical

    from bounded_softmax import BoundedSoftmax            # live

See `bmax_versions/README.md` for the full versioning protocol.
"""

from __future__ import annotations

from bmax_versions import LIVE_MODULE, LIVE_VERSION
from bmax_versions.bmax_v1_0_0 import (
    HAS_TORCH,
    bounded_softmax,
    bounded_softmax_jacobian,
    effective_temperature,
    hybrid_softmax,
    standard_softmax,
)

__version__ = LIVE_VERSION
__live_module__ = LIVE_MODULE

__all__ = [
    "HAS_TORCH",
    "bounded_softmax",
    "bounded_softmax_jacobian",
    "effective_temperature",
    "hybrid_softmax",
    "standard_softmax",
    "__version__",
    "__live_module__",
]

if HAS_TORCH:
    from bmax_versions.bmax_v1_0_0 import BoundedSoftmax, HybridSoftmax  # noqa: F401
    __all__.extend(["BoundedSoftmax", "HybridSoftmax"])


if __name__ == "__main__":
    import runpy

    runpy.run_module(LIVE_MODULE, run_name="__main__")
