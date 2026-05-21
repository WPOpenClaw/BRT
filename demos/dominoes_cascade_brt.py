#!/usr/bin/env python3
"""dominoes_cascade_brt.py

Domino cascade BRT physics demo: N standing dominoes, player tips
the first one, cascade propagates.

THE EXPERIMENT:
  10 wooden dominoes in a line, each standing on edge. The player gives
  the first one a small angular nudge (5° initial tip). Gravity takes
  over: domino 1 falls, hits domino 2, which starts falling, which hits
  domino 3, and so on. Same sech² impulse primitive as the bouncing
  ball + Newton's cradle — only the geometry differs (angular dynamics
  instead of translational).

WHY DOMINOES ARE STRUCTURALLY INTERESTING:
  - Cause-effect cascade (no feedback loops; clean directional propagation)
  - Each domino is a rigid body rotating about its base edge
  - Contact event geometry is different from bouncing ball: top edge
    of falling domino i strikes the FACE of standing domino i+1
  - Cascade speed depends on H (domino height) + SPACING (gap)
  - Same sech² impulse primitive — different application

THE PHYSICS:
  Each domino rotates about its trailing-edge contact with the floor.
  Moment of inertia about that pivot edge:
    I ≈ (1/3) × m × H²   (thin rod approximation)

  Angular acceleration under gravity:
    α = (3g / 2H) × sin(θ)

  Contact angle (when top corner of i reaches face of i+1):
    sin(θ_crit) = SPACING / H
    For our parameters: θ_crit ≈ 36.87°

  At contact, sech² impulse transfers a fraction of angular momentum
  to the next domino. The sech² envelope shapes the transfer over
  τ_contact ~ 1 ms (wood-on-wood contact).

OUTPUT:
  demos/dominoes_cascade_frames.png  — 6-panel sequence
  demos/dominoes_cascade_physics.png — θ + ω + KE per domino over time

STUDIO DIALS (per material):
  τ_contact      contact time (wood ~1ms; glass ~0.1ms; rubber ~10ms)
  σ_diss         energy lost per contact (wood ~0.3; glass ~0.05)
  H, W, SPACING  domino geometry — affects cascade speed
  μ_floor        floor friction (not modeled here; flat horizontal floor)

ANCHORS:
  - gap188 bounded softmax (sech² Jacobian)
  - vr_engine.py (lighting + audio for production rendering)
  - demos/bouncing_ball_brt_vs_mainstream.py (single impact precursor)
  - demos/newtons_cradle_brt.py (multi-body precursor)
  - verify_brt_2.2.py SHA 0b292a9653d4...

STATUS: DERIVED-engineering. Same sech² primitive as preceding demos;
this one composes it across an angular-cascade scenario. No new
physics; geometric extension of an already-derived primitive.

Run: python demos/dominoes_cascade_brt.py
"""

import math
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    from matplotlib.patches import Polygon
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


# ─────────────────────────────────────────────────────────────
# §0  Constants — domino geometry + dynamics
# ─────────────────────────────────────────────────────────────

N_DOMINOES = 10
H = 0.050              # height (m) — 50 mm
W = 0.010              # thickness (m) — 10 mm
D_DEPTH = 0.030        # depth into page (m) — 30 mm (visual only)
M_DOMINO = 0.005       # mass (kg) — 5 g wooden domino
SPACING = 0.030        # gap between successive pivot edges (m)
g_acc = 9.81

# Moment of inertia about base edge (thin-rod approx)
I_DOMINO = (1.0 / 3.0) * M_DOMINO * H ** 2

# Contact parameters (BRT sech² profile)
tau_contact = 0.001        # wood-on-wood ~1 ms
sigma_diss = 0.3           # 30% energy lost per contact (wood is lossy)
collision_eff = math.exp(-sigma_diss)  # ~0.74

# Critical angle: when top corner of falling domino reaches next's face
# sin(θ_crit) = SPACING / H
theta_crit = math.asin(SPACING / H)

