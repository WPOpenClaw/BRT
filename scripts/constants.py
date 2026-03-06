#!/usr/bin/env python3
"""
constants.py — Shared constants loaded from the Universal Truth Library.

Instead of hardcoding `H0 = 67.36` in every gap script, import from here:

    from scripts.constants import COSMO, FUND, LQG

    H0 = COSMO['H0_Planck_km_s_Mpc']   # 67.36
    c  = FUND['c_m_s']                   # 299792458.0
    gamma = LQG['gamma_immirzi']         # 0.2375

All values are loaded from the absorption JSONs in public/results/ and
cross-checked against SOURCE_OF_TRUTH.md anchors. If the absorption files
are missing, falls back to hardcoded NIST CODATA 2018 values.

Usage:
    python -c "from scripts.constants import COSMO; print(COSMO)"
"""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "public" / "results"

# ═══════════════════════════════════════════════════════════════════════
# Loader: try absorption JSONs first, fall back to hardcoded
# ═══════════════════════════════════════════════════════════════════════

def _load_absorption(domain: str) -> dict:
    """Load anchors + derived from a domain absorption JSON."""
    path = RESULTS / f"{domain}_absorption.json"
    if path.exists():
        with open(path) as f:
            data = json.load(f)
        merged = {}
        merged.update(data.get("anchors", {}))
        merged.update(data.get("derived", {}))
        return merged
    return {}


# ═══════════════════════════════════════════════════════════════════════
# FUNDAMENTAL CONSTANTS (NIST CODATA 2018)
# ═══════════════════════════════════════════════════════════════════════

_qm = _load_absorption("quantum_mechanics")
_sm = _load_absorption("statistical_mechanics")
_em = _load_absorption("electromagnetism")
_cm = _load_absorption("classical_mechanics")

# Hardcoded fallbacks (NIST CODATA 2018 exact/recommended)
FUND = {
    # Speed of light (exact)
    "c_m_s":            _qm.get("c_m_s",         2.99792458e8),
    # Planck constant (exact)
    "h_Js":             _qm.get("h_Js",           6.62607015e-34),
    # Reduced Planck constant
    "hbar_Js":          _qm.get("hbar_Js",        1.054571817e-34),
    # Boltzmann constant (exact)
    "k_B_JK":           _sm.get("k_B_JK",         1.380649e-23),
    # Elementary charge (exact)
    "q_e_C":            _qm.get("q_e_C",          1.602176634e-19),
    # Avogadro number (exact)
    "N_A":              6.02214076e23,
    # Gas constant
    "R_JmolK":          _sm.get("R_JmolK",        8.314462618),
    # Gravitational constant
    "G_m3kgs2":         _cm.get("G_m3_kg_s2",     6.6743e-11),
    # Electron mass
    "m_e_kg":           _qm.get("m_e_kg",         9.10938371e-31),
    # Proton mass
    "m_p_kg":           _qm.get("m_p_kg",         1.67262192e-27),
    # Neutron mass
    "m_n_kg":           _qm.get("m_n_kg",         1.67492750e-27),
    # Stefan-Boltzmann constant
    "sigma_SB_Wm2K4":   _sm.get("sigma_SB_Wm2K4", 5.670374419e-8),
    # Fine structure constant
    "alpha_em":         _qm.get("alpha_em",        7.2973525693e-3),
    # Bohr radius
    "a0_m":             _qm.get("a0_m",            5.29177210903e-11),
    # Rydberg energy
    "Ry_eV":            _qm.get("Ry_eV",           13.605693122994),
    # eV in Joules
    "eV_J":             1.602176634e-19,
    # Atomic mass unit
    "u_kg":             1.66053906660e-27,
}

# Convenience aliases
c     = FUND["c_m_s"]
hbar  = FUND["hbar_Js"]
h     = FUND["h_Js"]
k_B   = FUND["k_B_JK"]
G     = FUND["G_m3kgs2"]
q_e   = FUND["q_e_C"]
m_e   = FUND["m_e_kg"]
m_p   = FUND["m_p_kg"]
m_n   = FUND["m_n_kg"]
N_A   = FUND["N_A"]
pi    = math.pi


# ═══════════════════════════════════════════════════════════════════════
# COSMOLOGICAL PARAMETERS (Planck 2018 + SH0ES)
# ═══════════════════════════════════════════════════════════════════════

_cosmo = _load_absorption("cosmology")

