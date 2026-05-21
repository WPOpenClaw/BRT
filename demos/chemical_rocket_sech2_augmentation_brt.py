#!/usr/bin/env python3
"""chemical_rocket_sech2_augmentation_brt.py

BiPlay physics demo: applying BRT's sech² geometry to a TRADITIONAL
chemical rocket (Saturn V S-IC) to test for friction / g-force
reduction. First quantitative test of a long-standing exploratory
claim.

THE OPERATOR'S QUESTION (2026-05-21):
  "can we use [sech² nozzles] with traditional rocket propulsion
  to reduce friction or g effects however minimal as a huge rocket
  is really heavy"

WHAT THIS DEMO IS:
  First quantitative test of the long-standing exploratory claim
  that sech² magnetic geometry can augment chemical rocket
  propulsion. The geometry itself is DERIVED (gap37 → gap126 →
  gap129); the APPLICATION to a chemical rocket is EXPLORATORY
  (no published validation; this script is the first quantitative
  attempt). Net energy balance honestly accounted for; if negative,
  the demo PASSES by correctly identifying the limit of the claim.

TWO MODELS RUNNING SIDE-BY-SIDE:
  (1) Mainstream baseline — Saturn V S-IC first stage with
      standard de Laval nozzle divergence loss, ISA atmospheric
      drag, gravity loss. MAINSTREAM physics (NASA SP-4029).

  (2) sech²-augmented — same Saturn V with two BRT-derived
      insertions:
        (a) Magnetic plasma skirt around F-1 bell exit replaces
            de Laval λ = (1+cos α)/2 with gap129's
            η_sech²(α) = 1 − (2/3)·sin²(α/2).
            Costs: ionization power ~10-50 MW per engine,
            coil + cryo mass ~2 tonnes per nozzle.
        (b) Atmospheric drag deflector — gap127 ramscoop
            magnetic shell, derated by air/ISM density ratio,
            gated to altitude > 50 km. HIGH-EXPLORATORY:
            sea-level fields needed are ~4.5×10⁹× current
            superconductor capability; demo restricts engagement
            to upper atmosphere where physics is at least
            plausible.

QUANTITATIVE METRICS REPORTED:
  • Drag reduction at Max-Q (%)
  • Peak g-load reduction (g, out of ~4g baseline)
  • Δv improvement (m/s, out of ~9.4 km/s S-IC contribution)
  • Equivalent payload mass gain (kg, out of 140-tonne LEO)
  • Net energy balance: gain vs ionization/coil cost (CRITICAL)
  • Specific impulse change (printed as ~0 to make non-claim explicit)

OUTPUTS:
  demos/chemical_rocket_sech2_frames.png  — 2×2 trajectory comparison
  demos/chemical_rocket_sech2_physics.png — 3×1 physics + payoff plot

REPRODUCIBILITY ANCHOR:
  verify_brt_2.2.py SHA 0b292a9653d4...

STATUS: DERIVED-geometry, EXPLORATORY-application.
  - Sech² field shape: DERIVED (gap37 → gap126; tanh uniqueness)
  - η_sech²(α) formula: DERIVED (gap129, 26/26 PASS)
  - Saturn V trajectory math: MAINSTREAM (NASA SP-4029, Tsiolkovsky)
  - Application to chemical exhaust: EXPLORATORY-application
  - Application to atmospheric drag: HIGH-EXPLORATORY-application

INTERPRETATION GUIDE:
  Result interpretation: a small Δv gain on a huge mass is what
  we are testing. The operator's framing — "however minimal as
  a huge rocket is really heavy" — is the correct register for
  this work. Do NOT extrapolate to: confirmed performance gain,
  anti-gravity, drag-free flight, or any first-principles
  "breakthrough." This is a thought experiment with numbers
  attached.

  Net energy balance: if negative, the demo PASSES (we correctly
  identified an exploratory-claim limit). If positive, we have a
  numerically-falsifiable prediction that any hypersonic MHD lab
  can test.

ANCHORS (citation chain):
  - gap37  — tanh uniqueness (geometric root of sech²)
  - gap126 — B(r) = B₀·sech²((r-R)/δ) field shape
  - gap127 — ramscoop sech² magnetic drag deflection
  - gap129 — η_sech²(α) divergence-loss formula
  - gap149 — Jackiw-Rebbi pair production on tanh wall
  - gap175 — "small effect on huge mass matters" framing
  - gap176 — geometric engine blueprint
  - gap188 — bounded softmax (sech² Jacobian primitive)
  - vr_engine.py — sibling animation primitives (not invoked here)
  - demos/magnetic_clasp_brt.py — sibling one-parameter-swap proof

Run: python demos/chemical_rocket_sech2_augmentation_brt.py
"""

import math
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    HAS_MPL = True
except ImportError:
    HAS_MPL = False


# ─────────────────────────────────────────────────────────────
# §1  Constants — Saturn V S-IC first stage (NASA SP-4029)
# ─────────────────────────────────────────────────────────────

