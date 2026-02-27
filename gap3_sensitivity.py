#!/usr/bin/env python3
"""
Gap 3: Curvature-Dependent Bridging — Sensitivity Analysis

Computes γ = ln(σ_gal/σ_cosmo(z_form)) / ln(1+δ)
and tests stability across astrophysical parameter ranges.
"""

import numpy as np

# ─── BRT parameters ───
alpha = 0.03
beta = 0.50

def sigma_cosmo(z):
    """Cosmological rapidity at redshift z (Padé form)"""
    return alpha * z / (1 + beta * z)

def delta_S(sigma):
    """Bounded drift from rapidity"""
    return np.tanh(sigma)

def sigma_local(z_form, delta, gamma):
    """Local rapidity from bridging formula"""
    return sigma_cosmo(z_form) * (1 + delta)**gamma

# ─── Section 1: γ determination ───
print("=" * 70)
print("SECTION 1: Determination of γ")
print("=" * 70)

target_dS_gal = 0.15
target_sigma_gal = np.arctanh(target_dS_gal)
delta_gal = 1e5
z_form_gal = 2.0
sigma_c_z2 = sigma_cosmo(z_form_gal)

# Using tanh ≈ σ for small σ:
gamma_approx = np.log(target_dS_gal / sigma_c_z2) / np.log(1 + delta_gal)
# Using exact arctanh:
gamma_exact = np.log(target_sigma_gal / sigma_c_z2) / np.log(1 + delta_gal)

print(f"\nTarget: ΔS_gal = {target_dS_gal}")
print(f"  σ_gal = arctanh({target_dS_gal}) = {target_sigma_gal:.6f}")
print(f"  σ_cosmo(z=2) = {sigma_c_z2:.6f}")
print(f"  δ = {delta_gal:.0e}, z_form = {z_form_gal}")
print(f"\nγ (using ΔS ≈ σ): {gamma_approx:.6f}")
print(f"γ (using arctanh): {gamma_exact:.6f}")
print(f"Difference: {abs(gamma_exact - gamma_approx):.6f} ({abs(gamma_exact-gamma_approx)/gamma_approx*100:.2f}%)")
print(f"\nSmall-σ check: tanh({target_dS_gal}) = {np.tanh(target_dS_gal):.6f} vs {target_dS_gal}")
print(f"  Relative error: {abs(np.tanh(target_dS_gal) - target_dS_gal)/target_dS_gal*100:.2f}%")

gamma_fid = 0.14  # Rounded fiducial

# ─── Section 2: Expanded structure table ───
print()
print("=" * 70)
print("SECTION 2: Expanded Structure Predictions")
print("=" * 70)

structures = [
    ("Cosmological background",    0,      None, "Input"),
    ("Dwarf galaxy (δ~10³)",       1e3,    3.0,  "Predicted"),
    ("Galaxy disk (MW-class)",     1e5,    2.0,  "Fitted (γ)"),
    ("Galaxy outskirts (δ~10³)",   1e3,    2.0,  "Predicted"),
    ("Massive elliptical (δ~10⁴)", 1e4,    4.0,  "Predicted"),
    ("Cluster core (Bullet)",      5e3,    0.3,  "Predicted"),
    ("Cluster outskirts",          500,    0.3,  "Predicted"),
]

gammas = [0.12, 0.14, 0.16]

header = f"{'Structure':>32s}  {'δ':>8s}  {'z_f':>4s}"
for g in gammas:
    header += f"  {'ΔS(γ=%.2f)' % g:>12s}"
header += f"  {'Status':>12s}"
print(header)
print("-" * len(header))

for name, delta, z_form, status in structures:
    if delta == 0:
        row = f"{name:>32s}  {'0':>8s}  {'---':>4s}"
        for g in gammas:
            row += f"  {'ΔS_cosmo(z)':>12s}"
        row += f"  {status:>12s}"
    else:
        row = f"{name:>32s}  {delta:8.0e}  {z_form:4.1f}"
        for g in gammas:
            sig_l = sigma_local(z_form, delta, g)
            ds_l = delta_S(sig_l)
            row += f"  {ds_l:12.4f}"
        row += f"  {status:>12s}"
    print(row)

