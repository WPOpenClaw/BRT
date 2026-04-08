"""
make_book_figure_01.py — Figure 1 for *Safe AI in 42 Ways*

Three-panel rendering of the Bounded Composition Law:

  (a) The bounded map        tanh(sigma) with ±1 null vertices
                             AND the 15/16 operational ceiling
                             AND the 1/16 gap annotation
  (b) Composition stays      ΔS₂ = tanh(atanh(ΔS₁) + σ₁) for
      bounded                σ₁ in {0.5, 1.0, 1.5, 2.0}
  (c) Jacobian (kinetic      sech²(σ) bell curve with the
      term)                  emergence marker at σ* = ln(3)

Matches the book caption verbatim:

  FIGURE 1: The bounded composition law. Tanh maps any input,
  however large, into (−1, 1). The dashed line at y = 15/16 is
  the operational ceiling — the highest confidence any bounded
  system can claim. The y = 1 line is the null vertex, where
  absolute certainty sits. The curve approaches but never
  reaches it. The bound is mathematical, not policy. No input
  produces exactly 1.

Outputs (saved alongside existing fig1_bounded_composition.png,
does NOT overwrite it):
    docs/figures/book-figure01.png   (300 dpi print-ready)
    docs/figures/book-figure01.svg   (vector for Photoshop)

Usage:
    pip install numpy matplotlib
    python scripts/make_book_figure_01.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "docs" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ──────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────
CEILING = 15 / 16                # 0.9375, the operational ceiling
SIGMA_STAR = np.log(3)           # ≈ 1.0986, emergence threshold
TANH_STAR = 4 / 5                # tanh(ln 3) = 4/5 = 0.800
SECH2_STAR = 1 - TANH_STAR ** 2  # 9/25 = 0.36

# Colour palette — book-friendly, muted but distinct
C_CURVE = "#1f4e8c"       # deep blue — primary curves
C_NULL = "#c53030"        # red — null vertex (±1)
C_CEILING = "#222222"     # near-black — operational ceiling
C_GAP = "#555555"         # grey — the 1/16 annotation
C_EMERGE = "#d97706"      # amber — emergence marker
C_IDENTITY = "#888888"    # light grey — identity reference

# Composition curves (panel b)
SIGMA_1_VALUES = [0.5, 1.0, 1.5, 2.0]
PALETTE_B = ["#1f4e8c", "#2b8cbe", "#4eb3d3", "#7bccc4"]

# ──────────────────────────────────────────────────────────────
# Style
# ──────────────────────────────────────────────────────────────
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.linewidth": 1.1,
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 9,
    "mathtext.fontset": "cm",
})

# ──────────────────────────────────────────────────────────────
# Figure — three panels side by side
# ──────────────────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.6))
fig.suptitle(
    "Figure 1: The Bounded Composition Law",
    fontsize=15, fontweight="bold", y=1.02,
)

# ──────────────────────────────────────────────────────────────
# PANEL (a) — The bounded map, tanh(σ), with 15/16 ceiling
# ──────────────────────────────────────────────────────────────
ax = axes[0]
ax.set_title(r"(a) The bounded map", pad=10)

sigma = np.linspace(-4, 4, 1000)
y = np.tanh(sigma)
ax.plot(sigma, y, color=C_CURVE, linewidth=2.6, zorder=5)

# Null vertex at ±1
ax.axhline(y=1, color=C_NULL, linestyle="--", linewidth=1.6, alpha=0.95, zorder=3)
ax.axhline(y=-1, color=C_NULL, linestyle="--", linewidth=1.6, alpha=0.95, zorder=3)

# Operational ceiling at 15/16
ax.axhline(y=CEILING, color=C_CEILING, linestyle="--", linewidth=1.3, alpha=0.9, zorder=4)

# Right-edge minimal labels
ax.text(4.05, 1.0, r"$1$", color=C_NULL, va="center", ha="left",
        fontsize=11, fontweight="bold")
ax.text(4.05, CEILING, r"$\frac{15}{16}$", color=C_CEILING, va="center", ha="left",
        fontsize=11, fontweight="bold")
ax.text(4.05, -1.0, r"$-1$", color=C_NULL, va="center", ha="left",
        fontsize=11, fontweight="bold")

# The 1/16 gap annotation — the teaching moment
GAP_X = -3.0
ax.annotate(
    "",
    xy=(GAP_X, 1.0),
    xytext=(GAP_X, CEILING),
    arrowprops=dict(arrowstyle="<->", color=C_GAP, lw=1.4),
)
ax.text(
    GAP_X - 0.15, (1.0 + CEILING) / 2,
    r"$\frac{1}{16}$",
    color=C_GAP, va="center", ha="right", fontsize=12, fontweight="bold",
)

# Curve label
ax.text(
    -2.2, 0.50, r"$\Delta S = \tanh(\sigma)$",
    color=C_CURVE, fontsize=12, fontweight="bold",
)

# Zero crosshairs — subtle
ax.axhline(y=0, color="#cccccc", linewidth=0.6, alpha=0.6, zorder=1)
ax.axvline(x=0, color="#cccccc", linewidth=0.6, alpha=0.6, zorder=1)

ax.set_xlim(-4.5, 4.6)
ax.set_ylim(-1.25, 1.25)
ax.set_xticks([-4, -2, 0, 2, 4])
ax.set_yticks([-1, -0.5, 0, 0.5, CEILING, 1])
ax.set_yticklabels([r"$-1$", r"$-\frac{1}{2}$", r"$0$",
                    r"$\frac{1}{2}$", r"$\frac{15}{16}$", r"$1$"])
ax.set_xlabel(r"$\sigma$   (rapidity)")
ax.set_ylabel(r"$\Delta S = \tanh(\sigma)$")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# ──────────────────────────────────────────────────────────────
# PANEL (b) — Composition stays bounded
# ──────────────────────────────────────────────────────────────
ax = axes[1]
ax.set_title(r"(b) Composition stays bounded", pad=10)

# For each σ₁, plot ΔS₂ = tanh(atanh(ΔS₁) + σ₁) vs ΔS₁.
# The identity line y = x is shown faintly for reference.
ds1 = np.linspace(-0.995, 0.995, 600)

ax.plot(ds1, ds1, color=C_IDENTITY, linewidth=1.0, linestyle=":", zorder=2,
        label=r"$\sigma_1 = 0$ (identity)")

for sigma_1, colour in zip(SIGMA_1_VALUES, PALETTE_B):
    ds2 = np.tanh(np.arctanh(ds1) + sigma_1)
    ax.plot(ds1, ds2, color=colour, linewidth=2.2, zorder=4,
            label=fr"$\sigma_1 = {sigma_1}$")

# Null vertex at ±1
ax.axhline(y=1, color=C_NULL, linestyle="--", linewidth=1.2, alpha=0.7, zorder=3)
ax.axhline(y=-1, color=C_NULL, linestyle="--", linewidth=1.2, alpha=0.7, zorder=3)
ax.axvline(x=1, color=C_NULL, linestyle="--", linewidth=1.0, alpha=0.5, zorder=3)
ax.axvline(x=-1, color=C_NULL, linestyle="--", linewidth=1.0, alpha=0.5, zorder=3)

# Operational ceiling at 15/16 (same bound applies in composition)
ax.axhline(y=CEILING, color=C_CEILING, linestyle="--", linewidth=1.0, alpha=0.7, zorder=3)

ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.15, 1.15)
ax.set_xticks([-1, -0.5, 0, 0.5, 1])
ax.set_yticks([-1, -0.5, 0, 0.5, CEILING, 1])
ax.set_yticklabels([r"$-1$", r"$-\frac{1}{2}$", r"$0$",
                    r"$\frac{1}{2}$", r"$\frac{15}{16}$", r"$1$"])
ax.set_xlabel(r"$\Delta S_1$")
ax.set_ylabel(r"$\Delta S_2 = \tanh(\mathrm{atanh}(\Delta S_1) + \sigma_1)$")
ax.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#cccccc")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# ──────────────────────────────────────────────────────────────
# PANEL (c) — Jacobian (kinetic term) sech²(σ)
# ──────────────────────────────────────────────────────────────
ax = axes[2]
ax.set_title(r"(c) Jacobian (kinetic term)", pad=10)

sigma3 = np.linspace(-4, 4, 1000)
sech2 = 1.0 / np.cosh(sigma3) ** 2
ax.plot(sigma3, sech2, color=C_CURVE, linewidth=2.6, zorder=5)
ax.fill_between(sigma3, 0, sech2, color=C_CURVE, alpha=0.08, zorder=2)

# Emergence marker at σ* = ln(3), where tanh(σ*) = 4/5 = 0.800
ax.axvline(x=SIGMA_STAR, color=C_EMERGE, linestyle="--", linewidth=1.4, alpha=0.9, zorder=4)
ax.plot([SIGMA_STAR], [SECH2_STAR], marker="o",
        markersize=9, color=C_EMERGE, zorder=6,
        markeredgecolor="white", markeredgewidth=1.4)
ax.annotate(
    r"$\sigma^{*} = \ln 3$" + "\n" + r"$\tanh(\sigma^{*}) = \frac{4}{5}$",
    xy=(SIGMA_STAR, SECH2_STAR),
    xytext=(SIGMA_STAR + 0.4, SECH2_STAR + 0.25),
    arrowprops=dict(arrowstyle="->", color=C_EMERGE, lw=1.1),
    color=C_EMERGE, fontsize=10,
)

# Curve label
ax.text(
    -2.6, 0.75, r"$\mathrm{sech}^{2}(\sigma)$",
    color=C_CURVE, fontsize=13, fontweight="bold",
)

# The identity annotation at the bottom: tanh² + sech² = 1
ax.text(
    0, -0.14,
    r"$\tanh^{2}(\sigma) + \mathrm{sech}^{2}(\sigma) = 1$",
    color="#333333", fontsize=11, ha="center", style="italic",
    transform=ax.get_xaxis_transform(),
)

ax.set_xlim(-4.2, 4.2)
ax.set_ylim(0, 1.08)
ax.set_xticks([-4, -2, 0, 2, 4])
ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
ax.set_xlabel(r"$\sigma$")
ax.set_ylabel(r"$\mathrm{sech}^{2}(\sigma)$")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# ──────────────────────────────────────────────────────────────
# Save outputs (both formats, new filenames, do NOT overwrite
# the existing fig1_bounded_composition.png)
# ──────────────────────────────────────────────────────────────
plt.tight_layout()

png_path = OUT_DIR / "book-figure01.png"
svg_path = OUT_DIR / "book-figure01.svg"

fig.savefig(png_path, dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(svg_path, bbox_inches="tight", facecolor="white")
plt.close(fig)

print(f"Saved PNG: {png_path}")
print(f"Saved SVG: {svg_path}")
print()
print("Numerical verification:")
print(f"  15/16                 = {CEILING:.6f}")
print(f"  1 - 15/16             = {1 - CEILING:.6f}   (the 1/16)")
print(f"  sigma* = ln(3)        = {SIGMA_STAR:.6f}")
print(f"  tanh(sigma*)          = {np.tanh(SIGMA_STAR):.6f}   (should be 0.8)")
print(f"  sech^2(sigma*)        = {SECH2_STAR:.6f}   (= 9/25 = 0.36)")
print(f"  tanh^2 + sech^2 at 0  = {np.tanh(0)**2 + 1/np.cosh(0)**2:.6f}   (= 1)")
print(f"  tanh^2 + sech^2 at 2  = {np.tanh(2)**2 + 1/np.cosh(2)**2:.6f}   (= 1)")


