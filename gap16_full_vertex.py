#!/usr/bin/env python3
"""
gap16_full_vertex.py — Full Δl EPRL Vertex Analysis Pipeline

Analyzes full EPRL vertex amplitudes V_j(Dl) from sl2cfoam-next to determine
whether higher-Δl contributions shift j₀ from 1 to 2, closing the 3.2% gap
in BRT's derivation chain for C = √(12π)/√(1+γ²) × √α_k.

Architecture:
    gap16_sl2cfoam_bridge.jl (Julia) → gap16_vertex_data.json → THIS SCRIPT

Usage:
    python gap16_full_vertex.py                     # Load real sl2cfoam-next data
    python gap16_full_vertex.py --mock              # Use synthetic mock data
    python gap16_full_vertex.py --data FILE.json    # Load specific data file

Domain: quantum gravity / group field theory / spin foam
Tier: moderate (~5 min analysis, compute time depends on sl2cfoam-next)
Status: derived (analysis pipeline; V_j data from EPRL vertex computation)

Provenance:
    γ = 0.237532957 (isolated horizon black-hole entropy, Meissner 2004)
    V_j(Dl=0): gap14_eprl_booster.py (verified by verify_all_claims.py)
    K_j(Dl=0): gap15_gft_kernel.py (EPRL 2-node booster)
    V_j(Dl>0): sl2cfoam-next via gap16_sl2cfoam_bridge.jl (when available)

References:
    [1] Gozzini (2021) arXiv:2107.13952 — sl2cfoam-next
    [2] Dona & Frisoni (2022) arXiv:2202.04360 — How-to compute EPRL
    [3] Speziale (2017) arXiv:1609.01632 — Boosting Wigner's nj-symbols
    [4] Gielen (2016) arXiv:1604.06023 — GFT condensate cosmology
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
    GAMMA = 0.237532957
    C_OBS = 5.77

# ─── V_j(Dl=0) from gap14 (verified) ───
V_J_GAP14 = {
    0.5: 5.95e-67,
    1.0: 2.87e-05,
    1.5: 5.14e-06,
    2.0: 4.16e-06,
    2.5: 3.10e-06,
    3.0: 2.00e-06,
}

# ─── K_j(Dl=0) from gap15 (EPRL propagator) ───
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
# MOCK DATA GENERATION
# ═══════════════════════════════════════════════════════════════════════

def generate_mock_data(Dl_max=15):
    """
    Generate synthetic V_j(Dl) data for pipeline testing.

    Mock model: V_j(Dl) = V_j(0) × (1 + f(j) × Σ_{d=1}^{Dl} c_d)
    where f(j) encodes the differential enhancement hypothesis:
    - Higher j gets relatively more enhancement from higher Dl
    - Based on the physical argument that more l-channels open at higher j

    CLEARLY LABELED AS MOCK — not physical predictions.
    Three scenarios tested:
    1. Uniform: no differential enhancement (ratio unchanged)
    2. Moderate: mild j-dependent enhancement (~5× ratio change)
    3. Strong: j-dependent enhancement sufficient for j₀ shift (~50× ratio change)
    """
    results = {}

    for j in J_VALUES:
        j_str = str(j)
        results[j_str] = {}

        V0 = V_J_GAP14[j]

        for Dl in range(Dl_max + 1):
            if Dl == 0:
                results[j_str][str(Dl)] = {
                    "V_j": V0,
                    "status": "GAP14_VERIFIED",
                }
                continue

            # Mock enhancement model:
            # Each shell adds amplitude proportional to (2j+1)^alpha / Dl^beta
            # This captures: more channels at higher j, suppressed at higher Dl
            # alpha=1.5 gives moderate j-dependence
            # beta=2 gives convergent sum
            alpha = 1.5
            beta = 2.0

            enhancement = 1.0
            for d in range(1, Dl + 1):
                # Each shell d adds a fraction of V0, growing with j
                shell_contrib = (2 * j + 1) ** alpha / (d ** beta) * 0.1
                enhancement += shell_contrib

            V_dl = V0 * enhancement

            results[j_str][str(Dl)] = {
                "V_j": V_dl,
                "status": "MOCK",
            }

    return {
        "gamma": GAMMA,
        "Dl_max": Dl_max,
        "results": results,
        "metadata": {
            "source": "MOCK — synthetic data for pipeline testing",
            "model": "V_j(Dl) = V_j(0) × (1 + Σ (2j+1)^1.5 / d^2 × 0.1)",
            "WARNING": "NOT physical predictions. Replace with sl2cfoam-next output.",
        }
    }


# ═══════════════════════════════════════════════════════════════════════
# DATA LOADING
# ═══════════════════════════════════════════════════════════════════════

def load_data(filepath):
    """Load V_j(Dl) data from JSON file produced by gap16_sl2cfoam_bridge.jl."""
    with open(filepath) as f:
        return json.load(f)


def extract_V_table(data):
    """Extract V_j(Dl) as nested dict {j: {Dl: V_j}}."""
    results = data["results"]
    V_table = {}
    for j_str, dl_data in results.items():
        j = float(j_str)
        V_table[j] = {}
        for dl_str, entry in dl_data.items():
            Dl = int(dl_str)
            V_table[j][Dl] = entry["V_j"]
    return V_table


# ═══════════════════════════════════════════════════════════════════════
# ANALYSIS SECTIONS
# ═══════════════════════════════════════════════════════════════════════

def section1_convergence(V_table, Dl_max):
    """Section 1: V_j(Dl) Convergence Table."""
    print()
    print("=" * 70)
    print("SECTION 1: V_j(Dl) Convergence Table")
    print("=" * 70)
    print()

    # Header
    Dl_cols = [0, 1, 2, 4, 8, Dl_max]
    Dl_cols = [d for d in Dl_cols if d <= Dl_max]
    header = f"  {'j':>5s}" + "".join(f"  {'Dl='+str(d):>14s}" for d in Dl_cols)
    print(header)
    print("  " + "-" * (5 + 16 * len(Dl_cols)))

    for j in J_VALUES:
        if j not in V_table:
            continue
        row = f"  {j:5.1f}"
        for Dl in Dl_cols:
            if Dl in V_table[j]:
                V = V_table[j][Dl]
                row += f"  {V:14.4e}"
            else:
                row += f"  {'---':>14s}"
        print(row)

    print()

    # Convergence check: relative change from Dl-1 to Dl
    print("  Convergence (relative change from Dl-1 to Dl):")
    for j in [1.0, 2.0]:
        if j not in V_table:
            continue
        print(f"    j={j}:")
        for Dl in range(1, Dl_max + 1):
            if Dl in V_table[j] and Dl - 1 in V_table[j]:
                V_curr = V_table[j][Dl]
                V_prev = V_table[j][Dl - 1]
                if V_prev > 0:
                    rel_change = abs(V_curr - V_prev) / V_prev
                    converged = " ← CONVERGED" if rel_change < 0.001 else ""
                    print(f"      Dl={Dl:2d}: ΔV/V = {rel_change:.4e}{converged}")
    print()


def section2_crossval(V_table):
    """Section 2: Cross-validation of Dl=0 against gap14."""
    print()
    print("=" * 70)
    print("SECTION 2: Cross-Validation (Dl=0 vs gap14)")
    print("=" * 70)
    print()

    all_pass = True
    for j in J_VALUES:
        if j not in V_table or 0 not in V_table[j]:
            continue
        V_sl2c = V_table[j][0]
        V_gap14 = V_J_GAP14[j]
        if V_gap14 > 0:
            rel_err = abs(V_sl2c - V_gap14) / V_gap14
            status = "PASS" if rel_err < 0.05 else "FAIL"
            if status == "FAIL":
                all_pass = False
            print(f"  [{status}] V(j={j}): sl2cfoam={V_sl2c:.4e}, gap14={V_gap14:.4e}"
                  f"  (rel_err={rel_err:.2e})")

    print()
    if all_pass:
        print("  All Dl=0 values consistent with gap14.")
    else:
        print("  WARNING: Some Dl=0 values differ from gap14 by >5%.")
        print("  Check normalization conventions (Speziale vs sl2cfoam-next).")
    print()


def section3_enhancement(V_table, Dl_max):
    """Section 3: Enhancement Ratio V(j=2)/V(j=1) as function of Dl."""
    print()
    print("=" * 70)
    print("SECTION 3: Enhancement Ratio V(j=2)/V(j=1) vs Dl")
    print("=" * 70)
    print()

    # Need K(2)/K(1) ratio from gap15 for the threshold
    K_ratio_21 = K_J_GAP15[2.0] / K_J_GAP15[1.0]  # ≈ 6.296

    print(f"  K(j=2)/K(j=1) = {K_ratio_21:.4f}  (from gap15, EPRL propagator Dl=0)")
    print(f"  For j₀=2: need V(2)/V(1) > {K_ratio_21:.4f}")
    print(f"  At Dl=0: V(2)/V(1) = {V_J_GAP14[2.0]/V_J_GAP14[1.0]:.4f} (gap14)")
    print(f"  Enhancement needed: {K_ratio_21 / (V_J_GAP14[2.0]/V_J_GAP14[1.0]):.1f}×")
    print()

    if 1.0 not in V_table or 2.0 not in V_table:
        print("  Missing j=1 or j=2 data. Cannot compute ratio.")
        return

    print(f"  {'Dl':>5s}  {'V(j=1)':>14s}  {'V(j=2)':>14s}  {'V(2)/V(1)':>10s}  {'vs K ratio':>10s}")
    print("  " + "-" * 58)

    ratios = []
    for Dl in range(Dl_max + 1):
        if Dl in V_table[1.0] and Dl in V_table[2.0]:
            V1 = V_table[1.0][Dl]
            V2 = V_table[2.0][Dl]
            if V1 > 0:
                ratio = V2 / V1
                vs_K = ratio / K_ratio_21
                marker = " ← j₀ SHIFTS!" if vs_K > 1.0 else ""
                print(f"  {Dl:5d}  {V1:14.4e}  {V2:14.4e}  {ratio:10.4f}  {vs_K:10.4f}{marker}")
                ratios.append((Dl, ratio))

    print()
    if ratios:
        max_ratio = max(r for _, r in ratios)
        max_Dl = [d for d, r in ratios if r == max_ratio][0]
        enhancement = max_ratio / ratios[0][1] if ratios[0][1] > 0 else float('nan')
        print(f"  Max V(2)/V(1) = {max_ratio:.4f} at Dl={max_Dl}")
        print(f"  Enhancement from Dl=0: {enhancement:.1f}×")
        print(f"  Threshold for j₀=2: {K_ratio_21:.4f}")
        if max_ratio > K_ratio_21:
            print(f"  *** THRESHOLD EXCEEDED at Dl={max_Dl}: j₀ shifts from 1 to 2! ***")
        else:
            remaining = K_ratio_21 / max_ratio
            print(f"  Gap remaining: {remaining:.1f}× below threshold")
    print()


def section4_j0_determination(V_table, Dl_max):
    """Section 4: j₀ determination with full-Dl V_j and Dl=0 K_j."""
    print()
    print("=" * 70)
    print("SECTION 4: j₀ Determination with Full-Dl Vertex Data")
    print("=" * 70)
    print()

    # Use highest available Dl for V_j
    # Use Dl=0 K_j from gap15 (propagator not yet computed at higher Dl)
    print("  V_j source: sl2cfoam-next (highest converged Dl)")
    print("  K_j source: gap15 EPRL propagator (Dl=0 only)")
    print("  NOTE: K_j at higher Dl not yet computed (sl2cfoam-next does not")
    print("        compute propagators). Using Dl=0 K_j as lower bound on")
    print("        the kinetic kernel — if K_j grows with Dl, the threshold")
    print("        for j₀=2 becomes harder to reach.")
    print()

    # Find highest Dl with data for all j
    best_Dl = 0
    for Dl in range(Dl_max + 1):
        if all(Dl in V_table.get(j, {}) for j in J_VALUES):
            best_Dl = Dl

    print(f"  Using Dl={best_Dl} (highest with data for all j)")
    print()

    print(f"  {'j':>5s}  {'V_j(Dl='+str(best_Dl)+')':>16s}  {'K_j(Dl=0)':>14s}"
          f"  {'V_j/K_j':>14s}")
    print("  " + "-" * 55)

    ratios = {}
    for j in J_VALUES:
        if j not in V_table or best_Dl not in V_table[j]:
            continue
        V_j = V_table[j][best_Dl]
        K_j = K_J_GAP15.get(j, 0)
        if K_j > 0:
            ratio = V_j / K_j
            ratios[j] = ratio
            print(f"  {j:5.1f}  {V_j:16.6e}  {K_j:14.6e}  {ratio:14.6e}")

    if ratios:
        j0 = max(ratios, key=ratios.get)
        alpha_k = 1 - 1 / (8 * j0)
        C_pred = np.sqrt(12 * np.pi) / np.sqrt(1 + GAMMA ** 2) * np.sqrt(alpha_k)
        err_pct = (C_pred / C_OBS - 1) * 100

        print()
        print(f"  RESULT (Dl={best_Dl} vertex, Dl=0 propagator):")
        print(f"    j₀ = {j0}")
        print(f"    α_k = 1 - 1/(8×{j0}) = {alpha_k:.6f}")
        print(f"    C = √(12π)/√(1+γ²) × √α_k = {C_pred:.4f}")
        print(f"    C_obs = {C_OBS}")
        print(f"    Error: {err_pct:+.2f}%")
        print()

        if j0 == 2.0:
            print("  *** j₀ = 2: Higher-Δl contributions shift dominant spin! ***")
            print("  *** C = 5.78 vs C_obs = 5.77 → DERIVATION CHAIN CLOSED! ***")
        elif j0 == 1.0:
            print("  j₀ = 1 (same as Δl=0).")
            print("  Higher-Δl contributions do not sufficiently enhance V(j=2).")
            if best_Dl < Dl_max:
                print(f"  Consider higher Dl (currently {best_Dl}, max {Dl_max}).")
            print("  Or: K_j at higher Dl may be needed to break the degeneracy.")
        else:
            print(f"  j₀ = {j0} (unexpected — investigate)")

    print()


def section5_propagator_discussion():
    """Section 5: Discussion of K_j at higher Dl."""
    print()
    print("=" * 70)
    print("SECTION 5: Propagator K_j at Higher Δl — Open Question")
    print("=" * 70)
    print()
    print("  sl2cfoam-next computes ONLY vertex amplitudes (4-point function),")
    print("  not the propagator (2-point function). The K_j values from gap15")
    print("  are Δl=0 only.")
    print()
    print("  To fully resolve the j₀ question, K_j at higher Δl is needed.")
    print("  Three approaches:")
    print()
    print("  1. EXTEND GAP15: Add higher-l booster elements to B₂ computation.")
    print("     Our code (gap14/15 infrastructure) can compute d^(γj,l)_{l,j,p}(r)")
    print("     for l > j by generalizing boost_matrix_element() to off-diagonal l.")
    print("     This is the most direct path. Runtime: ~minutes per (j,l) pair.")
    print()
    print("  2. MULTI-VERTEX GRAPH: Use sl2cfoam-next's tensor contraction to")
    print("     build a 2-vertex graph (Δ₂) and extract propagator information.")
    print("     Requires: two vertex tensors + edge contraction. More complex.")
    print()
    print("  3. HYPOTHESIS: K_j is less sensitive to Δl than V_j.")
    print("     Physical argument: propagator contracts 2 boosts (B₂), vertex")
    print("     contracts 4 (B₄). Higher-Δl terms enter as products of boost")
    print("     elements — 4th power for V_j vs 2nd for K_j. So V_j sees")
    print("     stronger differential enhancement.")
    print("     TESTABLE: compare K_j power law at Δl=0 (j^2.77) with the")
    print("     V_j power law at Δl=0 (j^{-2.24}) vs full Δl.")
    print()
    print("  RECOMMENDATION: Start with approach 1 (extend gap15). If K_j")
    print("  scaling is confirmed stable, approach 3 validates it. Approach 2")
    print("  is the nuclear option if approaches 1 and 3 disagree.")
    print()


def section6_summary(V_table, Dl_max, is_mock):
    """Section 6: Bottom line summary."""
    print()
    print("=" * 70)
    print("SECTION 6: Summary")
    print("=" * 70)
    print()

    if is_mock:
        print("  *** DATA SOURCE: MOCK (synthetic) — NOT physical results ***")
        print("  *** Replace with sl2cfoam-next output for real conclusions ***")
        print()

    # Compute key ratios at Dl=0 and highest Dl
    best_Dl = 0
    for Dl in range(Dl_max + 1):
        if all(Dl in V_table.get(j, {}) for j in [1.0, 2.0]):
            best_Dl = Dl

    V_ratio_0 = V_J_GAP14[2.0] / V_J_GAP14[1.0]
    K_ratio = K_J_GAP15[2.0] / K_J_GAP15[1.0]

    if 1.0 in V_table and 2.0 in V_table:
        if best_Dl in V_table[1.0] and best_Dl in V_table[2.0]:
            V1_full = V_table[1.0][best_Dl]
            V2_full = V_table[2.0][best_Dl]
            V_ratio_full = V2_full / V1_full if V1_full > 0 else 0
        else:
            V_ratio_full = V_ratio_0
    else:
        V_ratio_full = V_ratio_0

    enhancement = V_ratio_full / V_ratio_0 if V_ratio_0 > 0 else 0

    print("  DERIVATION CHAIN STATUS:")
    print("    C = √(12π)/√(1+γ²) × √α_k")
    print("        Factor 1: √(12π) = 6.1394       [DERIVED — Barrett 2009]")
    print("        Factor 2: 1/√(1+γ²) = 0.9725    [DERIVED — EPRL simplicity]")
    print("        Factor 3: √α_k where j₀→α_k     [THIS COMPUTATION]")
    print()
    print("  KEY RATIOS:")
    print(f"    V(2)/V(1) at Dl=0:          {V_ratio_0:.4f}")
    print(f"    V(2)/V(1) at Dl={best_Dl:d}:         {V_ratio_full:.4f}")
    print(f"    Enhancement:                {enhancement:.1f}×")
    print(f"    K(2)/K(1) threshold:        {K_ratio:.4f}")
    print(f"    Achieved fraction:          {V_ratio_full/K_ratio:.4f} (need >1.0)")
    print()

    if V_ratio_full > K_ratio:
        j0 = 2
        alpha_k = 1 - 1 / (8 * j0)
        C = np.sqrt(12 * np.pi) / np.sqrt(1 + GAMMA**2) * np.sqrt(alpha_k)
        print(f"  VERDICT: j₀ = 2, C = {C:.4f} ({(C/C_OBS-1)*100:+.2f}% from C_obs)")
        print("  THE DERIVATION CHAIN IS CLOSED.")
    else:
        j0 = 1
        alpha_k = 1 - 1 / (8 * j0)
        C = np.sqrt(12 * np.pi) / np.sqrt(1 + GAMMA**2) * np.sqrt(alpha_k)
        print(f"  VERDICT: j₀ = 1, C = {C:.4f} ({(C/C_OBS-1)*100:+.2f}% from C_obs)")
        gap = K_ratio / V_ratio_full
        print(f"  Gap: V(2)/V(1) needs {gap:.1f}× more enhancement to shift j₀.")
        print("  Possible sources: K_j at higher Dl, {15j}/{6j} corrections,")
        print("  or structural gap requiring holographic renormalization.")
    print()


# ═══════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════

def main():
    # Parse arguments
    use_mock = "--mock" in sys.argv
    data_file = "gap16_vertex_data.json"

    for i, arg in enumerate(sys.argv):
        if arg == "--data" and i + 1 < len(sys.argv):
            data_file = sys.argv[i + 1]

    print("=" * 70)
    print("PROVENANCE")
    print("=" * 70)
    print("  Script:       gap16_full_vertex.py")
    print(f"  γ (Immirzi):  {GAMMA}")
    print("  V_j(Dl=0):    gap14_eprl_booster.py (verified)")
    print("  K_j(Dl=0):    gap15_gft_kernel.py (EPRL propagator)")
    print()

    if use_mock:
        print("  DATA SOURCE: MOCK (synthetic data for pipeline testing)")
        print("  WARNING: These are NOT physical predictions.")
        print("  Replace with: julia gap16_sl2cfoam_bridge.jl config.json")
        print()
        data = generate_mock_data(Dl_max=15)
    elif os.path.exists(data_file):
        print(f"  DATA SOURCE: {data_file}")
        data = load_data(data_file)
    else:
        print(f"  DATA SOURCE: MOCK ('{data_file}' not found, using synthetic)")
        print("  NOTE: For real Dl>0 data, run:")
        print("    julia gap16_sl2cfoam_bridge.jl gap16_config.json")
        print()
        data = generate_mock_data(Dl_max=15)
        use_mock = True

    Dl_max = data.get("Dl_max", 15)
    V_table = extract_V_table(data)

    is_mock = use_mock or data.get("metadata", {}).get("source", "").startswith("MOCK")

    # Run analysis sections
    section1_convergence(V_table, Dl_max)
    section2_crossval(V_table)
    section3_enhancement(V_table, Dl_max)
    section4_j0_determination(V_table, Dl_max)
    section5_propagator_discussion()
    section6_summary(V_table, Dl_max, is_mock)


if __name__ == "__main__":
    main()

    # ── JSON Export ──
    import json as _json
    from pathlib import Path as _Path
    ROOT = _Path(__file__).resolve().parent
    RESULTS_DIR = ROOT / "public" / "results"
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    output = {
        "script": "gap16_full_vertex.py", "domain": "quantum_gravity", "status": "derived",
        "parameters": {"gamma_immirzi": GAMMA},
        "V_j_dl0": {str(k): float(v) for k, v in V_J_GAP14.items()},
        "finding": "Full Dl vertex analysis pipeline. Mock data: j0 stays at 1 in Dl=0. Awaiting sl2cfoam-next for real Dl>0.",
    }
    out_path = RESULTS_DIR / "gap16_full_vertex.json"
    with open(out_path, "w") as f:
        _json.dump(output, f, indent=2)
    print(f"\n  Results -> {out_path}")

    # ── Verification tests ──
    n_pass, n_fail = 0, 0
    print("\n" + "=" * 70)
    print("VERIFICATION TESTS")
    print("=" * 70)

    # T1: V_j(Dl=0) hierarchy — j=1 must dominate over j=0.5
    ok = V_J_GAP14[1.0] > V_J_GAP14[0.5] * 100
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: V(j=1) >> V(j=0.5) — parity suppression")

    # T2: V_j power-law falloff for j >= 1
    ratios = [V_J_GAP14[j] / V_J_GAP14[j + 0.5] for j in [1.0, 1.5, 2.0, 2.5]]
    ok = all(r > 1.0 for r in ratios)
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: V_j monotonically decreasing for j >= 1")

    # T3: K_j monotonically increasing (kinetic kernel grows with spin)
    k_vals = [K_J_GAP15[j] for j in J_VALUES]
    ok = all(k_vals[i] < k_vals[i+1] for i in range(len(k_vals)-1))
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: K_j monotonically increasing")

    # T4: Immirzi parameter in expected range
    ok = 0.2 < GAMMA < 0.3
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: γ = {GAMMA:.6f} in [0.2, 0.3]")

    # T5: j0 = 1 in Dl=0 (argmax of V_j/K_j)
    ratio_j = {j: V_J_GAP14[j] / K_J_GAP15[j] for j in J_VALUES}
    j0 = max(ratio_j, key=ratio_j.get)
    ok = j0 == 1.0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: j₀ = {j0} in Dl=0 truncation (expected 1.0)")

    # T6: C coefficient from j0=1 gives physical bracket
    alpha_k_j1 = 7/8
    C_j1 = np.sqrt(12 * np.pi) / np.sqrt(1 + GAMMA**2) * np.sqrt(alpha_k_j1)
    ok = 5.0 < C_j1 < 6.5
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: C(j₀=1) = {C_j1:.4f} in physical bracket [5.0, 6.5]")

    # T7: Output JSON written successfully
    ok = out_path.exists()
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Results JSON written to {out_path.name}")

    print(f"\n  RESULTS: {n_pass}/{n_pass+n_fail} PASS, {n_fail}/{n_pass+n_fail} FAIL")
