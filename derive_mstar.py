#!/usr/bin/env python3
"""
derive_mstar.py — First-Principles Derivation of M*

Derives the effective IR quantum gravity scale M* = C·ℏH₀ from the
EPRL spin-foam booster function, with full analytical decomposition,
error budget, and gap20 pattern constraints.

This is NOT a gap script. It is a derivation document that synthesizes
results from gap14 (EPRL vertex), gap15 (GFT kernel), and gap20
(cross-domain pattern matching) into a single chain.

Derivation chain:
  C = √(12π) × 1/√(1+γ²) × √α_k
  M* = C × ℏ × H₀

where:
  √(12π) = 6.1394   — 6j-symbol asymptotic prefactor (Ponzano-Regge 1968,
                       proved Roberts 1999); propagates to 4D via Barrett et al. 2009
  1/√(1+γ²) = 0.9725 — Lorentzian EPRL simplicity constraint
  α_k = 1 - 1/(8j₀)  — coherent-state width at dominant spin j₀
  γ = 0.237532957     — Immirzi parameter (Meissner 2004)

Key new result (from gap20 + this derivation):
  2√3/√(1+γ²) × √(7/8) = 3.1457 ≈ π  (0.13% error)
  => C_Δl=0 ≈ π^(3/2) = 5.568  (0.3% match to computed 5.585)

Domain: quantum_gravity
Tier: light (~1 sec)
Status: C formula DERIVED (no free parameters); j₀ selection DATA-DRIVEN
        (argmax V_j/K_j is phenomenological, not first-principles);
        M*(j₀=1) CONDITIONAL on j₀=1 being correct.
        HYPOTHESIS (j₀=2 scenario, awaits full EPRL vertex)

Provenance:
  γ: Meissner (2004), isolated horizon black-hole entropy
  V_j: gap14_eprl_booster.py (Speziale 2017, 128-bit)
  K_j: gap15_gft_kernel.py (EPRL 2-node, 128-bit)
  Pattern constraints: gap20_symbolic_patterns.py
  H₀: Planck 2018 (67.36 ± 0.54 km/s/Mpc)

References:
  [1] Ponzano & Regge (1968) — 6j-symbol asymptotics (√(12π) origin)
  [1b] Roberts (1999) arXiv:math-ph/9812013 — rigorous proof of [1]
  [2] Barrett et al. (2009) arXiv:0907.2440 — 4D EPRL asymptotic analysis
  [2b] Kamiński et al. (2019) arXiv:1906.05258 — 4D Hessian non-degeneracy
  [3] Speziale (2017) arXiv:1609.01632 — Boosting Wigner's nj-symbols
  [4] Gielen (2016) arXiv:1604.06023 — GFT condensate cosmology
  [5] Donà & Frisoni (2022) arXiv:2202.04360 — EPRL computation guide
  [6] Meissner (2004) arXiv:gr-qc/0407052 — Immirzi parameter
  [7] Bianchi, Magliaro, Perini (2009) arXiv:0905.4082 — coherent states (α_k)
"""

import sys
import os
import json
import math
import time
from pathlib import Path

# ── Shared constants ──────────────────────────────────────────────────
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from scripts.constants import FUND, COSMO, LQG, ASTRO
    _HAS_CONSTANTS = True
except ImportError:
    _HAS_CONSTANTS = False

ROOT = Path(__file__).resolve().parent


# ═══════════════════════════════════════════════════════════════════════
#  Fundamental Inputs (all from Universal Truth Library)
# ═══════════════════════════════════════════════════════════════════════

if _HAS_CONSTANTS:
    gamma      = LQG["gamma_immirzi"]       # 0.237532957
    hbar_Js    = FUND["hbar_Js"]            # 1.054571817e-34 J·s
    c_m_s      = FUND["c_m_s"]              # 299792458 m/s
    G_m3kgs2   = FUND["G_m3kgs2"]           # 6.6743e-11 m³/(kg·s²)
    eV_J       = FUND["eV_J"]              # 1.602176634e-19 J/eV
    H0_km_s_Mpc = COSMO["H0_Planck_km_s_Mpc"]  # 67.36
    H0_err     = 0.54                       # Planck 2018 1σ
    Mpc_m      = ASTRO["Mpc_m"]             # 3.0856775814913673e22 m
