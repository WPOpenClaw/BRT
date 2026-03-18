#!/usr/bin/env python3
"""
gap7_pantheon_full.py — BRT MCMC with full Pantheon+ 1701×1701 covariance

Upgrades gap6_emcee.py from 20 binned diagonal points to the full
1580 non-calibrator SNe Ia with the complete stat+sys covariance matrix.

Data files (already in repo):
  Pantheon+SH0ES.dat              — 1701 SNe with zHD, m_b_corr, etc.
  Pantheon+SH0ES_STAT+SYS.cov.gz — 1701×1701 covariance matrix (gzip compressed)
  Auto-decompresses on first run if .cov not found.

Combined dataset: 30 CC H(z) + 7 DESI DR2 BAO + 1580 Pantheon+ SNe
                = 1617 data points total

M_B marginalized analytically using full covariance.
"""

import numpy as np
from scipy.integrate import quad
import time
import sys
import os
import gzip
import shutil

try:
    import emcee
    HAS_EMCEE = True
except ImportError:
    HAS_EMCEE = False

# ── JAX GPU acceleration (optional) ──────────────────────────────────
# Control via:  --no-jax flag  |  BRT_CUDA=0 (force CPU)  |  BRT_CUDA=1 (force GPU)
_brt_cuda_env = os.environ.get("BRT_CUDA")
if '--no-jax' in sys.argv or _brt_cuda_env == "0":
    HAS_JAX = False
    _JAX_BACKEND = None
else:
    try:
        import jax
        import jax.numpy as jnp
        from jax import jit, vmap
        _jax_devices = jax.devices()
        HAS_JAX = True
        _JAX_BACKEND = _jax_devices[0].platform  # 'gpu' or 'cpu'
        jax.config.update("jax_enable_x64", True)  # 64-bit for scientific precision
    except ImportError:
        HAS_JAX = False
        _JAX_BACKEND = None

# ── Cosmological parameters (from Truth Library / Planck 2018) ────────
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

def mu_model(z, alpha, beta):
    dm = D_M(z, alpha, beta)
    dl = (1.0 + z) * dm
    return 5.0 * np.log10(dl) + 25.0


# ── JAX-accelerated vectorised distance integrals ────────────────────
if HAS_JAX:
    # Gauss-Legendre nodes/weights (96-point, sufficient for ~1e-14 accuracy)
    _gl_nodes, _gl_weights = np.polynomial.legendre.leggauss(96)
    _gl_nodes_j = jnp.array(_gl_nodes, dtype=jnp.float64)
    _gl_weights_j = jnp.array(_gl_weights, dtype=jnp.float64)

    @jit
    def _integrand_jax(zp, alpha, beta):
        """c / H_BRT(z) on GPU."""
        ez = jnp.sqrt(Om * (1 + zp)**3 + OL)
        ds = alpha * zp / (1 + beta * zp)
        h = H0 * ez * jnp.sqrt(1 - ds**2)
        return c_kms / h

    @jit
    def _D_M_single_jax(z, alpha, beta):
        """Gauss-Legendre quadrature for D_M(z) — single redshift."""
        # Map [-1, 1] -> [0, z]
        mid = z / 2.0
        zp = mid * _gl_nodes_j + mid
        vals = vmap(lambda node: _integrand_jax(node, alpha, beta))(zp)
        return mid * jnp.dot(_gl_weights_j, vals)

    @jit
    def _D_M_batch_jax(z_arr, alpha, beta):
        """Vectorised D_M for entire redshift array — single GPU kernel."""
        return vmap(lambda z: _D_M_single_jax(z, alpha, beta))(z_arr)

    @jit
    def _mu_batch_jax(z_arr, alpha, beta):
        """Vectorised distance modulus for all SNe at once."""
        dm = _D_M_batch_jax(z_arr, alpha, beta)
        dl = (1 + z_arr) * dm
        return 5.0 * jnp.log10(dl) + 25.0

    @jit
    def _H_BRT_batch_jax(z_arr, alpha, beta):
        """Vectorised H(z) for CC data."""
        ez = jnp.sqrt(Om * (1 + z_arr)**3 + OL)
        ds = alpha * z_arr / (1 + beta * z_arr)
        return H0 * ez * jnp.sqrt(1 - ds**2)


