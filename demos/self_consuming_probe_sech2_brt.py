#!/usr/bin/env python3
"""self_consuming_probe_sech2_brt.py

BiPlay physics demo: 1 kg self-consuming sech² probe — chemical
launch from Earth, then pair-production acceleration where the
payload IS the propellant.

THE OPERATOR'S MISSION CONCEPT (2026-05-21):
  "send a 1kg probe as fast as we can chemical launch from earth
  for v then once left orbit fire up the sech2 watch it destroy
  itself as it accelerates fast, the 1kg payload is the projectile
  the idea is to work out how much fuel needed etc to keep the
  pair production in process for 1kg and launch it"

THE MISSION:
  Phase 1: Chemical launch (Saturn-V-class upper-stage or smaller)
           delivers a 1 kg probe to Earth escape velocity v₀.
  Phase 2: Once outside Earth's gravity well, the sech² magnetic
           confinement fires. At the σ*-saturation surface
           (gap149-150), the probe's own matter converts to
           pair-produced exhaust via Jackiw-Rebbi zero modes on
           the tanh wall. The payload IS the propellant.
  Endgame: Some fraction of the original 1 kg arrives at target
           with relativistic velocity. The probe is the projectile;
           the kinetic energy at arrival IS the delivered payload.

WHY SELF-CONSUMPTION IS STRUCTURALLY DIFFERENT:
  In a normal rocket: payload + propellant; propellant ejected.
  In a sech²-pair-production probe: the matter that crosses the
  σ*-saturation surface becomes the directed exhaust via CPT
  isometry (gap49: σ → -σ maps matter ↔ antimatter). No separate
  propellant tank. The probe slowly disappears as it accelerates.

THE FUEL QUESTION:
  Pair production at the σ*-saturation surface is TOPOLOGICAL
  (Jackiw-Rebbi zero modes; not energy-density-driven). The
  rest-mass energy of the converted matter (mc²) becomes the
  exhaust kinetic energy via the CPT-separated pair-emission
  geometry — NOT a separate energy expenditure.

  What the probe DOES need: electrical/laser power to maintain
  the sech² magnetic field that creates the σ-gradient. This is
  the "fuel" the operator asked about: NOT propellant, but the
  field-maintenance energy budget.

  Onboard power options (operator-clarified 2026-05-21: "cant use
  solar can use small nuclear as is already tested and in the wild"):
  - RTG (radioisotope, Pu-238): ~10 W/kg, decades-long lifetime
    MAINSTREAM-TESTED: Voyager 1+2 (1977 launch, still operating
    2024), Curiosity Mars rover (2012-), Perseverance rover (2020-),
    New Horizons (2006-2024+). Multi-decade flight heritage.
  - Compact fission (Kilopower / KRUSTY class): 100-300 W/kg
    MAINSTREAM-TESTED: NASA KRUSTY 2018 demonstrated 1 kW continuous
    at Nevada Test Site; TRL 5-6. Kilopower mission profile design
    targets lunar/Mars surface power; same hardware works in vacuum.
  - Solar: NOT VIABLE for deep space (1/r² falloff makes solar
    impractical beyond ~5 AU; useless past Jupiter)
  - Beamed power: limited range; deferred future work

QUANTITATIVE TARGETS:
  • Mars rendezvous (0.5 AU at 30 km/s)
  • Heliopause (100 AU, requires ~300 km/s = 0.001c)
  • Proxima Centauri (4.24 ly, want 0.1c arrival to do science)
  • Aspirational interstellar (0.5c, 0.9c)

RELATIVISTIC CORRECTIONS:
  At low velocities (<0.1c) Newtonian Tsiolkovsky is adequate.
  At higher velocities the relativistic rocket equation:
      v/c = tanh((v_ex/c) × ln(m₀/m_f))
  For v_ex = c (annihilation pair production):
      v/c = tanh(ln(MR)) = (MR² - 1)/(MR² + 1)
      MR = sqrt((1+v/c)/(1-v/c))

OUTPUTS:
  demos/self_consuming_probe_frames.png  — mass + velocity + distance
  demos/self_consuming_probe_physics.png — energy budget + targets

REPRODUCIBILITY ANCHOR:
  verify_brt_2.2.py SHA 0b292a9653d4...

STATUS:
  - Tsiolkovsky + relativistic rocket equation: MAINSTREAM
  - Sech² magnetic profile: DERIVED (gap37 → gap126)
  - Pair production at σ*-saturation: DERIVED-math
    (gap149-150, 50+52 PASS), EXPLORATORY-engineering
  - CPT separation produces directed thrust: DERIVED-structural
    (gap49 CPT isometry)
  - Field-maintenance power requirement: ESTIMATED via gap128
    engine-test-satellite budget (10-100 W per kg of probe)

INTERPRETATION:
  This is a thought experiment with numbers attached. The math
  is anchored; no working pair-production thruster exists. If
  the framework's pair-production geometry is correct, this
  mission profile is the most fuel-efficient possible (rest
  mass directly converted to directed exhaust, v_ex = c).

  THE FRAMING REGISTER (operator 2026-05-21):
    "what we are building is impulse its less than FTL but can
    go n % of it"

  This is precise. The probe is an IMPULSE drive: bounded by c,
  not faster than light. The achievable n% of c depends on
  acceleration profile + burn time + mass-ratio budget. At 0.01g
  for 1.5 yr: 0.0157c. At 0.01g for 15 yr: 0.16c. At 1g cascade-
  sustained for 5 yr: 0.98c. None of these break special
  relativity; all are within the bounded-oscillator architecture
  the framework gives (gap125-131, gap149-150, gap175).

  No FTL claim. Bounded n% of c. That's the right register.

ANCHORS:
  - gap37  — tanh uniqueness
  - gap49  — CPT isometry (σ ↔ -σ matter ↔ antimatter)
  - gap125 — warp bubble tanh shape function
  - gap126 — B(r) = B₀·sech²((r-R)/δ)
  - gap127 — subwarp propulsion mass-ratio table
  - gap128 — engine test satellite (4-phase roadmap, $50K)
  - gap149 — Jackiw-Rebbi pair production on tanh wall (50/50 PASS)
  - gap150 — bounded equilibrium crossover (52/52 PASS)
  - gap175 — continuous 0.01g thrust acceleration times (58/58)
  - gap176 — geometric engine blueprint
  - demos/chemical_rocket_sech2_augmentation_brt.py (atmospheric scope)
  - demos/deep_space_propulsion_brt.py (vacuum scope)

Run: python demos/self_consuming_probe_sech2_brt.py
"""

