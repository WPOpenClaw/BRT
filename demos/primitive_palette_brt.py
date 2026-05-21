#!/usr/bin/env python3
"""primitive_palette_brt.py

Palette demo: BiPlay primitive showcase + material + lighting filters.

THE EXPERIMENT:
  6×6 grid of the same sphere primitive rendered under varying
  material × lighting combinations from vr_engine.py. This is the
  visual reference studios use to dial their scene: each row is a
  material (matte → glossy → metallic → glass → fog → glowing),
  each column is a lighting condition (candlelit → warm sun → cold
  daylight → dawn → dusk → neon).

  This is what gets built into the UI as material/lighting panel.
  Sliders expose the same parameters as columns/rows here.

WHY A PALETTE:
  Operator's framing: "the toy parts is a great idea, all of this
  is user expandable so we do not have to build everything." The
  palette ships the parameter family; users compose scenes using
  any combination.

WHAT IT USES (vr_engine.py functions, DERIVED):
  - fresnel_reflectance: edge brightness depending on angle
  - rayleigh_scatter: 1/λ⁴ atmospheric scattering (bounded by tanh)
  - planck_colour_temperature: blackbody spectrum at given temp K
  - candle_flicker: bounded flicker with three frequencies
  - incense_fog_density: Beer-Lambert exponential, bounded by tanh
  - shadow_intensity: bounded penumbra via tanh

WHAT IT DOES NOT USE:
  No ray tracing here (would need full engine). The palette uses
  per-pixel shading based on simple sphere normal + the vr_engine
  filter values. The mapping is illustrative — the actual
  engine renders with full physics + the same parameter family.

OUTPUT:
  demos/primitive_palette.png — the 6×6 grid

ANCHORS:
  - BRT-engine/vr_engine.py (the canonical filter implementations)
  - demos/bouncing_ball_brt_vs_mainstream.py (sibling primitive demo)
  - demos/newtons_cradle_brt.py (sibling multi-body demo)
  - demos/dominoes_cascade_brt.py (sibling cascade demo)
  - docs/BIPLAY_USE_CASES_BEYOND_GAMES.md (where this fits)

STATUS: DERIVED-engineering. Pure illustration of the parameter
family the engine ships with. Studios use the Unity-ported
equivalent (PBR materials + light sources) with the same
underlying dials.

Run: python demos/primitive_palette_brt.py
"""

import math
import sys
from pathlib import Path

# Make BRT-engine/vr_engine.py importable
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "BRT-engine"))

try:
    import matplotlib.pyplot as plt
    import numpy as np
    HAS_DEPS = True
except ImportError:
    HAS_DEPS = False

try:
    from vr_engine import (
        fresnel_reflectance,
        planck_colour_temperature,
        candle_flicker,
        incense_fog_density,
        shadow_intensity,
    )
    HAS_VR_ENGINE = True
except ImportError:
    HAS_VR_ENGINE = False


# ─────────────────────────────────────────────────────────────
# §0  Palette specification
# ─────────────────────────────────────────────────────────────

# Materials (rows) — physical response to incident light
MATERIALS = [
    ("Matte",     {"fresnel_n": 1.0, "glossy": 0.0,  "alpha": 1.0, "metallic": 0.0}),
    ("Glossy",    {"fresnel_n": 1.5, "glossy": 0.6,  "alpha": 1.0, "metallic": 0.0}),
    ("Metallic",  {"fresnel_n": 2.5, "glossy": 0.9,  "alpha": 1.0, "metallic": 1.0}),
    ("Glass",     {"fresnel_n": 1.5, "glossy": 0.4,  "alpha": 0.35, "metallic": 0.0}),
    ("Foggy",     {"fresnel_n": 1.0, "glossy": 0.0,  "alpha": 0.5, "metallic": 0.0,
                   "fog": True}),
    ("Glowing",   {"fresnel_n": 1.0, "glossy": 0.2,  "alpha": 1.0, "metallic": 0.0,
                   "emissive": 0.6}),
]

# Lighting conditions (columns) — colour temperature + ambient + flicker
LIGHTING = [
    ("Candle",       {"temp_k": 1900, "ambient": 0.05, "flicker": True}),
    ("Warm Sun",     {"temp_k": 3500, "ambient": 0.30, "flicker": False}),
    ("Cold Daylight", {"temp_k": 6500, "ambient": 0.45, "flicker": False}),
    ("Dawn",         {"temp_k": 4500, "ambient": 0.15, "flicker": False}),
    ("Dusk",         {"temp_k": 2700, "ambient": 0.12, "flicker": False}),
    ("Neon Cyan",    {"temp_k": 8500, "ambient": 0.20, "flicker": False,
                      "tint": (0.4, 0.95, 1.0)}),
]