# ── Load Pantheon+ data and covariance ────────────────────────────────
def load_pantheon_data():
    """Load Pantheon+SH0ES.dat, select non-calibrator SNe with z > 0.01."""
    print("  Loading Pantheon+SH0ES.dat...")
    data = np.genfromtxt("data/external/Pantheon+SH0ES.dat", names=True, dtype=None,
                         encoding='utf-8', deletechars='')
    # Select non-calibrator SNe with z > 0.01
    mask = (data['IS_CALIBRATOR'] == 0) & (data['zHD'] > 0.01)
    z = data['zHD'][mask].astype(float)
    mb = data['m_b_corr'][mask].astype(float)
    indices = np.where(mask)[0]
    print("    Selected {} non-calibrator SNe (z > 0.01)".format(len(z)))
    print("    Redshift range: {:.4f} to {:.4f}".format(z.min(), z.max()))
    return z, mb, indices

def load_covariance(indices, n_total=1701):
    """Load full covariance and extract sub-matrix for selected SNe.

    Automatically decompresses from .gz if the uncompressed file is missing.
    """
    cov_file = "data/external/Pantheon+SH0ES_STAT+SYS.cov"
    cov_gz = cov_file + ".gz"

    # Auto-decompress if needed
    if not os.path.exists(cov_file) or os.path.getsize(cov_file) == 0:
        if os.path.exists(cov_gz):
            print("  Decompressing {} → {} ...".format(cov_gz, cov_file))
            with gzip.open(cov_gz, 'rb') as f_in:
                with open(cov_file, 'wb') as f_out:
                    shutil.copyfileobj(f_in, f_out)
            print("    Done ({:.1f} MB)".format(os.path.getsize(cov_file) / 1e6))
        else:
            print("  ERROR: Neither {} nor {} found.".format(cov_file, cov_gz))
            print("  Download from: github.com/PantheonPlusSH0ES/DataRelease")
            sys.exit(1)

    print("  Loading {} ({:.0f} MB)...".format(cov_file, os.path.getsize(cov_file) / 1e6))
    t0 = time.time()
    # First line is dimension, rest is the flattened matrix
    with open(cov_file, 'r') as f:
        n = int(f.readline().strip())
        assert n == n_total, "Expected {}, got {}".format(n_total, n)
        vals = np.fromfile(f, sep=' ', count=n*n)
    C_full = vals.reshape(n, n)
    dt = time.time() - t0
    print("    Loaded {}x{} matrix in {:.1f}s".format(n, n, dt))

    # Extract sub-matrix
    C_sub = C_full[np.ix_(indices, indices)]
    # Symmetrize (tiny asymmetry from text formatting)
    C_sub = 0.5 * (C_sub + C_sub.T)
    n_sub = len(indices)
    print("    Extracted {}x{} sub-matrix".format(n_sub, n_sub))

    # Verify positive definite via Cholesky
    try:
        _L = np.linalg.cholesky(C_sub)
        print("    Cholesky decomposition: OK (positive definite)")
    except np.linalg.LinAlgError:
        print("    WARNING: Matrix not positive definite, adding regularization")
        C_sub += 1e-10 * np.eye(n_sub)
        _L = np.linalg.cholesky(C_sub)

    return C_sub

def precompute_inverse(C):
    """Compute and cache the inverse covariance matrix."""
    print("  Computing matrix inverse...")
    t0 = time.time()
    C_inv = np.linalg.inv(C)
    dt = time.time() - t0
    print("    Inverted in {:.2f}s".format(dt))
    return C_inv