import math
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


# ─────────────────────────────────────────────────────────────
# §1  Constants — probe + mission + physics
# ─────────────────────────────────────────────────────────────

C_LIGHT = 2.998e8                  # m/s
G_0 = 9.80665                      # m/s²
AU_M = 1.496e11                    # m
LIGHT_YEAR_M = 9.461e15            # m
SECONDS_PER_DAY = 86400.0
SECONDS_PER_YEAR = 365.25 * SECONDS_PER_DAY

# Probe specification
M_PROBE_INITIAL = 1.0              # kg, total probe mass (payload IS propellant)
V0_CHEMICAL_LAUNCH = 16_000.0      # m/s, post-chemical-launch escape velocity
                                   # (Saturn-V-class TLI gives ~14-16 km/s)

# sech² propulsion characteristics
V_EXHAUST_PAIR = C_LIGHT           # m/s, annihilation pair production
                                   # (CPT isometry directs both halves)
DEFAULT_ACCEL = 0.01 * G_0         # 0.0981 m/s², gap175 "continuous 0.01g"

# Field-maintenance power (sech² magnetic confinement)
P_FIELD_PER_KG = 50.0              # W/kg, scaled from gap128 CubeSat budget
                                   # (50 W for 1-2 kg CubeSat thruster)

# Onboard power source options — ONLY NUCLEAR (solar dies past ~5 AU)
# Both are mainstream-tested with flight heritage:
P_RTG_W_PER_KG = 10.0              # W/kg, MMRTG-class (Voyager,
                                   # Curiosity, Perseverance, New Horizons)
P_KILOPOWER_W_PER_KG = 200.0       # W/kg, NASA Kilopower / KRUSTY
                                   # (demonstrated 1 kW at NTS 2018; TRL 5-6)

# Mission targets
MISSION_TARGETS = [
    ("Mars rendezvous",  0.5 * AU_M,            30_000.0),       # 30 km/s
    ("Heliopause",       100.0 * AU_M,          0.001 * C_LIGHT),  # 0.001c
    ("Oort cloud edge",  5000.0 * AU_M,         0.005 * C_LIGHT),
    ("Proxima Cen",      4.24 * LIGHT_YEAR_M,   0.1 * C_LIGHT),   # 0.1c arrival
    ("Aspirational 0.5c", 4.24 * LIGHT_YEAR_M,  0.5 * C_LIGHT),
    ("Aspirational 0.9c", 4.24 * LIGHT_YEAR_M,  0.9 * C_LIGHT),
]

# Simulation parameters
T_MAX_YR = 100.0
T_MAX_S = T_MAX_YR * SECONDS_PER_YEAR


# ─────────────────────────────────────────────────────────────
# §2  Helper — relativistic rocket equation
# ─────────────────────────────────────────────────────────────

def mass_ratio_relativistic(v_final: float, v_exhaust: float = C_LIGHT,
                             v_initial: float = 0.0) -> float:
    """Mass ratio m_initial/m_final to accelerate from v_initial to
    v_final with given v_exhaust.

    For v_exhaust = c (annihilation), the relativistic rocket equation:
      v/c = tanh((v_ex/c) × ln(MR))
      MR = exp((c/v_ex) × arctanh(v/c))

    Combined initial + final via velocity addition:
      v_rel = (v_final - v_initial) / (1 - v_final × v_initial / c²)

    For v_initial << c (chemical launch ~16 km/s, v/c ~ 5×10⁻⁵):
      v_rel ≈ v_final (good approximation)
    """
    # Relativistic velocity composition (Earth frame → probe frame)
    if v_initial > 0:
        v_eff = (v_final - v_initial) / (1 - v_final * v_initial / C_LIGHT ** 2)
    else:
        v_eff = v_final
    if v_eff >= v_exhaust:
        return float("inf")
    # MR = exp((c / v_ex) × arctanh(v/c))
    arg = (C_LIGHT / v_exhaust) * math.atanh(v_eff / C_LIGHT)
    return math.exp(arg)


def remaining_mass(v_final: float, m_initial: float = M_PROBE_INITIAL,
                    v_exhaust: float = C_LIGHT,
                    v_initial: float = V0_CHEMICAL_LAUNCH) -> float:
    """How much of m_initial survives to v_final?"""
    mr = mass_ratio_relativistic(v_final, v_exhaust, v_initial)
    if mr == float("inf"):
        return 0.0
    return m_initial / mr


# ─────────────────────────────────────────────────────────────
# §3  Trajectory simulator (self-consuming, continuous accel)
# ─────────────────────────────────────────────────────────────

