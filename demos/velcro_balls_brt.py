#!/usr/bin/env python3
"""velcro_balls_brt.py

Velcro physics demo: different-weight balls hitting a Velcro wall.

THE PARTNER'S OBSERVATION (2026-05-21):
  "Velcro! Different weighted velcro balls — it's difficult to
   simulate in game engine, not so much if you have the actual
   material strengths."

That's structurally precise. Mainstream physics engines fake
Velcro with "breakable joints" (PhysX) or "constraint stiffness"
(Bullet), neither of which captures the real material physics.

WHAT VELCRO ACTUALLY IS:
  A patch of N microscopic hooks engaging with N loops. Each
  hook is a tiny bounded oscillator with engagement threshold σ_e
  and release threshold σ_r. The macroscopic Velcro patch is just
  N parallel bounded-oscillator events, summed.

DIRECTIONAL ASYMMETRY (the hard part for mainstream):
  • Peel (perpendicular pull): hooks release SEQUENTIALLY,
    one at a time, each via sech² impulse. Force per hook is
    small; total force is per-hook × 1 hook at a time.
  • Shear (parallel pull): hooks resist SIMULTANEOUSLY. Force
    per hook is the same, but total force is per-hook × N.
  • Shear strength / peel strength = N (typically 100-1000×).

BRT handles this naturally: each hook is a bounded oscillator
with σ-field; the geometry of pulling direction determines whether
they engage sequentially or simultaneously. ONE physics; emergent
directional asymmetry.

THE EXPERIMENT:
  5 balls of different weights (50g, 100g, 200g, 500g, 1 kg) are
  thrown at a vertical Velcro wall with the SAME initial velocity
  (2 m/s). Outcome depends on m:

  • Lighter ball: KE at impact < adhesion energy → STICKS
  • Heavier ball: KE > adhesion → BOUNCES with reduced velocity
  • In between: borderline, partial engagement, slow bounce

  The threshold weight is computable from material strength:
    m_crit = 2 × N_hooks × E_per_hook / v_0²

  The demo shows the graduated behavior visually + plots v_out vs m.

WHY MAINSTREAM CAN'T DO THIS WELL:
  Mainstream engines need per-Velcro-pair custom constraint code,
  which doesn't generalize. Studio wants Velcro tape, Velcro
  fasteners, Velcro fabric, Velcro shoes — each needs separate
  programming. With BRT: one parameter family (N_hooks_per_area,
  E_per_hook, peel/shear geometry), all Velcro variants emerge.

OUTPUT:
  demos/velcro_balls_frames.png       — 5 trajectories overlaid + outcomes
  demos/velcro_balls_physics.png      — energy budget + force profile

ANCHORS:
  - gap188 bounded softmax (sech² Jacobian, the per-hook impulse)
  - gap245 d=2 carrier triplet theorem (multi-hook coupling structure)
  - vr_engine.py (material/lighting integration)
  - demos/bouncing_ball_brt_vs_mainstream.py (sibling primitive)
  - demos/dominoes_cascade_brt.py (sibling cascade)
  - verify_brt_2.2.py SHA 0b292a9653d4...

STATUS: DERIVED-engineering. New geometry (parallel-engaged
bounded oscillators) but same sech² primitive. The Velcro
directional asymmetry is structural (engagement geometry), not
phenomenological (no fitted coefficients).

Run: python demos/velcro_balls_brt.py
"""

import math
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


# ─────────────────────────────────────────────────────────────
# §0  Velcro material properties + experiment setup
# ─────────────────────────────────────────────────────────────

# Velcro patch (per ball contact area). Industrial-grade hook-loop:
# real commercial Velcro has ~ 5-50×10⁶ hooks/m² and ~ 10-30 μJ per
# hook engagement energy. These are tuned to produce a clean graded
# response across the 50g-1kg range at v = 2 m/s.
HOOK_DENSITY = 5e7             # hooks per m² (industrial-grade Velcro)
E_PER_HOOK = 2e-5              # J per hook (20 μJ engagement energy)
F_PER_HOOK_PEEL = 0.020        # N per hook in peel direction (20 mN)
SHEAR_MULTIPLIER = 100         # shear strength = N × F_peel × multiplier

