#!/usr/bin/env python3
"""
gap6_emcee.py — BRT MCMC constraint analysis with emcee

Upgrades the grid search in constraint_analysis.py to proper MCMC sampling
using the emcee affine-invariant ensemble sampler.

Data: 30 cosmic chronometer H(z) + 7 DESI DR2 BAO + 1580 Pantheon+ SNe Ia
      = 37 + 20 binned SN points = 57 data points total
Optional: JWST mass prior on ΔS(z=12) ∈ [0.03, 0.10]

Pantheon+ data: Brout et al. 2022 (ApJ 938, 110), Scolnic et al. 2022
  Public release: github.com/PantheonPlusSH0ES/DataRelease
  1580 non-calibrator SNe (z > 0.01), inverse-variance binned into 20 bins
  Absolute magnitude M_B marginalized analytically

Output: Posterior samples, credible intervals, best-fit (α, β)
"""

import numpy as np
from scipy.integrate import quad

try:
    import emcee
    HAS_EMCEE = True
except ImportError:
    HAS_EMCEE = False
    print("WARNING: emcee not installed. Install with: pip install emcee")
    print("Falling back to simple Metropolis-Hastings sampler.")

# ── Cosmological parameters (from Truth Library / Planck 2018) ────────
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import COSMO
    H0 = COSMO["H0_Planck_km_s_Mpc"]
    Om = COSMO["Omega_m"]
    OL = COSMO["Omega_Lambda"]
    c_kms = COSMO["c_km_s"]
    rd_fid = COSMO["rd_fid_Mpc"]
except ImportError:
    H0 = 67.36
    Om = 0.3153
    OL = 0.6847
    c_kms = 299792.458
    rd_fid = 147.09

# ── BRT model ─────────────────────────────────────────────────────────
def E(z):
    return np.sqrt(Om * (1 + z)**3 + OL)

def deltaS(z, alpha, beta):
    return alpha * z / (1 + beta * z)

def H_BRT(z, alpha, beta):
    ds = deltaS(z, alpha, beta)
    return H0 * E(z) * np.sqrt(1 - ds**2)

def D_M(z, alpha, beta):
    val, _ = quad(lambda zp: c_kms / H_BRT(zp, alpha, beta), 0, z, limit=200)
    return val

def D_H(z, alpha, beta):
    return c_kms / H_BRT(z, alpha, beta)

def D_V(z, alpha, beta):
    dm = D_M(z, alpha, beta)
    dh = D_H(z, alpha, beta)
    return (z * dm**2 * dh)**(1.0 / 3.0)


# ── Data ──────────────────────────────────────────────────────────────
cc_data = np.array([
    [0.070, 69.0, 19.6], [0.090, 69.0, 12.0], [0.120, 68.6, 26.2],
    [0.170, 83.0, 8.0],  [0.179, 75.0, 4.0],  [0.199, 75.0, 5.0],
    [0.200, 72.9, 29.6], [0.270, 77.0, 14.0],  [0.280, 88.8, 36.6],
    [0.352, 83.0, 14.0], [0.3802, 83.0, 13.5], [0.400, 95.0, 17.0],
    [0.4004, 77.0, 10.2],[0.4247, 87.1, 11.2], [0.4497, 92.8, 12.9],
    [0.470, 89.0, 34.0], [0.4783, 80.9, 9.0],  [0.480, 97.0, 62.0],
    [0.593, 104.0, 13.0],[0.680, 92.0, 8.0],   [0.781, 105.0, 12.0],
    [0.875, 125.0, 17.0],[0.880, 90.0, 40.0],  [0.900, 117.0, 23.0],
    [1.037, 154.0, 20.0],[1.300, 168.0, 17.0],  [1.363, 160.0, 33.6],
    [1.430, 177.0, 18.0],[1.530, 140.0, 14.0],  [1.750, 202.0, 40.0],
])