def simulate_probe(accel: float, m_initial: float = M_PROBE_INITIAL,
                    v_initial: float = V0_CHEMICAL_LAUNCH,
                    v_target: float = 0.5 * C_LIGHT) -> dict:
    """Simulate the self-consuming probe trajectory.

    Acceleration is held approximately constant by reducing exhaust
    flow as mass decreases (which is physically required to maintain
    a given thrust as m drops). The MASS of the probe DECREASES as
    it accelerates — this is the self-consumption.

    Returns time history of velocity, mass, distance.
    """
    times, vs, ms, ds = [], [], [], []
    t = 0.0
    v = v_initial
    m = m_initial
    d = 0.0
    dt = SECONDS_PER_DAY

    while t <= T_MAX_S and v < v_target and m > 1e-6:
        # Relativistic factor
        gamma = 1.0 / math.sqrt(1.0 - (v / C_LIGHT) ** 2)
        # Effective acceleration in Earth frame (decreases as v → c)
        a_eff = accel / gamma ** 3
        # Update velocity (small-step approximation)
        v_new = v + a_eff * dt
        if v_new > 0.999 * C_LIGHT:
            v_new = 0.999 * C_LIGHT
        # Mass loss from pair production: m_dot relates to thrust + v_ex
        # F = m_dot × v_ex (Tsiolkovsky derivative)
        # For acceleration a on mass m: F = m × a
        # → m_dot = m × a / v_ex
        m_dot = m * a_eff / V_EXHAUST_PAIR
        m_new = m - m_dot * dt
        if m_new < 0:
            m_new = 0.0
        # Distance update
        d += 0.5 * (v + v_new) * dt
        v = v_new
        m = m_new
        t += dt
        times.append(t)
        vs.append(v)
        ms.append(m)
        ds.append(d)

    return {
        "times": times, "v": vs, "m": ms, "d": ds,
        "final_v": v, "final_m": m, "final_d": d, "burn_time": t,
        "accel": accel, "v_initial": v_initial,
        "v_target_reached": v >= v_target * 0.99,
    }


# ─────────────────────────────────────────────────────────────
# §4  Mission-target evaluation
# ─────────────────────────────────────────────────────────────

def evaluate_target(name: str, distance: float, v_target: float,
                     accel: float = DEFAULT_ACCEL) -> dict:
    """For a given mission target, compute:
       - Mass ratio needed (relativistic)
       - Final mass remaining
       - Burn duration to reach v_target
       - Coast time after burn until target distance reached
       - Total mission duration
       - Field-maintenance energy budget
    """
    mr = mass_ratio_relativistic(v_target)
    m_final = M_PROBE_INITIAL / mr if mr != float("inf") else 0.0

    # Burn time at fixed accel (approximate; ignores γ³ correction for
    # the "headline" number, then corrects below)
    burn_time = v_target / accel

    # Distance covered during burn (constant accel from v0): v0*t + ½at²
    dist_during_burn = (V0_CHEMICAL_LAUNCH * burn_time
                        + 0.5 * accel * burn_time ** 2)

    # Coast time after burn
    dist_remaining = distance - dist_during_burn
    if dist_remaining > 0 and v_target > 0:
        coast_time = dist_remaining / v_target
    else:
        coast_time = 0.0

    total_time = burn_time + coast_time

    # Field-maintenance energy over the burn (sech² magnetic field)
    avg_mass = (M_PROBE_INITIAL + m_final) / 2.0
    power_W = P_FIELD_PER_KG * avg_mass
    field_energy_J = power_W * burn_time

    # Power-source mass needed (if RTG): power / 10 W/kg
    rtg_mass_required = power_W / P_RTG_W_PER_KG
    kilopower_mass_required = power_W / P_KILOPOWER_W_PER_KG

    # Final kinetic energy delivered at target
    gamma_final = 1.0 / math.sqrt(1.0 - (v_target / C_LIGHT) ** 2)
    ke_final = (gamma_final - 1.0) * m_final * C_LIGHT ** 2 if m_final > 0 else 0.0

    return {
        "name": name, "distance_m": distance, "v_target": v_target,
        "mass_ratio": mr, "m_final_kg": m_final,
        "burn_time_s": burn_time, "coast_time_s": coast_time,
        "total_time_s": total_time,
        "field_power_W": power_W, "field_energy_J": field_energy_J,
        "rtg_mass_kg": rtg_mass_required,
        "kilopower_mass_kg": kilopower_mass_required,
        "ke_delivered_J": ke_final,
    }


# ─────────────────────────────────────────────────────────────
# §5  Visualization
# ─────────────────────────────────────────────────────────────

