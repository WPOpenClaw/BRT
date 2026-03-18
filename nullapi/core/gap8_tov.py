#!/usr/bin/env python3
"""
gap8_tov.py — BRT-modified TOV solver for neutron star mass-radius relations

Solves the Tolman-Oppenheimer-Volkoff equations with BRT's (1-ΔS) metric
correction. For compact objects, ΔS depends on local density contrast δ:
    ΔS_core = tanh(σ_core)  where  σ_core = α_eff × δ^γ
with γ = 0.14 (bridging exponent) and α_eff calibrated so that
ΔS_core → 0 at low density (recovers standard TOV).

The BRT-modified TOV equations are:
    dP/dr = -[ε + P][m + 4πr³P] / [r(r - 2m)] × (1 - ΔS(ε))
    dm/dr = 4πr²ε

where ΔS(ε) = tanh(α_eff × (ε/ε₀)^γ) with ε₀ = nuclear saturation density.

EoS models: SLy (Douchin & Haensel 2001), APR (Akmal et al. 1998)
via polytropic approximations (Read et al. 2009).

NICER data: PSR J0030+0451, J0740+6620, J0437-4715
"""

import numpy as np
from scipy.integrate import solve_ivp

# ── Constants (from Truth Library / NIST CODATA 2018) ────────────────
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import FUND, ASTRO
    G = FUND["G_m3kgs2"]
    c = FUND["c_m_s"]
    Msun = ASTRO["M_sun_kg"]
except ImportError:
    G = 6.67430e-11
    c = 2.99792458e8
    Msun = 1.98892e30
km = 1e3              # m

# Conversion factors
MeV_fm3_to_Pa = 1.6022e32        # MeV/fm³ → Pa (energy density)
MeV_fm3_to_kg_m3 = 1.7827e15     # MeV/fm³ → kg/m³ (mass density = ε/c²)
# For geometrized units: length in m, mass in m (G/c² = 1)
length_to_m = G / c**2           # kg → m  (mass in geometric units)

# Nuclear saturation density
n0 = 0.16             # fm⁻³
eps0 = 150.0          # MeV/fm³ (≈ nuclear saturation energy density)

# ── BRT correction ───────────────────────────────────────────────────
# NOTE on parameter provenance: alpha_eff=0.03 and GAMMA_BRIDGE=0.14
# are borrowed from cosmological/galactic BRT fits (gap3, gap9), NOT
# fitted to neutron star observations. No comparison to actual NICER
# mass-radius data constrains these values in the compact object sector.
# Future work: constrain alpha_eff directly from NICER posteriors.
GAMMA_BRIDGE = 0.14   # bridging exponent from BRT cosmology (gap3/gap23)

def deltaS_core(eps, alpha_eff=0.03):
    """BRT drift parameter for compact object interior.

    ΔS = tanh(α_eff × (ε/ε₀)^γ)
    At nuclear saturation: ΔS ≈ tanh(0.03) ≈ 0.03
    At core (ε ~ 5ε₀): ΔS ≈ tanh(0.03 × 5^0.14) ≈ 0.037
    Bounded: |ΔS| < 1 always.
    """
    if eps <= 0:
        return 0.0
    delta = eps / eps0
    sigma = alpha_eff * delta**GAMMA_BRIDGE
    return np.tanh(sigma)


# ── Equations of State ───────────────────────────────────────────────
# Read et al. (2009, PRD 79, 124032) piecewise polytropic parameterization.
# P(ρ) = K_i × ρ^Γ_i in density segments, with ε(ρ) from first law.
#
# We use a simpler direct ε→P parameterization calibrated to match
# known NS properties: M_max and R(1.4) from published EoS tables.
#
# Key calibration points from nuclear physics:
#   At nuclear saturation (ε₀ ~ 150 MeV/fm³): P ~ 2-5 MeV/fm³
#   At 2ε₀ (300 MeV/fm³): P ~ 20-80 MeV/fm³
#   At 5ε₀ (750 MeV/fm³): P ~ 100-500 MeV/fm³
#   Causality: dP/dε < 1 (speed of sound < c)

def _polytropic_eos(eps_MeV, P_sat, Gamma_lo, Gamma_mid, Gamma_hi):
    """Generic piecewise-polytropic EoS.

    P(ε) with three segments meeting continuously:
    - Low density (ε < ε₀/5):  Γ = Gamma_lo
    - Mid density (ε₀/5 < ε < 5ε₀): Γ = Gamma_mid
    - High density (ε > 5ε₀): Γ = Gamma_hi
    Anchored at P(ε₀=150 MeV/fm³) = P_sat.
    """
    if eps_MeV <= 0:
        return 0.0
    x = eps_MeV / 150.0  # normalized to saturation
    if x < 0.2:
        # Match at x=0.2: P_02 = P_sat * 0.2^Gamma_mid
        P_02 = P_sat * 0.2**Gamma_mid
        return P_02 * (x / 0.2)**Gamma_lo
    elif x < 5.0:
        return P_sat * x**Gamma_mid
    else:
        P_5 = P_sat * 5.0**Gamma_mid
        return P_5 * (x / 5.0)**Gamma_hi

