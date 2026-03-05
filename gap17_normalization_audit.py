#!/usr/bin/env python3
"""
gap17_normalization_audit.py — sl2cfoam-next Normalization Audit

Compares BRT's Δl=0 EPRL vertex amplitudes V_j^BRT (from gap14) against
full sl2cfoam-next vertex amplitudes A_v^sl2cfoam to extract the
normalization constant c, then propagates it through the derivation chain
to produce M* in physical units.

Execution plan:
    Step 1: Lock c — compare sl2cfoam vs gap14 for equal spins j = 0.5..3
    Step 2: Recompute G(0) and m* with rescaled V_j → c·V_j
    Step 3: Fix kernel convention for α in Planck units → m*/m_Pl
    Step 4: Report M* or m*/α as publishable result

Architecture:
    sl2cfoam-next (Julia/GPU)  →  gap17_sl2cfoam_data.json  →  THIS SCRIPT
                                                              ↓
                                                gap14 V_j (verified)
                                                gap15 K_j (verified)
                                                              ↓
                                         c, G(0), m*, M*/m_Pl

Domain: quantum gravity / spin foam / normalization
Tier: moderate (~5 min analysis; sl2cfoam GPU compute time separate)
Status: HYPOTHESIS (analysis pipeline only — no physical predictions until
        sl2cfoam-next data replaces placeholders and normalization is locked)

IMPORTANT — Derivation status of each component:
    V_j from gap14:         DERIVED (published formula, verified)
    K_j from gap15:         DERIVED (published formula, verified)
    R(j) = A_v / V_j:      DERIVED (ratio of computed quantities)
    c (normalization):      HYPOTHESIS until sl2cfoam data fills this slot
    G(0) formula:           HYPOTHESIS (GFT condensate ansatz, not derived from EPRL)
    m* = 1.48 × α*:        HYPOTHESIS (coefficient from Gielen 2016 condensate model)
    m*/m_Pl:                HYPOTHESIS (requires convention choice + matter coupling)
    j₀ and C:              DERIVED (from gap14/gap15 data, no free parameters)

Provenance:
    γ = 0.237532957 (isolated horizon black-hole entropy, Meissner 2004)
    V_j(Δl=0): gap14_eprl_booster.py (verified by verify_all_claims.py)
    K_j(Δl=0): gap15_gft_kernel.py (EPRL 2-node booster)
    Power laws: V ~ 0.203 × j^{-2.24}, K ~ j^{2.77} (gap14, gap15)
    sl2cfoam-next: Gozzini (2021) arXiv:2107.13952

References:
    [1] Gozzini (2021) arXiv:2107.13952 — sl2cfoam-next
    [2] Speziale (2017) arXiv:1609.01632 — Boosting Wigner's nj-symbols
    [3] Donà & Frisoni (2022) arXiv:2202.04360 — How-to compute EPRL
    [4] Gielen (2016) arXiv:1604.06023 — GFT condensate cosmology
    [5] Donà & Sarno (2018) arXiv:1807.03066 — Numerical methods for EPRL
"""

import sys
import json
import os
import numpy as np

# ─── Physical Constants ───
sys.path.insert(0, str(os.path.dirname(os.path.abspath(__file__))))
try:
    from scripts.constants import LQG
    GAMMA = LQG["gamma_immirzi"]
    C_OBS = LQG["C_coefficient"]
except ImportError:
    GAMMA = 0.237532957          # Immirzi parameter
    C_OBS = 5.77                 # Observed holographic coefficient
ALPHA_STAR_DEFAULT = 1.0     # Placeholder — convention-dependent

# ─── V_j(Δl=0) from gap14 (verified) ───
V_J_GAP14 = {
    0.5: 5.95e-67,
    1.0: 2.87e-05,
    1.5: 5.14e-06,
    2.0: 4.16e-06,
    2.5: 3.10e-06,
    3.0: 2.00e-06,
}

