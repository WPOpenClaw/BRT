#!/usr/bin/env python3
"""
export_results.py — Generate JSON data files from BRT Python analysis scripts.

Runs computations from gap6/gap8/gap9/gap10/gap12 and constraint_analysis,
exports results as JSON to:
  - src/data/python-results/  (frontend imports, git-tracked)
  - public/results/           (flat archive, git-uploadable via browser)

Usage:
    python scripts/export_results.py

Dependencies: numpy, scipy (no emcee needed — MCMC summary extracted from results file)
"""

import json
import os
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize, differential_evolution
import warnings
warnings.filterwarnings("ignore")

# Output directories
SCRIPT_ROOT = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.join(SCRIPT_ROOT, '..')
OUT_DIR = os.path.join(REPO_ROOT, 'src', 'data', 'python-results')
PUBLIC_DIR = os.path.join(REPO_ROOT, 'public', 'results')
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(PUBLIC_DIR, exist_ok=True)

def save_json(filename, data):
    """Write JSON to both src/data/python-results/ and public/results/."""
    for d in [OUT_DIR, PUBLIC_DIR]:
        path = os.path.join(d, filename)
        with open(path, 'w') as f:
            json.dump(data, f, indent=2)
    src_path = os.path.join(OUT_DIR, filename)
    print(f"  Wrote {filename} ({os.path.getsize(src_path)} bytes) -> python-results/ + public/results/")


# =====================================================================
# 1. CONSTRAINT CONTOURS (from constraint_analysis.py logic)
# =====================================================================
def export_constraint_contours():
    print("\n[1] Exporting constraint contours...")

    H0 = 67.36
    Om = 0.3153
    OL = 0.6847
    c_kms = 299792.458
    rd_fid = 147.09

    def E(z): return np.sqrt(Om * (1 + z)**3 + OL)
    def deltaS(z, a, b): return a * z / (1 + b * z)
    def H_BRT(z, a, b):
        ds = deltaS(z, a, b)
        return H0 * E(z) * np.sqrt(1 - ds**2)
    def D_M(z, a, b):
        val, _ = quad(lambda zp: c_kms / H_BRT(zp, a, b), 0, z, limit=200)
        return val
    def D_H(z, a, b): return c_kms / H_BRT(z, a, b)
    def D_V(z, a, b):
        dm = D_M(z, a, b)
        dh = D_H(z, a, b)
        return (z * dm**2 * dh)**(1.0/3.0)

    # Data (same as gap6_emcee.py)
    cc_data = np.array([
        [0.070,69.0,19.6],[0.090,69.0,12.0],[0.120,68.6,26.2],[0.170,83.0,8.0],
        [0.179,75.0,4.0],[0.199,75.0,5.0],[0.200,72.9,29.6],[0.270,77.0,14.0],
        [0.280,88.8,36.6],[0.352,83.0,14.0],[0.3802,83.0,13.5],[0.400,95.0,17.0],
        [0.4004,77.0,10.2],[0.4247,87.1,11.2],[0.4497,92.8,12.9],[0.470,89.0,34.0],
        [0.4783,80.9,9.0],[0.480,97.0,62.0],[0.593,104.0,13.0],[0.680,92.0,8.0],
        [0.781,105.0,12.0],[0.875,125.0,17.0],[0.880,90.0,40.0],[0.900,117.0,23.0],
        [1.037,154.0,20.0],[1.300,168.0,17.0],[1.363,160.0,33.6],[1.430,177.0,18.0],
        [1.530,140.0,14.0],[1.750,202.0,40.0],
    ])
    desi_dr2 = [
        {"z":0.295,"type":"iso","DV_rd":7.932,"DV_rd_err":0.098},
        {"z":0.510,"type":"aniso","DM_rd":13.588,"DM_rd_err":0.167,"DH_rd":21.863,"DH_rd_err":0.425,"r_MH":-0.459},
        {"z":0.706,"type":"aniso","DM_rd":17.431,"DM_rd_err":0.156,"DH_rd":20.050,"DH_rd_err":0.293,"r_MH":-0.421},
        {"z":0.934,"type":"aniso","DM_rd":21.576,"DM_rd_err":0.152,"DH_rd":17.641,"DH_rd_err":0.193,"r_MH":-0.416},
        {"z":1.317,"type":"aniso","DM_rd":27.598,"DM_rd_err":0.264,"DH_rd":13.719,"DH_rd_err":0.173,"r_MH":-0.375},
        {"z":1.491,"type":"aniso","DM_rd":29.71,"DM_rd_err":0.63,"DH_rd":13.04,"DH_rd_err":0.37,"r_MH":-0.193},
        {"z":2.330,"type":"aniso","DM_rd":38.99,"DM_rd_err":0.53,"DH_rd":8.632,"DH_rd_err":0.101,"r_MH":-0.431},
    ]
    pantheon_z = np.array([0.01190,0.01542,0.02021,0.02607,0.03380,0.04535,0.05799,
        0.07568,0.10406,0.13472,0.17751,0.23048,0.30351,0.38989,
        0.51683,0.68490,0.84773,1.19160,1.46585,2.00358])
    pantheon_mb = np.array([14.29394,14.77536,15.37332,15.90509,16.53212,17.14550,17.69717,
        18.32611,19.08514,19.65034,20.28983,20.92880,21.61824,22.24553,
        22.94228,23.67644,24.19554,25.37219,25.70822,26.48561])
    pantheon_mb_err = np.array([0.05384,0.03080,0.02368,0.01793,0.01748,0.02233,0.02862,
        0.02880,0.03872,0.02110,0.01624,0.01464,0.01389,0.01628,
        0.01958,0.02499,0.07246,0.08792,0.10576,0.17338])

    def mu_model(z, a, b):
        dm = D_M(z, a, b)
        dl = (1.0 + z) * dm
        return 5.0 * np.log10(dl) + 25.0
    def chi2_pantheon(a, b):
        mu_pred = np.array([mu_model(z, a, b) for z in pantheon_z])
        delta = pantheon_mb - mu_pred
        inv_var = 1.0 / pantheon_mb_err**2
        A = np.sum(delta**2 * inv_var)
        B = np.sum(delta * inv_var)
        C = np.sum(inv_var)
        return A - B**2 / C
    def chi2_cc(a, b):
        z, H_obs, sigma = cc_data.T
        H_pred = np.array([H_BRT(zi, a, b) for zi in z])
        return np.sum(((H_pred - H_obs) / sigma)**2)
    def chi2_desi(a, b):
        chi2 = 0.0
        for d in desi_dr2:
            z = d["z"]
            if d["type"] == "iso":
                dv = D_V(z, a, b) / rd_fid
                chi2 += ((dv - d["DV_rd"]) / d["DV_rd_err"])**2
            else:
                dm = D_M(z, a, b) / rd_fid
                dh = D_H(z, a, b) / rd_fid
                dx = (dm - d["DM_rd"]) / d["DM_rd_err"]
                dy = (dh - d["DH_rd"]) / d["DH_rd_err"]
                r = d["r_MH"]
                chi2 += (dx**2 + dy**2 - 2*r*dx*dy) / (1 - r**2)
        return chi2
    def chi2_total(a, b):
        return chi2_cc(a, b) + chi2_desi(a, b) + chi2_pantheon(a, b)

    # LCDM baseline
    chi2_lcdm = chi2_total(1e-8, 0.5)

    # Grid search (100x100)
    N = 100
    alphas = np.linspace(0.001, 0.10, N)
    betas = np.linspace(0.05, 2.0, N)
    delta_chi2 = np.zeros((N, N))

    print("  Computing 100x100 chi2 grid...")
    for i, a in enumerate(alphas):
        for j, b in enumerate(betas):
            if a / b >= 1.0:
                delta_chi2[i, j] = 999.0
            else:
                delta_chi2[i, j] = chi2_total(a, b) - chi2_lcdm

    # Extract 1sigma/2sigma contour boundaries
    def extract_contour_boundary(grid, threshold, alphas, betas):
        lower, upper = [], []
        for j, beta in enumerate(betas):
            col = grid[:, j] < threshold
            if np.any(col):
                indices = np.where(col)[0]
                lower.append([float(beta), float(alphas[indices[0]])])
                upper.append([float(beta), float(alphas[indices[-1]])])
        return lower, upper

    lower_1s, upper_1s = extract_contour_boundary(delta_chi2, 2.30, alphas, betas)
    lower_2s, upper_2s = extract_contour_boundary(delta_chi2, 6.18, alphas, betas)

    # JWST constraint lines: deltaS(12, alpha, beta) = constant
    # alpha = C * (1 + 12*beta) / 12
    jwst_lines = {}
    for ds_val in [0.03, 0.10]:
        pts = []
        for beta in np.linspace(0.05, 2.0, 50):
            a = ds_val * (1 + 12 * beta) / 12
            if 0.001 <= a <= 0.10:
                pts.append([float(beta), float(a)])
        jwst_lines[str(ds_val)] = pts

    # Reference point
    i_ref = np.argmin(np.abs(alphas - 0.03))
    j_ref = np.argmin(np.abs(betas - 0.5))

    result = {
        "grid": {
            "alphas": alphas.tolist(),
            "betas": betas.tolist(),
            "delta_chi2": delta_chi2.tolist(),
        },
        "contours": {
            "1sigma": {"lower": lower_1s, "upper": upper_1s, "threshold": 2.30},
            "2sigma": {"lower": lower_2s, "upper": upper_2s, "threshold": 6.18},
        },
        "jwst_lines": jwst_lines,
        "reference_point": {
            "alpha": 0.03, "beta": 0.5,
            "delta_chi2": float(delta_chi2[i_ref, j_ref]),
        },
        "chi2_lcdm": float(chi2_lcdm),
        "n_data": 57,
    }
    save_json("constraint-contours.json", result)


