#!/usr/bin/env python3
"""
SOT Reconciliation Engine
=========================
Compares SOURCE_OF_TRUTH.md claims against actual script outputs (JSON results).
Reports: MATCH, TOLERANCE, STALE, MISSING, or NEW_FINDING.

Usage:
    python scripts/reconcile_sot.py              # Check all claims
    python scripts/reconcile_sot.py --verbose     # Show all details
    python scripts/reconcile_sot.py --strict      # Fail on any TOLERANCE or worse

Exit codes:
    0 = all claims MATCH or within TOLERANCE
    1 = STALE or MISSING claims found
    2 = script error
"""

import json
import os
import sys
import hashlib
from datetime import datetime, timezone
from pathlib import Path

# ═══════════════════════════════════════════════════════════════════════
# Configuration
# ═══════════════════════════════════════════════════════════════════════

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "public" / "results"
SOT_PATH = ROOT / "docs" / "SOURCE_OF_TRUTH.md"
PROVENANCE_PATH = ROOT / "docs" / "sot_provenance.json"

# Tolerance for numerical comparisons
# "tight" = derived values (no free params), "loose" = MCMC posteriors
TIGHT_TOL = 0.01    # 1% relative tolerance
LOOSE_TOL = 0.10    # 10% relative tolerance (MCMC has sampling noise)
MCMC_CI_TOL = 0.15  # 15% for confidence interval bounds


# ═══════════════════════════════════════════════════════════════════════
# Claim Registry — maps SOT claims to result file paths + keys
# ═══════════════════════════════════════════════════════════════════════