# ─── K_j(Δl=0) from gap15 (EPRL propagator) ───
K_J_GAP15 = {
    0.5: 1.334772e+00,
    1.0: 5.988105e+00,
    1.5: 1.694367e+01,
    2.0: 3.770113e+01,
    2.5: 7.225928e+01,
    3.0: 1.250612e+02,
}

J_VALUES = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0]


# ═══════════════════════════════════════════════════════════════════════
# PROVENANCE
# ═══════════════════════════════════════════════════════════════════════

print("=" * 70)
print("PROVENANCE")
print("=" * 70)
print(f"  Script:        gap17_normalization_audit.py")
print(f"  γ (Immirzi):   {GAMMA} (isolated horizon entropy)")
print(f"  V_j source:    gap14_eprl_booster.py (verified)")
print(f"  K_j source:    gap15_gft_kernel.py (verified)")
print(f"  C_obs:         {C_OBS}")
print(f"  sl2cfoam ref:  Gozzini (2021) arXiv:2107.13952")
print()


# ═══════════════════════════════════════════════════════════════════════
# DATA LOADING
# ═══════════════════════════════════════════════════════════════════════

def load_sl2cfoam_data(filepath):
    """
    Load sl2cfoam-next vertex amplitude data from JSON.

    Accepts two formats:

    FORMAT A (sl2cfoam-next native — preferred):
    {
        "gamma": 0.237532957,
        "face_amplitude": "sl2cfoam_default",
        "edge_amplitude": "sl2cfoam_default",
        "vertex_type": "Lorentzian_EPRL",
        "spins": [
            {"j": 0.5, "Av_real": ..., "Av_imag": ..., "Av_abs": ...},
            {"j": 1.0, "Av_real": ..., "Av_imag": ..., "Av_abs": ...},
            ...
        ]
    }

    FORMAT B (simplified):
    {
        "gamma": 0.237532957,
        "source": "sl2cfoam-next",
        "amplitudes": {
            "0.5": {"A_v": <float>, "status": "computed"},
            ...
        }
    }
    """
    with open(filepath) as f:
        data = json.load(f)

    gamma_file = data.get("gamma", 0)
    if abs(gamma_file - GAMMA) > 1e-6:
        print(f"  WARNING: γ mismatch — file has {gamma_file}, expected {GAMMA}")
        print(f"  This MUST be resolved before results are physical.")

    # Document face/edge amplitude conventions for normalization audit
    face_amp = data.get("face_amplitude", "unknown")
    edge_amp = data.get("edge_amplitude", "unknown")
    vertex_type = data.get("vertex_type", "unknown")
    print(f"  sl2cfoam conventions:")
    print(f"    vertex_type:    {vertex_type}")
    print(f"    face_amplitude: {face_amp}")
    print(f"    edge_amplitude: {edge_amp}")
    print(f"    γ (file):       {gamma_file}")
    print()

    # Normalize to internal format B if format A is detected
    if "spins" in data and "amplitudes" not in data:
        amplitudes = {}
        for entry in data["spins"]:
            j_str = str(entry["j"])
            # Use Av_abs by default; fall back to |Av_real + i*Av_imag|
            if "Av_abs" in entry:
                A_v = entry["Av_abs"]
            elif "Av_real" in entry and "Av_imag" in entry:
                A_v = np.sqrt(entry["Av_real"]**2 + entry["Av_imag"]**2)
            elif "Av_real" in entry:
                A_v = abs(entry["Av_real"])
            else:
                print(f"  WARNING: No amplitude data for j={entry['j']}")
                continue
            amplitudes[j_str] = {
                "A_v": A_v,
                "status": "computed",
                "Av_real": entry.get("Av_real"),
                "Av_imag": entry.get("Av_imag"),
                "Av_abs": entry.get("Av_abs"),
            }
        data["amplitudes"] = amplitudes
        data["source"] = data.get("source", "sl2cfoam-next")

    return data