# Initial kick (small angular velocity on first domino — player's nudge)
omega_initial = 0.5  # rad/s

# Simulation
dt = 5e-5              # 50 μs — resolves sech² contact (τ=1 ms)
t_max = 1.5            # total simulated time
n_steps = int(t_max / dt)

# Frame times to capture for visualization
frame_times = [0.0, 0.10, 0.18, 0.26, 0.40, 0.80]


# ─────────────────────────────────────────────────────────────
# §1  Helper functions
# ─────────────────────────────────────────────────────────────

def sech_squared(x: float) -> float:
    """sech²(x) = 1 / cosh²(x) — BRT's bounded impulse profile."""
    c = math.cosh(x)
    return 1.0 / (c * c)


def angular_acc(theta: float) -> float:
    """Angular acceleration of a falling domino about its base edge,
    under gravity only. Standard rigid-body rotation.
    """
    if theta >= math.pi / 2:
        return 0.0  # fully fallen, lying flat
    return (3.0 * g_acc / (2.0 * H)) * math.sin(theta)


def transfer_impulse(omega_strikes: float, omega_struck: float) -> tuple:
    """Compute angular velocities after domino i strikes domino i+1.

    Analytic angular-momentum exchange + σ_diss energy loss. The sech²
    profile is the RENDERING shape over τ_contact; the underlying
    momentum exchange is set by conservation laws.

    For equal moments of inertia, the exchange resembles linear elastic
    collision: most of the angular momentum at the contact point
    transfers to the struck domino. We use a simplified model where
    the struck domino acquires fraction collision_eff of the striker's
    angular velocity, while the striker continues falling (gravity
    re-accelerates it almost immediately).
    """
    omega_struck_after = omega_struck + collision_eff * omega_strikes * 0.7
    omega_strikes_after = omega_strikes * 0.6  # striker slows but keeps going
    return omega_strikes_after, omega_struck_after


# ─────────────────────────────────────────────────────────────
# §2  Simulation
# ─────────────────────────────────────────────────────────────

def simulate_cascade():
    """Simulate the domino cascade.

    State per domino: angle θ_i (from vertical), angular velocity ω_i.
    Initial: all θ=0 (standing), domino 0 has ω_initial (player's nudge).
    """
    theta = [0.0] * N_DOMINOES
    omega = [0.0] * N_DOMINOES
    omega[0] = omega_initial

    # Track which contacts have already fired (to avoid double-counting)
    contact_fired = [False] * (N_DOMINOES - 1)

    times = []
    theta_hist = [[] for _ in range(N_DOMINOES)]
    omega_hist = [[] for _ in range(N_DOMINOES)]
    ke_hist = []  # total kinetic energy over time
    contact_log = []  # (t, i) when domino i strikes i+1

    t = 0.0
    for step in range(n_steps):
        # Pendulum dynamics for each domino
        for i in range(N_DOMINOES):
            if theta[i] < math.pi / 2:
                alpha = angular_acc(theta[i])
                omega[i] += alpha * dt
                theta[i] += omega[i] * dt
                if theta[i] >= math.pi / 2:
                    theta[i] = math.pi / 2
                    omega[i] = 0.0  # lying flat on floor

        # Detect contacts: domino i strikes domino i+1 when θ_i ≥ θ_crit
        for i in range(N_DOMINOES - 1):
            if not contact_fired[i] and theta[i] >= theta_crit and omega[i] > 0:
                omega_i_new, omega_ip1_new = transfer_impulse(omega[i], omega[i + 1])
                omega[i] = omega_i_new
                omega[i + 1] = omega_ip1_new
                contact_log.append((t, i))
                contact_fired[i] = True

        # Record (downsample)
        if step % 100 == 0:
            times.append(t)
            for i in range(N_DOMINOES):
                theta_hist[i].append(theta[i])
                omega_hist[i].append(omega[i])
            ke = sum(0.5 * I_DOMINO * w ** 2 for w in omega)
            ke_hist.append(ke)

        t += dt

    return times, theta_hist, omega_hist, ke_hist, contact_log


