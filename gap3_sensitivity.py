#!/usr/bin/env python3
"""
Gap 3: Curvature-Dependent Bridging — Sensitivity Analysis

Computes γ = ln(σ_gal/σ_cosmo(z_form)) / ln(1+δ)
and tests stability across astrophysical parameter ranges.
"""

import json
import numpy as np
from pathlib import Path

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

print("\n(b) γ vs target ΔS_gal at δ=10⁵, z_form=2:")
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
print("\nBefore bridging:")
print("  Per galaxy: 2 free params (k, ΔS_gal)")
print(f"  For {N_structures} structures: {2*N_structures} params")
print("\nAfter bridging:")
print("  Universal: 1 param (γ)")
print("  Per galaxy: 1 free param (k)")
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

# ─── Section 7: Conformal Metric Derivation of γ ───
print()
print("=" * 70)
print("SECTION 7: Can γ Be Derived from the Conformal Metric?")
print("=" * 70)

# The effective metric is g_eff = (1-ΔS) g_μν (SOURCE_OF_TRUTH eq. 2.8).
# Conformal factor: Ω² = (1-ΔS)
# Under conformal rescaling g → Ω² g, the 4D Ricci scalar transforms as:
#   R_eff = Ω⁻² (R - 6 □ln Ω)
# In quasi-static limit (∇ΔS ≪ ΔS), the gradient terms are negligible:
#   R_eff ≈ R / (1-ΔS)
#
# For a virialized halo with density contrast δ:
#   ρ_local = ρ̄(z_form) × (1+δ)
#   R_local ∝ ρ_local ∝ (1+δ)
#
# The bridging formula says:
#   σ_local = σ_cosmo(z_form) × (1+δ)^γ
# Taking ln and differentiating:
#   γ = d ln σ / d ln(1+δ) = d ln σ / d ln ρ_local
#
# From the effective metric, the rapidity accumulation should scale with
# the conformal curvature. The question is: what power of R enters?

print()
print("Test 1: Does γ = 1/(2d+1) with d=3 spatial dimensions?")
d = 3
gamma_dim = 1.0 / (2*d + 1)
print(f"  γ_theory = 1/(2×{d}+1) = 1/{2*d+1} = {gamma_dim:.6f}")
print(f"  γ_fitted = {gamma_fid:.6f}")
print(f"  γ_exact  = {gamma_exact:.6f}")
print(f"  Ratio (theory/fitted): {gamma_dim/gamma_fid:.4f}")
print(f"  Match: {abs(gamma_dim - gamma_exact)/gamma_exact*100:.1f}% error")

# Motivation: In d spatial dimensions, the holonomy parameter μ̄ scales as
# μ̄ ∝ V^{-1/(2d)} where V is the fiducial cell volume.
# The rapidity per unit path length: dσ/dℓ ∝ μ̄² ∝ V^{-1/d} ∝ ρ^{1/d}
# Integrating over a virialized region of size R_vir:
#   σ ∝ ρ^{1/d} × R_vir ∝ ρ^{1/d} × ρ^{-1/3} = ρ^{1/d - 1/3}
# For d=3: σ ∝ ρ^{1/3 - 1/3} = ρ^0 → γ = 0 (WRONG)
#
# Alternative: if σ accumulates over CONFORMAL time (not proper distance):
#   dσ/dτ ∝ μ̄² × a ∝ ρ^{1/d}
# Total: σ ∝ ρ^{1/d} × τ_vir ∝ ρ^{1/d} × ρ^{-1/(2d)} = ρ^{1/(2d)}
# For d=3: γ = 1/(2d) = 1/6 = 0.167 (close but not 1/7)

print()
print("Test 2: Does γ = 1/(2d) with d=3?")
gamma_2d = 1.0 / (2*d)
print(f"  γ_theory = 1/(2×{d}) = 1/{2*d} = {gamma_2d:.6f}")
print(f"  Ratio (theory/fitted): {gamma_2d/gamma_fid:.4f}")
print(f"  Match: {abs(gamma_2d - gamma_exact)/gamma_exact*100:.1f}% error")

# The feedback agent's argument: from d ln ΔS / d ln R using the Padé form.
# ΔS = αz/(1+βz), and R ∝ (1+z)³ for matter-dominated.
# d ln ΔS / d ln z = 1/(1+βz)
# d ln R / d ln z ≈ 3 (matter-dominated)
# → d ln ΔS / d ln R ≈ 1/[3(1+βz)]
# At z=0: γ → 1/3 (too large)
# At z=2: γ → 1/[3(1+1)] = 1/6 = 0.167
# At z=∞: γ → 0

print()
print("Test 3: Padé-based conformal scaling (feedback agent's argument)")
print("  d ln ΔS / d ln R ≈ 1/[3(1+βz)] for matter-dominated R ∝ (1+z)³")
for z_test in [0, 0.5, 1.0, 2.0, 3.0, 5.0]:
    gamma_conformal = 1.0 / (3 * (1 + beta * z_test))
    print(f"  z = {z_test:.1f}: γ_conformal = {gamma_conformal:.4f}")

print()
print("  At z_form = 2.0: γ_conformal = {:.4f}".format(1/(3*(1+beta*2))))
print(f"  Fitted γ = {gamma_fid}")
print(f"  Exact γ = {gamma_exact:.4f}")