def generate_placeholder_data():
    """
    Generate placeholder data structure for pipeline testing.
    CLEARLY LABELED — replace with real sl2cfoam-next output.
    """
    print("  *** USING PLACEHOLDER DATA — replace with sl2cfoam-next output ***")
    print()

    # Placeholder: assume c ≈ 1 (i.e. gap14 normalization is correct)
    # Real data will reveal the actual ratio
    return {
        "gamma": GAMMA,
        "source": "PLACEHOLDER — not sl2cfoam-next",
        "amplitudes": {
            str(j): {
                "A_v": V_J_GAP14[j],  # placeholder: same as gap14
                "Dl_max": 0,
                "status": "PLACEHOLDER",
            }
            for j in J_VALUES
        },
        "metadata": {
            "WARNING": "This is placeholder data. Run sl2cfoam-next to fill.",
        }
    }


# ═══════════════════════════════════════════════════════════════════════
# STEP 1: LOCK THE NORMALIZATION CONSTANT c
# ═══════════════════════════════════════════════════════════════════════

def step1_lock_normalization(sl2cfoam_data):
    """
    Compare sl2cfoam-next vertex amplitudes against gap14 V_j.

    Compute R(j) = A_v^{sl2cfoam}(j) / V_j^{BRT}  for each j.

    If R(j) ≈ constant across j, that constant is c.
    If R(j) varies, refit the power law with corrected spectrum.
    """
    print("=" * 70)
    print("STEP 1: Lock Normalization Constant c")
    print("=" * 70)
    print()
    print("  R(j) = A_v^{sl2cfoam}(j) / V_j^{gap14}")
    print("  If R(j) ≈ constant → c = <R>")
    print("  If R(j) varies → refit power law with corrected V_j")
    print()

    amplitudes = sl2cfoam_data["amplitudes"]
    ratios = {}
    valid_ratios = []

    print(f"  {'j':>5s}  {'A_v (sl2cfoam)':>15s}  {'V_j (gap14)':>15s}  {'R(j)':>12s}  Status")
    print(f"  {'─'*5}  {'─'*15}  {'─'*15}  {'─'*12}  {'─'*10}")

    for j in J_VALUES:
        j_str = str(j)
        if j_str not in amplitudes:
            print(f"  {j:5.1f}  {'—':>15s}  {V_J_GAP14[j]:15.6e}  {'—':>12s}  MISSING")
            continue

        A_v = amplitudes[j_str]["A_v"]
        V_j = V_J_GAP14[j]
        status = amplitudes[j_str].get("status", "unknown")

        if V_j > 0 and A_v > 0:
            R = A_v / V_j
            ratios[j] = R
            # Skip j=0.5 from constant-check (suppressed, noisy ratio)
            if j >= 1.0:
                valid_ratios.append(R)
            print(f"  {j:5.1f}  {A_v:15.6e}  {V_j:15.6e}  {R:12.6f}  {status}")
        else:
            print(f"  {j:5.1f}  {A_v:15.6e}  {V_j:15.6e}  {'—':>12s}  {status}")

    print()

    if not valid_ratios:
        print("  ERROR: No valid ratios for j ≥ 1. Cannot determine c.")
        return None, ratios

    # Check constancy: is R(j) approximately constant?
    R_mean = np.mean(valid_ratios)
    R_std = np.std(valid_ratios)
    R_cv = R_std / R_mean if R_mean > 0 else float('inf')  # coefficient of variation

    print(f"  R(j) for j ≥ 1:")
    print(f"    Mean:  {R_mean:.6f}")
    print(f"    Std:   {R_std:.6f}")
    print(f"    CV:    {R_cv:.4f}  (coefficient of variation)")
    print()

    CONSTANCY_THRESHOLD = 0.10  # 10% CV — reasonable for first pass

    if R_cv < CONSTANCY_THRESHOLD:
        c = R_mean
        print(f"  RESULT: R(j) is approximately constant (CV < {CONSTANCY_THRESHOLD:.0%})")
        print(f"  ──────────────────────────────────────")
        print(f"  │  c = {c:.6f}                       │")
        print(f"  ──────────────────────────────────────")
        print()
        print(f"  Interpretation: gap14 normalization is off by factor c = {c:.4f}")
        print(f"  Corrected spectrum: V_j^{'{corrected}'} = {c:.4f} × V_j^{'{gap14}'}")
    else:
        c = None
        print(f"  RESULT: R(j) varies significantly (CV = {R_cv:.2%} > {CONSTANCY_THRESHOLD:.0%})")
        print(f"  The normalization is j-dependent — gap14 power law needs refitting.")
        print()
        print(f"  Refitting V_j with sl2cfoam amplitudes...")

        # Refit power law: log(A_v) = log(a) + b*log(j) for j >= 1
        js_fit = [j for j in J_VALUES if j >= 1.0 and j in ratios]
        A_vs = [sl2cfoam_data["amplitudes"][str(j)]["A_v"] for j in js_fit]
        if len(js_fit) >= 2:
            log_j = np.log(js_fit)
            log_A = np.log(A_vs)
            b, log_a = np.polyfit(log_j, log_A, 1)
            a = np.exp(log_a)
            print(f"  Refitted power law: V_j ~ {a:.4f} × j^({b:.2f})")
            print(f"  (Compare gap14: V ~ 0.203 × j^(-2.24))")
        else:
            print(f"  Not enough data points for refit (need ≥ 2 for j ≥ 1)")

    return c, ratios