def eos_sly(eps_MeV):
    """SLy EoS (Douchin & Haensel 2001).

    Soft EoS. Published: M_max ~ 2.05 Msun, R(1.4) ~ 11.7 km.
    P(ε₀) = 3.5 MeV/fm³.
    """
    return _polytropic_eos(eps_MeV, P_sat=3.5,
                           Gamma_lo=1.5, Gamma_mid=2.4, Gamma_hi=1.8)

def eos_apr(eps_MeV):
    """APR EoS (Akmal, Pandharipande, Ravenhall 1998).

    Medium-stiff. Published: M_max ~ 2.20 Msun, R(1.4) ~ 11.5 km.
    P(ε₀) = 5.0 MeV/fm³.
    """
    return _polytropic_eos(eps_MeV, P_sat=5.0,
                           Gamma_lo=1.5, Gamma_mid=2.5, Gamma_hi=1.9)

def eos_dd2(eps_MeV):
    """DD2 EoS (Typel et al. 2010).

    Stiff EoS. Published: M_max ~ 2.42 Msun, R(1.4) ~ 13.2 km.
    P(ε₀) = 6.5 MeV/fm³.
    """
    return _polytropic_eos(eps_MeV, P_sat=6.5,
                           Gamma_lo=1.5, Gamma_mid=2.6, Gamma_hi=2.0)


# ── TOV solver ───────────────────────────────────────────────────────
def tov_rhs(r, y, eos, alpha_eff=0.0):
    """Right-hand side of the TOV equations.

    y = [P (MeV/fm³), m (Msun)]

    dP/dr = -[ε + P][m + 4πr³P] / [r(r - 2Gm/c²)] × (1 - ΔS)
    dm/dr = 4πr²ε

    All in SI-compatible units but with P,ε in MeV/fm³ and m in Msun.
    """
    P, m = y
    if P < 1e-10:
        return [0.0, 0.0]

    # Invert EoS: P → ε (simple bisection for monotonic EoS)
    eps = invert_eos(P, eos)
    if eps < 1e-10:
        return [0.0, 0.0]

    # Convert to SI
    P_Pa = P * MeV_fm3_to_Pa
    eps_kg_m3 = eps * MeV_fm3_to_kg_m3
    m_kg = m * Msun

    # TOV equation
    r_m = r  # already in meters
    if r_m < 1.0:
        return [0.0, 0.0]

    # Schwarzschild factor
    rs = 2 * G * m_kg / c**2
    if r_m <= rs:
        return [0.0, 0.0]

    # Standard TOV
    numerator = (eps_kg_m3 * c**2 + P_Pa) * (m_kg + 4*np.pi*r_m**3 * P_Pa / c**2)
    denominator = r_m * (r_m - rs) * c**2

    dPdr_Pa = -G * numerator / denominator

    # BRT correction: multiply by (1 - ΔS)
    ds = deltaS_core(eps, alpha_eff)
    dPdr_Pa *= (1.0 - ds)

    # Convert back
    dPdr = dPdr_Pa / MeV_fm3_to_Pa

    # Mass equation
    dmdr = 4 * np.pi * r_m**2 * eps_kg_m3 / Msun  # in Msun/m

    return [dPdr, dmdr]

def invert_eos(P, eos, eps_min=1e-3, eps_max=3000.0, tol=1e-6):
    """Invert P(ε) → ε(P) by bisection."""
    if P <= 0:
        return 0.0
    lo, hi = eps_min, eps_max
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        P_mid = eos(mid)
        if P_mid < P:
            lo = mid
        else:
            hi = mid
        if (hi - lo) / (hi + lo) < tol:
            break
    return 0.5 * (lo + hi)