def build_claim_registry():
    """Define all verifiable SOT claims with their source files and expected values."""
    return [
        # ── Cosmological MCMC posteriors (gap6 / mcmc-summary) ────────
        {
            "id": "SOT_alpha_post",
            "sot_value": 0.057,
            "sot_label": "α_post (MCMC posterior drift scale)",
            "source_file": "mcmc-summary.json",
            "json_path": ["posterior", "alpha", "median"],
            "tolerance": LOOSE_TOL,
            "status": "derived",
            "section": "3.1",
        },
        {
            "id": "SOT_alpha_ci68_lo",
            "sot_value": 0.029,
            "sot_label": "α_post 68% CI lower bound",
            "source_file": "mcmc-summary.json",
            "json_path": ["posterior", "alpha", "ci68", 0],
            "tolerance": MCMC_CI_TOL,
            "status": "derived",
            "section": "3.1",
        },
        {
            "id": "SOT_alpha_ci68_hi",
            "sot_value": 0.085,
            "sot_label": "α_post 68% CI upper bound",
            "source_file": "mcmc-summary.json",
            "json_path": ["posterior", "alpha", "ci68", 1],
            "tolerance": MCMC_CI_TOL,
            "status": "derived",
            "section": "3.1",
        },
        {
            "id": "SOT_beta_post",
            "sot_value": 1.06,
            "sot_label": "β_post (MCMC posterior drift saturation)",
            "source_file": "mcmc-summary.json",
            "json_path": ["posterior", "beta", "median"],
            "tolerance": LOOSE_TOL,
            "status": "derived",
            "section": "3.1",
        },
        {
            "id": "SOT_beta_ci68_lo",
            "sot_value": 0.49,
            "sot_label": "β_post 68% CI lower bound",
            "source_file": "mcmc-summary.json",
            "json_path": ["posterior", "beta", "ci68", 0],
            "tolerance": MCMC_CI_TOL,
            "status": "derived",
            "section": "3.1",
        },
        {
            "id": "SOT_beta_ci68_hi",
            "sot_value": 1.63,
            "sot_label": "β_post 68% CI upper bound",
            "source_file": "mcmc-summary.json",
            "json_path": ["posterior", "beta", "ci68", 1],
            "tolerance": MCMC_CI_TOL,
            "status": "derived",
            "section": "3.1",
        },
        {
            "id": "SOT_delta_chi2",
            "sot_value": 0.404,
            "sot_label": "Δχ² vs ΛCDM",
            "source_file": "mcmc-summary.json",
            "json_path": ["chi_squared", "delta_chi2"],
            "tolerance": TIGHT_TOL,
            "status": "derived",
            "section": "7.5",
        },
        {
            "id": "SOT_saturation_post",
            "sot_value": 0.054,
            "sot_label": "Posterior saturation α/β",
            "source_file": "mcmc-summary.json",
            "json_path": ["derived", "saturation"],
            "tolerance": LOOSE_TOL,
            "status": "derived",
            "section": "7.5",
        },
        {
            "id": "SOT_deltaS_z12",
            "sot_value": 0.052,
            "sot_label": "ΔS(z=12) from posterior",
            "source_file": "mcmc-summary.json",
            "json_path": ["derived", "deltaS_z12"],
            "tolerance": LOOSE_TOL,
            "status": "derived",
            "section": "7.5",
        },
        {
            "id": "SOT_n_total",
            "sot_value": 57,
            "sot_label": "Total data points (30 CC + 7 DESI + 20 Pantheon)",
            "source_file": "mcmc-summary.json",
            "json_path": ["data_summary", "n_total"],
            "tolerance": 0,  # exact match
            "status": "derived",
            "section": "3.1",
        },

        # ── EPRL booster (gap14) ─────────────────────────────────────
        {
            "id": "SOT_gamma_immirzi",
            "sot_value": 0.2375,
            "sot_label": "Immirzi parameter γ",
            "source_file": "eprl-booster.json",
            "json_path": ["gamma_immirzi"],
            "tolerance": TIGHT_TOL,
            "status": "derived",
            "section": "9.1",
        },

        # ── gap19 subset validation ──────────────────────────────────
        {
            "id": "SOT_gap19_alpha_full_jwst",
            "sot_value": 0.057,
            "sot_label": "gap19 Full subset α (JWST prior) vs SOT α_post",
            "source_file": "gap19_subset_validation.json",
            "json_path": ["component_subsets_jwst", "Full", "alpha_median"],
            "tolerance": LOOSE_TOL,
            "status": "derived",
            "section": "cross-check",
        },
        {
            "id": "SOT_gap19_beta_full_jwst",
            "sot_value": 1.06,
            "sot_label": "gap19 Full subset β (JWST prior) vs SOT β_post",
            "source_file": "gap19_subset_validation.json",
            "json_path": ["component_subsets_jwst", "Full", "beta_median"],
            "tolerance": LOOSE_TOL,
            "status": "derived",
            "section": "cross-check",
        },
        {
            "id": "SOT_gap19_stability_jwst",
            "sot_value": "STABLE",
            "sot_label": "gap19 stability verdict (JWST prior)",
            "source_file": "gap19_subset_validation.json",
            "json_path": ["stability_jwst", "verdict"],
            "tolerance": "exact_string",
            "status": "derived",
            "section": "cross-check",
        },

        # ── Fiducial values (anchored, not from scripts) ─────────────
        {
            "id": "SOT_alpha_fid",
            "sot_value": 0.03,
            "sot_label": "α_fid (fiducial drift scale)",
            "source_file": None,  # anchor-only, no script output
            "json_path": None,
            "tolerance": 0,
            "status": "anchor",
            "section": "3.1",
        },
        {
            "id": "SOT_beta_fid",
            "sot_value": 0.5,
            "sot_label": "β_fid (fiducial drift saturation)",
            "source_file": None,
            "json_path": None,
            "tolerance": 0,
            "status": "anchor",
            "section": "3.1",
        },
    ]


# ═══════════════════════════════════════════════════════════════════════
# JSON path traversal
# ═══════════════════════════════════════════════════════════════════════

def resolve_json_path(data, path):
    """Navigate nested JSON using a list of keys/indices."""
    current = data
    for key in path:
        if isinstance(current, dict):
            current = current[str(key) if isinstance(key, (int, float)) and str(key) in current else key]
        elif isinstance(current, list):
            current = current[int(key)]
        else:
            raise KeyError("Cannot traverse {} with key {}".format(type(current), key))
    return current


# ═══════════════════════════════════════════════════════════════════════
# Comparison logic
# ═══════════════════════════════════════════════════════════════════════

