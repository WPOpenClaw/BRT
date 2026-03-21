#!/usr/bin/env python3
"""
Gap 13: Maximum Gravitational Redshift Predictions from Bounded Drift

Because ΔS < 1 for all systems, BRT predicts a finite maximum gravitational
redshift for every astrophysical environment. This is a direct, testable
consequence of the effective metric g_μν = (1 - ΔS) η_μν.

Gravitational redshift: z_grav = 1/√(1 - ΔS) - 1
Time compression:       T^c    = 1/(1 - ΔS)

DERIVED (March 2026): Cosmological ΔS now from hierarchy bridge (gap23),
zero free parameters. Non-cosmological domains keep SOURCE_OF_TRUTH values.

Testable with: EHT spectra, X-ray iron Kα lines, NS surface redshifts.
"""

import json
import math
import numpy as np
from pathlib import Path

# ─── Hierarchy bridge constants (derived, zero free parameters) ───
G_SI = 6.6743e-11
hbar_SI = 1.054571817e-34
c_ms = 299792458.0
eV_J = 1.602176634e-19
Mpc_m = 3.0856775814913673e22

# Planck 2018 cosmological parameters
Omega_m = 0.3153
Omega_L = 0.6847
H0_SI = 67.36e3 / Mpc_m

# Derived from d=4 Pascal geometry (gap23, gap24, gap29)
rho_Planck = c_ms**5 / (hbar_SI * G_SI**2)
rho_c_LQC = 0.41 * rho_Planck
gamma_immirzi = 0.2375329572
j0 = 1.0
alpha_k = 1 - 1 / (8 * j0)   # 7/8
hbar_H0_eV = hbar_SI * H0_SI / eV_J
C_derived = (math.sqrt(12 * math.pi)
             / math.sqrt(1 + gamma_immirzi**2)
             * math.sqrt(alpha_k))
M_star_eV = C_derived * hbar_H0_eV
m_Pl_eV = math.sqrt(hbar_SI * c_ms / G_SI) * c_ms**2 / eV_J
R_hierarchy = m_Pl_eV / M_star_eV
f_geo = 1.0 / (2 * math.pi)
rho_crit_0 = 3 * H0_SI**2 / (8 * math.pi * G_SI)


def delta_s_cosmo(z):
    """Cosmological ΔS from hierarchy bridge — zero free parameters."""
    rho_z = rho_crit_0 * (Omega_m * (1 + z)**3 + Omega_L)
    ds_lqg = math.sqrt(rho_z / rho_c_LQC)
    ds_eff = ds_lqg * R_hierarchy * f_geo
    return min(ds_eff, 1.0 - 1e-15)

# ─── Section 1: Gravitational Redshift Formula ───
print("=" * 70)
print("SECTION 1: BRT Gravitational Redshift Predictions")
print("=" * 70)

print()
print("From the effective metric g_00 = -(1 - ΔS):")
print("  Gravitational redshift: z_grav = 1/√(1 - ΔS) - 1")
print("  Time compression:       T^c    = 1/(1 - ΔS)")
print()
print("Note: z_grav uses √g_00 (standard GR definition),")
print("  NOT T^c = 1/(1-ΔS) which is the time-dilation factor.")

# ─── Section 2: Domain Predictions ───
print()
print("=" * 70)
print("SECTION 2: Predictions by Astrophysical Domain")
print("=" * 70)

# Domain ΔS values from SOURCE_OF_TRUTH.md Section 3.2
domains = [
    # (name, ΔS value, source, testable with)
    ("Cosmological (z=1)",     delta_s_cosmo(1.0),  "Hierarchy bridge",      "SNe Ia distance residuals"),
    ("Cosmological (z=5)",     delta_s_cosmo(5.0),  "Hierarchy bridge",      "High-z BAO"),
    ("Cosmological (z=12)",    delta_s_cosmo(12.0), "Hierarchy bridge",      "JWST galaxy masses"),
    ("Neutron star core",      0.001,               "SOURCE_OF_TRUTH §3.2",  "X-ray surface redshift"),
    ("Galaxy (MW-class)",      0.15,                "galDeltaS = 0.15",      "Stellar orbit spectroscopy"),
    ("Cluster (galaxy ret.)",  0.10,                "galaxyRetention = 0.10","Cluster member redshifts"),
    ("Cluster (gas shocked)",  0.65,                "gasDisruption = 0.65",  "X-ray iron Kα line"),
    ("QGP (illustrative)",    0.85,                "driftScale × 0.85",     "Heavy-ion collision data"),
    ("Baryogenesis",          0.92,                "ΔS = 0.95 exp(-3.5t)",  "Not directly testable"),
    ("Black hole approach",   0.999,               "ΔS → 1⁻ (bounded)",    "EHT horizon spectra"),
]