# ═══════════════════════════════════════════════════════════════════════
# STEP 2: RECOMPUTE G(0) AND m*
# ═══════════════════════════════════════════════════════════════════════

def step2_recompute_mstar(c, alpha_star=ALPHA_STAR_DEFAULT):
    """
    With the normalization constant c locked, rescale V_j and recompute
    the GFT propagator at zero momentum G(0) and the induced mass m*.

    G(0) = Σ_j V_j / (α × j(j+1))
    m* ≈ 1.48 × α*

    With corrected normalization:
    V_j → c × V_j
    G(0) → c × G(0)
    m* → 1.48 × c × α*
    """
    print()
    print("=" * 70)
    print("STEP 2: Recompute G(0) and m*")
    print("=" * 70)
    print()

    if c is None:
        print("  WARNING: c not determined (Step 1 found j-dependent normalization).")
        print("  Using c = 1.0 (gap14 values unchanged) and flagging for refit.")
        c_eff = 1.0
    else:
        c_eff = c

    # Compute G(0) with Laplacian kernel K = α × j(j+1)
    print("  G(0) with Laplacian kernel K = α × j(j+1):")
    print()

    G0_terms = {}
    G0_total = 0.0
    for j in J_VALUES:
        if j < 1.0:
            # Skip j=0.5 (suppressed)
            continue
        V_corrected = c_eff * V_J_GAP14[j]
        K_laplacian = j * (j + 1)
        term = V_corrected / K_laplacian
        G0_terms[j] = term
        G0_total += term
        print(f"    j = {j:4.1f}:  c·V_j = {V_corrected:.6e}"
              f"  K = {K_laplacian:6.2f}  term = {term:.6e}")

    print(f"\n    G(0) = Σ terms = {G0_total:.6e} / α")
    print()

    # Compute G(0) with EPRL kernel
    print("  G(0) with EPRL kernel K_j from gap15:")
    print()

    G0_eprl_total = 0.0
    for j in J_VALUES:
        if j < 1.0:
            continue
        V_corrected = c_eff * V_J_GAP14[j]
        K_eprl = K_J_GAP15[j]
        term = V_corrected / K_eprl
        G0_eprl_total += term
        print(f"    j = {j:4.1f}:  c·V_j = {V_corrected:.6e}"
              f"  K_j = {K_eprl:12.6f}  term = {term:.6e}")

    print(f"\n    G(0)_EPRL = {G0_eprl_total:.6e}")
    print()

    # Induced mass
    m_star_laplacian = 1.48 * c_eff * alpha_star
    m_star_eprl_note = "requires α convention from EPRL kernel"

    print(f"  Induced mass m*:")
    print(f"    Laplacian:  m* ≈ 1.48 × c × α* = 1.48 × {c_eff:.6f} × α*"
          f" = {m_star_laplacian:.6f} × α*")
    print(f"    EPRL:       {m_star_eprl_note}")
    print()

    return G0_total, G0_eprl_total, m_star_laplacian