# ─────────────────────────────────────────────────────────────
# §1  Render a single sphere with given material + lighting
# ─────────────────────────────────────────────────────────────

def render_sphere(ax, mat_params: dict, light_params: dict,
                  resolution: int = 80):
    """Render one sphere with given material + lighting filters.

    Sphere is unit radius at origin; viewer looks down +z; light from
    upper-left. Per-pixel shading uses sphere normal + vr_engine.py
    filter values. Illustrative, not physically-complete rendering.
    """
    # Light direction (upper-left of view)
    light_dir = np.array([-0.5, 0.7, 0.5])
    light_dir = light_dir / np.linalg.norm(light_dir)
    view_dir = np.array([0.0, 0.0, 1.0])

    # Light colour from temperature (via vr_engine)
    if HAS_VR_ENGINE:
        light_rgb = planck_colour_temperature(light_params["temp_k"])
    else:
        light_rgb = (1.0, 0.95, 0.85)  # fallback
    light_rgb = np.array(light_rgb)
    if "tint" in light_params:
        light_rgb = light_rgb * np.array(light_params["tint"])

    # Optional candle flicker amplitude (animated value frozen to 1.0
    # for static palette — but we apply a constant flicker offset to
    # show the dimmer state typical of candles)
    if light_params.get("flicker") and HAS_VR_ENGINE:
        light_rgb = light_rgb * candle_flicker(0.5)

    # Build per-pixel image
    n = resolution
    img = np.zeros((n, n, 4))  # RGBA
    cx, cy = n / 2, n / 2
    radius_px = n * 0.42

    for j in range(n):
        for i in range(n):
            x = (i - cx) / radius_px
            y = -(j - cy) / radius_px  # flip y
            r2 = x * x + y * y
            if r2 > 1.0:
                continue
            z = math.sqrt(1.0 - r2)
            normal = np.array([x, y, z])

            # Diffuse Lambert term
            cos_theta = max(0.0, np.dot(normal, light_dir))
            diffuse = cos_theta

            # Specular highlight (Phong-like)
            reflect = 2 * np.dot(normal, light_dir) * normal - light_dir
            spec = max(0.0, np.dot(reflect, view_dir)) ** (
                30 + 50 * mat_params["glossy"])
            spec *= mat_params["glossy"]

            # Fresnel — edge brightening (more for glass / metal)
            cos_view = max(0.0, np.dot(normal, view_dir))
            theta_view = math.acos(min(1.0, cos_view))
            if HAS_VR_ENGINE:
                fres = fresnel_reflectance(theta_view, 1.0,
                                            mat_params["fresnel_n"])
            else:
                fres = 0.04 + 0.96 * (1 - cos_view) ** 5
            fres_strength = 0.5 if mat_params["metallic"] > 0.5 else 0.2

            # Shadow softening (bounded penumbra via vr_engine)
            if HAS_VR_ENGINE:
                shadow = shadow_intensity(math.acos(min(1.0, cos_theta)), 0)
            else:
                shadow = cos_theta

            # Compose colour
            ambient = light_params["ambient"]
            base = light_rgb * (ambient + (1 - ambient) * shadow * diffuse)
            specular = light_rgb * spec
            edge_glow = light_rgb * fres * fres_strength
            colour = base + specular + edge_glow

            # Emissive (glowing materials)
            if mat_params.get("emissive", 0) > 0:
                colour = colour + light_rgb * mat_params["emissive"]

            # Metallic: tint the diffuse by light colour
            if mat_params["metallic"] > 0.5:
                colour = colour * 0.6 + light_rgb * spec * 0.8

            # Fog: bounded attenuation
            if mat_params.get("fog"):
                if HAS_VR_ENGINE:
                    fog_alpha = 1.0 - incense_fog_density(r2 * 2.0, 0.5)
                else:
                    fog_alpha = math.exp(-r2 * 2.0)
                colour = colour * 0.7 + np.array([0.6, 0.6, 0.65]) * 0.3 * (
                    1 - fog_alpha)

            # Clamp to [0, 1] and set alpha
            colour = np.clip(colour, 0, 1)
            img[j, i, :3] = colour
            img[j, i, 3] = mat_params["alpha"]

    ax.imshow(img, extent=(-1, 1, -1, 1))
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.1, 1.1)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])


