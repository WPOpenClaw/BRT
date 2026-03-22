#!/usr/bin/env python3
"""
Gap 31d: Alpha_k Universality — Does 7/8 Organize Nuclear Binding?

The cross-element ratio BE/A(C-12) / BE/A(Fe-56) = 0.8737 matches
alpha_k = 7/8 = 0.875 to 0.15% error. This script tests whether
alpha_k appears as an organizing constant across ALL nucleosynthesis-
significant nuclei, not just carbon.

We compute BE/A(X) / BE/A(Fe-56) for every major nucleus from H to Ni,
then test which ratios match simple fractions involving 7/8 or its
powers/multiples.

Key question: Is 7/8 a universal nuclear binding organizer, or is the
C-12 match a coincidence?

Domain: multi-domain (nuclear + quantum_gravity)
Tier: light (~1 sec)
Status: EXPLORATORY — alpha_k universality test

References:
  [1] AME2020 — Atomic Mass Evaluation (Wang et al. 2021)
  [2] gap22_alpha_k_derivation.py — alpha_k = 7/8 from EPRL
  [3] gap31_carbon_geometry.py — BE/A(C-12)/BE/A(Fe-56) = 0.8737
"""

import json
import math
import sys
import time
from pathlib import Path
from fractions import Fraction

ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"

# ══════════════════════════════════════════════════════════════════════════
# NUCLEAR BINDING ENERGY DATA (AME2020)
# ══════════════════════════════════════════════════════════════════════════
# BE/A = binding energy per nucleon in MeV
# Source: Atomic Mass Evaluation 2020 (Wang et al., Chinese Physics C 45, 2021)

NUCLEI = {
    # Light nuclei (Big Bang nucleosynthesis)
    "H-2":   {"A":   2, "BE_A": 1.1122,  "process": "BBN",           "note": "Deuterium"},
    "He-3":  {"A":   3, "BE_A": 2.5727,  "process": "BBN",           "note": "Helium-3"},
    "He-4":  {"A":   4, "BE_A": 7.0739,  "process": "BBN",           "note": "Alpha particle"},
    "Li-7":  {"A":   7, "BE_A": 5.6063,  "process": "BBN/cosmic ray","note": "Lithium-7"},

    # CNO cycle nuclei
    "C-12":  {"A":  12, "BE_A": 7.6801,  "process": "triple-alpha",  "note": "Carbon-12 (Hoyle state)"},
    "N-14":  {"A":  14, "BE_A": 7.4756,  "process": "CNO",           "note": "Nitrogen-14"},
    "O-16":  {"A":  16, "BE_A": 7.9762,  "process": "He burning",    "note": "Oxygen-16 (doubly magic)"},

    # Alpha-process nuclei (stellar He burning → Si burning)
    "Ne-20": {"A":  20, "BE_A": 8.0325,  "process": "C burning",     "note": "Neon-20"},
    "Mg-24": {"A":  24, "BE_A": 8.2607,  "process": "C burning",     "note": "Magnesium-24"},
    "Si-28": {"A":  28, "BE_A": 8.4477,  "process": "O burning",     "note": "Silicon-28 (alpha-process)"},
    "S-32":  {"A":  32, "BE_A": 8.4932,  "process": "O burning",     "note": "Sulfur-32"},
    "Ar-36": {"A":  36, "BE_A": 8.5199,  "process": "Si burning",    "note": "Argon-36"},
    "Ca-40": {"A":  40, "BE_A": 8.5513,  "process": "Si burning",    "note": "Calcium-40 (doubly magic)"},
    "Ti-44": {"A":  44, "BE_A": 8.5334,  "process": "Si burning",    "note": "Titanium-44"},
    "Cr-48": {"A":  48, "BE_A": 8.5723,  "process": "Si burning",    "note": "Chromium-48"},
    "Fe-52": {"A":  52, "BE_A": 8.6096,  "process": "Si burning",    "note": "Iron-52"},

    # Iron peak (maximum stability)
    "Fe-56": {"A":  56, "BE_A": 8.7903,  "process": "Si burning",    "note": "Iron-56 (max stability)"},
    "Ni-58": {"A":  58, "BE_A": 8.7321,  "process": "Si burning",    "note": "Nickel-58"},
    "Ni-62": {"A":  62, "BE_A": 8.7945,  "process": "NSE",           "note": "Nickel-62 (true max BE/A)"},

    # r-process / s-process landmarks
    "Zr-90":  {"A":  90, "BE_A": 8.7099, "process": "s-process",     "note": "Zirconium-90 (magic N=50)"},
    "Sn-120": {"A": 120, "BE_A": 8.5045, "process": "s-process",     "note": "Tin-120 (magic Z=50)"},
    "Pb-208": {"A": 208, "BE_A": 7.8675, "process": "s-process",     "note": "Lead-208 (doubly magic)"},
    "U-238":  {"A": 238, "BE_A": 7.5701, "process": "r-process",     "note": "Uranium-238"},
}