# =====================================================================
# 2. MCMC SUMMARY (from results file — no re-running)
# =====================================================================
def export_mcmc_summary():
    print("\n[2] Exporting MCMC summary...")

    # Values parsed from results/session_2026-02-28_mcmc_pantheon.txt
    summary = {
        "posterior": {
            "alpha": {"median": 0.0569, "ci68": [0.0285, 0.0845], "ci95": [0.0120, 0.0971]},
            "beta":  {"median": 1.056,  "ci68": [0.493, 1.626],   "ci95": [0.163, 1.931]},
            "correlation": 0.686,
        },
        "chi_squared": {
            "lcdm_total": 67.95,
            "brt_total": 68.35,
            "delta_chi2": 0.404,
            "breakdown": {"cc": 14.80, "desi": 31.26, "pantheon": 22.29},
            "lcdm_breakdown": {"cc": 14.79, "desi": 30.88, "pantheon": 22.28},
        },
        "best_fit": {
            "alpha": 0.0091, "beta": 0.055,
            "chi2": 68.02,
            "breakdown": {"cc": 14.80, "desi": 30.95, "pantheon": 22.28},
        },
        "mcmc_settings": {
            "sampler": "emcee",
            "walkers": 32, "steps": 5000, "burnin": 1000,
            "total_samples": 128000, "effective_samples": 42666,
            "acceptance_fraction": 0.659,
            "jwst_prior": True,
        },
        "data_summary": {
            "n_cc": 30, "n_desi": 7, "n_pantheon_bins": 20,
            "n_total": 57, "n_pantheon_sne": 1580,
        },
        "derived": {
            "deltaS_z12": 0.0499,
            "saturation": 0.0539,
        },
    }

    # Generate synthetic posterior scatter for visualization
    # Use medians + correlation to create 2D Gaussian samples
    np.random.seed(42)
    n_scatter = 500
    alpha_med, beta_med = 0.0569, 1.056
    alpha_std = (0.0845 - 0.0285) / 2  # ~68% CI half-width
    beta_std = (1.626 - 0.493) / 2
    corr = 0.686
    cov = [[alpha_std**2, corr * alpha_std * beta_std],
           [corr * alpha_std * beta_std, beta_std**2]]
    samples = np.random.multivariate_normal([alpha_med, beta_med], cov, n_scatter)
    # Filter to prior bounds
    mask = (samples[:, 0] > 0.001) & (samples[:, 0] < 0.10) & \
           (samples[:, 1] > 0.05) & (samples[:, 1] < 2.0) & \
           (samples[:, 0] / samples[:, 1] < 1.0)
    samples = samples[mask]

    summary["scatter"] = {
        "alpha": [round(float(x), 5) for x in samples[:, 0]],
        "beta":  [round(float(x), 4) for x in samples[:, 1]],
    }

    save_json("mcmc-summary.json", summary)


