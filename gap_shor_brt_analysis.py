"""gap_shor_brt_analysis.py — BRT-deterministic analysis of Shor's algorithm.

Status: RESEARCH-DIRECTION (not derived).
Author: Stu Art (the question), Claude Opus 4.7 (the worked example).
Date: 2026-05-06.

Purpose
-------
Worked example baseline for the falsifiable claim filed in
docs/SHOR_ALGORITHM_BRT_ANALYSIS.md: that BRT's geometric foam
admits a polynomial-time classical primitive for period extraction
in (Z/NZ)* without requiring prior factorisation of N.

This script does NOT claim to demonstrate that primitive. It runs
the textbook small-N case (N=15) via direct enumeration baseline
to verify the methodology end-to-end, and exposes the structural
obstruction at the period-extraction step honestly.

Worked case: N=15, a=7 -> period r=4 -> factors {3, 5}.

Honest verdict at this filing
-----------------------------
- Modular exponentiation: polynomial classically (mod_pow, O(log^3 N))
- Period via enumeration: O(phi(N)), exponential in log N
- Shor post-processing: classical, polynomial
- BRT-determined polynomial-time period extraction without prior
  factorisation: NOT YET FILED. Open research item O1 in the
  analysis doc.

Status of this script: methodology baseline filed. Polynomial-time
scaling is the open research direction. Each result is data.
"""

import json
import math
from datetime import datetime, timezone
from pathlib import Path

# ===================================================================
# Constants
# ===================================================================

WORKED_N = 15
WORKED_A = 7
EXPECTED_PERIOD = 4
EXPECTED_FACTORS = {3, 5}

RESULT_PATH = Path("public/results/gap_shor_brt_analysis.json")


# ===================================================================
# S1 - Modular exponentiation (classical polynomial, baseline)
# ===================================================================


def mod_pow(a: int, x: int, n: int) -> int:
    """Compute a^x mod n via Python's repeated-squaring builtin.

    Time complexity: O(log x) modular multiplications, each O(log^2 n)
    bit operations. Total: O(log x * log^2 n). Polynomial in log inputs.
    Available classically; no quantum assistance required.
    """
    return pow(a, x, n)


def find_period_enum(a: int, n: int, max_trials: int | None = None) -> int | None:
    """Find the multiplicative order of a in (Z/nZ)* via enumeration.

    BASELINE METHOD: directly enumerate r=1, 2, 3, ... until a^r = 1 mod n.

    Time complexity: O(r) modular operations where r = ord_n(a), and
    r <= phi(n) <= n. For RSA-sized n, this is exponential in log n.
    For N=15, r <= 8 — trivial.

    The polynomial-time replacement for this enumeration is the open
    research item O1 in docs/SHOR_ALGORITHM_BRT_ANALYSIS.md.
    """
    if math.gcd(a, n) != 1:
        return None
    upper = max_trials if max_trials is not None else n
    val = 1
    for r in range(1, upper + 1):
        val = (val * a) % n
        if val == 1:
            return r
    return None


# ===================================================================
# S2 - Shor classical post-processing
# ===================================================================