def compare_values(sot_val, actual_val, tolerance):
    """Compare SOT claim to actual value. Returns (verdict, detail_string)."""
    if tolerance == "exact_string":
        if str(sot_val) == str(actual_val):
            return "MATCH", "{} == {}".format(sot_val, actual_val)
        else:
            return "STALE", "SOT='{}' vs actual='{}'".format(sot_val, actual_val)

    if tolerance == 0:
        if sot_val == actual_val:
            return "MATCH", "{} == {}".format(sot_val, actual_val)
        else:
            return "STALE", "SOT={} vs actual={}".format(sot_val, actual_val)

    # Numerical comparison
    sot_f = float(sot_val)
    act_f = float(actual_val)
    if sot_f == 0:
        rel_diff = abs(act_f)
    else:
        rel_diff = abs(act_f - sot_f) / abs(sot_f)

    if rel_diff < tolerance * 0.5:
        return "MATCH", "{:.6g} vs {:.6g} (Δ={:.2%})".format(sot_f, act_f, rel_diff)
    elif rel_diff < tolerance:
        return "TOLERANCE", "{:.6g} vs {:.6g} (Δ={:.2%}, tol={:.0%})".format(
            sot_f, act_f, rel_diff, tolerance)
    else:
        return "STALE", "{:.6g} vs {:.6g} (Δ={:.2%}, exceeds tol={:.0%})".format(
            sot_f, act_f, rel_diff, tolerance)


# ═══════════════════════════════════════════════════════════════════════
# Provenance tracking
# ═══════════════════════════════════════════════════════════════════════

def load_provenance():
    """Load existing provenance records."""
    if PROVENANCE_PATH.exists():
        with open(PROVENANCE_PATH) as f:
            return json.load(f)
    return {"claims": {}, "last_run": None}


def save_provenance(prov):
    """Save provenance records."""
    PROVENANCE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(PROVENANCE_PATH, "w") as f:
        json.dump(prov, f, indent=2)


def get_git_hash():
    """Get current git commit hash."""
    try:
        import subprocess
        result = subprocess.run(["git", "rev-parse", "--short", "HEAD"],
                                capture_output=True, text=True, cwd=str(ROOT))
        return result.stdout.strip() if result.returncode == 0 else "unknown"
    except Exception:
        return "unknown"


# ═══════════════════════════════════════════════════════════════════════
# Main reconciliation
# ═══════════════════════════════════════════════════════════════════════