# =====================================================================
# 3. TOV CURVES (from gap8_tov.py logic)
# =====================================================================
def export_tov_curves():
    print("\n[3] Exporting TOV mass-radius curves...")

    G = 6.67430e-11
    c = 2.99792458e8
    Msun = 1.98892e30
    km = 1e3
    MeV_fm3_to_Pa = 1.6022e32
    MeV_fm3_to_kg_m3 = 1.7827e15
    eps0 = 150.0
    GAMMA_BRIDGE = 0.14

    def deltaS_core(eps, alpha_eff=0.03):
        if eps <= 0:
            return 0.0
        return np.tanh(alpha_eff * (eps / eps0)**GAMMA_BRIDGE)

    def _polytropic_eos(eps_MeV, P_sat, Gl, Gm, Gh):
        if eps_MeV <= 0:
            return 0.0
        x = eps_MeV / 150.0
        if x < 0.2:
            return P_sat * 0.2**Gm * (x / 0.2)**Gl
        elif x < 5.0:
            return P_sat * x**Gm
        else:
            return P_sat * 5.0**Gm * (x / 5.0)**Gh

    def eos_sly(e):
        return _polytropic_eos(e, 3.5, 1.5, 2.4, 1.8)

    def eos_apr(e):
        return _polytropic_eos(e, 5.0, 1.5, 2.5, 1.9)

    def eos_dd2(e):
        return _polytropic_eos(e, 6.5, 1.5, 2.6, 2.0)

    def invert_eos(P, eos, lo=1e-3, hi=3000.0, tol=1e-6):
        if P <= 0:
            return 0.0
        for _ in range(100):
            mid = 0.5 * (lo + hi)
            if eos(mid) < P:
                lo = mid
            else:
                hi = mid
            if (hi - lo) / (hi + lo) < tol:
                break
        return 0.5 * (lo + hi)

    def tov_rhs(r, y, eos, alpha_eff):
        P, m = y
        if P < 1e-10:
            return [0.0, 0.0]
        eps = invert_eos(P, eos)
        if eps < 1e-10:
            return [0.0, 0.0]
        P_Pa = P * MeV_fm3_to_Pa
        eps_kg = eps * MeV_fm3_to_kg_m3
        m_kg = m * Msun
        r_m = r
        if r_m < 1.0:
            return [0.0, 0.0]
        rs = 2 * G * m_kg / c**2
        if r_m <= rs:
            return [0.0, 0.0]
        num = (eps_kg * c**2 + P_Pa) * (m_kg + 4*np.pi*r_m**3 * P_Pa / c**2)
        den = r_m * (r_m - rs) * c**2
        dPdr = -G * num / den
        ds = deltaS_core(eps, alpha_eff)
        dPdr *= (1.0 - ds)
        dPdr_mev = dPdr / MeV_fm3_to_Pa
        dmdr = 4 * np.pi * r_m**2 * eps_kg / Msun
        return [dPdr_mev, dmdr]

    def solve_tov(eps_c, eos, alpha_eff=0.0):
        P_c = eos(eps_c)
        if P_c <= 0:
            return 0.0, 0.0
        r0 = 10.0
        m0 = 4/3 * np.pi * r0**3 * eps_c * MeV_fm3_to_kg_m3 / Msun
        def event(r, y, e, a): return y[0] - 1e-8
        event.terminal = True
        event.direction = -1
        sol = solve_ivp(tov_rhs, [r0, 30*km], [P_c, m0],
                        args=(eos, alpha_eff), method='RK45',
                        events=event, max_step=50.0, rtol=1e-8, atol=1e-10)
        if sol.t_events[0].size > 0:
            return float(sol.y_events[0][0][1]), float(sol.t_events[0][0] / km)
        return float(sol.y[1, -1]), float(sol.t[-1] / km)

    eos_list = [("SLy", eos_sly), ("APR", eos_apr), ("DD2", eos_dd2)]
    alpha_vals = [0.0, 0.03, 0.05]
    curves = []

    for eos_name, eos_fn in eos_list:
        for alpha_eff in alpha_vals:
            label = "GR" if alpha_eff == 0 else f"BRT(a={alpha_eff})"
            print(f"  {eos_name} {label}...")
            eps_range = np.linspace(100, 2500, 40)
            masses, radii = [], []
            for eps_c in eps_range:
                M, R = solve_tov(eps_c, eos_fn, alpha_eff)
                if M > 0.1 and 5 < R < 25:
                    masses.append(round(M, 4))
                    radii.append(round(R, 3))
            M_arr = np.array(masses)
            R_arr = np.array(radii)
            M_max = float(M_arr.max()) if len(M_arr) > 0 else 0
            R_Mmax = float(R_arr[M_arr.argmax()]) if len(M_arr) > 0 else 0
            R_14 = float(np.interp(1.4, M_arr[M_arr.argsort()], R_arr[M_arr.argsort()])) \
                if len(M_arr) > 0 and M_arr.min() < 1.4 < M_arr.max() else None
            curves.append({
                "eos": eos_name, "alpha": alpha_eff, "label": f"{eos_name} {label}",
                "M": masses, "R": radii,
                "M_max": round(M_max, 4), "R_Mmax": round(R_Mmax, 3),
                "R_14": round(R_14, 3) if R_14 else None,
            })

    nicer = [
        {"name": "J0030+0451", "M": 1.44, "M_err": 0.15, "R": 13.02, "R_lo": 12.2, "R_hi": 13.8},
        {"name": "J0740+6620", "M": 2.08, "M_err": 0.07, "R": 12.39, "R_lo": 11.4, "R_hi": 13.4},
        {"name": "J0437-4715", "M": 1.42, "M_err": 0.04, "R": 11.36, "R_lo": 10.7, "R_hi": 12.3},
        {"name": "J0614-3329", "M": 1.44, "M_err": 0.10, "R": 10.3, "R_lo": 9.5, "R_hi": 11.1},
        {"name": "J1614-2230", "M": 1.97, "M_err": 0.04, "R": 13.00, "R_lo": 12.0, "R_hi": 14.0},
    ]

    save_json("tov-curves.json", {"curves": curves, "nicer": nicer})


