"""
make_book_figure_04.py — Figure 4 for *Safe AI in 42 Ways*

Two-panel rendering matching the preprint caption verbatim:

  FIGURE 4: Curvature and boundedness — two views of one
  constraint. Left: the Poincaré curvature of relativistic
  velocity addition, which prevents any object from reaching
  the speed of light. Right: the tanh activation curve of a
  bounded neural network, which prevents any output from
  reaching certainty. The geometry is the same. The boundary
  of light is the boundary of belief. Both are sech² interiors
  of a tanh envelope. The universe and the network are
  governed by one shape.

The two panels show the SAME mathematical function tanh,
labelled for two completely different physical domains:

  Left  — relativistic velocity addition
          v/c = tanh(σ/c)   with c as the unreachable speed of
          light. Rapidity σ can take any real value; v/c stays
          bounded in (-1, 1). No physical object reaches c.

  Right — bounded neural network activation
          y = tanh(x)       with 1 as the unreachable certainty
          ceiling. Pre-activation x can take any real value;
          y stays bounded in (-1, 1). No input produces exactly 1.

The teaching point: the universe's speed-of-light bound and
the bounded neural network's certainty bound are the same
mathematical object — a tanh envelope with a sech² interior.

Outputs (does NOT overwrite the fig4_curvature_boundedness.png):
    docs/figures/book-figure04.png
    docs/figures/book-figure04.svg

Usage:
    pip install numpy matplotlib
    python scripts/make_book_figure_04.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "docs" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ──────────────────────────────────────────────────────────────
# Palette
# ──────────────────────────────────────────────────────────────
C_CURVE = "#1f4e8c"            # deep blue — the tanh curve
C_CEILING = "#c53030"          # red — the unreachable ceiling
C_SECH2 = "#16a34a"            # green — sech² interior shading
C_GRID = "#dddddd"

# ──────────────────────────────────────────────────────────────
# Style
# ──────────────────────────────────────────────────────────────
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.linewidth": 1.1,
    "axes.labelsize": 13,
    "axes.titlesize": 13,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "legend.fontsize": 10,
    "mathtext.fontset": "cm",
})

fig, axes = plt.subplots(1, 2, figsize=(13.0, 5.6), sharey=True)
fig.suptitle(
    "Figure 4: Curvature and Boundedness — Two Views of One Constraint",
    fontsize=15, fontweight="bold", y=1.02,
)

# The same data for both panels (identical function, different labels)
sigma = np.linspace(-4, 4, 1000)
y = np.tanh(sigma)
sech2 = 1.0 / np.cosh(sigma) ** 2


def plot_tanh_panel(
    ax: plt.Axes,
    *,
    title: str,
    xlabel: str,
    ylabel: str,
    curve_label: str,
    ceiling_top_label: str,
    ceiling_bottom_label: str,
    interior_label: str,
) -> None:
    """Render one tanh panel with domain-specific labels."""
    ax.set_title(title, pad=10, fontweight="bold")

    # sech² interior shading — shows the "kinetic term" inside the envelope
    ax.fill_between(
        sigma, y - sech2 * 0.25, y + sech2 * 0.25,
        color=C_SECH2, alpha=0.15, zorder=2,
        label=r"$\mathrm{sech}^{2}$ interior",
    )

    # Main tanh curve
    ax.plot(sigma, y, color=C_CURVE, linewidth=3.2, zorder=5,
            label=curve_label)

    # Upper ceiling — the unreachable limit
    ax.axhline(y=1, color=C_CEILING, linestyle="--",
               linewidth=1.8, alpha=0.95, zorder=4)
    # Lower ceiling — symmetric
    ax.axhline(y=-1, color=C_CEILING, linestyle="--",
               linewidth=1.8, alpha=0.95, zorder=4)

    # Text labels for the ceilings
    ax.text(
        4.05, 1.0, ceiling_top_label,
        color=C_CEILING, va="center", ha="left",
        fontsize=12, fontweight="bold",
    )
    ax.text(
        4.05, -1.0, ceiling_bottom_label,
        color=C_CEILING, va="center", ha="left",
        fontsize=12, fontweight="bold",
    )

    # Inline annotation on the curve itself
    ax.text(
        -2.4, 0.55, interior_label,
        color=C_CURVE, fontsize=13, fontweight="bold",
    )

    # Origin crosshairs — subtle
    ax.axhline(y=0, color="#bbbbbb", linewidth=0.8, alpha=0.6, zorder=1)
    ax.axvline(x=0, color="#bbbbbb", linewidth=0.8, alpha=0.6, zorder=1)

    ax.set_xlim(-4.5, 5.2)
    ax.set_ylim(-1.25, 1.25)
    ax.set_xticks([-4, -2, 0, 2, 4])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

    ax.legend(loc="lower right", frameon=True, framealpha=0.95,
              edgecolor="#cccccc")

# ──────────────────────────────────────────────────────────────
# PANEL (a) — Relativistic velocity addition: v/c = tanh(σ/c)
# ──────────────────────────────────────────────────────────────
plot_tanh_panel(
    axes[0],
    title=r"(a) Relativity: $v/c = \tanh(\sigma/c)$",
    xlabel=r"$\sigma / c$   (rapidity)",
    ylabel=r"$v / c$   (velocity, units of $c$)",
    curve_label=r"$v/c = \tanh(\sigma/c)$",
    ceiling_top_label=r"$v = +c$",
    ceiling_bottom_label=r"$v = -c$",
    interior_label="the universe",
)

# ──────────────────────────────────────────────────────────────
# PANEL (b) — Bounded neural network: y = tanh(x)
# ──────────────────────────────────────────────────────────────
plot_tanh_panel(
    axes[1],
    title=r"(b) Neural network: $y = \tanh(x)$",
    xlabel=r"$x$   (pre-activation)",
    ylabel=r"$y$   (activation)",
    curve_label=r"$y = \tanh(x)$",
    ceiling_top_label=r"$y = +1$",
    ceiling_bottom_label=r"$y = -1$",
    interior_label="the network",
)

# ──────────────────────────────────────────────────────────────
# Between-panel teaching annotation
# ──────────────────────────────────────────────────────────────
fig.text(
    0.5, 0.02,
    "Same shape, two worlds.   "
    r"Both are $\mathrm{sech}^{2}$ interiors of a $\tanh$ envelope.   "
    "The boundary of light is the boundary of belief.",
    ha="center", va="bottom", fontsize=11.5, color="#1a1a1a",
    fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.45", facecolor="#f7f7f7",
              edgecolor="#888888", linewidth=1.0),
)

plt.tight_layout(rect=(0, 0.06, 1, 0.96))

# ──────────────────────────────────────────────────────────────
# Save outputs
# ──────────────────────────────────────────────────────────────
png_path = OUT_DIR / "book-figure04.png"
svg_path = OUT_DIR / "book-figure04.svg"
fig.savefig(png_path, dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(svg_path, bbox_inches="tight", facecolor="white")
plt.close(fig)

# ──────────────────────────────────────────────────────────────
# Numerical verification — the same tanh function in both panels
# ──────────────────────────────────────────────────────────────
print(f"Saved PNG: {png_path}")
print(f"Saved SVG: {svg_path}")
print()
print("Numerical verification (same function, two interpretations):")
print()
print("Left panel — relativistic velocity addition v/c = tanh(sigma/c):")
for s in [0, 0.5, 1, 2, 4]:
    v_over_c = np.tanh(s)
    print(f"  sigma/c = {s:>4.1f}  ->  v/c = {v_over_c:.6f}   "
          f"(never reaches +1 = c)")
print()
print("Right panel — neural network y = tanh(x):")
for x in [0, 0.5, 1, 2, 4]:
    y_val = np.tanh(x)
    print(f"  x       = {x:>4.1f}  ->  y   = {y_val:.6f}   "
          f"(never reaches +1 = certainty)")
print()
print("The function is IDENTICAL. Only the labels differ.")
print("The universe's speed-of-light bound and the neural network's")
print("certainty bound are the same mathematical object:")
print("    tanh envelope with a sech^2 interior.")
print(f"    tanh^2(0) + sech^2(0) = {np.tanh(0)**2 + 1/np.cosh(0)**2:.1f}")
print(f"    tanh^2(1) + sech^2(1) = {np.tanh(1)**2 + 1/np.cosh(1)**2:.1f}")
print(f"    tanh^2(3) + sech^2(3) = {np.tanh(3)**2 + 1/np.cosh(3)**2:.1f}")