def plot_self_consumption(traj: dict, out_path) -> None:
    """4-panel showing mass loss + velocity + distance + KE growth."""
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    t_yr = [t / SECONDS_PER_YEAR for t in traj["times"]]

    # (0,0) Velocity vs time
    v_c = [v / C_LIGHT for v in traj["v"]]
    axes[0][0].plot(t_yr, v_c, color="#2266cc", linewidth=2)
    axes[0][0].axhline(1.0, color="black", linestyle=":",
                       linewidth=1, label="c")
    axes[0][0].set_xlabel("Time (years)")
    axes[0][0].set_ylabel("Velocity (v/c)")
    axes[0][0].legend(loc="lower right")
    axes[0][0].grid(alpha=0.3)
    axes[0][0].set_title(
        f"Velocity profile — relativistic asymptote\n"
        f"Final: {traj['final_v']/C_LIGHT:.4f}c at t = "
        f"{traj['burn_time']/SECONDS_PER_YEAR:.2f} yr",
        fontsize=10)

    # (0,1) Mass remaining vs velocity (THE DESTRUCTION CURVE)
    v_c_full = [v / C_LIGHT for v in traj["v"]]
    axes[0][1].plot(v_c_full, traj["m"], color="#cc3333", linewidth=2)
    axes[0][1].axhline(M_PROBE_INITIAL, color="gray", linestyle=":",
                       linewidth=1, label="Initial 1 kg")
    axes[0][1].set_xlabel("Velocity (v/c)")
    axes[0][1].set_ylabel("Probe mass remaining (kg)")
    axes[0][1].legend(loc="upper right")
    axes[0][1].grid(alpha=0.3)
    axes[0][1].set_title(
        f"Self-consumption: payload IS the propellant\n"
        f"Final mass: {traj['final_m']*1000:.0f} g of original 1 kg",
        fontsize=10)

    # (1,0) Distance covered vs time
    d_ly = [d / LIGHT_YEAR_M for d in traj["d"]]
    axes[1][0].plot(t_yr, d_ly, color="#33aa55", linewidth=2)
    # Reference distances
    axes[1][0].axhline(100 * AU_M / LIGHT_YEAR_M, color="orange",
                       linestyle=":", linewidth=1, label="Heliopause (100 AU)")
    axes[1][0].axhline(4.24, color="purple", linestyle=":",
                       linewidth=1, label="Proxima Cen (4.24 ly)")
    axes[1][0].set_xlabel("Time (years)")
    axes[1][0].set_ylabel("Distance (light-years)")
    axes[1][0].set_yscale("log")
    axes[1][0].legend(loc="lower right", fontsize=8)
    axes[1][0].grid(alpha=0.3, which="both")
    axes[1][0].set_title(
        f"Distance covered (log scale)\n"
        f"Final: {traj['final_d']/LIGHT_YEAR_M:.3f} ly in "
        f"{traj['burn_time']/SECONDS_PER_YEAR:.1f} yr",
        fontsize=10)

    # (1,1) Kinetic energy growth (relativistic)
    ke_J = [(1.0 / math.sqrt(1 - (v / C_LIGHT) ** 2) - 1) * m * C_LIGHT ** 2
            for v, m in zip(traj["v"], traj["m"])]
    axes[1][1].plot(t_yr, ke_J, color="#9933cc", linewidth=2)
    axes[1][1].set_xlabel("Time (years)")
    axes[1][1].set_ylabel("Relativistic KE (J)")
    axes[1][1].set_yscale("log")
    axes[1][1].grid(alpha=0.3, which="both")
    ke_final = ke_J[-1] if ke_J else 0
    axes[1][1].set_title(
        f"Relativistic kinetic energy delivered\n"
        f"Final: {ke_final:.2e} J = "
        f"{ke_final / 4.184e15:.1f} kilotons TNT equivalent",
        fontsize=10)

    fig.suptitle(
        "Self-consuming 1-kg sech² probe (v_exhaust = c, pair production)\n"
        f"Phase 1: chemical launch v₀ = {V0_CHEMICAL_LAUNCH/1000:.0f} km/s  "
        f"|  Phase 2: continuous {traj['accel']/G_0:.4f}g (gap175)",
        fontsize=11)
    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


def plot_target_evaluation(target_results: list, out_path) -> None:
    """Bar charts: mission duration + mass remaining + power needed."""
    fig, axes = plt.subplots(3, 1, figsize=(12, 11))

    names = [r["name"] for r in target_results]
    x_pos = list(range(len(names)))

    # (0) Mission duration in years
    durations = [r["total_time_s"] / SECONDS_PER_YEAR for r in target_results]
    bars0 = axes[0].bar(x_pos, durations, color="#33aa55", alpha=0.8)
    for bar, d in zip(bars0, durations):
        if d < 100:
            axes[0].text(bar.get_x() + bar.get_width() / 2, d * 1.05,
                         f"{d:.2f} yr", ha="center", fontsize=8)
    axes[0].set_xticks(x_pos)
    axes[0].set_xticklabels(names, fontsize=9, rotation=15)
    axes[0].set_ylabel("Total mission time (years, log)")
    axes[0].set_yscale("log")
    axes[0].grid(alpha=0.3, axis="y", which="both")
    axes[0].set_title("Mission duration per target\n"
                      "(burn time + coast time at v_target)",
                      fontsize=11)

    # (1) Mass remaining vs target velocity
    m_final = [r["m_final_kg"] * 1000 for r in target_results]  # grams
    bars1 = axes[1].bar(x_pos, m_final, color="#cc3333", alpha=0.8)
    axes[1].axhline(1000, color="gray", linestyle=":", linewidth=1,
                    label="1 kg initial")
    for bar, m in zip(bars1, m_final):
        axes[1].text(bar.get_x() + bar.get_width() / 2, m + 30,
                     f"{m:.0f} g", ha="center", fontsize=8)
    axes[1].set_xticks(x_pos)
    axes[1].set_xticklabels(names, fontsize=9, rotation=15)
    axes[1].set_ylabel("Mass remaining at target (g)")
    axes[1].legend(loc="upper right")
    axes[1].grid(alpha=0.3, axis="y")
    axes[1].set_title("Self-consumption: payload mass at arrival\n"
                      "Lower v_target → more mass survives; higher → less",
                      fontsize=11)

    # (2) Field-maintenance energy + onboard power-source mass
    rtg_mass = [r["rtg_mass_kg"] for r in target_results]
    kilopower_mass = [r["kilopower_mass_kg"] for r in target_results]
    width = 0.35
    axes[2].bar([x - width/2 for x in x_pos], rtg_mass, width,
                color="#3399cc", alpha=0.8,
                label="RTG mass needed (10 W/kg, Voyager/Curiosity flight heritage)")
    axes[2].bar([x + width/2 for x in x_pos], kilopower_mass, width,
                color="#9933cc", alpha=0.8,
                label="Kilopower mass needed (200 W/kg, KRUSTY-tested 2018)")
    axes[2].set_xticks(x_pos)
    axes[2].set_xticklabels(names, fontsize=9, rotation=15)
    axes[2].set_ylabel("Onboard power-source mass (kg)")
    axes[2].set_yscale("log")
    axes[2].legend(loc="upper left")
    axes[2].grid(alpha=0.3, axis="y", which="both")
    axes[2].set_title(
        "Onboard power-source mass for sech² field maintenance\n"
        "(field power ~ 50 W/kg of probe; mass excluded from 1 kg payload)",
        fontsize=11)

    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


# ─────────────────────────────────────────────────────────────
# §6  Main + terminal output
# ─────────────────────────────────────────────────────────────

def fmt_time(t_s: float) -> str:
    if t_s == float("inf"):
        return "never (>100 yr)"
    yrs = t_s / SECONDS_PER_YEAR
    if yrs >= 1.0:
        return f"{yrs:.2f} yr"
    days = t_s / SECONDS_PER_DAY
    return f"{days:.1f} d"