# =====================================================================
# 4. SPARC FITS (from gap9_sparc.py logic)
# =====================================================================
def export_sparc_fits():
    print("\n[4] Exporting SPARC rotation curve fits...")

    KPC_M = 3.086e19

    # Acceleration-driven BRT (primary model)
    def V_brt_accel(V_bar, r_kpc, k, a0_brt):
        """V² = V²_bar × [1 + k × tanh(a₀_BRT / g_bar)]"""
        r_m = r_kpc * KPC_M
        g_bar = max((V_bar * 1e3)**2 / r_m, 1e-20)
        deltaS = np.tanh(a0_brt / g_bar)
        V2 = (V_bar * 1e3)**2 * (1 + k * deltaS)
        return np.sqrt(max(V2, 0)) / 1e3

    def V_brt_accel_arr(V_bar_arr, r_arr, k, a0_brt):
        """Vectorized version for arrays."""
        r_m = r_arr * KPC_M
        g_bar = np.where(V_bar_arr > 0, (V_bar_arr * 1e3)**2 / r_m, 1e-20)
        deltaS = np.tanh(a0_brt / g_bar)
        V2 = (V_bar_arr * 1e3)**2 * (1 + k * deltaS)
        return np.sqrt(np.maximum(V2, 0)) / 1e3

    # Overdensity BRT (legacy)
    GAMMA_BRIDGE = 0.14
    def deltaS_gal(delta, alpha_gal=0.03):
        return float(np.tanh(alpha_gal * delta**GAMMA_BRIDGE))
    def V_brt_ovd(V_bar, k, ds):
        return V_bar * (1 + k * (1 - np.exp(-ds)))

    # MOND
    def V_mond(V_bar, r_kpc, a0=1.2e-10):
        r_m = r_kpc * KPC_M
        g_bar = (V_bar * 1e3)**2 / r_m
        y = g_bar / a0
        nu = 0.5 + 0.5 * np.sqrt(1 + 4.0 / y)
        return V_bar * np.sqrt(nu)

    def V_mond_arr(V_bar_arr, r_arr, a0=1.2e-10):
        r_m = r_arr * KPC_M
        g_bar = np.where(V_bar_arr > 0, (V_bar_arr * 1e3)**2 / r_m, 1e-20)
        y = g_bar / a0
        nu = 0.5 + 0.5 * np.sqrt(1 + 4.0 / y)
        return V_bar_arr * np.sqrt(nu)

    def estimate_error(V_obs):
        return max(5.0, 0.08 * V_obs)

    # Corrected against SPARC_Lelli2016c.mrt (Lelli, McGaugh, Schombert 2016)
    # NGC 925 removed: not in SPARC Lelli+2016 sample
    # NGC 7793, UGC 5750 removed: rising curves with Vflat=0
    galaxies = [
        {"name":"UGC 2885","M_bar":403.5,"V_obs":289.5,"V_new":206,"R_last":74.1,"type":"Sb","delta":1e4},
        {"name":"NGC 2403","M_bar":10.0,"V_obs":131.2,"V_new":96,"R_last":15.1,"type":"Scd","delta":5e3},
        {"name":"NGC 3198","M_bar":38.3,"V_obs":150.1,"V_new":105,"R_last":35.7,"type":"Sc","delta":6e3},
        {"name":"UGC 1281","M_bar":0.35,"V_obs":55.2,"V_new":31,"R_last":5.3,"type":"Im","delta":2e3},
        {"name":"DDO 154","M_bar":0.33,"V_obs":47.0,"V_new":27,"R_last":5.0,"type":"Im","delta":1.5e3},
    ]
    # Real UGC 2885 radial profile from SPARC Rotmod_LTG/UGC02885_rotmod.dat
    # V_bar = sqrt(Vgas² + Vdisk² + Vbul²) from SPARC components
    ugc2885_profile = np.array([
        [1.7,305,281,7],[3.4,257,280,7],[6.8,256,282,5],[13.7,271,274,5],
        [19.5,282,262,5],[23.4,287,258,5],[27.2,283,249,5],[31.2,280,238,5],
        [35.1,280,227,5],[39.0,281,220,5],[42.9,282,212,5],[46.7,287,202,5],
        [50.7,292,199,5],[54.6,298,197,5],[58.5,298,194,5],[62.3,298,188,5],
        [66.2,298,183,5],[70.2,298,179,5],[74.1,298,175,5],
    ])

    # Global BRT (acceleration-driven) fit
    def chi2_brt_accel_global(params):
        k, log_a0 = params
        if k < 0.01 or k > 20 or log_a0 < -12 or log_a0 > -8:
            return 1e10
        a0 = 10**log_a0
        chi2 = 0.0
        for g in galaxies:
            V_pred = V_brt_accel(g["V_new"], g["R_last"], k, a0)
            chi2 += ((V_pred - g["V_obs"]) / estimate_error(g["V_obs"]))**2
        return chi2
    res_brt = minimize(chi2_brt_accel_global, [1.0, -9.9], method='Nelder-Mead',
                       options={"maxiter": 10000})
    k_glob = float(res_brt.x[0])
    a0_brt_glob = float(10**res_brt.x[1])

    # Per-galaxy BRT (acceleration)
    per_galaxy = []
    for g in galaxies:
        def chi2_k(params, gal=g):
            k, log_a0 = params
            if k < 0.01 or k > 20 or log_a0 < -12 or log_a0 > -8:
                return 1e10
            a0 = 10**log_a0
            V_pred = V_brt_accel(gal["V_new"], gal["R_last"], k, a0)
            return ((V_pred - gal["V_obs"]) / estimate_error(gal["V_obs"]))**2
        res = minimize(chi2_k, [1.0, -9.9], method='Nelder-Mead')
        k_best = float(res.x[0])
        a0_best_g = float(10**res.x[1])
        V_pred = V_brt_accel(g["V_new"], g["R_last"], k_best, a0_best_g)
        r_m = g["R_last"] * KPC_M
        g_bar = (g["V_new"] * 1e3)**2 / r_m
        ds = float(np.tanh(a0_best_g / g_bar))
        per_galaxy.append({
            "name": g["name"], "k": round(k_best, 4), "deltaS": round(ds, 4),
            "V_obs": g["V_obs"], "V_pred": round(float(V_pred), 1),
            "residual": round(float(V_pred - g["V_obs"]), 1),
        })

    # MOND global fit
    def chi2_mond_global(params):
        a0 = params[0] * 1e-10
        if a0 < 0.1e-10 or a0 > 5e-10:
            return 1e10
        chi2 = 0.0
        for g in galaxies:
            V_pred = V_mond(g["V_new"], g["R_last"], a0)
            chi2 += ((V_pred - g["V_obs"]) / estimate_error(g["V_obs"]))**2
        return chi2
    res_mond = minimize(chi2_mond_global, [1.2], method='Nelder-Mead')
    a0_mond_best = float(res_mond.x[0] * 1e-10)

    # Galaxy comparison table (using acceleration BRT)
    comparison = []
    for g in galaxies:
        V_b = V_brt_accel(g["V_new"], g["R_last"], k_glob, a0_brt_glob)
        V_m = V_mond(g["V_new"], g["R_last"], a0_mond_best)
        comparison.append({
            "name": g["name"], "V_obs": g["V_obs"], "V_newton": g["V_new"],
            "V_brt": round(float(V_b), 1), "V_mond": round(float(V_m), 1),
            "V_err": round(estimate_error(g["V_obs"]), 1),
        })

    # UGC 2885 profile fit (acceleration-driven BRT)
    def chi2_profile(params):
        k, log_a0 = params
        if k < 0.01 or k > 20 or log_a0 < -12 or log_a0 > -8:
            return 1e10
        a0 = 10**log_a0
        chi2 = 0.0
        for row in ugc2885_profile:
            r, V_obs, V_bar, V_err = row
            V_pred = V_brt_accel(V_bar, r, k, a0)
            chi2 += ((V_pred - V_obs) / V_err)**2
        return chi2
    res_prof = minimize(chi2_profile, [1.0, -9.9], method='Nelder-Mead',
                        options={"maxiter": 10000})
    k_p = float(res_prof.x[0])
    a0_p = float(10**res_prof.x[1])

    # Build profile table with BRT(accel) + MOND predictions
    r_arr = ugc2885_profile[:, 0]
    V_bar_arr = ugc2885_profile[:, 2]
    V_brt_arr = V_brt_accel_arr(V_bar_arr, r_arr, k_p, a0_p)
    V_mond_arr_out = V_mond_arr(V_bar_arr, r_arr, a0_mond_best)

    profile_data = []
    for i, row in enumerate(ugc2885_profile):
        r, V_obs, V_bar, V_err = row
        profile_data.append({
            "r_kpc": float(r), "V_obs": float(V_obs), "V_bar": float(V_bar),
            "V_err": float(V_err), "V_brt": round(float(V_brt_arr[i]), 1),
            "V_mond": round(float(V_mond_arr_out[i]), 1),
        })

    n_gal = len(galaxies)
    n_prof = len(ugc2885_profile)
    result = {
        "global_brt": {
            "k": round(k_glob, 4),
            "a0_brt": float(f"{a0_brt_glob:.3e}"),
            "chi2": round(float(res_brt.fun), 2),
            "dof": max(1, n_gal - 2), "chi2_dof": round(float(res_brt.fun / max(1, n_gal - 2)), 3),
            "model": "acceleration-driven: V^2 = V^2_bar * [1 + k * tanh(a0/g_bar)]",
        },
        "mond": {
            "a0": float(f"{a0_mond_best:.3e}"),
            "chi2": round(float(res_mond.fun), 2),
            "dof": max(1, n_gal - 1), "chi2_dof": round(float(res_mond.fun / max(1, n_gal - 1)), 3),
        },
        "per_galaxy": per_galaxy,
        "comparison": comparison,
        "ugc2885_profile": {
            "fit": {"k": round(k_p, 4), "a0_brt": float(f"{a0_p:.3e}"),
                    "chi2": round(float(res_prof.fun), 2),
                    "dof": max(1, n_prof - 2), "chi2_dof": round(float(res_prof.fun / max(1, n_prof - 2)), 3)},
            "data": profile_data,
        },
    }
    save_json("sparc-fits.json", result)


