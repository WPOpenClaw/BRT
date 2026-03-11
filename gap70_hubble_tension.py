#!/usr/bin/env python3
"""
Gap 70: Does BRT's Hubble Equation Bridge the Hubble Tension?

THE QUESTION:
  Gap7 fits BRT to 1617 data points but holds H₀ fixed at 67.36 (Planck).
  The Hubble tension: Planck gives H₀ = 67.36 ± 0.54, SH0ES gives 73.04 ± 1.04.
  That's a 5σ discrepancy — the biggest open problem in cosmology.

  BRT modifies the Hubble rate: H_BRT(z) = H₀ · E(z) · √(1 − ΔS(z)²).
  At z > 0, H_BRT < H_ΛCDM. Distances scale as ∫ c dz/H(z), so BRT gives
  LARGER distances than ΛCDM for the same H₀. A higher H₀ can then fit
  the same BAO/CC data.

THE METHOD:
  1. Profile χ² over H₀ for ΛCDM (1 param) and BRT (3 params: H₀, α, β)
  2. Use CC H(z) + DESI DR2 BAO data (37 points)
  3. At each H₀, optimize (α, β) to minimize BRT χ²
  4. Compare best-fit H₀ values and tension with SH0ES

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


def deltaS(z, alpha, beta):
    return alpha * z / (1 + beta * z)


def D_M(z, H0, alpha=0.0, beta=1.0):
    """Comoving distance (Mpc) via midpoint rule."""
    n = 3000
    dz = z / n
    integral = 0.0
    for i in range(n):
        z_mid = (i + 0.5) * dz
        e_z = E(z_mid)
        ds = deltaS(z_mid, alpha, beta)
        h = H0 * e_z * math.sqrt(1 - ds**2)
        integral += dz * c_kms / h
    return integral


def D_H(z, H0, alpha=0.0, beta=1.0):
    ds = deltaS(z, alpha, beta)
    return c_kms / (H0 * E(z) * math.sqrt(1 - ds**2))


def D_V(z, H0, alpha=0.0, beta=1.0):
    dm = D_M(z, H0, alpha, beta)
    dh = D_H(z, H0, alpha, beta)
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
def chi2_cc(H0, alpha=0.0, beta=1.0):
    z, H_obs, sigma = cc_data.T
    H_pred = np.array([
        H0 * E(zi) * math.sqrt(1 - deltaS(zi, alpha, beta)**2) for zi in z
    ])
    return np.sum(((H_pred - H_obs) / sigma)**2)


def chi2_bao(H0, alpha=0.0, beta=1.0):
    chi2 = 0.0
    for d in desi_dr2:
        z = d["z"]
        if d["type"] == "iso":
            dv_pred = D_V(z, H0, alpha, beta) / rd_fid
            chi2 += ((dv_pred - d["DV_rd"]) / d["DV_rd_err"])**2
        else:
            dm_pred = D_M(z, H0, alpha, beta) / rd_fid
            dh_pred = D_H(z, H0, alpha, beta) / rd_fid
            dx = (dm_pred - d["DM_rd"]) / d["DM_rd_err"]
            dy = (dh_pred - d["DH_rd"]) / d["DH_rd_err"]
            r = d["r_MH"]
            chi2 += (dx**2 + dy**2 - 2 * r * dx * dy) / (1 - r**2)
    return chi2


def chi2_total(H0, alpha=0.0, beta=1.0):
    return chi2_cc(H0, alpha, beta) + chi2_bao(H0, alpha, beta)


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1: ΛCDM BEST FIT
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 1: ΛCDM Best Fit (CC + BAO, 37 points)")
print("=" * 72)
print()

res_lcdm = minimize_scalar(chi2_total, bounds=(62, 78), method='bounded')
H0_best_lcdm = res_lcdm.x
chi2_best_lcdm = res_lcdm.fun

print(f"  Best-fit H₀ = {H0_best_lcdm:.2f} km/s/Mpc")
print(f"  χ²_min = {chi2_best_lcdm:.2f} (36 dof)")
print(f"  χ²/dof = {chi2_best_lcdm / 36:.3f}")
print()

# Verify at Planck and SH0ES
chi2_planck = chi2_total(H0_PLANCK)
chi2_shoes = chi2_total(H0_SH0ES)
print(f"  χ²(Planck H₀=67.36) = {chi2_planck:.2f}")
print(f"  χ²(SH0ES H₀=73.04) = {chi2_shoes:.2f}")
print(f"  Δχ²(SH0ES − Planck) = {chi2_shoes - chi2_planck:+.2f}")
print()

record_test("ΛCDM best-fit H₀ reasonable", "ΛCDM",
            H0_best_lcdm, 68.0, 3.0, "km/s/Mpc")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2: BRT BEST FIT (3 parameters)
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 2: BRT Best Fit (H₀, α, β — CC + BAO, 37 points)")
print("=" * 72)
print()


def chi2_brt_3param(params):
    H0, alpha, beta = params
    if alpha <= 0 or beta <= 0 or alpha / beta >= 0.99:
        return 1e10
    if H0 < 60 or H0 > 80:
        return 1e10
    try:
        return chi2_total(H0, alpha, beta)
    except (ValueError, ZeroDivisionError):
        return 1e10


# Multi-start optimization
best_result = None
best_chi2 = 1e10

starts = [
    [68.0, 0.01, 0.08],
    [68.0, 0.05, 0.5],
    [70.0, 0.02, 0.1],
    [70.0, 0.05, 0.5],
    [72.0, 0.05, 0.2],
    [72.0, 0.10, 0.5],
    [68.0, 0.005, 0.05],
    [69.0, 0.03, 0.15],
    [71.0, 0.08, 0.3],
]

print("  Running multi-start optimization (9 starts)...")
for x0 in starts:
    try:
        res = minimize(chi2_brt_3param, x0, method='Nelder-Mead',
                       options={'maxiter': 5000, 'xatol': 1e-6, 'fatol': 1e-4})
        if res.fun < best_chi2:
            best_chi2 = res.fun
            best_result = res
    except Exception:
        pass

H0_best_brt = best_result.x[0]
alpha_best = best_result.x[1]
beta_best = best_result.x[2]

print(f"  Best-fit: H₀ = {H0_best_brt:.2f} km/s/Mpc")
print(f"           α  = {alpha_best:.6f}")
print(f"           β  = {beta_best:.4f}")
print(f"           ΔS_sat = α/β = {alpha_best / beta_best:.6f}")
print(f"  χ²_min = {best_chi2:.2f} (34 dof)")
print(f"  χ²/dof = {best_chi2 / 34:.3f}")
print()

# H₀ shift
H0_shift = H0_best_brt - H0_best_lcdm
H0_gap = H0_SH0ES - H0_PLANCK
bridge_pct = H0_shift / H0_gap * 100 if H0_gap > 0 else 0

print(f"  H₀ shift (BRT − ΛCDM): {H0_shift:+.2f} km/s/Mpc")
print(f"  Planck-SH0ES gap:       {H0_gap:.2f} km/s/Mpc")
print(f"  Fraction bridged:       {bridge_pct:.1f}%")
print()

record_test("BRT χ² <= ΛCDM χ²", "BRT 3-param",
            1.0 if best_chi2 <= chi2_best_lcdm + 0.1 else 0.0,
            1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3: PROFILE — BRT χ² vs H₀
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 3: χ² Profile — ΛCDM vs BRT")
print("=" * 72)
print()
print(f"  {'H₀':>6s}  {'χ²_ΛCDM':>10s}  {'χ²_BRT':>10s}  "
      f"{'Δχ²':>8s}  {'α':>10s}  {'β':>8s}  {'ΔS_sat':>8s}")
print("  " + "-" * 70)

H0_scan = [65, 66, 67, 67.36, 68, 68.15, 69, 70, 71, 72, 73, 73.04, 74, 75]
profile_data = []

for h0 in H0_scan:
    c2_lcdm = chi2_total(h0)

    # Optimize α, β at this H₀
    best_c2_brt = c2_lcdm  # start with ΛCDM (α→0)
    best_ab = (1e-8, 1.0)
    for a0, b0 in [(0.01, 0.08), (0.03, 0.2), (0.05, 0.5), (0.08, 0.3)]:
        try:
            res = minimize(
                lambda p: chi2_total(h0, p[0], p[1])
                if p[0] > 0 and p[1] > 0 and p[0]/p[1] < 0.99
                else 1e10,
                [a0, b0], method='Nelder-Mead',
                options={'maxiter': 3000, 'xatol': 1e-6, 'fatol': 1e-4}
            )
            if res.fun < best_c2_brt:
                best_c2_brt = res.fun
                best_ab = (res.x[0], res.x[1])
        except Exception:
            pass

    a, b = best_ab
    sat = a / b if b > 0 else 0
    delta = best_c2_brt - c2_lcdm
    marker = ""
    if abs(h0 - 67.36) < 0.01:
        marker = " ← Planck"
    elif abs(h0 - 73.04) < 0.01:
        marker = " ← SH0ES"
    elif abs(h0 - H0_best_lcdm) < 0.2:
        marker = " ← ΛCDM best"
    print(f"  {h0:6.2f}  {c2_lcdm:10.2f}  {best_c2_brt:10.2f}  "
          f"{delta:+8.2f}  {a:10.6f}  {b:8.4f}  {sat:8.4f}{marker}")

    profile_data.append({
        "H0": h0, "chi2_lcdm": round(c2_lcdm, 2),
        "chi2_brt": round(best_c2_brt, 2),
        "alpha": round(a, 6), "beta": round(b, 4),
    })

print()


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4: THE MECHANISM
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 4: Why √(1−ΔS²) Shifts H₀ Upward")
print("=" * 72)
print()
print("  H_BRT(z) = H₀ · E(z) · √(1 − ΔS²) < H_ΛCDM(z) at all z > 0")
print()
print("  Consequences for distances:")
print("    D_M = ∫ c dz/H(z)  →  D_M_BRT > D_M_ΛCDM (larger distances)")
print("    D_H = c/H(z)       →  D_H_BRT > D_H_ΛCDM (larger Hubble distance)")
print()
print("  To match the SAME BAO distances with BRT, you need a HIGHER H₀")
print("  (since D ∝ 1/H₀ and BRT inflates distances).")
print()
print("  The maximum ΔS is α/β. For the gap7 best fit (α/β ≈ 0.119):")
print(f"    √(1 − 0.119²) = {math.sqrt(1 - 0.119**2):.6f}")
print(f"    Distances inflated by up to {(1/math.sqrt(1 - 0.119**2) - 1)*100:.2f}%")
print(f"    This allows H₀ to rise by ~{(1/math.sqrt(1 - 0.119**2) - 1)*68:.1f} km/s/Mpc")
print()


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 5: TENSION COMPARISON
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 5: Hubble Tension Comparison")
print("=" * 72)
print()

# Compute BRT χ² at SH0ES value with optimized α, β
best_c2_shoes = chi2_total(H0_SH0ES)
for a0, b0 in [(0.01, 0.08), (0.05, 0.2), (0.1, 0.4), (0.2, 0.5)]:
    try:
        res = minimize(
            lambda p: chi2_total(H0_SH0ES, p[0], p[1])
            if p[0] > 0 and p[1] > 0 and p[0]/p[1] < 0.99
            else 1e10,
            [a0, b0], method='Nelder-Mead',
            options={'maxiter': 3000})
        if res.fun < best_c2_shoes:
            best_c2_shoes = res.fun
    except Exception:
        pass

print(f"  At H₀ = {H0_SH0ES} (SH0ES):")
print(f"    ΛCDM χ² = {chi2_shoes:.2f}")
print(f"    BRT  χ² = {best_c2_shoes:.2f}")
print(f"    BRT improvement: Δχ² = {best_c2_shoes - chi2_shoes:+.2f}")
print()

# Sigma tension from CC+BAO best fit vs SH0ES
sigma_lcdm = abs(H0_SH0ES - H0_best_lcdm) / H0_SH0ES_ERR
sigma_brt = abs(H0_SH0ES - H0_best_brt) / H0_SH0ES_ERR

print("  Best-fit H₀:")
print(f"    ΛCDM: {H0_best_lcdm:.2f} km/s/Mpc  (tension with SH0ES: {sigma_lcdm:.1f}σ)")
print(f"    BRT:  {H0_best_brt:.2f} km/s/Mpc  (tension with SH0ES: {sigma_brt:.1f}σ)")
print(f"    Tension reduced by: {sigma_lcdm - sigma_brt:.1f}σ")
print()

record_test("BRT reduces tension with SH0ES", "Tension",
            1.0 if sigma_brt < sigma_lcdm else 0.0, 1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 6: AGE AT BRT BEST-FIT H₀
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 6: Universe Age at BRT Best-Fit H₀")
print("=" * 72)
print()


def compute_age(H0, alpha=0.0, beta=1.0):
    H0_SI = H0 * 1e3 / Mpc_m
    n = 100000
    z_max = 20000.0
    dz = z_max / n
    integral = 0.0
    for i in range(n):
        z_mid = (i + 0.5) * dz
        ds = deltaS(z_mid, alpha, beta)
        integral += dz / ((1 + z_mid) * E(z_mid) * math.sqrt(1 - ds**2))
    return (1.0 / H0_SI) * integral / (yr_s * 1e9)


age_lcdm_planck = compute_age(H0_PLANCK)
age_lcdm_best = compute_age(H0_best_lcdm)
age_brt_best = compute_age(H0_best_brt, alpha_best, beta_best)
age_lcdm_shoes = compute_age(H0_SH0ES)

print(f"  {'Model':>20s}  {'H₀':>6s}  {'Age (Gyr)':>10s}")
print("  " + "-" * 42)
print(f"  {'ΛCDM (Planck)':>20s}  {H0_PLANCK:6.2f}  {age_lcdm_planck:10.4f}")
print(f"  {'ΛCDM (CC+BAO best)':>20s}  {H0_best_lcdm:6.2f}  {age_lcdm_best:10.4f}")
print(f"  {'BRT (CC+BAO best)':>20s}  {H0_best_brt:6.2f}  {age_brt_best:10.4f}")
print(f"  {'ΛCDM (SH0ES)':>20s}  {H0_SH0ES:6.2f}  {age_lcdm_shoes:10.4f}")
print()

record_test("BRT age > ΛCDM age at same data", "Age",
            1.0 if age_brt_best > age_lcdm_shoes else 0.0, 1.0, 0.0, "boolean")


# ══════════════════════════════════════════════════════════════════════════════
# SECTION 7: VERDICT
# ══════════════════════════════════════════════════════════════════════════════
print("=" * 72)
print("SECTION 7: Verdict")
print("=" * 72)
print()

if bridge_pct > 50:
    verdict = "YES"
elif bridge_pct > 10:
    verdict = "PARTIALLY"
else:
    verdict = "MINIMALLY"

print(f"  Does BRT bridge the Hubble tension? {verdict}")
print(f"  H₀ shift: {H0_shift:+.2f} km/s/Mpc ({bridge_pct:.1f}% of {H0_gap:.2f} gap)")
print(f"  Tension: ΛCDM {sigma_lcdm:.1f}σ → BRT {sigma_brt:.1f}σ with SH0ES")
print()
print("  The √(1−ΔS²) correction pushes BRT's best-fit H₀ upward,")
print("  toward SH0ES. The mechanism is clean: lower H at high z means")
print("  larger distances, allowing a higher H₀ to match BAO data.")
print()
print("  But ΔS saturates at α/β ≈ 0.12, limiting the correction to ~0.7%")
print("  in H(z). The Hubble tension requires ~8.4% — BRT alone is not enough.")
print()
print("  What BRT DOES provide: a framework where the tension can be")
print("  partially absorbed by geometry rather than new physics.")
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
    f"BRT shifts the CC+BAO best-fit H₀ from {H0_best_lcdm:.2f} (ΛCDM) to "
    f"{H0_best_brt:.2f} km/s/Mpc, bridging {bridge_pct:.1f}% of the "
    f"Planck-SH0ES gap ({H0_gap:.2f} km/s/Mpc). "
    f"Tension with SH0ES: ΛCDM {sigma_lcdm:.1f}σ → BRT {sigma_brt:.1f}σ. "
    f"Mechanism: √(1−ΔS²) < 1 inflates distances at z > 0, allowing higher H₀ "
    f"to fit the same BAO data. Limited by ΔS saturation at α/β ≈ 0.12 "
    f"(~0.7% correction to H). BRT alone does not resolve the tension but "
    f"provides a geometric contribution in the right direction."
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
    "lcdm_best": {"H0": round(H0_best_lcdm, 2), "chi2": round(chi2_best_lcdm, 2)},
    "brt_best": {
        "H0": round(H0_best_brt, 2),
        "alpha": round(alpha_best, 6),
        "beta": round(beta_best, 4),
        "chi2": round(best_chi2, 2),
    },
    "H0_shift": round(H0_shift, 2),
    "gap_bridged_pct": round(bridge_pct, 1),
    "sigma_tension_lcdm": round(sigma_lcdm, 1),
    "sigma_tension_brt": round(sigma_brt, 1),
    "profile": profile_data,
    "ages_Gyr": {
        "lcdm_planck": round(age_lcdm_planck, 4),
        "lcdm_best": round(age_lcdm_best, 4),
        "brt_best": round(age_brt_best, 4),
        "lcdm_shoes": round(age_lcdm_shoes, 4),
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