# ── CC and DESI data (same as gap6) ──────────────────────────────────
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


# ── Likelihood functions ──────────────────────────────────────────────
# These will be set after data loading
_pantheon_z = None
_pantheon_mb = None
_C_inv = None
_ones_vec = None
_C_inv_ones = None
_ones_C_inv_ones = None

def init_pantheon_likelihood(z, mb, C_inv):
    """Pre-compute constants for fast Pantheon+ likelihood evaluation."""
    global _pantheon_z, _pantheon_mb, _C_inv, _ones_vec
    global _C_inv_ones, _ones_C_inv_ones
    global _pantheon_z_jax, _pantheon_mb_jax, _C_inv_jax, _C_inv_ones_jax
    _pantheon_z = z
    _pantheon_mb = mb
    _C_inv = C_inv
    _ones_vec = np.ones(len(z))
    _C_inv_ones = C_inv @ _ones_vec
    _ones_C_inv_ones = _ones_vec @ _C_inv_ones

    # Pre-load JAX arrays on GPU if available
    if HAS_JAX:
        _pantheon_z_jax = jnp.array(z, dtype=jnp.float64)
        _pantheon_mb_jax = jnp.array(mb, dtype=jnp.float64)
        _C_inv_jax = jnp.array(C_inv, dtype=jnp.float64)
        _C_inv_ones_jax = jnp.array(_C_inv_ones, dtype=jnp.float64)

def chi2_pantheon_full(alpha, beta):
    """Full Pantheon+ χ² with covariance and analytic M_B marginalization.

    χ² = Δᵀ C⁻¹ Δ - (1ᵀ C⁻¹ Δ)² / (1ᵀ C⁻¹ 1)
    where Δ = m_b - μ_model(z) and 1 is a vector of ones.

    Uses JAX GPU vectorisation when available (1580 integrals in one kernel).
    Falls back to scipy.integrate.quad loop on CPU.
    """
    if HAS_JAX:
        mu_pred = _mu_batch_jax(_pantheon_z_jax, alpha, beta)
        delta = _pantheon_mb_jax - mu_pred
        A = float(delta @ (_C_inv_jax @ delta))
        B = float(_C_inv_ones_jax @ delta)
    else:
        mu_pred = np.array([mu_model(z, alpha, beta) for z in _pantheon_z])
        delta = _pantheon_mb - mu_pred
        A = delta @ (_C_inv @ delta)
        B = _C_inv_ones @ delta

    C = _ones_C_inv_ones
    return A - B**2 / C

def chi2_cc(alpha, beta):
    z, H_obs, sigma = cc_data.T
    if HAS_JAX:
        H_pred = np.asarray(_H_BRT_batch_jax(jnp.array(z), alpha, beta))
    else:
        H_pred = np.array([H_BRT(zi, alpha, beta) for zi in z])
    return np.sum(((H_pred - H_obs) / sigma)**2)

def chi2_desi(alpha, beta):
    chi2 = 0.0
    for d in desi_dr2:
        z = d["z"]
        if d["type"] == "iso":
            if HAS_JAX:
                dv_dm = float(_D_M_single_jax(z, alpha, beta))
                dv_dh = D_H(z, alpha, beta)
                dv_pred = (z * dv_dm**2 * dv_dh)**(1.0 / 3.0) / rd_fid
            else:
                dv_pred = D_V(z, alpha, beta) / rd_fid
            chi2 += ((dv_pred - d["DV_rd"]) / d["DV_rd_err"])**2
        else:
            if HAS_JAX:
                dm_pred = float(_D_M_single_jax(z, alpha, beta)) / rd_fid
            else:
                dm_pred = D_M(z, alpha, beta) / rd_fid
            dh_pred = D_H(z, alpha, beta) / rd_fid
            dx = (dm_pred - d["DM_rd"]) / d["DM_rd_err"]
            dy = (dh_pred - d["DH_rd"]) / d["DH_rd_err"]
            r = d["r_MH"]
            chi2 += (dx**2 + dy**2 - 2*r*dx*dy) / (1 - r**2)
    return chi2