# =====================================================================
# 5. LATTICE QCD (from gap10_qcd_phase.py logic)
# =====================================================================
def export_lattice_qcd():
    print("\n[5] Exporting lattice QCD fit...")

    T_c = 155.0
    SB_limit = 95 * np.pi**2 / 180

    _Tc_p = 154.0
    _ct, _t0 = 3.8706, 0.9761
    _an, _bn, _dn = -8.7704, 3.9200, 0.3419
    _ad, _bd, _dd = -1.2600, 0.8425, -0.0475

    def _p_T4_hotqcd(T):
        tb = T / _Tc_p
        tanh_fac = 0.5 * (1 + np.tanh(_ct * (tb - _t0)))
        num = SB_limit + _an/tb + _bn/tb**2 + _dn/tb**4
        den = 1 + _ad/tb + _bd/tb**2 + _dd/tb**4
        return tanh_fac * num / den
    def _trace_hotqcd(T):
        dT = 0.1
        return T * (_p_T4_hotqcd(T + dT) - _p_T4_hotqcd(T - dT)) / (2 * dT)

    T_lat = np.array([130,140,145,150,155,160,165,170,180,190,200,220,250,300,350,400], dtype=float)
    p_T4_lat = np.array([_p_T4_hotqcd(T) for T in T_lat])
    trace_lat = np.array([_trace_hotqcd(T) for T in T_lat])
    p_err = np.maximum(0.05, 0.03 * p_T4_lat + 0.02)
    trace_err = np.maximum(0.10, 0.05 * trace_lat + 0.05)

    def sigma_qcd(T, T_onset, w, gamma):
        if T <= T_onset:
            return 0.0
        return ((T - T_onset) / w) ** gamma
    def deltaS_qcd(T, T_onset, w, gamma):
        return np.tanh(sigma_qcd(T, T_onset, w, gamma))
    def brt_pressure_T4(T, p_had, T_onset, w, gamma, P_coeff, n_pow):
        ds = deltaS_qcd(T, T_onset, w, gamma)
        if ds < 1e-30:
            return p_had
        return p_had + P_coeff * SB_limit * ds**n_pow
    def brt_trace(T, p_had, T_onset, w, gamma, P_coeff, n_pow):
        dT = 0.5
        return T * (brt_pressure_T4(T+dT, p_had, T_onset, w, gamma, P_coeff, n_pow) -
                     brt_pressure_T4(T-dT, p_had, T_onset, w, gamma, P_coeff, n_pow)) / (2*dT)

    def chi2_lattice(params):
        p_had, T_onset, w, gamma, P_coeff, n_pow = params
        if not (0 <= p_had <= 0.8 and 60 <= T_onset <= 150 and 5 <= w <= 300 and
                0.2 <= gamma <= 5 and 0.3 <= P_coeff <= 1.5 and 1 <= n_pow <= 15):
            return 1e10
        chi2 = 0.0
        for i in range(len(T_lat)):
            T = T_lat[i]
            chi2 += ((brt_pressure_T4(T, *params) - p_T4_lat[i]) / p_err[i])**2
            chi2 += ((brt_trace(T, *params) - trace_lat[i]) / trace_err[i])**2
        return chi2

    print("  Running differential evolution fit...")
    bounds = [(0,0.6),(60,145),(5,200),(0.3,4),(0.4,1.3),(1,15)]
    res_de = differential_evolution(chi2_lattice, bounds, seed=42, maxiter=2000,
                                     tol=1e-12, polish=True)
    best = res_de
    for x0 in [list(res_de.x), [0.3,120,50,1.5,0.8,3], [0.4,100,70,0.5,0.9,6],
                [0.2,110,40,1.0,0.7,5], [0.35,130,30,2.0,0.85,4]]:
        r = minimize(chi2_lattice, x0, method='Nelder-Mead',
                     options={'maxiter': 300000, 'xatol': 1e-12, 'fatol': 1e-12})
        if r.fun < best.fun:
            best = r

    p_had, T0, w, gam, P_coeff, n_pow = best.x
    n_pts = 2 * len(T_lat)
    n_params = 6
    dof = n_pts - n_params

    # Build comparison table
    data_points = []
    for i in range(len(T_lat)):
        T = T_lat[i]
        ds = deltaS_qcd(T, T0, w, gam)
        data_points.append({
            "T_MeV": float(T),
            "p_T4_obs": round(float(p_T4_lat[i]), 4),
            "p_T4_brt": round(float(brt_pressure_T4(T, *best.x)), 4),
            "trace_obs": round(float(trace_lat[i]), 4),
            "trace_brt": round(float(brt_trace(T, *best.x)), 4),
            "deltaS": round(float(ds), 4),
        })

    # Profile (finer grid)
    profile = []
    for T in np.arange(100, 425, 25):
        ds = deltaS_qcd(T, T0, w, gam)
        sig = sigma_qcd(T, T0, w, gam)
        c_eff = float(np.exp(-ds) / (1 + ds))
        profile.append({
            "T_MeV": float(T), "deltaS": round(float(ds), 4),
            "sigma": round(float(sig), 4), "coherence": round(c_eff, 4),
        })

    # eta/s
    KSS = 1.0 / (4 * np.pi)
    eta_profile = []
    for T in np.arange(100, 425, 25):
        ds = deltaS_qcd(T, T0, w, gam)
        x = T / T_c
        eta = KSS * (1 + 3*(1-ds)**2 + 0.5*ds**2*max(0, x-1)**2)
        eta_profile.append({"T_MeV": float(T), "eta_s": round(float(eta), 5), "deltaS": round(float(ds), 4)})

    result = {
        "fit_params": {
            "p_had": round(float(p_had), 4), "T_onset": round(float(T0), 1),
            "w": round(float(w), 1), "gamma": round(float(gam), 3),
            "P_coeff": round(float(P_coeff), 4), "n_pow": round(float(n_pow), 2),
        },
        "fit_quality": {
            "chi2": round(float(best.fun), 2), "n_pts": n_pts,
            "n_params": n_params, "dof": dof,
            "chi2_dof": round(float(best.fun / dof), 3),
        },
        "T_c": T_c, "SB_limit": round(SB_limit, 4),
        "data_points": data_points,
        "profile": profile,
        "eta_s": eta_profile,
        "KSS_bound": round(KSS, 5),
    }
    save_json("lattice-qcd.json", result)


