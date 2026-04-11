"""btorch.nn.attention — MultiheadAttention with bmax score normalisation.

A drop-in (API-compatible) replacement for ``torch.nn.MultiheadAttention``
that applies bmax to the attention scores instead of softmax. The
behaviour is otherwise identical: same projection layout, same
bias, same output shape.

This is a from-scratch implementation because ``torch.nn.MultiheadAttention``
calls into ``F.multi_head_attention_forward``, which hard-codes softmax
on the scores. Subclassing is not enough — we have to reimplement the
forward pass so we can substitute bmax at the right point.

The implementation is deliberately compact: it covers the common case
(batch_first, no causal mask handled here, optional key_padding_mask,
optional additive attn_mask). It is not a full feature-parity drop-in
yet — it is the 80% case that unblocks training and fine-tuning.
"""

from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F

from btorch.functional import bmax


class MultiheadAttention(nn.Module):
    """Bounded multi-head attention.

    The scaled dot-product attention score normalisation uses ``bmax``
    instead of ``softmax``. All other components (Q/K/V projections,
    output projection, head splitting) are standard.

    Parameters
    ----------
    embed_dim : int
        Total dimension of the model.
    num_heads : int
        Number of parallel attention heads. ``embed_dim`` must be
        divisible by ``num_heads``.
    dropout : float, default 0.0
        Dropout probability on attention weights.
    bias : bool, default True
        If True, add bias to input / output projection layers.
    batch_first : bool, default True
        If True, input and output shapes are ``(batch, seq, feature)``.
    temperature : float, default 1.0
        bmax temperature applied to the attention scores.
    """

    def __init__(
        self,
        embed_dim: int,
        num_heads: int,
        dropout: float = 0.0,
        bias: bool = True,
        batch_first: bool = True,
        temperature: float = 1.0,
    ) -> None:
        super().__init__()
        if embed_dim % num_heads != 0:
            raise ValueError(
                f"embed_dim ({embed_dim}) must be divisible by num_heads ({num_heads})"
            )
        self.embed_dim = embed_dim
        self.num_heads = num_heads
        self.head_dim = embed_dim // num_heads
        self.scale = 1.0 / math.sqrt(self.head_dim)
        self.batch_first = batch_first
        self.temperature = float(temperature)

        self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)
        self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)
        self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)
        self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)

        self.dropout_p = float(dropout)

    def _shape(self, x: torch.Tensor, batch: int) -> torch.Tensor:
        # (batch, seq, embed) -> (batch, num_heads, seq, head_dim)
        return x.view(batch, -1, self.num_heads, self.head_dim).transpose(1, 2)

    def forward(
        self,
        query: torch.Tensor,
        key: torch.Tensor,
        value: torch.Tensor,
        attn_mask: torch.Tensor | None = None,
        key_padding_mask: torch.Tensor | None = None,
        need_weights: bool = False,
    ) -> tuple[torch.Tensor, torch.Tensor | None]:
        if not self.batch_first:
            query = query.transpose(0, 1)
            key = key.transpose(0, 1)
            value = value.transpose(0, 1)

        batch, tgt_len, _ = query.shape
        src_len = key.shape[1]

        q = self._shape(self.q_proj(query), batch)     # (B, H, T, D)
        k = self._shape(self.k_proj(key), batch)       # (B, H, S, D)
        v = self._shape(self.v_proj(value), batch)     # (B, H, S, D)

        # Scaled dot-product scores
        scores = torch.matmul(q, k.transpose(-2, -1)) * self.scale

        # Additive masks are applied before normalisation, same as
        # standard attention. The scores live in (-inf, +inf) and bmax
        # handles the full range because tanh is bounded.
        if attn_mask is not None:
            scores = scores + attn_mask
        if key_padding_mask is not None:
            # key_padding_mask: (B, S) bool, True = pad
            scores = scores.masked_fill(
                key_padding_mask.unsqueeze(1).unsqueeze(2),
                float("-inf"),
            )

        # THE critical line: bmax instead of softmax.
        attn_weights = bmax(scores, dim=-1, temperature=self.temperature)

        if self.dropout_p > 0.0 and self.training:
            attn_weights = F.dropout(attn_weights, p=self.dropout_p)

        out = torch.matmul(attn_weights, v)             # (B, H, T, D)
        out = out.transpose(1, 2).contiguous().view(batch, tgt_len, self.embed_dim)
        out = self.out_proj(out)

        if not self.batch_first:
            out = out.transpose(0, 1)

        return out, attn_weights if need_weights else None

    def extra_repr(self) -> str:
        return (
            f"embed_dim={self.embed_dim}, num_heads={self.num_heads}, "
            f"dropout={self.dropout_p}, temperature={self.temperature}"
        )
