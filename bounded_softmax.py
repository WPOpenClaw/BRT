#!/usr/bin/env python3
"""
bounded_softmax.py

HYBRID BOUNDED SOFTMAX IMPLEMENTATION
======================================

Pure-Python + optional PyTorch implementation of bounded softmax:
    b_i = (1 + tanh(x_i / T)) / Σ_j (1 + tanh(x_j / T))

The hybrid architecture uses:
  - Standard softmax during training warm-up (gradient flow)
  - Bounded softmax during fine-tuning and inference (stability)
  - Blending parameter α ∈ [0, 1] controls the transition

Key properties (proven in gap188):
  - Jacobian has automatic sech² gradient damping
  - KL divergence bounded above by log(n)
  - Effective temperature self-regulates through emergence threshold
  - SGD is Lyapunov stable with spectral radius ≤ 1
  - sech² + tanh² = 1 (same identity as BRT Lagrangian)

Usage (pure Python):
    from bounded_softmax import bounded_softmax, hybrid_softmax
    probs = bounded_softmax([1.0, 2.0, 0.5], T=1.0)
    probs = hybrid_softmax([1.0, 2.0, 0.5], alpha=0.7)

Usage (PyTorch):
    from bounded_softmax import BoundedSoftmax, HybridSoftmax
    layer = HybridSoftmax(temperature=1.0, alpha=0.8)
    probs = layer(logits)
"""

import math

# =====================================================================
# PURE PYTHON IMPLEMENTATION
# =====================================================================


def bounded_softmax(logits, T=1.0):
    """Bounded softmax: b_i = (1 + tanh(x_i/T)) / Σ(1 + tanh(x_j/T)).

    Args:
        logits: list of float logit values
        T: temperature (default 1.0)

    Returns:
        list of float probabilities summing to 1.0
    """
    weights = [1.0 + math.tanh(x / T) for x in logits]
    total = sum(weights)
    if total == 0:
        n = len(logits)
        return [1.0 / n] * n
    return [w / total for w in weights]


def standard_softmax(logits, T=1.0):
    """Standard softmax: s_i = exp(x_i/T) / Σ exp(x_j/T).

    Args:
        logits: list of float logit values
        T: temperature (default 1.0)

    Returns:
        list of float probabilities summing to 1.0
    """
    scaled = [x / T for x in logits]
    max_val = max(scaled)
    exps = [math.exp(x - max_val) for x in scaled]
    total = sum(exps)
    return [e / total for e in exps]


def hybrid_softmax(logits, T=1.0, alpha=0.5):
    """Hybrid softmax: α * bounded + (1-α) * standard.

    Blends bounded and standard softmax. α=0 is pure standard,
    α=1 is pure bounded. Intermediate values give smooth transition
    from training (α≈0) to inference (α≈1).

    Args:
        logits: list of float logit values
        T: temperature (default 1.0)
        alpha: blending parameter in [0, 1] (default 0.5)

    Returns:
        list of float probabilities summing to 1.0
    """
    if alpha <= 0.0:
        return standard_softmax(logits, T)
    if alpha >= 1.0:
        return bounded_softmax(logits, T)

    b = bounded_softmax(logits, T)
    s = standard_softmax(logits, T)
    return [alpha * bi + (1.0 - alpha) * si for bi, si in zip(b, s)]


def bounded_softmax_jacobian(logits, T=1.0):
    """Compute the Jacobian matrix of bounded softmax.

    ∂b_i/∂x_j = sech²(x_j/T) / (T·W) · (δ_ij - b_i)
    where W = Σ(1 + tanh(x_k/T))

    Args:
        logits: list of float logit values
        T: temperature (default 1.0)

    Returns:
        list of list (n×n Jacobian matrix)
    """
    n = len(logits)
    weights = [1.0 + math.tanh(x / T) for x in logits]
    W = sum(weights)
    b = [w / W for w in weights]
    sech2 = [1.0 - math.tanh(x / T) ** 2 for x in logits]

    jac = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            delta_ij = 1.0 if i == j else 0.0
            jac[i][j] = sech2[j] / (T * W) * (delta_ij - b[i])
    return jac


def effective_temperature(logit_norm):
    """Effective temperature τ_eff ≈ 1/sech²(||x||).

    Self-regulating: small logits → high T (creative),
    large logits → low T (precise). Crossover at σ* ≈ 1.099.

    Args:
        logit_norm: L2 norm of logit vector (or representative scale)

    Returns:
        float effective temperature
    """
    sech2 = 1.0 - math.tanh(logit_norm) ** 2
    if sech2 < 1e-15:
        return float("inf")
    return 1.0 / sech2