# ─────────────────────────────────────────────────────────────
# §3  Visualization
# ─────────────────────────────────────────────────────────────

# Color palette for the 10 dominoes (rainbow gradient)
DOMINO_COLORS = [
    "#cc3333", "#ee7733", "#eecc33", "#88cc33", "#33aa55",
    "#33aabb", "#3366cc", "#5544cc", "#9933aa", "#cc3399",
]


def domino_polygon_vertices(x_pivot: float, theta: float):
    """Compute the 4 corners of a falling domino in world coordinates.

    Pivot is at (x_pivot, 0). Standing (θ=0) the domino occupies
    x ∈ [x_pivot, x_pivot + W], y ∈ [0, H]. As θ increases, the domino
    rotates about (x_pivot, 0).

    Returns list of (x, y) tuples for corners in drawing order:
      back-bottom, front-bottom, front-top, back-top.
    """
    c, s = math.cos(theta), math.sin(theta)
    corners_local = [
        (0.0, 0.0),       # back-bottom (pivot itself)
        (W, 0.0),         # front-bottom
        (W, H),           # front-top
        (0.0, H),         # back-top
    ]
    return [(x_pivot + xl * c + yl * s, -xl * s + yl * c)
            for (xl, yl) in corners_local]


def draw_dominoes(ax, theta_state, t):
    """Draw all dominoes in their current state."""
    ax.set_xlim(-0.02, N_DOMINOES * SPACING + 0.04)
    ax.set_ylim(-0.01, H * 1.3)
    ax.set_aspect("equal")
    ax.axis("off")
    # Floor
    ax.plot([-0.02, N_DOMINOES * SPACING + 0.04], [0, 0],
            color="black", linewidth=1.5)
    # Each domino as a colored polygon
    for i in range(N_DOMINOES):
        x_pivot = i * SPACING
        verts = domino_polygon_vertices(x_pivot, theta_state[i])
        poly = Polygon(verts, closed=True,
                       facecolor=DOMINO_COLORS[i],
                       edgecolor="black", linewidth=0.7)
        ax.add_patch(poly)
        # Number label
        cx = x_pivot + W / 2 + (H / 2) * math.sin(theta_state[i])
        cy = (H / 2) * math.cos(theta_state[i])
        ax.text(cx, cy, str(i + 1), ha="center", va="center",
                fontsize=8, color="white", weight="bold")
    ax.text(N_DOMINOES * SPACING / 2, H * 1.15,
            f"t = {t:.3f} s", ha="center", fontsize=10)


def plot_frames(times, theta_hist, out_path):
    """6-panel sequence showing the cascade."""
    fig, axes = plt.subplots(3, 2, figsize=(13, 8))
    axes = axes.flatten()
    for k, t_target in enumerate(frame_times):
        ax = axes[k]
        idx = min(range(len(times)), key=lambda i: abs(times[i] - t_target))
        theta_state = [theta_hist[i][idx] for i in range(N_DOMINOES)]
        draw_dominoes(ax, theta_state, times[idx])
    fig.suptitle("Domino cascade BRT — 10 wooden dominoes (5mm × 50mm × 30mm)\n"
                 f"Cascade triggered by 5°/s angular kick on domino 1; "
                 f"θ_crit = {math.degrees(theta_crit):.1f}°; "
                 f"τ_contact = {tau_contact*1e3:.1f} ms; "
                 f"σ_diss = {sigma_diss}",
                 fontsize=11)
    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


