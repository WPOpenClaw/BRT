"""btorch.functional — Functional API for bounded softmax.

Provides `bmax` and `hybrid_bmax` as drop-in replacements for
`torch.softmax`. The formula matches the canonical BRT definition
used throughout the repository:

    bmax(x)_i = (1 + tanh(x_i / T)) / Σ_j (1 + tanh(x_j / T))

Properties (proven in gap188_bounded_softmax.py):
  - Sum to 1 along the chosen dimension (valid probability distribution)
  - Maximum value strictly less than 1 for finite logits
  - sech²(σ) > 0 everywhere (no gradient death, no shadow nulls)
  - Same temperature semantics as softmax: low T → peakier, high T → flatter
  - Autograd-compatible because it's built from standard PyTorch ops
    (tanh, add, sum, div) that all have registered backward passes.
"""

from __future__ import annotations

import torch
import torch.nn.functional as F


def bmax(
    logits: torch.Tensor,
    dim: int = -1,
    temperature: float = 1.0,
    eps: float = 1e-12,
) -> torch.Tensor:
    """Bounded softmax (bmax).

    Drop-in replacement for ``torch.softmax``.

    Parameters
    ----------
    logits : torch.Tensor
        Input tensor of any shape.
    dim : int, default -1
        Dimension along which to normalise.
    temperature : float, default 1.0
        Temperature parameter. Behaves like softmax temperature:
        ``T < 1`` makes the distribution peakier, ``T > 1`` flatter.
        Must be positive and finite.
    eps : float, default 1e-12
        Numerical safety floor added to the denominator to prevent
        division by zero in the degenerate case where all weights
        round to zero under extreme negative inputs.

    Returns
    -------
    torch.Tensor
        Same shape as ``logits``. Sums to 1 along ``dim``. Maximum
        value is strictly less than 1 for any finite input.
    """
    if temperature <= 0 or not torch.isfinite(torch.tensor(float(temperature))):
        raise ValueError(
            f"bmax temperature must be positive and finite, got {temperature}"
        )

    # Canonical BRT form: 1 + tanh(x/T) gives per-element weights in (0, 2).
    # Normalising gives a proper probability distribution with max < 1.
    weights = 1.0 + torch.tanh(logits / temperature)
    denom = weights.sum(dim=dim, keepdim=True).clamp_min(eps)
    return weights / denom


def hybrid_bmax(
    logits: torch.Tensor,
    dim: int = -1,
    temperature: float = 1.0,
    alpha: float = 0.5,
) -> torch.Tensor:
    """Blend of standard softmax and bmax.

    Useful during training warm-up: start with ``alpha=0`` (pure
    softmax) for gradient flow through pretrained attention weights,
    then anneal to ``alpha=1`` (pure bmax) for the rest of training
    and for inference.

    Parameters
    ----------
    logits : torch.Tensor
        Input tensor of any shape.
    dim : int, default -1
        Dimension along which to normalise.
    temperature : float, default 1.0
        Temperature shared by both components.
    alpha : float, default 0.5
        Blending weight. Clamped to [0, 1].
        ``alpha=0`` → pure softmax, ``alpha=1`` → pure bmax.

    Returns
    -------
    torch.Tensor
        ``alpha * bmax(logits) + (1 - alpha) * softmax(logits)``,
        still a valid probability distribution on ``dim``.
    """
    alpha = max(0.0, min(1.0, float(alpha)))
    if alpha <= 0.0:
        return F.softmax(logits / temperature, dim=dim)
    if alpha >= 1.0:
        return bmax(logits, dim=dim, temperature=temperature)
    b = bmax(logits, dim=dim, temperature=temperature)
    s = F.softmax(logits / temperature, dim=dim)
    return alpha * b + (1.0 - alpha) * s