# ─── Section 3: γ sensitivity to inputs ───
print()
print("=" * 70)
print("SECTION 3: γ Sensitivity Analysis")
print("=" * 70)

print("\n(a) γ vs z_form for different δ, target ΔS_gal = 0.15:")
print(f"{'z_form':>6s}  {'γ(δ=10³)':>10s}  {'γ(δ=10⁵)':>10s}  {'γ(δ=10⁷)':>10s}")
for z_f in [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]:
    sc = sigma_cosmo(z_f)
    if sc > 0:
        row = f"{z_f:6.1f}"
        for d in [1e3, 1e5, 1e7]:
            g = np.log(target_dS_gal / sc) / np.log(1 + d)
            row += f"  {g:10.4f}"
        print(row)

print(f"\n(b) γ vs target ΔS_gal at δ=10⁵, z_form=2:")
print(f"{'ΔS_gal':>8s}  {'γ':>8s}")
for ds_target in [0.05, 0.10, 0.12, 0.15, 0.18, 0.20, 0.25, 0.30]:
    sc = sigma_cosmo(2.0)
    g = np.log(ds_target / sc) / np.log(1 + 1e5)
    print(f"{ds_target:8.2f}  {g:8.4f}")

# ─── Section 4: Parameter counting ───
print()
print("=" * 70)
print("SECTION 4: Parameter Counting")
print("=" * 70)

N_structures = 5  # example: MW disk, outskirts, Bullet core, outskirts, dwarf
print(f"\nBefore bridging:")
print(f"  Per galaxy: 2 free params (k, ΔS_gal)")
print(f"  For {N_structures} structures: {2*N_structures} params")
print(f"\nAfter bridging:")
print(f"  Universal: 1 param (γ)")
print(f"  Per galaxy: 1 free param (k)")
print(f"  For {N_structures} structures: {1 + N_structures} params")
print(f"\nReduction: {2*N_structures} → {1 + N_structures} = saved {N_structures - 1} params")

# ─── Section 5: Bullet Cluster verification ───
print()
print("=" * 70)
print("SECTION 5: Bullet Cluster Verification")
print("=" * 70)

delta_bullet = 5e3
z_form_bullet = 0.296  # Bullet Cluster redshift
sig_bullet = sigma_local(z_form_bullet, delta_bullet, gamma_fid)
ds_bullet = delta_S(sig_bullet)

print(f"\nBullet Cluster (z = {z_form_bullet}):")
print(f"  δ = {delta_bullet:.0e}")
print(f"  σ_cosmo({z_form_bullet}) = {sigma_cosmo(z_form_bullet):.6f}")
print(f"  σ_local = {sig_bullet:.6f}")
print(f"  ΔS_local = {ds_bullet:.6f}")
print(f"  Effective mass enhancement: 1/(1-ΔS) = {1/(1-ds_bullet):.4f} ({ds_bullet/(1-ds_bullet)*100:.2f}%)")

# ─── Section 6: LaTeX table output ───
print()
print("=" * 70)
print("SECTION 6: LaTeX Table for Paper (γ=0.14)")
print("=" * 70)

print(r"""
\begin{center}
\begin{tabular}{lcccccc}
\toprule
Structure & $\delta$ & $z_{\text{form}}$ & $\Delta S(\gamma\!=\!0.12)$ & $\Delta S(\gamma\!=\!0.14)$ & $\Delta S(\gamma\!=\!0.16)$ & Status \\
\midrule""")

for name, delta, z_form, status in structures:
    if delta == 0:
        print(f"{name} & 0 & --- & \\multicolumn{{3}}{{c}}{{$\\Delta S_{{\\text{{cosmo}}}}(z)$}} & {status} \\\\")
    else:
        vals = []
        for g in gammas:
            sig_l = sigma_local(z_form, delta, g)
            ds_l = delta_S(sig_l)
            vals.append(f"{ds_l:.3f}")
        print(f"{name} & ${delta:.0e}$ & {z_form:.1f} & {vals[0]} & {vals[1]} & {vals[2]} & {status} \\\\")

print(r"""\bottomrule
\end{tabular}
\end{center}""")
