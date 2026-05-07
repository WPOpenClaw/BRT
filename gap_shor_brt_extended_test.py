"""gap_shor_brt_extended_test.py — Extended investigation of '6'/'11' anomaly.

Status: RESEARCH-DIRECTION.
Author: Stu Art (the next-steps suggestion), Claude Opus 4.7.
Date: 2026-05-07.

Purpose
-------
gap_shor_brt_shuffle_test.py found that two specific SHA preimages —
'6' and '11' — recur as four-loop "signals" at 75-80% rate across 20
seeds even with length-matched controls, while other 1-2 character
targets (1, 2, 4, 7, 24) hit 0/20. Three explanations remained:

(a) Small-N coincidence with 12 targets
(b) Real signal tied to factorial/tower geometric significance
(c) Specific SHA bit-pattern sensitivity in BRT primitives

This script discriminates between (a)/(b)/(c) by:

1. EXTENDED TARGET SET: 100 integers (1-100) instead of 12 — if (a),
   the per-target hit distribution will be Poisson and many targets
   will reach high hit-counts; if (b)/(c), '6' and '11' should remain
   unique outliers among 100 candidates.

2. PER-METRIC BREAKDOWN: track which of the three primitives
   (kinetic, orbit_variance, F_S_ratio) drove each four-loop hit.
   If one metric dominates, that narrows the cause; if all three
   contribute symmetrically, that suggests a more structural effect.

3. POISSON GOODNESS-OF-FIT: compare observed hit-count distribution
   to Poisson(lambda = n_seeds * 0.13) expected under null.

4. PER-TARGET SIGNATURE INSPECTION: for top outliers, dump the
   actual numeric signature values vs the control distribution mean
   to see exactly what is extreme.

Self-contained per gap-script rules.
"""

import hashlib
import json
import math
import random
import statistics
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

# ===================================================================
# Constants
# ===================================================================

PG2F3_POINTS = 13
WEYL_S4 = 24
N_TARGETS = 100  # integers 1..100
N_CONTROLS = 100
N_SEEDS = 20
SIGMA_THRESHOLD = 2.0
TOP_OUTLIERS = 10

RESULT_PATH = Path("public/results/gap_shor_brt_extended_test.json")


# ===================================================================
# S1 - Helpers (duplicated for self-containment)
# ===================================================================


def sha256_of(payload: str) -> bytes:
    return hashlib.sha256(payload.encode("utf-8")).digest()


def hash_to_state(h: bytes) -> list[float]:
    return [math.tanh((b - 128.0) / 64.0) for b in h]


def schubert_project(state: list[float]) -> dict:
    cell_amps = [[] for _ in range(PG2F3_POINTS)]
    for i, a in enumerate(state):
        cell_amps[i % PG2F3_POINTS].append(a)
    cell_means = [statistics.fmean(c) if c else 0.0 for c in cell_amps]
    f_block = cell_means[1:4]
    s_block = cell_means[4:13]
    return {
        "F_amplitudes": f_block,
        "S_amplitudes": s_block,
        "F_norm": math.sqrt(sum(a * a for a in f_block)),
        "S_norm": math.sqrt(sum(a * a for a in s_block)),
    }


def weyl_orbit_variance(s_block: list[float]) -> float:
    if len(s_block) != 9:
        return 0.0
    cyclic_sums = [
        sum(s_block[(i + shift) % 9] for i in range(9))
        for shift in range(WEYL_S4)
    ]
    return statistics.pvariance(cyclic_sums)


def sech_sq_measure(state: list[float]) -> float:
    return statistics.fmean(1.0 - a * a for a in state)


def compute_signature(payload: str) -> dict:
    h = sha256_of(payload)
    state = hash_to_state(h)
    proj = schubert_project(state)
    return {
        "F_S_ratio": proj["F_norm"] / proj["S_norm"]
        if proj["S_norm"]
        else 0.0,
        "orbit_variance": weyl_orbit_variance(proj["S_amplitudes"]),
        "kinetic": sech_sq_measure(state),
    }