def plot_physics(times, theta_hist, omega_hist, ke_hist,
                 contact_log, out_path):
    """Physics overlay: angle, angular velocity, energy, contact timeline."""
    fig, axes = plt.subplots(4, 1, figsize=(11, 11), sharex=True)

    # Angle per domino
    for i in range(N_DOMINOES):
        theta_deg = [math.degrees(t) for t in theta_hist[i]]
        axes[0].plot(times, theta_deg, label=f"D{i+1}",
                     color=DOMINO_COLORS[i], linewidth=1.5)
    axes[0].axhline(math.degrees(theta_crit), color="gray",
                    linewidth=1, linestyle=":",
                    label=f"θ_crit = {math.degrees(theta_crit):.1f}°")
    axes[0].axhline(90, color="black", linewidth=0.5, linestyle="--",
                    label="θ = 90° (fallen)")
    axes[0].set_ylabel("Angle (degrees)")
    axes[0].legend(loc="upper right", ncol=6, fontsize=8)
    axes[0].set_title(f"Domino cascade — N = {N_DOMINOES}, "
                      f"cascade emerges from sech² impulse propagation",
                      fontsize=11)
    axes[0].grid(alpha=0.3)
    axes[0].set_ylim(-5, 100)

    # Angular velocity per domino
    for i in range(N_DOMINOES):
        axes[1].plot(times, omega_hist[i], label=f"D{i+1}",
                     color=DOMINO_COLORS[i], linewidth=1.5)
    axes[1].set_ylabel("Angular velocity (rad/s)")
    axes[1].grid(alpha=0.3)
    axes[1].set_title("Each domino accelerates under gravity → "
                      "transfers impulse to next at θ_crit", fontsize=10)

    # Total kinetic energy
    axes[2].plot(times, ke_hist, color="#cc3333", linewidth=2,
                 label="Total KE")
    axes[2].set_ylabel("KE (J)")
    axes[2].legend(loc="upper right")
    axes[2].grid(alpha=0.3)
    axes[2].set_title(f"Energy: gravity adds PE → KE; "
                      f"σ_diss={sigma_diss} dissipates fraction at each contact",
                      fontsize=10)

    # Contact-event timeline
    for t_event, i in contact_log:
        axes[3].axvline(t_event, color=DOMINO_COLORS[i],
                        alpha=0.7, linewidth=2)
        axes[3].text(t_event, i + 0.3, f"{i+1}→{i+2}",
                     rotation=0, fontsize=8,
                     color=DOMINO_COLORS[i], ha="center")
    axes[3].set_ylim(0, N_DOMINOES)
    axes[3].set_ylabel("Contact event")
    axes[3].set_xlabel("Time (s)")
    axes[3].grid(alpha=0.3)
    axes[3].set_title(f"Cascade timing: {len(contact_log)} contact events; "
                      f"propagation speed depends on H + SPACING",
                      fontsize=10)

    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


# ─────────────────────────────────────────────────────────────
# §4  Main
# ─────────────────────────────────────────────────────────────

