"""
make_book_figure_04.py — Figure 4 for *Safe AI in 42 Ways*

Two-panel rendering of the BRT curvature result:

  (a) BRT curvature is bounded        K(σ) = -2·sech²(σ), bounded
                                      everywhere, K_min = -2 at σ = 0.
                                      No singularity, no divergence.
  (b) No horizon in BRT               g_tt comparison:
                                      - GR (Schwarzschild): g_tt = 1 - r_s/r
                                        diverges, zero at r = r_s (horizon)
                                      - BRT: g_tt = 1 - tanh²(σ) = sech²(σ)
                                        strictly positive for all finite σ
                                      No event horizon. No singularity.

The BRT curvature formula K = -2·sech²(σ) is the Gaussian curvature
of the Poincaré disk in rapidity coordinates. It is bounded
everywhere by K_min = -2 at σ = 0. The Schwarzschild metric, by
contrast, diverges at r = r_s (the event horizon). BRT does not
have this pathology because the bound is structural.

Outputs (saved alongside existing fig4_curvature_boundedness.png,
does NOT overwrite it):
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
# Constants and palette
# ──────────────────────────────────────────────────────────────
K_MIN = -2.0                  # BRT minimum Gaussian curvature at σ = 0

C_BRT = "#1f4e8c"             # deep blue — BRT
C_GR = "#c53030"              # red — General Relativity / Schwarzschild
C_SHADE = "#1f4e8c"           # BRT fill
C_HORIZON = "#c53030"         # GR horizon
C_SAFE_ZONE = "#86efac"       # light green — BRT safe region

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
    "Figure 4: Curvature Boundedness and Singularity Prohibition",
    fontsize=15, fontweight="bold", y=1.02,
)

# ──────────────────────────────────────────────────────────────
# PANEL (a) — BRT Gaussian curvature K(σ) = -2·sech²(σ)
# ──────────────────────────────────────────────────────────────
ax = axes[0]
ax.set_title(r"(a) BRT curvature is bounded", pad=10)

sigma = np.linspace(-5, 5, 1000)
K_brt = -2.0 / np.cosh(sigma) ** 2  # K = -2 sech²(σ)

# BRT curve
ax.plot(sigma, K_brt, color=C_BRT, linewidth=2.8, zorder=5,
        label=r"BRT:   $K(\sigma) = -2\,\mathrm{sech}^{2}(\sigma)$")
ax.fill_between(sigma, K_brt, 0, color=C_SHADE, alpha=0.10, zorder=2)

# Minimum marker at σ = 0, K = -2
ax.plot([0], [K_MIN], marker="o", markersize=11,
        color=C_BRT, markeredgecolor="white", markeredgewidth=1.6, zorder=6)
ax.annotate(
    r"$K_{\min} = -2$" + "\n" + r"at $\sigma = 0$",
    xy=(0, K_MIN),
    xytext=(1.2, -2.7),
    arrowprops=dict(arrowstyle="->", color=C_BRT, lw=1.1),
    color=C_BRT, fontsize=10.5, fontweight="bold",
)

# GR schematic — a dashed curve that diverges at σ = 0 to show
# the contrast. This is illustrative only; BRT has no such blow-up.
gr_illustrative = -2.0 / (np.abs(sigma) + 0.05)
ax.plot(sigma, gr_illustrative, color=C_GR, linestyle="--",
        linewidth=1.6, alpha=0.7, zorder=4,
        label=r"GR (schematic): diverges at origin")

# Safe-zone annotation
ax.text(
    -4.6, -0.55,
    "BRT curvature bounded\neverywhere → no singularity",
    color=C_BRT, fontsize=10, ha="left", va="center", style="italic",
    bbox=dict(boxstyle="round,pad=0.35", facecolor=C_SAFE_ZONE,
              edgecolor="#16a34a", linewidth=0.9, alpha=0.75),
)

ax.set_xlim(-5, 5)
ax.set_ylim(-9, 0.4)
ax.set_xticks([-4, -2, 0, 2, 4])
ax.set_yticks([0, -2, -4, -6, -8])
ax.set_xlabel(r"$\sigma$   (rapidity)")
ax.set_ylabel(r"Gaussian curvature $K(\sigma)$")
ax.axhline(y=0, color="#888888", linewidth=0.8, alpha=0.6, zorder=1)
ax.axvline(x=0, color="#888888", linewidth=0.8, alpha=0.6, zorder=1)
ax.legend(loc="lower right", frameon=True, framealpha=0.92,
          edgecolor="#cccccc")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# ──────────────────────────────────────────────────────────────
# PANEL (b) — No horizon in BRT: g_tt comparison
# ──────────────────────────────────────────────────────────────
ax = axes[1]
ax.set_title(r"(b) No horizon in BRT", pad=10)

# GR: g_tt = 1 - r_s/r  (Schwarzschild, in units of r_s = 1)
r_over_rs = np.linspace(0.05, 5.0, 1000)
gtt_gr = 1.0 - 1.0 / r_over_rs

# BRT: g_tt = 1 - tanh²(σ) = sech²(σ), always positive
# Using the same horizontal axis as a comparison, mapping
# r/r_s = 1 + σ so that "σ = 0" sits at "r = r_s" for visual alignment
# (schematic — the two geometries are not literally on the same axis)
sigma_b = r_over_rs - 1.0
gtt_brt = 1.0 / np.cosh(sigma_b) ** 2  # sech²

# Safe zone shading (BRT stays positive everywhere)
ax.axhspan(0, 1.5, xmin=0, xmax=1, color=C_SAFE_ZONE, alpha=0.15, zorder=1)

# GR curve
ax.plot(r_over_rs, gtt_gr, color=C_GR, linewidth=2.8, zorder=5,
        label=r"GR:   $g_{tt} = 1 - r_{s}/r$")

# BRT curve
ax.plot(r_over_rs, gtt_brt, color=C_BRT, linewidth=2.8, zorder=5,
        label=r"BRT:   $g_{tt} = 1 - \tanh^{2}(\sigma) = \mathrm{sech}^{2}(\sigma)$")

# GR horizon at r = r_s (where g_tt = 0)
ax.axvline(x=1.0, color=C_HORIZON, linestyle=":",
           linewidth=1.6, alpha=0.8, zorder=3)
ax.text(
    1.05, -0.55,
    "GR horizon\n" + r"$r = r_{s}$",
    color=C_HORIZON, fontsize=10, ha="left", va="center",
    fontweight="bold", style="italic",
)

# Mark the zero crossing of GR at r = r_s
ax.plot([1.0], [0.0], marker="o", markersize=10,
        color=C_GR, markeredgecolor="white", markeredgewidth=1.6, zorder=6)

# BRT stays strictly positive annotation
ax.annotate(
    r"BRT: $g_{tt} > 0$" + "\n" + "always strictly positive\nno event horizon",
    xy=(2.8, 1.0 / np.cosh(2.8 - 1.0) ** 2),
    xytext=(3.2, 0.7),
    arrowprops=dict(arrowstyle="->", color=C_BRT, lw=1.1),
    color=C_BRT, fontsize=10, ha="left", fontweight="bold",
)

ax.axhline(y=0, color="#555555", linewidth=0.9, alpha=0.7, zorder=2)

ax.set_xlim(0.0, 5.0)
ax.set_ylim(-1.2, 1.4)
ax.set_xticks([0, 1, 2, 3, 4, 5])
ax.set_yticks([-1, -0.5, 0, 0.5, 1])
ax.set_xlabel(r"$r/r_{s}$  (GR)   or   $1 + \sigma$  (BRT, schematic)")
ax.set_ylabel(r"$g_{tt}$")
ax.legend(loc="lower right", frameon=True, framealpha=0.92,
          edgecolor="#cccccc")
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# ──────────────────────────────────────────────────────────────
# Footer: the structural result in one sentence
# ──────────────────────────────────────────────────────────────
footer_text = (
    r"BRT: $K(\sigma) = -2\,\mathrm{sech}^{2}(\sigma)$, bounded by "
    r"$K_{\min} = -2$ at $\sigma = 0$; "
    r"$g_{tt} = \mathrm{sech}^{2}(\sigma) > 0$ for all finite $\sigma$.   "
    "No singularity. No horizon. No divergence. The bound is structural."
)
fig.text(
    0.5, -0.04, footer_text,
    ha="center", va="top", fontsize=10.5, color="#333333",
)

plt.tight_layout(rect=(0, 0, 1, 0.955))

# ──────────────────────────────────────────────────────────────
# Save outputs
# ──────────────────────────────────────────────────────────────
png_path = OUT_DIR / "book-figure04.png"
svg_path = OUT_DIR / "book-figure04.svg"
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
print(f"  K(0)         = -2*sech^2(0)     = {-2 / np.cosh(0)**2:.6f}   "
      f"(= -2 exactly)")
print(f"  K(1)         = -2*sech^2(1)     = {-2 / np.cosh(1)**2:.6f}")
print(f"  K(2)         = -2*sech^2(2)     = {-2 / np.cosh(2)**2:.6f}")
print(f"  K(5)         = -2*sech^2(5)     = {-2 / np.cosh(5)**2:.6e}"
      f"   (bounded, near 0)")
print()
print("BRT g_tt = sech^2(sigma), always strictly positive:")
for s in [-3, -1, 0, 1, 3]:
    gtt = 1 / np.cosh(s) ** 2
    print(f"  g_tt(sigma = {s:+d})    = {gtt:.6f}   "
          f"(> 0: {gtt > 0})")
print()
print("GR Schwarzschild g_tt = 1 - r_s/r for comparison:")
for r in [0.5, 0.9, 1.0, 1.1, 2.0, 5.0]:
    gtt_gr = 1.0 - 1.0 / r
    note = "  (horizon!)" if r == 1.0 else ""
    print(f"  g_tt(r/r_s = {r})      = {gtt_gr:+.4f}{note}")
print()
print("Conclusion: BRT has NO horizon and NO singularity anywhere.")

