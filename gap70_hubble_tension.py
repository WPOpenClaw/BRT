#!/usr/bin/env python3
"""
Gap 70: BRT Geometric Hubble Equation vs the Hubble Tension

THE GEOMETRY:
  BRT's core identity: ΔS = tanh(σ), proven UNIQUE (gap37).
  Therefore: √(1 − ΔS²) = sech(σ) = 1/cosh(σ).

  The Hubble rate becomes:
    H_BRT(z) = H₀ · E(z) / cosh(σ(z))

  σ is a rapidity-like drift generator. The geometric parameterization:
    σ(z) = σ₁ · ln(1+z)     (drift per e-fold of expansion)

  This gives ONE free parameter (σ₁) instead of two (α, β).
  At high z, cosh grows without bound — no artificial saturation cap.

THE COMPARISON:
  1. ΛCDM:           H = H₀ · E(z)                        [1 param: H₀]
  2. BRT-Padé:       H = H₀ · E(z) · √(1 − (αz/(1+βz))²) [3 params: H₀, α, β]
  3. BRT-geometric:  H = H₀ · E(z) / cosh(σ₁ · ln(1+z))  [2 params: H₀, σ₁]

  Fit to CC H(z) + DESI DR2 BAO data (37 points).
  Compare best-fit H₀ and tension with SH0ES.

Domain: cosmology
Tier: light (~60 sec)
Status: exploratory
"""

import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar, minimize

ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"

# ── Constants ────────────────────────────────────────────────────────
Om = 0.3153
OL = 0.6847
c_kms = 299792.458
rd_fid = 147.09   # sound horizon at drag epoch (Mpc)
Mpc_m = 3.0856775814913673e22
yr_s = 3.15576e7

# Reference values
H0_PLANCK = 67.36
H0_SH0ES = 73.04
H0_PLANCK_ERR = 0.54
H0_SH0ES_ERR = 1.04

results = {"script": "gap70_hubble_tension.py", "tests": []}
all_pass = True


def record_test(name, section, computed, expected, tolerance, unit=""):
    global all_pass
    if expected != 0:
        error_pct = abs(computed - expected) / abs(expected) * 100
    else:
        error_pct = abs(computed) * 100
    passed = error_pct <= tolerance
    if not passed:
        all_pass = False
    status = "PASS" if passed else "FAIL"
    result = {
        "name": name, "section": section,
        "computed": float(computed), "expected": float(expected),
        "error_pct": round(error_pct, 4), "tolerance_pct": tolerance,
        "unit": unit, "status": status,
    }
    results["tests"].append(result)
    sym = "+" if passed else "X"
    print(f"  [{sym}] {name}: {computed:.6g} vs {expected:.6g}, "
          f"err={error_pct:.4f}% (tol {tolerance}%) [{status}]")
    return passed


# ── Physics ──────────────────────────────────────────────────────────
def E(z):
    return math.sqrt(Om * (1 + z)**3 + OL)


# --- Padé ansatz (old approach) ---
def deltaS_pade(z, alpha, beta):
    return alpha * z / (1 + beta * z)


# --- Geometric form (BRT identity) ---
def sigma_geo(z, s1):
    """Rapidity-like drift: σ = σ₁ · ln(1+z)."""
    return s1 * math.log(1 + z)


def sech_geo(z, s1):
    """1/cosh(σ(z)) — the geometric suppression factor."""
    return 1.0 / math.cosh(sigma_geo(z, s1))


# ── Distance integrals ──────────────────────────────────────────────
def D_M_pade(z, H0, alpha=0.0, beta=1.0):
    n = 3000
    dz = z / n
    integral = 0.0
    for i in range(n):
        zm = (i + 0.5) * dz
        ds = deltaS_pade(zm, alpha, beta)
        integral += dz * c_kms / (H0 * E(zm) * math.sqrt(1 - ds**2))
    return integral


def D_H_pade(z, H0, alpha=0.0, beta=1.0):
    ds = deltaS_pade(z, alpha, beta)
    return c_kms / (H0 * E(z) * math.sqrt(1 - ds**2))