desi_dr2 = [
    {"z": 0.295, "type": "iso", "DV_rd": 7.932, "DV_rd_err": 0.098},
    {"z": 0.510, "type": "aniso", "DM_rd": 13.588, "DM_rd_err": 0.167,
     "DH_rd": 21.863, "DH_rd_err": 0.425, "r_MH": -0.459},
    {"z": 0.706, "type": "aniso", "DM_rd": 17.431, "DM_rd_err": 0.156,
     "DH_rd": 20.050, "DH_rd_err": 0.293, "r_MH": -0.421},
    {"z": 0.934, "type": "aniso", "DM_rd": 21.576, "DM_rd_err": 0.152,
     "DH_rd": 17.641, "DH_rd_err": 0.193, "r_MH": -0.416},
    {"z": 1.317, "type": "aniso", "DM_rd": 27.598, "DM_rd_err": 0.264,
     "DH_rd": 13.719, "DH_rd_err": 0.173, "r_MH": -0.375},
    {"z": 1.491, "type": "aniso", "DM_rd": 29.71, "DM_rd_err": 0.63,
     "DH_rd": 13.04, "DH_rd_err": 0.37, "r_MH": -0.193},
    {"z": 2.330, "type": "aniso", "DM_rd": 38.99, "DM_rd_err": 0.53,
     "DH_rd": 8.632, "DH_rd_err": 0.101, "r_MH": -0.431},
]

# ── Pantheon+ SN Ia binned data ──────────────────────────────────────
# Brout et al. 2022 (ApJ 938, 110), Scolnic et al. 2022
# 1580 non-calibrator SNe (z > 0.01), inverse-variance binned into 20 bins
# m_b_corr = standardized corrected apparent magnitude = μ + M_B
# M_B marginalized analytically in chi2_pantheon()
# Source: github.com/PantheonPlusSH0ES/DataRelease/Pantheon+_Data/4_DISTANCES_AND_COVAR
pantheon_z = np.array([
    0.01190, 0.01542, 0.02021, 0.02607, 0.03380, 0.04535, 0.05799,
    0.07568, 0.10406, 0.13472, 0.17751, 0.23048, 0.30351, 0.38989,
    0.51683, 0.68490, 0.84773, 1.19160, 1.46585, 2.00358])
pantheon_mb = np.array([
    14.29394, 14.77536, 15.37332, 15.90509, 16.53212, 17.14550, 17.69717,
    18.32611, 19.08514, 19.65034, 20.28983, 20.92880, 21.61824, 22.24553,
    22.94228, 23.67644, 24.19554, 25.37219, 25.70822, 26.48561])
pantheon_mb_err = np.array([
    0.05384, 0.03080, 0.02368, 0.01793, 0.01748, 0.02233, 0.02862,
    0.02880, 0.03872, 0.02110, 0.01624, 0.01464, 0.01389, 0.01628,
    0.01958, 0.02499, 0.07246, 0.08792, 0.10576, 0.17338])
pantheon_n_per_bin = np.array([
    30, 78, 94, 140, 124, 66, 38, 44, 23, 70,
    116, 172, 196, 143, 116, 94, 12, 12, 9, 3])


# ── Likelihood ────────────────────────────────────────────────────────
def mu_model(z, alpha, beta):
    """BRT distance modulus: μ = 5 log10(d_L / Mpc) + 25."""
    dm = D_M(z, alpha, beta)
    dl = (1.0 + z) * dm  # luminosity distance in Mpc
    return 5.0 * np.log10(dl) + 25.0

def chi2_pantheon(alpha, beta):
    """Pantheon+ χ² with analytic M_B marginalization.

    The observed m_b = μ + M_B, so residual Δ_i = m_b_i - μ_model(z_i).
    Marginalizing over M_B analytically:
      χ² = A - B²/C
    where A = Σ(Δ_i/σ_i)², B = Σ(Δ_i/σ_i²), C = Σ(1/σ_i²).
    """
    mu_pred = np.array([mu_model(z, alpha, beta) for z in pantheon_z])
    delta = pantheon_mb - mu_pred  # includes unknown M_B offset
    inv_var = 1.0 / pantheon_mb_err**2

    A = np.sum(delta**2 * inv_var)
    B = np.sum(delta * inv_var)
    C = np.sum(inv_var)

    return A - B**2 / C

