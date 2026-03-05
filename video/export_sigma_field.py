#!/usr/bin/env python3
"""
Export the BRT sigma-field as point cloud data for Blender / offline 3D rendering.

Outputs:
  video/genesis_pointcloud.ply  -- Standard PLY point cloud (Blender / MeshLab)
  video/genesis_field.npz       -- NumPy archive (sigma, deltaS, sech2, xyz, colors)
  video/genesis_keyframes.csv   -- Camera keyframe table for Blender import

The sigma field is defined on a 3D ball where:
  - Radial axis r = log10(physical length) from -35 (Planck) to 26 (Hubble)
  - Angular axes (theta, phi) parameterize the ratio-manifold
  - sigma(r) = sigma_max * exp(-((r - r_UV) / width)^2)
  - DeltaS = tanh(sigma), response = sech^2(sigma)

Usage:
  python video/export_sigma_field.py [--resolution 64] [--sigma-max 4.0]
"""

import argparse
import json
import struct
import sys
from pathlib import Path

import numpy as np


# ─── Physics ────────────────────────────────────────────────────────
ALPHA_K = 7 / 8
SCALE_UV = -35.0
SCALE_IR = 26.0
SCALE_MID = -12.0
FE56_BEA = 8.7903
C12_BEA = 7.6801

def sigma_field(log_scale: np.ndarray, sigma_max: float, width: float = 25.0) -> np.ndarray:
    x = (log_scale - SCALE_UV) / width
    return sigma_max * np.exp(-x * x)


def brt_response(sigma: np.ndarray):
    delta_s = np.tanh(sigma)
    sech2 = 1.0 / np.cosh(sigma) ** 2
    return delta_s, sech2


# ─── Color mapping ─────────────────────────────────────────────────
def sigma_to_rgb(sigma: np.ndarray, delta_s: np.ndarray) -> np.ndarray:
    """Map sigma field to RGB via regime:
       UV (high sigma) -> purple/violet
       Mid (moderate)  -> orange/amber
       IR (low sigma)  -> blue
    """
    n = len(sigma)
    rgb = np.zeros((n, 3), dtype=np.float64)

    # Normalized position: 0 = UV, 1 = IR
    s_norm = sigma / (sigma.max() + 1e-12)  # 1 at UV, 0 at IR

    # Purple at UV
    rgb[:, 0] = 0.65 * s_norm + 0.23 * (1 - s_norm)  # R
    rgb[:, 1] = 0.35 * s_norm + 0.51 * (1 - s_norm)  # G
    rgb[:, 2] = 0.98 * s_norm + 0.96 * (1 - s_norm)  # B

    # Boost emissive where delta_s > 0.9 (near saturation)
    mask = delta_s > 0.9
    rgb[mask, 0] = np.clip(rgb[mask, 0] * 1.3, 0, 1)

    return np.clip(rgb, 0, 1)


# ─── Special markers ───────────────────────────────────────────────
MARKERS = [
    {"label": "Planck",       "log10_m": -35, "theta": 0.0,     "phi": 0.0,    "color": [0.78, 0.52, 0.98]},
    {"label": "Fe-56",        "log10_m": -15, "theta": np.pi/4, "phi": 0.0,    "color": [0.98, 0.45, 0.09]},
    {"label": "C-12 (Hoyle)", "log10_m": -15, "theta": np.pi/4, "phi": np.pi,  "color": [0.02, 0.71, 0.83]},
    {"label": "Earth",        "log10_m":   7, "theta": np.pi/3, "phi": np.pi/2,"color": [0.13, 0.77, 0.37]},
    {"label": "Sun",          "log10_m":  11, "theta": np.pi/3, "phi": np.pi/3,"color": [1.0,  0.84, 0.0]},
    {"label": "Milky Way",    "log10_m":  21, "theta": np.pi/2, "phi": 0.5,    "color": [0.37, 0.51, 0.96]},
    {"label": "Hubble",       "log10_m":  26, "theta": np.pi/2, "phi": 0.0,    "color": [0.24, 0.38, 0.96]},
]


# ─── 3D ball embedding ─────────────────────────────────────────────
def generate_ball_points(n_radial: int, n_angular: int, sigma_max: float):
    """Generate points on a 3D ball parameterized by (log_scale, theta, phi).

    Returns xyz positions (mapped to scene coords), sigma values, and metadata.
    """
    # Radial: log10 scale from -35 to +26
    log_scales = np.linspace(SCALE_UV, SCALE_IR, n_radial)

    # Angular: uniform on sphere
    thetas = np.linspace(0, np.pi, n_angular)
    phis = np.linspace(0, 2 * np.pi, 2 * n_angular)

    points = []
    sigmas = []
    log_s_arr = []

    for log_s in log_scales:
        # Map log_scale to radial distance in scene: [-4, +4] for visualization
        r_scene = (log_s - SCALE_UV) / (SCALE_IR - SCALE_UV) * 8.0 - 4.0
        # Sigma determines the "shell thickness" — more points where sigma is interesting
        sig = sigma_field(np.array([log_s]), sigma_max, 25.0)[0]

        for theta in thetas:
            for phi in phis:
                # Spherical to cartesian, scaled by a small angular radius
                # (so the ball has some 3D extent, not just a line)
                angular_radius = 0.3 + 0.7 * np.tanh(sig)  # Wider where sigma is large
                x = r_scene
                y = angular_radius * np.sin(theta) * np.cos(phi)
                z = angular_radius * np.sin(theta) * np.sin(phi)
                points.append([x, y, z])
                sigmas.append(sig)
                log_s_arr.append(log_s)

    points = np.array(points)
    sigmas = np.array(sigmas)
    log_s_arr = np.array(log_s_arr)

    return points, sigmas, log_s_arr


