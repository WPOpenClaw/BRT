#!/usr/bin/env python3
"""
generate_figures.py — Publication figures for BRT external review.

Produces four figures for the core manuscript:
  Fig 1: Bounded composition (σ → tanh → ΔS)
  Fig 2: PG(2,F₃) incidence diagram with Schubert cells
  Fig 3: ΔS amplification window with emergence threshold
  Fig 4: Curvature profile K(σ) showing boundedness

Output: docs/figures/fig{1,2,3,4}.png (300 DPI, publication-ready)

Dependencies: matplotlib, numpy (both standard scientific Python)
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

# Global style
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.linewidth": 1.2,
    "lines.linewidth": 1.8,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.15,
})


# ================================================================
# FIGURE 1: Bounded Composition Schematic
# ================================================================
def fig1_bounded_composition():
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.5))

    # Panel A: tanh function
    ax = axes[0]
    sigma = np.linspace(-4, 4, 500)
    ds = np.tanh(sigma)
    ax.plot(sigma, ds, "k-", linewidth=2)
    ax.axhline(1, color="crimson", linestyle="--", linewidth=1, alpha=0.7)
    ax.axhline(-1, color="crimson", linestyle="--", linewidth=1, alpha=0.7)
    ax.axhline(0, color="gray", linestyle="-", linewidth=0.5, alpha=0.4)
    ax.axvline(0, color="gray", linestyle="-", linewidth=0.5, alpha=0.4)
    ax.fill_between(sigma, -1, 1, alpha=0.06, color="steelblue")
    ax.set_xlabel(r"$\sigma$ (rapidity)", fontsize=12)
    ax.set_ylabel(r"$\Delta S = \tanh(\sigma)$", fontsize=12)
    ax.set_title("(a) The bounded map", fontsize=12, fontweight="bold")
    ax.set_ylim(-1.3, 1.3)
    ax.set_xlim(-4, 4)
    ax.text(2.5, 0.85, r"$|\Delta S| < 1$", fontsize=13,
            color="steelblue", fontweight="bold")

    # Panel B: Composition law
    ax = axes[1]
    s1 = np.linspace(-3, 3, 300)
    s2_vals = [0.5, 1.0, 1.5, 2.0]
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"]
    for s2, c in zip(s2_vals, colors):
        composed = np.tanh(np.arctanh(np.tanh(s1)) + s2)
        ax.plot(np.tanh(s1), composed, color=c, linewidth=1.5,
                label=rf"$\sigma_2 = {s2}$")
    ax.plot([-1, 1], [-1, 1], "k--", linewidth=0.8, alpha=0.4)
    ax.axhline(1, color="crimson", linestyle="--", linewidth=0.8, alpha=0.5)
    ax.axhline(-1, color="crimson", linestyle="--", linewidth=0.8, alpha=0.5)
    ax.set_xlabel(r"$\Delta S_1$", fontsize=12)
    ax.set_ylabel(r"$\Delta S_1 \oplus \Delta S_2$", fontsize=12)
    ax.set_title("(b) Composition stays bounded", fontsize=12, fontweight="bold")
    ax.legend(fontsize=9, loc="lower right")
    ax.set_xlim(-1, 1)
    ax.set_ylim(-1.1, 1.1)

    # Panel C: Jacobian sech²(σ)
    ax = axes[2]
    jac = 1.0 / np.cosh(sigma)**2
    ax.plot(sigma, jac, "k-", linewidth=2)
    ax.fill_between(sigma, 0, jac, alpha=0.15, color="steelblue")
    # Mark emergence threshold
    sigma_star = np.arctanh(0.8)
    jac_star = 1.0 / np.cosh(sigma_star)**2
    ax.axvline(sigma_star, color="darkorange", linestyle="--", linewidth=1.2)
    ax.plot(sigma_star, jac_star, "o", color="darkorange", markersize=7)
    ax.annotate(r"$\sigma^* = \mathrm{atanh}(0.800)$",
                xy=(sigma_star, jac_star),
                xytext=(sigma_star + 0.8, jac_star + 0.15),
                fontsize=10, color="darkorange",
                arrowprops=dict(arrowstyle="->", color="darkorange"))
    ax.set_xlabel(r"$\sigma$", fontsize=12)
    ax.set_ylabel(r"$\mathrm{sech}^2(\sigma)$", fontsize=12)
    ax.set_title("(c) Jacobian (kinetic term)", fontsize=12, fontweight="bold")
    ax.set_xlim(-4, 4)
    ax.set_ylim(0, 1.1)

    fig.suptitle("Figure 1: Bounded Composition Law",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(OUT / "fig1_bounded_composition.png")
    plt.close(fig)
    print(f"  Fig 1 saved: {OUT / 'fig1_bounded_composition.png'}")


# ================================================================
# FIGURE 2: PG(2,F₃) Incidence Diagram
# ================================================================
def fig2_pg2f3():
    fig, ax = plt.subplots(1, 1, figsize=(7, 7))

    # PG(2,F₃): 13 points arranged for visual clarity
    # Use a circular layout with the flag point at center
    np.random.seed(42)

    # Place points: Cell₀ (1 pt) at center, Cell₁ (3 pts) inner ring,
    # Cell₂ (9 pts) outer ring
    positions = {}

    # Cell₀: flag point at center
    positions[0] = (0, 0)

    # Cell₁: 3 points on inner ring
    for i in range(3):
        angle = 2 * np.pi * i / 3 - np.pi / 2
        positions[i + 1] = (1.5 * np.cos(angle), 1.5 * np.sin(angle))

    # Cell₂: 9 points on outer ring
    for i in range(9):
        angle = 2 * np.pi * i / 9 - np.pi / 6
        positions[i + 4] = (3.2 * np.cos(angle), 3.2 * np.sin(angle))

    # Draw Schubert cell regions
    # Cell₀ region
    ax.add_patch(Circle((0, 0), 0.6, fill=True, facecolor="#e8f4fd",
                         edgecolor="#1f77b4", linewidth=2, alpha=0.5,
                         zorder=1))
    # Cell₁ region
    ax.add_patch(Circle((0, 0), 2.2, fill=True, facecolor="#fff3e0",
                         edgecolor="#ff7f0e", linewidth=1.5, alpha=0.2,
                         zorder=0))
    # Cell₂ is the outer region (implied)

    # Draw some incidence lines (each line has 4 points)
    # A few representative lines through the structure
    line_sets = [
        [0, 1, 4, 7],    # through flag point
        [0, 2, 5, 8],    # through flag point
        [0, 3, 6, 9],    # through flag point
        [1, 2, 3, 10],   # flag line (Cell₁ + 1 outer)
        [4, 5, 6, 11],   # outer line
        [7, 8, 9, 12],   # outer line
    ]

    line_colors = ["#aaaaaa"] * len(line_sets)
    line_colors[0] = "#1f77b4"
    line_colors[3] = "#ff7f0e"

    for idx, line in enumerate(line_sets):
        pts = [positions[p] for p in line]
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        # Sort by angle from centroid for smooth line
        cx, cy = np.mean(xs), np.mean(ys)
        angles = [np.arctan2(y - cy, x - cx) for x, y in zip(xs, ys)]
        order = np.argsort(angles)
        xs_sorted = [xs[i] for i in order]
        ys_sorted = [ys[i] for i in order]
        ax.plot(xs_sorted, ys_sorted, "-", color=line_colors[idx],
                linewidth=1.2, alpha=0.5, zorder=2)

    # Draw points
    cell_colors = {0: "#1f77b4", 1: "#ff7f0e", 2: "#2ca02c"}
    cell_labels = {0: r"Cell$_0$ (U(1))", 1: r"Cell$_1$ (SU(2))",
                   2: r"Cell$_2$ (SU(3))"}
    cell_sizes = {0: 200, 1: 150, 2: 120}

    for i, (x, y) in positions.items():
        if i == 0:
            cell = 0
        elif i <= 3:
            cell = 1
        else:
            cell = 2
        ax.scatter(x, y, s=cell_sizes[cell], c=cell_colors[cell],
                   edgecolors="black", linewidth=1.2, zorder=5)
        ax.annotate(str(i), (x, y), fontsize=8, ha="center", va="center",
                    fontweight="bold", color="white", zorder=6)

    # Legend
    for cell_id in [0, 1, 2]:
        ax.scatter([], [], s=cell_sizes[cell_id], c=cell_colors[cell_id],
                   edgecolors="black", linewidth=1.2,
                   label=f"{cell_labels[cell_id]}: {3**cell_id} pts")
    ax.legend(loc="upper right", fontsize=11, framealpha=0.9)

    # Annotations
    ax.text(-4.2, 4.2,
            "PG(2, $\\mathbb{F}_3$)\n"
            "13 points, 13 lines\n"
            "4 points per line\n"
            "Schubert: [1, 3, 9]",
            fontsize=10, va="top",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="lightyellow",
                      edgecolor="gray", alpha=0.9))

    ax.text(-4.2, -3.5,
            "Gauge group:\n"
            "SU(3) $\\times$ SU(2) $\\times$ U(1)\n"
            "12 = 13 $-$ 1 bosons",
            fontsize=10, va="top",
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#e8f8e8",
                      edgecolor="gray", alpha=0.9))

    ax.set_xlim(-5, 5)
    ax.set_ylim(-5, 5)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Figure 2: PG(2, $\\mathbb{F}_3$) — Internal Geometry of BRT",
                 fontsize=14, fontweight="bold", pad=15)

    fig.savefig(OUT / "fig2_pg2f3_incidence.png")
    plt.close(fig)
    print(f"  Fig 2 saved: {OUT / 'fig2_pg2f3_incidence.png'}")


# ================================================================
# FIGURE 3: ΔS Amplification Window + Pascal Loop
# ================================================================
def fig3_amplification():
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Panel A: Metric amplification
    ax = axes[0]
    ds = np.linspace(0, 0.999, 1000)
    amplification = 1.0 / (1.0 - ds**2)**2

    ax.semilogy(ds, amplification, "k-", linewidth=2)

    # Mark thresholds
    thresholds = {
        0.7807: ("tanh(π/3)", "#2ca02c"),
        0.7979: ("√(2/π)", "#ff7f0e"),
        0.800: ("Emergence", "#d62728"),
    }
    for val, (label, color) in thresholds.items():
        amp = 1.0 / (1.0 - val**2)**2
        ax.axvline(val, color=color, linestyle="--", linewidth=1.2, alpha=0.7)
        ax.plot(val, amp, "o", color=color, markersize=8, zorder=5)
        ax.annotate(f"{label}\n{val:.4f}",
                    xy=(val, amp), xytext=(val - 0.15, amp * 3),
                    fontsize=9, color=color, fontweight="bold",
                    arrowprops=dict(arrowstyle="->", color=color))

    # Shade emergence window
    ax.axvspan(0.800, 1.0, alpha=0.08, color="red")
    ax.text(0.88, 3, "Complexity\nwindow\n(width 1/5)",
            fontsize=10, ha="center", color="#d62728", fontweight="bold")

    ax.set_xlabel(r"$\Delta S$", fontsize=13)
    ax.set_ylabel(r"Metric amplification $\cosh^4(\sigma)$", fontsize=12)
    ax.set_title("(a) Poincaré metric amplification", fontsize=12,
                 fontweight="bold")
    ax.set_xlim(0, 1)
    ax.set_ylim(1, 1e4)
    ax.grid(True, alpha=0.3)

    # Panel B: Pascal self-consumption loop
    ax = axes[1]
    steps = [0, 1, 2, 3]
    l_vals = [0, 2, 10, 42]
    caps = [2, 10, 42, 170]
    saturation = [np.tanh(c / 118) for c in caps]

    # Bar chart of block capacities
    ax.bar(steps, caps, color=["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728"],
           edgecolor="black", linewidth=1.2, alpha=0.8)

    # Labels
    for i, (step, cap, ell) in enumerate(zip(steps, caps, l_vals)):
        ax.text(step, cap + 5, f"cap={cap}", ha="center", fontsize=10,
                fontweight="bold")
        ax.text(step, -12, f"l={ell}", ha="center", fontsize=10)

    # Saturation line
    ax2 = ax.twinx()
    ax2.plot(steps, saturation, "k-o", linewidth=2, markersize=8,
             label=r"tanh(cap/118)")
    ax2.axhline(0.800, color="#d62728", linestyle="--", linewidth=1.2)
    ax2.axhline(0.9, color="gray", linestyle=":", linewidth=1)
    ax2.set_ylabel(r"$\tanh(\mathrm{cap}/Z_{118})$", fontsize=12)
    ax2.set_ylim(0, 1.1)
    ax2.text(2.6, 0.82, "Emergence (0.800)", fontsize=9, color="#d62728")
    ax2.text(2.7, 0.92, "Saturation", fontsize=9, color="gray")

    ax.set_xlabel("Pascal loop step", fontsize=13)
    ax.set_ylabel("Block capacity", fontsize=12)
    ax.set_title("(b) Pascal self-consumption: 3 generations",
                 fontsize=12, fontweight="bold")
    ax.set_ylim(0, 200)

    # Annotation: the Answer
    ax.annotate("42\n(the Answer)",
                xy=(2, 42), xytext=(2.5, 100),
                fontsize=11, fontweight="bold", color="#2ca02c",
                arrowprops=dict(arrowstyle="->", color="#2ca02c", lw=1.5))

    fig.suptitle("Figure 3: Emergence Window and Pascal Loop",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(OUT / "fig3_amplification_pascal.png")
    plt.close(fig)
    print(f"  Fig 3 saved: {OUT / 'fig3_amplification_pascal.png'}")


# ================================================================
# FIGURE 4: Curvature Profile — Boundedness
# ================================================================
def fig4_curvature():
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

    sigma = np.linspace(-5, 5, 1000)

    # Panel A: Curvature K(σ) = -2 sech²(σ)
    ax = axes[0]
    K = -2.0 / np.cosh(sigma)**2
    ax.plot(sigma, K, "k-", linewidth=2)
    ax.fill_between(sigma, K, 0, alpha=0.1, color="steelblue")
    ax.axhline(0, color="gray", linewidth=0.5)

    # GR singularity comparison (schematic)
    sigma_gr = np.linspace(0.01, 5, 500)
    K_gr = -2.0 / sigma_gr**2  # schematic 1/r² divergence
    ax.plot(sigma_gr, K_gr, "r--", linewidth=1.5, alpha=0.6,
            label="GR (schematic, diverges)")
    ax.plot(-sigma_gr, K_gr, "r--", linewidth=1.5, alpha=0.6)

    ax.set_xlabel(r"$\sigma$ (rapidity)", fontsize=12)
    ax.set_ylabel(r"Gaussian curvature $K(\sigma)$", fontsize=12)
    ax.set_title("(a) BRT curvature is bounded", fontsize=12,
                 fontweight="bold")
    ax.set_xlim(-5, 5)
    ax.set_ylim(-10, 1)
    ax.legend(fontsize=10, loc="lower right")

    # Mark minimum curvature
    ax.annotate(r"$K_{\min} = -2$" + "\n(at σ=0)",
                xy=(0, -2), xytext=(1.5, -5),
                fontsize=11, fontweight="bold",
                arrowprops=dict(arrowstyle="->", lw=1.5))

    ax.text(-4.5, -8, "BRT: curvature\nbounded everywhere\n→ no singularity",
            fontsize=10, color="steelblue", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="white",
                      edgecolor="steelblue", alpha=0.9))

    # Panel B: Schwarzschild comparison
    ax = axes[1]
    # GR: g_tt = 1 - r_s/r (diverges at r = r_s)
    r = np.linspace(0.3, 5, 500)
    r_s = 1.0
    g_tt_gr = 1 - r_s / r

    # BRT: g_tt = 1 - tanh(σ) (never reaches 0)
    sigma_brt = np.linspace(0, 5, 500)
    g_tt_brt = 1 - np.tanh(sigma_brt)

    ax.plot(r, g_tt_gr, "r-", linewidth=2, label="GR: $g_{tt} = 1 - r_s/r$")
    ax.plot(sigma_brt, g_tt_brt, "b-", linewidth=2,
            label=r"BRT: $g_{tt} = 1 - \tanh(\sigma)$")
    ax.axhline(0, color="crimson", linestyle="--", linewidth=1, alpha=0.6)
    ax.axvline(1.0, color="crimson", linestyle=":", linewidth=1, alpha=0.4)

    ax.annotate("GR horizon\n(singularity)", xy=(1.0, 0),
                xytext=(2.0, -0.4), fontsize=10, color="red",
                arrowprops=dict(arrowstyle="->", color="red"))

    ax.annotate("BRT: g_tt > 0\nalways", xy=(3.0, 1 - np.tanh(3)),
                xytext=(3.5, 0.3), fontsize=10, color="blue",
                arrowprops=dict(arrowstyle="->", color="blue"))

    ax.set_xlabel(r"$r/r_s$ (GR) or $\sigma$ (BRT)", fontsize=12)
    ax.set_ylabel(r"$g_{tt}$", fontsize=12)
    ax.set_title("(b) No horizon in BRT", fontsize=12, fontweight="bold")
    ax.set_xlim(0, 5)
    ax.set_ylim(-0.6, 1.1)
    ax.legend(fontsize=10, loc="upper right")
    ax.grid(True, alpha=0.2)

    fig.suptitle("Figure 4: Curvature Boundedness and Singularity Prohibition",
                 fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(OUT / "fig4_curvature_boundedness.png")
    plt.close(fig)
    print(f"  Fig 4 saved: {OUT / 'fig4_curvature_boundedness.png'}")


# ================================================================
# MAIN
# ================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Generating BRT publication figures")
    print("=" * 60)
    fig1_bounded_composition()
    fig2_pg2f3()
    fig3_amplification()
    fig4_curvature()
    print("=" * 60)
    print(f"All figures saved to {OUT}")
    print("=" * 60)
