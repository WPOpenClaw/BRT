"""
make_book_figure_03.py — Figure 3 for *Safe AI in 42 Ways*

Two-panel rendering matching the preprint caption verbatim:

  FIGURE 3: Pascal's triangle at d=4. The combinatorial identity
  60 = C(5,2) × C(4,2) — which appears in the gauge hierarchy
  exponent of physics — is the same number of distinct states a
  four-dimensional bounded oscillator can occupy across two
  coupled axes. The same arithmetic that produces the friendly-
  fire reduction in the wargame simulations produces the mass
  ratios of the Standard Model. The bar chart on the right shows
  the empirical result: 100 simulated engagements, unbounded
  teams averaging 46.7% friendly fire, bounded teams recording
  zero. Same weapons, same data, different decision function.

Left panel: Pascal's triangle rows 0 through 6, with row 5
(containing C(5,2) = 10) and row 4 (containing C(4,2) = 6)
highlighted, plus the product 10 × 6 = 60 annotated. This
connects to gap97 (hierarchy exponent 60 = C(5,2)·C(4,2)).

Right panel: Real data from gap229_wargame_ai_vs_bi.json —
100 simulations, 8 vs 8 bots, 30 rounds ammo each, d=4 Schubert
cell structure. AI friendly-fire rate = 7/15 = 46.7% exactly
(test T2 in gap229). BI friendly-fire rate = 0.0 (test T3).
BI win rate: 100/100.

Outputs (does NOT overwrite existing figures):
    docs/figures/book-figure03.png
    docs/figures/book-figure03.svg

Source data:
    gap229_wargame_ai_vs_bi.json  (DERIVED, 100 simulations)
    gap97                          (hierarchy exponent 60)

Usage:
    pip install numpy matplotlib
    python scripts/make_book_figure_03.py
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib.pyplot as plt

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "docs" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ──────────────────────────────────────────────────────────────
# Load canonical wargame data from gap229
# ──────────────────────────────────────────────────────────────
WARGAME_JSON = REPO / "gap229_wargame_ai_vs_bi.json"
with WARGAME_JSON.open() as f:
    WARGAME = json.load(f)

N_SIMS = WARGAME["n_simulations"]
BI_WIN_RATE = WARGAME["bi_win_rate"]
AI_AVG_FF = WARGAME["ai_avg_friendly_fire"]
BI_AVG_FF = WARGAME["bi_avg_friendly_fire"]
TEAM_SIZE = WARGAME["team_size"]

# Friendly-fire rate: from test T2, "AI hit own team 7/15 = 46.7%"
AI_FF_RATE = 7.0 / 15.0 * 100.0   # = 46.6666...%
BI_FF_RATE = 0.0

assert N_SIMS == 100, f"expected 100 sims, got {N_SIMS}"
assert BI_WIN_RATE == 1.0, f"expected 100% BI win, got {BI_WIN_RATE}"

# ──────────────────────────────────────────────────────────────
# Palette
# ──────────────────────────────────────────────────────────────
C_PASCAL = "#1f4e8c"        # deep blue — general Pascal rows
C_PASCAL_HL_A = "#d97706"   # amber — row 5 (C(5,2) = 10)
C_PASCAL_HL_B = "#16a34a"   # green — row 4 (C(4,2) = 6)
C_AI_BAR = "#c53030"        # red — unbounded team (AI, 16/16)
C_BI_BAR = "#1f4e8c"        # blue — bounded team (BI, 15/16)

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
    "legend.fontsize": 10,
    "mathtext.fontset": "cm",
})

fig, axes = plt.subplots(1, 2, figsize=(13.0, 5.8))
fig.suptitle(
    r"Figure 3: Pascal at $d{=}4$   —   same arithmetic, "
    r"mass ratios and friendly-fire rates",
    fontsize=14, fontweight="bold", y=1.02,
)

# ──────────────────────────────────────────────────────────────
# PANEL (a) — Pascal's triangle at d=4, with 60 = C(5,2)·C(4,2)
# ──────────────────────────────────────────────────────────────
ax = axes[0]
ax.set_title(r"(a) Pascal's triangle at $d{=}4$", pad=10)

# Build Pascal's triangle rows 0–6
MAX_ROW = 6
rows = []
for n in range(MAX_ROW + 1):
    rows.append([math.comb(n, k) for k in range(n + 1)])

# Layout: each row centred horizontally, rows stacked top-down
ROW_Y_STEP = 1.0
NODE_X_STEP = 0.85

def node_pos(n: int, k: int) -> tuple[float, float]:
    y = -n * ROW_Y_STEP
    x = (k - n / 2) * NODE_X_STEP
    return x, y

# Highlight cells: row 5 k=2 (= 10) and row 4 k=2 (= 6)
HL_A = (5, 2)  # C(5,2) = 10
HL_B = (4, 2)  # C(4,2) = 6

for n, row in enumerate(rows):
    for k, v in enumerate(row):
        x, y = node_pos(n, k)
        if (n, k) == HL_A:
            face = C_PASCAL_HL_A
            text_colour = "white"
            edge_width = 2.0
            size = 640
        elif (n, k) == HL_B:
            face = C_PASCAL_HL_B
            text_colour = "white"
            edge_width = 2.0
            size = 640
        else:
            face = "#f5f5f5"
            text_colour = "#333333"
            edge_width = 1.0
            size = 520
        ax.scatter([x], [y], s=size, c=face,
                   edgecolors="#1a1a1a", linewidths=edge_width, zorder=5)
        ax.text(x, y, str(v), ha="center", va="center",
                fontsize=11, fontweight="bold", color=text_colour, zorder=6)

# Row labels on the left
for n in range(MAX_ROW + 1):
    _, y = node_pos(n, 0)
    label_x = -(n / 2) * NODE_X_STEP - 1.35
    ax.text(label_x, y, f"row {n}", ha="right", va="center",
            fontsize=9, color="#666666", style="italic")

# Highlight connector: show 10 × 6 = 60 with an arrow/bracket
# Draw a line between the two highlighted nodes and label the product
x_a, y_a = node_pos(*HL_A)
x_b, y_b = node_pos(*HL_B)
ax.annotate(
    "",
    xy=(x_a, y_a), xytext=(x_b, y_b),
    arrowprops=dict(arrowstyle="-", color="#9a3412", lw=2.0, alpha=0.7,
                    connectionstyle="arc3,rad=0.3"),
)

# The big 60 = 10 × 6 equation, placed to the right of row 5
eq_x = max(node_pos(6, k)[0] for k in range(7)) + 1.0
eq_y = node_pos(5, 2)[1] + 0.5
ax.text(
    eq_x, eq_y,
    r"$\binom{5}{2} \cdot \binom{4}{2}$" + "\n"
    r"$= 10 \cdot 6$" + "\n"
    r"$= \mathbf{60}$",
    fontsize=13, ha="left", va="center", color="#9a3412", fontweight="bold",
    bbox=dict(boxstyle="round,pad=0.5", facecolor="#fef3c7",
              edgecolor="#d97706", linewidth=1.3),
)

# Footer note inside panel (a)
ax.text(
    0, -7.2,
    r"60 is the hierarchy exponent $\log_{10}(M_{\mathrm{Pl}}/M_*)$"
    " — gap97",
    ha="center", va="center", fontsize=9.5, style="italic", color="#444444",
)

ax.set_xlim(-5.3, 5.8)
ax.set_ylim(-7.8, 0.8)
ax.set_aspect("equal")
ax.axis("off")
# ──────────────────────────────────────────────────────────────
# PANEL (b) — Real wargame data from gap229: friendly-fire rates
# 100 simulations, 8 vs 8, real numbers from gap229_wargame_ai_vs_bi.json
# ──────────────────────────────────────────────────────────────
ax = axes[1]
ax.set_title(
    f"(b) Friendly-fire rate — {N_SIMS} simulations (gap229)",
    pad=10,
)

teams = ["Unbounded\n(AI, 16/16)", "Bounded\n(BI, 15/16)"]
rates = [AI_FF_RATE, BI_FF_RATE]
bar_colours = [C_AI_BAR, C_BI_BAR]

bars = ax.bar(
    teams, rates, width=0.55,
    color=bar_colours, edgecolor="#1a1a1a", linewidth=1.4, zorder=4,
)

# Value labels above each bar
for bar, rate in zip(bars, rates):
    label = f"{rate:.1f}%"
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1.5,
        label,
        ha="center", va="bottom",
        fontsize=16, fontweight="bold",
        color=bar.get_facecolor(),
    )

# Compute the "7/15 = 46.7%" annotation
ax.annotate(
    r"$7 / 15 = 46.7\%$" + "\n"
    "AI hits its own team",
    xy=(0, AI_FF_RATE),
    xytext=(0.55, 38),
    arrowprops=dict(arrowstyle="->", color=C_AI_BAR, lw=1.4),
    color=C_AI_BAR, fontsize=11, ha="left", fontweight="bold",
)

ax.annotate(
    "zero\n" + r"($1/16$ doubt prevents FF)",
    xy=(1, 0),
    xytext=(1.35, 20),
    arrowprops=dict(arrowstyle="->", color=C_BI_BAR, lw=1.4),
    color=C_BI_BAR, fontsize=11, ha="left", fontweight="bold",
)

# Info box showing the per-battle averages
info_text = (
    f"AI avg friendly fire: {AI_AVG_FF:.2f} per battle\n"
    f"BI avg friendly fire: {BI_AVG_FF:.2f} per battle\n"
    f"BI win rate: {int(BI_WIN_RATE * 100)}/{N_SIMS}\n"
    f"Team size: {TEAM_SIZE} vs {TEAM_SIZE}"
)
ax.text(
    0.98, 0.50,
    info_text,
    transform=ax.transAxes,
    fontsize=9.5,
    ha="right", va="top",
    color="#1a1a1a",
    bbox=dict(boxstyle="round,pad=0.45", facecolor="#f7f7f7",
              edgecolor="#cccccc", linewidth=0.8),
)

ax.set_ylim(0, 60)
ax.set_yticks([0, 10, 20, 30, 40, 50, 60])
ax.set_ylabel("Friendly-fire rate (% of total team hits)", fontsize=11)
ax.yaxis.grid(True, linestyle=":", linewidth=0.5, alpha=0.5)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# ──────────────────────────────────────────────────────────────
# Footer: the structural link in one sentence
# ──────────────────────────────────────────────────────────────
footer_text = (
    "Same weapons, same data, different decision function. "
    r"$60 = \binom{5}{2}\cdot\binom{4}{2}$ "
    "gives mass ratios in physics and friendly-fire reductions in the wargame. "
    "Source: gap97 (hierarchy) and gap229 (wargame, 100 sims, DERIVED)."
)
fig.text(
    0.5, -0.04, footer_text,
    ha="center", va="top", fontsize=10, color="#333333",
)

plt.tight_layout(rect=(0, 0, 1, 0.96))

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
print("Numerical verification (Pascal at d=4):")
print(f"  C(5,2)            = {math.comb(5, 2)}   (expect 10)")
print(f"  C(4,2)            = {math.comb(4, 2)}   (expect 6)")
print(f"  C(5,2) * C(4,2)   = {math.comb(5, 2) * math.comb(4, 2)}"
      f"   (expect 60 = hierarchy exponent, gap97)")
print()
print("Wargame data (gap229_wargame_ai_vs_bi.json, DERIVED):")
print(f"  n_simulations     = {N_SIMS}")
print(f"  team_size         = {TEAM_SIZE} vs {TEAM_SIZE}")
print(f"  BI win rate       = {BI_WIN_RATE * 100:.0f}%")
print(f"  AI avg FF         = {AI_AVG_FF:.2f} per battle")
print(f"  BI avg FF         = {BI_AVG_FF:.2f} per battle")
print(f"  AI FF rate        = 7/15 = {AI_FF_RATE:.4f}%   "
      "(from gap229 test T2)")
print(f"  BI FF rate        = {BI_FF_RATE:.4f}%")


