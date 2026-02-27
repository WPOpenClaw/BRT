#!/usr/bin/env python3
"""
Gap 1: Compute the integrated rapidity σ(z) from the LQC effective Friedmann equation
and compare to the Padé[1,1] approximation.

The key integrand is: dσ/dz = A / [(1+z) E(z)]
where A = (H₀/M_*)² and E(z) = √(Ω_m(1+z)³ + Ω_Λ)

This is the natural form: the correction modifies the comoving distance element,
and σ accumulates along the photon geodesic.
"""

import numpy as np
from scipy import integrate
from scipy.optimize import minimize_scalar

# Planck 2018
Omega_m = 0.315
Omega_L = 0.685

def E(z):
    return np.sqrt(Omega_m * (1+z)**3 + Omega_L)

def integrand_b(z):
    """dσ/dz (divided by A) = 1/((1+z) E(z))"""
    return 1.0 / ((1+z) * E(z))

def sigma_exact(z, A):
    """Exact integral σ(z) = A × ∫₀ᶻ dz'/((1+z')E(z'))"""
    result, _ = integrate.quad(integrand_b, 0, z)
    return A * result

def pade(z, alpha, beta):
    """Padé[1,1] approximation"""
    return alpha * z / (1 + beta * z)

# ─── Section 1: Compute the integral I(z) ───
print("=" * 70)
print("SECTION 1: Integral I(z) = ∫₀ᶻ dz'/((1+z')E(z'))")
print("=" * 70)
print(f"{'z':>5s}  {'I(z)':>8s}  {'dI/dz':>8s}")
zvals = [0.1, 0.5, 1.0, 2.0, 5.0, 8.0, 10.0, 12.0, 15.0, 20.0, 50.0, 100.0, 1000.0]
I_vals = {}
for z in zvals:
    I_val, _ = integrate.quad(integrand_b, 0, z)
    dI = integrand_b(z)
    I_vals[z] = I_val
    print(f"{z:5.1f}  {I_val:8.4f}  {dI:8.5f}")

# Asymptotic value
I_inf, _ = integrate.quad(integrand_b, 0, 10000)
print(f"\nI(∞) ≈ {I_inf:.6f}")

# ─── Section 2: Three coherence regimes ───
print()
print("=" * 70)
print("SECTION 2: Why Naive Planck-Cell Accumulation Fails")
print("=" * 70)

rho_cosmo = 9.47e-27    # kg/m³ (current matter+Λ density)
rho_c_LQC = 2.1e96      # kg/m³ (LQC critical density, ~0.41 ρ_Pl)
delta_sigma = np.sqrt(rho_cosmo / rho_c_LQC)

print(f"\nInstantaneous LQC correction:")
print(f"  ρ_cosmo = {rho_cosmo:.2e} kg/m³")
print(f"  ρ_c     = {rho_c_LQC:.2e} kg/m³")
print(f"  δσ = √(ρ/ρ_c) = {delta_sigma:.2e}")

# Regime (a): Coherent — single crossing
# Photon crosses entire Hubble volume = one coherent accumulation
print(f"\n(a) Coherent accumulation (N=1 Hubble crossing):")
print(f"    σ ~ δσ × 1 = {delta_sigma:.2e}")
print(f"    → 61 orders of magnitude too small")

# Regime (b): Random walk — N Planck-length steps
# Number of Planck lengths in Hubble distance
L_Pl = 1.616e-35  # m (Planck length)
d_H = 1.374e26    # m (Hubble distance c/H₀ ≈ 4.4 Gpc)
N_Planck = d_H / L_Pl
sigma_rw = np.sqrt(N_Planck) * delta_sigma

print(f"\n(b) Random walk (N = d_H/l_Pl Planck cells):")
print(f"    N = d_H/l_Pl = {N_Planck:.2e}")
print(f"    σ ~ √N × δσ = {sigma_rw:.2e}")
print(f"    → {np.log10(0.03/sigma_rw):.0f} orders of magnitude too small")

# Regime (c): Partial coherence — M correlated cells of length L_corr
# Even with L_corr ~ 1 Mpc = 3.086e22 m
L_corr = 3.086e22  # 1 Mpc in meters
N_corr = d_H / L_corr
sigma_partial = N_corr * delta_sigma

print(f"\n(c) Partial coherence (L_corr ~ 1 Mpc):")
print(f"    N_corr = d_H/L_corr = {N_corr:.2e}")
print(f"    σ ~ N_corr × δσ = {sigma_partial:.2e}")
print(f"    → {np.log10(0.03/sigma_partial):.0f} orders of magnitude too small")

print(f"\nConclusion: No arrangement of Planck-density cells produces σ ~ 0.01--0.1.")
print(f"An effective IR scale M_* ≪ M_Pl is required.")