def solve_tov(eps_c, eos, alpha_eff=0.0, r_max=30*km, n_points=5000):
    """Solve TOV from central density to surface.

    Args:
        eps_c: central energy density in MeV/fm³
        eos: equation of state function P(ε)
        alpha_eff: BRT coupling (0 = standard GR)
        r_max: maximum radius in meters
        n_points: number of radial points

    Returns:
        M (Msun), R (km)
    """
    P_c = eos(eps_c)
    if P_c <= 0:
        return 0.0, 0.0

    # Initial conditions at small radius (avoid r=0 singularity)
    r0 = 10.0  # 10 meters
    m0 = 4/3 * np.pi * r0**3 * eps_c * MeV_fm3_to_kg_m3 / Msun

    # Surface condition: P drops below threshold
    P_surface = 1e-8  # MeV/fm³

    def event_surface(r, y, eos_arg, alpha_arg):
        return y[0] - P_surface
    event_surface.terminal = True
    event_surface.direction = -1

    sol = solve_ivp(
        tov_rhs, [r0, r_max], [P_c, m0],
        args=(eos, alpha_eff),
        method='RK45',
        events=event_surface,
        max_step=50.0,  # 50 meter steps
        rtol=1e-8, atol=1e-10
    )

    if sol.t_events[0].size > 0:
        R = sol.t_events[0][0] / km  # km
        M = sol.y_events[0][0][1]     # Msun
    else:
        # Didn't reach surface — use last point
        R = sol.t[-1] / km
        M = sol.y[1, -1]

    return M, R


def compute_mr_curve(eos, alpha_eff=0.0, eos_name="EoS",
                     eps_min=100, eps_max=2500, n_eps=50):
    """Compute M-R curve for a range of central densities."""
    eps_range = np.linspace(eps_min, eps_max, n_eps)
    masses = []
    radii = []

    for eps_c in eps_range:
        M, R = solve_tov(eps_c, eos, alpha_eff)
        if M > 0.1 and 5 < R < 25:
            masses.append(M)
            radii.append(R)

    return np.array(masses), np.array(radii)


# ── NICER data ───────────────────────────────────────────────────────
nicer_data = [
    # (name, M [Msun], M_err, R [km], R_lo, R_hi)
    ("J0030+0451", 1.44, 0.15, 13.02, 12.2, 13.8),
    ("J0740+6620", 2.08, 0.07, 12.39, 11.4, 13.4),
    ("J0437-4715", 1.42, 0.04, 11.36, 10.7, 12.3),
    ("J0614-3329", 1.44, 0.10, 10.3, 9.5, 11.1),   # Mauviard-Haag 2025
    ("J1614-2230", 1.97, 0.04, 13.00, 12.0, 14.0),
]