def D_M_geo(z, H0, s1):
    """Comoving distance with geometric BRT correction."""
    n = 3000
    dz = z / n
    integral = 0.0
    for i in range(n):
        zm = (i + 0.5) * dz
        # H_BRT = H₀ · E(z) / cosh(σ), so c/H = c·cosh(σ) / (H₀·E)
        integral += dz * c_kms * math.cosh(sigma_geo(zm, s1)) / (H0 * E(zm))
    return integral


def D_H_geo(z, H0, s1):
    """Hubble distance with geometric BRT correction."""
    return c_kms * math.cosh(sigma_geo(z, s1)) / (H0 * E(z))


def D_V(dm, dh, z):
    return (z * dm**2 * dh) ** (1.0 / 3.0)


# ── Data ─────────────────────────────────────────────────────────────
cc_data = np.array([
    [0.070, 69.0, 19.6], [0.090, 69.0, 12.0], [0.120, 68.6, 26.2],
    [0.170, 83.0, 8.0],  [0.179, 75.0, 4.0],  [0.199, 75.0, 5.0],
    [0.200, 72.9, 29.6], [0.270, 77.0, 14.0],  [0.280, 88.8, 36.6],
    [0.352, 83.0, 14.0], [0.3802, 83.0, 13.5], [0.400, 95.0, 17.0],
    [0.4004, 77.0, 10.2], [0.4247, 87.1, 11.2], [0.4497, 92.8, 12.9],
    [0.470, 89.0, 34.0], [0.4783, 80.9, 9.0],  [0.480, 97.0, 62.0],
    [0.593, 104.0, 13.0], [0.680, 92.0, 8.0],   [0.781, 105.0, 12.0],
    [0.875, 125.0, 17.0], [0.880, 90.0, 40.0],  [0.900, 117.0, 23.0],
    [1.037, 154.0, 20.0], [1.300, 168.0, 17.0],  [1.363, 160.0, 33.6],
    [1.430, 177.0, 18.0], [1.530, 140.0, 14.0],  [1.750, 202.0, 40.0],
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


# ── χ² functions ─────────────────────────────────────────────────────
def chi2_cc_lcdm(H0):
    z, H_obs, sig = cc_data.T
    H_pred = np.array([H0 * E(zi) for zi in z])
    return np.sum(((H_pred - H_obs) / sig)**2)


def chi2_cc_pade(H0, alpha, beta):
    z, H_obs, sig = cc_data.T
    H_pred = np.array([
        H0 * E(zi) * math.sqrt(1 - deltaS_pade(zi, alpha, beta)**2)
        for zi in z
    ])
    return np.sum(((H_pred - H_obs) / sig)**2)


def chi2_cc_geo(H0, s1):
    z, H_obs, sig = cc_data.T
    H_pred = np.array([H0 * E(zi) * sech_geo(zi, s1) for zi in z])
    return np.sum(((H_pred - H_obs) / sig)**2)


def chi2_bao_lcdm(H0):
    chi2 = 0.0
    for d in desi_dr2:
        z = d["z"]
        if d["type"] == "iso":
            dm = D_M_pade(z, H0, 0.0, 1.0)
            dh = D_H_pade(z, H0, 0.0, 1.0)
            dv = D_V(dm, dh, z) / rd_fid
            chi2 += ((dv - d["DV_rd"]) / d["DV_rd_err"])**2
        else:
            dm = D_M_pade(z, H0, 0.0, 1.0) / rd_fid
            dh = D_H_pade(z, H0, 0.0, 1.0) / rd_fid
            dx = (dm - d["DM_rd"]) / d["DM_rd_err"]
            dy = (dh - d["DH_rd"]) / d["DH_rd_err"]
            r = d["r_MH"]
            chi2 += (dx**2 + dy**2 - 2 * r * dx * dy) / (1 - r**2)
    return chi2


def chi2_bao_pade(H0, alpha, beta):
    chi2 = 0.0
    for d in desi_dr2:
        z = d["z"]
        if d["type"] == "iso":
            dm = D_M_pade(z, H0, alpha, beta)
            dh = D_H_pade(z, H0, alpha, beta)
            dv = D_V(dm, dh, z) / rd_fid
            chi2 += ((dv - d["DV_rd"]) / d["DV_rd_err"])**2
        else:
            dm = D_M_pade(z, H0, alpha, beta) / rd_fid
            dh = D_H_pade(z, H0, alpha, beta) / rd_fid
            dx = (dm - d["DM_rd"]) / d["DM_rd_err"]
            dy = (dh - d["DH_rd"]) / d["DH_rd_err"]
            r = d["r_MH"]
            chi2 += (dx**2 + dy**2 - 2 * r * dx * dy) / (1 - r**2)
    return chi2


def chi2_bao_geo(H0, s1):
    chi2 = 0.0
    for d in desi_dr2:
        z = d["z"]
        if d["type"] == "iso":
            dm = D_M_geo(z, H0, s1)
            dh = D_H_geo(z, H0, s1)
            dv = D_V(dm, dh, z) / rd_fid
            chi2 += ((dv - d["DV_rd"]) / d["DV_rd_err"])**2
        else:
            dm = D_M_geo(z, H0, s1) / rd_fid
            dh = D_H_geo(z, H0, s1) / rd_fid
            dx = (dm - d["DM_rd"]) / d["DM_rd_err"]
            dy = (dh - d["DH_rd"]) / d["DH_rd_err"]
            r = d["r_MH"]
            chi2 += (dx**2 + dy**2 - 2 * r * dx * dy) / (1 - r**2)
    return chi2


def chi2_lcdm(H0):
    return chi2_cc_lcdm(H0) + chi2_bao_lcdm(H0)


def chi2_pade(H0, alpha, beta):
    return chi2_cc_pade(H0, alpha, beta) + chi2_bao_pade(H0, alpha, beta)


def chi2_geo(H0, s1):
    return chi2_cc_geo(H0, s1) + chi2_bao_geo(H0, s1)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1: ΛCDM BASELINE
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 1: ΛCDM Baseline (CC + BAO, 37 points)")
print("=" * 72)
print()

res_lcdm = minimize_scalar(chi2_lcdm, bounds=(62, 78), method='bounded')
H0_lcdm = res_lcdm.x
c2_lcdm = res_lcdm.fun

print(f"  Best-fit H₀ = {H0_lcdm:.2f} km/s/Mpc")
print(f"  χ²_min = {c2_lcdm:.2f} (36 dof)")
print(f"  χ²/dof = {c2_lcdm / 36:.3f}")
print()

record_test("ΛCDM best-fit H₀ reasonable", "ΛCDM",
            H0_lcdm, 68.0, 3.0, "km/s/Mpc")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2: BRT-PADÉ (old approach, 3 params)
# ══════════════════════════════════════════════════════════════════════════════
print()
print("=" * 72)
print("SECTION 2: BRT-Padé (H₀, α, β — 3 params, Padé approximation)")
print("=" * 72)
print()


def obj_pade(params):
    H0, alpha, beta = params
    if alpha <= 0 or beta <= 0 or alpha / beta >= 0.5:
        return 1e10
    if H0 < 60 or H0 > 80:
        return 1e10
    try:
        return chi2_pade(H0, alpha, beta)
    except (ValueError, ZeroDivisionError):
        return 1e10


best_pade = None
best_c2_pade = 1e10
for x0 in [[68, 0.01, 0.08], [68, 0.05, 0.5], [70, 0.02, 0.1],
            [70, 0.05, 0.5], [72, 0.05, 0.2], [72, 0.10, 0.5],
            [68, 0.005, 0.05], [69, 0.03, 0.15], [71, 0.08, 0.3]]:
    try:
        res = minimize(obj_pade, x0, method='Nelder-Mead',
                       options={'maxiter': 5000, 'xatol': 1e-6, 'fatol': 1e-4})
        if res.fun < best_c2_pade:
            best_c2_pade = res.fun
            best_pade = res
    except Exception:
        pass

H0_pade = best_pade.x[0]
alpha_pade = best_pade.x[1]
beta_pade = best_pade.x[2]
sat_pade = alpha_pade / beta_pade

print(f"  Best-fit: H₀ = {H0_pade:.2f}, α = {alpha_pade:.6f}, "
      f"β = {beta_pade:.4f}")
print(f"  ΔS_max = α/β = {sat_pade:.6f}  ← CAPPED HERE")
print(f"  Max suppression: √(1−ΔS²) = {math.sqrt(1 - sat_pade**2):.6f}")
print(f"  χ²_min = {best_c2_pade:.2f} (34 dof)")
print()

shift_pade = H0_pade - H0_lcdm
H0_gap = H0_SH0ES - H0_PLANCK
bridge_pade = shift_pade / H0_gap * 100

print(f"  H₀ shift: {shift_pade:+.2f} km/s/Mpc ({bridge_pade:.1f}% of gap)")
print()

record_test("Padé χ² <= ΛCDM χ²", "BRT-Padé",
            1.0 if best_c2_pade <= c2_lcdm + 0.1 else 0.0, 1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3: BRT-GEOMETRIC (the actual identity, 2 params)
# ══════════════════════════════════════════════════════════════════════════════
print()
print("=" * 72)
print("SECTION 3: BRT-Geometric (H₀, σ₁ — tanh identity, 2 params)")
print("=" * 72)
print()
print("  H_BRT = H₀ · E(z) / cosh(σ₁ · ln(1+z))")
print("  ΔS = tanh(σ₁ · ln(1+z))  — NO artificial saturation cap")
print()


def obj_geo(params):
    H0, s1 = params
    if s1 < 0 or H0 < 60 or H0 > 80:
        return 1e10
    try:
        return chi2_geo(H0, s1)
    except (ValueError, ZeroDivisionError, OverflowError):
        return 1e10


best_geo = None
best_c2_geo = 1e10
for x0 in [[68, 0.01], [68, 0.05], [68, 0.1], [69, 0.02],
            [70, 0.05], [70, 0.1], [70, 0.2], [71, 0.05],
            [72, 0.1], [72, 0.2], [73, 0.1], [73, 0.3],
            [74, 0.2], [74, 0.4], [75, 0.3]]:
    try:
        res = minimize(obj_geo, x0, method='Nelder-Mead',
                       options={'maxiter': 5000, 'xatol': 1e-6, 'fatol': 1e-4})
        if res.fun < best_c2_geo:
            best_c2_geo = res.fun
            best_geo = res
    except Exception:
        pass

H0_geo = best_geo.x[0]
s1_geo = best_geo.x[1]

# Evaluate ΔS and suppression at key redshifts
print(f"  Best-fit: H₀ = {H0_geo:.2f} km/s/Mpc,  σ₁ = {s1_geo:.6f}")
print(f"  χ²_min = {best_c2_geo:.2f} (35 dof)")
print(f"  χ²/dof = {best_c2_geo / 35:.3f}")
print()

print("  Geometric suppression at key redshifts:")
print(f"    {'z':>6s}  {'σ(z)':>8s}  {'ΔS=tanh(σ)':>12s}  "
      f"{'sech(σ)':>10s}  {'Padé ΔS':>10s}")
print("    " + "-" * 52)
for z_check in [0.1, 0.5, 1.0, 2.33, 10, 100, 1100]:
    sig = sigma_geo(z_check, s1_geo)
    ds = math.tanh(sig)
    sec = 1.0 / math.cosh(sig)
    # Padé equivalent at same z
    ds_p = deltaS_pade(z_check, alpha_pade, beta_pade)
    print(f"    {z_check:6.1f}  {sig:8.4f}  {ds:12.6f}  "
          f"{sec:10.6f}  {ds_p:10.6f}")
print()

shift_geo = H0_geo - H0_lcdm
bridge_geo = shift_geo / H0_gap * 100

print(f"  H₀ shift: {shift_geo:+.2f} km/s/Mpc ({bridge_geo:.1f}% of gap)")
print()

record_test("Geometric χ² <= ΛCDM χ²", "BRT-Geometric",
            1.0 if best_c2_geo <= c2_lcdm + 0.1 else 0.0, 1.0, 0.0, "boolean")

record_test("Geometric H₀ > Padé H₀", "BRT-Geometric",
            1.0 if H0_geo >= H0_pade - 0.01 else 0.0, 1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4: HEAD-TO-HEAD COMPARISON
# ══════════════════════════════════════════════════════════════════════════════
print()
print("=" * 72)
print("SECTION 4: Three-Model Comparison")
print("=" * 72)
print()
print(f"  {'Model':>18s}  {'H₀':>7s}  {'χ²':>8s}  {'dof':>4s}  "
      f"{'χ²/dof':>7s}  {'Params':>6s}  {'σ_SH0ES':>8s}")
print("  " + "-" * 62)

tension_lcdm = abs(H0_SH0ES - H0_lcdm) / H0_SH0ES_ERR
tension_pade = abs(H0_SH0ES - H0_pade) / H0_SH0ES_ERR
tension_geo = abs(H0_SH0ES - H0_geo) / H0_SH0ES_ERR

print(f"  {'ΛCDM':>18s}  {H0_lcdm:7.2f}  {c2_lcdm:8.2f}  {'36':>4s}  "
      f"{c2_lcdm/36:7.3f}  {'1':>6s}  {tension_lcdm:7.1f}σ")
print(f"  {'BRT-Padé':>18s}  {H0_pade:7.2f}  {best_c2_pade:8.2f}  {'34':>4s}  "
      f"{best_c2_pade/34:7.3f}  {'3':>6s}  {tension_pade:7.1f}σ")
print(f"  {'BRT-Geometric':>18s}  {H0_geo:7.2f}  {best_c2_geo:8.2f}  {'35':>4s}  "
      f"{best_c2_geo/35:7.3f}  {'2':>6s}  {tension_geo:7.1f}σ")
print()

record_test("Geometric reduces tension vs ΛCDM", "Comparison",
            1.0 if tension_geo < tension_lcdm else 0.0, 1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 5: χ² PROFILE OVER H₀
# ══════════════════════════════════════════════════════════════════════════════
print()
print("=" * 72)
print("SECTION 5: χ² Profile — ΛCDM vs BRT-Geometric")
print("=" * 72)
print()
print(f"  {'H₀':>6s}  {'χ²_ΛCDM':>10s}  {'χ²_geo':>10s}  {'Δχ²':>8s}  "
      f"{'σ₁':>8s}  {'ΔS(z=1)':>8s}  {'ΔS(z=2.3)':>10s}")
print("  " + "-" * 68)

H0_scan = [65, 66, 67, 67.36, 68, 69, 70, 71, 72, 73, 73.04, 74, 75]
profile_data = []

for h0 in H0_scan:
    c2_l = chi2_lcdm(h0)

    # Optimize σ₁ at this H₀
    best_s1 = 0.0
    best_c2 = c2_l
    def _obj_profile(p, h_fixed=h0):
        if p[0] < 0:
            return 1e10
        try:
            return chi2_geo(h_fixed, p[0])
        except (ValueError, OverflowError):
            return 1e10

    for s0 in [0.01, 0.05, 0.1, 0.2, 0.3, 0.5]:
        try:
            res = minimize(
                _obj_profile, [s0], method='Nelder-Mead',
                options={'maxiter': 3000, 'xatol': 1e-6, 'fatol': 1e-4}
            )
            if res.fun < best_c2:
                best_c2 = res.fun
                best_s1 = res.x[0]
        except Exception:
            pass

    ds1 = math.tanh(best_s1 * math.log(2.0)) if best_s1 > 0 else 0
    ds23 = math.tanh(best_s1 * math.log(3.3)) if best_s1 > 0 else 0
    delta = best_c2 - c2_l
    marker = ""
    if abs(h0 - 67.36) < 0.01:
        marker = " ← Planck"
    elif abs(h0 - 73.04) < 0.01:
        marker = " ← SH0ES"
    print(f"  {h0:6.2f}  {c2_l:10.2f}  {best_c2:10.2f}  {delta:+8.2f}  "
          f"{best_s1:8.4f}  {ds1:8.4f}  {ds23:10.4f}{marker}")

    profile_data.append({
        "H0": h0, "chi2_lcdm": round(c2_l, 2),
        "chi2_geo": round(best_c2, 2), "sigma1": round(best_s1, 6),
    })

print()


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 6: CMB ANGULAR DIAMETER DISTANCE
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 6: Where the Geometry Actually Matters — the CMB")
print("=" * 72)
print()
print("  CC+BAO data covers z = 0.07–2.33. At these redshifts,")
print("  σ = σ₁·ln(1+z) is small and sech ≈ 1. Both Padé and tanh")
print("  give tiny corrections. The data CANNOT distinguish them.")
print()
print("  But the Hubble tension is about z = 1100 (CMB).")
print("  Planck measures θ_s = r_s / D_A(z*). If BRT changes D_A,")
print("  the H₀ inferred from the same θ_s changes.")
print()

z_cmb = 1089.0
# Comoving distance to CMB
dm_lcdm_cmb = D_M_pade(z_cmb, H0_PLANCK, 0.0, 1.0)
dm_geo_cmb = D_M_geo(z_cmb, H0_PLANCK, s1_geo)
da_ratio = dm_geo_cmb / dm_lcdm_cmb

# If D_A_BRT = D_A_ΛCDM * R, then to get same θ_s you need H₀_eff * R ≈ H₀
# (since D_A ∝ 1/H₀). So H₀_inferred = H₀_Planck * R
H0_inferred = H0_PLANCK * da_ratio

sigma_cmb = sigma_geo(z_cmb, s1_geo)
ds_cmb = math.tanh(sigma_cmb)
sech_cmb = 1.0 / math.cosh(sigma_cmb)

print(f"  At z = {z_cmb:.0f} (last scattering), with σ₁ = {s1_geo:.4f}:")
print(f"    σ(z*) = σ₁·ln(1+z*) = {sigma_cmb:.4f}")
print(f"    ΔS(z*) = tanh(σ) = {ds_cmb:.6f}")
print(f"    sech(σ) = {sech_cmb:.6f}")
print()
print(f"    D_M(ΛCDM, H₀=67.36) = {dm_lcdm_cmb:.1f} Mpc")
print(f"    D_M(BRT,  H₀=67.36) = {dm_geo_cmb:.1f} Mpc")
print(f"    Ratio: {da_ratio:.6f} (BRT/{chr(923)}CDM)")
print()
print("    To match the same CMB angular scale (θ_s = r_s/D_A),")
print(f"    BRT needs H₀ = 67.36 × {da_ratio:.4f} = {H0_inferred:.2f} km/s/Mpc")
print()

tension_inferred = abs(H0_SH0ES - H0_inferred) / H0_SH0ES_ERR
gap_bridged_cmb = (H0_inferred - H0_PLANCK) / H0_gap * 100

print(f"    Tension with SH0ES: {tension_inferred:.1f}σ "
      f"(was {tension_lcdm:.1f}σ)")
print(f"    Gap bridged: {gap_bridged_cmb:.1f}%")
print()
print("  This is where Padé vs tanh diverge completely:")
ds_pade_cmb = deltaS_pade(z_cmb, alpha_pade, beta_pade)
print(f"    Padé ΔS(z=1089) = {ds_pade_cmb:.6f} (capped at α/β)")
print(f"    tanh ΔS(z=1089) = {ds_cmb:.6f} (keeps growing)")
print()

record_test("BRT CMB H₀ > Planck H₀", "CMB",
            1.0 if H0_inferred > H0_PLANCK + 0.5 else 0.0,
            1.0, 0.0, "boolean")

record_test("CMB gap bridged > 10%", "CMB",
            1.0 if gap_bridged_cmb > 10.0 else 0.0,
            1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 7: UNIVERSE AGE
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 7: Universe Age")
print("=" * 72)
print()


def compute_age_lcdm(H0):
    H0_SI = H0 * 1e3 / Mpc_m
    n = 100000
    z_max = 20000.0
    dz = z_max / n
    integral = 0.0
    for i in range(n):
        zm = (i + 0.5) * dz
        integral += dz / ((1 + zm) * E(zm))
    return (1.0 / H0_SI) * integral / (yr_s * 1e9)


def compute_age_geo(H0, s1):
    H0_SI = H0 * 1e3 / Mpc_m
    n = 100000
    z_max = 20000.0
    dz = z_max / n
    integral = 0.0
    for i in range(n):
        zm = (i + 0.5) * dz
        # dt = dz / ((1+z) · H(z)) and H_BRT = H₀·E/cosh(σ)
        # so dt = cosh(σ) dz / ((1+z) · H₀ · E)
        integral += dz * math.cosh(sigma_geo(zm, s1)) / ((1 + zm) * E(zm))
    return (1.0 / H0_SI) * integral / (yr_s * 1e9)


age_lcdm_planck = compute_age_lcdm(H0_PLANCK)
age_lcdm_best = compute_age_lcdm(H0_lcdm)
age_geo_best = compute_age_geo(H0_geo, s1_geo)
age_lcdm_shoes = compute_age_lcdm(H0_SH0ES)

print(f"  {'Model':>20s}  {'H₀':>6s}  {'Age (Gyr)':>10s}")
print("  " + "-" * 42)
print(f"  {'ΛCDM (Planck)':>20s}  {H0_PLANCK:6.2f}  {age_lcdm_planck:10.3f}")
print(f"  {'ΛCDM (CC+BAO best)':>20s}  {H0_lcdm:6.2f}  {age_lcdm_best:10.3f}")
print(f"  {'BRT-geo (best)':>20s}  {H0_geo:6.2f}  {age_geo_best:10.3f}")
print(f"  {'ΛCDM (SH0ES)':>20s}  {H0_SH0ES:6.2f}  {age_lcdm_shoes:10.3f}")
print()

record_test("BRT-geo age > ΛCDM(SH0ES) age", "Age",
            1.0 if age_geo_best > age_lcdm_shoes else 0.0, 1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 8: IDENTITY CHECK — sech vs sqrt(1-tanh²)
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 8: Identity Verification — sech(σ) = √(1 − tanh²(σ))")
print("=" * 72)
print()

max_err = 0.0
for sig_test in [0.01, 0.1, 0.5, 1.0, 2.0, 5.0, 10.0]:
    lhs = 1.0 / math.cosh(sig_test)
    rhs = math.sqrt(1 - math.tanh(sig_test)**2)
    err = abs(lhs - rhs)
    if err > max_err:
        max_err = err
    print(f"  σ={sig_test:5.2f}: sech={lhs:.12f}  √(1−tanh²)={rhs:.12f}  "
          f"Δ={err:.2e}")

print()
record_test("sech = √(1−tanh²) identity", "Identity",
            max_err, 0.0, 1e-10, "absolute error")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 9: VERDICT
# ══════════════════════════════════════════════════════════════════════════════
print()
print("=" * 72)
print("SECTION 9: Verdict")
print("=" * 72)
print()

if gap_bridged_cmb > 50:
    verdict = "YES"
elif gap_bridged_cmb > 10:
    verdict = "PARTIALLY"
else:
    verdict = "MINIMALLY"

print(f"  Does BRT bridge the Hubble tension? {verdict}")
print()
print("  CC+BAO direct fit (z = 0.07–2.33):")
print(f"    ΛCDM:          H₀ = {H0_lcdm:.2f}  ({tension_lcdm:.1f}σ from SH0ES)")
print(f"    BRT-Padé:      H₀ = {H0_pade:.2f}  ({tension_pade:.1f}σ)")
print(f"    BRT-Geometric: H₀ = {H0_geo:.2f}  ({tension_geo:.1f}σ)")
print("    At these redshifts, sigma is small. Both BRT forms give ~LCDM.")
print()
print("  CMB distance ladder (z = 1089):")
print(f"    ΛCDM infers:   H₀ = {H0_PLANCK:.2f}")
print(f"    BRT infers:    H₀ = {H0_inferred:.2f}  ({tension_inferred:.1f}σ)")
print(f"    Gap bridged:   {gap_bridged_cmb:.1f}%")
print()
print("  The geometric mechanism: σ = σ₁·ln(1+z) grows with e-folds.")
print("  At z < 2.33, σ < 0.2 → sech ≈ 1 (invisible to CC+BAO).")
print(f"  At z = 1089, σ = {sigma_cmb:.2f} → sech = {sech_cmb:.4f} "
      f"(distances inflated {(da_ratio-1)*100:.1f}%).")
print("  The Hubble tension lives at z = 1100, not z = 2.")
print()

record_test("Script completes", "Verdict", 1.0, 1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# FINDING
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("FINDING")
print("=" * 72)
print()

finding = (
    f"Using BRT's geometric identity ΔS=tanh(σ) with σ=σ₁·ln(1+z), "
    f"the CC+BAO best-fit gives σ₁={s1_geo:.4f}, H₀={H0_geo:.2f}. "
    f"At z<2.33, the correction is invisible (~{(da_ratio-1)*100:.0f}% at CMB). "
    f"But applied to the CMB distance ladder (z=1089): σ={sigma_cmb:.2f}, "
    f"sech={sech_cmb:.4f}, D_A inflated by {(da_ratio-1)*100:.1f}%. "
    f"This shifts the CMB-inferred H₀ from {H0_PLANCK:.2f} to "
    f"{H0_inferred:.2f} km/s/Mpc, bridging {gap_bridged_cmb:.1f}% of the "
    f"Planck-SH0ES gap. The Padé caps ΔS at α/β={sat_pade:.3f}; "
    f"the geometric tanh reaches ΔS={ds_cmb:.3f} at z=1089."
)
print(f"  {finding}")
print()

# ── Save ──────────────────────────────────────────────────────────────
n_pass = sum(1 for t in results["tests"] if t["status"] == "PASS")
n_total = len(results["tests"])

output = {
    "script": "gap70_hubble_tension.py",
    "status": "EXPLORATORY",
    "domain": "cosmology",
    "tier": "light",
    "lcdm_best": {"H0": round(H0_lcdm, 2), "chi2": round(c2_lcdm, 2)},
    "pade_best": {
        "H0": round(H0_pade, 2), "alpha": round(alpha_pade, 6),
        "beta": round(beta_pade, 4), "chi2": round(best_c2_pade, 2),
        "deltaS_max": round(sat_pade, 6),
    },
    "geometric_best": {
        "H0": round(H0_geo, 2), "sigma1": round(s1_geo, 6),
        "chi2": round(best_c2_geo, 2),
    },
    "tension_sigma": {
        "lcdm": round(tension_lcdm, 1), "pade": round(tension_pade, 1),
        "geometric": round(tension_geo, 1),
    },
    "gap_bridged_pct": {
        "pade_cc_bao": round(bridge_pade, 1),
        "geo_cc_bao": round(bridge_geo, 1),
        "geo_cmb": round(gap_bridged_cmb, 1),
    },
    "cmb_inference": {
        "H0_inferred": round(H0_inferred, 2),
        "sigma_cmb": round(sigma_cmb, 4),
        "sech_cmb": round(sech_cmb, 6),
        "DA_ratio": round(da_ratio, 6),
    },
    "profile": profile_data,
    "ages_Gyr": {
        "lcdm_planck": round(age_lcdm_planck, 3),
        "lcdm_best": round(age_lcdm_best, 3),
        "geo_best": round(age_geo_best, 3),
        "lcdm_shoes": round(age_lcdm_shoes, 3),
    },
    "tests": results["tests"],
    "finding": finding,
}

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
out_path = RESULTS_DIR / "gap70_hubble_tension.json"
with open(out_path, "w") as f:
    json.dump(output, f, indent=2, default=str)
print(f"  Results -> {out_path}")
print()
print("=" * 72)
print(f"  gap70_hubble_tension: {n_pass}/{n_total} PASS")
print("=" * 72)

sys.exit(0 if all_pass else 1)
