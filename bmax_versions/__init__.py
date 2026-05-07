"""bmax_versions — versioned bmax implementations.

Each module in this package is a frozen historical version of the bmax
identity. Models pin to a specific version via the SHA of the file at
training time; the shim at `<repo_root>/bounded_softmax.py` re-exports
from the *currently live* version. Never edit a versioned file in
place — see `README.md` for the protocol.
"""

LIVE_VERSION = "1.0.0"
LIVE_MODULE = "bmax_versions.bmax_v1_0_0"