def chi2_total(alpha, beta):
    return chi2_cc(alpha, beta) + chi2_desi(alpha, beta) + chi2_pantheon_full(alpha, beta)


# ── Priors and posterior ──────────────────────────────────────────────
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

def log_likelihood(theta):
    alpha, beta = theta
    try:
        chi2 = chi2_total(alpha, beta)
        if not np.isfinite(chi2):
            return -np.inf
        return -0.5 * chi2
    except Exception:
        return -np.inf

def log_posterior(theta, use_jwst=False):
    lp = log_prior_jwst(theta) if use_jwst else log_prior(theta)
    if not np.isfinite(lp):
        return -np.inf
    return lp + log_likelihood(theta)


# ── Main ──────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("=" * 70)
    print("BRT MCMC — Full Pantheon+ Covariance (1580 SNe + CC + DESI)")
    print("=" * 70)

    if HAS_JAX:
        print("  JAX {} | Backend: {} | Device: {}".format(
            jax.__version__, _JAX_BACKEND, jax.devices()[0]))
        print("  GPU-accelerated distance integrals ENABLED")
        # Warm up JIT compilation
        print("  Warming up JIT...", end=" ", flush=True)
        _ = _mu_batch_jax(jnp.array([0.1, 0.5, 1.0]), 0.03, 0.5).block_until_ready()
        print("done.")
    else:
        if '--no-jax' in sys.argv:
            print("  JAX disabled (--no-jax flag) — using scipy CPU")
        else:
            print("  JAX not available — using scipy CPU (install jax[cuda12] for ~3-5x speedup)")

    # Load data
    print("\n[0] Loading data...")
    pz, pmb, pidx = load_pantheon_data()
    C = load_covariance(pidx)
    C_inv = precompute_inverse(C)
    init_pantheon_likelihood(pz, pmb, C_inv)
    n_sn = len(pz)

    # Fiducial check
    print("\n[1] Fiducial comparison...")
    a_lcdm, b_lcdm = 1e-8, 0.5
    a_fid, b_fid = 0.03, 0.5

    print("  Computing ΛCDM χ² ({} SN evaluations)...".format(n_sn))
    t0 = time.time()
    chi2_cc_l = chi2_cc(a_lcdm, b_lcdm)
    chi2_d_l = chi2_desi(a_lcdm, b_lcdm)
    chi2_p_l = chi2_pantheon_full(a_lcdm, b_lcdm)
    chi2_lcdm = chi2_cc_l + chi2_d_l + chi2_p_l
    dt = time.time() - t0
    print("    Done in {:.1f}s".format(dt))

    print("  Computing BRT fiducial χ²...")
    chi2_cc_f = chi2_cc(a_fid, b_fid)
    chi2_d_f = chi2_desi(a_fid, b_fid)
    chi2_p_f = chi2_pantheon_full(a_fid, b_fid)
    chi2_fid = chi2_cc_f + chi2_d_f + chi2_p_f

    print("\n  Data: 30 CC + 7 DESI DR2 + {} Pantheon+ SNe = {} points".format(
        n_sn, 30 + 7 + n_sn))
    print("  Full {}×{} stat+sys covariance matrix used".format(n_sn, n_sn))
    print("\n  {:18s} {:>10s} {:>10s} {:>12s}".format(
        "", "CC (30)", "DESI (7)", "P+ ({})".format(n_sn)))
    print("  {:18s} {:10.2f} {:10.2f} {:12.2f}".format(
        "ΛCDM χ²:", chi2_cc_l, chi2_d_l, chi2_p_l))
    print("  {:18s} {:10.2f} {:10.2f} {:12.2f}".format(
        "BRT χ²:", chi2_cc_f, chi2_d_f, chi2_p_f))
    print("\n  ΛCDM total χ²:  {:.2f}".format(chi2_lcdm))
    print("  BRT  total χ²:  {:.2f}".format(chi2_fid))
    print("  Δχ² (BRT−ΛCDM): {:+.3f}".format(chi2_fid - chi2_lcdm))
    print("  Time per likelihood eval: ~{:.1f}s".format(dt))

    # Estimate MCMC feasibility
    est_time_per_step = dt * 2  # 2 evals per walker per step roughly
    nwalkers = 16
    nsteps = 200
    burnin = 50
    est_total = est_time_per_step * nwalkers * nsteps / 60.0

    print("\n  Estimated MCMC time: {:.0f} min for {} walkers × {} steps".format(
        est_total, nwalkers, nsteps))

    if est_total > 30:
        print("  WARNING: MCMC would take >{:.0f} min. Running reduced chain.".format(est_total))
        nsteps = max(100, int(10 * 60 / (est_time_per_step * nwalkers)))
        burnin = nsteps // 4
        print("  Adjusted: {} steps, {} burn-in".format(nsteps, burnin))

    # MCMC
    use_jwst = True
    ndim = 2
    theta0 = np.array([0.03, 0.5])

    print("\n[2] Running MCMC ({} walkers, {} steps, {} burn-in)...".format(
        nwalkers, nsteps, burnin))
    print("  JWST prior: ON")
    sys.stdout.flush()

    if HAS_EMCEE:
        import gc
        pos = theta0 + 1e-3 * np.random.randn(nwalkers, ndim)
        sampler = emcee.EnsembleSampler(
            nwalkers, ndim,
            lambda theta: log_posterior(theta, use_jwst=use_jwst)
        )
        t0 = time.time()
        # Run in chunks to allow GPU memory cleanup between batches
        chunk_size = 25
        steps_done = 0
        while steps_done < nsteps:
            this_chunk = min(chunk_size, nsteps - steps_done)
            pos = sampler.run_mcmc(pos, this_chunk, progress=True)
            steps_done += this_chunk
            # Clear JAX caches and force GC to prevent GPU memory fragmentation
            if HAS_JAX:
                jax.clear_caches()
            gc.collect()
            print("    [{}/{}] steps done, {:.1f} min elapsed".format(
                steps_done, nsteps, (time.time() - t0) / 60), flush=True)
        mcmc_time = time.time() - t0

        samples = sampler.get_chain(discard=burnin, flat=True)
        log_prob = sampler.get_log_prob(discard=burnin, flat=True)
        print("\n  MCMC completed in {:.1f} min".format(mcmc_time / 60))
        print("  Acceptance fraction: {:.1%}".format(
            np.mean(sampler.acceptance_fraction)))
    else:
        print("  ERROR: emcee required for this analysis.")
        sys.exit(1)

    # Results
    print("\n[3] Posterior statistics:")
    alpha_s = samples[:, 0]
    beta_s = samples[:, 1]

    a_med = np.median(alpha_s)
    a_lo, a_hi = np.percentile(alpha_s, [16, 84])
    b_med = np.median(beta_s)
    b_lo, b_hi = np.percentile(beta_s, [16, 84])

    print("  α = {:.4f} [{:.4f}, {:.4f}] (68% CI)".format(a_med, a_lo, a_hi))
    print("  β = {:.3f} [{:.3f}, {:.3f}] (68% CI)".format(b_med, b_lo, b_hi))

    a_95lo, a_95hi = np.percentile(alpha_s, [2.5, 97.5])
    b_95lo, b_95hi = np.percentile(beta_s, [2.5, 97.5])
    print("  95% CI: α ∈ [{:.4f}, {:.4f}], β ∈ [{:.3f}, {:.3f}]".format(
        a_95lo, a_95hi, b_95lo, b_95hi))

    corr = np.corrcoef(alpha_s, beta_s)[0, 1]
    print("  corr(α, β) = {:.3f}".format(corr))

    # Best fit
    best_idx = np.argmax(log_prob)
    a_best = samples[best_idx, 0]
    b_best = samples[best_idx, 1]
    chi2_best = chi2_total(a_best, b_best)
    chi2_best_cc = chi2_cc(a_best, b_best)
    chi2_best_d = chi2_desi(a_best, b_best)
    chi2_best_p = chi2_pantheon_full(a_best, b_best)

    print("\n  Best-fit: α = {:.4f}, β = {:.3f}".format(a_best, b_best))
    print("  Best-fit χ² = {:.2f} (CC: {:.2f}, DESI: {:.2f}, P+: {:.2f})".format(
        chi2_best, chi2_best_cc, chi2_best_d, chi2_best_p))
    print("  Δχ² (BRT−ΛCDM) at best fit: {:+.3f}".format(chi2_best - chi2_lcdm))

    # Derived
    ds12 = deltaS(12.0, a_med, b_med)
    sat = a_med / b_med
    print("\n  Derived (at median):")
    print("    ΔS(z=12) = {:.4f}".format(ds12))
    print("    α/β = {:.4f}".format(sat))

    # Reduced chi2
    n_data = 30 + 7 + n_sn  # CC + DESI + Pantheon+
    n_par = 2  # α, β (M_B marginalized out)
    dof = n_data - n_par - 1  # -1 for marginalized M_B
    chi2_red = chi2_best / dof
    print("\n  Reduced χ²: {:.4f} ({} dof)".format(chi2_red, dof))

    # Comparison with binned result
    print("\n[4] Comparison with gap6 (20-bin diagonal):")
    print("  gap6 result: α=0.057, β=1.06, Δχ²=+0.40 (57 points, diagonal)")
    print("  gap7 result: α={:.4f}, β={:.3f}, Δχ²={:+.3f} ({} points, full cov)".format(
        a_med, b_med, chi2_best - chi2_lcdm, n_data))

    # PASS/FAIL
    dchi2 = chi2_fid - chi2_lcdm
    print("\n" + "=" * 70)
    if abs(dchi2) < 6.18:  # 95% CL for 2 dof
        print("RESULT: PASS — BRT consistent with ΛCDM (Δχ² = {:+.3f} < 6.18)".format(dchi2))
    else:
        print("RESULT: FAIL — BRT excluded at 95% CL (Δχ² = {:+.3f} > 6.18)".format(dchi2))
    print("=" * 70)

    # ── JSON Export ──
    import json
    from pathlib import Path
    ROOT = Path(__file__).resolve().parent
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output = {
        "script": "gap7_pantheon_full.py",
        "domain": "cosmology",
        "status": "derived",
        "posterior": {
            "alpha_median": float(a_med),
            "alpha_lo_68": float(a_lo),
            "alpha_hi_68": float(a_hi),
            "beta_median": float(b_med),
            "beta_lo_68": float(b_lo),
            "beta_hi_68": float(b_hi),
            "alpha_lo_95": float(a_95lo),
            "alpha_hi_95": float(a_95hi),
            "beta_lo_95": float(b_95lo),
            "beta_hi_95": float(b_95hi),
        },
        "best_fit": {
            "alpha": float(a_best),
            "beta": float(b_best),
            "chi2": float(chi2_best),
        },
        "chi2_lcdm": float(chi2_lcdm),
        "delta_chi2": float(chi2_best - chi2_lcdm),
        "n_data": int(n_data),
        "dof": int(dof),
        "chi2_reduced": float(chi2_red),
        "derived": {
            "deltaS_z12": float(ds12),
            "saturation": float(sat),
        },
    }
    out_path = RESULTS_DIR / "gap7_pantheon_full.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)
    print(f"\n  Results -> {out_path}")