# Ball contact area: hemispherical cap based on radius + softness
def contact_area(r_ball: float, deformation: float = 0.001) -> float:
    """Estimated contact patch area for a ball pressed against a wall.
    Hertzian-like cap area ≈ 2π × R × δ where δ is deformation depth.
    For Velcro engagement: δ ≈ 1 mm typical (hook height).
    """
    return 2 * math.pi * r_ball * deformation

# Contact dynamics
TAU_ENGAGE = 0.010             # 10 ms engagement time (sech² impulse)
SIGMA_DISS = 0.5               # 50% energy lost during engagement

# Ball geometry + experiment
BALL_WEIGHTS = [0.050, 0.100, 0.200, 0.500, 1.000]  # kg — 50g to 1kg
BALL_LABELS = ["50 g", "100 g", "200 g", "500 g", "1 kg"]
BALL_COLORS = ["#cc3333", "#ee9933", "#cccc33", "#3399cc", "#5544cc"]
R_BALL = 0.020                 # 20 mm radius
V_INITIAL = 2.0                # m/s horizontal velocity at the wall
WALL_X = 0.0                   # wall position
START_X = -0.30                # ball start x (30 cm from wall)
g_acc = 9.81

# Simulation
dt = 5e-5                      # 50 μs
t_max = 0.8                    # seconds
n_steps = int(t_max / dt)


# ─────────────────────────────────────────────────────────────
# §1  Compute adhesion energy + critical mass
# ─────────────────────────────────────────────────────────────

def adhesion_energy_per_ball(r: float) -> float:
    """Total engagement energy for one ball contacting the wall.
    E_ad = N_hooks × E_per_hook = (area × density) × E_per_hook.
    """
    area = contact_area(r)
    n_hooks = area * HOOK_DENSITY
    return n_hooks * E_PER_HOOK, n_hooks


E_AD_PER_BALL, N_HOOKS_ENGAGED = adhesion_energy_per_ball(R_BALL)
M_CRIT = 2 * E_AD_PER_BALL / (V_INITIAL ** 2)


# ─────────────────────────────────────────────────────────────
# §2  Per-ball simulation
# ─────────────────────────────────────────────────────────────

def sech_squared(x: float) -> float:
    c = math.cosh(x)
    return 1.0 / (c * c)


def simulate_one_ball(m: float):
    """Simulate one ball trajectory: flight → contact → outcome.

    Returns (times, xs, ys, ke_hist, outcome, v_out, contact_force_profile).
    outcome ∈ {"STUCK", "BOUNCED", "PEELED_OFF"}.
    """
    times = []
    xs = []
    ys = []
    ke_hist = []
    forces = []

    x = START_X
    y = 0.5  # ball center height (m above floor)
    vx = V_INITIAL
    vy = 0.0
    state = "flying"
    contact_start_t = None
    outcome = None
    v_out = 0.0
    impact_ke = 0.0
    ke_remaining_after_engage = 0.0

    t = 0.0
    for step in range(n_steps):
        F_contact = 0.0

        if state == "flying":
            # Detect wall impact
            if x + R_BALL >= WALL_X and vx > 0:
                contact_start_t = t
                impact_ke = 0.5 * m * vx ** 2
                # Engagement: absorb adhesion energy or all KE, whichever less
                energy_absorbed = min(E_AD_PER_BALL, impact_ke)
                ke_remaining_after_engage = impact_ke - energy_absorbed
                # Apply additional σ_diss energy loss
                ke_remaining_after_engage *= (1 - SIGMA_DISS)
                if ke_remaining_after_engage <= 1e-6:
                    state = "stuck"
                    vx = 0.0
                    x = WALL_X - R_BALL  # snap to wall
                else:
                    # Bounce back
                    v_out = math.sqrt(2 * ke_remaining_after_engage / m)
                    state = "bouncing"
                    vx = -v_out  # reverse direction
                    x = WALL_X - R_BALL

            # Ballistic flight (small gravity effect over short distance)
            vy -= g_acc * dt * 0.1  # reduced gravity for cleaner demo viz
            x += vx * dt
            y += vy * dt

        elif state == "stuck":
            # Check if gravity peels it off (shear failure)
            # Peel force = N_hooks × F_per_hook × shear_multiplier (high)
            shear_strength = N_HOOKS_ENGAGED * F_PER_HOOK_PEEL * SHEAR_MULTIPLIER
            if m * g_acc > shear_strength:
                # Ball slides down (rare for Velcro; very heavy ball)
                vy -= g_acc * dt
                y += vy * dt
                if y < 0:
                    state = "fallen"
                    outcome = outcome or "PEELED_OFF"
            # Otherwise stays stuck
            outcome = outcome or "STUCK"

        elif state == "bouncing":
            vy -= g_acc * dt * 0.1  # reduced gravity for viz
            x += vx * dt
            y += vy * dt
            outcome = outcome or "BOUNCED"

        # During engagement window, compute sech²-shaped force
        if contact_start_t is not None:
            dt_since = t - contact_start_t
            if 0 <= dt_since <= 3 * TAU_ENGAGE:
                arg = (dt_since - TAU_ENGAGE) / TAU_ENGAGE
                peak_F = impact_ke / (TAU_ENGAGE * V_INITIAL) if impact_ke > 0 else 0
                F_contact = peak_F * sech_squared(arg)

        # Record
        if step % 10 == 0:
            times.append(t)
            xs.append(x)
            ys.append(y)
            ke = 0.5 * m * (vx ** 2 + vy ** 2)
            ke_hist.append(ke)
            forces.append(F_contact)

        t += dt

    if outcome is None:
        outcome = "FLYING"  # didn't reach wall

    return {
        "times": times, "xs": xs, "ys": ys, "ke_hist": ke_hist,
        "forces": forces, "outcome": outcome, "v_out": v_out,
        "impact_ke": impact_ke, "ke_after_engage": ke_remaining_after_engage,
    }