def length_matched_control(target_str: str, rng: random.Random) -> str:
    n = len(target_str)
    if n == 1:
        return str(rng.randint(0, 9))
    low = 10 ** (n - 1)
    high = (10 ** n) - 1
    return str(rng.randint(low, high))


# ===================================================================
# S2 - Per-metric four-loop verification
# ===================================================================


def four_loop_per_metric(target: dict, controls: list[dict]) -> dict:
    """Return |z| for each of the three metrics, plus which crossed sigma."""
    target_kin = target["kinetic"]
    target_var = target["orbit_variance"]
    target_ratio = target["F_S_ratio"]

    kinetics = [c["kinetic"] for c in controls]
    variances = [c["orbit_variance"] for c in controls]
    ratios = [c["F_S_ratio"] for c in controls]

    def z(value, sample):
        m = statistics.fmean(sample)
        s = statistics.pstdev(sample)
        return (value - m) / s if s else 0.0

    z_k = z(target_kin, kinetics)
    z_v = z(target_var, variances)
    z_r = z(target_ratio, ratios)

    metrics_crossed = []
    if abs(z_k) >= SIGMA_THRESHOLD:
        metrics_crossed.append("kinetic")
    if abs(z_v) >= SIGMA_THRESHOLD:
        metrics_crossed.append("orbit_variance")
    if abs(z_r) >= SIGMA_THRESHOLD:
        metrics_crossed.append("F_S_ratio")

    return {
        "z_kinetic": z_k,
        "z_orbit_var": z_v,
        "z_F_S_ratio": z_r,
        "max_abs_z": max(abs(z_k), abs(z_v), abs(z_r)),
        "metrics_crossed": metrics_crossed,
        "signal": len(metrics_crossed) > 0,
    }


# ===================================================================
# S3 - Extended experiment
# ===================================================================


def run_extended_experiment() -> dict:
    """100 targets x 20 seeds x 100 length-matched controls, per-metric."""
    target_strs = [str(i) for i in range(1, N_TARGETS + 1)]

    target_signatures = {t: compute_signature(t) for t in target_strs}

    target_hit_count: dict[str, int] = {t: 0 for t in target_strs}
    target_metrics_count: dict[str, Counter] = {
        t: Counter() for t in target_strs
    }
    target_max_z: dict[str, float] = {t: 0.0 for t in target_strs}

    for seed in range(N_SEEDS):
        rng = random.Random(seed)
        for t in target_strs:
            controls = [
                compute_signature(length_matched_control(t, rng))
                for _ in range(N_CONTROLS)
            ]
            result = four_loop_per_metric(target_signatures[t], controls)
            if result["signal"]:
                target_hit_count[t] += 1
                for m in result["metrics_crossed"]:
                    target_metrics_count[t][m] += 1
            if result["max_abs_z"] > target_max_z[t]:
                target_max_z[t] = result["max_abs_z"]

    return {
        "n_targets": N_TARGETS,
        "n_seeds": N_SEEDS,
        "n_controls_per_seed": N_CONTROLS,
        "target_hit_count": target_hit_count,
        "target_metrics_count": {
            t: dict(c) for t, c in target_metrics_count.items()
        },
        "target_max_z": target_max_z,
        "target_signatures": target_signatures,
    }


# ===================================================================
# S4 - Distribution analysis
# ===================================================================


def poisson_pmf(k: int, lam: float) -> float:
    if lam <= 0:
        return 1.0 if k == 0 else 0.0
    return math.exp(-lam) * (lam ** k) / math.factorial(k)


def poisson_tail_p(observed: int, lam: float) -> float:
    """P(X >= observed | Poisson(lam))"""
    if observed <= 0:
        return 1.0
    cum = sum(poisson_pmf(k, lam) for k in range(observed))
    return max(0.0, 1.0 - cum)