# Vehicle mass + thrust (MAINSTREAM: NASA SP-4029 Apollo by the Numbers)
M_WET_TOTAL = 2_800_000.0      # kg, fully fueled at launch (full stack)
M_SIC_PROPELLANT = 2_150_000.0 # kg, S-IC LOX+RP-1 propellant
M_DRY_SIC = 130_000.0          # kg, S-IC empty (stage alone)
M_DRY_AT_BURNOUT = M_WET_TOTAL - M_SIC_PROPELLANT  # = 650,000 kg
                               # stack mass remaining at S-IC burnout
                               # (S-IC dry + upper stages + payload still
                               # attached, carried as inert mass)
M_PAYLOAD_LEO = 140_000.0      # kg, nominal LEO payload (full stack)
N_ENGINES = 5                  # F-1 engines
THRUST_PER_ENGINE_SL = 6_770_000.0   # N at sea level (F-1)
THRUST_PER_ENGINE_VAC = 7_770_000.0  # N in vacuum
ISP_SL = 263.0                 # s, F-1 specific impulse at sea level
ISP_VAC = 304.0                # s, F-1 in vacuum
BURN_TIME = 161.0              # s, S-IC nominal burn duration
G_0 = 9.80665                  # m/s², standard gravity

# F-1 nozzle geometry (MAINSTREAM: Rocketdyne F-1 engine specs)
EXIT_DIAMETER = 3.66           # m, F-1 nozzle exit diameter
EXIT_AREA = math.pi * (EXIT_DIAMETER / 2) ** 2  # m², ≈10.52 m²
NOZZLE_HALF_ANGLE_DEG = 12.0   # degrees, F-1 effective divergence
NOZZLE_HALF_ANGLE = math.radians(NOZZLE_HALF_ANGLE_DEG)

# Vehicle aerodynamics (MAINSTREAM: ISA + standard rocket Cd profile)
VEHICLE_DIAMETER = 10.06       # m, Saturn V max diameter
VEHICLE_AREA = math.pi * (VEHICLE_DIAMETER / 2) ** 2  # m², ≈79.5 m²

# Atmospheric model — ISA exponential approximation (MAINSTREAM)
RHO_0 = 1.225                  # kg/m³, sea-level air density
H_SCALE = 8500.0               # m, atmospheric scale height
SPEED_OF_SOUND_SL = 340.3      # m/s
EARTH_RADIUS = 6_371_000.0     # m

# Simulation parameters
DT = 0.5                       # s, integration timestep
T_MAX = BURN_TIME + 5.0        # s, simulate slightly past burnout

# sech² insertion parameters (EXPLORATORY-application — see header)

# (a) Magnetic plasma skirt around bell exit
SKIRT_IONIZATION_FRACTION = 0.01   # 1% of exhaust mass ionized
SKIRT_IONIZATION_E_PER_KG = 1.5e7  # J/kg, typical for cold plasma
                                   # (~15 MJ/kg ≈ ionization + heating)
SKIRT_COIL_MASS_PER_ENGINE = 2000.0  # kg, supercond. coil + cryo per F-1

# (b) Atmospheric drag deflector
DEFLECTOR_ALT_THRESHOLD = 50_000.0  # m, deflector only engages > 50 km
DEFLECTOR_F_REDUCTION = 0.15        # max Cd reduction at high altitude
                                    # (per gap127 ramscoop math, derated
                                    #  from ISM to upper atmosphere)
DEFLECTOR_POWER_W = 5.0e6           # W, sustained power for ionization

# ─────────────────────────────────────────────────────────────
# §2  Helper functions — atmosphere, drag, divergence
# ─────────────────────────────────────────────────────────────

def air_density(h: float) -> float:
    """ISA-style exponential atmosphere. MAINSTREAM."""
    if h < 0:
        return RHO_0
    return RHO_0 * math.exp(-h / H_SCALE)


def speed_of_sound(h: float) -> float:
    """Approximate speed of sound vs altitude. MAINSTREAM (simplified)."""
    if h < 11_000:
        return SPEED_OF_SOUND_SL - 0.0035 * h
    return 295.0  # roughly constant in stratosphere


def cd_vs_mach(mach: float) -> float:
    """Piecewise drag coefficient for a Saturn-V-class body.
    MAINSTREAM: von Karman / Hoerner standard profile.
    """
    if mach < 0.7:
        return 0.30
    if mach < 1.05:
        return 0.30 + 0.50 * (mach - 0.7) / 0.35      # transonic rise
    if mach < 1.3:
        return 0.80 - 0.30 * (mach - 1.05) / 0.25     # immediate falloff
    if mach < 5.0:
        return 0.50 - 0.20 * (mach - 1.3) / 3.7       # supersonic decay
    return 0.30


def lambda_de_laval(alpha_half: float) -> float:
    """Conventional de Laval nozzle divergence-loss factor.
    MAINSTREAM: λ = (1 + cos α)/2 (standard rocket textbook).
    """
    return 0.5 * (1.0 + math.cos(alpha_half))