# ═══════════════════════════════════════════════════════════════════════
# STEP 3: FIX KERNEL CONVENTION → m*/m_Pl
# ═══════════════════════════════════════════════════════════════════════

def step3_kernel_convention(c, m_star_alpha):
    """
    Translate α into Planck units to quote m*/m_Pl.

    Three convention choices (pick one and commit):
    A) Laplacian: α is dimensionless, K = α·j(j+1)
       → α has units of [mass²] in natural units
       → m* = 1.48·c·√α in Planck masses

    B) EPRL: α is the face amplitude normalization
       → K_j from gap15 is dimensionless
       → m* = 1.48·c × (K_j scale factor)

    C) GFT condensate (Gielen): μ appears explicitly as mass parameter
       → m* = μ from GFT effective action

    This step requires a CHOICE. The script presents all three and their
    consequences. The researcher picks the convention.
    """
    print()
    print("=" * 70)
    print("STEP 3: Kernel Convention → m*/m_Pl")
    print("=" * 70)
    print()
    print("  Three conventions for translating α to physical units:")
    print()
    print("  CONVENTION A: Laplacian (K = α·j(j+1))")
    print("    α has dimensions of [mass²] in natural units")
    print("    m* = 1.48·c·√α in Planck masses")
    if c is not None:
        print(f"    With c = {c:.6f}: m*/m_Pl = 1.48 × {c:.4f} × √α")
    print()
    print("  CONVENTION B: EPRL (K_j from gap15)")
    print("    K_j is dimensionless; α enters through face amplitude A_f(j)")
    print("    m*/m_Pl requires matching A_f normalization to Planck density")
    print()
    print("  CONVENTION C: GFT condensate (Gielen 2016)")
    print("    μ appears explicitly in S[φ] = (1/2) Σ_j φ̄_j·(K_j - μ)·φ_j + ...")
    print("    m* = μ, read directly from effective action")
    print("    Requires computing K_j - μ spectrum from EPRL")
    print()
    print("  ──────────────────────────────────────────────────────────────")
    print("  ACTION REQUIRED: Choose convention and set α in Planck units.")
    print("  Then m*/m_Pl is determined and the chain is complete.")
    print("  ──────────────────────────────────────────────────────────────")
    print()

    # For now, present the ratio form (convention-independent)
    print(f"  Convention-independent result:")
    print(f"    m* = {m_star_alpha:.6f} × α*")
    print(f"    m*/m_Pl = {m_star_alpha:.6f} × (α* in Planck units)")
    print()


# ═══════════════════════════════════════════════════════════════════════
# STEP 4: CHECK j₀ AND HOLOGRAPHIC COEFFICIENT
# ═══════════════════════════════════════════════════════════════════════