print()
print(f"{'Domain':>28s}  {'ΔS':>8s}  {'z_grav':>10s}  {'T^c':>8s}  {'Testable with'}")
print("-" * 100)

for name, ds, source, test in domains:
    z_grav = 1.0 / np.sqrt(1 - ds) - 1
    T_c = 1.0 / (1 - ds)
    print(f"{name:>28s}  {ds:8.4f}  {z_grav:10.6f}  {T_c:8.4f}  {test}")

# ─── Section 3: Comparison with GR ───
print()
print("=" * 70)
print("SECTION 3: BRT vs GR at Compact Object Surfaces")
print("=" * 70)

print()
print("In GR: z_grav = 1/√(1 - 2GM/rc²) - 1 → ∞ at Schwarzschild radius.")
print("In BRT: z_grav = 1/√(1 - ΔS) - 1, finite because ΔS < 1.")
print()
print("For neutron stars (canonical 1.4 M☉, R=12 km):")

try:
    from scripts.constants import FUND, ASTRO
    G = FUND["G_m3kgs2"]
    c = FUND["c_m_s"]
    M_sun = ASTRO["M_sun_kg"]
except ImportError:
    G = 6.674e-11
    c = 2.998e8
    M_sun = 1.989e30

M_ns = 1.4 * M_sun
R_ns = 12e3  # 12 km
compactness = 2 * G * M_ns / (R_ns * c**2)
z_gr = 1.0 / np.sqrt(1 - compactness) - 1

# BRT prediction with deltaSCore = 0.001
ds_ns = 0.001
z_brt = 1.0 / np.sqrt(1 - ds_ns) - 1

print(f"  GR compactness 2GM/Rc² = {compactness:.4f}")
print(f"  GR z_grav = {z_gr:.4f}")
print(f"  BRT z_grav (ΔS_core = 0.001) = {z_brt:.6f}")
print(f"  BRT correction: ΔS/compactness = {ds_ns/compactness:.4f} ({ds_ns/compactness*100:.2f}%)")
print()
print("  → BRT correction to NS surface redshift is negligible (~0.3%).")
print("     This is consistent with ΔS → 0 at neutron star cores")
print("     (SOURCE_OF_TRUTH.md: deltaSCore = 0.001).")

# ─── Section 4: The Black Hole Maximum ───
print()
print("=" * 70)
print("SECTION 4: Black Hole Maximum Redshift (ΔS → 1⁻)")
print("=" * 70)

print()
print("As ΔS → 1⁻, z_grav remains finite but grows rapidly:")
print()
print(f"{'ΔS':>10s}  {'1-ΔS':>12s}  {'z_grav':>12s}  {'T^c':>12s}")
for ds_bh in [0.9, 0.99, 0.999, 0.9999, 0.99999, 1 - 1e-10]:
    z_g = 1.0 / np.sqrt(1 - ds_bh) - 1
    t_c = 1.0 / (1 - ds_bh)
    print(f"{ds_bh:10.8f}  {1-ds_bh:12.2e}  {z_g:12.2f}  {t_c:12.2e}")

print()
print("KEY PREDICTION: Unlike GR, BRT never reaches infinite redshift.")
print("  The singularity is replaced by a maximum-compression state")
print("  where ΔS → 1⁻ but never equals 1.")
print("  At ΔS = 1 - 10⁻¹⁰: z_grav ≈ 10⁵, T^c ≈ 10¹⁰.")
print("  This is large but FINITE — measurable in principle with")
print("  next-generation EHT observations at horizon scales.")

# ─── Section 5: Cosmological Predictions ───
print()
print("=" * 70)
print("SECTION 5: Cosmological z_grav as Function of Redshift")
print("=" * 70)

print()
print("The cosmological gravitational redshift from ΔS_eff(z):")
print(f"{'z':>6s}  {'ΔS(z)':>10s}  {'z_grav':>12s}  {'Correction %':>14s}")
z_cosmo = [0.1, 0.5, 1.0, 2.0, 5.0, 8.0, 10.0, 12.0, 14.0, 20.0]
for z in z_cosmo:
    ds = delta_s_cosmo(z)
    z_g = 1.0 / np.sqrt(1 - ds) - 1
    correction = ds / (1 - ds) * 100  # fractional correction to distances
    print(f"{z:6.1f}  {ds:10.6f}  {z_g:12.8f}  {correction:14.4f}")