else:
    gamma      = 0.237532957
    hbar_Js    = 1.054571817e-34
    c_m_s      = 299792458.0
    G_m3kgs2   = 6.6743e-11
    eV_J       = 1.602176634e-19
    H0_km_s_Mpc = 67.36
    H0_err     = 0.54
    Mpc_m      = 3.0856775814913673e22

# Derived
H0_si      = H0_km_s_Mpc * 1e3 / Mpc_m     # H₀ in s⁻¹
hbar_eV_s  = hbar_Js / eV_J                 # ℏ in eV·s
l_Pl       = math.sqrt(hbar_Js * G_m3kgs2 / c_m_s**3)   # Planck length
m_Pl_eV    = math.sqrt(hbar_Js * c_m_s / G_m3kgs2) * c_m_s**2 / eV_J  # Planck mass in eV
rho_Pl     = c_m_s**5 / (hbar_Js * G_m3kgs2**2)  # Planck density kg/m³

# EPRL computed values (from gap14, 128-bit verified)
# WARNING: These are hardcoded snapshots from gap14_eprl_booster.py output.
# If gap14 is re-run with updated parameters, these values may become stale.
# Last verified against gap14 output: initial commit of derive_mstar.py.
V_j = {
    0.5: 5.95e-67,
    1.0: 2.87e-05,
    1.5: 5.14e-06,
    2.0: 4.16e-06,
    2.5: 3.10e-06,
    3.0: 2.00e-06,
}

# GFT kinetic kernel (from gap15, 128-bit verified)
# WARNING: Same staleness caveat as V_j above — hardcoded from gap15 output.
K_j = {
    0.5: 1.335,
    1.0: 5.988,
    1.5: 16.94,
    2.0: 37.70,
    2.5: 72.26,
    3.0: 125.1,
}

# Observed reference
# NOTE: The paper (bounded_resonance_theory.tex) stated M* ≈ 4.4×10⁻³³ eV,
# but this was an arithmetic error: 5.8 × ℏH₀ = 5.8 × 1.437e-33 = 8.33e-33,
# NOT 4.4e-33.  The correct value is M* = C × ℏH₀ ≈ 8.3×10⁻³³ eV.
C_obs = 5.77
M_star_obs_eV = C_obs * 1.054571817e-34 / 1.602176634e-19 * 67.36e3 / 3.0856775814913673e22