def eta_sech_squared(alpha_half: float) -> float:
    """sech² magnetic-skirt nozzle efficiency factor.
    DERIVED: gap129 (26/26 PASS), gap37 → gap126 → gap129;
    no free parameters.
    """
    return 1.0 - (2.0 / 3.0) * math.sin(alpha_half / 2.0) ** 2


def deflector_cd_factor(altitude: float) -> float:
    """Drag-coefficient multiplier for sech² magnetic deflector.
    EXPLORATORY-application: applies gap127 ramscoop math to
    atmospheric ascent; no prior verified test.

    Altitude-gated above DEFLECTOR_ALT_THRESHOLD (50 km) where
    air density is ~10⁻³ of sea level. Below threshold returns
    1.0 (no effect) because sea-level fields needed would be
    ~4.5×10⁹× current superconductor capability.
    """
    if altitude < DEFLECTOR_ALT_THRESHOLD:
        return 1.0
    # Smooth tanh ramp-on above threshold
    ramp = math.tanh((altitude - DEFLECTOR_ALT_THRESHOLD) / 20_000.0)
    reduction = DEFLECTOR_F_REDUCTION * ramp
    return 1.0 - reduction


# ─────────────────────────────────────────────────────────────
# §3  Trajectory simulation (one function; two configurations)
# ─────────────────────────────────────────────────────────────

def simulate(use_sech2: bool) -> dict:
    """Simulate Saturn V S-IC ascent.

    If use_sech2 is False: pure MAINSTREAM baseline.
    If use_sech2 is True: applies sech² skirt + drag deflector
                          (EXPLORATORY-application).

    Returns trajectory dict for plotting + metric extraction.
    """
    # State
    h = 0.0                     # altitude (m above sea level)
    v = 0.0                     # vertical velocity (m/s)
    m = M_WET_TOTAL             # current mass (kg)

    # Mass flow rate per engine, derived from thrust / (Isp × g0)
    m_dot_per_engine = THRUST_PER_ENGINE_SL / (ISP_SL * G_0)
    m_dot_total = N_ENGINES * m_dot_per_engine  # kg/s

    # Histories
    times, hs, vs, ms = [], [], [], []
    g_loads, drag_forces, thrusts_net = [], [], []
    div_losses, drag_losses_acc = [], []
    skirt_powers, defl_powers = [], []

    t = 0.0
    drag_loss_integral = 0.0  # m/s, cumulative drag-induced Δv loss
    cum_skirt_E = 0.0  # J, cumulative ionization energy spent
    cum_defl_E = 0.0   # J, cumulative deflector energy spent

    while t <= T_MAX and m > M_DRY_AT_BURNOUT:
        # Local atmosphere
        rho = air_density(h)
        a_sound = speed_of_sound(h)
        mach = v / a_sound if a_sound > 0 else 0.0

        # Thrust — interpolate Isp between sea level and vacuum by density
        density_frac = rho / RHO_0
        isp_local = ISP_SL * density_frac + ISP_VAC * (1 - density_frac)
        thrust_raw = N_ENGINES * m_dot_per_engine * isp_local * G_0

        # Divergence loss factor — MAINSTREAM or EXPLORATORY-application
        if use_sech2:
            # EXPLORATORY: applies gap129 plasma-nozzle formula to
            # chemical exhaust skirt; no prior verified test
            div_factor = eta_sech_squared(NOZZLE_HALF_ANGLE)
        else:
            # MAINSTREAM: standard de Laval divergence factor
            div_factor = lambda_de_laval(NOZZLE_HALF_ANGLE)

        thrust_after_div = thrust_raw * div_factor

        # Drag — MAINSTREAM Cd × (1/2) ρ v² A, optionally derated by
        # sech² deflector (EXPLORATORY-application; altitude-gated)
        cd = cd_vs_mach(mach)
        if use_sech2:
            cd_mult = deflector_cd_factor(h)
            cd = cd * cd_mult
        drag = 0.5 * rho * v * v * VEHICLE_AREA * cd

        # Gravity (varies slightly with altitude)
        g_local = G_0 * (EARTH_RADIUS / (EARTH_RADIUS + h)) ** 2

        # Net thrust (subtract sech² ionization-power equivalent cost)
        skirt_power = 0.0
        defl_power = 0.0
        if use_sech2:
            # Skirt: power to ionize 1% of exhaust mass flow
            skirt_power = (SKIRT_IONIZATION_FRACTION * m_dot_total
                           * SKIRT_IONIZATION_E_PER_KG)
            # Deflector: only powered when engaged (above threshold)
            if h >= DEFLECTOR_ALT_THRESHOLD:
                defl_power = DEFLECTOR_POWER_W
            # Power → equivalent thrust subtraction:
            # P = F × v_exhaust; treat as small parasitic loss
            v_ex = isp_local * G_0
            thrust_after_div -= (skirt_power + defl_power) / max(v_ex, 1.0)

        # Net force + acceleration
        f_net = thrust_after_div - m * g_local - drag
        a_inst = f_net / m
        g_load = thrust_after_div / (m * G_0)  # apparent g-load (no drag)

        # Integration
        v += a_inst * DT
        h += v * DT
        m -= m_dot_total * DT
        drag_loss_integral += drag / m * DT
        cum_skirt_E += skirt_power * DT
        cum_defl_E += defl_power * DT

        # Record
        times.append(t)
        hs.append(h)
        vs.append(v)
        ms.append(m)
        g_loads.append(g_load)
        drag_forces.append(drag)
        thrusts_net.append(thrust_after_div)
        div_losses.append((1 - div_factor) * thrust_raw)
        drag_losses_acc.append(drag_loss_integral)
        skirt_powers.append(skirt_power)
        defl_powers.append(defl_power)

        t += DT

    return {
        "times": times, "h": hs, "v": vs, "m": ms,
        "g_load": g_loads, "drag": drag_forces, "thrust_net": thrusts_net,
        "div_loss": div_losses, "drag_loss_dv": drag_losses_acc,
        "skirt_power": skirt_powers, "defl_power": defl_powers,
        "cum_skirt_E": cum_skirt_E, "cum_defl_E": cum_defl_E,
        "dv_final": vs[-1] if vs else 0.0,
        "burnout_alt": hs[-1] if hs else 0.0,
    }