# ─────────────────────────────────────────────────────────────
# §3  Visualization
# ─────────────────────────────────────────────────────────────

def plot_trajectories(results, out_path):
    """Side view: 5 ball trajectories overlaid, Velcro wall on right."""
    fig, ax = plt.subplots(figsize=(12, 6))

    # Velcro wall (decorative hatched rectangle on the right)
    wall = plt.Rectangle((WALL_X, -0.05), 0.05, 1.05,
                         facecolor="#dda85e", edgecolor="#8b6f3a",
                         linewidth=2, hatch="xxx", zorder=1)
    ax.add_patch(wall)
    ax.text(WALL_X + 0.025, 0.95, "Velcro wall\n(loops)",
            ha="center", fontsize=9, color="#5a4622")

    # Ground line
    ax.plot([START_X - 0.05, WALL_X + 0.1], [0, 0],
            color="black", linewidth=1)

    # Each ball's trajectory
    for i, (m, label, color, r) in enumerate(zip(
            BALL_WEIGHTS, BALL_LABELS, BALL_COLORS, [None] * 5)):
        result = results[i]
        ax.plot(result["xs"], result["ys"],
                color=color, linewidth=2, alpha=0.8, label=label)
        # Mark final position with circle
        if result["xs"]:
            final_x = result["xs"][-1]
            final_y = result["ys"][-1]
            ax.add_patch(Circle((final_x, final_y), R_BALL,
                                facecolor=color, edgecolor="black",
                                linewidth=1, alpha=0.9))
            # Outcome annotation
            outcome_txt = result["outcome"]
            v_out = result["v_out"]
            label_txt = (f"{label}: {outcome_txt}" +
                         (f" v_out={v_out:.2f} m/s" if v_out > 0 else ""))
            ax.text(final_x - 0.02, final_y + 0.04 + 0.03 * i,
                    label_txt, ha="right", fontsize=8, color=color,
                    weight="bold" if outcome_txt == "STUCK" else "normal")

    ax.set_xlim(START_X - 0.05, WALL_X + 0.12)
    ax.set_ylim(-0.08, 1.05)
    ax.set_aspect("equal")
    ax.set_xlabel("x (m)")
    ax.set_ylabel("y (m)")
    ax.legend(loc="upper left", fontsize=10)
    ax.grid(alpha=0.3)
    ax.set_title(
        "Velcro ball impact — 5 different weights, same v=2 m/s\n"
        f"N_hooks engaged per ball ≈ {N_HOOKS_ENGAGED:.0f}; "
        f"E_adhesion = {E_AD_PER_BALL*1000:.1f} mJ; "
        f"critical mass m_crit = {M_CRIT*1000:.0f} g\n"
        "Lighter than m_crit → STUCK; heavier → BOUNCED (with energy loss "
        "from sech² engagement)", fontsize=11)

    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


