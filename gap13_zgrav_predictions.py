#!/usr/bin/env python3
"""
Gap 13: Maximum Gravitational Redshift Predictions from Bounded Drift

Because ΔS < 1 for all systems, BRT predicts a finite maximum gravitational
redshift for every astrophysical environment. This is a direct, testable
consequence of the effective metric g_μν = (1 - ΔS) η_μν.

Gravitational redshift: z_grav = 1/√(1 - ΔS) - 1
Time compression:       T^c    = 1/(1 - ΔS)

Testable with: EHT spectra, X-ray iron Kα lines, NS surface redshifts.
"""

import json
import numpy as np
from pathlib import Path

# ─── BRT parameters from SOURCE_OF_TRUTH.md ───
alpha = 0.03
beta = 0.50

def delta_s_cosmo(z):
    """Cosmological ΔS from Padé ansatz."""
    return alpha * z / (1 + beta * z)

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
    ("Cosmological (z=1)",     delta_s_cosmo(1.0),  "Padé: αz/(1+βz)",       "SNe Ia distance residuals"),
    ("Cosmological (z=5)",     delta_s_cosmo(5.0),  "Padé: αz/(1+βz)",       "High-z BAO"),
    ("Cosmological (z=12)",    delta_s_cosmo(12.0), "Padé: αz/(1+βz)",       "JWST galaxy masses"),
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

print()
print("At z=12 (JWST regime): ΔS ≈ 0.051, z_grav correction ≈ 2.6%")
print("At z=14: ΔS ≈ 0.053, z_grav correction ≈ 2.8%")
print("These corrections are within the systematic uncertainty of JWST")
print("mass estimates and could explain the 'too massive' galaxy tension.")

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
    "parameters": {"alpha": alpha, "beta": beta},
    "domain_predictions": domain_results,
    "ns_comparison": {"compactness": round(compactness, 6), "z_gr": round(z_gr, 4),
        "z_brt": round(z_brt, 6), "brt_correction_pct": round(ds_ns / compactness * 100, 2)},
    "cosmological_zgrav": cosmo_results,
}
out_path = RESULTS_DIR / "gap13_zgrav_predictions.json"
with open(out_path, "w") as f:
    json.dump(output, f, indent=2)
print(f"\n  Results -> {out_path}")