# ─── Section 3: Explicit Taylor coefficients ───
print()
print("=" * 70)
print("SECTION 3: Taylor Expansion of I(z) and Padé Matching")
print("=" * 70)

# I(z) = ∫₀ᶻ dz'/((1+z')E(z'))
# Expand integrand around z=0:
# 1/((1+z)E(z)) = 1 - z(1 + E'(0)/E(0)) + O(z²)
# E(0) = 1, E'(0) = 3Ω_m/(2E(0)) = 3×0.315/2 = 0.4725
# So integrand ≈ 1 - (1 + 0.4725)z + O(z²)
# I(z) ≈ z - (1 + 0.4725)/2 × z² + O(z³) = z - c₂z² + O(z³)

Ep0 = 3 * Omega_m / 2  # E'(0) = 0.4725
c2 = (1 + Ep0) / 2     # 0.7363

# For c₃, we need the second derivative of the integrand at z=0
# d²/dz² [1/((1+z)E(z))] at z=0
# Let f(z) = 1/((1+z)E(z))
# f(0) = 1, f'(0) = -(1 + E'(0)) = -1.4725
# f''(0): E''(0) = (9Ω_m²/4 - 3Ω_m)/2 + 3Ω_m/2 = ...
# Numerical: compute f''(0) by finite differences
dz = 1e-6
f0 = integrand_b(0.0)
f1 = integrand_b(dz)
f2 = integrand_b(2*dz)
fp0 = (f1 - f0) / dz
fpp0 = (f2 - 2*f1 + f0) / dz**2

# I(z) = f(0)z + f'(0)z²/2 + f''(0)z³/6 + ...
c1 = f0             # = 1
c2_num = -fp0 / 2   # should match c2 above
c3_num = fpp0 / 6

print(f"\nIntegrand f(z) = 1/((1+z)E(z)):")
print(f"  f(0)  = {f0:.6f}")
print(f"  f'(0) = {fp0:.6f}  (analytic: -(1 + E'(0)) = {-(1 + Ep0):.6f})")
print(f"  f''(0) = {fpp0:.4f}")
print()
print(f"Taylor expansion: I(z) = z - c₂z² + c₃z³ + ...")
print(f"  c₁ = 1 (exact)")
print(f"  c₂ = (1 + 3Ωₘ/2)/2 = {c2:.6f}  (numerical: {c2_num:.6f})")
print(f"  c₃ = {c3_num:.6f}")
print()

# Padé[1,1] matching: P(z) = z/(1+βz) = z - βz² + β²z³ - ...
# Match c₂: β = c₂ = 0.7363
beta_taylor = c2
print(f"Padé[1,1] matching: P(z) = z/(1 + βz)")
print(f"  Match at O(z²): β_Taylor = c₂ = {beta_taylor:.4f}")
print(f"  Padé O(z³) coefficient: β² = {beta_taylor**2:.4f}")
print(f"  Exact O(z³) coefficient: c₃ = {c3_num:.4f}")
print(f"  O(z³) mismatch: {abs(beta_taylor**2 - c3_num):.4f} (Padé overestimates)")
print()

# ─── Section 4: Padé error table (β = 0.50, 0.74, 0.98) ───
print("=" * 70)
print("SECTION 4: Padé Error Table")
print("=" * 70)

betas_compare = [0.50, 0.74, 0.98]
z_test = [0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 20.0]

header = f"{'z':>5s}  {'I(z)':>8s}"
for b in betas_compare:
    header += f"  {'P(β=%.2f)' % b:>10s}  {'err%%':>7s}"
print(header)

for z in z_test:
    I_val = I_vals.get(z, integrate.quad(integrand_b, 0, z)[0])
    row = f"{z:5.1f}  {I_val:8.5f}"
    for b in betas_compare:
        P_val = z / (1 + b * z)
        err = 100 * (P_val - I_val) / I_val if I_val > 0 else 0
        row += f"  {P_val:10.5f}  {err:7.2f}"
    print(row)

# ─── Section 5: Optimal Padé by least-squares ───
print()
print("=" * 70)
print("SECTION 5: Optimal Padé β")
print("=" * 70)

def pade_error(beta, z_max=20):
    """RMS relative error of Padé vs integral"""
    zs = np.linspace(0.1, z_max, 100)
    errs = []
    for z in zs:
        I_val, _ = integrate.quad(integrand_b, 0, z)
        P_val = z / (1 + beta * z)
        if I_val > 0:
            errs.append(((P_val - I_val) / I_val)**2)
    return np.sqrt(np.mean(errs))

