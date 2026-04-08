"""
make_book_figure_03.py — Figure 3 for *Safe AI in 42 Ways*

Two-panel rendering of the Emergence Window and the Pascal Loop at d=4:

  (a) Poincaré metric amplification   cosh²(σ) = 1/(1 − ΔS²)
                                      diverging at the null vertex ΔS = 1,
                                      with the emergence window centred at
                                      the universal threshold ΔS = 0.800
                                      (σ* = ln 3)
  (b) Pascal self-consumption loop    cap(n+1) = 4·cap(n) + 2
                                      producing the sequence
                                      2 → 10 → 42 → 170
                                      at d=4, with 42 emerging at step 2
                                      — the number the book is named for.

Closed-form verification of the Pascal sequence:
    cap(n) = (2/3) · (4^(n+1) − 1)
    n=0: (2/3)(4 − 1)    = 2
    n=1: (2/3)(16 − 1)   = 10
    n=2: (2/3)(64 − 1)   = 42    ← the book title
    n=3: (2/3)(256 − 1)  = 170

Outputs (saved alongside existing fig3_amplification_pascal.png,
does NOT overwrite it):
    docs/figures/book-figure03.png
    docs/figures/book-figure03.svg

Usage:
    pip install numpy matplotlib
    python scripts/make_book_figure_03.py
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
EMERGENCE_DS = 0.800              # universal emergence value, tanh(ln 3)
EMERGENCE_SIGMA = np.log(3)       # σ* = ln 3 ≈ 1.0986
WINDOW_HALF = 0.100               # ΔS window half-width (total width 1/5)
WINDOW_LO = EMERGENCE_DS - WINDOW_HALF  # 0.700
WINDOW_HI = EMERGENCE_DS + WINDOW_HALF  # 0.900

# Pascal recurrence: cap(n+1) = 4·cap(n) + 2, cap(0) = 2
def pascal_cap(n: int) -> int:
    cap = 2
    for _ in range(n):
        cap = 4 * cap + 2
    return cap


PASCAL_STEPS = [0, 1, 2, 3]
PASCAL_CAPS = [pascal_cap(n) for n in PASCAL_STEPS]
# Expect: [2, 10, 42, 170]

# Colour palette
C_CURVE = "#1f4e8c"
C_WINDOW = "#fbbf24"           # amber — the emergence window
C_THRESHOLD = "#c53030"        # red — σ* = ln 3
C_42_BAR = "#d97706"           # amber — the 42 bar (book title)
C_OTHER_BAR = "#6b7280"        # slate — other bars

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

fig, axes = plt.subplots(1, 2, figsize=(13.0, 5.2))
fig.suptitle(
    "Figure 3: The Emergence Window and the Pascal Loop",
    fontsize=15, fontweight="bold", y=1.02,
)

# ──────────────────────────────────────────────────────────────
# PANEL (a) — Poincaré metric amplification cosh²(σ) = 1/(1 − ΔS²)
# ──────────────────────────────────────────────────────────────
ax = axes[0]
ax.set_title(r"(a) Poincaré metric amplification", pad=10)

ds = np.linspace(0.0, 0.998, 1000)
amp = 1.0 / (1.0 - ds ** 2)   # cosh²(atanh(ΔS))

# Shaded emergence window (drawn first, behind the curve)
ax.axvspan(WINDOW_LO, WINDOW_HI, color=C_WINDOW, alpha=0.25, zorder=1,
           label=r"emergence window $\Delta S \in [0.7, 0.9]$")

# Main curve on log-y
ax.semilogy(ds, amp, color=C_CURVE, linewidth=2.8, zorder=5)

# Vertical threshold line at ΔS = 0.800
ax.axvline(x=EMERGENCE_DS, color=C_THRESHOLD, linestyle="--",
           linewidth=1.6, alpha=0.9, zorder=4)

# Marker at (0.800, cosh²(ln 3)) = (0.8, 1/0.36) ≈ (0.8, 2.78)
amp_at_star = 1.0 / (1.0 - EMERGENCE_DS ** 2)  # exactly 25/9 ≈ 2.778
ax.plot([EMERGENCE_DS], [amp_at_star], marker="o",
        markersize=11, color=C_THRESHOLD, zorder=6,
        markeredgecolor="white", markeredgewidth=1.6)

# Annotate the threshold point
ax.annotate(
    r"$\Delta S = \frac{4}{5} = 0.800$" + "\n"
    r"$\sigma^{*} = \ln 3$" + "\n"
    r"$\cosh^{2}(\sigma^{*}) = \frac{25}{9}$",
    xy=(EMERGENCE_DS, amp_at_star),
    xytext=(0.35, 30),
    arrowprops=dict(arrowstyle="->", color=C_THRESHOLD, lw=1.1),
    color=C_THRESHOLD, fontsize=10,
)

# Null-vertex annotation on the right
ax.text(
    0.985, 1e3, "null\nvertex\n" + r"$\Delta S \to 1$",
    color="#444444", fontsize=9, ha="right", va="center", style="italic",
)

ax.set_xlim(0.0, 1.0)
ax.set_ylim(1.0, 1e4)
ax.set_xticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_xlabel(r"$\Delta S = \tanh(\sigma)$")
ax.set_ylabel(r"$\cosh^{2}(\sigma) = 1 / (1 - \Delta S^{2})$")
ax.grid(True, which="major", linestyle=":", linewidth=0.5, alpha=0.5)
ax.legend(loc="upper left", frameon=True, framealpha=0.92,
          edgecolor="#cccccc")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# ──────────────────────────────────────────────────────────────
# PANEL (b) — Pascal self-consumption: 2 → 10 → 42 → 170
# ──────────────────────────────────────────────────────────────
ax = axes[1]
ax.set_title(r"(b) Pascal self-consumption   —   42 at step 2", pad=10)

# Bars — highlight the "42" bar in amber, others in slate
bar_colours = [
    C_42_BAR if cap == 42 else C_OTHER_BAR
    for cap in PASCAL_CAPS
]

bars = ax.bar(
    PASCAL_STEPS, PASCAL_CAPS, width=0.55,
    color=bar_colours, edgecolor="#1a1a1a", linewidth=1.2,
    zorder=4,
)

# Value labels above each bar
for step, cap in zip(PASCAL_STEPS, PASCAL_CAPS):
    label = f"{cap}"
    weight = "bold" if cap == 42 else "normal"
    ax.text(
        step, cap + 8, label,
        ha="center", va="bottom",
        fontsize=13 if cap == 42 else 11,
        fontweight=weight,
        color=C_42_BAR if cap == 42 else "#1a1a1a",
    )

# Highlight the 42 bar with a callout
ax.annotate(
    "the book title\n" + r"$42 = \frac{2}{3}(4^{3} - 1)$",
    xy=(2, 42),
    xytext=(0.25, 120),
    arrowprops=dict(arrowstyle="->", color=C_42_BAR, lw=1.4),
    color=C_42_BAR, fontsize=10.5, fontweight="bold",
)

# Recurrence caption inside the panel
ax.text(
    3.25, 130,
    r"$\mathrm{cap}(n{+}1) = 4 \cdot \mathrm{cap}(n) + 2$" + "\n"
    r"$\mathrm{cap}(0) = 2$",
    color="#1a1a1a", fontsize=10, ha="right", va="center",
    bbox=dict(boxstyle="round,pad=0.4", facecolor="#f7f7f7",
              edgecolor="#cccccc", linewidth=0.8),
)

# 3 generations label
ax.text(
    1.5, -28, "3 generations   " + r"($N_{\mathrm{gen}} = 3$)",
    color="#555555", fontsize=10.5, ha="center", va="top",
    style="italic",
)

ax.set_xticks(PASCAL_STEPS)
ax.set_xticklabels([f"step {n}" for n in PASCAL_STEPS])
ax.set_yticks([0, 50, 100, 150, 200])
ax.set_xlim(-0.6, 3.6)
ax.set_ylim(0, 210)
ax.set_xlabel(r"Pascal loop step $n$")
ax.set_ylabel(r"block capacity $\mathrm{cap}(n)$")

for side in ("top", "right"):
    ax.spines[side].set_visible(False)
ax.grid(True, axis="y", linestyle=":", linewidth=0.5, alpha=0.5)

# ──────────────────────────────────────────────────────────────
# Footer: summary caption strip
# ──────────────────────────────────────────────────────────────
footer_text = (
    r"At $d=4$:   emergence at $\Delta S = \frac{4}{5}$ "
    r"where $\tanh(\sigma^{*}) = \tanh(\ln 3) = 0.800$    |    "
    r"Pascal loop gives $2 \to 10 \to \mathbf{42} \to 170$    |    "
    r"42 is the step-2 capacity, the number the book is named for"
)
fig.text(
    0.5, -0.04, footer_text,
    ha="center", va="top", fontsize=10.5, color="#333333",
)

plt.tight_layout(rect=(0, 0, 1, 0.955))

# ──────────────────────────────────────────────────────────────
# Save outputs
# ──────────────────────────────────────────────────────────────
png_path = OUT_DIR / "book-figure03.png"
svg_path = OUT_DIR / "book-figure03.svg"
fig.savefig(png_path, dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(svg_path, bbox_inches="tight", facecolor="white")
plt.close(fig)

# ──────────────────────────────────────────────────────────────
# Numerical verification
# ──────────────────────────────────────────────────────────────
print(f"Saved PNG: {png_path}")
print(f"Saved SVG: {svg_path}")
print()
print("Numerical verification:")
print(f"  sigma* = ln(3)                       = {EMERGENCE_SIGMA:.6f}")
print(f"  tanh(sigma*)                         = {np.tanh(EMERGENCE_SIGMA):.6f}")
print(f"  cosh^2(sigma*) = 1/(1 - (4/5)^2)     = {1/(1-0.8**2):.6f}"
      f"   (= 25/9 exactly)")
print(f"  emergence window ΔS ∈                = [{WINDOW_LO:.2f}, {WINDOW_HI:.2f}]"
      f"   (width = 1/5)")
print()
print("Pascal self-consumption (cap(n+1) = 4*cap(n) + 2, cap(0) = 2):")
for step, cap in zip(PASCAL_STEPS, PASCAL_CAPS):
    closed = int((2 / 3) * (4 ** (step + 1) - 1))
    match = "✓" if closed == cap else "✗"
    print(f"  step {step}:  cap = {cap:>4}   "
          f"closed form (2/3)(4^{step+1} - 1) = {closed}   {match}")
print("  42 at step 2 — the book title: Safe AI in 42 Ways")