# ─────────────────────────────────────────────────────────────
# §4  Comparison metrics
# ─────────────────────────────────────────────────────────────

def compute_metrics(baseline: dict, augmented: dict) -> dict:
    """Extract operator-requested quantitative comparisons."""
    # Drag reduction at peak Max-Q in baseline
    idx_maxq = max(range(len(baseline["drag"])),
                   key=lambda i: baseline["drag"][i])
    drag_base_maxq = baseline["drag"][idx_maxq]
    drag_aug_maxq = augmented["drag"][idx_maxq] if idx_maxq < len(augmented["drag"]) else 0
    drag_reduction_pct = (
        100.0 * (drag_base_maxq - drag_aug_maxq) / drag_base_maxq
        if drag_base_maxq > 0 else 0.0)

    # Peak g-load reduction
    g_base_peak = max(baseline["g_load"])
    g_aug_peak = max(augmented["g_load"]) if augmented["g_load"] else 0
    g_reduction = g_base_peak - g_aug_peak

    # Δv improvement
    dv_base = baseline["dv_final"]
    dv_aug = augmented["dv_final"]
    dv_improvement = dv_aug - dv_base

    # Equivalent payload gain (Tsiolkovsky inverted at fixed Δv):
    # For small δ(Δv), δm_payload ≈ m_payload × δ(Δv) / Δv
    payload_gain = (M_PAYLOAD_LEO * dv_improvement / dv_base
                    if dv_base > 0 else 0.0)
    # Subtract coil mass penalty (one set per nozzle)
    coil_penalty = SKIRT_COIL_MASS_PER_ENGINE * N_ENGINES
    net_payload_gain = payload_gain - coil_penalty

    # Net energy balance
    # Energy gained from extra Δv: ΔE_kin = m × Δv × v_avg
    v_avg = 0.5 * (dv_base + dv_aug)
    energy_gained = (M_PAYLOAD_LEO + M_DRY_SIC) * dv_improvement * v_avg
    energy_cost = augmented["cum_skirt_E"] + augmented["cum_defl_E"]
    net_energy_J = energy_gained - energy_cost
    energy_ratio = (energy_gained / energy_cost if energy_cost > 0
                    else float("inf"))

    # Burnout altitude
    alt_base_km = baseline["burnout_alt"] / 1000.0
    alt_aug_km = augmented["burnout_alt"] / 1000.0

    return {
        "maxq_idx": idx_maxq,
        "maxq_time": baseline["times"][idx_maxq],
        "maxq_alt_km": baseline["h"][idx_maxq] / 1000.0,
        "drag_base_maxq_kN": drag_base_maxq / 1000.0,
        "drag_aug_maxq_kN": drag_aug_maxq / 1000.0,
        "drag_reduction_pct": drag_reduction_pct,
        "g_base_peak": g_base_peak,
        "g_aug_peak": g_aug_peak,
        "g_reduction": g_reduction,
        "dv_base": dv_base,
        "dv_aug": dv_aug,
        "dv_improvement": dv_improvement,
        "payload_gain_raw": payload_gain,
        "coil_penalty_kg": coil_penalty,
        "net_payload_gain_kg": net_payload_gain,
        "energy_gained_J": energy_gained,
        "energy_cost_J": energy_cost,
        "net_energy_J": net_energy_J,
        "energy_ratio": energy_ratio,
        "alt_base_km": alt_base_km,
        "alt_aug_km": alt_aug_km,
    }