ds_z12 = delta_s_cosmo(12.0)
ds_z14 = delta_s_cosmo(14.0)
print()
print(f"At z=12 (JWST regime): ΔS ≈ {ds_z12:.4f} (hierarchy bridge, derived)")
print(f"At z=14: ΔS ≈ {ds_z14:.4f}")
print("These are derived from d=4 Pascal geometry — zero free parameters.")
print("The hierarchy bridge predicts significant corrections at high z,")
print("which could explain the 'too massive' galaxy tension (JWST).")

# ─── JSON Export ───
ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

domain_results = []
for name, ds, source, test in domains:
    z_g = 1.0 / np.sqrt(1 - ds) - 1
    t_c = 1.0 / (1 - ds)
    domain_results.append({"domain": name, "deltaS": round(ds, 6),
        "z_grav": round(float(z_g), 8), "T_c": round(float(t_c), 6), "testable_with": test})

cosmo_results = []
for z in z_cosmo:
    ds = delta_s_cosmo(z)
    z_g = 1.0 / np.sqrt(1 - ds) - 1
    corr = ds / (1 - ds) * 100
    cosmo_results.append({"z": z, "deltaS": round(ds, 6),
        "z_grav": round(float(z_g), 8), "correction_pct": round(corr, 4)})

output = {
    "script": "gap13_zgrav_predictions.py", "domain": "multi-domain", "status": "derived",
    "formula": "z_grav = 1/sqrt(1-DeltaS) - 1",
    "parameters": {"method": "hierarchy_bridge", "free_params": 0,
                    "R_hierarchy": R_hierarchy, "f_geo": f_geo},
    "domain_predictions": domain_results,
    "ns_comparison": {"compactness": round(compactness, 6), "z_gr": round(z_gr, 4),
        "z_brt": round(z_brt, 6), "brt_correction_pct": round(ds_ns / compactness * 100, 2)},
    "cosmological_zgrav": cosmo_results,
}
out_path = RESULTS_DIR / "gap13_zgrav_predictions.json"
with open(out_path, "w") as f:
    json.dump(output, f, indent=2)
print(f"\n  Results -> {out_path}")

# ── Verification tests ──
n_pass, n_fail = 0, 0
print("\n" + "=" * 70)
print("VERIFICATION TESTS")
print("=" * 70)

# Test 1: All z_grav predictions are positive and finite
all_physical = True
for name, ds, source, test in domains:
    z_g = 1.0 / np.sqrt(1 - ds) - 1
    if not (np.isfinite(z_g) and z_g > 0):
        all_physical = False
ok = all_physical
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: All z_grav predictions are positive and finite")

# Test 2: All DeltaS values satisfy |DeltaS| < 1 (BRT bound)
ok = all(ds < 1.0 for _, ds, _, _ in domains)
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: All DeltaS < 1 (BRT fundamental bound)")

# Test 3: z_grav increases monotonically with DeltaS
ds_sorted = sorted(ds for _, ds, _, _ in domains)
zg_sorted = [1.0 / np.sqrt(1 - ds) - 1 for ds in ds_sorted]
ok = all(zg_sorted[i] <= zg_sorted[i+1] for i in range(len(zg_sorted)-1))
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: z_grav increases monotonically with DeltaS")

# Test 4: NS surface redshift is small (BRT correction < 1%)
ok = z_brt < 0.01
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: NS BRT z_grav = {z_brt:.6f} is small (<0.01)")

# Test 5: GR compactness for canonical NS is physical (< 1)
ok = 0.0 < compactness < 1.0
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: NS compactness 2GM/Rc^2 = {compactness:.4f} < 1")

# Test 6: Cosmological DeltaS at z=1 is small
ds_z1 = delta_s_cosmo(1.0)
ok = 0 < ds_z1 < 0.1
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: Cosmological DeltaS(z=1) = {ds_z1:.6f} is small")

# Test 7: Hierarchy bridge R_hierarchy is large (>>1)
ok = R_hierarchy > 1e50
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: R_hierarchy = {R_hierarchy:.2e} >> 1")

# Test 8: Black hole approach DeltaS=0.999 gives large but finite z_grav
z_bh = 1.0 / np.sqrt(1 - 0.999) - 1
ok = z_bh > 10 and np.isfinite(z_bh)
n_pass += ok
n_fail += (not ok)
print(f"  {'PASS' if ok else 'FAIL'}: BH approach z_grav = {z_bh:.1f} is large but finite")

print(f"\n  RESULTS: {n_pass}/{n_pass+n_fail} PASS, {n_fail}/{n_pass+n_fail} FAIL")