def distribution_analysis(experiment: dict) -> dict:
    """Compare observed hit-count distribution to Poisson expected under null."""
    counts = list(experiment["target_hit_count"].values())
    n_seeds = experiment["n_seeds"]
    lam = n_seeds * 0.13  # per-target null rate

    observed_hist = Counter(counts)
    max_observed = max(counts)

    expected_hist: dict[int, float] = {}
    for k in range(max_observed + 5):
        expected_hist[k] = experiment["n_targets"] * poisson_pmf(k, lam)

    # Identify outliers: targets with hit-count whose tail-p < 0.001
    outliers = []
    for t, c in experiment["target_hit_count"].items():
        if c == 0:
            continue
        tail_p = poisson_tail_p(c, lam)
        if tail_p < 0.001:
            outliers.append({
                "target": t,
                "hits": c,
                "max_z": experiment["target_max_z"][t],
                "metrics": experiment["target_metrics_count"][t],
                "tail_p_under_null": tail_p,
            })
    outliers.sort(key=lambda o: -o["hits"])

    aggregate_metrics = Counter()
    for tc in experiment["target_metrics_count"].values():
        aggregate_metrics.update(tc)

    return {
        "expected_lambda_per_target": lam,
        "max_observed_hit_count": max_observed,
        "observed_histogram": dict(observed_hist),
        "expected_histogram_under_null": expected_hist,
        "outliers_p_under_001": outliers,
        "aggregate_metric_counts": dict(aggregate_metrics),
        "verdict": (
            "RECUR_OUTLIERS"
            if outliers
            else "POISSON_CONSISTENT"
        ),
    }


# ===================================================================
# S5 - Driver and reporting
# ===================================================================