# ─── PLY export ─────────────────────────────────────────────────────
def write_ply(path: Path, points: np.ndarray, colors_u8: np.ndarray,
              sigmas: np.ndarray, delta_s: np.ndarray):
    """Write a PLY file with per-vertex sigma and deltaS as scalar properties."""
    n = len(points)
    header = f"""ply
format binary_little_endian 1.0
element vertex {n}
property float x
property float y
property float z
property uchar red
property uchar green
property uchar blue
property float sigma
property float delta_s
end_header
"""
    with open(path, "wb") as f:
        f.write(header.encode("ascii"))
        for i in range(n):
            f.write(struct.pack("<fff", points[i, 0], points[i, 1], points[i, 2]))
            f.write(struct.pack("<BBB", colors_u8[i, 0], colors_u8[i, 1], colors_u8[i, 2]))
            f.write(struct.pack("<ff", sigmas[i], delta_s[i]))


# ─── Keyframe export ───────────────────────────────────────────────
def export_keyframes(path: Path, animation_path: Path):
    """Extract camera keyframes from genesis_animation.json -> CSV for Blender."""
    with open(animation_path) as f:
        anim = json.load(f)

    rows = ["frame,time_s,cam_x,cam_y,cam_z,look_x,look_y,look_z,fov,title,subtitle"]
    fps = anim["fps"]

    for act in anim["acts"]:
        for kf in act["keyframes"]:
            t = kf["time"]
            frame = int(t * fps)
            cam = kf["camera"]
            ov = kf.get("overlay", {})
            pos = cam["position"]
            look = cam["lookAt"]
            title = ov.get("title", "").replace(",", ";")
            subtitle = ov.get("subtitle", "").replace(",", ";")
            rows.append(
                f"{frame},{t},{pos[0]},{pos[1]},{pos[2]},"
                f"{look[0]},{look[1]},{look[2]},{cam['fov']},"
                f"{title},{subtitle}"
            )

    path.write_text("\n".join(rows) + "\n")


# ─── Main ───────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="Export BRT sigma-field for video rendering")
    parser.add_argument("--resolution", type=int, default=32, help="Points per axis (default 32)")
    parser.add_argument("--sigma-max", type=float, default=4.0, help="UV sigma saturation (default 4.0)")
    args = parser.parse_args()

    out_dir = Path(__file__).parent
    anim_path = out_dir / "genesis_animation.json"

    print(f"Generating sigma-field point cloud (resolution={args.resolution})...")
    points, sigmas, log_scales = generate_ball_points(
        n_radial=args.resolution * 2,
        n_angular=args.resolution // 2,
        sigma_max=args.sigma_max,
    )

    delta_s, sech2 = brt_response(sigmas)
    colors_f = sigma_to_rgb(sigmas, delta_s)
    colors_u8 = (colors_f * 255).astype(np.uint8)

    n = len(points)
    print(f"  {n:,} points generated")
    print(f"  sigma range: [{sigmas.min():.4f}, {sigmas.max():.4f}]")
    print(f"  DeltaS range: [{delta_s.min():.6f}, {delta_s.max():.6f}]")

    # PLY
    ply_path = out_dir / "genesis_pointcloud.ply"
    write_ply(ply_path, points, colors_u8, sigmas, delta_s)
    print(f"  -> {ply_path} ({ply_path.stat().st_size / 1024:.0f} KB)")

    # NPZ
    npz_path = out_dir / "genesis_field.npz"
    np.savez_compressed(
        npz_path,
        points=points,
        sigma=sigmas,
        delta_s=delta_s,
        sech2=sech2,
        log_scale=log_scales,
        colors=colors_f,
        markers=np.array([(m["label"], m["log10_m"]) for m in MARKERS], dtype=object),
        alpha_k=ALPHA_K,
        sigma_max=args.sigma_max,
    )
    print(f"  -> {npz_path} ({npz_path.stat().st_size / 1024:.0f} KB)")

    # Keyframes CSV
    if anim_path.exists():
        csv_path = out_dir / "genesis_keyframes.csv"
        export_keyframes(csv_path, anim_path)
        print(f"  -> {csv_path}")

    # Marker summary
    print("\nScale markers:")
    for m in MARKERS:
        sig = sigma_field(np.array([m["log10_m"]]), args.sigma_max)[0]
        ds = np.tanh(sig)
        print(f"  {m['label']:15s}  log10 = {m['log10_m']:+4d} m  sigma = {sig:.4f}  DeltaS = {ds:.6f}")

    print(f"\nIdentity check: tanh^2 + sech^2 = {(delta_s**2 + sech2).mean():.15f}")
    print("Done. Files ready for Blender / Three.js / any 3D pipeline.")


if __name__ == "__main__":
    main()