# ─────────────────────────────────────────────────────────────
# §5b  Vacuum-cascade hypothesis (operator-surfaced 2026-05-21)
# ─────────────────────────────────────────────────────────────

# Operator's structural insight (verbatim 2026-05-21):
#   "if pairs can be created in the vacuum by the vacuum as quantum
#   mechanics predicts once you start the cascade it will go until
#   there is no more cascade... chance is it will hit high delta v
#   and explode fuel can be on the chemical rocket to propel the
#   projectile the projectile does not need to carry the fuel just
#   use it"
#
# This hypothesis is DIFFERENT from the self-consumption model
# above. Self-consumption: probe converts ITS OWN mass into exhaust.
# Vacuum-cascade: probe triggers VACUUM pair production; cascade
# self-sustains; probe rides the resulting thrust without losing
# mass.
#
# STATUS: HIGH-EXPLORATORY. The cascade-sustainment mechanism is
# NOT derived in gap149-150 (which establishes the topological-
# threshold pair production from the tanh wall, but not a chain-
# reaction sustainment).
#
# The closest mainstream analog: Schwinger pair production from
# vacuum, which requires E > 1.32×10^18 V/m (never observed in lab;
# only in extreme astrophysical / heavy-ion scenarios). BRT's
# topological threshold (gap149) MIGHT lower this dramatically, but
# the cascade-sustainment is a further conjecture beyond what the
# math currently supports.

VACUUM_CASCADE_ACCEL = 1.0 * G_0   # m/s², HYPOTHETICAL — if cascade
                                   # self-sustains at high amplitude
VACUUM_CASCADE_BURN_TIME_S = 10 * SECONDS_PER_YEAR  # HYPOTHETICAL
                                   # cascade region transit time

def evaluate_vacuum_cascade(name: str, distance: float,
                              v_initial: float = V0_CHEMICAL_LAUNCH,
                              accel: float = VACUUM_CASCADE_ACCEL,
                              t_burn_max: float = VACUUM_CASCADE_BURN_TIME_S
                              ) -> dict:
    """Vacuum-cascade scenario: chemical rocket ignites cascade at
    v_initial; cascade self-sustains; probe accelerates at constant
    `accel` for `t_burn_max` (or until reaching target distance),
    then either continues (if cascade still active) or coasts.

    KEY DIFFERENCE from self-consumption: probe mass STAYS AT 1 kg.
    The thrust comes from vacuum pair production, not probe mass.

    Returns the velocity reached + total mission time.
    """
    # Phase 1: constant-acceleration ride on cascade
    # Relativistic: v(t) = a×t / sqrt(1 + (a×t/c)²)
    a = accel
    times = [0.0]
    vs = [v_initial]
    ds = [0.0]
    t = 0.0
    v = v_initial
    d = 0.0
    dt = SECONDS_PER_DAY

    while t < t_burn_max and d < distance and v < 0.99 * C_LIGHT:
        gamma = 1.0 / math.sqrt(1.0 - (v / C_LIGHT) ** 2)
        a_eff = a / gamma ** 3
        v += a_eff * dt
        d += v * dt
        t += dt
        times.append(t)
        vs.append(v)
        ds.append(d)
        if v >= 0.99 * C_LIGHT:
            break

    v_after_burn = v
    t_burn_actual = t

    # Phase 2: coast (if cascade exhausted before reaching target)
    if d < distance and v > 0:
        coast_remaining = (distance - d) / v
        t += coast_remaining
        d = distance

    return {
        "name": name, "distance_m": distance,
        "v_after_burn": v_after_burn, "v_final": v,
        "t_burn_s": t_burn_actual, "t_total_s": t,
        "accel": accel,
        "ke_delivered_J": (
            (1.0 / math.sqrt(1 - (v_after_burn / C_LIGHT) ** 2) - 1)
            * M_PROBE_INITIAL * C_LIGHT ** 2),
    }


# ─────────────────────────────────────────────────────────────
# §5c  Hybrid mass accounting (chemical Phase 1 + self-consumption)
# ─────────────────────────────────────────────────────────────

# Operator-surfaced 2026-05-21: "albeit it won't be 1kg anymore until
# fuel spent - tank weight" — the launch mass is bigger; chemical fuel
# + tank are jettisoned at Phase 1 burnout; Phase 2 starts at 1 kg.

# Chemical Phase 1 parameters (small-rocket TLI-class booster)
CHEMICAL_ISP_S = 450.0             # s, LH2/LOX upper-stage Isp (RL-10)
CHEMICAL_TANK_FRACTION = 0.10      # tank+structure = 10% of propellant


def chemical_phase_mass(payload_kg: float, dv_required: float) -> dict:
    """How much chemical propellant + tank mass to give `payload_kg`
    a delta-v of `dv_required` using LH2/LOX upper-stage?

    Tsiolkovsky: m_total / m_payload = exp(Δv / (Isp × g))
    """
    mass_ratio = math.exp(dv_required / (CHEMICAL_ISP_S * G_0))
    m_total_at_separation = payload_kg
    m_propellant = payload_kg * (mass_ratio - 1)
    m_tank = m_propellant * CHEMICAL_TANK_FRACTION
    m_launch = payload_kg + m_propellant + m_tank
    return {
        "payload_kg": payload_kg,
        "propellant_kg": m_propellant,
        "tank_kg": m_tank,
        "launch_mass_kg": m_launch,
        "mass_at_phase2_start_kg": m_total_at_separation,  # = payload
        "mass_ratio": mass_ratio,
        "dv_required": dv_required,
    }