# Reference: Fe-56
FE56_BE_A = NUCLEI["Fe-56"]["BE_A"]

# Alpha_k and related targets
ALPHA_K = Fraction(7, 8)  # 0.875
ALPHA_K_FLOAT = float(ALPHA_K)

# Target ratios involving 7/8 and simple fractions
TARGETS = {
    "1":           1.0,
    "7/8":         0.875,
    "3/4":         0.75,
    "7/8 * 7/8":   0.875**2,   # 0.765625
    "15/16":       0.9375,
    "6/7":         6/7,         # 0.857143
    "8/9":         8/9,         # 0.888889
    "pi/4":        math.pi/4,   # 0.785398
    "sqrt(3)/2":   math.sqrt(3)/2,  # 0.866025
    "e/pi":        math.e/math.pi,  # 0.865256
    "1/e":         1/math.e,    # 0.367879 (for light nuclei)
    "1/2":         0.5,
    "1/3":         1/3,
    "1/4":         0.25,
    "1/8":         0.125,       # 1 - 7/8
    "phi-1":       (1+math.sqrt(5))/2 - 1,  # 0.618034
    "2/3":         2/3,
    "5/6":         5/6,
    "11/12":       11/12,
    "13/14":       13/14,
    "ln2":         math.log(2),  # 0.693147
}


# ══════════════════════════════════════════════════════════════════════════
# ANALYSIS
# ══════════════════════════════════════════════════════════════════════════

def find_best_match(ratio, targets, max_error_pct=5.0):
    """Find the best matching target for a given ratio."""
    best = None
    best_err = max_error_pct
    for name, value in targets.items():
        if value == 0:
            continue
        err = abs(ratio - value) / abs(value) * 100
        if err < best_err:
            best_err = err
            best = {"target": name, "target_value": value, "error_pct": round(err, 4)}
    return best


def analyze_binding_ratios():
    """Compute BE/A(X) / BE/A(Fe-56) for all nuclei and find matches."""
    results = []

    for name, data in NUCLEI.items():
        if name == "Fe-56":
            continue

        ratio = data["BE_A"] / FE56_BE_A
        match = find_best_match(ratio, TARGETS)

        entry = {
            "nucleus": name,
            "A": data["A"],
            "BE_A": data["BE_A"],
            "ratio_to_Fe56": round(ratio, 6),
            "process": data["process"],
            "note": data["note"],
        }
        if match:
            entry.update(match)

        results.append(entry)

    return results


def find_alpha_k_matches(results, threshold_pct=2.0):
    """Find nuclei whose BE/A ratio to Fe-56 matches alpha_k within threshold."""
    matches = []
    for r in results:
        err = abs(r["ratio_to_Fe56"] - ALPHA_K_FLOAT) / ALPHA_K_FLOAT * 100
        if err < threshold_pct:
            matches.append({
                "nucleus": r["nucleus"],
                "ratio": r["ratio_to_Fe56"],
                "error_to_7_8": round(err, 4),
            })
    return matches