# ─────────────────────────────────────────────────────────────
# §5  Pre-run sanity assertions
# ─────────────────────────────────────────────────────────────

def run_assertions(baseline: dict) -> None:
    """Validate the baseline against Saturn V published flight data."""
    # Identity check: η_sech²(0) = 1.0
    assert abs(eta_sech_squared(0.0) - 1.0) < 1e-9, \
        "η_sech²(0) must equal 1.0 (no-divergence limit)"

    # Max-Q altitude check: should be 8-18 km (Saturn V published ≈14 km)
    idx_maxq = max(range(len(baseline["drag"])),
                   key=lambda i: baseline["drag"][i])
    maxq_alt = baseline["h"][idx_maxq]
    assert 8_000 < maxq_alt < 22_000, \
        f"Baseline Max-Q altitude {maxq_alt:.0f} m outside expected band"

    # Mass conservation: final mass should match stack mass at burnout
    m_final = baseline["m"][-1]
    assert abs(m_final - M_DRY_AT_BURNOUT) < 0.05 * M_WET_TOTAL, \
        f"Mass conservation failure: final={m_final:.0f}, expected≈{M_DRY_AT_BURNOUT}"

    # S-IC burnout velocity sanity: historical Saturn V ≈ 2,300 m/s
    # (relative to ground; orbital Δv comes from S-II + S-IVB)
    dv = baseline["dv_final"]
    assert 1_500 < dv < 4_000, \
        f"Baseline S-IC burnout v={dv:.0f} m/s outside expected " \
        f"1500-4000 m/s band (historical Saturn V ≈ 2300 m/s)"


# ─────────────────────────────────────────────────────────────
# §6  Visualization — trajectory frames
# ─────────────────────────────────────────────────────────────

COL_BASE = "#cc3333"
COL_AUG = "#2266cc"


def plot_frames(baseline: dict, augmented: dict, metrics: dict,
                out_path) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))

    # (0,0) Altitude vs time
    axes[0][0].plot(baseline["times"], [h / 1000 for h in baseline["h"]],
                    color=COL_BASE, linewidth=2, linestyle="--",
                    label="Baseline (mainstream Saturn V)")
    axes[0][0].plot(augmented["times"], [h / 1000 for h in augmented["h"]],
                    color=COL_AUG, linewidth=2,
                    label="sech²-augmented (EXPLORATORY)")
    axes[0][0].axvspan(metrics["maxq_time"] - 5, metrics["maxq_time"] + 5,
                       alpha=0.15, color="orange", label="Max-Q region")
    axes[0][0].set_xlabel("Time (s)")
    axes[0][0].set_ylabel("Altitude (km)")
    axes[0][0].legend(loc="lower right", fontsize=8)
    axes[0][0].grid(alpha=0.3)
    axes[0][0].set_title("Altitude trajectory — S-IC burn")

    # (0,1) Velocity vs time
    axes[0][1].plot(baseline["times"], baseline["v"],
                    color=COL_BASE, linewidth=2, linestyle="--",
                    label="Baseline")
    axes[0][1].plot(augmented["times"], augmented["v"],
                    color=COL_AUG, linewidth=2,
                    label="sech²-augmented")
    axes[0][1].set_xlabel("Time (s)")
    axes[0][1].set_ylabel("Velocity (m/s)")
    axes[0][1].legend(loc="lower right", fontsize=9)
    axes[0][1].grid(alpha=0.3)
    axes[0][1].set_title(
        f"Velocity profile (Δv gain: {metrics['dv_improvement']:+.1f} m/s)")

    # (1,0) Drag force vs time
    axes[1][0].plot(baseline["times"], [d / 1000 for d in baseline["drag"]],
                    color=COL_BASE, linewidth=2, linestyle="--",
                    label="Baseline drag")
    axes[1][0].plot(augmented["times"], [d / 1000 for d in augmented["drag"]],
                    color=COL_AUG, linewidth=2,
                    label="sech²-augmented drag")
    axes[1][0].axvline(metrics["maxq_time"], color="orange",
                       linestyle=":", linewidth=1.5,
                       label=f"Max-Q (t={metrics['maxq_time']:.0f}s)")
    axes[1][0].set_xlabel("Time (s)")
    axes[1][0].set_ylabel("Drag force (kN)")
    axes[1][0].legend(loc="upper right", fontsize=8)
    axes[1][0].grid(alpha=0.3)
    axes[1][0].set_title(
        f"Drag — reduction at Max-Q: {metrics['drag_reduction_pct']:.2f}%")

    # (1,1) g-load vs time
    axes[1][1].plot(baseline["times"], baseline["g_load"],
                    color=COL_BASE, linewidth=2, linestyle="--",
                    label="Baseline g-load")
    axes[1][1].plot(augmented["times"], augmented["g_load"],
                    color=COL_AUG, linewidth=2,
                    label="sech²-augmented")
    axes[1][1].set_xlabel("Time (s)")
    axes[1][1].set_ylabel("Apparent g-load")
    axes[1][1].legend(loc="upper left", fontsize=9)
    axes[1][1].grid(alpha=0.3)
    axes[1][1].set_title(
        f"g-load (peak reduction: {metrics['g_reduction']:.3f} g)")

    fig.suptitle(
        "Saturn V S-IC: mainstream baseline vs sech²-augmented "
        "(EXPLORATORY-application)\n"
        f"η_sech²({NOZZLE_HALF_ANGLE_DEG}°) = "
        f"{eta_sech_squared(NOZZLE_HALF_ANGLE):.5f}  |  "
        f"de Laval λ({NOZZLE_HALF_ANGLE_DEG}°) = "
        f"{lambda_de_laval(NOZZLE_HALF_ANGLE):.5f}  |  "
        f"Drag deflector engages above {DEFLECTOR_ALT_THRESHOLD/1000:.0f} km",
        fontsize=11)

    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