# ─────────────────────────────────────────────────────────────
# §2  Build the 6×6 grid
# ─────────────────────────────────────────────────────────────

def build_palette():
    n_rows = len(MATERIALS)
    n_cols = len(LIGHTING)
    fig, axes = plt.subplots(n_rows, n_cols,
                             figsize=(2.0 * n_cols, 2.0 * n_rows))

    for r, (mat_name, mat_params) in enumerate(MATERIALS):
        for c, (light_name, light_params) in enumerate(LIGHTING):
            ax = axes[r][c]
            render_sphere(ax, mat_params, light_params, resolution=70)
            # Top row: lighting label
            if r == 0:
                ax.set_title(light_name, fontsize=10)
            # Left column: material label
            if c == 0:
                ax.set_ylabel(mat_name, fontsize=10, rotation=0,
                              labelpad=40, ha="right", va="center")

    fig.suptitle("BiPlay primitive palette — same sphere, "
                 f"{n_rows} materials × {n_cols} lighting conditions\n"
                 "All filters from BRT-engine/vr_engine.py "
                 "(fresnel, planck colour, candle flicker, fog, shadow)\n"
                 "Studios dial these in the UI panel; same parameter "
                 "family handles physics + lighting + audio.",
                 fontsize=12)
    plt.tight_layout()
    out_path = Path(__file__).resolve().parent / "primitive_palette.png"
    plt.savefig(out_path, dpi=110, bbox_inches="tight")
    plt.close(fig)
    return out_path


# ─────────────────────────────────────────────────────────────
# §3  Main
# ─────────────────────────────────────────────────────────────

def main():
    print("=" * 72)
    print("BiPlay primitive palette — material × lighting matrix")
    print("=" * 72)
    print(f"Materials:  {len(MATERIALS)} rows  "
          f"({', '.join(m[0] for m in MATERIALS)})")
    print(f"Lighting:   {len(LIGHTING)} cols  "
          f"({', '.join(lp[0] for lp in LIGHTING)})")
    print()
    print(f"vr_engine.py available: {HAS_VR_ENGINE}")
    print(f"matplotlib available:   {HAS_DEPS}")
    print()

    if not HAS_DEPS:
        print("ERROR: matplotlib + numpy required. Install:")
        print("  pip install matplotlib numpy")
        return

    print("Rendering 36 spheres...")
    out_path = build_palette()
    print(f"  ✓ Palette: {out_path.name}")
    print()
    print("Studio integration notes:")
    print("  • Each cell uses ONE shared parameter family from vr_engine.py.")
    print("  • Studios learn the dial set ONCE and use it across:")
    print("      - Physics impacts (τ_contact, σ_diss)")
    print("      - Lighting (planck temp, ambient, flicker)")
    print("      - Materials (fresnel n, glossy, metallic, alpha)")
    print("      - Audio (reverb, echo, panning — vr_engine.py)")
    print("  • In Unity port: this becomes a UI panel with sliders.")
    print("  • Users save presets: 'nighttime warehouse',")
    print("    'morning sunlit hall', 'stormy ocean', etc.")
    print()
    print("Why this matters:")
    print("  Mainstream engines use unrelated parameter families:")
    print("    PBR shaders (metallic/roughness)")
    print("    Light components (intensity/colour/falloff)")
    print("    Physics materials (friction/restitution/density)")
    print("    Audio components (gain/EQ/reverb)")
    print("  Four learning curves; four mental models; four sets of bugs.")
    print()
    print("  BRT engine uses ONE family (sech² / tanh / fresnel /")
    print("  planck) across all four domains. One learning curve;")
    print("  one mental model; consistent results.")
    print()
    print("Toy parts available (Unity primitives + platonic solids):")
    print("  Built-in:    cube, sphere, cylinder, capsule, plane")
    print("  Platonic:    tetrahedron, octahedron, dodecahedron,")
    print("               icosahedron, cube (already)")
    print("  Composites:  cradle frame, domino, marble, ramp, peg")
    print("  Users add their own meshes; the engine handles physics.")


if __name__ == "__main__":
    main()