# =====================================================================
# PYTORCH IMPLEMENTATION (optional — only if torch is available)
# =====================================================================

try:
    import torch
    import torch.nn as nn

    HAS_TORCH = True

    class BoundedSoftmax(nn.Module):
        """Bounded softmax layer using tanh kernel.

        P(i) = (1 + tanh(x_i / T)) / Σ_j (1 + tanh(x_j / T))
        """

        def __init__(self, temperature=1.0, dim=-1):
            super().__init__()
            self.temperature = temperature
            self.dim = dim

        def forward(self, logits):
            weights = 1.0 + torch.tanh(logits / self.temperature)
            return weights / weights.sum(dim=self.dim, keepdim=True)

    class HybridSoftmax(nn.Module):
        """Hybrid softmax: α * bounded + (1-α) * standard.

        Use alpha=0 during warm-up, increase toward 1 during fine-tuning.
        """

        def __init__(self, temperature=1.0, alpha=0.5, dim=-1):
            super().__init__()
            self.temperature = temperature
            self.dim = dim
            self.alpha = nn.Parameter(
                torch.tensor(alpha), requires_grad=False
            )

        def forward(self, logits):
            bounded = 1.0 + torch.tanh(logits / self.temperature)
            bounded = bounded / bounded.sum(dim=self.dim, keepdim=True)

            standard = torch.softmax(logits / self.temperature, dim=self.dim)

            a = self.alpha.clamp(0.0, 1.0)
            return a * bounded + (1.0 - a) * standard

        def set_alpha(self, value):
            """Set blending parameter (0=standard, 1=bounded)."""
            with torch.no_grad():
                self.alpha.fill_(value)

except ImportError:
    HAS_TORCH = False


# =====================================================================
# SELF-TEST
# =====================================================================

if __name__ == "__main__":
    print("=" * 60)
    print("  bounded_softmax.py — self-test")
    print("=" * 60)
    print()

    test_logits = [1.0, 2.0, 0.5, 3.0]

    # Bounded softmax
    b = bounded_softmax(test_logits)
    print(f"  Bounded softmax:  {[f'{p:.4f}' for p in b]}")
    print(f"  Sum = {sum(b):.15f}")
    assert abs(sum(b) - 1.0) < 1e-14, "Bounded softmax doesn't sum to 1"

    # Standard softmax
    s = standard_softmax(test_logits)
    print(f"  Standard softmax: {[f'{p:.4f}' for p in s]}")
    print(f"  Sum = {sum(s):.15f}")
    assert abs(sum(s) - 1.0) < 1e-14, "Standard softmax doesn't sum to 1"

    # Hybrid at various alpha
    for alpha in [0.0, 0.25, 0.5, 0.75, 1.0]:
        h = hybrid_softmax(test_logits, alpha=alpha)
        print(f"  Hybrid (α={alpha:.2f}):    {[f'{p:.4f}' for p in h]}")
        assert abs(sum(h) - 1.0) < 1e-14

    # Jacobian column sums = 0
    jac = bounded_softmax_jacobian(test_logits)
    n = len(test_logits)
    for j in range(n):
        col_sum = sum(jac[i][j] for i in range(n))
        assert abs(col_sum) < 1e-13, f"Column {j} sum = {col_sum}"
    print(f"  Jacobian: all {n} column sums = 0 ✓")

    # Effective temperature
    sigma_star = math.atanh(0.800)
    tau = effective_temperature(sigma_star)
    print(f"  τ_eff at σ* = {tau:.4f}")

    # Extreme logit stability
    extreme = [0.1, 0.1, 0.1, 1000.0]
    b_ext = bounded_softmax(extreme)
    print(f"  Extreme [1000]: max(b) = {max(b_ext):.6f} < 1 ✓")
    assert max(b_ext) < 1.0

    # PyTorch test
    if HAS_TORCH:
        print()
        print("  PyTorch available — testing tensor ops:")
        logits_t = torch.tensor(test_logits, dtype=torch.float32)

        bsm = BoundedSoftmax(temperature=1.0)
        out = bsm(logits_t)
        print(f"  BoundedSoftmax: {out.tolist()}")
        assert abs(out.sum().item() - 1.0) < 1e-6

        hsm = HybridSoftmax(temperature=1.0, alpha=0.8)
        out2 = hsm(logits_t)
        print(f"  HybridSoftmax(α=0.8): {out2.tolist()}")
        assert abs(out2.sum().item() - 1.0) < 1e-6

        print("  PyTorch tests passed ✓")
    else:
        print()
        print("  PyTorch not available — skipping tensor tests")

    print()
    print("  All self-tests passed.")