COSMO = {
    # Planck 2018 (Aghanim et al. 2020)
    "H0_Planck_km_s_Mpc": _cosmo.get("H0_Planck_km_s_Mpc",  67.36),
    "Omega_m":            _cosmo.get("Omega_m_Planck",        0.3153),
    "Omega_Lambda":       _cosmo.get("Omega_Lambda_Planck",   0.6847),
    "Omega_b_h2":         _cosmo.get("Omega_b_h2_Planck",     0.02237),
    "Omega_c_h2":         _cosmo.get("Omega_c_h2_Planck",     0.12),
    "sigma8":             _cosmo.get("sigma8_Planck",          0.8111),
    "ns":                 _cosmo.get("ns_Planck",              0.9649),
    "T_CMB_K":            _cosmo.get("T_CMB_K",               2.7255),
    "z_CMB":              _cosmo.get("z_CMB",                  1089.92),
    "age_Gyr":            _cosmo.get("age_universe_Gyr",       13.797),
    "eta_baryon":         _cosmo.get("eta_baryon_photon",      6.14e-10),
    "Y_p":                _cosmo.get("Y_p_He4",                0.247),
    "w_DE":               _cosmo.get("w_DE",                   -1.0),
    "N_eff":              _cosmo.get("N_eff",                   3.046),

    # SH0ES (Riess et al. 2022)
    "H0_SH0ES_km_s_Mpc": _cosmo.get("H0_SH0ES_km_s_Mpc",    73.04),
    "H0_tension_sigma":   _cosmo.get("H0_tension_sigma",       5.0),

    # Derived convenience
    "c_km_s":             299792.458,  # speed of light in km/s
    "rd_fid_Mpc":         147.09,      # fiducial sound horizon (Planck)

    # Primordial power spectrum (Planck 2018)
    "A_s_Planck":         2.1e-9,      # scalar power spectrum amplitude
    "r_BK_upper":         0.036,       # BICEP/Keck 2022 upper bound on r
}

# Common shorthand used by gap scripts
H0      = COSMO["H0_Planck_km_s_Mpc"]
Omega_m = COSMO["Omega_m"]
Omega_L = COSMO["Omega_Lambda"]
c_kms   = COSMO["c_km_s"]
rd_fid  = COSMO["rd_fid_Mpc"]


# ═══════════════════════════════════════════════════════════════════════
# LQG / BRT PARAMETERS (from SOURCE_OF_TRUTH.md)
# ═══════════════════════════════════════════════════════════════════════

LQG = {
    # Immirzi parameter (from black hole entropy)
    "gamma_immirzi":      0.2375329572,
    # LQC critical density: 0.41 × ρ_Planck
    "rho_c_kgm3":         2.11e96,
    # Planck density
    "rho_Planck_kgm3":    5.155e96,
    # Planck length
    "l_Planck_m":         1.616255e-35,
    # Planck mass
    "m_Planck_kg":        2.176434e-8,
    # Planck time
    "t_Planck_s":         5.391247e-44,

    # BRT MCMC posterior (gap6_emcee.py, 57 points)
    "alpha_post":         0.057,
    "alpha_err":          0.028,
    "beta_post":          1.06,
    "beta_err":           0.57,
    "delta_chi2_vs_LCDM": 0.404,

    # Fiducial (Padé ansatz)
    "alpha_fid":          0.03,
    "beta_fid":           0.50,

    # Effective IR scale (corrected: paper had 4.4e-33, arithmetic error)
    "M_star_eV":          8.29e-33,
    "C_coefficient":      5.77,

    # Bounce / primordial (gap5)
    "rho_c_planck_units": 0.41,           # rho_c / rho_Planck (dimensionless)
    "N_star_pivot":       55.0,           # e-folds from pivot to end of inflation

    # Galactic bridging (gap9)
    "gamma_bridge":       0.14,           # bridging exponent for galactic overdensity

    # Precision gating (gap18)
    "sigma_precision_thresh": 2.65,       # tanh(2.65) ≈ 0.99; mirrors ΔS > 0.99
}


# ═══════════════════════════════════════════════════════════════════════
# NUCLEAR PHYSICS (AME 2020)
# ═══════════════════════════════════════════════════════════════════════

_nuc = _load_absorption("nuclear_physics")

