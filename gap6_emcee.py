#!/usr/bin/env python3
"""
gap6_emcee.py — BRT MCMC constraint analysis with emcee

Upgrades the grid search in constraint_analysis.py to proper MCMC sampling
using the emcee affine-invariant ensemble sampler.

Data: 30 cosmic chronometer H(z) + 7 DESI DR2 BAO = 37 points
Optional: JWST mass prior on ΔS(z=12) ∈ [0.03, 0.10]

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

# ── Cosmological parameters (Planck 2018, fixed) ──────────────────────
H0 = 67.4          # km/s/Mpc
Om = 0.315
OL = 0.685
c_kms = 299792.458  # km/s
rd_fid = 147.09     # Mpc, Planck 2018 sound horizon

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


# ── Likelihood ────────────────────────────────────────────────────────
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
    return chi2_cc(alpha, beta) + chi2_desi(alpha, beta)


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
    print("BRT MCMC Constraint Analysis")
    print("=" * 65)

    # Fiducial check
    chi2_lcdm = chi2_total(1e-8, 0.5)
    chi2_fid = chi2_total(0.03, 0.5)
    print("\n  ΛCDM χ²:    {:.2f}".format(chi2_lcdm))
    print("  BRT χ²:     {:.2f}".format(chi2_fid))
    print("  Δχ²:        {:+.2f}".format(chi2_fid - chi2_lcdm))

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
        sampler.run_mcmc(pos, nsteps, progress=True)

        # Extract samples after burn-in
        samples = sampler.get_chain(discard=burnin, flat=True)
        log_prob = sampler.get_log_prob(discard=burnin, flat=True)

        print("\n  Acceptance fraction: {:.1%}".format(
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
    print("\n  Best-fit: α = {:.4f}, β = {:.3f}".format(alpha_best, beta_best))
    print("  Best-fit χ² = {:.2f}".format(chi2_total(alpha_best, beta_best)))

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