def plot_propulsion_comparison(out_path) -> None:
    """Comparison chart: this hybrid (self-consuming sech²) vs the
    propulsion modes from demos/deep_space_propulsion_brt.py.

    Shows time-to-target for each propulsion mode at four mission
    distances (heliopause, Oort, Proxima Cen, Alpha Cen).
    """
    targets_compare = [
        ("Heliopause",   100 * AU_M, 0.001 * C_LIGHT),
        ("Oort cloud",   5000 * AU_M, 0.005 * C_LIGHT),
        ("Proxima Cen",  4.24 * LIGHT_YEAR_M, 0.1 * C_LIGHT),
    ]

    # Time-to-target for each propulsion mode
    # Voyager actual: 17 km/s, 2 yr accel + coast
    def voyager_time(d_m):
        v_voy = 17_000.0
        coast_t = max(0, (d_m - v_voy * 2 * SECONDS_PER_YEAR) / v_voy)
        return (2 * SECONDS_PER_YEAR + coast_t) / SECONDS_PER_YEAR

    # Hall+sech² (gap129): ~19 km/s peak, similar shape but faster
    def hall_sech2_time(d_m):
        v_peak = 19_000.0
        burn_t = 2.4 * SECONDS_PER_YEAR
        coast_t = max(0, (d_m - 0.5 * v_peak * burn_t) / v_peak)
        return (burn_t + coast_t) / SECONDS_PER_YEAR

    # Self-consuming sech² at 0.01g continuous to v_target
    def self_consume_time(d_m, v_target):
        burn_t = v_target / DEFAULT_ACCEL
        dist_in_burn = V0_CHEMICAL_LAUNCH * burn_t + 0.5 * DEFAULT_ACCEL * burn_t ** 2
        coast_t = max(0, (d_m - dist_in_burn) / v_target)
        return (burn_t + coast_t) / SECONDS_PER_YEAR

    # Vacuum cascade (HIGH-EXPLORATORY) at 1g sustained
    def cascade_time(d_m, v_target):
        v_max_relativistic = 0.99 * C_LIGHT
        # Asymptotic v(t) ≈ c × tanh(at/c)
        # Burn until v_target reached
        v_eff = min(v_target, v_max_relativistic)
        # Approximate: v(t) = a×t / sqrt(1+(at/c)²)
        # Solve for t: at/sqrt(1+(at/c)²) = v_eff
        # → at = v_eff / sqrt(1 - (v_eff/c)²)
        gamma = 1.0 / math.sqrt(1.0 - (v_eff / C_LIGHT) ** 2)
        burn_t = v_eff * gamma / VACUUM_CASCADE_ACCEL
        dist_in_burn = (C_LIGHT ** 2 / VACUUM_CASCADE_ACCEL) * (gamma - 1)
        coast_t = max(0, (d_m - dist_in_burn) / v_eff)
        return (burn_t + coast_t) / SECONDS_PER_YEAR

    fig, ax = plt.subplots(figsize=(13, 7))

    names = [t[0] for t in targets_compare]
    x_pos = list(range(len(names)))
    width = 0.18

    voyager_times = [voyager_time(t[1]) for t in targets_compare]
    hall_times = [hall_sech2_time(t[1]) for t in targets_compare]
    sc_times = [self_consume_time(t[1], t[2]) for t in targets_compare]
    cascade_times = [cascade_time(t[1], t[2]) for t in targets_compare]

    ax.bar([x - 1.5*width for x in x_pos], voyager_times, width,
           color="#cc3333", label="Voyager actual (mainstream)")
    ax.bar([x - 0.5*width for x in x_pos], hall_times, width,
           color="#3399cc", label="Hall + sech² (gap129)")
    ax.bar([x + 0.5*width for x in x_pos], sc_times, width,
           color="#33aa55", label="Self-consuming sech² (this demo)")
    ax.bar([x + 1.5*width for x in x_pos], cascade_times, width,
           color="#9933cc", label="Vacuum cascade (HIGH-EXPLORATORY)")

    # Annotate
    for x, t_voy, t_hall, t_sc, t_cas in zip(
            x_pos, voyager_times, hall_times, sc_times, cascade_times):
        for offset, t, color in [
            (-1.5*width, t_voy, "#cc3333"),
            (-0.5*width, t_hall, "#3399cc"),
            (0.5*width,  t_sc,  "#33aa55"),
            (1.5*width,  t_cas, "#9933cc"),
        ]:
            if t < 1000:
                ax.text(x + offset, t * 1.2, f"{t:.1f}",
                        ha="center", fontsize=7, color=color, rotation=45)

    ax.set_xticks(x_pos)
    ax.set_xticklabels(names, fontsize=11)
    ax.set_ylabel("Total mission time (years, log scale)")
    ax.set_yscale("log")
    ax.legend(loc="upper left", fontsize=10)
    ax.grid(alpha=0.3, axis="y", which="both")
    ax.set_title(
        "Hybrid sech² mission times vs mainstream + BRT alternatives\n"
        "Chemical Phase 1 (16 km/s) → Self-consumption Phase 2 (0.01g via "
        "pair production)\n"
        "Even WITHOUT vacuum cascade, this beats Voyager + Hall by orders "
        "of magnitude",
        fontsize=11)

    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    print("=" * 72)
    print("Self-consuming 1-kg sech² probe — BRT physics demo")
    print("=" * 72)
    print("Mission concept (operator 2026-05-21):")
    print("  Phase 1: chemical launch from Earth → 16 km/s escape v")
    print("  Phase 2: sech² fires; payload IS the propellant via pair")
    print("           production at σ*-saturation (gap149-150).")
    print("           Probe destroys itself as it accelerates.")
    print()
    print(f"Probe initial mass: {M_PROBE_INITIAL:.1f} kg")
    print(f"Phase 1 launch v:   {V0_CHEMICAL_LAUNCH/1000:.0f} km/s "
          f"(Saturn-V-class TLI)")
    print(f"v_exhaust:          c = {C_LIGHT:.0f} m/s (annihilation, CPT-")
    print("                    separated pair production, gap49)")
    print(f"Continuous accel:   {DEFAULT_ACCEL/G_0:.4f}g "
          f"({DEFAULT_ACCEL:.4f} m/s², gap175)")
    print(f"Field power demand: {P_FIELD_PER_KG:.0f} W/kg of probe")
    print()

    # Mass-ratio table for the operator's question
    print("-" * 72)
    print("MASS-RATIO TABLE (relativistic, v_exhaust = c)")
    print("-" * 72)
    print(f"{'Target v/c':<14} {'Mass ratio':<14} "
          f"{'Final mass (g)':<18} {'% of original':<15}")
    print("-" * 72)
    for v_frac in [0.001, 0.01, 0.05, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99]:
        v_target = v_frac * C_LIGHT
        mr = mass_ratio_relativistic(v_target)
        m_final_kg = remaining_mass(v_target)
        pct = 100 * m_final_kg / M_PROBE_INITIAL
        print(f"{v_frac:<14.3f} {mr:<14.4f} "
              f"{m_final_kg*1000:<18.1f} {pct:<15.2f}%")
    print()

    # Per-target mission evaluation
    print("-" * 72)
    print("MISSION TARGETS")
    print("-" * 72)
    target_results = []
    for name, dist, v_target in MISSION_TARGETS:
        result = evaluate_target(name, dist, v_target)
        target_results.append(result)
        print(f"\n{name}: {dist/AU_M:.2f} AU "
              f"({dist/LIGHT_YEAR_M:.4f} ly)")
        print(f"  Target velocity:    {v_target/C_LIGHT:.4f}c "
              f"({v_target/1000:.0f} km/s)")
        print(f"  Mass ratio needed:  {result['mass_ratio']:.4f}")
        print(f"  Final mass:         {result['m_final_kg']*1000:.1f} g "
              f"({100*result['m_final_kg']/M_PROBE_INITIAL:.1f}% of initial)")
        print(f"  Burn duration:      {fmt_time(result['burn_time_s'])}")
        print(f"  Coast duration:     {fmt_time(result['coast_time_s'])}")
        print(f"  Total mission:      {fmt_time(result['total_time_s'])}")
        print(f"  Field power needed: {result['field_power_W']:.1f} W")
        print(f"  Field energy total: {result['field_energy_J']/3.6e6:.1f} kWh")
        print(f"  RTG mass required:  {result['rtg_mass_kg']:.2f} kg "
              f"(at 10 W/kg)")
        print(f"  Fission alt mass:   {result['kilopower_mass_kg']:.2f} kg "
              f"(at 100 W/kg)")
        print(f"  KE delivered:       {result['ke_delivered_J']:.2e} J "
              f"= {result['ke_delivered_J']/4.184e15:.2f} kt TNT")

    print()

    # Simulate one example trajectory (target 0.1c, Proxima-class)
    print("Running detailed trajectory for 0.1c target (Proxima-class)...")
    traj_target = 0.1 * C_LIGHT
    traj = simulate_probe(DEFAULT_ACCEL, M_PROBE_INITIAL,
                           V0_CHEMICAL_LAUNCH, traj_target)
    print(f"  Burn time: {traj['burn_time']/SECONDS_PER_YEAR:.2f} yr")
    print(f"  Final velocity: {traj['final_v']/C_LIGHT:.4f}c")
    print(f"  Final mass: {traj['final_m']*1000:.1f} g")
    print(f"  Distance covered: {traj['final_d']/AU_M:.0f} AU")

    # Generate plots
    print()
    print("Generating plots...")
    if HAS_MPL:
        frames_path = out_dir / "self_consuming_probe_frames.png"
        plot_self_consumption(traj, frames_path)
        print(f"  ✓ Frames: {frames_path.name}")

        physics_path = out_dir / "self_consuming_probe_physics.png"
        plot_target_evaluation(target_results, physics_path)
        print(f"  ✓ Physics: {physics_path.name}")

        compare_path = out_dir / "self_consuming_probe_comparison.png"
        plot_propulsion_comparison(compare_path)
        print(f"  ✓ Comparison: {compare_path.name}")

    # ──────────────────────────────────────────────────────────
    # Vacuum-cascade hypothesis (operator-surfaced after main demo)
    # ──────────────────────────────────────────────────────────
    print()
    print("=" * 72)
    print("VACUUM-CASCADE HYPOTHESIS (HIGH-EXPLORATORY)")
    print("=" * 72)
    print()
    print("Operator (2026-05-21): 'if pairs can be created in the vacuum")
    print("by the vacuum as quantum mechanics predicts once you start")
    print("the cascade it will go until there is no more cascade... fuel")
    print("can be on the chemical rocket to propel the projectile the")
    print("projectile does not need to carry the fuel just use it.'")
    print()
    print("Different from self-consumption above:")
    print("  Self-consumption: probe loses mass (m_final < 1 kg)")
    print("  Vacuum cascade:   probe stays at 1 kg; thrust from vacuum")
    print("                    pair production triggered by sech² field")
    print()
    print("HYPOTHETICAL cascade parameters:")
    print(f"  Cascade-sustained acceleration: {VACUUM_CASCADE_ACCEL/G_0:.1f}g "
          f"({VACUUM_CASCADE_ACCEL:.2f} m/s²)")
    print(f"  Cascade burn duration:          "
          f"{VACUUM_CASCADE_BURN_TIME_S/SECONDS_PER_YEAR:.0f} yr "
          "(until cascade region exits)")
    print()
    print("If cascade self-sustains as hypothesized:")
    print("-" * 72)
    print(f"{'Target':<22} {'v after burn':<16} {'Total time':<14} "
          f"{'KE delivered':<14}")
    print("-" * 72)
    for name, dist, _ in MISSION_TARGETS:
        cascade = evaluate_vacuum_cascade(name, dist)
        v_c = cascade["v_after_burn"] / C_LIGHT
        t_yr = cascade["t_total_s"] / SECONDS_PER_YEAR
        ke_kt = cascade["ke_delivered_J"] / 4.184e15
        print(f"{name:<22} {v_c:<16.4f}c {t_yr:<14.2f} {ke_kt:<14.1f} kt TNT")

    print()
    print("If true (HIGH-EXPLORATORY), this scenario would:")
    print("  • Need NO onboard propellant (vacuum is the fuel)")
    print("  • Need NO onboard power for sustained burn (cascade)")
    print("  • Preserve the full 1 kg payload at impact")
    print("  • Probably 'explode' at high Δv when cascade exits its")
    print("    sustainment region (field collapse + matter-antimatter")
    print("    annihilation in transit)")
    print()
    print("Critical caveats (DISCIPLINE):")
    print("  • Cascade sustainment is NOT in gap149-150 (which gives only")
    print("    the topological threshold for INDIVIDUAL pair production")
    print("    on the tanh wall, not a chain-reaction sustainment).")
    print("  • Mainstream Schwinger pair production needs E > 10^18 V/m;")
    print("    BRT topology might lower this, but the cascade is a")
    print("    further conjecture beyond current framework derivations.")
    print("  • If correct, this would be one of the most consequential")
    print("    propulsion mechanisms ever — exactly the kind of claim")
    print("    that requires extraordinary evidence. We have math for")
    print("    individual pair production (gap149-150); we do NOT have")
    print("    derived math for cascade sustainment.")
    print()
    print("This section is filed as EXPLORATORY-speculation, anchored on")
    print("the math layer (gap149-150 individual pair production) but")
    print("extending into mechanism-speculation territory. The numbers")
    print("above are what the cascade WOULD deliver if the sustainment")
    print("claim is correct. They are NOT predictions; they are 'what-if'")
    print("scenario outputs.")
    print()
    print("=" * 72)
    print("FUEL QUESTION — ANSWERED (BOTH MODELS)")
    print("=" * 72)
    print()
    print("The operator asked: 'how much fuel needed to keep the pair")
    print("production in process for 1kg and launch it'")
    print()
    print("There are TWO distinct fuel budgets:")
    print()
    print("  (1) Mass-energy budget (the SELF-CONSUMPTION)")
    print("      No separate propellant — the probe's own mass IS")
    print("      the propellant. mc² gets converted to directed exhaust")
    print("      kinetic energy via CPT-separated pair production.")
    print("      For 0.1c: lose ~10% of initial mass (≈100 g of 1 kg)")
    print("      For 0.5c: lose ~42% (≈420 g of 1 kg)")
    print("      For 0.9c: lose ~77% (≈770 g of 1 kg)")
    print()
    print("  (2) Field-maintenance budget (THE 'FUEL' YOU ASKED ABOUT)")
    print("      Electrical power to maintain the sech² magnetic field.")
    print("      Scaled from gap128 CubeSat budget: ~50 W per kg of probe.")
    print("      NO SOLAR (1/r² falloff useless past ~5 AU).")
    print("      For a 1 kg probe accelerating for years:")
    print("        Average power: 25-50 W (mass decreases over burn)")
    print("        RTG (10 W/kg): ~3-5 kg power source — FLIGHT-PROVEN")
    print("           Voyager 1+2 (1977-now), Curiosity, Perseverance,")
    print("           New Horizons. Multi-decade flight heritage.")
    print("        Kilopower fission (200 W/kg): ~0.15-0.25 kg")
    print("           NASA KRUSTY 2018 demonstrated 1 kW at NTS; TRL 5-6")
    print("      This power-source mass is EXCLUDED from the 1 kg payload.")
    print("      Total launch mass at chemical-stage-separation: 1.15-5 kg.")
    print("      (Phase 1 chemical booster + tank jettisoned at separation;")
    print("       Phase 2 self-consumption begins with payload + nuclear PSU.)")
    print()
    print("THE SCALE-UP VARIABLES (per operator):")
    print(f"  • Initial probe mass:     {M_PROBE_INITIAL:.1f} kg (payload)")
    print(f"  • Phase 1 launch v₀:      {V0_CHEMICAL_LAUNCH/1000:.0f} km/s "
          "(chemical, Saturn-V TLI)")
    print(f"  • Phase 2 acceleration:   {DEFAULT_ACCEL/G_0:.4f}g continuous "
          "(gap175 anchored)")
    print("  • Phase 2 exhaust v:      c (annihilation pair production)")
    print("  • Phase 2 mass-loss law:  m(v) = m₀ / sqrt((1+v/c)/(1-v/c))")
    print(f"  • Field power:            {P_FIELD_PER_KG:.0f} W/kg of probe")
    print("  • Onboard power source:   RTG (10 W/kg) or fission "
          "(100 W/kg)")
    print()
    print("Anchors:")
    print("  gap37   — tanh uniqueness")
    print("  gap49   — CPT isometry (matter ↔ antimatter)")
    print("  gap125-126 — sech² magnetic confinement geometry")
    print("  gap127  — subwarp propulsion mass-ratio table")
    print("  gap128  — engine test satellite ($50K A/B test)")
    print("  gap149-150 — Jackiw-Rebbi pair production at σ*-saturation")
    print("  gap175  — continuous 0.01g thrust")
    print("  gap176  — geometric engine blueprint")
    print("  verify_brt_2.2.py SHA 0b292a9653d4...")
    print()
    print("STATUS DISCIPLINE:")
    print("  Math (relativistic rocket equation, sech² geometry):  DERIVED")
    print("  Mechanism (pair production at σ*-saturation):         DERIVED-math")
    print("  Engineering (working pair-production thruster):       EXPLORATORY")
    print("  Mission profile feasibility:                          EXPLORATORY-engineering")
    print()
    print("This is a thought experiment with numbers attached. The math")
    print("is anchored; no working pair-production thruster exists. If the")
    print("framework's pair-production geometry is correct, this is the")
    print("most fuel-efficient possible probe (rest mass → directed exhaust,")
    print("v_ex = c with no separate propellant required).")


if __name__ == "__main__":
    main()