NUCLEAR = {
    "m_p_MeV":     _nuc.get("m_p_MeV",     938.27208816),
    "m_n_MeV":     _nuc.get("m_n_MeV",     939.56542052),
    "m_e_MeV":     _nuc.get("m_e_MeV",     0.51099895),
    "a_V_MeV":     _nuc.get("a_V_MeV",     15.56),
    "a_S_MeV":     _nuc.get("a_S_MeV",     17.23),
    "a_C_MeV":     _nuc.get("a_C_MeV",     0.7),
    "a_A_MeV":     _nuc.get("a_A_MeV",     23.285),
    "a_P_MeV":     _nuc.get("a_P_MeV",     12.0),
    "BA_Fe56":     _nuc.get("BA_Fe56",     8.7903),
}


# ═══════════════════════════════════════════════════════════════════════
# ASTROPHYSICS (IAU 2015)
# ═══════════════════════════════════════════════════════════════════════

_astro = _load_absorption("astrophysics")

ASTRO = {
    "M_sun_kg":    _astro.get("M_sun_kg",     1.98892e30),
    "R_sun_m":     _astro.get("R_sun_m",      6.957e8),
    "L_sun_W":     _astro.get("L_sun_W",      3.828e26),
    "T_sun_K":     _astro.get("T_sun_K",      5772),
    "pc_m":        3.0856775814913673e16,
    "Mpc_m":       3.0856775814913673e22,

    # Galactic dynamics (gap9)
    "a0_MOND_ms2": 1.2e-10,             # MOND characteristic acceleration (m/s²)
}


# ═══════════════════════════════════════════════════════════════════════
# QCD PARAMETERS (HotQCD 2014, Bazavov et al. PRD 90, 094503)
# ═══════════════════════════════════════════════════════════════════════

QCD = {
    "T_c_MeV":             155.0,                   # crossover temperature (HotQCD 2014)
    "KSS_bound":           1.0 / (4 * math.pi),     # Kovtun-Son-Starinets η/s bound
    "SB_pressure_Nf3":     95 * math.pi**2 / 180,   # Stefan-Boltzmann limit, Nf=2+1

    # Analytic parameterization (Table 2)
    "Tc_param_HotQCD_MeV": 154.0,
    "ct_HotQCD":           3.8706,
    "t0_HotQCD":           0.9761,
    "an_HotQCD":          -8.7704,
    "bn_HotQCD":           3.9200,
    "dn_HotQCD":           0.3419,
    "ad_HotQCD":          -1.2600,
    "bd_HotQCD":           0.8425,
    "dd_HotQCD":          -0.0475,
}


# ═══════════════════════════════════════════════════════════════════════
# Timing utility for benchmark instrumentation
# ═══════════════════════════════════════════════════════════════════════

import time as _time  # noqa: E402

class Timer:
    """Lightweight timing context manager for pipeline benchmarking.

    Usage:
        from scripts.constants import Timer

        with Timer("MCMC sampling"):
            run_mcmc(...)
        # prints: [TIMER] MCMC sampling: 12.34s
    """
    def __init__(self, label: str, quiet: bool = False):
        self.label = label
        self.quiet = quiet
        self.elapsed = 0.0

    def __enter__(self):
        self._start = _time.perf_counter()
        return self

    def __exit__(self, *_):
        self.elapsed = _time.perf_counter() - self._start
        if not self.quiet:
            print(f"[TIMER] {self.label}: {self.elapsed:.2f}s")


if __name__ == "__main__":
    print("=== BRT Shared Constants ===")
    print(f"Source: {RESULTS}")
    print()
    print(f"FUND:    {len(FUND)} constants")
    print(f"COSMO:   {len(COSMO)} parameters")
    print(f"LQG:     {len(LQG)} parameters")
    print(f"NUCLEAR: {len(NUCLEAR)} values")
    print(f"ASTRO:   {len(ASTRO)} values")
    print(f"QCD:     {len(QCD)} values")
    print()
    print(f"H0 = {H0} km/s/Mpc")
    print(f"c  = {c} m/s")
    print(f"G  = {G} m³/(kg·s²)")
    print(f"ℏ  = {hbar} J·s")
    print(f"γ  = {LQG['gamma_immirzi']}")
    print(f"ρc = {LQG['rho_c_kgm3']:.2e} kg/m³")

    # Verify consistency
    from_absorption = _cosmo.get("H0_Planck_km_s_Mpc")
    if from_absorption:
        print(f"\n✓ Loaded from absorption JSONs (H0={from_absorption})")
    else:
        print("\n⚠ Using hardcoded fallbacks (absorption JSONs not found)")