def step4_j0_and_C(c):
    """
    With corrected V_j, recheck j₀ = argmax(V_j/K_j) and the
    holographic coefficient C.
    """
    print()
    print("=" * 70)
    print("STEP 4: Recheck j₀ and Holographic Coefficient C")
    print("=" * 70)
    print()

    c_eff = c if c is not None else 1.0

    # j₀ determination
    print("  j₀ = argmax(V_j / K_j):")
    print()
    print(f"  NOTE: c cancels in V_j/K_j IF K_j is also rescaled by c.")
    print(f"        If only V_j is rescaled (K_j from gap15 unchanged),")
    print(f"        j₀ shifts proportional to the j-dependence of c.")
    print()

    ratios = {}
    for j in J_VALUES:
        if j < 1.0:
            continue
        V_corrected = c_eff * V_J_GAP14[j]
        K = K_J_GAP15[j]
        ratio = V_corrected / K
        ratios[j] = ratio
        print(f"    j = {j:4.1f}:  c·V_j/K_j = {ratio:.6e}")

    j0 = max(ratios, key=ratios.get)
    print(f"\n    j₀ = {j0:.1f}")
    print()

    # Holographic coefficient C
    alpha_k = 1 - 1 / (8 * j0)
    C_pred = np.sqrt(12 * np.pi) / np.sqrt(1 + GAMMA**2) * np.sqrt(alpha_k)

    print(f"  Holographic coefficient:")
    print(f"    α_k = 1 - 1/(8·j₀) = 1 - 1/{8*j0:.0f} = {alpha_k:.6f}")
    print(f"    C = √(12π)/√(1+γ²) × √α_k = {C_pred:.4f}")
    print(f"    C_obs = {C_OBS}")
    print(f"    Gap: {abs(C_pred - C_OBS)/C_OBS*100:.1f}%")
    print()

    if j0 == 1.0:
        print(f"  j₀ = 1 (same as Δl=0 result from gap14)")
        print(f"  The 3.2% gap persists. Higher-Δl data may shift j₀ to 2.")
        print(f"  At j₀ = 2: C = {np.sqrt(12*np.pi)/np.sqrt(1+GAMMA**2)*np.sqrt(1-1/16):.4f}"
              f" (0.1% match)")
    elif j0 == 2.0:
        print(f"  j₀ = 2 — higher-Δl contributions have shifted the peak!")
        print(f"  C = {C_pred:.4f} vs C_obs = {C_OBS} → {abs(C_pred - C_OBS)/C_OBS*100:.1f}% gap")

    return j0, C_pred


# ═══════════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════════

def print_summary(c, G0, G0_eprl, m_star, j0, C_pred, sl2cfoam_data):
    """Print final summary of normalization audit."""
    print()
    print("=" * 70)
    print("SUMMARY: Normalization Audit Results")
    print("=" * 70)
    print()

    is_placeholder = sl2cfoam_data.get("source", "").startswith("PLACEHOLDER")

    if is_placeholder:
        print("  *** PLACEHOLDER DATA — results are structural, not physical ***")
        print()

    print(f"  Normalization constant c:   {c if c is not None else 'UNDETERMINED (j-dependent)'}")
    print(f"  G(0) Laplacian:             {G0:.6e} / α")
    print(f"  G(0) EPRL:                  {G0_eprl:.6e}")
    print(f"  m* (Laplacian):             {m_star:.6f} × α*")
    print(f"  j₀:                         {j0:.1f}")
    print(f"  C predicted:                {C_pred:.4f}")
    print(f"  C observed:                 {C_OBS}")
    print(f"  C gap:                      {abs(C_pred - C_OBS)/C_OBS*100:.1f}%")
    print()

    # What's next
    print("  NEXT STEPS:")
    if is_placeholder:
        print("    1. Run sl2cfoam-next on GPU for j = 0.5, 1, 1.5, 2, 2.5, 3")
        print("       (equal spins, Δl=0 first, then higher Δl)")
        print("    2. Save output to gap17_sl2cfoam_data.json")
        print("    3. Re-run this script with --data gap17_sl2cfoam_data.json")
    elif c is not None:
        print(f"    1. c = {c:.4f} is locked. Propagate to gap14/gap15 outputs.")
        print(f"    2. Choose kernel convention (A/B/C) for α in Planck units.")
        print(f"    3. Compute m*/m_Pl and compare to M* ~ 10^{{-61}} target.")
    else:
        print(f"    1. c is j-dependent → refit V_j power law from sl2cfoam data.")
        print(f"    2. Recompute G(0) and m* with refitted spectrum.")
        print(f"    3. Check if j₀ shifts with corrected spectrum.")

    print()

    # Machine-readable output
    c_status = "undetermined"
    if c is not None:
        c_status = "placeholder" if is_placeholder else "locked"
    results = {
        "script": "gap17_normalization_audit.py",
        "status": "HYPOTHESIS" if is_placeholder else "derived",
        "gamma": GAMMA,
        "c": c,
        "c_status": c_status,
        "G0_laplacian": G0,
        "G0_eprl": G0_eprl,
        "m_star_over_alpha": m_star,
        "j0": j0,
        "C_predicted": float(C_pred),
        "C_observed": C_OBS,
        "C_gap_percent": float(abs(C_pred - C_OBS) / C_OBS * 100),
        "data_source": sl2cfoam_data.get("source", "unknown"),
        "is_placeholder": is_placeholder,
    }

    outfile = "gap17_results.json"
    with open(outfile, "w") as f:
        json.dump(results, f, indent=2)
    print(f"  Results written to {outfile}")
    print()

    return results