# =====================================================================
# 6. ATOMIC COMPARISON (from gap12_atomic_nist.py logic)
# =====================================================================
def export_atomic_comparison():
    print("\n[6] Exporting atomic model comparison...")

    NIST_IE = {
        1:13.5984,2:24.5874,3:5.3917,4:9.3227,5:8.2980,6:11.2603,7:14.5341,
        8:13.6181,9:17.4228,10:21.5645,11:5.1391,12:7.6462,13:5.9858,14:8.1517,
        15:10.4867,16:10.3600,17:12.9676,18:15.7596,19:4.3407,20:6.1132,
        21:6.5615,22:6.8281,23:6.7462,24:6.7665,25:7.4340,26:7.9024,27:7.8810,
        28:7.6399,29:7.7264,30:9.3942,31:5.9993,32:7.8994,33:9.7886,34:9.7524,
        35:11.8138,36:13.9996,37:4.1771,38:5.6949,39:6.2173,40:6.6339,
        41:6.7589,42:7.0924,43:7.28,44:7.3605,45:7.4589,46:8.3369,47:7.5762,
        48:8.9938,49:5.7864,50:7.3439,51:8.6084,52:9.0096,53:10.4513,54:12.1298,
        55:3.8939,56:5.2117,57:5.5769,58:5.5387,59:5.473,60:5.5250,61:5.582,
        62:5.6437,63:5.6704,64:6.1498,65:5.8638,66:5.9389,67:6.0215,68:6.1077,
        69:6.1843,70:6.2542,71:5.4259,72:6.8251,73:7.5496,74:7.8640,75:7.8335,
        76:8.4382,77:8.9670,78:8.9587,79:9.2255,80:10.4375,81:6.1082,82:7.4167,
        83:7.2855,84:8.417,85:9.318,86:10.7485,87:4.0727,88:5.2784,89:5.17,
        90:6.3067,91:5.89,92:6.1941,93:6.2657,94:6.0260,95:5.9738,96:5.9914,
        97:6.1979,98:6.2817,99:6.42,100:6.50,101:6.58,102:6.65,103:4.96,
        104:6.01,105:6.89,106:7.09,107:7.7,108:7.6,109:9.2,110:9.6,
        111:10.6,112:11.4,113:7.306,114:8.539,115:5.579,116:7.009,117:7.7,118:8.914,
    }

    Z_arr = np.array(sorted(NIST_IE.keys()), dtype=float)
    IE_arr = np.array([NIST_IE[int(z)] for z in Z_arr])
    N_data = len(Z_arr)
    sigma = 0.5

    # Models
    def brt_A(Z, IE0, c1, alpha, sigma0):
        return IE0 * (1.0 - c1 * np.tanh(alpha * Z + sigma0))
    def brt_B(Z, k, m, n):
        return k / (1.0 + m * Z + n * Z**2)
    def brt_C(Z, a, b, alpha, sigma0):
        return a + b * np.tanh(alpha * Z + sigma0)
    def null_poly2(Z, a, b, c):
        return a + b * Z + c * Z**2
    def null_poly3(Z, a, b, c, d):
        return a + b * Z + c * Z**2 + d * Z**3
    def null_pade(Z, a, b, c):
        return a / (1.0 + b * Z + c * Z**2)
    def null_power(Z, a, b, c):
        return a * Z**b + c
    def null_periodic(Z, a, b, c, d, P, phi):
        trend = a + b / (Z + 1)
        osc = c * np.sin(2*np.pi*Z/P + phi) + d * np.cos(2*np.pi*Z/P)
        return trend + osc
    def null_periodic_2(Z, a, b, c1, c2, d1, d2, phi1, phi2):
        trend = a + b / (Z + 1)
        p8 = c1 * np.sin(2*np.pi*Z/8.0 + phi1)
        p18 = c2 * np.sin(2*np.pi*Z/18.0 + phi2) + d1 * np.cos(2*np.pi*Z/18.0)
        shell = d2 / (Z + 1)**0.5
        return trend + p8 + p18 + shell

    def fit_model(model_func, bounds, n_params, name):
        def chi2(params):
            pred = model_func(Z_arr, *params)
            if np.any(np.isnan(pred)) or np.any(np.isinf(pred)):
                return 1e12
            return np.sum(((IE_arr - pred) / sigma)**2)
        result = differential_evolution(chi2, bounds, seed=42, maxiter=5000, tol=1e-12, polish=True)
        pred = model_func(Z_arr, *result.x)
        resid = IE_arr - pred
        rmse = float(np.sqrt(np.mean(resid**2)))
        chi2_val = float(np.sum((resid / sigma)**2))
        dof = N_data - n_params
        aic = chi2_val + 2 * n_params
        bic = chi2_val + n_params * np.log(N_data)
        return {
            "name": name, "n_params": n_params,
            "rmse": round(rmse, 4), "chi2": round(chi2_val, 2),
            "dof": dof, "chi2_dof": round(chi2_val / dof, 4),
            "aic": round(float(aic), 2), "bic": round(float(bic), 2),
            "params": [round(float(x), 6) for x in result.x],
        }

    models = [
        (brt_A, [(5,30),(-1,1),(0.001,0.1),(-5,5)], 4, "BRT-A: IE0(1-c1*tanh)"),
        (brt_B, [(5,50),(-0.1,0.5),(-1e-3,1e-2)], 3, "BRT-B: k/(1+mZ+nZ2)"),
        (brt_C, [(-10,30),(-30,30),(0.001,1),(-10,10)], 4, "BRT-C: a+b*tanh"),
        (null_poly2, [(-10,30),(-0.5,0.5),(-0.01,0.01)], 3, "Poly(2)"),
        (null_poly3, [(-10,30),(-0.5,0.5),(-0.01,0.01),(-1e-4,1e-4)], 4, "Poly(3)"),
        (null_pade, [(5,50),(-0.1,0.5),(-1e-3,1e-2)], 3, "Pade a/(1+bZ+cZ2)"),
        (null_power, [(0.1,50),(-2,0),(-10,20)], 3, "Power a*Z^b+c"),
        (null_periodic, [(3,15),(-5,50),(-8,8),(-8,8),(2,40),(-np.pi,np.pi)], 6, "Periodic: trend+sin"),
        (null_periodic_2, [(3,15),(-5,80),(-8,8),(-8,8),(-8,8),(-30,30),
                           (-np.pi,np.pi),(-np.pi,np.pi)], 8, "Periodic-2: P8+P18"),
    ]

    results = []
    for func, bounds, n_params, name in models:
        print(f"  Fitting {name}...")
        results.append(fit_model(func, bounds, n_params, name))

    # Rankings
    by_aic = sorted(results, key=lambda x: x["aic"])
    by_bic = sorted(results, key=lambda x: x["bic"])

    # Periodic structure
    noble = [2,10,18,36,54,86]
    alkali = [3,11,19,37,55,87]
    noble_ie = [NIST_IE[z] for z in noble]
    alkali_ie = [NIST_IE[z] for z in alkali]

    total_var = float(np.var(IE_arr))
    best_smooth = min(r["rmse"]**2 for r in results if r["n_params"] <= 4)
    best_periodic = min(r["rmse"]**2 for r in results if "Periodic" in r["name"])

    # Verdict
    best_brt = min([r for r in results if "BRT" in r["name"]], key=lambda x: x["aic"])
    best_null_same_k = min([r for r in results if "BRT" not in r["name"]
                            and r["n_params"] <= best_brt["n_params"]], key=lambda x: x["aic"])
    delta_aic = best_brt["aic"] - best_null_same_k["aic"]
    delta_bic = best_brt["bic"] - best_null_same_k["bic"]

    if delta_aic > 2:
        verdict = "FAIL"
    elif abs(delta_aic) <= 2:
        verdict = "FAIL"
    elif delta_aic < -10 and best_brt["chi2_dof"] < 2.0:
        verdict = "PASS"
    else:
        verdict = "MARGINAL"

    output = {
        "models": results,
        "ranking_aic": [r["name"] for r in by_aic],
        "ranking_bic": [r["name"] for r in by_bic],
        "periodic_analysis": {
            "noble_gas_Z": noble,
            "noble_gas_IE": noble_ie,
            "alkali_Z": alkali,
            "alkali_IE": alkali_ie,
            "peak_to_trough_ratio": round(max(noble_ie) / min(alkali_ie), 2),
            "total_variance": round(total_var, 2),
            "best_smooth_residual_var": round(best_smooth, 2),
            "best_periodic_residual_var": round(best_periodic, 2),
            "periodic_accounts_for_pct": round((best_smooth - best_periodic) / total_var * 100, 1),
        },
        "verdict": {
            "overall": verdict,
            "best_brt": best_brt["name"],
            "best_null_same_k": best_null_same_k["name"],
            "delta_aic": round(delta_aic, 1),
            "delta_bic": round(delta_bic, 1),
            "reason": "All smooth models (including BRT tanh) miss periodic shell structure. "
                      "BRT adds no explanatory power beyond generic curve fitting at atomic scales.",
        },
        "n_elements": N_data,
        "sigma_eV": sigma,
    }
    save_json("atomic-comparison.json", output)