def chi2_cc(alpha, beta):
    z, H_obs, sigma = cc_data.T
    H_pred = np.array([H_BRT(zi, alpha, beta) for zi in z])
    return np.sum(((H_pred - H_obs) / sigma)**2)

def chi2_desi(alpha, beta):
    chi2 = 0.0
    for d in desi_dr2:
        z = d["z"]
        if d["type"] == "iso":
            dv_pred = D_V(z, alpha, beta) / rd_fid
            chi2 += ((dv_pred - d["DV_rd"]) / d["DV_rd_err"])**2
        else:
            dm_pred = D_M(z, alpha, beta) / rd_fid
            dh_pred = D_H(z, alpha, beta) / rd_fid
            dx = (dm_pred - d["DM_rd"]) / d["DM_rd_err"]
            dy = (dh_pred - d["DH_rd"]) / d["DH_rd_err"]
            r = d["r_MH"]
            chi2 += (dx**2 + dy**2 - 2*r*dx*dy) / (1 - r**2)
    return chi2

def chi2_total(alpha, beta):
    return chi2_cc(alpha, beta) + chi2_desi(alpha, beta) + chi2_pantheon(alpha, beta)


# ── Priors and posterior ──────────────────────────────────────────────
def log_prior(theta):
    alpha, beta = theta
    # Flat priors
    if not (0.001 < alpha < 0.10):
        return -np.inf
    if not (0.05 < beta < 2.0):
        return -np.inf
    # Physical constraint: ΔS must stay < 1 everywhere
    # ΔS_max = α/β (saturation) < 1
    if alpha / beta >= 1.0:
        return -np.inf
    return 0.0

def log_prior_jwst(theta):
    """Prior including JWST mass constraint: ΔS(z=12) ∈ [0.03, 0.10]"""
    lp = log_prior(theta)
    if not np.isfinite(lp):
        return -np.inf
    alpha, beta = theta
    ds12 = deltaS(12.0, alpha, beta)
    # Gaussian prior: mean=0.065, sigma=0.02
    lp += -0.5 * ((ds12 - 0.065) / 0.02)**2
    return lp

def log_likelihood(theta):
    alpha, beta = theta
    try:
        chi2 = chi2_total(alpha, beta)
        return -0.5 * chi2
    except Exception:
        return -np.inf

def log_posterior(theta, use_jwst=False):
    if use_jwst:
        lp = log_prior_jwst(theta)
    else:
        lp = log_prior(theta)
    if not np.isfinite(lp):
        return -np.inf
    ll = log_likelihood(theta)
    return lp + ll


# ── Simple Metropolis-Hastings (fallback if no emcee) ─────────────────
def metropolis_hastings(log_post, theta0, n_steps=10000, step_size=None):
    """Simple MH sampler as fallback."""
    if step_size is None:
        step_size = np.array([0.005, 0.1])

    ndim = len(theta0)
    chain = np.zeros((n_steps, ndim))
    log_p = np.zeros(n_steps)

    chain[0] = theta0
    log_p[0] = log_post(theta0)
    accepted = 0

    for i in range(1, n_steps):
        proposal = chain[i-1] + step_size * np.random.randn(ndim)
        lp_new = log_post(proposal)

        if np.log(np.random.rand()) < lp_new - log_p[i-1]:
            chain[i] = proposal
            log_p[i] = lp_new
            accepted += 1
        else:
            chain[i] = chain[i-1]
            log_p[i] = log_p[i-1]

        if i % 1000 == 0:
            rate = accepted / i
            print("    Step {}/{}, acceptance rate: {:.1%}".format(i, n_steps, rate))

    return chain, log_p, accepted / n_steps


