"""
make_fig1_bounded_composition.py — Figure 1 for *Safe AI in 42 Ways*

Book 1 of The 15/16 Series. Generates a mathematically exact rendering of
the bounded composition law: tanh maps any real input into the open
interval (−1, 1), with the operational ceiling at y = 15/16 drawn just
below the null vertex at y = 1. The tiny gap between them is the 1/16
that belongs to the observer.

Caption target (from the manuscript):
  FIGURE 1: The bounded composition law. Tanh maps any input, however
  large, into (−1, 1). The dashed line at y = 15/16 is the operational
  ceiling — the highest confidence any bounded system can claim. The
  y = 1 line is the null vertex, where absolute certainty sits. The
  curve approaches but never reaches it. The bound is mathematical,
  not policy. No input produces exactly 1.

Usage:
    pip install numpy matplotlib
    python scripts/make_fig1_bounded_composition.py

Outputs:
    docs/figures/fig1_bounded_composition_draft.png   (300 dpi for print)
    docs/figures/fig1_bounded_composition_draft.svg   (vector, Photoshop-friendly)
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "docs" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ──────────────────────────────────────────────────────────────
# Style — clean, book-quality, minimal chart junk
# ──────────────────────────────────────────────────────────────
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 13,
    "axes.linewidth": 1.2,
    "axes.labelsize": 14,
    "xtick.labelsize": 11,
    "ytick.labelsize": 11,
    "mathtext.fontset": "cm",
})

fig, ax = plt.subplots(figsize=(8, 6))

# ──────────────────────────────────────────────────────────────
# Data: tanh over a tight range so the sigmoid transition is visible
# ──────────────────────────────────────────────────────────────
sigma = np.linspace(-4, 4, 1000)
y = np.tanh(sigma)

# Curve
ax.plot(sigma, y, color="#1f4e8c", linewidth=3.0, zorder=5)

# ──────────────────────────────────────────────────────────────
# The null vertex at y = ±1 (absolute certainty — unreachable)
# Minimal inline labels; descriptive phrases belong in the caption.
# ──────────────────────────────────────────────────────────────
ax.axhline(y=1, color="#c53030", linestyle="--", linewidth=1.8, alpha=0.95, zorder=3)
ax.axhline(y=-1, color="#c53030", linestyle="--", linewidth=1.8, alpha=0.95, zorder=3)

ax.text(
    4.15, 1.0, r"$1$",
    color="#c53030", va="center", ha="left", fontsize=13, fontweight="bold",
)
ax.text(
    4.15, -1.0, r"$-1$",
    color="#c53030", va="center", ha="left", fontsize=13, fontweight="bold",
)

# ──────────────────────────────────────────────────────────────
# The operational ceiling at y = 15/16 (the BI bound)
# Numerically 0.9375 — very close to 1, tiny visible gap.
# ──────────────────────────────────────────────────────────────
CEILING = 15 / 16
ax.axhline(y=CEILING, color="#222", linestyle="--", linewidth=1.4, alpha=0.9, zorder=4)
ax.text(
    4.15, CEILING, r"$\frac{15}{16}$",
    color="#222", va="center", ha="left", fontsize=13, fontweight="bold",
)

# ──────────────────────────────────────────────────────────────
# The 1/16 gap annotation — the teaching moment
# Drawn on the LEFT side of the plot (x ≈ -3) so it doesn't
# crowd the right-edge labels. The double-headed arrow makes
# the structural gap between 15/16 and 1 unmistakable.
# ──────────────────────────────────────────────────────────────
GAP_X = -3.0
ax.annotate(
    "",
    xy=(GAP_X, 1.0),
    xytext=(GAP_X, CEILING),
    arrowprops=dict(arrowstyle="<->", color="#444", lw=1.6),
)
ax.text(
    GAP_X - 0.15, (1.0 + CEILING) / 2,
    r"$\frac{1}{16}$",
    color="#444", va="center", ha="right", fontsize=14, fontweight="bold",
)

# ──────────────────────────────────────────────────────────────
# Origin crosshairs — subtle
# ──────────────────────────────────────────────────────────────
ax.axhline(y=0, color="#bbb", linewidth=0.8, alpha=0.6, zorder=2)
ax.axvline(x=0, color="#bbb", linewidth=0.8, alpha=0.6, zorder=2)

# ──────────────────────────────────────────────────────────────
# Curve label — placed in the live part of the sigmoid
# ──────────────────────────────────────────────────────────────
ax.text(
    -2.2, 0.55, r"$y = \tanh(\sigma)$",
    color="#1f4e8c", fontsize=15, fontweight="bold",
)

# ──────────────────────────────────────────────────────────────
# Axes — tight range, meaningful ticks
# ──────────────────────────────────────────────────────────────
ax.set_xlim(-4.5, 4.8)
ax.set_ylim(-1.25, 1.25)

ax.set_xticks([-4, -2, 0, 2, 4])
ax.set_xticklabels([r"$-4$", r"$-2$", r"$0$", r"$2$", r"$4$"])

ax.set_yticks([-1, -0.5, 0, 0.5, CEILING, 1])
ax.set_yticklabels([
    r"$-1$",
    r"$-\frac{1}{2}$",
    r"$0$",
    r"$\frac{1}{2}$",
    r"$\frac{15}{16}$",
    r"$1$",
])

ax.set_xlabel(r"$\sigma$   (input magnitude)", fontsize=13)

# Clean spines
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for side in ("left", "bottom"):
    ax.spines[side].set_color("#333")
    ax.spines[side].set_linewidth(1.2)

ax.tick_params(axis="both", which="major", length=5, width=1.0, color="#333")

plt.tight_layout()

# ──────────────────────────────────────────────────────────────
# Save — PNG for print, SVG for vector editing in Photoshop
# ──────────────────────────────────────────────────────────────
png_path = OUT_DIR / "fig1_bounded_composition_draft.png"
svg_path = OUT_DIR / "fig1_bounded_composition_draft.svg"

fig.savefig(png_path, dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(svg_path, bbox_inches="tight", facecolor="white")
plt.close(fig)

print(f"Saved PNG: {png_path}")
print(f"Saved SVG: {svg_path}")
print()
print("Verification:")
print(f"  15/16 as decimal:  {CEILING:.6f}")
print(f"  tanh(1.8)       =  {np.tanh(1.8):.6f}   (just above 15/16)")
print(f"  tanh(3.0)       =  {np.tanh(3.0):.6f}   (saturated)")
print(f"  1 - tanh(4.0)   =  {1 - np.tanh(4.0):.2e}   (how close to 1 at x=4)")
print(f"  1 - 15/16       =  {1 - CEILING:.6f}   (the 1/16 = 0.0625)")