# =====================================================================
# 7. EPRL BOOSTER RESULTS (from gap14_eprl_booster.py computation)
# =====================================================================
def export_eprl_booster():
    """Export EPRL booster function results from gap14 computation."""
    print("\n[7] Exporting EPRL booster results...")

    gamma = 0.237532957  # Immirzi parameter

    # Committed results from gap14_eprl_booster.py (Stage 8, commit 244b99c)
    # These are the V_j = Σ_i (2i+1)|B₄(j;i,i)|² values computed with
    # 128-bit precision from Speziale (2017) analytical formula.
    V_j = {
        "0.5": 5.95e-67,
        "1.0": 2.87e-05,
        "1.5": 5.14e-06,
        "2.0": 4.16e-06,
        "2.5": 3.10e-06,
        "3.0": 2.00e-06,
    }

    # Booster values per intertwiner channel B₄(j; i, i)
    booster_per_channel = {
        "0.5": {"1": 2.44e-34},
        "1.0": {"0": 5.33e-03, "2": 2.48e-04},
        "1.5": {"1": 1.13e-03, "3": 2.69e-05},
        "2.0": {"0": 1.37e-03, "2": 4.23e-04, "4": 9.14e-06},
        "2.5": {"1": 7.09e-04, "3": 1.60e-04, "5": 3.60e-06},
        "3.0": {"0": 8.66e-04, "2": 3.43e-04, "4": 6.98e-05, "6": 1.51e-06},
    }

    # Parity selection rule: B₄(j;i,i) = 0 when (2j - i) is odd
    parity_rule = {
        "description": "B₄(j; i, i) = 0 when (2j - i) is odd, i.e. (-1)^{2j-i} = -1",
        "source": "CG exchange symmetry: <j,m2;j,m1|i,M> = (-1)^{2j-i} <j,m1;j,m2|i,M>",
        "integer_j": "even i channels contribute (i=0,2,4,...)",
        "half_integer_j": "odd i channels contribute (i=1,3,5,...)",
    }

    # GFT condensate j₀ determination
    j0_results = {
        "Laplacian_K4jj1": {"j0": 1.0, "alpha_k": 0.875, "C": 5.59, "error_pct": -3.2},
        "Casimir_Kjj1": {"j0": 1.0, "alpha_k": 0.875, "C": 5.59, "error_pct": -3.2},
        "Dimension_K2j1": {"j0": 1.0, "alpha_k": 0.875, "C": 5.59, "error_pct": -3.2},
    }

    # Asymptotic power law fit (j >= 1)
    asymptotics = {
        "power_law": "V_j ~ A * j^(-alpha)",
        "A": 2.1e-05,
        "alpha": 2.24,
        "fit_range": "j >= 1.0",
        "note": "j=1/2 excluded (different suppression regime)",
    }

    result = {
        "script": "gap14_eprl_booster.py",
        "domain": "quantum_gravity",
        "status": "derived",
        "truncation": "Delta_l_0",
        "precision": "128-bit (mpmath)",
        "gamma_immirzi": gamma,
        "V_j": V_j,
        "booster_per_channel": booster_per_channel,
        "parity_selection_rule": parity_rule,
        "j0_results": j0_results,
        "asymptotics": asymptotics,
        "novel_findings": [
            "Parity selection rule: B₄(j;i,i) = 0 when (2j-i) odd",
            "62-order suppression of j=1/2 (V = 5.95e-67)",
            "j₀ = 1 in Δl=0 for all kinetic kernel models",
            "V_j ~ j^(-2.24) power law for j >= 1",
        ],
        "validation_status": {
            "precision_robustness": "PASSED (53-512 bit convergence, Section 9)",
            "truncation_independence": "PARTIAL (quadrature converged; Δl=0 only)",
            "normalization_alignment": "NEEDS AUDIT (Speziale 2017 Eq. 44 conventions)",
            "independent_implementation": "NOT DONE (sl2cfoam-next cross-check recommended)",
            "analytic_consistency": "PASSED (symbolic parity + γ scan, Sections 10-11)",
        },
        "provenance": {
            "gamma_immirzi": 0.237532957,
            "gamma_source": "isolated horizon entropy (Meissner 2004)",
            "precision_bits": 128,
            "quadrature_method": "tanh-sinh",
            "quadrature_r_max": 20,
            "truncation": "Delta_l = 0",
            "cg_source": "sympy.physics.wigner.clebsch_gordan (exact rational)",
        },
        "references": [
            "Speziale 2017 arXiv:1609.01632",
            "Donà & Frisoni 2022 arXiv:2202.04360",
            "Gielen 2016 arXiv:1604.06023",
        ],
    }

    save_json("eprl-booster.json", result)


# =====================================================================
# MAIN
# =====================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("BRT Results Export Pipeline")
    print("=" * 60)

    export_mcmc_summary()
    export_constraint_contours()
    export_tov_curves()
    export_sparc_fits()
    export_lattice_qcd()
    export_atomic_comparison()
    export_eprl_booster()

    print("\n" + "=" * 60)
    print("All JSON files written to:")
    print("  Frontend:  src/data/python-results/")
    print("  Uploadable: public/results/")
    print("=" * 60)