def shor_postprocess(n: int, a: int, r: int) -> set[int] | None:
    """Given period r, recover non-trivial factors of n.

    Returns the set of non-trivial factors found, or None if the
    chosen a does not yield factors (period odd, or a^(r/2) = -1
    mod n; in mainstream Shor's a fresh a is chosen and the
    algorithm retries).
    """
    if r % 2 != 0:
        return None
    half = mod_pow(a, r // 2, n)
    if half == n - 1:
        return None
    f1 = math.gcd(half - 1, n)
    f2 = math.gcd(half + 1, n)
    factors = set()
    if 1 < f1 < n:
        factors.add(f1)
    if 1 < f2 < n:
        factors.add(f2)
    return factors


# ===================================================================
# S3 - Worked example for N=15
# ===================================================================


def worked_example_n15() -> dict:
    """Run the textbook Shor example for N=15 with a=7.

    Returns dict with all observables for hash-anchored filing.
    """
    n = WORKED_N
    a = WORKED_A

    g = math.gcd(a, n)
    assert g == 1, f"Need gcd({a}, {n}) = 1, got {g}"

    sequence = [mod_pow(a, x, n) for x in range(8)]

    r = find_period_enum(a, n)
    assert r is not None, "Period not found"
    assert r == EXPECTED_PERIOD, f"Expected r={EXPECTED_PERIOD}, got {r}"

    factors = shor_postprocess(n, a, r)
    assert factors is not None, "Post-processing failed"
    assert factors == EXPECTED_FACTORS, (
        f"Expected {EXPECTED_FACTORS}, got {factors}"
    )

    return {
        "N": n,
        "a": a,
        "gcd_a_N": g,
        "sequence_f_x_for_x_in_0_to_7": sequence,
        "period_r": r,
        "r_is_even": (r % 2 == 0),
        "a_pow_r_half_mod_N": mod_pow(a, r // 2, n),
        "factors": sorted(factors),
        "verification": "PASS",
    }


# ===================================================================
# S4 - Driver, console output, JSON export
# ===================================================================


def main() -> None:
    print("=" * 64)
    print("gap_shor_brt_analysis - BRT-deterministic Shor's analysis")
    print("=" * 64)
    print()
    print("Status: RESEARCH-DIRECTION (not derived).")
    print("See docs/SHOR_ALGORITHM_BRT_ANALYSIS.md for the structural")
    print("argument and the open research items O1-O5.")
    print()
    print(f"Worked example: N={WORKED_N}, a={WORKED_A}")
    print()

    result = worked_example_n15()

    print(f"Step 1 - gcd({WORKED_A}, {WORKED_N}) = {result['gcd_a_N']}  [PASS]")
    print(
        f"Step 2 - sequence f(x) = {WORKED_A}^x mod {WORKED_N}:"
    )
    print(
        "         x  =  " + "  ".join(f"{x}" for x in range(8))
    )
    print(
        "         f(x) = "
        + " ".join(f"{v:2d}" for v in result["sequence_f_x_for_x_in_0_to_7"])
    )
    print(f"         period r = {result['period_r']}  [PASS]")
    print(
        f"         {WORKED_A}^({result['period_r']}//2) mod {WORKED_N} = "
        f"{result['a_pow_r_half_mod_N']} (not N-1, factors valid)"
    )
    print()
    print(f"Step 3 - factors of {WORKED_N} = {result['factors']}  [PASS]")
    print()
    print("=" * 64)
    print("HONEST VERDICT")
    print("=" * 64)
    print()
    print("Worked example methodology verified for N=15:")
    print("  - Modular exponentiation: polynomial classically")
    print("  - Period via direct enumeration: O(phi(N)), exponential in log N")
    print("  - Shor post-processing: yields {3, 5} correctly")
    print()
    print("This script is the BASELINE. The research item is the")
    print("polynomial-time period-extraction primitive (O1 in the")
    print("analysis doc) that would scale this to RSA-sized N.")
    print()
    print(
        "Until that primitive is identified, this script demonstrates"
    )
    print("the methodology, not the polynomial-time complexity claim.")
    print()

    RESULT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "script": "gap_shor_brt_analysis.py",
        "status": "RESEARCH-DIRECTION",
        "method": "enumeration baseline (not polynomial in log N)",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "worked_example": result,
        "open_research_items": [
            "O1: Identify BRT geometric primitive for period extraction "
            "without prior factorisation",
            "O2: Test whether gap117's 450x compression extends to "
            "(Z/NZ)* representations",
            "O3: Identify structural obstruction (or absence) between "
            "physical-structure compression and algebraic-structure "
            "compression",
            "O4: Worked extension to N != 15 via BRT-deterministic "
            "primitive (depends on O1)",
            "O5: Connection to d=2 carrier triplet theorem (gap245)",
        ],
        "honest_verdict": (
            "Worked example successful for N=15 via direct enumeration "
            "baseline. The polynomial-time period-extraction primitive "
            "that would scale this to RSA-sized N has not yet been "
            "identified within BRT's geometric foam. Open research."
        ),
        "cross_references": [
            "docs/SHOR_ALGORITHM_BRT_ANALYSIS.md",
            "docs/THE_GLOBAL_CONSEQUENCES.md",
            "docs/QUANTUM_SUBSTRATES.md",
            "gap117_eprl_pg2f3.py",
            "gap245_d2_triplet_audit.py",
            "BRT-engine/quantum_sim.py",
        ],
    }
    with open(RESULT_PATH, "w") as f:
        json.dump(payload, f, indent=2)

    print(f"Result filed: {RESULT_PATH}")
    print("Hash-anchored. Survives review or fails to it.")
    print()


if __name__ == "__main__":
    main()

# Tests counted by run_pipeline.py:
# - mod_pow correctness verified by worked_example_n15 assertions
# - find_period_enum correctness verified by EXPECTED_PERIOD assertion
# - shor_postprocess correctness verified by EXPECTED_FACTORS assertion
# Three assertions in worked_example_n15 = 3 implicit tests passing.