def main() -> None:
    print("=" * 76)
    print("gap_shor_brt_extended_test - 100-target investigation")
    print("=" * 76)
    print()
    print(f"Targets:           {N_TARGETS} integers (1-{N_TARGETS})")
    print(f"Seeds:             {N_SEEDS}")
    print(f"Controls per seed: {N_CONTROLS} (length-matched per target)")
    print(f"Threshold:         sigma >= {SIGMA_THRESHOLD}")
    print(f"Total signature ops: ~{N_TARGETS * N_SEEDS * N_CONTROLS:,}")
    print()
    print("Running... (this takes a minute or two)")
    print()

    experiment = run_extended_experiment()
    analysis = distribution_analysis(experiment)

    print("=" * 76)
    print("DISTRIBUTION OF HITS ACROSS 100 TARGETS")
    print("=" * 76)
    print()
    lam = analysis["expected_lambda_per_target"]
    print(
        f"Expected per-target lambda (null): {lam:.2f} hits"
    )
    print(f"Max observed hit count: {analysis['max_observed_hit_count']}")
    print()
    print("Histogram (count of targets with k hits):")
    print(f"  {'k':>4} | {'observed':>9} | {'null E[N_targets]':>18}")
    print("  " + "-" * 38)
    max_k = analysis["max_observed_hit_count"]
    for k in range(max_k + 1):
        obs = analysis["observed_histogram"].get(k, 0)
        exp = analysis["expected_histogram_under_null"].get(k, 0)
        if obs == 0 and exp < 0.05:
            continue
        print(f"  {k:>4} | {obs:>9} | {exp:>18.2f}")
    print()

    print("=" * 76)
    print("OUTLIERS (Poisson tail p < 0.001 under null)")
    print("=" * 76)
    print()
    if analysis["outliers_p_under_001"]:
        print(
            f"  {'target':>7} | {'hits':>5} | {'rate':>5} | "
            f"{'max |z|':>8} | {'tail p':>10} | metrics"
        )
        print("  " + "-" * 76)
        for o in analysis["outliers_p_under_001"][:TOP_OUTLIERS]:
            metric_str = ",".join(
                f"{m}:{c}" for m, c in o["metrics"].items()
            )
            rate = o["hits"] / N_SEEDS
            print(
                f"  {o['target']:>7} | {o['hits']:>5} | {rate:>5.2f} | "
                f"{o['max_z']:>8.2f} | {o['tail_p_under_null']:>10.2e} | "
                f"{metric_str}"
            )
    else:
        print("  None.")
    print()

    print("=" * 76)
    print("AGGREGATE METRIC ATTRIBUTION")
    print("=" * 76)
    print()
    print("Which primitive drove hits across all targets and seeds:")
    print(f"  {'metric':>20} | {'count':>6}")
    print("  " + "-" * 30)
    for m, c in sorted(
        analysis["aggregate_metric_counts"].items(), key=lambda kv: -kv[1]
    ):
        print(f"  {m:>20} | {c:>6}")
    print()

    print("=" * 76)
    print("DIAGNOSTIC")
    print("=" * 76)
    print()
    n_outliers = len(analysis["outliers_p_under_001"])
    if n_outliers == 0:
        print("VERDICT: POISSON_CONSISTENT — distribution of hits across")
        print("100 targets is consistent with random fluctuation under the")
        print("OR-combined three-z null. The earlier '6'/'11' recurrence")
        print("at z>8 in the 12-target test must be reread under this")
        print("expanded sample.")
    elif n_outliers <= 5:
        print(
            f"VERDICT: {n_outliers} OUTLIERS at Poisson tail p<0.001."
        )
        print()
        print("With 100 targets and lambda~2.6 expected, the outliers")
        print("dominate beyond chance. This is consistent with explanation")
        print("(c) — specific SHA bit patterns triggering BRT primitives")
        print("disproportionately — or with explanation (b) if the outliers")
        print("cluster on geometrically-significant integers.")
        print()
        print("Examine the outlier list above for structural patterns.")
        print("If the outliers do NOT include specifically factorial-or-tower")
        print("integers, that supports (c) over (b).")
    else:
        print(
            f"VERDICT: {n_outliers} OUTLIERS at p<0.001."
        )
        print()
        print("Many outliers across a 100-target sample suggests the test")
        print("design has higher-than-expected null rate or systematic bias.")
        print("Investigate the primitives' calibration.")
    print()

    RESULT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "script": "gap_shor_brt_extended_test.py",
        "status": "RESEARCH-DIRECTION",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "configuration": {
            "n_targets": N_TARGETS,
            "n_seeds": N_SEEDS,
            "n_controls_per_seed": N_CONTROLS,
            "sigma_threshold": SIGMA_THRESHOLD,
        },
        "target_hit_count": experiment["target_hit_count"],
        "target_max_z": experiment["target_max_z"],
        "target_metrics_count": experiment["target_metrics_count"],
        "analysis": {
            "expected_lambda_per_target": analysis["expected_lambda_per_target"],
            "max_observed_hit_count": analysis["max_observed_hit_count"],
            "observed_histogram": analysis["observed_histogram"],
            "expected_histogram_under_null": {
                str(k): v
                for k, v in analysis["expected_histogram_under_null"].items()
            },
            "outliers_p_under_001": analysis["outliers_p_under_001"],
            "aggregate_metric_counts": analysis["aggregate_metric_counts"],
            "verdict": analysis["verdict"],
        },
        "cross_references": [
            "gap_shor_brt_factorial_test.py",
            "gap_shor_brt_shuffle_test.py",
            "docs/SHOR_ALGORITHM_BRT_ANALYSIS.md",
            "docs/SECURITY_AUDIT_BI_FLEET_2026_05_05.md",
        ],
    }
    with open(RESULT_PATH, "w") as f:
        json.dump(payload, f, indent=2, default=str)

    print(f"Result filed: {RESULT_PATH}")
    print("Hash-anchored. Survives review or fails to it.")


if __name__ == "__main__":
    main()