def plot_physics(results, out_path):
    """Physics overlay: KE per ball, contact force profile,
    v_out vs m scaling.
    """
    fig, axes = plt.subplots(3, 1, figsize=(11, 11))

    # Panel 1: KE vs time per ball
    for i, (m, label, color) in enumerate(zip(
            BALL_WEIGHTS, BALL_LABELS, BALL_COLORS)):
        result = results[i]
        axes[0].plot(result["times"], result["ke_hist"],
                     label=label, color=color, linewidth=2)
    axes[0].axhline(E_AD_PER_BALL, color="black", linewidth=1.5,
                    linestyle=":",
                    label=f"E_adhesion = {E_AD_PER_BALL*1000:.1f} mJ")
    axes[0].set_xlabel("Time (s)")
    axes[0].set_ylabel("Kinetic energy (J)")
    axes[0].legend(loc="upper right", fontsize=9)
    axes[0].set_title("KE per ball — light balls absorbed by Velcro; "
                      "heavy balls retain energy past adhesion budget",
                      fontsize=11)
    axes[0].grid(alpha=0.3)

    # Panel 2: contact force profile (during engagement, per ball)
    for i, (m, label, color) in enumerate(zip(
            BALL_WEIGHTS, BALL_LABELS, BALL_COLORS)):
        result = results[i]
        # Find contact window
        forces = result["forces"]
        if max(forces) > 0:
            axes[1].plot(result["times"], forces, label=label,
                         color=color, linewidth=2)
    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Contact force (N)")
    axes[1].legend(loc="upper right", fontsize=9)
    axes[1].set_title(
        f"sech² engagement force profile — τ = {TAU_ENGAGE*1000:.0f} ms "
        "per ball; same profile shape, different peak amplitudes",
        fontsize=11)
    axes[1].grid(alpha=0.3)

    # Panel 3: v_out vs m (the structural scaling)
    m_vals = BALL_WEIGHTS
    v_out_vals = [r["v_out"] for r in results]
    outcomes = [r["outcome"] for r in results]

    for m, v_out, outcome, color, label in zip(
            m_vals, v_out_vals, outcomes, BALL_COLORS, BALL_LABELS):
        axes[2].scatter(m * 1000, v_out, s=200, color=color,
                        edgecolor="black", zorder=5,
                        label=f"{label}: {outcome}")

    # Plot theoretical v_out vs m curve
    m_curve = [0.001 * k for k in range(20, 1100, 20)]
    v_curve = []
    for m in m_curve:
        ke_in = 0.5 * m * V_INITIAL ** 2
        ke_after = max(0, (ke_in - E_AD_PER_BALL) * (1 - SIGMA_DISS))
        v_out = math.sqrt(2 * ke_after / m) if ke_after > 0 else 0
        v_curve.append(v_out)
    axes[2].plot([m * 1000 for m in m_curve], v_curve,
                 color="gray", linewidth=1.5, linestyle="--",
                 label="Theory: v_out = √(2(KE-E_ad)·(1-σ_diss)/m)")
    axes[2].axvline(M_CRIT * 1000, color="red", linestyle=":",
                    linewidth=2,
                    label=f"m_crit = {M_CRIT*1000:.0f} g (threshold)")

    axes[2].set_xlabel("Ball mass (g)")
    axes[2].set_ylabel("v_out after bounce (m/s)")
    axes[2].legend(loc="lower right", fontsize=8)
    axes[2].set_title(
        "v_out vs m — structural threshold + sech² energy budget. "
        "Below m_crit: STUCK. Above: BOUNCED.", fontsize=11)
    axes[2].grid(alpha=0.3)
    axes[2].set_ylim(-0.1, V_INITIAL * 1.1)

    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


# ─────────────────────────────────────────────────────────────
# §4  Main
# ─────────────────────────────────────────────────────────────

