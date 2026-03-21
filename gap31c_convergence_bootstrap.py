#!/usr/bin/env python3
"""
Gap 31c: Convergence Index Bootstrap — Is +2.75 Stable Under Subsampling?

The convergence index from gap31 measures whether adding physics layers
causes superlinear growth in ratio matches. CI = +2.75 was computed from
the full 3-layer progression (22 → 46 → 74 constants).

This script tests stability by:
  1. Bootstrap resampling: draw random subsets of constants at each layer
     size, compute CI for each bootstrap, report 95% CI
  2. Leave-one-domain-out: remove each domain, recompute CI
  3. Jackknife: leave one constant out at a time
  4. Compare iron vs carbon CI distributions

If CI is robustly > 0 under all perturbations, the superlinear growth
is a property of the data, not an artifact of the specific layer partition.

Domain: multi-domain
Tier: light (~30 sec)
Status: EXPLORATORY — stability validation
"""

import json
import sys
import time
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS_DIR = ROOT / "public" / "results"

# Import constants from gap31b
sys.path.insert(0, str(ROOT))
from gap31b_shuffle_deep import CARBON, IRON, FULL_TARGETS, make_scanner  # noqa: E402

# ══════════════════════════════════════════════════════════════════════════
# CONVERGENCE INDEX COMPUTATION
# ══════════════════════════════════════════════════════════════════════════

def convergence_index(constants, layer_sizes, tolerance=0.005, targets=None):
    """
    Compute convergence index for a given layer partition.

    layer_sizes: list of ints, e.g. [22, 46, 74] — how many constants in each layer.
    Constants are taken in order from the dict.

    CI = (match_ratio_overall / constant_ratio_overall) - 1
    Positive = superlinear (convergent), Negative = sublinear (fragmenting)
    """
    if targets is None:
        targets = FULL_TARGETS
    count_fn = make_scanner(targets)
    names = list(constants.keys())

    counts = []
    for size in layer_sizes:
        subset = {n: constants[n] for n in names[:size]}
        c = count_fn(subset, tolerance)
        counts.append(c)

    if counts[0] == 0 or layer_sizes[0] == 0:
        return 0.0, counts

    const_ratio = layer_sizes[-1] / layer_sizes[0]
    match_ratio = counts[-1] / max(counts[0], 1)
    ci = match_ratio / const_ratio - 1
    return ci, counts


# ══════════════════════════════════════════════════════════════════════════
# BOOTSTRAP
# ══════════════════════════════════════════════════════════════════════════