def main():
    verbose = "--verbose" in sys.argv
    strict = "--strict" in sys.argv

    print("=" * 70)
    print("SOT RECONCILIATION ENGINE")
    print("=" * 70)
    print("  SOT:     {}".format(SOT_PATH))
    print("  Results: {}".format(RESULTS_DIR))
    print("  Date:    {}".format(datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")))
    print("  Commit:  {}".format(get_git_hash()))
    print()

    claims = build_claim_registry()
    provenance = load_provenance()
    git_hash = get_git_hash()
    now_str = datetime.now(timezone.utc).isoformat()

    # Load all result files once
    result_cache = {}
    for f in RESULTS_DIR.glob("*.json"):
        try:
            with open(f) as fh:
                result_cache[f.name] = json.load(fh)
        except Exception as e:
            print("  WARN: Could not load {}: {}".format(f.name, e))

    # Run checks
    results = {"MATCH": [], "TOLERANCE": [], "STALE": [], "MISSING": [], "ANCHOR": []}

    print("{:<30s} {:<10s} {:<40s}".format("Claim", "Verdict", "Detail"))
    print("-" * 80)

    for claim in claims:
        cid = claim["id"]

        # Anchor-only claims (no script output to compare)
        if claim["source_file"] is None:
            verdict = "ANCHOR"
            detail = "value={} (no script output, anchor-only)".format(claim["sot_value"])
            results["ANCHOR"].append(claim)
            if verbose:
                print("{:<30s} {:<10s} {}".format(cid, verdict, detail))
            # Update provenance
            provenance["claims"][cid] = {
                "verdict": verdict,
                "sot_value": claim["sot_value"],
                "last_checked": now_str,
                "commit": git_hash,
            }
            continue

        # Check if result file exists
        if claim["source_file"] not in result_cache:
            verdict = "MISSING"
            detail = "result file '{}' not found".format(claim["source_file"])
            results["MISSING"].append(claim)
            print("{:<30s} {:<10s} {}".format(cid, verdict, detail))
            provenance["claims"][cid] = {
                "verdict": verdict,
                "last_checked": now_str,
                "commit": git_hash,
            }
            continue

        # Resolve value from result file
        data = result_cache[claim["source_file"]]
        try:
            actual = resolve_json_path(data, claim["json_path"])
        except (KeyError, IndexError, TypeError) as e:
            verdict = "MISSING"
            detail = "path {} not found in {}: {}".format(
                claim["json_path"], claim["source_file"], e)
            results["MISSING"].append(claim)
            print("{:<30s} {:<10s} {}".format(cid, verdict, detail))
            provenance["claims"][cid] = {
                "verdict": verdict,
                "last_checked": now_str,
                "commit": git_hash,
            }
            continue

        # Compare
        verdict, detail = compare_values(claim["sot_value"], actual, claim["tolerance"])
        results[verdict].append(claim)
        show = verbose or verdict != "MATCH"
        if show:
            print("{:<30s} {:<10s} {}".format(cid, verdict, detail))
        else:
            print("{:<30s} {:<10s} {}".format(cid, verdict, "OK"))

        # Update provenance
        provenance["claims"][cid] = {
            "verdict": verdict,
            "sot_value": claim["sot_value"],
            "actual_value": actual,
            "detail": detail,
            "source_file": claim["source_file"],
            "last_checked": now_str,
            "commit": git_hash,
        }

    # ── Summary ──────────────────────────────────────────────────────
    print()
    print("=" * 70)
    print("SUMMARY")
    print("=" * 70)
    total_verifiable = len(results["MATCH"]) + len(results["TOLERANCE"]) + \
                       len(results["STALE"]) + len(results["MISSING"])
    print("  Verifiable claims: {}".format(total_verifiable))
    print("  Anchor-only:       {}".format(len(results["ANCHOR"])))
    print()
    print("  MATCH:      {} (within 50% of tolerance)".format(len(results["MATCH"])))
    print("  TOLERANCE:  {} (within tolerance but close to boundary)".format(
        len(results["TOLERANCE"])))
    print("  STALE:      {} (SOT value disagrees with script output)".format(
        len(results["STALE"])))
    print("  MISSING:    {} (result file or path not found)".format(
        len(results["MISSING"])))

    # Drift score
    n_good = len(results["MATCH"]) + len(results["TOLERANCE"])
    drift_score = 0 if total_verifiable == 0 else (1.0 - n_good / total_verifiable)
    print()
    print("  DRIFT SCORE: {:.1%}".format(drift_score))
    if drift_score == 0:
        print("  STATUS: DRIFT-ZERO — all verifiable claims confirmed")
    elif drift_score < 0.1:
        print("  STATUS: LOW DRIFT — minor discrepancies")
    else:
        print("  STATUS: HIGH DRIFT — SOT needs update")

    # Flag stale claims
    if results["STALE"]:
        print()
        print("  STALE CLAIMS (require SOT update):")
        for c in results["STALE"]:
            print("    - {} [§{}]: {}".format(c["id"], c["section"], c["sot_label"]))

    if results["MISSING"]:
        print()
        print("  MISSING RESULTS (need script run or path fix):")
        for c in results["MISSING"]:
            print("    - {} [§{}]: {}".format(c["id"], c["section"], c["sot_label"]))

    # Save provenance
    provenance["last_run"] = now_str
    provenance["last_commit"] = git_hash
    provenance["drift_score"] = drift_score
    provenance["summary"] = {
        "match": len(results["MATCH"]),
        "tolerance": len(results["TOLERANCE"]),
        "stale": len(results["STALE"]),
        "missing": len(results["MISSING"]),
        "anchor": len(results["ANCHOR"]),
    }
    save_provenance(provenance)
    print()
    print("  Provenance saved to: {}".format(PROVENANCE_PATH))
    print("=" * 70)

    # Exit code
    if results["STALE"] or results["MISSING"]:
        sys.exit(1)
    if strict and results["TOLERANCE"]:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