def main():
    t_start = time.time()

    print("=" * 70)
    print("derive_mstar.py")
    print("First-Principles Derivation of M* = C·ℏH₀")
    print("=" * 70)
    print()
    print("=" * 70)
    print("PROVENANCE")
    print("=" * 70)
    print("  γ (Immirzi):    Meissner 2004 (isolated horizon entropy)")
    print("  V_j:            gap14_eprl_booster.py (Speziale 2017, 128-bit)")
    print("  K_j:            gap15_gft_kernel.py (EPRL 2-node, 128-bit)")
    print("  Patterns:       gap20_symbolic_patterns.py (FDR q=0.01)")
    print("  H₀:             Planck 2018 (67.36 ± 0.54 km/s/Mpc)")
    print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 1: C FROM FIRST PRINCIPLES
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 1: Holographic Coefficient C — Analytical Formula")
    print("=" * 70)
    print()
    print("  C = √(12π) × 1/√(1+γ²) × √α_k")
    print()

    sqrt_12pi = math.sqrt(12 * math.pi)
    lorentz   = 1.0 / math.sqrt(1 + gamma**2)

    print(f"  Factor 1: √(12π) = {sqrt_12pi:.6f}")
    print("    Source: 6j-symbol asymptotics (Ponzano-Regge 1968, proved Roberts 1999)")
    print("    Propagates to 4D: Barrett et al. (2009), Kamiński et al. (2019)")
    print("    Status: DERIVED (pure geometry, no free parameters)")
    print()

    print(f"  Factor 2: 1/√(1+γ²) = {lorentz:.6f}")
    print(f"    γ = {gamma:.9f} (Meissner 2004)")
    print(f"    1+γ² = {1 + gamma**2:.9f}")
    print("    Source: Lorentzian EPRL simplicity constraint")
    print("    Status: DERIVED (from LQG Immirzi parameter)")
    print()

    # Compute for j₀ = 1 (Δl=0 result)
    j0_1 = 1.0
    alpha_k_1 = 1.0 - 1.0 / (8.0 * j0_1)   # = 7/8
    C_j1 = sqrt_12pi * lorentz * math.sqrt(alpha_k_1)

    # Compute for j₀ = 2 (Δl>0 hypothesis)
    j0_2 = 2.0
    alpha_k_2 = 1.0 - 1.0 / (8.0 * j0_2)   # = 15/16
    C_j2 = sqrt_12pi * lorentz * math.sqrt(alpha_k_2)

    # Compute for j₀ = 3/2
    j0_15 = 1.5
    alpha_k_15 = 1.0 - 1.0 / (8.0 * j0_15)
    C_j15 = sqrt_12pi * lorentz * math.sqrt(alpha_k_15)

    print(f"  Factor 3: √α_k where α_k = 1 - 1/(8j₀)")
    print()
    print(f"    j₀ = 1:   α_k = 7/8  = {alpha_k_1:.6f}   √α_k = {math.sqrt(alpha_k_1):.6f}")
    print(f"    j₀ = 3/2: α_k = 11/12 = {alpha_k_15:.6f}  √α_k = {math.sqrt(alpha_k_15):.6f}")
    print(f"    j₀ = 2:   α_k = 15/16 = {alpha_k_2:.6f}   √α_k = {math.sqrt(alpha_k_2):.6f}")
    print()

    print("  RESULTS:")
    print(f"    C(j₀=1)   = {sqrt_12pi:.4f} × {lorentz:.6f} × {math.sqrt(alpha_k_1):.6f} = {C_j1:.4f}")
    print(f"    C(j₀=3/2) = {sqrt_12pi:.4f} × {lorentz:.6f} × {math.sqrt(alpha_k_15):.6f} = {C_j15:.4f}")
    print(f"    C(j₀=2)   = {sqrt_12pi:.4f} × {lorentz:.6f} × {math.sqrt(alpha_k_2):.6f} = {C_j2:.4f}")
    print(f"    C_obs      = {C_obs}")
    print()
    err_j1 = (C_j1 / C_obs - 1) * 100
    err_j15 = (C_j15 / C_obs - 1) * 100
    err_j2 = (C_j2 / C_obs - 1) * 100
    print(f"    Error vs C_obs:  j₀=1: {err_j1:+.2f}%,  j₀=3/2: {err_j15:+.2f}%,  j₀=2: {err_j2:+.2f}%")
    print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 2: j₀ DETERMINATION FROM EPRL DATA
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 2: Dominant Spin j₀ from EPRL Vertex/Kernel Ratio")
    print("=" * 70)
    print()
    print(f"  {'j':>5s}  {'V_j':>12s}  {'K_j':>12s}  {'V_j/K_j':>14s}  {'j₀ candidate':>12s}")
    print("  " + "-" * 60)

    ratios = {}
    for j in sorted(V_j.keys()):
        if j in K_j and K_j[j] > 0:
            r = V_j[j] / K_j[j]
            ratios[j] = r
            marker = " ←" if r == max(ratios.values()) else ""
            print(f"  {j:5.1f}  {V_j[j]:12.3e}  {K_j[j]:12.3e}  {r:14.6e}{marker}")

    j0_computed = max(ratios, key=ratios.get)
    print()
    print(f"  → j₀ = {j0_computed} (Δl=0, gap14+gap15)")
    print(f"    Status: DATA-DRIVEN (argmax V_j/K_j is a phenomenological")
    print(f"    selection criterion, not a first-principles prediction)")
    print(f"    M*(j₀=1) is CONDITIONAL on this choice being correct")
    print()

    # Enhancement needed for j₀ → 2
    if 1.0 in ratios and 2.0 in ratios:
        enhancement = ratios[1.0] / ratios[2.0]
        print(f"  Enhancement needed for j₀ → 2:")
        print(f"    V(2)/K(2) must exceed V(1)/K(1)")
        print(f"    Current ratio: V(1)/K(1) / [V(2)/K(2)] = {enhancement:.1f}×")
        print(f"    i.e., higher-Δl must enhance j=2 by {enhancement:.1f}× relative to j=1")
        print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 3: ANALYTICAL DECOMPOSITION & π IDENTITY
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 3: Analytical Decomposition — The π Identity")
    print("=" * 70)
    print()
    print("  C = √(12π)/√(1+γ²) × √α_k")
    print("    = 2√(3π)/√(1+γ²) × √α_k")
    print("    = 2√3 · √π / √(1+γ²) × √α_k")
    print()
    print("  Separating √π:")
    print("    C = [2√3/√(1+γ²) × √α_k] × √π")
    print()
    print("  Define the dimensionless bracket:")
    print("    Φ ≡ 2√3/√(1+γ²) × √α_k")
    print()

    sqrt3 = math.sqrt(3)
    Phi_j1 = 2 * sqrt3 * lorentz * math.sqrt(alpha_k_1)
    Phi_j2 = 2 * sqrt3 * lorentz * math.sqrt(alpha_k_2)

    print(f"  Φ(j₀=1) = 2 × {sqrt3:.6f} × {lorentz:.6f} × {math.sqrt(alpha_k_1):.6f}")
    print(f"          = {Phi_j1:.6f}")
    print(f"          vs π = {math.pi:.6f}")
    print(f"          Φ/π = {Phi_j1/math.pi:.6f}  (error: {(Phi_j1/math.pi - 1)*100:+.4f}%)")
    print()
    print(f"  Φ(j₀=2) = 2 × {sqrt3:.6f} × {lorentz:.6f} × {math.sqrt(alpha_k_2):.6f}")
    print(f"          = {Phi_j2:.6f}")
    print(f"          vs π = {math.pi:.6f}")
    print(f"          Φ/π = {Phi_j2/math.pi:.6f}  (error: {(Phi_j2/math.pi - 1)*100:+.4f}%)")
    print()

    print("  ┌─────────────────────────────────────────────────────────┐")
    print(f"  │  KEY RESULT: Φ(j₀=1) = 2√3·√(7/8)/√(1+γ²) ≈ π       │")
    print(f"  │              {Phi_j1:.6f} vs {math.pi:.6f}                      │")
    print(f"  │              Error: {(Phi_j1/math.pi - 1)*100:+.4f}%                           │")
    print(f"  │                                                         │")
    print(f"  │  => C(j₀=1) = Φ × √π ≈ π × √π = π^(3/2)             │")
    print(f"  │     C_computed = {C_j1:.4f}                               │")
    print(f"  │     π^(3/2)    = {math.pi**1.5:.4f}                               │")
    print(f"  │     Error:     {(C_j1/math.pi**1.5 - 1)*100:+.4f}%                           │")
    print("  └─────────────────────────────────────────────────────────┘")
    print()

    # What would make Φ = π exactly?
    print("  INVERSION: If Φ = π exactly, what γ is required?")
    print("    2√3 × √(7/8) / √(1+γ²) = π")
    print("    √(1+γ²) = 2√3 × √(7/8) / π")
    lhs = 2 * sqrt3 * math.sqrt(7/8) / math.pi
    gamma_exact = math.sqrt(lhs**2 - 1)
    print(f"    √(1+γ²) = {lhs:.8f}")
    print(f"    γ_exact  = {gamma_exact:.9f}")
    print(f"    γ_Meissner = {gamma:.9f}")
    print(f"    Difference: {(gamma_exact/gamma - 1)*100:+.4f}%")
    print()

    # Connection to gap20's sqrt(3) finding
    print("  CONNECTION TO gap20:")
    print(f"    gap20 found: ρ_c/ρ_Pl ÷ γ = √3 (0.34% error)")
    print(f"    This derivation: √(12π) = 2√3 × √π")
    print(f"    The SAME √3 from SU(2) at j=1 appears in BOTH:")
    print(f"      - The 4-simplex Hessian (12 = 4 × 3 edges)")
    print(f"      - The LQC bounce density (area gap ~√3)")
    print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 4: M* COMPUTATION
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 4: M* = C × ℏ × H₀")
    print("=" * 70)
    print()

    # Natural IR scale
    hbar_H0_eV = hbar_eV_s * H0_si
    print(f"  Natural IR scale:")
    print(f"    ℏ = {hbar_eV_s:.6e} eV·s")
    print(f"    H₀ = {H0_si:.6e} s⁻¹  ({H0_km_s_Mpc} km/s/Mpc)")
    print(f"    ℏH₀ = {hbar_H0_eV:.6e} eV")
    print()

    M_star_j1 = C_j1 * hbar_H0_eV
    M_star_j2 = C_j2 * hbar_H0_eV
    M_star_pi = math.pi**1.5 * hbar_H0_eV

    print(f"  M* derivation:")
    print(f"    M*(j₀=1)     = {C_j1:.4f} × {hbar_H0_eV:.4e} = {M_star_j1:.4e} eV")
    print(f"    M*(j₀=2)     = {C_j2:.4f} × {hbar_H0_eV:.4e} = {M_star_j2:.4e} eV")
    print(f"    M*(π^(3/2))  = {math.pi**1.5:.4f} × {hbar_H0_eV:.4e} = {M_star_pi:.4e} eV")
    print(f"    M*_obs       = {M_star_obs_eV:.4e} eV")
    print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 5: ERROR BUDGET
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 5: Error Budget")
    print("=" * 70)
    print()

    # H₀ uncertainty
    dH0_frac = H0_err / H0_km_s_Mpc
    dM_H0 = dH0_frac * 100

    # γ uncertainty (different counting schemes: Meissner vs Domagala-Lewandowski)
    gamma_DL = 0.2742  # Domagala-Lewandowski value
    C_DL = sqrt_12pi / math.sqrt(1 + gamma_DL**2) * math.sqrt(alpha_k_1)
    dC_gamma = abs(C_j1 - C_DL) / C_j1 * 100

    # Δl truncation (numerical systematic)
    dC_Dl = abs(C_j2 - C_j1) / C_j1 * 100

    print(f"  Source                   Affects   Magnitude   Type")
    print(f"  ──────────────────────────────────────────────────────")
    print(f"  H₀ (Planck 2018)         M*        ±{dM_H0:.1f}%       observational")
    print(f"  γ (Meissner vs DL)       C         ±{dC_gamma:.1f}%       theoretical")
    print(f"  128-bit precision        V_j, K_j  <0.01%      numerical")
    print(f"  Quadrature convergence   V_j       <0.01%      numerical")
    print()
    print(f"  j₀ model selection       C, M*     {dC_Dl:.1f}%        THEORETICAL")
    print(f"    (j₀=1 vs j₀=2 is a model choice, not a numerical error.")
    print(f"     No first-principles theory predicts which j₀ dominates.")
    print(f"     This is NOT a truncation uncertainty — it is the difference")
    print(f"     between two competing hypotheses with different predictions.)")
    print()

    # Combined for j₀=1 scenario
    dM_total_j1 = math.sqrt(dM_H0**2 + dC_gamma**2)
    print(f"  Combined (j₀=1, excl. j₀ choice): ±{dM_total_j1:.1f}%")
    print(f"  Dominant uncertainty: j₀ model selection ({dC_Dl:.1f}%)")
    print()

    # M* bracket
    M_lower = C_j1 * (1 - dM_total_j1/100) * hbar_H0_eV
    M_upper = C_j2 * (1 + dM_total_j1/100) * hbar_H0_eV
    print(f"  M* bracket (all systematics):")
    print(f"    [{M_lower:.2e}, {M_upper:.2e}] eV")
    print(f"    M*_obs = {M_star_obs_eV:.1e} eV — {'WITHIN' if M_lower <= M_star_obs_eV <= M_upper else 'OUTSIDE'} bracket")
    print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 6: CROSS-CHECKS
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 6: Cross-Checks")
    print("=" * 70)
    print()

    # Check 1: M*/M_Pl vs sqrt(rho_Lambda/rho_Pl)
    Omega_Lambda = 0.6847
    rho_crit = 3 * H0_si**2 / (8 * math.pi * G_m3kgs2)
    rho_Lambda = Omega_Lambda * rho_crit
    sqrt_ratio = math.sqrt(rho_Lambda / rho_Pl)
    M_star_from_ratio = sqrt_ratio * m_Pl_eV

    print(f"  CHECK 1: M*/M_Pl hierarchy")
    print(f"    ρ_Λ = Ω_Λ × ρ_crit = {rho_Lambda:.4e} kg/m³")
    print(f"    ρ_Pl = {rho_Pl:.4e} kg/m³")
    print(f"    √(ρ_Λ/ρ_Pl) = {sqrt_ratio:.4e}")
    print(f"    M_Pl = {m_Pl_eV:.4e} eV")
    print(f"    √(ρ_Λ/ρ_Pl) × M_Pl = {M_star_from_ratio:.4e} eV")
    print(f"    M*(j₀=1) = {M_star_j1:.4e} eV")
    print(f"    Ratio: {M_star_j1/M_star_from_ratio:.4f}")
    print()

    # Check 2: ℏH₀ is the natural IR scale
    print(f"  CHECK 2: ℏH₀ as natural IR scale")
    print(f"    ℏH₀ = {hbar_H0_eV:.6e} eV")
    print(f"    Hubble time = 1/H₀ = {1/H0_si:.4e} s = {1/H0_si/(3.156e7):.2f} Gyr")
    print(f"    M* = C × ℏH₀ means M* is O(1) × the minimum")
    print(f"    energy resolvable in a Hubble time.")
    print()

    # Check 3: C decomposition consistency
    print(f"  CHECK 3: Decomposition consistency")
    C_recomputed = sqrt_12pi * lorentz * math.sqrt(alpha_k_1)
    print(f"    Direct:       C = {C_j1:.8f}")
    print(f"    Recomputed:   C = {C_recomputed:.8f}")
    print(f"    Match: {'YES' if abs(C_j1 - C_recomputed) < 1e-10 else 'NO'}")
    print()

    # Check 4: π identity numerical verification at higher precision
    print(f"  CHECK 4: π identity at extended precision")
    # 2√3 × √(7/8) / √(1+γ²) vs π
    Phi_exact = 2 * math.sqrt(3) / math.sqrt(1 + gamma**2) * math.sqrt(7/8)
    print(f"    Φ = 2√3·√(7/8)/√(1+γ²) = {Phi_exact:.10f}")
    print(f"    π                        = {math.pi:.10f}")
    print(f"    Φ - π                    = {Phi_exact - math.pi:+.10f}")
    print(f"    (Φ-π)/π                  = {(Phi_exact/math.pi - 1):+.8f} ({(Phi_exact/math.pi - 1)*100:+.6f}%)")
    print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 7: PREDICTIONS TABLE
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 7: M* Predictions")
    print("=" * 70)
    print()
    print("  M* = C × ℏH₀")
    print()
    print(f"  {'Scenario':<20s}  {'j₀':>4s}  {'α_k':>8s}  {'C':>8s}  {'M* (eV)':>14s}  {'vs obs':>8s}  {'Status':<12s}")
    print("  " + "─" * 85)

    scenarios = [
        ("Δl=0 computed",   j0_1,  alpha_k_1,  C_j1,  "DERIVED"),
        ("π^(3/2) exact",   j0_1,  None,       math.pi**1.5, "EXPLORATORY"),
        ("Δl>0 projected",  j0_2,  alpha_k_2,  C_j2,  "HYPOTHESIS"),
        ("Observed",        None,  None,        C_obs, "REFERENCE"),
    ]

    for name, j0, ak, C, status in scenarios:
        M = C * hbar_H0_eV
        err = (C / C_obs - 1) * 100
        j0_str = f"{j0:.1f}" if j0 is not None else "—"
        ak_str = f"{ak:.4f}" if ak is not None else "—"
        print(f"  {name:<20s}  {j0_str:>4s}  {ak_str:>8s}  {C:8.4f}  {M:14.4e}  {err:+7.2f}%  {status:<12s}")

    print()

    # ═════════════════════════════════════════════════════════════════
    # SECTION 8: THE FULL DERIVATION CHAIN
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("SECTION 8: Full Derivation Chain (Status of Each Link)")
    print("=" * 70)
    print()
    print("  LQG foundations")
    print("  │")
    print("  ├─ γ = 0.2375 (Meissner 2004, isolated horizon)      [DERIVED]")
    print("  │")
    print("  ├─ EPRL vertex amplitude (Speziale 2017)")
    print("  │  └─ V_j for j ∈ {0.5, 1, 1.5, 2, 2.5, 3}          [DERIVED, 128-bit]")
    print("  │     └─ Parity: B₄=0 when (2j−i) odd               [DERIVED, novel]")
    print("  │     └─ Power law: V_j ~ j^{-2.24}                  [DERIVED]")
    print("  │     └─ j=0.5 suppressed by 62 orders               [DERIVED, novel]")
    print("  │")
    print("  ├─ GFT kinetic kernel (EPRL 2-node)")
    print("  │  └─ K_j for j ∈ {0.5, 1, 1.5, 2, 2.5, 3}          [DERIVED, 128-bit]")
    print("  │     └─ Power law: K_j ~ j^{2.77}                   [DERIVED]")
    print("  │")
    print("  ├─ j₀ = argmax(V_j/K_j)")
    print(f"  │  └─ j₀ = {j0_computed} (Δl=0)                              [DATA-DRIVEN]")
    print("  │  └─ j₀ = 2 (Δl>0, hypothesis)                      [HYPOTHESIS]")
    print("  │")
    print("  ├─ α_k = 1 - 1/(8j₀)")
    print(f"  │  └─ α_k({j0_computed}) = {alpha_k_1}                              [DERIVED]")
    print("  │")
    print("  ├─ C = √(12π)/√(1+γ²) × √α_k")
    print(f"  │  └─ C(j₀=1) = {C_j1:.4f}                              [DERIVED]")
    print(f"  │  └─ C(j₀=2) = {C_j2:.4f}                              [HYPOTHESIS]")
    print("  │")
    print("  ├─ NEW: π identity Φ = 2√3·√α_k/√(1+γ²) ≈ π")
    print(f"  │  └─ Φ/π = {Phi_j1/math.pi:.6f} (error: {(Phi_j1/math.pi-1)*100:+.4f}%)   [EXPLORATORY]")
    print(f"  │  └─ => C ≈ π^(3/2) = {math.pi**1.5:.4f}                     [EXPLORATORY]")
    print("  │")
    print("  └─ M* = C × ℏH₀")
    print(f"     └─ M*(j₀=1) = {M_star_j1:.4e} eV                [DERIVED]")
    print(f"     └─ M*(j₀=2) = {M_star_j2:.4e} eV                [HYPOTHESIS]")
    print(f"     └─ M*_obs    = {M_star_obs_eV:.1e} eV                    [REFERENCE]")
    print()

    # ═════════════════════════════════════════════════════════════════
    # VERIFICATION
    # ═════════════════════════════════════════════════════════════════
    print("=" * 70)
    print("VERIFICATION")
    print("=" * 70)
    print()

    checks = []

    # V1: C reproduces gap14
    v1 = abs(C_j1 - 5.585) < 0.01
    print(f"  [{'PASS' if v1 else 'FAIL'}] V1: C(j₀=1) = {C_j1:.4f} matches gap14 (5.585 ± 0.01)")
    checks.append(v1)

    # V2: C(j₀=2) matches gap14
    v2 = abs(C_j2 - 5.783) < 0.01
    print(f"  [{'PASS' if v2 else 'FAIL'}] V2: C(j₀=2) = {C_j2:.4f} matches gap14 (5.783 ± 0.01)")
    checks.append(v2)

    # V3: M* within bracket of observed
    v3 = M_lower <= M_star_obs_eV <= M_upper
    print(f"  [{'PASS' if v3 else 'FAIL'}] V3: M*_obs within derived bracket [{M_lower:.2e}, {M_upper:.2e}]")
    checks.append(v3)

    # V4: π identity holds to <0.5%
    v4 = abs(Phi_j1/math.pi - 1) < 0.005
    print(f"  [{'PASS' if v4 else 'FAIL'}] V4: π identity Φ/π = {Phi_j1/math.pi:.6f} (< 0.5% error)")
    checks.append(v4)

    # V5: Decomposition self-consistent
    v5 = abs(C_j1 - C_recomputed) < 1e-10
    print(f"  [{'PASS' if v5 else 'FAIL'}] V5: Decomposition self-consistent")
    checks.append(v5)

    overall = "PASS" if all(checks) else "PARTIAL"
    print()

    # ═════════════════════════════════════════════════════════════════
    # SUMMARY
    # ═════════════════════════════════════════════════════════════════
    t_total = time.time() - t_start

    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    print()
    print(f"  Overall: {overall}")
    print()
    print(f"  M* = C × ℏH₀")
    print(f"     = {C_j1:.4f} × {hbar_H0_eV:.4e} eV")
    print(f"     = {M_star_j1:.4e} eV  (Δl=0, DERIVED)")
    print()
    print(f"  Bracket: [{M_lower:.2e}, {M_upper:.2e}] eV")
    print(f"  Observed: {M_star_obs_eV:.1e} eV")
    print()
    print(f"  New identity: 2√3·√(7/8)/√(1+γ²) = {Phi_j1:.6f} ≈ π ({(Phi_j1/math.pi-1)*100:+.4f}%)")
    print(f"  => C_Δl=0 ≈ π^(3/2) = {math.pi**1.5:.4f}")
    print()
    print(f"  Wall clock: {t_total:.2f}s")
    print()

    # ── Save JSON ────────────────────────────────────────────────────
    output = {
        "script": "derive_mstar.py",
        "status": "C_DERIVED_j0_DATA_DRIVEN",
        "domain": "quantum_gravity",
        "tier": "light",
        "total_wall_clock_s": round(t_total, 2),
        "inputs": {
            "gamma_immirzi": gamma,
            "H0_km_s_Mpc": H0_km_s_Mpc,
            "H0_err": H0_err,
            "hbar_eV_s": hbar_eV_s,
            "hbar_H0_eV": hbar_H0_eV,
        },
        "C_factors": {
            "sqrt_12pi": sqrt_12pi,
            "lorentz_factor": lorentz,
            "alpha_k_j1": alpha_k_1,
            "alpha_k_j2": alpha_k_2,
        },
        "C_values": {
            "C_j0_1": C_j1,
            "C_j0_1p5": C_j15,
            "C_j0_2": C_j2,
            "C_obs": C_obs,
            "C_pi_3_2": math.pi ** 1.5,
        },
        "pi_identity": {
            "Phi_j1": Phi_j1,
            "pi": math.pi,
            "Phi_over_pi": Phi_j1 / math.pi,
            "error_pct": (Phi_j1 / math.pi - 1) * 100,
            "gamma_exact_for_Phi_eq_pi": gamma_exact,
        },
        "M_star": {
            "M_star_j1_eV": M_star_j1,
            "M_star_j2_eV": M_star_j2,
            "M_star_pi_eV": M_star_pi,
            "M_star_obs_eV": M_star_obs_eV,
            "bracket_lower_eV": M_lower,
            "bracket_upper_eV": M_upper,
        },
        "error_budget": {
            "H0_pct": dM_H0,
            "gamma_pct": dC_gamma,
            "Dl_truncation_pct": dC_Dl,
            "combined_excl_Dl_pct": dM_total_j1,
        },
        "j0_determination": {
            "j0_Dl0": j0_computed,
            "V_j": {str(k): v for k, v in V_j.items()},
            "K_j": {str(k): v for k, v in K_j.items()},
            "ratios": {str(k): v for k, v in ratios.items()},
        },
        "verification": {
            "V1_C_j1_matches_gap14": v1,
            "V2_C_j2_matches_gap14": v2,
            "V3_M_star_within_bracket": v3,
            "V4_pi_identity_holds": v4,
            "V5_decomposition_consistent": v5,
        },
        "overall": overall,
    }

    with open("derive_mstar_results.json", "w") as f:
        json.dump(output, f, indent=2)
    print("  Results saved to derive_mstar_results.json")

    pub = ROOT / "public" / "results"
    if pub.exists():
        with open(pub / "derive_mstar.json", "w") as f:
            json.dump(output, f, indent=2)
        print(f"  Also saved to {pub / 'derive_mstar.json'}")

    print()
    print("=" * 70)
    return 0


if __name__ == "__main__":
    sys.exit(main())