# ── Main ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 70)
    print("BRT-Modified TOV Solver: Neutron Star Mass-Radius Relations")
    print("=" * 70)

    eos_list = [
        ("SLy",  eos_sly),
        ("APR",  eos_apr),
        ("DD2",  eos_dd2),
    ]

    alpha_values = [0.0, 0.03, 0.05]  # GR, fiducial BRT, upper BRT
    n_eps = 40

    # Results storage
    all_results = {}

    for eos_name, eos_fn in eos_list:
        print("\n--- {} EoS ---".format(eos_name))

        for alpha_eff in alpha_values:
            label = "GR" if alpha_eff == 0 else "BRT(α={})".format(alpha_eff)
            print("  Computing M-R for {} ({})...".format(eos_name, label))

            M, R = compute_mr_curve(eos_fn, alpha_eff, eos_name, n_eps=n_eps)

            if len(M) > 0:
                M_max = M.max()
                R_at_Mmax = R[M.argmax()]
                # Find R at 1.4 Msun (interpolate)
                if M.min() < 1.4 < M.max():
                    R_14 = np.interp(1.4, M[M.argsort()], R[M.argsort()])
                else:
                    R_14 = float('nan')

                key = "{}_{}".format(eos_name, label)
                all_results[key] = {
                    'M': M, 'R': R, 'M_max': M_max,
                    'R_Mmax': R_at_Mmax, 'R_14': R_14
                }
                print("    M_max = {:.3f} Msun at R = {:.2f} km".format(M_max, R_at_Mmax))
                print("    R(1.4 Msun) = {:.2f} km".format(R_14))
            else:
                print("    WARNING: No valid solutions found")

    # Summary table
    print("\n" + "=" * 70)
    print("SUMMARY: Mass-Radius Results")
    print("=" * 70)
    print("{:12s} {:10s} {:>10s} {:>12s} {:>12s}".format(
        "EoS", "Model", "M_max", "R(M_max)", "R(1.4 Msun)"))
    print("-" * 58)

    for key, res in all_results.items():
        parts = key.split('_', 1)
        print("{:12s} {:10s} {:10.3f} {:12.2f} {:12.2f}".format(
            parts[0], parts[1],
            res['M_max'], res['R_Mmax'], res['R_14']))

    # Compare with NICER data
    print("\n" + "=" * 70)
    print("NICER Comparison")
    print("=" * 70)
    print("{:15s} {:>8s} {:>8s} {:>10s} {:>10s} {:>10s}".format(
        "Pulsar", "M_obs", "R_obs", "R_GR(SLy)", "R_BRT", "ΔR"))
    print("-" * 63)

    for name, M_obs, M_err, R_obs, R_lo, R_hi in nicer_data:
        # Get GR and BRT R at observed mass for SLy
        key_gr = "SLy_GR"
        key_brt = "SLy_BRT(α=0.03)"
        if key_gr in all_results and key_brt in all_results:
            M_gr = all_results[key_gr]['M']
            R_gr = all_results[key_gr]['R']
            M_brt = all_results[key_brt]['M']
            R_brt = all_results[key_brt]['R']

            if M_gr.min() < M_obs < M_gr.max():
                r_gr = np.interp(M_obs, M_gr[M_gr.argsort()], R_gr[M_gr.argsort()])
            else:
                r_gr = float('nan')

            if M_brt.min() < M_obs < M_brt.max():
                r_brt = np.interp(M_obs, M_brt[M_brt.argsort()], R_brt[M_brt.argsort()])
            else:
                r_brt = float('nan')

            dr = r_brt - r_gr
            print("{:15s} {:8.2f} {:8.2f} {:10.2f} {:10.2f} {:+10.3f}".format(
                name, M_obs, R_obs, r_gr, r_brt, dr))

    # Falsification check
    print("\n" + "=" * 70)
    print("FALSIFICATION CHECK")
    print("=" * 70)

    # Check M_max > 2.0 (minimum observed)
    for eos_name, _ in eos_list:
        key_brt = "{}_BRT(α=0.03)".format(eos_name)
        if key_brt in all_results:
            Mmax = all_results[key_brt]['M_max']
            status = "PASS" if Mmax >= 2.0 else "FAIL"
            print("  {}: M_max = {:.3f} Msun  [{}]".format(
                eos_name, Mmax, status))

    # Check R at 1.4 in NICER range (9-14 km)
    print("\n  R(1.4 Msun) within NICER 9-14 km range:")
    for eos_name, _ in eos_list:
        key_brt = "{}_BRT(α=0.03)".format(eos_name)
        if key_brt in all_results:
            R14 = all_results[key_brt]['R_14']
            status = "PASS" if 9 <= R14 <= 14 else "FAIL"
            print("  {}: R(1.4) = {:.2f} km  [{}]".format(
                eos_name, R14, status))

    print("\n" + "=" * 70)
    print("OVERALL: BRT-modified TOV with (1-ΔS) pressure correction")
    print("  ΔS at nuclear saturation: {:.4f}".format(deltaS_core(eps0, 0.03)))
    print("  ΔS at 5× saturation:     {:.4f}".format(deltaS_core(5*eps0, 0.03)))
    print("  ΔS at 10× saturation:    {:.4f}".format(deltaS_core(10*eps0, 0.03)))
    print("  Effect: BRT slightly reduces pressure gradient → larger radii")
    print("=" * 70)

    # ── JSON Export ──
    import json
    ROOT = Path(__file__).resolve().parent
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    eos_results = {}
    for key, res in all_results.items():
        eos_results[key] = {
            "M_max": float(res['M_max']),
            "R_Mmax": float(res['R_Mmax']),
            "R_14": float(res['R_14']),
        }

    nicer_comparison = []
    for name, M_obs, M_err, R_obs, R_lo, R_hi in nicer_data:
        entry = {"name": name, "M_obs": float(M_obs), "R_obs": float(R_obs)}
        key_gr = "SLy_GR"
        key_brt = "SLy_BRT(α=0.03)"
        if key_gr in all_results and key_brt in all_results:
            M_gr = all_results[key_gr]['M']
            R_gr_arr = all_results[key_gr]['R']
            M_brt = all_results[key_brt]['M']
            R_brt_arr = all_results[key_brt]['R']
            if M_gr.min() < M_obs < M_gr.max():
                entry["R_GR"] = float(np.interp(M_obs, M_gr[M_gr.argsort()], R_gr_arr[M_gr.argsort()]))
            if M_brt.min() < M_obs < M_brt.max():
                entry["R_BRT"] = float(np.interp(M_obs, M_brt[M_brt.argsort()], R_brt_arr[M_brt.argsort()]))
        nicer_comparison.append(entry)

    output = {
        "script": "gap8_tov.py",
        "domain": "compact_objects",
        "status": "phenomenological",
        "eos_results": eos_results,
        "deltaS": {
            "nuclear_saturation": float(deltaS_core(eps0, 0.03)),
            "5x_saturation": float(deltaS_core(5*eps0, 0.03)),
            "10x_saturation": float(deltaS_core(10*eps0, 0.03)),
        },
        "nicer_comparison": nicer_comparison,
    }
    out_path = RESULTS_DIR / "gap8_tov.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Results -> {out_path}")
