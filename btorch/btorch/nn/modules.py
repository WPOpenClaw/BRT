"""btorch.nn.modules — BoundedSoftmax and HybridSoftmax modules.

Drop-in replacements for ``torch.nn.Softmax``. Same signatures,
same behaviour, with bmax in place of softmax.
"""

from __future__ import annotations

import torch
import torch.nn as nn

from btorch.functional import bmax, hybrid_bmax


class BoundedSoftmax(nn.Module):
    """Bounded softmax as a ``nn.Module``.

    Drop-in replacement for ``torch.nn.Softmax``. Identical constructor
    signature so a model can be patched in place without breaking
    ``state_dict`` layout.

    Parameters
    ----------
    dim : int, default -1
        Dimension along which to normalise.
    temperature : float, default 1.0
        Softmax temperature.
    """

    def __init__(self, dim: int = -1, temperature: float = 1.0) -> None:
        super().__init__()
        self.dim = dim
        self.temperature = float(temperature)

    def forward(self, logits: torch.Tensor) -> torch.Tensor:
        return bmax(logits, dim=self.dim, temperature=self.temperature)

    def extra_repr(self) -> str:
        return f"dim={self.dim}, temperature={self.temperature}"


class HybridSoftmax(nn.Module):
    """Blend of standard softmax and bounded softmax.

    ``alpha`` controls the blend; it is stored as a non-trainable buffer
    so it participates in ``state_dict`` without being optimised. Use
    ``set_alpha`` to update it during training (e.g. linearly from 0 to
    1 over a warm-up schedule).

    Parameters
    ----------
    dim : int, default -1
        Dimension along which to normalise.
    temperature : float, default 1.0
        Shared temperature for both components.
    alpha : float, default 0.5
        Initial blending weight. ``0`` = pure softmax, ``1`` = pure bmax.
    """

    def __init__(
        self,
        dim: int = -1,
        temperature: float = 1.0,
        alpha: float = 0.5,
    ) -> None:
        super().__init__()
        self.dim = dim
        self.temperature = float(temperature)
        self.register_buffer("alpha", torch.tensor(float(alpha)))

    def forward(self, logits: torch.Tensor) -> torch.Tensor:
        return hybrid_bmax(
            logits,
            dim=self.dim,
            temperature=self.temperature,
            alpha=float(self.alpha.item()),
        )

    def set_alpha(self, value: float) -> None:
        """Update the blending parameter in [0, 1] in place."""
        value = max(0.0, min(1.0, float(value)))
        with torch.no_grad():
            self.alpha.fill_(value)

    def extra_repr(self) -> str:
        return (
            f"dim={self.dim}, temperature={self.temperature}, "
            f"alpha={float(self.alpha.item()):.4f}"
        )