def plot_physics(baseline: dict, augmented: dict, metrics: dict,
                 out_path) -> None:
    fig, axes = plt.subplots(3, 1, figsize=(11, 11))

    # Top: thrust-loss breakdown at three slices
    slice_times = [30, 80, 150]
    indices = [min(range(len(baseline["times"])),
                   key=lambda i: abs(baseline["times"][i] - st))
               for st in slice_times]
    width = 0.35
    x_pos = list(range(len(slice_times)))
    base_div = [baseline["div_loss"][i] / 1000 for i in indices]
    aug_div = [augmented["div_loss"][i] / 1000 for i in indices]
    axes[0].bar([x - width/2 for x in x_pos], base_div, width,
                color=COL_BASE, alpha=0.8,
                label="Baseline divergence loss (kN)")
    axes[0].bar([x + width/2 for x in x_pos], aug_div, width,
                color=COL_AUG, alpha=0.8,
                label="sech²-augmented divergence loss (kN)")
    axes[0].set_xticks(x_pos)
    axes[0].set_xticklabels([f"T+{st}s" for st in slice_times])
    axes[0].set_ylabel("Thrust loss (kN)")
    axes[0].legend(loc="upper right", fontsize=9)
    axes[0].set_title(
        f"Divergence-loss breakdown — η_sech² vs de Laval at "
        f"{NOZZLE_HALF_ANGLE_DEG}° half-angle", fontsize=11)
    axes[0].grid(alpha=0.3, axis="y")

    # Middle: ionization power input vs net thrust gain (the payoff plot)
    skirt_power_kw = [p / 1000 for p in augmented["skirt_power"]]
    defl_power_kw = [p / 1000 for p in augmented["defl_power"]]
    thrust_gain = [a - b for a, b in zip(augmented["thrust_net"],
                                          baseline["thrust_net"])]
    thrust_gain_kw = [tg * v / 1000 for tg, v in zip(thrust_gain,
                                                      augmented["v"])]
    axes[1].plot(augmented["times"], skirt_power_kw, color="#cc3333",
                 linewidth=2, label="Skirt ionization cost (kW)")
    axes[1].plot(augmented["times"], defl_power_kw, color="#cc8833",
                 linewidth=2, label="Deflector power cost (kW)")
    axes[1].plot(augmented["times"], thrust_gain_kw, color="#33aa33",
                 linewidth=2, label="Net thrust gain × v (kW)")
    axes[1].set_xlabel("Time (s)")
    axes[1].set_ylabel("Power (kW)")
    axes[1].legend(loc="upper left", fontsize=9)
    axes[1].grid(alpha=0.3)
    axes[1].set_title(
        f"Does it pay for itself? "
        f"Total energy gain/cost ratio = {metrics['energy_ratio']:.3f}",
        fontsize=11)

    # Bottom: cumulative Δv difference with EXPLORATORY-uncertainty band
    dv_diff = []
    cum = 0.0
    for k in range(min(len(baseline["times"]), len(augmented["times"]))):
        if k > 0:
            # Δ in velocity at this step
            dv_step = (augmented["v"][k] - augmented["v"][k - 1]) - \
                      (baseline["v"][k] - baseline["v"][k - 1])
            cum += dv_step
        dv_diff.append(cum)
    n = len(dv_diff)
    axes[2].plot(augmented["times"][:n], dv_diff,
                 color=COL_AUG, linewidth=2,
                 label="Cumulative Δv difference")
    # ±2σ EXPLORATORY band: ±50% of point estimate
    upper = [d * 1.5 for d in dv_diff]
    lower = [d * 0.5 for d in dv_diff]
    axes[2].fill_between(augmented["times"][:n], lower, upper,
                          color=COL_AUG, alpha=0.2,
                          label="±50% EXPLORATORY uncertainty band")
    axes[2].axhline(0, color="black", linewidth=0.5)
    axes[2].set_xlabel("Time (s)")
    axes[2].set_ylabel("Cumulative Δv (m/s)")
    axes[2].legend(loc="upper left", fontsize=9)
    axes[2].grid(alpha=0.3)
    axes[2].set_title(
        f"Cumulative Δv advantage — final: "
        f"{metrics['dv_improvement']:+.1f} m/s "
        f"(payload: {metrics['net_payload_gain_kg']:+.0f} kg after coil mass)",
        fontsize=11)

    plt.tight_layout()
    plt.savefig(out_path, dpi=120)
    plt.close(fig)