# ── Main ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 65)
    print("BRT MCMC Constraint Analysis (CC + DESI + Pantheon+)")
    print("=" * 65)

    # Fiducial check — separate χ² contributions
    a_lcdm, b_lcdm = 1e-8, 0.5
    a_fid, b_fid = 0.03, 0.5

    chi2_cc_l = chi2_cc(a_lcdm, b_lcdm)
    chi2_cc_f = chi2_cc(a_fid, b_fid)
    chi2_d_l = chi2_desi(a_lcdm, b_lcdm)
    chi2_d_f = chi2_desi(a_fid, b_fid)
    chi2_p_l = chi2_pantheon(a_lcdm, b_lcdm)
    chi2_p_f = chi2_pantheon(a_fid, b_fid)
    chi2_lcdm = chi2_cc_l + chi2_d_l + chi2_p_l
    chi2_fid = chi2_cc_f + chi2_d_f + chi2_p_f

    print("\n  Data: 30 CC + 7 DESI DR2 BAO + 20 Pantheon+ bins = 57 points")
    print("  Pantheon+ bins from 1580 SNe Ia (Brout et al. 2022)")
    print("\n  {:18s} {:>10s} {:>10s} {:>10s}".format(
        "", "CC (30)", "DESI (7)", "P+ (20)"))
    print("  {:18s} {:10.2f} {:10.2f} {:10.2f}".format(
        "ΛCDM χ²:", chi2_cc_l, chi2_d_l, chi2_p_l))
    print("  {:18s} {:10.2f} {:10.2f} {:10.2f}".format(
        "BRT χ²:", chi2_cc_f, chi2_d_f, chi2_p_f))
    print("\n  ΛCDM total χ²:  {:.2f}".format(chi2_lcdm))
    print("  BRT  total χ²:  {:.2f}".format(chi2_fid))
    print("  Δχ² (BRT−ΛCDM): {:+.3f}".format(chi2_fid - chi2_lcdm))
    print("  Threshold (68% CL, 2 dof): 2.30")

    # MCMC settings
    ndim = 2
    nwalkers = 32
    nsteps = 5000
    burnin = 1000
    theta0 = np.array([0.03, 0.5])

    use_jwst = True
    print("\n  JWST prior: {}".format("ON (Gaussian, μ=0.065, σ=0.02 on ΔS(12))" if use_jwst else "OFF"))

    if HAS_EMCEE:
        print("\n[1] Running emcee ({} walkers, {} steps, {} burn-in)...".format(
            nwalkers, nsteps, burnin))

        # Initialize walkers around fiducial
        pos = theta0 + 1e-3 * np.random.randn(nwalkers, ndim)

        sampler = emcee.EnsembleSampler(
            nwalkers, ndim,
            lambda theta: log_posterior(theta, use_jwst=use_jwst)
        )

        # Run MCMC
        import time as _t
        _mcmc_start = _t.perf_counter()
        sampler.run_mcmc(pos, nsteps, progress=True)
        _mcmc_elapsed = _t.perf_counter() - _mcmc_start
        print(f"\n[TIMER] MCMC sampling ({nwalkers}×{nsteps}): {_mcmc_elapsed:.2f}s")

        # Extract samples after burn-in
        samples = sampler.get_chain(discard=burnin, flat=True)
        log_prob = sampler.get_log_prob(discard=burnin, flat=True)

        print("  Acceptance fraction: {:.1%}".format(
            np.mean(sampler.acceptance_fraction)))

    else:
        print("\n[1] Running Metropolis-Hastings ({} steps, {} burn-in)...".format(
            nsteps * 5, burnin * 5))

        chain, log_p, acc_rate = metropolis_hastings(
            lambda theta: log_posterior(theta, use_jwst=use_jwst),
            theta0,
            n_steps=nsteps * 5,
            step_size=np.array([0.003, 0.05])
        )

        samples = chain[burnin * 5:]
        log_prob = log_p[burnin * 5:]
        print("\n  Acceptance rate: {:.1%}".format(acc_rate))

    # Results
    print("\n[2] Posterior statistics:")
    alpha_samples = samples[:, 0]
    beta_samples = samples[:, 1]

    alpha_median = np.median(alpha_samples)
    alpha_lo = np.percentile(alpha_samples, 16)
    alpha_hi = np.percentile(alpha_samples, 84)

    beta_median = np.median(beta_samples)
    beta_lo = np.percentile(beta_samples, 16)
    beta_hi = np.percentile(beta_samples, 84)

    print("  α = {:.4f} [{:.4f}, {:.4f}] (68% CI)".format(
        alpha_median, alpha_lo, alpha_hi))
    print("  β = {:.3f} [{:.3f}, {:.3f}] (68% CI)".format(
        beta_median, beta_lo, beta_hi))

    # Derived quantities
    ds12 = deltaS(12.0, alpha_median, beta_median)
    sat = alpha_median / beta_median
    print("\n  Derived quantities at median:")
    print("    ΔS(z=12) = {:.4f}".format(ds12))
    print("    α/β (saturation) = {:.4f}".format(sat))

    # Best-fit
    best_idx = np.argmax(log_prob)
    alpha_best = samples[best_idx, 0]
    beta_best = samples[best_idx, 1]
    chi2_best = chi2_total(alpha_best, beta_best)
    print("\n  Best-fit: α = {:.4f}, β = {:.3f}".format(alpha_best, beta_best))
    print("  Best-fit χ² = {:.2f} (CC: {:.2f}, DESI: {:.2f}, P+: {:.2f})".format(
        chi2_best,
        chi2_cc(alpha_best, beta_best),
        chi2_desi(alpha_best, beta_best),
        chi2_pantheon(alpha_best, beta_best)))

    # 95% credible intervals
    alpha_95lo = np.percentile(alpha_samples, 2.5)
    alpha_95hi = np.percentile(alpha_samples, 97.5)
    beta_95lo = np.percentile(beta_samples, 2.5)
    beta_95hi = np.percentile(beta_samples, 97.5)
    print("\n  95% CI:")
    print("    α ∈ [{:.4f}, {:.4f}]".format(alpha_95lo, alpha_95hi))
    print("    β ∈ [{:.3f}, {:.3f}]".format(beta_95lo, beta_95hi))

    # Correlation
    corr = np.corrcoef(alpha_samples, beta_samples)[0, 1]
    print("    corr(α, β) = {:.3f}".format(corr))

    print("\n  Total samples used: {}".format(len(samples)))
    print("  Effective sample size: ~{}".format(
        len(samples) // max(1, int(1.0 / (1.0 - abs(corr))))))

    # ── JSON Export ──
    import json
    from pathlib import Path
    ROOT = Path(__file__).resolve().parent
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output = {
        "script": "gap6_emcee.py",
        "domain": "cosmology",
        "status": "derived",
        "posterior": {
            "alpha_median": float(alpha_median),
            "alpha_lo": float(alpha_lo),
            "alpha_hi": float(alpha_hi),
            "beta_median": float(beta_median),
            "beta_lo": float(beta_lo),
            "beta_hi": float(beta_hi),
        },
        "best_fit": {
            "alpha": float(alpha_best),
            "beta": float(beta_best),
            "chi2": float(chi2_best),
        },
        "credible_95": {
            "alpha": [float(alpha_95lo), float(alpha_95hi)],
            "beta": [float(beta_95lo), float(beta_95hi)],
        },
        "correlation": float(corr),
        "derived": {
            "deltaS_z12": float(ds12),
            "saturation": float(sat),
        },
        "n_samples": len(samples),
    }
    out_path = RESULTS_DIR / "gap6_emcee.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Results -> {out_path}")
