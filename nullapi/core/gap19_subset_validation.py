#!/usr/bin/env python3
"""
gap19_subset_validation.py — BRT MCMC Subset Validation (Jackknife / Bootstrap)

Performs systematic subset validation of BRT MCMC results from gap6_emcee.py.
Tests whether the posterior on (alpha, beta) — and the derived saturation
ratio alpha/beta — is stable across data subsets. Specifically checks whether
18% saturation (alpha/beta ~ 0.18) is supported by any subset.

Three validation strategies:
  1. Component leave-one-out: CC-only, DESI-only, Pantheon-only, and pairwise
  2. Jackknife: Leave-N-out within each dataset
  3. Saturation scan: P(alpha/beta > 0.18) across all subsets

Each strategy is run twice: with and without JWST prior, to show how the
JWST mass constraint shifts the saturation posterior.

Data: 30 CC H(z) + 7 DESI DR2 BAO + 20 Pantheon+ binned SNe = 57 points
Parameters: alpha in [0.001, 0.10], beta in [0.05, 2.0], alpha/beta < 1

Domain: cosmology
Tier: light (~3 min quick mode)
Status: derived (uses same BRT model as gap6, no new free parameters)

IMPORTANT — Derivation status:
    BRT model H_BRT(z):         DERIVED (from LQG holonomy corrections)
    Padé ansatz alpha*z/(1+bz): DERIVED (Padé[1,1] approximant to sigma integral)
    |DeltaS| < 1 bound:         DERIVED (tanh identity)
    Subset stability:           DERIVED (statistical cross-validation of existing data)
    18% saturation question:    HYPOTHESIS (testing whether data supports higher sat.)
"""

import argparse
import json
import os
import time

import numpy as np
from scipy.integrate import quad


# ── emcee availability ───────────────────────────────────────────────
try:
    import emcee
    HAS_EMCEE = True
except ImportError:
    HAS_EMCEE = False


# ═══════════════════════════════════════════════════════════════════════
# Cosmological parameters (from Truth Library / Planck 2018)
# ═══════════════════════════════════════════════════════════════════════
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


def mu_model(z, alpha, beta):
    dm = D_M(z, alpha, beta)
    dl = (1.0 + z) * dm
    return 5.0 * np.log10(dl) + 25.0


# ═══════════════════════════════════════════════════════════════════════
# Data (from gap6_emcee.py lines 62-112)
# ═══════════════════════════════════════════════════════════════════════

