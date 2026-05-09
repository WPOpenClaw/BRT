#!/usr/bin/env python3
"""Generate computed visualizations for THE_GEOMETRIC_PERIODIC_TABLE.

Produces four PNG figures in docs/figures/:
  geometric_periodic_table_colored.png
  geometric_periodic_table_pg2f3.png
  geometric_periodic_table_state_space.png
  geometric_periodic_table_d2_propagation.png

Each figure is the visual companion to a section of
docs/THE_GEOMETRIC_PERIODIC_TABLE.md. Re-run after any
update to the framework-expression status of an element.

Companion to:
  - docs/THE_GEOMETRIC_PERIODIC_TABLE.md (consolidation)
  - docs/IRON_TRIAD.md (Cobalt at q^q analysis)
  - docs/MAXWELL_TENSOR_AND_THE_PERIODIC_TABLE.md (9 = 9 mapping)

Run with:
  python scripts/visualize_periodic_geometry.py [--out-dir DIR]

Usage:
  Default output: docs/figures/
  Override with: --out-dir <path>
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.patches as patches
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


# Framework constants
D = 4
Q = 3
PG_SIZE = Q * Q + Q + 1  # 13
AG_SIZE = Q * Q          # 9
D_OBS = 7
D_MAX = 11

# Colors (DERIVED = green, EXPLORATORY = orange, OPEN = grey)
COLOR_DERIVED = "#4daf4a"
COLOR_EXPLORATORY = "#ff7f00"
COLOR_OPEN = "#999999"
COLOR_NOBLE = "#a6cee3"
COLOR_TRIAD = "#e31a1c"
COLOR_BG = "#f5f5f5"


# Element data
# Each row: (Z, symbol, period, group, expression_status)
# expression_status ∈ {"DERIVED", "EXPLORATORY", "OPEN"}
ELEMENTS: list[tuple[int, str, int, int, str]] = [
    # Period 1
    (1, "H", 1, 1, "DERIVED"),
    (2, "He", 1, 18, "DERIVED"),
    # Period 2
    (3, "Li", 2, 1, "DERIVED"), (4, "Be", 2, 2, "DERIVED"),
    (5, "B", 2, 13, "DERIVED"), (6, "C", 2, 14, "DERIVED"),
    (7, "N", 2, 15, "DERIVED"), (8, "O", 2, 16, "DERIVED"),
    (9, "F", 2, 17, "DERIVED"), (10, "Ne", 2, 18, "DERIVED"),
    # Period 3
    (11, "Na", 3, 1, "DERIVED"), (12, "Mg", 3, 2, "DERIVED"),
    (13, "Al", 3, 13, "DERIVED"), (14, "Si", 3, 14, "DERIVED"),
    (15, "P", 3, 15, "DERIVED"), (16, "S", 3, 16, "DERIVED"),
    (17, "Cl", 3, 17, "DERIVED"), (18, "Ar", 3, 18, "DERIVED"),
    # Period 4
    (19, "K", 4, 1, "EXPLORATORY"), (20, "Ca", 4, 2, "EXPLORATORY"),
    (21, "Sc", 4, 3, "EXPLORATORY"), (22, "Ti", 4, 4, "EXPLORATORY"),
    (23, "V", 4, 5, "EXPLORATORY"), (24, "Cr", 4, 6, "EXPLORATORY"),
    (25, "Mn", 4, 7, "EXPLORATORY"),
    (26, "Fe", 4, 8, "DERIVED"),
    (27, "Co", 4, 9, "DERIVED"),
    (28, "Ni", 4, 10, "DERIVED"),
    (29, "Cu", 4, 11, "EXPLORATORY"), (30, "Zn", 4, 12, "EXPLORATORY"),
    (31, "Ga", 4, 13, "EXPLORATORY"), (32, "Ge", 4, 14, "EXPLORATORY"),
    (33, "As", 4, 15, "EXPLORATORY"), (34, "Se", 4, 16, "EXPLORATORY"),
    (35, "Br", 4, 17, "EXPLORATORY"), (36, "Kr", 4, 18, "DERIVED"),
    # Period 5
    (37, "Rb", 5, 1, "OPEN"), (38, "Sr", 5, 2, "OPEN"),
    (39, "Y", 5, 3, "OPEN"), (40, "Zr", 5, 4, "OPEN"),
    (41, "Nb", 5, 5, "OPEN"), (42, "Mo", 5, 6, "OPEN"),
    (43, "Tc", 5, 7, "OPEN"),
    (44, "Ru", 5, 8, "EXPLORATORY"),
    (45, "Rh", 5, 9, "EXPLORATORY"),
    (46, "Pd", 5, 10, "OPEN"),
    (47, "Ag", 5, 11, "OPEN"), (48, "Cd", 5, 12, "OPEN"),
    (49, "In", 5, 13, "OPEN"), (50, "Sn", 5, 14, "OPEN"),
    (51, "Sb", 5, 15, "OPEN"), (52, "Te", 5, 16, "OPEN"),
    (53, "I", 5, 17, "OPEN"), (54, "Xe", 5, 18, "DERIVED"),
    # Period 6 (lanthanides at row 8 in standard 18-col layout)
    (55, "Cs", 6, 1, "OPEN"), (56, "Ba", 6, 2, "OPEN"),
    (57, "La", 8, 3, "OPEN"),  # f-block placeholder col; rendered separately
    (72, "Hf", 6, 4, "OPEN"), (73, "Ta", 6, 5, "OPEN"),
    (74, "W", 6, 6, "OPEN"), (75, "Re", 6, 7, "OPEN"),
    (76, "Os", 6, 8, "OPEN"),
    (77, "Ir", 6, 9, "EXPLORATORY"),
    (78, "Pt", 6, 10, "EXPLORATORY"),
    (79, "Au", 6, 11, "OPEN"), (80, "Hg", 6, 12, "OPEN"),
    (81, "Tl", 6, 13, "OPEN"), (82, "Pb", 6, 14, "OPEN"),
    (83, "Bi", 6, 15, "OPEN"), (84, "Po", 6, 16, "OPEN"),
    (85, "At", 6, 17, "OPEN"), (86, "Rn", 6, 18, "OPEN"),
    # Period 7
    (87, "Fr", 7, 1, "OPEN"), (88, "Ra", 7, 2, "OPEN"),
    (89, "Ac", 9, 3, "OPEN"),  # f-block placeholder col
    (104, "Rf", 7, 4, "OPEN"), (105, "Db", 7, 5, "OPEN"),
    (106, "Sg", 7, 6, "OPEN"), (107, "Bh", 7, 7, "OPEN"),
    (108, "Hs", 7, 8, "OPEN"), (109, "Mt", 7, 9, "OPEN"),
    (110, "Ds", 7, 10, "OPEN"), (111, "Rg", 7, 11, "OPEN"),
    (112, "Cn", 7, 12, "OPEN"), (113, "Nh", 7, 13, "OPEN"),
    (114, "Fl", 7, 14, "OPEN"), (115, "Mc", 7, 15, "OPEN"),
    (116, "Lv", 7, 16, "OPEN"), (117, "Ts", 7, 17, "OPEN"),
    (118, "Og", 7, 18, "DERIVED"),
]


def color_for_status(status: str) -> str:
    """Map status to fill color."""
    return {
        "DERIVED": COLOR_DERIVED,
        "EXPLORATORY": COLOR_EXPLORATORY,
        "OPEN": COLOR_OPEN,
    }.get(status, COLOR_OPEN)


def figure_periodic_table(out_path: Path) -> None:
    """Figure 1: Standard periodic table colored by framework-expression status."""
    fig, ax = plt.subplots(figsize=(20, 11))
    cell_size = 0.95

    for z, symbol, period, group, status in ELEMENTS:
        x = group - 0.5
        y = -period + 0.5
        color = color_for_status(status)

        # Highlight noble gases with thicker blue border
        if group == 18:
            edge_color, edge_width = COLOR_NOBLE, 3.0
        # Highlight iron-group triads with thick red border
        elif (period == 4 and group in (8, 9, 10)) or \
             (period == 5 and group in (8, 9, 10)) or \
             (period == 6 and group in (8, 9, 10)):
            edge_color, edge_width = COLOR_TRIAD, 3.0
        else:
            edge_color, edge_width = "black", 0.5

        rect = patches.Rectangle(
            (x - cell_size / 2, y - cell_size / 2),
            cell_size, cell_size,
            facecolor=color, edgecolor=edge_color, linewidth=edge_width
        )
        ax.add_patch(rect)
        ax.text(x, y + 0.20, str(z), ha="center", va="center",
                fontsize=8, color="black")
        ax.text(x, y - 0.10, symbol, ha="center", va="center",
                fontsize=11, fontweight="bold", color="black")

    # Title
    ax.text(9, 1.5,
            "The Geometric Periodic Table — DERIVED / EXPLORATORY / OPEN",
            ha="center", va="center", fontsize=18, fontweight="bold")
    ax.text(9, 0.9,
            f"(d={D}, q={Q}, |PG(2,F_3)|={PG_SIZE}, |AG(2,F_3)|={AG_SIZE}, "
            f"d_obs={D_OBS}, d_max={D_MAX})",
            ha="center", va="center", fontsize=12, style="italic")

    # Legend
    legend_handles = [
        patches.Patch(facecolor=COLOR_DERIVED, edgecolor="black",
                      label="DERIVED (framework expression closed)"),
        patches.Patch(facecolor=COLOR_EXPLORATORY, edgecolor="black",
                      label="EXPLORATORY (candidate, plausible)"),
        patches.Patch(facecolor=COLOR_OPEN, edgecolor="black",
                      label="OPEN (no expression yet)"),
        Line2D([0], [0], color=COLOR_NOBLE, linewidth=3,
               label="Noble gas (group 18)"),
        Line2D([0], [0], color=COLOR_TRIAD, linewidth=3,
               label="Iron-group triad (groups 8-9-10)"),
    ]
    ax.legend(handles=legend_handles, loc="lower center",
              bbox_to_anchor=(0.5, -0.06), ncol=5, fontsize=10,
              frameon=True, framealpha=0.9)

    ax.set_xlim(0, 19)
    ax.set_ylim(-9.5, 2.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(COLOR_BG)

    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def figure_pg2f3(out_path: Path) -> None:
    """Figure 2: PG(2, F_3) projective plane with 13 points labeled with framework numbers."""
    fig, ax = plt.subplots(figsize=(11, 11))

    # 13 points arranged: 9 affine (3x3 grid) + 4 line-at-infinity (around)
    # Affine plane AG(2,F_3): 3x3 grid
    affine_points = [
        (0, 0), (1, 0), (2, 0),
        (0, 1), (1, 1), (2, 1),
        (0, 2), (1, 2), (2, 2),
    ]
    # Line at infinity: 4 points around the affine plane
    infinity_points = [
        (3.0, 1.0),    # horizontal direction
        (1.0, 3.0),    # vertical direction
        (-1.0, 1.0),   # main diagonal direction
        (1.0, -1.0),   # anti-diagonal direction
    ]

    # Plot affine points (filled circles)
    for i, (x, y) in enumerate(affine_points):
        ax.scatter(x, y, s=900, c=COLOR_DERIVED, edgecolors="black",
                   linewidths=2, zorder=3)
        ax.text(x, y - 0.3, f"AG[{i}]", ha="center", va="top", fontsize=9)

    # Plot line-at-infinity points
    for i, (x, y) in enumerate(infinity_points):
        ax.scatter(x, y, s=900, c=COLOR_TRIAD, edgecolors="black",
                   linewidths=2, zorder=3, marker="s")
        ax.text(x, y - 0.35, f"inf[{i}]", ha="center", va="top",
                fontsize=9, color=COLOR_TRIAD)

    # Annotations
    ax.text(1, 3.7,
            "PG(2, F_3) — the projective plane",
            ha="center", va="center", fontsize=16, fontweight="bold")
    ax.text(1, 3.3,
            "13 points = 9 affine (AG, green circles) + "
            "4 line-at-infinity (red squares)",
            ha="center", va="center", fontsize=11, style="italic")

    # Legend / framework-number annotations
    annotations = [
        (-2.5, 2.0, "|AG| = q² = 9", COLOR_DERIVED),
        (-2.5, 1.6, "  → Z_Ar = 2|AG| = 18", "black"),
        (-2.5, 1.2, "  → 9 Maxwell components (T^μν)", "black"),
        (-2.5, 0.6, "|PG| = q² + q + 1 = 13", COLOR_TRIAD),
        (-2.5, 0.2, "  → Z_Al = 13 = |PG|", "black"),
        (-2.5, -0.2, "  → Z_Fe = 26 = 2|PG|", "black"),
        (-2.5, -0.6, "  → Z_Pt = 78 = 6|PG|", "black"),
        (-2.5, -1.2, "Δ = |PG| − |AG| = q + 1 = d", "black"),
        (-2.5, -1.6, "  → Z_Fe − Z_Ar = 8 = 2d", "black"),
    ]
    for x, y, text, color in annotations:
        ax.text(x, y, text, ha="left", va="center", fontsize=10, color=color)

    ax.set_xlim(-3.0, 4.0)
    ax.set_ylim(-2.0, 4.0)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(COLOR_BG)

    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def figure_state_space(out_path: Path) -> None:
    """Figure 3: 256 = 2^(2d) state space — matter + antimatter + dark."""
    fig, ax = plt.subplots(figsize=(14, 8))

    # Draw three blocks: matter (118), antimatter (118), dark (20)
    # x-axis = state count, side-by-side
    matter_x_start, matter_count = 0, 118
    anti_x_start, anti_count = 118, 118
    dark_x_start, dark_count = 236, 20

    # Matter block (top half, +Z direction)
    for i in range(matter_count):
        ax.add_patch(patches.Rectangle(
            (matter_x_start + i, 0), 1, 1,
            facecolor=COLOR_DERIVED, edgecolor="black", linewidth=0.3
        ))

    # Antimatter block (top half mirrored, -Z direction)
    for i in range(anti_count):
        ax.add_patch(patches.Rectangle(
            (anti_x_start + i, 0), 1, 1,
            facecolor=COLOR_EXPLORATORY, edgecolor="black", linewidth=0.3
        ))

    # Dark block (top half, residual)
    for i in range(dark_count):
        ax.add_patch(patches.Rectangle(
            (dark_x_start + i, 0), 1, 1,
            facecolor=COLOR_OPEN, edgecolor="black", linewidth=0.3
        ))

    # EM barrier between matter and antimatter (sech² profile)
    barrier_x = anti_x_start
    ax.axvline(x=barrier_x, ymin=0.0, ymax=1.0, color=COLOR_TRIAD,
               linewidth=4, linestyle="--", zorder=5)
    ax.text(barrier_x, 1.3, "EM barrier", ha="center", va="bottom",
            fontsize=10, color=COLOR_TRIAD, fontweight="bold")

    # Boundary between antimatter and dark
    boundary_x = dark_x_start
    ax.axvline(x=boundary_x, ymin=0.0, ymax=1.0, color="black",
               linewidth=2, linestyle="-.", zorder=5)
    ax.text(boundary_x, 1.3, "anti / dark", ha="center", va="bottom",
            fontsize=10, color="black")

    # Section labels
    ax.text(matter_x_start + matter_count / 2, -0.6,
            f"Matter\nZ = 1 to 118\n({matter_count} states)",
            ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(anti_x_start + anti_count / 2, -0.6,
            f"Antimatter\nZ = -1 to -118\n({anti_count} states)",
            ha="center", va="top", fontsize=12, fontweight="bold")
    ax.text(dark_x_start + dark_count / 2, -0.6,
            f"Dark\nresidual\n({dark_count} states)",
            ha="center", va="top", fontsize=12, fontweight="bold")

    # Title
    total = matter_count + anti_count + dark_count
    ax.text(128, 2.4,
            f"The Full State Space: 2^(2d) = 2^{2*D} = {2**(2*D)} = "
            f"{matter_count} + {anti_count} + {dark_count}",
            ha="center", va="center", fontsize=16, fontweight="bold")
    ax.text(128, 1.9,
            f"gap99 derives all three components from d=4 algebra. "
            f"Total = {total}.",
            ha="center", va="center", fontsize=11, style="italic")

    ax.set_xlim(-5, total + 5)
    ax.set_ylim(-2, 3)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_facecolor(COLOR_BG)

    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def figure_d2_propagation(out_path: Path) -> None:
    """Figure 4: d=2 → d=4 → periodic table derivation chain."""
    fig, ax = plt.subplots(figsize=(14, 9))

    # Boxes for each layer
    layers = [
        (0.5, 7.5, 13, 1.0,
         "d = 2  —  Photon carrier (the wave-substrate)",
         COLOR_DERIVED,
         "EM photon. Maxwell equations. The d=2 carrier triplet theorem (12/12 PASS)."),
        (0.5, 5.5, 13, 1.0,
         "d = 4  —  Matter manifold (where chemistry lives)",
         COLOR_DERIVED,
         "Pascal at d=4. The 7-period structure. PG(2,F_3) projective plane."),
        (0.5, 3.5, 13, 1.0,
         "d = 4 algebra  —  PG(2, F_3) cells, AG(2, F_3) points",
         COLOR_DERIVED,
         "|PG|=13, |AG|=9. Z_Fe = 2|PG|. Z_Ar = 2|AG|. Iron triad at q^q."),
        (0.5, 1.5, 13, 1.0,
         "Periodic table  —  Z = 1 to 118 (matter); Z = -1 to -118 (antimatter); 20 dark",
         COLOR_DERIVED,
         "256 = 2^(2d). gap44, gap51, gap99. The visible record of d=2 carrier propagation."),
    ]

    for x, y, w, h, title, color, subtitle in layers:
        rect = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.05",
            facecolor=color, edgecolor="black", linewidth=2
        )
        ax.add_patch(rect)
        ax.text(x + w / 2, y + h * 0.7, title, ha="center", va="center",
                fontsize=13, fontweight="bold")
        ax.text(x + w / 2, y + h * 0.25, subtitle, ha="center", va="center",
                fontsize=9, style="italic")

    # Arrows between layers
    for arrow_y in (7.4, 5.4, 3.4):
        ax.annotate("", xy=(7, arrow_y - 0.85), xytext=(7, arrow_y),
                    arrowprops=dict(arrowstyle="->", lw=2.5,
                                    color="black"))

    # Title
    ax.text(7, 9.0,
            "From d=2 to the Periodic Table — the derivation chain",
            ha="center", va="center", fontsize=16, fontweight="bold")
    ax.text(7, 8.5,
            "Why physical matter is geometrically computable: "
            "d=2 is the carrier, d=4 is the manifold, "
            "the periodic table is the visible record.",
            ha="center", va="center", fontsize=10, style="italic")

    # Side annotation
    side_text = (
        "d=2 carrier triplet theorem:\n"
        "  • 12/12 PASS, FALSIF=0\n"
        "  • Three cross-substrate phases\n"
        "    (Grok / Gemini / Copilot)\n"
        "    all complete with zero\n"
        "    counter-examples.\n"
        "\n"
        "Without the d=2 carrier:\n"
        "  • Pascal's triangle at d=4\n"
        "    still computes 118.\n"
        "  • But no chemistry is observed.\n"
        "  • No matter / antimatter\n"
        "    separation.\n"
        "  • No observer.\n"
        "\n"
        "With d=2: every algebraic\n"
        "identity propagates as a\n"
        "physical measurement."
    )
    ax.text(0.3, 0.3, side_text, ha="left", va="bottom",
            fontsize=8, family="monospace",
            bbox=dict(boxstyle="round,pad=0.3",
                      facecolor=COLOR_BG, edgecolor="black", linewidth=0.5))

    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9.5)
    ax.set_aspect("auto")
    ax.axis("off")
    ax.set_facecolor("white")

    plt.tight_layout()
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    """Generate all four figures."""
    parser = argparse.ArgumentParser(
        description="Generate THE_GEOMETRIC_PERIODIC_TABLE figures."
    )
    parser.add_argument(
        "--out-dir", default="docs/figures",
        help="Output directory for PNG files (default: docs/figures)"
    )
    args = parser.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    figures: list[tuple[str, callable]] = [
        ("geometric_periodic_table_colored.png", figure_periodic_table),
        ("geometric_periodic_table_pg2f3.png", figure_pg2f3),
        ("geometric_periodic_table_state_space.png", figure_state_space),
        ("geometric_periodic_table_d2_propagation.png", figure_d2_propagation),
    ]

    print(f"Generating {len(figures)} figures in {out_dir}/")
    for filename, fn in figures:
        out_path = out_dir / filename
        fn(out_path)
        size_kb = out_path.stat().st_size / 1024
        print(f"  [OK] {filename}  ({size_kb:.1f} KB)")

    # Sanity stats
    derived = sum(1 for _, _, _, _, s in ELEMENTS if s == "DERIVED")
    exploratory = sum(1 for _, _, _, _, s in ELEMENTS if s == "EXPLORATORY")
    open_count = sum(1 for _, _, _, _, s in ELEMENTS if s == "OPEN")
    total = len(ELEMENTS)

    print()
    print("Element status (matter table, Z = 1 to 118):")
    print(f"  DERIVED:     {derived:3d} / {total}")
    print(f"  EXPLORATORY: {exploratory:3d} / {total}")
    print(f"  OPEN:        {open_count:3d} / {total}")
    print()
    print("State-space identity check:")
    print(f"  2^(2d) = 2^{2 * D} = {2 ** (2 * D)}")
    print(f"  Matter + Antimatter + Dark = 118 + 118 + 20 = {118 + 118 + 20}")
    assert 2 ** (2 * D) == 256
    assert 118 + 118 + 20 == 256
    print("  Identity holds.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