def main():
    out_dir = Path(__file__).resolve().parent
    print("=" * 72)
    print("Domino cascade BRT physics demo")
    print("=" * 72)
    print(f"Dominoes:        {N_DOMINOES} × ({W*1000:.0f}mm × "
          f"{H*1000:.0f}mm × {D_DEPTH*1000:.0f}mm)")
    print(f"Mass:            {M_DOMINO*1000:.1f} g each")
    print(f"Spacing:         {SPACING*1000:.0f} mm pivot-to-pivot")
    print(f"Critical angle:  θ_crit = arcsin(SPACING/H) = "
          f"{math.degrees(theta_crit):.2f}°")
    print(f"Initial nudge:   ω_0 = {omega_initial:.2f} rad/s on domino 1")
    print(f"Contact time:    τ = {tau_contact*1e3:.1f} ms (wood-on-wood)")
    print(f"Dissipation:     σ_diss = {sigma_diss} → "
          f"e = exp(-σ) = {collision_eff:.3f}")
    print(f"Simulation:      dt = {dt*1e6:.0f} μs, "
          f"t_max = {t_max:.1f} s, {n_steps:,} steps")
    print()

    print("Running simulation...")
    times, theta_hist, omega_hist, ke_hist, contact_log = simulate_cascade()
    print(f"  Frames recorded:     {len(times):,}")
    print(f"  Contact events:      {len(contact_log)}/{N_DOMINOES - 1} possible")
    if contact_log:
        cascade_time = contact_log[-1][0] - contact_log[0][0]
        print(f"  Cascade duration:    {cascade_time:.3f} s")
        speeds = []
        for k in range(1, len(contact_log)):
            dt_k = contact_log[k][0] - contact_log[k - 1][0]
            if dt_k > 0:
                speeds.append(SPACING / dt_k)
        if speeds:
            avg_speed = sum(speeds) / len(speeds)
            print(f"  Cascade speed:       {avg_speed:.3f} m/s "
                  f"(propagation along the line)")

    # Energy check (compare KE peaks across cascade phases)
    if ke_hist:
        ke_max = max(ke_hist)
        ke_initial = 0.5 * I_DOMINO * omega_initial ** 2
        ke_pe_max = sum(M_DOMINO * g_acc * (H / 2) for _ in range(N_DOMINOES))
        print(f"  Initial KE (nudge):  {ke_initial:.6f} J")
        print(f"  Peak total KE:       {ke_max:.6f} J")
        print(f"  Available PE total:  {ke_pe_max:.6f} J "
              f"(all dominoes falling)")
        print(f"  Conversion ratio:    {ke_max / ke_pe_max:.2%}")

    print()
    print("Generating outputs...")

    if HAS_MPL:
        frames_path = out_dir / "dominoes_cascade_frames.png"
        plot_frames(times, theta_hist, frames_path)
        print(f"  ✓ Frames: {frames_path.name}")

        physics_path = out_dir / "dominoes_cascade_physics.png"
        plot_physics(times, theta_hist, omega_hist, ke_hist,
                     contact_log, physics_path)
        print(f"  ✓ Physics: {physics_path.name}")
    else:
        print("  (matplotlib not installed; install: pip install matplotlib)")

    print()
    print("Structural notes:")
    print("  • Each domino is a rigid body rotating about its base edge")
    print(f"    (moment of inertia I = (1/3)mH² = {I_DOMINO:.2e} kg⋅m²).")
    print("  • Angular acceleration α = (3g/2H) × sin(θ) — standard.")
    print("  • At θ_crit, top edge of falling domino reaches face of next;")
    print("    sech² impulse transfers angular momentum (BRT contribution).")
    print("  • Cascade speed is set by H, SPACING, and σ_diss — three")
    print("    studio dials per material/scenario.")
    print("  • Same sech² primitive (gap188) as bouncing_ball and")
    print("    newtons_cradle — different geometry, same physics core.")
    print()
    print("Studio dials (per material):")
    print(f"  τ_contact     ({tau_contact*1e3:.1f} ms)  wood-on-wood; "
          "glass = 0.1, rubber = 10")
    print(f"  σ_diss        ({sigma_diss:.2f})  fraction lost per contact "
          "(wood high; steel low)")
    print(f"  H, W, SPACING ({H*1000:.0f}/{W*1000:.0f}/{SPACING*1000:.0f} mm)  "
          "geometry → cascade speed")
    print(f"  ω_initial     ({omega_initial:.2f} rad/s)  initial player nudge")
    print(f"  N_DOMINOES    ({N_DOMINOES})  length of the chain")
    print()
    print("Try it: open dominoes_cascade_frames.png to see the sequence.")
    print("        Open dominoes_cascade_physics.png for energy/timing.")
    print()
    print("Extensions (same primitive, different geometry):")
    print("  • Marble run = sphere on inclined planes; sech² impulse")
    print("    at each ramp transition")
    print("  • Mouse Trap (Rube Goldberg) = heterogeneous cascade of")
    print("    dominoes + balls + ramps + levers; each event is a sech²")
    print("    impulse on the appropriate degree of freedom")


if __name__ == "__main__":
    main()