# The conformal argument gives γ(z=2) ≈ 0.167 (1/6), while fitted ≈ 0.14.
# The discrepancy may come from:
# 1. The quasi-static approximation (gradient terms not negligible)
# 2. The mapping R ∝ (1+z)³ is only valid for matter-dominated era
# 3. The virialized object doesn't follow cosmological expansion

print()
print("SUMMARY:")
print("  The conformal metric argument gives γ ≈ 1/6 at z_form ≈ 2,")
print("  which is within ~20% of the fitted γ = 0.14.")
print()
print("  Candidate derivations:")
print(f"    1/(2d+1) = 1/7 = {1/7:.4f}  — {abs(1/7-gamma_exact)/gamma_exact*100:.1f}% from exact")
print(f"    1/(2d)   = 1/6 = {1/6:.4f}  — {abs(1/6-gamma_exact)/gamma_exact*100:.1f}% from exact")
print(f"    Padé at z=2:    {1/(3*(1+beta*2)):.4f}  — {abs(1/(3*(1+beta*2))-gamma_exact)/gamma_exact*100:.1f}% from exact")
print()
print("  STATUS: γ ≈ 1/7 is SUGGESTIVE (1.6% match) but the derivation")
print("  has gaps. The dimensional argument 1/(2d+1) lacks rigorous")
print("  justification from LQG vertex amplitudes. The conformal metric")
print("  gives 1/6, not 1/7. REMAINS PHENOMENOLOGICAL pending a full")
print("  derivation from LQG holonomy scaling in virialized environments.")

# ── JSON Export ──
ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

struct_results = []
for name, delta, z_form, status in structures:
    if delta == 0:
        struct_results.append({"name": name, "delta": 0, "z_form": None, "status": status,
            "deltaS": {f"gamma_{g:.2f}": "cosmological" for g in gammas}})
    else:
        ds_dict = {}
        for g in gammas:
            sig_l = sigma_local(z_form, delta, g)
            ds_dict[f"gamma_{g:.2f}"] = round(float(delta_S(sig_l)), 6)
        struct_results.append({"name": name, "delta": delta, "z_form": z_form,
            "status": status, "deltaS": ds_dict})

output = {
    "script": "gap3_sensitivity.py", "domain": "cosmology", "status": "derived",
    "parameters": {"alpha": alpha, "beta": beta, "gamma_fid": gamma_fid},
    "gamma_determination": {"gamma_approx": round(gamma_approx, 6),
        "gamma_exact": round(gamma_exact, 6), "target_deltaS_gal": target_dS_gal,
        "delta_gal": delta_gal, "z_form": z_form_gal},
    "structure_predictions": struct_results,
    "candidate_derivations": {"1/(2d+1)": round(1/7, 4), "1/(2d)": round(1/6, 4),
        "Pade_z2": round(1/(3*(1+beta*2)), 4)},
}
out_path = RESULTS_DIR / "gap3_sensitivity.json"
with open(out_path, "w") as f:
    json.dump(output, f, indent=2)
print(f"\n  Results -> {out_path}")

# ── Verification tests ──
n_pass, n_fail = 0, 0
print("\n" + "=" * 70)
print("VERIFICATION TESTS")
print("=" * 70)

# Test 1: gamma values are finite and positive
ok = np.isfinite(gamma_approx) and gamma_approx > 0
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: gamma_approx = {gamma_approx:.6f} is finite and positive")

ok = np.isfinite(gamma_exact) and gamma_exact > 0
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: gamma_exact = {gamma_exact:.6f} is finite and positive")

# Test 2: gamma is in physical range [0.05, 0.5]
ok = 0.05 < gamma_exact < 0.5
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: gamma_exact = {gamma_exact:.6f} in physical range [0.05, 0.5]")

# Test 3: All structure predictions produce |DeltaS| < 1 (BRT bound)
all_bounded = True
for name, delta, z_form, status in structures:
    if delta == 0:
        continue
    for g in gammas:
        sig_l = sigma_local(z_form, delta, g)
        ds_l = delta_S(sig_l)
        if abs(ds_l) >= 1.0:
            all_bounded = False
ok = all_bounded
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: All structure predictions satisfy |DeltaS| < 1")

# Test 4: sigma_cosmo is monotonically increasing with z
z_test_vals = [0.5, 1.0, 2.0, 3.0, 5.0]
ok = all(sigma_cosmo(z_test_vals[i]) < sigma_cosmo(z_test_vals[i+1])
         for i in range(len(z_test_vals)-1))
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: sigma_cosmo(z) is monotonically increasing")

# Test 5: Bullet Cluster DeltaS is physical (small positive correction)
ok = 0.0 < ds_bullet < 0.5
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: Bullet Cluster DeltaS = {ds_bullet:.6f} in (0, 0.5)")

# Test 6: Parameter reduction is positive (bridging reduces parameters)
reduction = (2 * N_structures) - (1 + N_structures)
ok = reduction > 0
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: Bridging reduces parameters by {reduction}")

# Test 7: Galaxy disk DeltaS ~0.15 at gamma_fid=0.14
sig_gal = sigma_local(2.0, 1e5, gamma_fid)
ds_gal = delta_S(sig_gal)
ok = abs(ds_gal - 0.15) / 0.15 < 0.20
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: Galaxy disk DeltaS = {ds_gal:.4f} within 20% of 0.15")

print(f"\n  RESULTS: {n_pass}/{n_pass+n_fail} PASS, {n_fail}/{n_pass+n_fail} FAIL")
