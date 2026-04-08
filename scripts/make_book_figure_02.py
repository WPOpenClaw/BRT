"""
make_book_figure_02.py — Figure 2 for *Safe AI in 42 Ways*

PG(2, F₃) — the projective plane of order three. 13 points, 13 lines,
4 points per line, 4 lines per point, decomposed by Schubert cells
[1, 3, 9] into the Standard Model gauge group U(1) × SU(2) × SU(3).

Matches the (corrected) book caption:

  FIGURE 2: PG(2,F₃) — the projective plane of order three. There are
  13 points and 13 lines. Each pair of points lies on a line; each
  pair of lines meets at a point. Four points per line; four lines
  pass through each point. The Standard Model's gauge group
  SU(3) × SU(2) × U(1) comes from here, as Schubert cells [1, 3, 9].
  The 16 states of a d=4 system fit in this structure: one null
  vertex, fifteen accessible. The count gives 15/16.

Note: a projective plane cannot be drawn with straight Euclidean lines
passing through all 4 points on each line. Lines are therefore drawn
as smooth Bezier curves through their 4 points. This is a schematic
rendering of the abstract incidence structure, not an embedding.

Outputs (saved alongside existing fig2_pg2f3_incidence.png, does NOT
overwrite it):
    docs/figures/book-figure02.png   (300 dpi print-ready)
    docs/figures/book-figure02.svg   (vector for Photoshop)

Usage:
    pip install numpy matplotlib
    python scripts/make_book_figure_02.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from collections import Counter

from matplotlib.patches import Circle, FancyBboxPatch, PathPatch
from matplotlib.path import Path as MplPath

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "docs" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ──────────────────────────────────────────────────────────────
# The 13 lines of PG(2, F₃) as quadruples of point indices.
# Each of the 13 points appears in exactly 4 lines, and each line
# contains exactly 4 points. Any two points lie on exactly 1 line;
# any two lines meet at exactly 1 point.
#
# Verified structure (Steiner system S(2, 4, 13)):
# ──────────────────────────────────────────────────────────────
LINES: list[tuple[int, int, int, int]] = [
    (0, 1, 2, 3),     # line through the Cell_0 + Cell_1 points
    (0, 4, 5, 6),     # through Cell_0 and the "north" outer cluster
    (0, 7, 8, 9),     # through Cell_0 and the "southwest" cluster
    (0, 10, 11, 12),  # through Cell_0 and the "southeast" cluster
    (1, 4, 7, 10),
    (1, 5, 8, 11),
    (1, 6, 9, 12),
    (2, 4, 8, 12),
    (2, 5, 9, 10),
    (2, 6, 7, 11),
    (3, 4, 9, 11),
    (3, 5, 7, 12),
    (3, 6, 8, 10),
]

# ──────────────────────────────────────────────────────────────
# Point coordinates — symmetric 3-fold layout
# Cell_0 at centre, Cell_1 as inner triangle, Cell_2 as 3 outer
# clusters of 3 points each (aligned with the inner triangle).
# ──────────────────────────────────────────────────────────────
R_INNER = 0.95
R_OUTER = 2.10
CLUSTER_SPREAD = 0.42  # angular spread of each outer cluster of 3

# The 3 inner directions (Cell_1 points) at 90°, 210°, 330°
INNER_ANGLES = np.array([90, 210, 330], dtype=float)


def _polar(angle_deg: float, r: float) -> tuple[float, float]:
    a = np.deg2rad(angle_deg)
    return r * np.cos(a), r * np.sin(a)


POINTS: dict[int, tuple[float, float]] = {}

# Cell_0 (1 point, U(1))
POINTS[0] = (0.0, 0.0)

# Cell_1 (3 points, SU(2)) — inner triangle
POINTS[1] = _polar(INNER_ANGLES[0], R_INNER)
POINTS[2] = _polar(INNER_ANGLES[1], R_INNER)
POINTS[3] = _polar(INNER_ANGLES[2], R_INNER)

# Cell_2 (9 points, SU(3)) — three clusters of 3, aligned with inner
# triangle. Each cluster sits on the outer ring directly outboard of
# an inner-triangle point, spread by CLUSTER_SPREAD radians.
OUTER_OFFSETS = np.rad2deg(np.array([-CLUSTER_SPREAD, 0.0, CLUSTER_SPREAD]))

# Cluster 1 (points 4, 5, 6) around inner angle 90°
for i, off in enumerate(OUTER_OFFSETS):
    POINTS[4 + i] = _polar(INNER_ANGLES[0] + off, R_OUTER)
# Cluster 2 (points 7, 8, 9) around inner angle 210°
for i, off in enumerate(OUTER_OFFSETS):
    POINTS[7 + i] = _polar(INNER_ANGLES[1] + off, R_OUTER)
# Cluster 3 (points 10, 11, 12) around inner angle 330°
for i, off in enumerate(OUTER_OFFSETS):
    POINTS[10 + i] = _polar(INNER_ANGLES[2] + off, R_OUTER)

# ──────────────────────────────────────────────────────────────
# Cell assignment for colouring
# ──────────────────────────────────────────────────────────────
CELL_0 = {0}
CELL_1 = {1, 2, 3}
CELL_2 = set(range(4, 13))

# Palette
C_CELL0 = "#1f4e8c"    # deep blue — U(1)
C_CELL1 = "#d97706"    # amber — SU(2)
C_CELL2 = "#16a34a"    # green — SU(3)
C_LINE_HIGHLIGHT_A = "#c53030"  # red — the "4 points" demo line
C_LINE_HIGHLIGHT_B = "#7c3aed"  # purple — second demo line
C_LINE_FADED = "#d0d0d0"
C_POINT_EDGE = "#1a1a1a"


def point_cell(idx: int) -> str:
    if idx in CELL_0:
        return "cell0"
    if idx in CELL_1:
        return "cell1"
    return "cell2"


def point_colour(idx: int) -> str:
    return {"cell0": C_CELL0, "cell1": C_CELL1, "cell2": C_CELL2}[point_cell(idx)]

# ──────────────────────────────────────────────────────────────
# Line rendering: smooth Bezier through the 4 points of a line.
# A projective line in PG(2, F₃) is not Euclidean-straight — it is
# an incidence relation among 4 points. We render it as a smooth
# curve that visibly passes through each of its 4 points.
# ──────────────────────────────────────────────────────────────


def _sort_points_for_curve(indices: tuple[int, ...]) -> list[int]:
    """Sort the 4 points of a line to produce a smooth curve.

    Sorting by angle around the centroid gives a non-self-intersecting
    path that visits all 4 points in a visually sensible order.
    """
    pts = [POINTS[i] for i in indices]
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)

    def angle(i: int) -> float:
        x, y = POINTS[i]
        return float(np.arctan2(y - cy, x - cx))

    return sorted(indices, key=angle)


def _bezier_through_points(indices: list[int]) -> MplPath:
    """Build a smooth Bezier path that visits all 4 ordered points."""
    pts = [POINTS[i] for i in indices]

    verts = [pts[0]]
    codes = [MplPath.MOVETO]

    for i in range(len(pts) - 1):
        p0 = np.array(pts[i])
        p1 = np.array(pts[i + 1])
        # Offset the control points perpendicular to the segment
        # to give the path a gentle curvature
        direction = p1 - p0
        normal = np.array([-direction[1], direction[0]])
        norm = np.linalg.norm(normal)
        if norm > 1e-9:
            normal = normal / norm
        # Curvature strength proportional to segment length, modest
        curve = 0.12 * np.linalg.norm(direction)
        ctrl1 = tuple(p0 + 0.35 * direction + curve * normal)
        ctrl2 = tuple(p1 - 0.35 * direction + curve * normal)
        verts.extend([ctrl1, ctrl2, tuple(p1)])
        codes.extend([MplPath.CURVE4, MplPath.CURVE4, MplPath.CURVE4])

    return MplPath(verts, codes)


def draw_line(ax, indices: tuple[int, ...], colour: str,
              linewidth: float, alpha: float, zorder: int) -> None:
    """Draw one projective line as a smooth curve through its 4 points."""
    ordered = _sort_points_for_curve(indices)
    path = _bezier_through_points(ordered)
    patch = PathPatch(
        path, facecolor="none", edgecolor=colour,
        linewidth=linewidth, alpha=alpha, zorder=zorder,
    )
    ax.add_patch(patch)


# ──────────────────────────────────────────────────────────────
# Style
# ──────────────────────────────────────────────────────────────
plt.rcParams.update({
    "font.family": "serif",
    "font.size": 11,
    "axes.linewidth": 1.1,
    "axes.titlesize": 14,
    "mathtext.fontset": "cm",
})

fig, ax = plt.subplots(figsize=(10.0, 9.0))
fig.suptitle(
    r"Figure 2: $\mathrm{PG}(2, \mathbb{F}_3)$   —   "
    "13 points, 13 lines, Schubert cells $[1, 3, 9]$",
    fontsize=14, fontweight="bold", y=0.96,
)

ax.set_aspect("equal")
ax.set_xlim(-4.6, 4.6)
ax.set_ylim(-4.85, 3.9)
ax.axis("off")

# ──────────────────────────────────────────────────────────────
# Draw all 13 lines faded (the full incidence structure, subtle)
# ──────────────────────────────────────────────────────────────
for line_indices in LINES:
    draw_line(ax, line_indices, C_LINE_FADED,
              linewidth=1.0, alpha=0.55, zorder=2)

# ──────────────────────────────────────────────────────────────
# Highlight TWO lines to show:
#   A) "4 points per line" — Line {0,1,2,3} — red
#   B) "two lines meet at exactly one point" — Line {0,4,5,6} — purple
# Both pass through point 0 so their intersection is visibly unique.
# ──────────────────────────────────────────────────────────────
HIGHLIGHT_A = (0, 1, 2, 3)
HIGHLIGHT_B = (0, 4, 5, 6)

draw_line(ax, HIGHLIGHT_A, C_LINE_HIGHLIGHT_A,
          linewidth=2.8, alpha=0.9, zorder=4)
draw_line(ax, HIGHLIGHT_B, C_LINE_HIGHLIGHT_B,
          linewidth=2.8, alpha=0.9, zorder=4)

# Ring the intersection point (point 0) to show "meet at exactly one point"
circle = Circle(POINTS[0], 0.26, fill=False,
                edgecolor="#1a1a1a", linewidth=1.8, zorder=6)
ax.add_patch(circle)

# ──────────────────────────────────────────────────────────────
# Draw the 13 points on top of the lines
# ──────────────────────────────────────────────────────────────
for idx in range(13):
    x, y = POINTS[idx]
    colour = point_colour(idx)
    ax.plot(
        x, y, marker="o", markersize=18, markerfacecolor=colour,
        markeredgecolor=C_POINT_EDGE, markeredgewidth=1.4, zorder=7,
    )
    # Point label inside the marker (white text)
    ax.text(
        x, y, str(idx), color="white", fontsize=9,
        ha="center", va="center", fontweight="bold", zorder=8,
    )

# ──────────────────────────────────────────────────────────────
# Legend — Schubert cell colour key
# ──────────────────────────────────────────────────────────────
legend_x = 3.15
legend_y_top = 3.55
legend_dy = 0.45

legend_entries = [
    (C_CELL0, r"$\mathrm{Cell}_0$   1 point   $\;\;U(1)$"),
    (C_CELL1, r"$\mathrm{Cell}_1$   3 points   $SU(2)$"),
    (C_CELL2, r"$\mathrm{Cell}_2$   9 points   $SU(3)$"),
]
for i, (colour, label) in enumerate(legend_entries):
    yy = legend_y_top - i * legend_dy
    ax.plot([legend_x], [yy], marker="o", markersize=14,
            markerfacecolor=colour, markeredgecolor=C_POINT_EDGE,
            markeredgewidth=1.2, zorder=8)
    ax.text(legend_x + 0.32, yy, label, va="center", ha="left",
            fontsize=10, zorder=8)

# ──────────────────────────────────────────────────────────────
# Annotations for the two highlighted lines
# ──────────────────────────────────────────────────────────────
ax.text(
    -4.4, 3.55, r"$\mathbf{Line\ A}$   4 points per line",
    color=C_LINE_HIGHLIGHT_A, fontsize=11, fontweight="bold",
    va="center", ha="left",
)
ax.text(
    -4.4, 3.10, r"$\mathbf{Line\ B}$   any two lines meet",
    color=C_LINE_HIGHLIGHT_B, fontsize=11, fontweight="bold",
    va="center", ha="left",
)
ax.text(
    -4.4, 2.65, "at exactly one point  →  point 0",
    color="#1a1a1a", fontsize=10, va="center", ha="left", style="italic",
)

# ──────────────────────────────────────────────────────────────
# Bottom info box — counts, gauge group, 15/16 derivation
# ──────────────────────────────────────────────────────────────
info_text = (
    r"$|\mathrm{PG}(2,\mathbb{F}_3)| = q^2 + q + 1 = 13$   at $q=3$"
    "\n"
    r"$13$ points, $13$ lines.   $4$ points per line.   $4$ lines per point."
    "\n"
    r"Schubert decomposition $[1, 3, 9] \;\rightarrow\; "
    r"U(1)\times SU(2)\times SU(3)$"
    "\n"
    r"$13 - 1 = 12$ gauge bosons   $(1 + 3 + 8)$"
    "\n"
    r"At $d=4$:   $2^d = 16$ states   $=$   $15$ accessible $+$ "
    r"$1$ null vertex   $\Rightarrow\; \frac{15}{16}$"
)
bbox = FancyBboxPatch(
    (-4.45, -4.80), 8.95, 1.70,
    boxstyle="round,pad=0.18,rounding_size=0.08",
    linewidth=1.0, edgecolor="#888888", facecolor="#f7f7f7", zorder=1,
)
ax.add_patch(bbox)
ax.text(
    0.0, -3.95, info_text,
    color="#1a1a1a", fontsize=10.5, va="center", ha="center",
    zorder=2,
)

plt.tight_layout(rect=(0, 0, 1, 0.955))

# ──────────────────────────────────────────────────────────────
# Save outputs (new filenames, do NOT overwrite existing
# fig2_pg2f3_incidence.png)
# ──────────────────────────────────────────────────────────────
png_path = OUT_DIR / "book-figure02.png"
svg_path = OUT_DIR / "book-figure02.svg"

fig.savefig(png_path, dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(svg_path, bbox_inches="tight", facecolor="white")
plt.close(fig)

# ──────────────────────────────────────────────────────────────
# Verify the incidence structure numerically
# ──────────────────────────────────────────────────────────────
print(f"Saved PNG: {png_path}")
print(f"Saved SVG: {svg_path}")
print()
print("Structure verification:")
print(f"  Number of points:            {len(POINTS)}")
print(f"  Number of lines:             {len(LINES)}")

# Each point should appear in exactly 4 lines
count_per_point: Counter[int] = Counter()
for line in LINES:
    for p in line:
        count_per_point[p] += 1
lines_per_point_set = set(count_per_point.values())
print(f"  Lines through each point:    {sorted(lines_per_point_set)}")

# Each line should have exactly 4 points
points_per_line_set = {len(line) for line in LINES}
print(f"  Points per line:             {sorted(points_per_line_set)}")

# Any two points should share exactly one line
n = 13
ok_pairs = 0
bad_pairs = 0
for a in range(n):
    for b in range(a + 1, n):
        shared = sum(1 for line in LINES if a in line and b in line)
        if shared == 1:
            ok_pairs += 1
        else:
            bad_pairs += 1
print(f"  Point-pairs sharing 1 line:  {ok_pairs} / {ok_pairs + bad_pairs}")

# Schubert decomposition
print(f"  Cell_0 size:                 {len(CELL_0)}  (should be 1)")
print(f"  Cell_1 size:                 {len(CELL_1)}  (should be 3)")
print(f"  Cell_2 size:                 {len(CELL_2)}  (should be 9)")
print(f"  Schubert sum:                {len(CELL_0) + len(CELL_1) + len(CELL_2)}  "
      f"(should be 13)")
print()
print("Book caption numbers:")
print(f"  2^d at d=4:                  {2**4}")
print("  Null vertex count:           1")
print(f"  Accessible states:           {2**4 - 1}")
print(f"  Accessible / total:          15/16 = {15/16}")