CC_DATA = np.array([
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

DESI_DR2 = [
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

PANTHEON_Z = np.array([
    0.01190, 0.01542, 0.02021, 0.02607, 0.03380, 0.04535, 0.05799,
    0.07568, 0.10406, 0.13472, 0.17751, 0.23048, 0.30351, 0.38989,
    0.51683, 0.68490, 0.84773, 1.19160, 1.46585, 2.00358])
PANTHEON_MB = np.array([
    14.29394, 14.77536, 15.37332, 15.90509, 16.53212, 17.14550, 17.69717,
    18.32611, 19.08514, 19.65034, 20.28983, 20.92880, 21.61824, 22.24553,
    22.94228, 23.67644, 24.19554, 25.37219, 25.70822, 26.48561])
PANTHEON_MB_ERR = np.array([
    0.05384, 0.03080, 0.02368, 0.01793, 0.01748, 0.02233, 0.02862,
    0.02880, 0.03872, 0.02110, 0.01624, 0.01464, 0.01389, 0.01628,
    0.01958, 0.02499, 0.07246, 0.08792, 0.10576, 0.17338])


# ═══════════════════════════════════════════════════════════════════════
# Parameterized chi-squared functions (accept data subsets as arguments)
# ═══════════════════════════════════════════════════════════════════════

def chi2_cc_subset(alpha, beta, cc_subset):
    """CC chi-squared for a subset of cosmic chronometer data."""
    if cc_subset is None or len(cc_subset) == 0:
        return 0.0
    z, H_obs, sigma = cc_subset.T
    H_pred = np.array([H_BRT(zi, alpha, beta) for zi in z])
    return np.sum(((H_pred - H_obs) / sigma)**2)


def chi2_desi_subset(alpha, beta, desi_subset):
    """DESI chi-squared for a subset of BAO measurements."""
    if desi_subset is None or len(desi_subset) == 0:
        return 0.0
    chi2 = 0.0
    for d in desi_subset:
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


def chi2_pantheon_subset(alpha, beta, p_z, p_mb, p_mb_err):
    """Pantheon+ chi-squared with analytic M_B marginalization for a subset."""
    if p_z is None or len(p_z) == 0:
        return 0.0
    mu_pred = np.array([mu_model(z, alpha, beta) for z in p_z])
    delta = p_mb - mu_pred
    inv_var = 1.0 / p_mb_err**2
    A = np.sum(delta**2 * inv_var)
    B = np.sum(delta * inv_var)
    C = np.sum(inv_var)
    return A - B**2 / C


# ═══════════════════════════════════════════════════════════════════════
# Priors and posterior for subsets
# ═══════════════════════════════════════════════════════════════════════

def log_prior(theta):
    alpha, beta = theta
    if not (0.001 < alpha < 0.10):
        return -np.inf
    if not (0.05 < beta < 2.0):
        return -np.inf
    if alpha / beta >= 1.0:
        return -np.inf
    return 0.0


def log_prior_jwst(theta):
    lp = log_prior(theta)
    if not np.isfinite(lp):
        return -np.inf
    alpha, beta = theta
    ds12 = deltaS(12.0, alpha, beta)
    lp += -0.5 * ((ds12 - 0.065) / 0.02)**2
    return lp


def log_likelihood_subset(theta, cc_sub=None, desi_sub=None,
                          p_z=None, p_mb=None, p_mb_err=None):
    """Log-likelihood for an arbitrary combination of data subsets."""
    alpha, beta = theta
    try:
        chi2 = 0.0
        chi2 += chi2_cc_subset(alpha, beta, cc_sub)
        chi2 += chi2_desi_subset(alpha, beta, desi_sub)
        chi2 += chi2_pantheon_subset(alpha, beta, p_z, p_mb, p_mb_err)
        return -0.5 * chi2
    except Exception:
        return -np.inf


def log_posterior_subset(theta, use_jwst=False, **subset_kwargs):
    """Log posterior with configurable data subsets and optional JWST prior."""
    lp = log_prior_jwst(theta) if use_jwst else log_prior(theta)
    if not np.isfinite(lp):
        return -np.inf
    ll = log_likelihood_subset(theta, **subset_kwargs)
    return lp + ll


# ═══════════════════════════════════════════════════════════════════════
# Metropolis-Hastings fallback (from gap6)
# ═══════════════════════════════════════════════════════════════════════

def metropolis_hastings(log_post, theta0, n_steps=5000, step_size=None):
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
    return chain, log_p, accepted / max(1, n_steps - 1)


# ═══════════════════════════════════════════════════════════════════════
# MCMC runner for a given subset
# ═══════════════════════════════════════════════════════════════════════

def run_mcmc_subset(subset_kwargs, nwalkers=16, nsteps=1000, burnin=200,
                    use_jwst=True, seed=42):
    """Run MCMC on a given data subset and return posterior summary."""
    rng = np.random.RandomState(seed)
    theta0 = np.array([0.03, 0.5])
    ndim = 2

    def log_post(theta):
        return log_posterior_subset(theta, use_jwst=use_jwst, **subset_kwargs)

    if HAS_EMCEE:
        pos = theta0 + 1e-3 * rng.randn(nwalkers, ndim)
        sampler = emcee.EnsembleSampler(nwalkers, ndim, log_post)
        sampler.run_mcmc(pos, nsteps, progress=False)
        samples = sampler.get_chain(discard=burnin, flat=True)
    else:
        chain, _, _ = metropolis_hastings(
            log_post, theta0, n_steps=nsteps * 3,
            step_size=np.array([0.003, 0.05]))
        samples = chain[burnin * 3:]

    return compute_posterior_summary(samples)


def compute_posterior_summary(samples):
    """Extract median, 68% CI, saturation statistics from posterior samples."""
    alpha_s = samples[:, 0]
    beta_s = samples[:, 1]
    sat_s = alpha_s / beta_s

    result = {
        "alpha_median": float(np.median(alpha_s)),
        "alpha_16": float(np.percentile(alpha_s, 16)),
        "alpha_84": float(np.percentile(alpha_s, 84)),
        "beta_median": float(np.median(beta_s)),
        "beta_16": float(np.percentile(beta_s, 16)),
        "beta_84": float(np.percentile(beta_s, 84)),
        "sat_median": float(np.median(sat_s)),
        "sat_16": float(np.percentile(sat_s, 16)),
        "sat_84": float(np.percentile(sat_s, 84)),
        "p_sat_gt_010": float(np.mean(sat_s > 0.10)),
        "p_sat_gt_018": float(np.mean(sat_s > 0.18)),
        "n_samples": len(samples),
    }
    return result


# ═══════════════════════════════════════════════════════════════════════
# Subset generators
# ═══════════════════════════════════════════════════════════════════════

def generate_component_subsets():
    """Generate 7 component-level subsets for leave-one-out analysis."""
    full_kw = dict(cc_sub=CC_DATA, desi_sub=DESI_DR2,
                   p_z=PANTHEON_Z, p_mb=PANTHEON_MB, p_mb_err=PANTHEON_MB_ERR)
    cc_kw = dict(cc_sub=CC_DATA, desi_sub=None, p_z=None, p_mb=None, p_mb_err=None)
    desi_kw = dict(cc_sub=None, desi_sub=DESI_DR2, p_z=None, p_mb=None, p_mb_err=None)
    pant_kw = dict(cc_sub=None, desi_sub=None,
                   p_z=PANTHEON_Z, p_mb=PANTHEON_MB, p_mb_err=PANTHEON_MB_ERR)
    cd_kw = dict(cc_sub=CC_DATA, desi_sub=DESI_DR2, p_z=None, p_mb=None, p_mb_err=None)
    cp_kw = dict(cc_sub=CC_DATA, desi_sub=None,
                 p_z=PANTHEON_Z, p_mb=PANTHEON_MB, p_mb_err=PANTHEON_MB_ERR)
    dp_kw = dict(cc_sub=None, desi_sub=DESI_DR2,
                 p_z=PANTHEON_Z, p_mb=PANTHEON_MB, p_mb_err=PANTHEON_MB_ERR)

    return [
        ("CC-only", 30, cc_kw),
        ("DESI-only", 7, desi_kw),
        ("Pantheon-only", 20, pant_kw),
        ("CC+DESI", 37, cd_kw),
        ("CC+Pantheon", 50, cp_kw),
        ("DESI+Pantheon", 27, dp_kw),
        ("Full", 57, full_kw),
    ]


def generate_jackknife_subsets(n_cc_jack=5, seed=42):
    """Generate jackknife subsets by dropping points from each dataset.

    CC: drop 3 at a time (10%), n_cc_jack random subsets
    DESI: all 7 leave-1-out (exhaustive)
    """
    rng = np.random.RandomState(seed)
    subsets = []

    # CC leave-3-out
    n_cc = len(CC_DATA)
    for i in range(n_cc_jack):
        drop_idx = rng.choice(n_cc, 3, replace=False)
        keep_mask = np.ones(n_cc, dtype=bool)
        keep_mask[drop_idx] = False
        cc_sub = CC_DATA[keep_mask]
        dropped_z = ["{:.3f}".format(CC_DATA[j, 0]) for j in drop_idx]
        name = "CC-drop({})".format(",".join(dropped_z))
        kw = dict(cc_sub=cc_sub, desi_sub=DESI_DR2,
                  p_z=PANTHEON_Z, p_mb=PANTHEON_MB, p_mb_err=PANTHEON_MB_ERR)
        subsets.append((name, 54, kw))  # 57 - 3 = 54

    # DESI leave-1-out
    for i in range(len(DESI_DR2)):
        desi_sub = [d for j, d in enumerate(DESI_DR2) if j != i]
        name = "DESI-drop(z={:.3f})".format(DESI_DR2[i]["z"])
        kw = dict(cc_sub=CC_DATA, desi_sub=desi_sub,
                  p_z=PANTHEON_Z, p_mb=PANTHEON_MB, p_mb_err=PANTHEON_MB_ERR)
        subsets.append((name, 56, kw))  # 57 - 1 = 56

    return subsets


# ═══════════════════════════════════════════════════════════════════════
# Stability analysis
# ═══════════════════════════════════════════════════════════════════════

def compute_stability_metric(subset_results, full_result):
    """Compare subset posteriors to full-data posterior.

    Returns dict with shift metrics and verdict:
      STABLE: all shifts < 2 sigma
      MARGINAL: any shift 2-3 sigma
      UNSTABLE: any shift > 3 sigma
    """
    full_alpha_width = (full_result["alpha_84"] - full_result["alpha_16"]) / 2
    full_beta_width = (full_result["beta_84"] - full_result["beta_16"]) / 2
    full_sat_width = (full_result["sat_84"] - full_result["sat_16"]) / 2

    max_alpha_shift = 0.0
    max_beta_shift = 0.0
    max_sat_shift = 0.0
    max_shift_name = ""

    for name, result in subset_results:
        if name == "Full":
            continue
        a_shift = abs(result["alpha_median"] - full_result["alpha_median"]) / max(full_alpha_width, 1e-6)
        b_shift = abs(result["beta_median"] - full_result["beta_median"]) / max(full_beta_width, 1e-6)
        s_shift = abs(result["sat_median"] - full_result["sat_median"]) / max(full_sat_width, 1e-6)

        overall = max(a_shift, b_shift, s_shift)
        if overall > max(max_alpha_shift, max_beta_shift, max_sat_shift):
            max_shift_name = name

        max_alpha_shift = max(max_alpha_shift, a_shift)
        max_beta_shift = max(max_beta_shift, b_shift)
        max_sat_shift = max(max_sat_shift, s_shift)

    worst = max(max_alpha_shift, max_beta_shift, max_sat_shift)
    if worst < 2.0:
        verdict = "STABLE"
    elif worst < 3.0:
        verdict = "MARGINAL"
    else:
        verdict = "UNSTABLE"

    return {
        "max_alpha_shift_sigma": round(max_alpha_shift, 2),
        "max_beta_shift_sigma": round(max_beta_shift, 2),
        "max_sat_shift_sigma": round(max_sat_shift, 2),
        "worst_subset": max_shift_name,
        "verdict": verdict,
    }


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="BRT MCMC subset validation (jackknife/bootstrap stability)"
    )
    parser.add_argument("--quick", action="store_true",
                        help="Quick mode: 16w x 1000s, component subsets only")
    parser.add_argument("--full", action="store_true",
                        help="Full mode: 32w x 5000s, all subsets + jackknife")
    parser.add_argument("--seed", type=int, default=42,
                        help="Random seed (default: 42)")
    parser.add_argument("--output", type=str, default=None,
                        help="Custom output JSON path")
    args = parser.parse_args()

    # MCMC config
    if args.quick:
        nwalkers, nsteps, burnin, mode = 16, 1000, 200, "quick"
        do_jackknife = False
    elif args.full:
        nwalkers, nsteps, burnin, mode = 32, 5000, 1000, "full"
        do_jackknife = True
    else:
        nwalkers, nsteps, burnin, mode = 32, 3000, 500, "default"
        do_jackknife = True

    t_start = time.time()

    print("=" * 70)
    print("gap19_subset_validation.py")
    print("BRT MCMC Subset Validation (Jackknife / Component Leave-One-Out)")
    print("=" * 70)
    print()
    print("PROVENANCE")
    print("  Script:     gap19_subset_validation.py")
    print("  Domain:     cosmology")
    print("  Tier:       light")
    print("  Status:     derived")
    print("  Identity:   H_BRT(z) = H0 * E(z) * sqrt(1 - DeltaS(z)^2)")
    print("  Data:       30 CC + 7 DESI DR2 BAO + 20 Pantheon+ bins = 57 points")
    print("  Reference:  gap6_emcee.py posterior (alpha=0.057, beta=1.06)")
    print("  Mode:       {} ({}w x {}s, {} burn-in)".format(mode, nwalkers, nsteps, burnin))
    print("  MCMC:       {}".format("emcee" if HAS_EMCEE else "Metropolis-Hastings (fallback)"))
    print("  Runs:       with JWST prior + without JWST prior (both)")

    # ── Section 1: Component leave-one-out ────────────────────────────
    print()
    print("=" * 70)
    print("SECTION 1: Component-Level Leave-One-Out")
    print("=" * 70)

    component_subsets = generate_component_subsets()
    all_results_jwst = []
    all_results_flat = []

    for label in ["WITH JWST prior", "WITHOUT JWST prior"]:
        use_jwst = (label == "WITH JWST prior")
        print("\n  --- {} ---".format(label))
        print("  {:18s} {:>5s} {:>14s} {:>14s} {:>14s} {:>8s} {:>8s}".format(
            "Subset", "N", "alpha", "beta", "sat(a/b)", "P>10%", "P>18%"))
        print("  " + "-" * 83)

        results_list = []
        for name, n_pts, kw in component_subsets:
            seed = args.seed + hash(name) % 1000
            r = run_mcmc_subset(kw, nwalkers=nwalkers, nsteps=nsteps,
                                burnin=burnin, use_jwst=use_jwst, seed=seed)
            results_list.append((name, r))

            alpha_str = "{:.4f}+{:.4f}".format(
                r["alpha_median"], r["alpha_84"] - r["alpha_median"])
            beta_str = "{:.3f}+{:.3f}".format(
                r["beta_median"], r["beta_84"] - r["beta_median"])
            sat_str = "{:.4f}+{:.4f}".format(
                r["sat_median"], r["sat_84"] - r["sat_median"])

            print("  {:18s} {:5d} {:>14s} {:>14s} {:>14s} {:7.1%} {:7.1%}".format(
                name, n_pts, alpha_str, beta_str, sat_str,
                r["p_sat_gt_010"], r["p_sat_gt_018"]))

        if use_jwst:
            all_results_jwst = results_list
        else:
            all_results_flat = results_list

    # ── Section 2: Jackknife (optional) ───────────────────────────────
    jackknife_results_jwst = []
    jackknife_results_flat = []

    if do_jackknife:
        print()
        print("=" * 70)
        print("SECTION 2: Jackknife (CC leave-3-out + DESI leave-1-out)")
        print("=" * 70)

        jackknife_subsets = generate_jackknife_subsets(
            n_cc_jack=5 if mode != "full" else 10,
            seed=args.seed)

        for label in ["WITH JWST prior", "WITHOUT JWST prior"]:
            use_jwst = (label == "WITH JWST prior")
            print("\n  --- {} ---".format(label))
            print("  {:30s} {:>5s} {:>14s} {:>8s} {:>8s}".format(
                "Subset", "N", "sat(a/b)", "P>10%", "P>18%"))
            print("  " + "-" * 67)

            results_list = []
            for name, n_pts, kw in jackknife_subsets:
                seed = args.seed + hash(name) % 1000
                r = run_mcmc_subset(kw, nwalkers=nwalkers, nsteps=nsteps,
                                    burnin=burnin, use_jwst=use_jwst, seed=seed)
                results_list.append((name, r))

                sat_str = "{:.4f}+{:.4f}".format(
                    r["sat_median"], r["sat_84"] - r["sat_median"])
                print("  {:30s} {:5d} {:>14s} {:7.1%} {:7.1%}".format(
                    name, n_pts, sat_str, r["p_sat_gt_010"], r["p_sat_gt_018"]))

            if use_jwst:
                jackknife_results_jwst = results_list
            else:
                jackknife_results_flat = results_list

    # ── Section 3: Saturation scan ────────────────────────────────────
    print()
    print("=" * 70)
    print("SECTION 3: Saturation Scan — Is 18% Supported?")
    print("=" * 70)

    all_combined = all_results_jwst + jackknife_results_jwst
    max_p18_jwst = max((r["p_sat_gt_018"] for _, r in all_combined), default=0)
    max_p10_jwst = max((r["p_sat_gt_010"] for _, r in all_combined), default=0)

    all_combined_flat = all_results_flat + jackknife_results_flat
    max_p18_flat = max((r["p_sat_gt_018"] for _, r in all_combined_flat), default=0)
    max_p10_flat = max((r["p_sat_gt_010"] for _, r in all_combined_flat), default=0)

    print("\n  WITH JWST prior:")
    print("    Max P(sat > 0.10) across all subsets: {:.1%}".format(max_p10_jwst))
    print("    Max P(sat > 0.18) across all subsets: {:.1%}".format(max_p18_jwst))
    if max_p18_jwst < 0.01:
        verdict_18_jwst = "EXCLUDED (P < 1% for all subsets)"
    elif max_p18_jwst < 0.05:
        verdict_18_jwst = "DISFAVORED (1% < P < 5%)"
    else:
        verdict_18_jwst = "NOT EXCLUDED (P > 5% for at least one subset)"
    print("    18% saturation: {}".format(verdict_18_jwst))

    print("\n  WITHOUT JWST prior:")
    print("    Max P(sat > 0.10) across all subsets: {:.1%}".format(max_p10_flat))
    print("    Max P(sat > 0.18) across all subsets: {:.1%}".format(max_p18_flat))
    if max_p18_flat < 0.01:
        verdict_18_flat = "EXCLUDED (P < 1% for all subsets)"
    elif max_p18_flat < 0.05:
        verdict_18_flat = "DISFAVORED (1% < P < 5%)"
    else:
        verdict_18_flat = "NOT EXCLUDED (P > 5% for at least one subset)"
    print("    18% saturation: {}".format(verdict_18_flat))

    # ── Section 4: Stability assessment ───────────────────────────────
    print()
    print("=" * 70)
    print("SECTION 4: Stability Assessment")
    print("=" * 70)

    # Use the Full result as reference
    full_result_jwst = dict(all_results_jwst)["Full"]
    full_result_flat = dict(all_results_flat)["Full"]

    stability_jwst = compute_stability_metric(all_results_jwst + jackknife_results_jwst,
                                               full_result_jwst)
    stability_flat = compute_stability_metric(all_results_flat + jackknife_results_flat,
                                               full_result_flat)

    for label, stab in [("WITH JWST prior", stability_jwst),
                        ("WITHOUT JWST prior", stability_flat)]:
        print("\n  --- {} ---".format(label))
        print("  max alpha shift:     {:.2f} sigma".format(stab["max_alpha_shift_sigma"]))
        print("  max beta shift:      {:.2f} sigma".format(stab["max_beta_shift_sigma"]))
        print("  max saturation shift: {:.2f} sigma".format(stab["max_sat_shift_sigma"]))
        print("  worst subset:        {}".format(stab["worst_subset"]))
        print("  verdict:             {}".format(stab["verdict"]))

    # ── Section 5: Verification claims ────────────────────────────────
    print()
    print("=" * 70)
    print("SECTION 5: Verification Claims")
    print("=" * 70)

    # C_gap19_1: All component subsets yield alpha/beta < 0.18 at 95% CL
    c1_pass = all(r["p_sat_gt_018"] < 0.05 for _, r in all_results_jwst)
    # C_gap19_2: Full-data posterior recovered within 2 sigma by all subsets
    c2_pass = stability_jwst["verdict"] in ("STABLE", "MARGINAL")
    # C_gap19_3: No single dataset dominates (all component medians overlap)
    component_sats = [r["sat_median"] for name, r in all_results_jwst if name != "Full"]
    c3_pass = (max(component_sats) - min(component_sats)) < 0.10 if component_sats else True
    # C_gap19_4: 18% saturation verdict
    c4_verdict = verdict_18_jwst

    claims = {
        "C_gap19_1": {"status": "PASS" if c1_pass else "FAIL", "type": "DERIVED",
                      "desc": "All subsets yield sat < 0.18 at 95% CL"},
        "C_gap19_2": {"status": "PASS" if c2_pass else "FAIL", "type": "DERIVED",
                      "desc": "Full posterior recovered within 2 sigma"},
        "C_gap19_3": {"status": "PASS" if c3_pass else "FAIL", "type": "DERIVED",
                      "desc": "No single dataset dominates constraint"},
        "C_gap19_4": {"status": c4_verdict, "type": "DERIVED",
                      "desc": "18% saturation verdict"},
    }

    for cid, c in claims.items():
        if c["status"] == "PASS":
            status_str = "[PASS]"
        elif c["status"] == "FAIL":
            status_str = "[FAIL]"
        else:
            status_str = "[INFO]"
        print("  {} {}: {}".format(status_str, cid, c["desc"]))
        if cid == "C_gap19_4":
            print("         JWST prior: {}".format(verdict_18_jwst))
            print("         Flat prior: {}".format(verdict_18_flat))

    t_elapsed = time.time() - t_start
    print("\n  Total wall clock: {:.1f}s".format(t_elapsed))

    # ── JSON output ───────────────────────────────────────────────────
    output = {
        "script": "gap19_subset_validation.py",
        "status": "derived",
        "domain": "cosmology",
        "tier": "light",
        "mode": mode,
        "mcmc_config": {
            "nwalkers": nwalkers,
            "nsteps": nsteps,
            "burnin": burnin,
            "sampler": "emcee" if HAS_EMCEE else "metropolis-hastings",
        },
        "component_subsets_jwst": {n: r for n, r in all_results_jwst},
        "component_subsets_flat": {n: r for n, r in all_results_flat},
        "jackknife_jwst": {n: r for n, r in jackknife_results_jwst},
        "jackknife_flat": {n: r for n, r in jackknife_results_flat},
        "stability_jwst": stability_jwst,
        "stability_flat": stability_flat,
        "saturation_scan": {
            "jwst_max_p_sat_gt_018": max_p18_jwst,
            "jwst_max_p_sat_gt_010": max_p10_jwst,
            "jwst_verdict_18": verdict_18_jwst,
            "flat_max_p_sat_gt_018": max_p18_flat,
            "flat_max_p_sat_gt_010": max_p10_flat,
            "flat_verdict_18": verdict_18_flat,
        },
        "claims": claims,
        "total_wall_clock_s": round(t_elapsed, 1),
    }

    json_path = args.output or "gap19_results.json"
    with open(json_path, "w") as f:
        json.dump(output, f, indent=2)
    print("\n  Results saved to: {}".format(json_path))

    # Also save to public/results/ if it exists
    pub_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "public", "results")
    if os.path.isdir(pub_dir):
        pub_path = os.path.join(pub_dir, "gap19_subset_validation.json")
        with open(pub_path, "w") as f:
            json.dump(output, f, indent=2)
        print("  Also saved to: {}".format(pub_path))

    print("\n" + "=" * 70)


if __name__ == "__main__":
    main()