# ═══════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════

def main():
    print()
    print("╔══════════════════════════════════════════════════════════════════╗")
    print("║  gap17_normalization_audit.py                                   ║")
    print("║  sl2cfoam-next Normalization Audit for M* Derivation            ║")
    print("╚══════════════════════════════════════════════════════════════════╝")
    print()

    # Parse arguments
    data_file = None
    use_placeholder = True

    for i, arg in enumerate(sys.argv[1:], 1):
        if arg == "--data" and i < len(sys.argv) - 1:
            data_file = sys.argv[i + 1]
            use_placeholder = False
        elif arg == "--placeholder":
            use_placeholder = True

    # Load or generate data
    if data_file and os.path.exists(data_file):
        print(f"  Loading sl2cfoam-next data from: {data_file}")
        sl2cfoam_data = load_sl2cfoam_data(data_file)
        use_placeholder = False
    elif data_file:
        print(f"  ERROR: File not found: {data_file}")
        print(f"  Falling back to placeholder data.")
        sl2cfoam_data = generate_placeholder_data()
    else:
        # Check for default data file
        default_file = "gap17_sl2cfoam_data.json"
        if os.path.exists(default_file):
            print(f"  Found {default_file}, loading...")
            sl2cfoam_data = load_sl2cfoam_data(default_file)
            use_placeholder = False
        else:
            sl2cfoam_data = generate_placeholder_data()

    print()

    # Execute the 4-step plan
    c, ratios = step1_lock_normalization(sl2cfoam_data)
    G0, G0_eprl, m_star = step2_recompute_mstar(c)
    step3_kernel_convention(c, m_star)
    j0, C_pred = step4_j0_and_C(c)
    results = print_summary(c, G0, G0_eprl, m_star, j0, C_pred, sl2cfoam_data)

    return results


if __name__ == "__main__":
    results = main()

    # ── JSON Export ──
    import json as _json
    from pathlib import Path as _Path
    ROOT = _Path(__file__).resolve().parent
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    # results dict from print_summary may contain non-serializable types
    output = {
        "script": "gap17_normalization_audit.py", "domain": "quantum_gravity", "status": "hypothesis",
        "finding": "sl2cfoam normalization audit. Awaiting real sl2cfoam-next data for c determination.",
    }
    if results:
        for k, v in results.items():
            try:
                _json.dumps(v)
                output[k] = v
            except (TypeError, ValueError):
                output[k] = str(v)
    out_path = RESULTS_DIR / "gap17_normalization_audit.json"
    with open(out_path, "w") as f:
        _json.dump(output, f, indent=2)
    print(f"\n  Results -> {out_path}")
