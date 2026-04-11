"""btorch.patch — Runtime model patching.

Walk a ``nn.Module`` and replace every ``nn.Softmax`` with a
``BoundedSoftmax``. Also offers a helper to detect whether a model
has already been patched, and a second helper for models that use
a functional softmax inside their ``forward`` — those need a
different strategy which is documented inline.
"""

from __future__ import annotations

import torch.nn as nn

from btorch.nn.modules import BoundedSoftmax


def patch(
    model: nn.Module,
    *,
    temperature: float = 1.0,
    verbose: bool = False,
) -> nn.Module:
    """Replace every ``nn.Softmax`` in ``model`` with ``BoundedSoftmax``.

    This is a structural patch. It catches every ``nn.Softmax`` module
    registered as a child, which covers the majority of classification
    heads, auxiliary classifiers, and attention implementations that
    use a ``nn.Softmax`` submodule.

    It does NOT catch functional softmax calls like
    ``F.softmax(scores, dim=-1)`` embedded inside a ``forward`` method.
    Those models need to be replaced wholesale (for attention, use
    ``btorch.nn.MultiheadAttention``) or subclassed. ``is_patched``
    will return False for such models even after ``patch`` is called
    because no ``BoundedSoftmax`` was inserted.

    Parameters
    ----------
    model : nn.Module
        The model to patch in place. Returned for chaining.
    temperature : float, default 1.0
        Temperature passed to the new ``BoundedSoftmax`` instances.
    verbose : bool, default False
        If True, print each replacement as it happens.

    Returns
    -------
    nn.Module
        The same model (patched in place).
    """
    n_patched = 0
    for module_name, module in model.named_modules():
        for child_name, child in list(module.named_children()):
            if isinstance(child, nn.Softmax) and not isinstance(child, BoundedSoftmax):
                new_child = BoundedSoftmax(
                    dim=getattr(child, "dim", -1),
                    temperature=temperature,
                )
                setattr(module, child_name, new_child)
                n_patched += 1
                if verbose:
                    full_name = f"{module_name}.{child_name}" if module_name else child_name
                    print(f"  [btorch.patch] replaced Softmax at {full_name}")
    if verbose:
        print(f"  [btorch.patch] {n_patched} module(s) replaced")
    return model


def is_patched(model: nn.Module) -> bool:
    """Return True if any module in ``model`` is a ``BoundedSoftmax``.

    This is a structural check: it only detects ``BoundedSoftmax``
    modules, not functional uses of bmax inside a ``forward`` method.
    """
    for _, module in model.named_modules():
        if isinstance(module, BoundedSoftmax):
            return True
    return False