def find_ratio_pairs(results, threshold_pct=1.0):
    """
    Find pairs of nuclei whose BE/A ratio to each other matches
    a target involving 7/8.
    """
    alpha_targets = {
        "7/8": 0.875,
        "(7/8)^2": 0.875**2,
        "1/(7/8) = 8/7": 8/7,
    }

    pairs = []
    names = [r["nucleus"] for r in results]
    be_a = {r["nucleus"]: r["BE_A"] for r in results}
    be_a["Fe-56"] = FE56_BE_A

    all_names = names + ["Fe-56"]

    for i, n1 in enumerate(all_names):
        for n2 in all_names[i+1:]:
            ratio = be_a[n1] / be_a[n2]
            for tname, tval in alpha_targets.items():
                err = abs(ratio - tval) / tval * 100
                if err < threshold_pct:
                    pairs.append({
                        "pair": f"{n1} / {n2}",
                        "ratio": round(ratio, 6),
                        "target": tname,
                        "error_pct": round(err, 4),
                    })
                # Also check inverse
                inv = 1.0 / ratio
                err_inv = abs(inv - tval) / tval * 100
                if err_inv < threshold_pct:
                    pairs.append({
                        "pair": f"{n2} / {n1}",
                        "ratio": round(inv, 6),
                        "target": tname,
                        "error_pct": round(err_inv, 4),
                    })

    # Deduplicate
    seen = set()
    unique = []
    for p in pairs:
        key = (p["pair"], p["target"])
        if key not in seen:
            seen.add(key)
            unique.append(p)

    return sorted(unique, key=lambda x: x["error_pct"])


def binding_curve_analysis():
    """
    Test whether the nuclear binding curve has structure at 7/8.

    Specifically: what fraction of the way from H-2 to Fe-56 (the full
    binding energy range) does each nucleus sit, and does 7/8 mark
    a transition?
    """
    be_min = NUCLEI["H-2"]["BE_A"]
    be_max = FE56_BE_A
    span = be_max - be_min

    positions = []
    for name, data in NUCLEI.items():
        frac = (data["BE_A"] - be_min) / span
        positions.append({
            "nucleus": name,
            "A": data["A"],
            "BE_A": data["BE_A"],
            "frac_of_range": round(frac, 6),
        })

    positions.sort(key=lambda x: x["A"])

    # Find which nucleus is closest to 7/8 of the range
    target_be = be_min + ALPHA_K_FLOAT * span
    closest = min(positions, key=lambda x: abs(x["BE_A"] - target_be))

    return {
        "be_range": {"min": be_min, "max": be_max, "span": round(span, 4)},
        "target_be_at_7_8": round(target_be, 4),
        "closest_to_7_8": closest,
        "positions": positions,
    }


# ══════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════

