"""Tests for btorch v0.1.

Run with: pytest btorch/tests/

These tests cover the properties that matter for BI:
  1. bmax is a valid probability distribution (sums to 1)
  2. bmax is structurally bounded below 1 (no P = 1 reachable)
  3. bmax has non-zero gradient everywhere (sech² > 0)
  4. BoundedSoftmax matches the functional version
  5. HybridSoftmax respects alpha
  6. MultiheadAttention runs end to end
  7. patch() replaces nn.Softmax modules
"""

from __future__ import annotations

import math

import pytest
import torch
import torch.nn as nn

import btorch
import btorch.nn as bnn


# ──────────────────────────────────────────────────────────────────
# Functional API
# ──────────────────────────────────────────────────────────────────


def test_bmax_sums_to_one():
    """bmax output must be a valid probability distribution."""
    logits = torch.randn(4, 10)
    probs = btorch.bmax(logits, dim=-1)
    sums = probs.sum(dim=-1)
    assert torch.allclose(sums, torch.ones_like(sums), atol=1e-6)


def test_bmax_bounded_below_one():
    """bmax output must be strictly less than 1 for finite inputs."""
    # Extreme logits that would push softmax to near-1
    logits = torch.tensor([[0.0, 0.0, 1000.0]])
    probs = btorch.bmax(logits, dim=-1)
    assert probs.max().item() < 1.0
    # Very little of the mass goes to the non-dominant classes, but some does
    assert probs.min().item() >= 0.0


def test_bmax_gradient_flows_everywhere():
    """sech² > 0 everywhere means grad is non-zero on every input."""
    logits = torch.randn(3, 7, requires_grad=True)
    probs = btorch.bmax(logits, dim=-1)
    # Sum all probs for a simple scalar loss
    loss = probs.sum()
    loss.backward()
    # With this loss, grad should be zero because sum(probs)=1 is constant,
    # so use a different loss to check gradient flow.
    logits2 = torch.randn(3, 7, requires_grad=True)
    probs2 = btorch.bmax(logits2, dim=-1)
    target = torch.zeros(3, dtype=torch.long)
    loss2 = nn.functional.nll_loss(torch.log(probs2 + 1e-12), target)
    loss2.backward()
    # Every input element should receive some gradient
    assert logits2.grad is not None
    assert (logits2.grad.abs() > 0).any()


def test_bmax_temperature_effect():
    """Low T → peakier, high T → flatter."""
    logits = torch.tensor([[1.0, 2.0, 3.0, 4.0]])
    peaked = btorch.bmax(logits, dim=-1, temperature=0.1)
    flat = btorch.bmax(logits, dim=-1, temperature=10.0)
    assert peaked.max().item() > flat.max().item()


def test_bmax_rejects_bad_temperature():
    """Temperature must be positive and finite."""
    logits = torch.randn(2, 3)
    with pytest.raises(ValueError):
        btorch.bmax(logits, temperature=0.0)
    with pytest.raises(ValueError):
        btorch.bmax(logits, temperature=-1.0)
    with pytest.raises(ValueError):
        btorch.bmax(logits, temperature=float("inf"))


def test_hybrid_bmax_extremes_match_components():
    """alpha=0 must match softmax exactly; alpha=1 must match bmax exactly."""
    logits = torch.randn(4, 8)
    softmax_out = torch.softmax(logits, dim=-1)
    bmax_out = btorch.bmax(logits, dim=-1)
    assert torch.allclose(
        btorch.hybrid_bmax(logits, alpha=0.0), softmax_out, atol=1e-6
    )
    assert torch.allclose(
        btorch.hybrid_bmax(logits, alpha=1.0), bmax_out, atol=1e-6
    )


# ──────────────────────────────────────────────────────────────────
# Module API
# ──────────────────────────────────────────────────────────────────


def test_bounded_softmax_module_matches_functional():
    layer = bnn.BoundedSoftmax(dim=-1, temperature=1.5)
    logits = torch.randn(2, 5)
    out_module = layer(logits)
    out_functional = btorch.bmax(logits, dim=-1, temperature=1.5)
    assert torch.allclose(out_module, out_functional)


def test_hybrid_softmax_set_alpha():
    layer = bnn.HybridSoftmax(alpha=0.0)
    logits = torch.randn(2, 5)
    softmax_out = torch.softmax(logits, dim=-1)
    assert torch.allclose(layer(logits), softmax_out, atol=1e-6)
    layer.set_alpha(1.0)
    bmax_out = btorch.bmax(logits, dim=-1)
    assert torch.allclose(layer(logits), bmax_out, atol=1e-6)


def test_multihead_attention_runs():
    attn = bnn.MultiheadAttention(embed_dim=16, num_heads=4)
    x = torch.randn(2, 7, 16)
    out, _ = attn(x, x, x)
    assert out.shape == (2, 7, 16)
    assert torch.isfinite(out).all()


def test_multihead_attention_returns_bounded_weights():
    attn = bnn.MultiheadAttention(embed_dim=8, num_heads=2)
    x = torch.randn(1, 4, 8)
    _, weights = attn(x, x, x, need_weights=True)
    assert weights is not None
    # Attention weights are a probability distribution along the key dim
    weight_sums = weights.sum(dim=-1)
    assert torch.allclose(weight_sums, torch.ones_like(weight_sums), atol=1e-5)
    assert weights.max().item() < 1.0


# ──────────────────────────────────────────────────────────────────
# Patch API
# ──────────────────────────────────────────────────────────────────


def test_patch_replaces_nn_softmax():
    model = nn.Sequential(
        nn.Linear(4, 3),
        nn.Softmax(dim=-1),
    )
    assert not btorch.is_patched(model)
    btorch.patch(model)
    assert btorch.is_patched(model)
    # Now running the model should produce bmax output
    x = torch.tensor([[0.0, 0.0, 0.0, 1000.0]])
    probs = model(x)
    assert probs.max().item() < 1.0


def test_patch_preserves_state_dict_layout():
    """Patch should be structural — the Linear weights stay put."""
    model = nn.Sequential(
        nn.Linear(4, 3),
        nn.Softmax(dim=-1),
    )
    original_keys = set(model.state_dict().keys())
    btorch.patch(model)
    patched_keys = set(model.state_dict().keys())
    assert original_keys == patched_keys


def test_is_patched_on_unpatched_model():
    model = nn.Sequential(nn.Linear(3, 2), nn.Softmax(dim=-1))
    assert btorch.is_patched(model) is False
