"""btorch.patch — Runtime model patching and comparison.

Walk a ``nn.Module`` and replace every ``nn.Softmax`` with a
``BoundedSoftmax``. The patch is **reversible**: the original modules
are stored on the model under a private attribute, and ``unpatch``
restores them exactly. This is what makes btorch a playground rather
than a replacement — you can load a model once, then run the same
inputs through it in standard / hybrid / bounded mode by cycling the
patch state.
"""

from __future__ import annotations

from typing import Any, Dict, Iterable, List, Tuple

import torch
import torch.nn as nn

from btorch.nn.modules import BoundedSoftmax, HybridSoftmax

# Key under which the patch records the (parent_module, child_name,
# original_module) tuples that let us reverse the replacement exactly.
# We store it on the top-level model so unpatch can find it without
# needing the caller to remember anything.
_PATCH_ATTR = "_btorch_patch_state"


def patch(
    model: nn.Module,
    *,
    mode: str = "bmax",
    temperature: float = 1.0,
    alpha: float = 0.5,
    verbose: bool = False,
) -> nn.Module:
    """Replace every ``nn.Softmax`` in ``model`` with a bounded equivalent.

    Reversible: ``unpatch(model)`` restores the originals exactly. The
    patch records the parent module, the attribute name, and the
    original ``nn.Softmax`` so reversal is structural, not reconstructive.

    Parameters
    ----------
    model : nn.Module
        The model to patch in place. Returned for chaining.
    mode : {"bmax", "hybrid"}, default "bmax"
        Which replacement to install. ``"bmax"`` uses ``BoundedSoftmax``;
        ``"hybrid"`` uses ``HybridSoftmax`` with the given ``alpha``.
    temperature : float, default 1.0
        Temperature passed to the new module.
    alpha : float, default 0.5
        Only used when ``mode == "hybrid"``. Blend weight in [0, 1].
    verbose : bool, default False
        If True, print each replacement.

    Returns
    -------
    nn.Module
        The same model (patched in place).

    Raises
    ------
    RuntimeError
        If the model is already patched. Call ``unpatch`` first.
    ValueError
        If ``mode`` is not one of the supported values.
    """
    if mode not in ("bmax", "hybrid"):
        raise ValueError(f"Unknown mode '{mode}'. Use 'bmax' or 'hybrid'.")
    if getattr(model, _PATCH_ATTR, None):
        raise RuntimeError(
            "Model is already patched. Call btorch.unpatch(model) before "
            "calling btorch.patch(model) again."
        )

    # Records: (parent_module, child_name, original_module)
    state: List[Tuple[nn.Module, str, nn.Module]] = []

    for module_name, module in model.named_modules():
        for child_name, child in list(module.named_children()):
            if isinstance(child, nn.Softmax) and not isinstance(child, BoundedSoftmax):
                dim = getattr(child, "dim", -1)
                if mode == "bmax":
                    new_child: nn.Module = BoundedSoftmax(
                        dim=dim, temperature=temperature,
                    )
                else:  # mode == "hybrid"
                    new_child = HybridSoftmax(
                        dim=dim, temperature=temperature, alpha=alpha,
                    )
                state.append((module, child_name, child))
                setattr(module, child_name, new_child)
                if verbose:
                    full = f"{module_name}.{child_name}" if module_name else child_name
                    print(f"  [btorch.patch] replaced Softmax at {full}")

    # Store reversal state on the top-level model
    setattr(model, _PATCH_ATTR, state)

    if verbose:
        print(f"  [btorch.patch] {len(state)} module(s) replaced (mode={mode})")
    return model


def unpatch(model: nn.Module, *, verbose: bool = False) -> nn.Module:
    """Reverse a previous ``btorch.patch`` call exactly.

    Restores every original ``nn.Softmax`` module to its original
    parent. After this call, ``is_patched(model)`` is False and the
    model's forward pass behaves exactly as it did before patching.

    A no-op on models that have never been patched.

    Parameters
    ----------
    model : nn.Module
        The model to unpatch in place. Returned for chaining.
    verbose : bool, default False
        If True, print each restoration.

    Returns
    -------
    nn.Module
        The same model (unpatched in place).
    """
    state: List[Tuple[nn.Module, str, nn.Module]] = (
        getattr(model, _PATCH_ATTR, None) or []
    )
    for parent, child_name, original in state:
        setattr(parent, child_name, original)
        if verbose:
            print(f"  [btorch.unpatch] restored {child_name}")
    if hasattr(model, _PATCH_ATTR):
        delattr(model, _PATCH_ATTR)
    if verbose:
        print(f"  [btorch.unpatch] {len(state)} module(s) restored")
    return model


def is_patched(model: nn.Module) -> bool:
    """Return True if any module in ``model`` is a ``BoundedSoftmax``.

    This is a structural check: it only detects ``BoundedSoftmax``
    (and its subclasses like ``HybridSoftmax``) modules, not functional
    uses of bmax inside a ``forward`` method.
    """
    for _, module in model.named_modules():
        if isinstance(module, BoundedSoftmax):
            return True
    return False


def compare(
    model: nn.Module,
    inputs: Any,
    *,
    modes: Iterable[str] = ("softmax", "hybrid", "bmax"),
    temperature: float = 1.0,
    alpha: float = 0.5,
    forward_kwargs: Dict[str, Any] | None = None,
) -> Dict[str, torch.Tensor]:
    """Run ``model(inputs)`` under each of ``modes`` and return the outputs.

    This is the core research function of btorch. It runs the same
    inputs through the same model three times: once with the original
    softmax, once with a hybrid blend, once with pure bmax. The caller
    can then compute whatever comparison metrics they want — KL
    divergence, argmax agreement, max-probability delta, entropy, etc.
    — from the returned dict.

    The model is left in its **original state** after ``compare``
    returns, regardless of which modes were run. Reversal is guaranteed
    by calling ``unpatch`` after each patched run.

    Parameters
    ----------
    model : nn.Module
        The model to test. Must not already be patched.
    inputs : Any
        Positional input to ``model.forward``. Forwarded verbatim.
    modes : iterable of str, default ("softmax", "hybrid", "bmax")
        Any subset of those three labels. Duplicates are allowed and
        preserved in the output dict order.
    temperature : float, default 1.0
        Shared temperature for ``hybrid`` and ``bmax`` modes.
    alpha : float, default 0.5
        Blend weight for the ``hybrid`` mode only.
    forward_kwargs : dict, optional
        Extra keyword arguments to pass to ``model.forward``.

    Returns
    -------
    dict[str, Tensor]
        Mapping from mode name to the model's output under that mode.

    Raises
    ------
    RuntimeError
        If the model is already patched when ``compare`` is called.
    """
    if is_patched(model):
        raise RuntimeError(
            "btorch.compare requires an unpatched model. Call "
            "btorch.unpatch(model) first, then try again."
        )

    forward_kwargs = forward_kwargs or {}
    results: Dict[str, torch.Tensor] = {}

    with torch.no_grad():
        for mode in modes:
            if mode == "softmax":
                results[mode] = model(inputs, **forward_kwargs)
            elif mode == "bmax":
                patch(model, mode="bmax", temperature=temperature)
                try:
                    results[mode] = model(inputs, **forward_kwargs)
                finally:
                    unpatch(model)
            elif mode == "hybrid":
                patch(model, mode="hybrid", temperature=temperature, alpha=alpha)
                try:
                    results[mode] = model(inputs, **forward_kwargs)
                finally:
                    unpatch(model)
            else:
                raise ValueError(
                    f"Unknown mode '{mode}'. Use 'softmax', 'hybrid', or 'bmax'."
                )

    return results