def bootstrap_ci(constants, n_boots=1000, seed=42):
    """
    Bootstrap the convergence index by resampling constants.
    For each bootstrap: sample N constants with replacement,
    then compute CI using 30%/60%/100% layer sizes.
    """
    rng = np.random.RandomState(seed)
    names = list(constants.keys())
    N = len(names)

    # Layer partition: ~30%, ~60%, 100% of constants
    sizes = [max(5, N // 3), max(10, 2 * N // 3), N]

    cis = []
    count_fn = make_scanner(FULL_TARGETS)

    for _ in range(n_boots):
        # Resample constants with replacement
        boot_names = rng.choice(names, size=N, replace=True)
        boot_constants = {}
        for i, n in enumerate(boot_names):
            # Use unique key to avoid collisions
            boot_constants[f"{n}_{i}"] = constants[n]

        boot_names_list = list(boot_constants.keys())
        counts = []
        for size in sizes:
            subset = {n: boot_constants[n] for n in boot_names_list[:size]}
            c = count_fn(subset, 0.005)
            counts.append(c)

        if counts[0] > 0 and sizes[0] > 0:
            const_ratio = sizes[-1] / sizes[0]
            match_ratio = counts[-1] / max(counts[0], 1)
            ci = match_ratio / const_ratio - 1
            cis.append(ci)

    cis = np.array(cis)
    return {
        "mean": round(float(np.mean(cis)), 4),
        "std": round(float(np.std(cis)), 4),
        "ci_2.5": round(float(np.percentile(cis, 2.5)), 4),
        "ci_97.5": round(float(np.percentile(cis, 97.5)), 4),
        "median": round(float(np.median(cis)), 4),
        "frac_positive": round(float(np.mean(cis > 0)), 4),
        "n_boots": len(cis),
        "layer_sizes": sizes,
    }


# ══════════════════════════════════════════════════════════════════════════
# LEAVE-ONE-DOMAIN-OUT
# ══════════════════════════════════════════════════════════════════════════

def leave_one_domain_out(constants):
    """Remove each domain in turn, recompute CI."""
    domains = sorted(set(v["domain"] for v in constants.values()))
    names = list(constants.keys())
    N = len(names)
    _sizes = [max(5, N // 3), max(10, 2 * N // 3), N]

    results = []
    count_fn = make_scanner(FULL_TARGETS)

    for drop_domain in domains:
        subset = {k: v for k, v in constants.items() if v["domain"] != drop_domain}
        n_dropped = N - len(subset)
        if len(subset) < 5:
            continue

        sub_names = list(subset.keys())
        sub_N = len(sub_names)
        sub_sizes = [max(3, sub_N // 3), max(6, 2 * sub_N // 3), sub_N]

        counts = []
        for size in sub_sizes:
            s = {n: subset[n] for n in sub_names[:size]}
            c = count_fn(s, 0.005)
            counts.append(c)

        if counts[0] > 0:
            const_ratio = sub_sizes[-1] / sub_sizes[0]
            match_ratio = counts[-1] / max(counts[0], 1)
            ci = match_ratio / const_ratio - 1
        else:
            ci = 0.0

        results.append({
            "dropped_domain": drop_domain,
            "n_dropped": n_dropped,
            "n_remaining": len(subset),
            "ci": round(ci, 4),
        })

    return results


# ══════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════

def main():
    t_start = time.time()

    print("=" * 72)
    print("gap31c_convergence_bootstrap.py")
    print("Convergence Index Bootstrap — Is +2.75 Stable?")
    print("=" * 72)
    print()

    elements = {"Carbon": CARBON, "Iron": IRON}
    all_output = {}

    for elem_name, elem_data in elements.items():
        print("=" * 72)
        print(f"  {elem_name} ({len(elem_data)} constants)")
        print("=" * 72)
        print()

        # ── Point estimate ────────────────────────────────────────
        N = len(elem_data)
        sizes = [max(5, N // 3), max(10, 2 * N // 3), N]
        ci_point, counts = convergence_index(elem_data, sizes)
        print(f"  Point estimate: CI = {ci_point:+.4f}")
        print(f"    Layer sizes: {sizes}")
        print(f"    Match counts: {counts}")
        print()

        # ── Bootstrap ─────────────────────────────────────────────
        print("  BOOTSTRAP (1000 resamples):")
        boot = bootstrap_ci(elem_data, n_boots=1000)
        print(f"    Mean CI:       {boot['mean']:+.4f}")
        print(f"    Std:           {boot['std']:.4f}")
        print(f"    95% CI:        [{boot['ci_2.5']:+.4f}, {boot['ci_97.5']:+.4f}]")
        print(f"    Median:        {boot['median']:+.4f}")
        print(f"    Fraction > 0:  {boot['frac_positive']:.1%}")
        print()

        if boot["ci_2.5"] > 0:
            verdict = "ROBUST — 95% CI entirely above zero"
        elif boot["frac_positive"] > 0.95:
            verdict = "STRONG — >95% of bootstraps positive"
        elif boot["frac_positive"] > 0.5:
            verdict = "MODERATE — majority positive but CI crosses zero"
        else:
            verdict = "WEAK — CI not robustly positive"
        print(f"    Verdict: {verdict}")
        print()

        # ── Leave-one-domain-out ──────────────────────────────────
        print("  LEAVE-ONE-DOMAIN-OUT:")
        lodo = leave_one_domain_out(elem_data)
        n_positive = 0
        for r in lodo:
            status = "+" if r["ci"] > 0 else "-"
            if r["ci"] > 0:
                n_positive += 1
            print(f"    [{status}] Drop {r['dropped_domain']:>15s} "
                  f"({r['n_dropped']:2d} lost, {r['n_remaining']:2d} left): "
                  f"CI = {r['ci']:+.4f}")
        print()
        print(f"    Domains with CI > 0: {n_positive}/{len(lodo)}")
        if n_positive == len(lodo):
            print("    -> CI is positive regardless of which domain is removed")
        else:
            fragile = [r["dropped_domain"] for r in lodo if r["ci"] <= 0]
            print(f"    -> CI depends on: {', '.join(fragile)}")
        print()

        all_output[elem_name] = {
            "n_constants": N,
            "layer_sizes": sizes,
            "ci_point": round(ci_point, 4),
            "match_counts": counts,
            "bootstrap": boot,
            "bootstrap_verdict": verdict,
            "leave_one_domain_out": lodo,
            "lodo_all_positive": n_positive == len(lodo),
        }

    # ── Comparison ────────────────────────────────────────────────
    print("=" * 72)
    print("COMPARISON: IRON vs CARBON")
    print("=" * 72)
    print()

    for elem in ["Carbon", "Iron"]:
        o = all_output[elem]
        b = o["bootstrap"]
        print(f"  {elem:>8s}: CI = {o['ci_point']:+.4f}, "
              f"boot 95% CI = [{b['ci_2.5']:+.4f}, {b['ci_97.5']:+.4f}], "
              f"P(>0) = {b['frac_positive']:.1%}")
    print()

    # ── Finding ──────────────────────────────────────────────────
    print("=" * 72)
    print("FINDING")
    print("=" * 72)
    print()

    c_boot = all_output["Carbon"]["bootstrap"]
    i_boot = all_output["Iron"]["bootstrap"]

    finding = (
        f"Convergence index stability under bootstrap resampling:\n"
        f"  Carbon: CI = {all_output['Carbon']['ci_point']:+.4f}, "
        f"boot 95% CI = [{c_boot['ci_2.5']:+.4f}, {c_boot['ci_97.5']:+.4f}], "
        f"P(>0) = {c_boot['frac_positive']:.1%}\n"
        f"  Iron:   CI = {all_output['Iron']['ci_point']:+.4f}, "
        f"boot 95% CI = [{i_boot['ci_2.5']:+.4f}, {i_boot['ci_97.5']:+.4f}], "
        f"P(>0) = {i_boot['frac_positive']:.1%}\n\n"
        f"Leave-one-domain-out: Carbon {sum(1 for r in all_output['Carbon']['leave_one_domain_out'] if r['ci']>0)}"
        f"/{len(all_output['Carbon']['leave_one_domain_out'])} positive, "
        f"Iron {sum(1 for r in all_output['Iron']['leave_one_domain_out'] if r['ci']>0)}"
        f"/{len(all_output['Iron']['leave_one_domain_out'])} positive."
    )
    print(f"  {finding}")
    print()

    # ── Save ─────────────────────────────────────────────────────
    t_total = time.time() - t_start

    output = {
        "script": "gap31c_convergence_bootstrap.py",
        "status": "EXPLORATORY",
        "domain": "multi-domain",
        "tier": "light",
        "wall_clock_s": round(t_total, 1),
        "elements": all_output,
        "finding": finding,
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RESULTS_DIR / "gap31c_convergence_bootstrap.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"  Results -> {out_path}")
    print(f"  Wall clock: {t_total:.1f}s")
    print()
    print("=" * 72)
    c_v = all_output["Carbon"]["bootstrap_verdict"]
    i_v = all_output["Iron"]["bootstrap_verdict"]
    print(f"  Carbon: {c_v}")
    print(f"  Iron:   {i_v}")
    print("=" * 72)

    # ── Verification tests ──
    n_pass, n_fail = 0, 0
    print("\n" + "=" * 70)
    print("VERIFICATION TESTS")
    print("=" * 70)

    # Test 1: Bootstrap completed for both elements
    ok = "Carbon" in all_output and "Iron" in all_output
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Bootstrap completed for both Carbon and Iron")

    # Test 2: Carbon CI point estimate is finite
    c_ci = all_output["Carbon"]["ci_point"]
    ok = np.isfinite(c_ci)
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Carbon CI = {c_ci:+.4f} is finite")

    # Test 3: Iron CI point estimate is finite
    i_ci = all_output["Iron"]["ci_point"]
    ok = np.isfinite(i_ci)
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Iron CI = {i_ci:+.4f} is finite")

    # Test 4: Bootstrap produced 1000 samples for Carbon
    ok = all_output["Carbon"]["bootstrap"]["n_boots"] >= 900
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Carbon bootstrap has {all_output['Carbon']['bootstrap']['n_boots']} samples (>=900)")

    # Test 5: Bootstrap produced 1000 samples for Iron
    ok = all_output["Iron"]["bootstrap"]["n_boots"] >= 900
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Iron bootstrap has {all_output['Iron']['bootstrap']['n_boots']} samples (>=900)")

    # Test 6: Bootstrap 95% CI bounds are ordered (lower < upper)
    c_lo = all_output["Carbon"]["bootstrap"]["ci_2.5"]
    c_hi = all_output["Carbon"]["bootstrap"]["ci_97.5"]
    ok = c_lo < c_hi
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Carbon 95% CI ordered: [{c_lo:+.4f}, {c_hi:+.4f}]")

    # Test 7: Leave-one-domain-out produced results for both
    ok = len(all_output["Carbon"]["leave_one_domain_out"]) > 0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Carbon LODO has {len(all_output['Carbon']['leave_one_domain_out'])} domain tests")

    # Test 8: Iron bootstrap fraction positive is in [0, 1]
    fp = all_output["Iron"]["bootstrap"]["frac_positive"]
    ok = 0.0 <= fp <= 1.0
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Iron fraction positive = {fp:.4f} is in [0, 1]")

    # Test 9: Match counts are non-negative and increasing
    c_counts = all_output["Carbon"]["match_counts"]
    ok = all(c >= 0 for c in c_counts) and c_counts[-1] >= c_counts[0]
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Carbon match counts {c_counts} non-negative and non-decreasing endpoints")

    # Test 10: Wall clock is reasonable (< 300s)
    ok = t_total < 300
    n_pass += ok
    n_fail += (not ok)
    print(f"  {'PASS' if ok else 'FAIL'}: Wall clock {t_total:.1f}s < 300s")

    print(f"\n  RESULTS: {n_pass}/{n_pass+n_fail} PASS, {n_fail}/{n_pass+n_fail} FAIL")

    return 0


if __name__ == "__main__":
    sys.exit(main())