result = minimize_scalar(pade_error, bounds=(0.1, 2.0), method='bounded')
beta_opt = result.x
err_opt = result.fun
print(f"\nOptimal β (minimize RMS error over z ∈ [0.1, 20]): β = {beta_opt:.4f}")
print(f"RMS relative error: {err_opt*100:.3f}%")

# Error for each β
for b in betas_compare:
    err = pade_error(b)
    print(f"  β = {b:.2f}: RMS error = {err*100:.2f}%")

# ─── Section 6: f_LQC(z) = E(z)^{2n} variant ───
print()
print("=" * 70)
print("SECTION 6: Generalized f_LQC(z) = E(z)^{2n}")
print("=" * 70)

for n_val in [0, 1, 2]:
    def integrand_n(z, n=n_val):
        return E(z)**(2*n) / ((1+z) * E(z))

    I_n_inf, _ = integrate.quad(integrand_n, 0, 10000)

    # Taylor coefficient for Padé matching
    # f_n(z) = E(z)^{2n}/((1+z)E(z)) = E(z)^{2n-1}/(1+z)
    # f_n(0) = 1 for any n
    dz = 1e-6
    f0_n = integrand_n(1e-10)
    f1_n = integrand_n(dz)
    f2_n = integrand_n(2*dz)
    fp0_n = (f1_n - f0_n) / dz
    c2_n = -fp0_n / 2

    print(f"\nn = {n_val}: f_LQC(z) = E(z)^{{{2*n_val}}}")
    print(f"  I_n(∞) = {I_n_inf:.4f}")
    print(f"  β_Taylor(n={n_val}) = {c2_n:.4f}")
    print(f"  Saturation at α=0.03: ΔS(∞) = 0.03/{c2_n:.4f} = {0.03/c2_n:.4f}" if c2_n > 0 else "  Divergent (no saturation)")

# ─── Section 7: Connection to M_* ───
print()
print("=" * 70)
print("SECTION 7: M_* Scale")
print("=" * 70)

H0_si = 2.184e-18  # s⁻¹
hbar = 1.055e-34    # J·s
eV = 1.602e-19      # J
M_Pl_eV = 1.221e28  # eV (Planck mass)
H0_eV = hbar * H0_si / eV  # Hubble energy in eV

print(f"\nℏH₀ = {H0_eV:.3e} eV")
print(f"M_Pl = {M_Pl_eV:.3e} eV")
print()

for alpha_val in [0.02, 0.03, 0.04]:
    M_star = H0_eV / np.sqrt(alpha_val)
    ratio = M_star / M_Pl_eV
    print(f"α = {alpha_val}: M_* = {M_star:.3e} eV = {M_star/H0_eV:.2f} ℏH₀ = {ratio:.3e} M_Pl")

# ─── Section 8: TikZ data for updated figure ───
print()
print("=" * 70)
print("SECTION 8: TikZ Data Points for Figure")
print("=" * 70)

alpha_ref = 0.03
z_tikz = np.concatenate([np.linspace(0, 3, 7), np.linspace(4, 20, 9)])

print("\n% Blue thick: Padé with β=0.50 (fiducial)")
for z in z_tikz:
    ds = pade(z, alpha_ref, 0.50)
    print(f"{z:.1f} {ds:.5f}")

print("\n% Green dashed: Exact numerical integral × α")
for z in z_tikz:
    I_val, _ = integrate.quad(integrand_b, 0, z)
    ds = alpha_ref * I_val
    print(f"{z:.1f} {ds:.5f}")

print("\n% Orange dotted: Padé with β=0.74 (Taylor-matched)")
for z in z_tikz:
    ds = pade(z, alpha_ref, 0.74)
    print(f"{z:.1f} {ds:.5f}")

# ─── Section 9: Paper formulas summary ───
print()
print("=" * 70)
print("SECTION 9: Summary for Paper")
print("=" * 70)
print(f"\nα = (ℏH₀ / M_*c²)²")
print(f"β_Taylor = c₂ = {c2:.4f} (from matching I(z) at z=0)")
print(f"β_optimal = {beta_opt:.4f} (least-squares over z ∈ [0.1, 20])")
print(f"β_paper = 0.50 (fiducial, parametrizes effective f_LQC ≠ 1)")
print()
print(f"Key observation: β=0.50 vs β_Taylor=0.74")
print(f"  β=0.50 raises saturation α/β from 0.041 to 0.060")
print(f"  ΔS(z=12): β=0.50 → {pade(12, 0.03, 0.50):.4f}, β=0.74 → {pade(12, 0.03, 0.74):.4f}")
print(f"  The lower β is consistent with f_LQC(z) > 1 at high z,")
print(f"  which enhances corrections and slows convergence.")