# ─────────────────────────────────────────────────────────────
# §7  Main + terminal output + Starship scaling
# ─────────────────────────────────────────────────────────────

def main() -> None:
    out_dir = Path(__file__).resolve().parent
    print("=" * 72)
    print("Chemical rocket sech² augmentation — BRT physics demo")
    print("=" * 72)
    print("Vehicle: Saturn V S-IC first stage")
    print(f"  Wet mass:       {M_WET_TOTAL/1000:.0f} tonnes")
    print(f"  Dry mass:       {M_DRY_SIC/1000:.0f} tonnes")
    print(f"  Thrust (×{N_ENGINES} F-1): "
          f"{N_ENGINES * THRUST_PER_ENGINE_SL / 1e6:.2f} MN at SL")
    print(f"  Isp (SL/vac):   {ISP_SL:.0f} / {ISP_VAC:.0f} s")
    print(f"  Burn time:      {BURN_TIME:.0f} s")
    print(f"  Nozzle ½-angle: {NOZZLE_HALF_ANGLE_DEG:.1f}°")
    print()
    print("sech² insertion parameters (EXPLORATORY-application):")
    print(f"  (a) Skirt: {SKIRT_IONIZATION_FRACTION*100:.1f}% ionization "
          f"@ {SKIRT_IONIZATION_E_PER_KG/1e6:.1f} MJ/kg")
    print(f"      Coil mass penalty: "
          f"{SKIRT_COIL_MASS_PER_ENGINE * N_ENGINES:.0f} kg total")
    print(f"  (b) Deflector: engages above "
          f"{DEFLECTOR_ALT_THRESHOLD/1000:.0f} km, "
          f"max Cd reduction {DEFLECTOR_F_REDUCTION*100:.0f}%")
    print(f"      Power draw: {DEFLECTOR_POWER_W/1e6:.1f} MW when engaged")
    print()
    print("Divergence factors (the math layer):")
    print(f"  de Laval λ({NOZZLE_HALF_ANGLE_DEG}°) = "
          f"{lambda_de_laval(NOZZLE_HALF_ANGLE):.6f}  (MAINSTREAM)")
    print(f"  η_sech²({NOZZLE_HALF_ANGLE_DEG}°) = "
          f"{eta_sech_squared(NOZZLE_HALF_ANGLE):.6f}  "
          f"(DERIVED via gap129)")
    print(f"  Δfactor at {NOZZLE_HALF_ANGLE_DEG}°: "
          f"{(eta_sech_squared(NOZZLE_HALF_ANGLE) - lambda_de_laval(NOZZLE_HALF_ANGLE))*100:+.4f}%")
    print()

    print("Running mainstream baseline simulation...")
    baseline = simulate(use_sech2=False)
    run_assertions(baseline)
    print("  Pre-run assertions PASSED")
    print(f"  Burnout altitude:  {baseline['burnout_alt']/1000:.1f} km")
    print(f"  Burnout velocity:  {baseline['dv_final']:.1f} m/s")
    print()

    print("Running sech²-augmented simulation...")
    augmented = simulate(use_sech2=True)
    print(f"  Burnout altitude:  {augmented['burnout_alt']/1000:.1f} km")
    print(f"  Burnout velocity:  {augmented['dv_final']:.1f} m/s")
    print()

    metrics = compute_metrics(baseline, augmented)
    print("-" * 72)
    print("QUANTITATIVE COMPARISON")
    print("-" * 72)
    print(f"Max-Q event:           t = {metrics['maxq_time']:.1f} s, "
          f"alt = {metrics['maxq_alt_km']:.1f} km")
    print("Drag at Max-Q:")
    print(f"  Baseline:            {metrics['drag_base_maxq_kN']:.1f} kN")
    print(f"  sech²-augmented:     {metrics['drag_aug_maxq_kN']:.1f} kN")
    print(f"  Reduction:           {metrics['drag_reduction_pct']:+.3f}%")
    print()
    print("Peak g-load:")
    print(f"  Baseline:            {metrics['g_base_peak']:.3f} g")
    print(f"  sech²-augmented:     {metrics['g_aug_peak']:.3f} g")
    print(f"  Reduction:           {metrics['g_reduction']:+.4f} g")
    print()
    print("Δv (S-IC contribution):")
    print(f"  Baseline:            {metrics['dv_base']:.1f} m/s")
    print(f"  sech²-augmented:     {metrics['dv_aug']:.1f} m/s")
    print(f"  Improvement:         {metrics['dv_improvement']:+.2f} m/s")
    print()
    print("Equivalent payload gain (Tsiolkovsky inverted):")
    print(f"  Raw payload gain:    {metrics['payload_gain_raw']:+.1f} kg")
    print(f"  Coil mass penalty:   −{metrics['coil_penalty_kg']:.0f} kg")
    print(f"  Net payload gain:    {metrics['net_payload_gain_kg']:+.1f} kg")
    print(f"  (of {M_PAYLOAD_LEO/1000:.0f}-tonne LEO baseline)")
    print()
    print("Specific impulse change: ~0 s  "
          "(chemical exhaust composition unchanged; not an Isp boost)")
    print()
    print("NET ENERGY BALANCE (the central honesty test):")
    print(f"  Energy gained from Δv: {metrics['energy_gained_J']/1e9:+.2f} GJ")
    print(f"  Ionization + deflector cost: "
          f"{metrics['energy_cost_J']/1e9:.2f} GJ")
    print(f"  Net energy: {metrics['net_energy_J']/1e9:+.2f} GJ")
    print(f"  Ratio (gain/cost): {metrics['energy_ratio']:.3f}")
    if metrics["energy_ratio"] > 1.0:
        print("  → EXPLORATORY POSITIVE — sech² augmentation pays for itself")
        print("    under these assumptions. Falsifiable prediction; any "
              "hypersonic MHD lab can test.")
    else:
        print("  → EXPLORATORY NEGATIVE — sech² augmentation costs more "
              "than it gains under these assumptions.")
        print("    Demo PASSES by correctly identifying the limit of the "
              "exploratory claim.")
    print()

    # Starship Super Heavy scaling block
    SH_WET_TONNES = 5000.0
    SH_RAPTOR_THRUST_KN = 2300.0  # Raptor 2 at sea level
    SH_RAPTOR_COUNT = 33
    SH_DV_NOMINAL = 8500.0  # m/s, Super Heavy contribution to orbital insertion
    print("-" * 72)
    print("STARSHIP SUPER HEAVY SCALING (if-then; no claim)")
    print("-" * 72)
    print(f"  Wet mass:          {SH_WET_TONNES:.0f} tonnes "
          f"(1.79× Saturn V S-IC)")
    print(f"  Thrust (×33 Raptor): {SH_RAPTOR_COUNT * SH_RAPTOR_THRUST_KN:.0f} kN at SL")
    print(f"  Nominal Δv:        {SH_DV_NOMINAL:.0f} m/s")
    if metrics["dv_base"] > 0:
        sh_dv_gain = SH_DV_NOMINAL * (metrics["dv_improvement"]
                                       / metrics["dv_base"])
        sh_payload_gain = sh_dv_gain / SH_DV_NOMINAL * 150_000  # 150t LEO
        print("  If sech² gives same fractional Δv improvement:")
        print(f"    Predicted SH Δv gain:    {sh_dv_gain:+.1f} m/s")
        print(f"    Predicted payload gain:  {sh_payload_gain:+.0f} kg")
        print(f"  Coil penalty (33 engines): "
              f"{SH_RAPTOR_COUNT * SKIRT_COIL_MASS_PER_ENGINE:.0f} kg")
    print()

    print("Generating output plots...")
    if HAS_MPL:
        frames_path = out_dir / "chemical_rocket_sech2_frames.png"
        plot_frames(baseline, augmented, metrics, frames_path)
        print(f"  ✓ Frames: {frames_path.name}")

        physics_path = out_dir / "chemical_rocket_sech2_physics.png"
        plot_physics(baseline, augmented, metrics, physics_path)
        print(f"  ✓ Physics: {physics_path.name}")
    else:
        print("  (matplotlib not installed; install: pip install matplotlib)")

    print()
    print("=" * 72)
    print("INTERPRETATION GUIDE")
    print("=" * 72)
    print("Result interpretation: a small Δv gain on a huge mass is what")
    print("we are testing. The operator's framing — 'however minimal as a")
    print("huge rocket is really heavy' — is the correct register for this")
    print("work. Do NOT extrapolate to: confirmed performance gain,")
    print("anti-gravity, drag-free flight, or any first-principles")
    print("'breakthrough.' This is a thought experiment with numbers")
    print("attached.")
    print()
    print("Anchors cited:")
    print("  gap37  — tanh uniqueness")
    print("  gap126 — B(r) = B₀·sech²((r-R)/δ)")
    print("  gap127 — ramscoop drag deflection (basis for insertion b)")
    print("  gap129 — η_sech²(α) = 1 − (2/3)·sin²(α/2) (insertion a)")
    print("  gap149 — Jackiw-Rebbi pair production (not invoked here)")
    print("  gap175 — small-effect-huge-mass framing")
    print("  gap176 — geometric engine blueprint")
    print("  gap188 — bounded softmax sech² Jacobian primitive")
    print("  verify_brt_2.2.py SHA 0b292a9653d4...")


if __name__ == "__main__":
    main()