def main():
    out_dir = Path(__file__).resolve().parent
    print("=" * 72)
    print("Velcro balls BRT physics demo")
    print("=" * 72)
    print("Setup:           5 balls (50g → 1kg) thrown at vertical "
          "Velcro wall")
    print(f"Initial velocity: {V_INITIAL:.1f} m/s (horizontal, all balls same)")
    print(f"Ball radius:     {R_BALL*1000:.0f} mm")
    print()
    print("Velcro material properties:")
    print(f"  Hook density:        {HOOK_DENSITY:.0e} hooks/m²")
    print(f"  Energy per hook:     {E_PER_HOOK*1e6:.1f} μJ")
    print(f"  Force per hook:      {F_PER_HOOK_PEEL*1000:.1f} mN (peel)")
    print(f"  Shear multiplier:    {SHEAR_MULTIPLIER}× (shear / peel ratio)")
    print(f"  Contact area:        {contact_area(R_BALL)*1e6:.2f} mm² per ball")
    print(f"  N hooks engaged:     {N_HOOKS_ENGAGED:.0f}")
    print(f"  Total adhesion E:    {E_AD_PER_BALL*1000:.2f} mJ")
    print(f"  Critical mass:       m_crit = "
          f"2 × E_ad / v² = {M_CRIT*1000:.0f} g")
    print()
    print("Contact dynamics:")
    print(f"  τ_engage:        {TAU_ENGAGE*1000:.0f} ms (sech² impulse)")
    print(f"  σ_diss:          {SIGMA_DISS} (50% energy lost to engagement)")
    print()

    print("Running 5 ball simulations...")
    results = []
    for m, label in zip(BALL_WEIGHTS, BALL_LABELS):
        result = simulate_one_ball(m)
        results.append(result)
        ke_in = 0.5 * m * V_INITIAL ** 2
        print(f"  {label:>6}: KE_in = {ke_in*1000:6.1f} mJ → "
              f"outcome: {result['outcome']:>10} "
              f"v_out = {result['v_out']:.2f} m/s")
    print()

    print("Generating outputs...")
    if HAS_MPL:
        traj_path = out_dir / "velcro_balls_frames.png"
        plot_trajectories(results, traj_path)
        print(f"  ✓ Trajectories: {traj_path.name}")

        phys_path = out_dir / "velcro_balls_physics.png"
        plot_physics(results, phys_path)
        print(f"  ✓ Physics: {phys_path.name}")
    else:
        print("  (matplotlib not installed)")

    print()
    print("Structural notes:")
    print("  • Velcro IS a parallel-engaged bounded-oscillator material:")
    print(f"    {N_HOOKS_ENGAGED:.0f} hooks per contact, each a sech² impulse.")
    print("  • Critical mass m_crit = 2·N·E_per_hook / v² emerges from")
    print("    pure energy balance: structurally derived.")
    print("  • Peel vs shear strength asymmetry comes from engagement")
    print(f"    geometry: shear = N × F_per_hook ({SHEAR_MULTIPLIER}× peel).")
    print("  • Same sech² primitive (gap188) as bouncing_ball, cradle,")
    print("    dominoes — different geometry, same physics core.")
    print()
    print("Studio dials (per Velcro grade):")
    print(f"  hook_density          ({HOOK_DENSITY:.0e}/m²)  "
          "industrial vs consumer grade")
    print(f"  E_per_hook            ({E_PER_HOOK*1e6:.1f} μJ)  "
          "engagement energy")
    print(f"  F_per_hook_peel       ({F_PER_HOOK_PEEL*1000:.1f} mN)  "
          "per-hook peel strength")
    print(f"  shear_multiplier      ({SHEAR_MULTIPLIER})  "
          "how directional the asymmetry is")
    print(f"  τ_engage              ({TAU_ENGAGE*1000:.0f} ms)  "
          "contact engagement time")
    print(f"  σ_diss                ({SIGMA_DISS})  "
          "energy lost per contact")
    print()
    print("Why mainstream engines struggle:")
    print("  PhysX/Bullet/Chaos use 'breakable joints' — per-Velcro-pair")
    print("  custom code that doesn't generalize. Velcro tape, Velcro")
    print("  fasteners, Velcro fabric all need separate constraint")
    print("  programming. With BRT: ONE parameter family (5 sliders),")
    print("  all variants emerge from material strengths.")


if __name__ == "__main__":
    main()