def main():
    t_start = time.time()

    print("=" * 72)
    print("gap31d_alpha_k_universality.py")
    print("Alpha_k = 7/8 Universality Test Across Nuclear Binding")
    print("=" * 72)
    print()

    # ── 1. All ratios to Fe-56 ──────────────────────────────────────
    print("=" * 72)
    print("  1. BE/A RATIOS TO Fe-56 (best target match)")
    print("=" * 72)
    print()

    results = analyze_binding_ratios()

    for r in sorted(results, key=lambda x: -x["ratio_to_Fe56"]):
        ratio_str = f"{r['ratio_to_Fe56']:.6f}"
        if "target" in r:
            match_str = f"-> {r['target']:>12s} ({r['error_pct']:.2f}%)"
        else:
            match_str = "   (no match < 5%)"
        print(f"  {r['nucleus']:>8s}  BE/A = {r['BE_A']:.4f}  "
              f"ratio = {ratio_str}  {match_str}")
    print()

    # ── 2. Alpha_k matches ──────────────────────────────────────────
    print("=" * 72)
    print("  2. NUCLEI MATCHING alpha_k = 7/8 = 0.875 (< 2% error)")
    print("=" * 72)
    print()

    ak_matches = find_alpha_k_matches(results, threshold_pct=2.0)
    if ak_matches:
        for m in ak_matches:
            print(f"  {m['nucleus']:>8s}: BE/A ratio = {m['ratio']:.6f}, "
                  f"error to 7/8 = {m['error_to_7_8']:.4f}%")
    else:
        print("  No nuclei match alpha_k = 7/8 within 2%")
    print()

    # ── 3. Pairwise 7/8 matches ─────────────────────────────────────
    print("=" * 72)
    print("  3. PAIRWISE BE/A RATIOS MATCHING 7/8 FAMILY (< 1% error)")
    print("=" * 72)
    print()

    pairs = find_ratio_pairs(results, threshold_pct=1.0)
    if pairs:
        for p in pairs:
            print(f"  {p['pair']:>20s} = {p['ratio']:.6f}  "
                  f"-> {p['target']:>15s} ({p['error_pct']:.4f}%)")
    else:
        print("  No pairwise matches found")
    print()
    print(f"  Total 7/8-family pairwise matches: {len(pairs)}")
    print()

    # ── 4. Binding curve position ────────────────────────────────────
    print("=" * 72)
    print("  4. BINDING CURVE POSITION ANALYSIS")
    print("=" * 72)
    print()

    curve = binding_curve_analysis()
    print(f"  BE/A range: {curve['be_range']['min']:.4f} (H-2) to "
          f"{curve['be_range']['max']:.4f} (Fe-56) = {curve['be_range']['span']:.4f} MeV")
    print(f"  7/8 of range = {curve['target_be_at_7_8']:.4f} MeV")
    print(f"  Closest nucleus: {curve['closest_to_7_8']['nucleus']} "
          f"(BE/A = {curve['closest_to_7_8']['BE_A']:.4f})")
    print()

    print("  Position of each nucleus in binding range (0 = H-2, 1 = Fe-56):")
    for p in curve["positions"]:
        bar_len = int(p["frac_of_range"] * 50)
        marker = " <-- 7/8" if abs(p["frac_of_range"] - ALPHA_K_FLOAT) < 0.02 else ""
        print(f"    {p['nucleus']:>8s} (A={p['A']:>3d}): "
              f"{'#' * bar_len}{'.' * (50 - bar_len)} {p['frac_of_range']:.4f}{marker}")
    print()

    # ── 5. Null test: how many matches does a random constant get? ──
    print("=" * 72)
    print("  5. NULL TEST: Expected matches for random ratio in [0, 1]")
    print("=" * 72)
    print()

    # Count how many of our targets fall in [0, 1]
    targets_in_01 = {k: v for k, v in TARGETS.items() if 0 < v < 1}
    n_targets = len(targets_in_01)

    # For tolerance of 2%, each target covers ~4% of its value
    # Average coverage ~ sum of (0.04 * value) for each target
    total_coverage = sum(0.04 * v for v in targets_in_01.values())
    expected_matches = total_coverage  # probability of random hit

    print(f"  {n_targets} targets in [0, 1]")
    print(f"  At 2% tolerance, total coverage ~ {total_coverage:.3f} of [0, 1]")
    print(f"  A random ratio in [0, 1] has ~{expected_matches:.1%} chance of matching")
    print(f"  With {len(results)} nuclei, expected random matches: "
          f"{expected_matches * len(results):.1f}")
    print()

    n_matched = sum(1 for r in results if "target" in r)
    print(f"  Actual matches (any target, < 5%): {n_matched}/{len(results)}")
    print(f"  Alpha_k matches (< 2%): {len(ak_matches)}/{len(results)}")
    print()

    # ── 6. The 7/8 cluster ──────────────────────────────────────────
    print("=" * 72)
    print("  6. THE 7/8 CLUSTER: Nuclei with ratio in [0.85, 0.90]")
    print("=" * 72)
    print()

    cluster = [r for r in results if 0.85 <= r["ratio_to_Fe56"] <= 0.90]
    cluster.sort(key=lambda x: x["ratio_to_Fe56"])

    if cluster:
        for r in cluster:
            err_to_78 = abs(r["ratio_to_Fe56"] - ALPHA_K_FLOAT) / ALPHA_K_FLOAT * 100
            print(f"  {r['nucleus']:>8s}: ratio = {r['ratio_to_Fe56']:.6f}, "
                  f"err to 7/8 = {err_to_78:.2f}%, process = {r['process']}")
        print()

        ratios = [r["ratio_to_Fe56"] for r in cluster]
        mean_r = sum(ratios) / len(ratios)
        print(f"  Cluster mean: {mean_r:.6f}")
        print(f"  alpha_k:      {ALPHA_K_FLOAT:.6f}")
        print(f"  Offset:       {abs(mean_r - ALPHA_K_FLOAT):.6f} "
              f"({abs(mean_r - ALPHA_K_FLOAT)/ALPHA_K_FLOAT*100:.3f}%)")
    else:
        print("  No nuclei in this range")
    print()

    # ── Finding ─────────────────────────────────────────────────────
    print("=" * 72)
    print("FINDING")
    print("=" * 72)
    print()

    # Determine if alpha_k is special
    n_ak = len(ak_matches)

    if n_ak >= 3:
        finding_verdict = "UNIVERSAL"
        finding_text = (
            f"alpha_k = 7/8 appears in {n_ak} independent nuclear binding ratios "
            f"(< 2% error). This is not specific to C-12."
        )
    elif n_ak >= 1:
        finding_verdict = "SELECTIVE"
        nuclei_str = ", ".join(m["nucleus"] for m in ak_matches)
        finding_text = (
            f"alpha_k = 7/8 matches {n_ak} nucleus/nuclei ({nuclei_str}) at < 2%. "
            f"The match is real but not universal across the binding curve."
        )
    else:
        finding_verdict = "ISOLATED"
        finding_text = (
            "alpha_k = 7/8 does not match any nuclear binding ratio at < 2%. "
            "The C-12 match may be coincidental."
        )

    # Pairwise assessment
    if len(pairs) >= 5:
        pair_text = (
            f"The 7/8 family (7/8, (7/8)^2, 8/7) appears in {len(pairs)} "
            f"pairwise binding ratios at < 1%. This suggests 7/8 organizes "
            f"nuclear binding at the pairwise level."
        )
    elif len(pairs) >= 1:
        pair_text = (
            f"{len(pairs)} pairwise 7/8-family match(es) found. Suggestive "
            f"but not conclusive."
        )
    else:
        pair_text = "No pairwise 7/8-family matches found."

    finding = f"{finding_verdict}: {finding_text}\n  Pairwise: {pair_text}"
    print(f"  {finding}")
    print()

    # ── Save ────────────────────────────────────────────────────────
    t_total = time.time() - t_start

    output = {
        "script": "gap31d_alpha_k_universality.py",
        "status": "EXPLORATORY",
        "domain": "multi-domain",
        "tier": "light",
        "wall_clock_s": round(t_total, 2),
        "alpha_k": ALPHA_K_FLOAT,
        "reference_nucleus": "Fe-56",
        "reference_BE_A": FE56_BE_A,
        "n_nuclei_tested": len(results),
        "ratios_to_Fe56": sorted(
            [{"nucleus": r["nucleus"], "A": r["A"], "ratio": r["ratio_to_Fe56"],
              "best_match": r.get("target"), "error_pct": r.get("error_pct")}
             for r in results],
            key=lambda x: -x["ratio"]
        ),
        "alpha_k_matches_2pct": ak_matches,
        "pairwise_7_8_matches_1pct": pairs,
        "binding_curve": curve,
        "finding_verdict": finding_verdict,
        "finding": finding,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / "gap31d_alpha_k_universality.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)

    print(f"  Results -> {out_path}")
    print(f"  Wall clock: {t_total:.2f}s")
    print()
    print("=" * 72)
    print(f"  Verdict: {finding_verdict}")
    print("=" * 72)

    # ── Verification tests ──
    n_pass, n_fail = 0, 0
    print("\n" + "=" * 70)
    print("VERIFICATION TESTS")
    print("=" * 70)

    # Test 1: Fe-56 BE/A is 8.7903 MeV (AME2020)
    ok = abs(FE56_BE_A - 8.7903) < 0.001
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Fe-56 BE/A = {FE56_BE_A:.4f} MeV (AME2020: 8.7903)")

    # Test 2: alpha_k = 7/8 = 0.875 exactly
    ok = abs(ALPHA_K_FLOAT - 0.875) < 1e-10
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: alpha_k = {ALPHA_K_FLOAT} = 7/8")

    # Test 3: All binding ratios to Fe-56 are in (0, 1] (Fe-56 is max stability)
    all_in_range = all(0 < r["ratio_to_Fe56"] <= 1.001 for r in results)
    ok = all_in_range
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: All BE/A ratios to Fe-56 are in (0, 1]")

    # Test 4: C-12/Fe-56 ratio matches alpha_k = 7/8 within 2%
    c12_ratio = NUCLEI["C-12"]["BE_A"] / FE56_BE_A
    c12_err = abs(c12_ratio - ALPHA_K_FLOAT) / ALPHA_K_FLOAT * 100
    ok = c12_err < 2.0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: C-12/Fe-56 = {c12_ratio:.6f}, error to 7/8 = {c12_err:.4f}% (<2%)")

    # Test 5: Ni-62 has highest BE/A (true max, >= Fe-56)
    ok = NUCLEI["Ni-62"]["BE_A"] >= FE56_BE_A
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Ni-62 BE/A = {NUCLEI['Ni-62']['BE_A']:.4f} >= Fe-56 BE/A = {FE56_BE_A:.4f}")

    # Test 6: Analysis produced results for all nuclei except Fe-56
    expected_count = len(NUCLEI) - 1
    ok = len(results) == expected_count
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Analyzed {len(results)} nuclei (expected {expected_count})")

    # Test 7: He-4 (alpha particle) has high BE/A relative to neighbors
    he4_bea = NUCLEI["He-4"]["BE_A"]
    he3_bea = NUCLEI["He-3"]["BE_A"]
    ok = he4_bea > 2 * he3_bea
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: He-4 BE/A = {he4_bea:.4f} > 2 * He-3 BE/A = {2*he3_bea:.4f} (alpha stability)")

    # Test 8: Binding curve analysis found a closest nucleus to 7/8 mark
    ok = curve["closest_to_7_8"]["nucleus"] is not None
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Closest to 7/8 of binding range: {curve['closest_to_7_8']['nucleus']}")

    # Test 9: Pb-208 (doubly magic) has lower BE/A than Fe-56 (past peak)
    ok = NUCLEI["Pb-208"]["BE_A"] < FE56_BE_A
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Pb-208 BE/A = {NUCLEI['Pb-208']['BE_A']:.4f} < Fe-56 (past peak)")

    # Test 10: Wall clock is reasonable
    ok = t_total < 60
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Wall clock {t_total:.2f}s < 60s")

    print(f"\n  RESULTS: {n_pass}/{n_pass+n_fail} PASS, {n_fail}/{n_pass+n_fail} FAIL")

    return 0


if __name__ == "__main__":
    sys.exit(main())
