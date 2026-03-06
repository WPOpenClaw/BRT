#!/usr/bin/env python3
"""
run_pipeline.py -- Run BRT gap analysis scripts and save results.

Usage:
    python scripts/run_pipeline.py --tier light
    python scripts/run_pipeline.py --tier moderate
    python scripts/run_pipeline.py --tier heavy
    python scripts/run_pipeline.py --tier all
    python scripts/run_pipeline.py --gap gap1 gap7       # specific scripts
    python scripts/run_pipeline.py --tier all --skip-verify
"""

import argparse
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone

# Optional .solace integration
try:
    from solace import SolaceChain, SolaceAuthorAnchor
    HAS_SOLACE = True
except ImportError:
    HAS_SOLACE = False

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS_DIR = os.path.join(REPO_ROOT, "results")

# (filename, display_name, estimated_minutes)
TIERS = {
    "light": [
        ("gap1_integral.py",     "Gap 1: Rapidity integral & Pade approximation", 0.5),
        ("gap3_sensitivity.py",  "Gap 3: Curvature bridging sensitivity",          0.3),
        ("gap4_desi_mcmc.py",    "Gap 4: DESI DR2 BAO constraints",                1.0),
        ("gap9_sparc.py",        "Gap 9: SPARC rotation curves",                   0.5),
        ("gap10_qcd_phase.py",   "Gap 10: QCD phase transition",                   1.0),
        ("gap12_atomic_nist.py", "Gap 12: Atomic ionisation energy comparison",    1.5),
        ("gap13_zgrav_predictions.py", "Gap 13: Maximum gravitational redshift predictions", 0.3),
        ("gap18_bounded_training.py", "Gap 18: Bounded drift training dynamics",   0.5),
        # gap19 moved to heavy tier (actual runtime ~26 min)
        ("gap20_symbolic_patterns.py", "Gap 20: Cross-domain symbolic pattern matching", 0.5),
        ("derive_mstar.py",           "Derive M*: First-principles M* = C·ℏH₀",       0.1),
        ("gap21_dl_corrections.py",    "Gap 21: Higher-Δl vertex + glyph compression",   0.3),
        ("gap22_alpha_k_derivation.py","Gap 22: α_k derivation via 3D→4D bridge",       0.1),
        ("gap23_hierarchy_bridge.py",  "Gap 23: Planck-to-IR hierarchy bridge test",     0.1),
        ("gap24_geometric_universality.py", "Gap 24: f(z)=1/(2π) + bounded Lorenz",     1.0),
        ("gap25_iron_unified.py",      "Gap 25: Iron cross-domain BRT validation",       1.0),
        ("gap26_iron_geometry.py",     "Gap 26: Iron geometric fingerprint",             0.1),
        ("gap27_iron_deep.py",         "Gap 27: Iron deep structure",                    1.0),
        ("gap28_ratio_clusters.py",    "Gap 28: Iron ratio cluster analysis",            0.1),
        ("gap29_bounded_friedmann.py", "Gap 29: Bounded-response Friedmann equation",    0.1),
        ("gap30_carbon_universality.py", "Gap 30: Carbon universality test",             0.1),
        ("gap31_carbon_geometry.py",   "Gap 31: Carbon deep geometry",                   1.5),
        # gap31b moved to moderate tier (actual runtime ~13 min)
        ("gap31c_convergence_bootstrap.py", "Gap 31c: Convergence index bootstrap",      1.0),
        ("gap31d_alpha_k_universality.py", "Gap 31d: α_k universality",                 0.1),
        ("gap31e_silicon_geometry.py",  "Gap 31e: Silicon deep geometry",                1.0),
    ],
    "moderate": [
        ("gap6_emcee.py",          "Gap 6: MCMC constraints (57 data points)",  5.0),
        ("gap8_tov.py",            "Gap 8: TOV neutron star mass-radius",       8.0),
        ("gap14_eprl_booster.py",  "Gap 14: EPRL spin-foam booster functions",  5.0),
        ("gap15_gft_kernel.py",    "Gap 15: EPRL-derived GFT kinetic kernel",   8.0),
        ("gap31b_shuffle_deep.py", "Gap 31b: Deep shuffle analysis",           13.0),
        # gap16 requires Julia + sl2cfoam-next — run manually, see README.md
    ],
    "heavy": [
        ("gap5_ms_bounce.py",     "Gap 5: Mukhanov-Sasaki bounce solver",          45.0),
        ("gap7_pantheon_full.py", "Gap 7: Full Pantheon+ covariance MCMC (1617 pts)", 25.0),
        ("gap19_subset_validation.py", "Gap 19: MCMC subset validation (jackknife)", 26.0),
    ],
}


def get_scripts_for_tier(tier_name):
    if tier_name == "all":
        scripts = []
        for t in ("light", "moderate", "heavy"):
            scripts.extend(TIERS[t])
        return scripts
    return list(TIERS.get(tier_name, []))


def get_scripts_by_name(gap_names):
    all_scripts = {}
    for tier_scripts in TIERS.values():
        for filename, display, est in tier_scripts:
            key = filename.split("_")[0]
            all_scripts[key] = (filename, display, est)
    result = []
    for name in gap_names:
        if name in all_scripts:
            result.append(all_scripts[name])
        else:
            print(f"WARNING: Unknown script '{name}'. Available: {sorted(all_scripts.keys())}")
    return result


def verify_pantheon_data():
    sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))
    from verify_data import verify_all
    return verify_all(quiet=False)


def run_script(script_path, log_path):
    start = time.time()
    env = os.environ.copy()
    env["MPLBACKEND"] = "Agg"

    try:
        result = subprocess.run(
            [sys.executable, script_path],
            cwd=REPO_ROOT,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            env=env,
            timeout=7200,
        )
        returncode = result.returncode
        output = result.stdout
    except subprocess.TimeoutExpired:
        returncode = -1
        output = "TIMEOUT: Script exceeded 2-hour limit.\n"

    elapsed = time.time() - start

    with open(log_path, "w") as f:
        f.write(f"# Script: {os.path.basename(script_path)}\n")
        f.write(f"# Started: {datetime.now(timezone.utc).isoformat()}\n")
        f.write(f"# Elapsed: {elapsed:.1f}s\n")
        f.write(f"# Return code: {returncode}\n")
        f.write(f"# {'='*60}\n\n")
        f.write(output)

    return {
        "script": os.path.basename(script_path),
        "returncode": returncode,
        "elapsed_seconds": round(elapsed, 1),
        "log_file": os.path.basename(log_path),
        "status": "PASS" if returncode == 0 else "FAIL",
    }


def main():
    parser = argparse.ArgumentParser(description="Run BRT analysis pipeline")
    parser.add_argument(
        "--tier", choices=["light", "moderate", "heavy", "all"],
        help="Run all scripts in the specified tier",
    )
    parser.add_argument(
        "--gap", nargs="+",
        help="Run specific gap scripts (e.g., gap1 gap7)",
    )
    parser.add_argument(
        "--skip-verify", action="store_true",
        help="Skip Pantheon data verification before heavy runs",
    )
    parser.add_argument(
        "--solace", action="store_true",
        help="Emit .solace tamper-evident provenance chain for pipeline results",
    )
    args = parser.parse_args()

    if not args.tier and not args.gap:
        parser.print_help()
        sys.exit(1)

    if args.gap:
        scripts = get_scripts_by_name(args.gap)
        tier_label = "custom"
    else:
        scripts = get_scripts_for_tier(args.tier)
        tier_label = args.tier

    if not scripts:
        print("ERROR: No scripts selected.")
        sys.exit(1)

    # Verify Pantheon data before heavy runs
    needs_heavy = any("gap7" in s[0] or "gap5" in s[0] for s in scripts)
    if needs_heavy and not args.skip_verify:
        print("=" * 60)
        print("Verifying Pantheon+ data integrity...")
        print("=" * 60)
        if not verify_pantheon_data():
            print("\nERROR: Data verification failed. Use --skip-verify to bypass.")
            sys.exit(1)
        print()

    # Create timestamped output directory
    timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
    run_dir = os.path.join(RESULTS_DIR, f"run_{timestamp}_{tier_label}")
    os.makedirs(run_dir, exist_ok=True)

    total_est = sum(s[2] for s in scripts)
    print("=" * 60)
    print(f"BRT Pipeline Runner")
    print(f"  Tier:      {tier_label}")
    print(f"  Scripts:   {len(scripts)}")
    print(f"  Estimated: {total_est:.0f} min")
    print(f"  Output:    {run_dir}")
    print("=" * 60)

    # Initialize .solace chain if requested
    solace_chain = None
    author_fields = {}
    if args.solace and HAS_SOLACE:
        solace_chain = SolaceChain(chain_prefix=f"BRT-PIPELINE-{tier_label.upper()}")
        # Load author identity if anchor exists
        author_anchor = SolaceAuthorAnchor(
            "0009-0004-8489-0449", "Stu Art", github="WpOpenClaw"
        )
        valid, _ = author_anchor.verify()
        if valid:
            author_fields = author_anchor.author_fields()

    results = []
    overall_start = time.time()

    for i, (filename, display, est_min) in enumerate(scripts, 1):
        script_path = os.path.join(REPO_ROOT, filename)
        log_name = filename.replace(".py", ".log")
        log_path = os.path.join(run_dir, log_name)

        print(f"\n[{i}/{len(scripts)}] {display}")
        print(f"  Est: {est_min:.0f} min | {filename}")

        if not os.path.isfile(script_path):
            print(f"  SKIP: {script_path} not found")
            results.append({
                "script": filename, "status": "SKIP",
                "returncode": -1, "elapsed_seconds": 0,
                "log_file": "",
            })
            continue

        result = run_script(script_path, log_path)
        results.append(result)
        print(f"  {result['status']} ({result['elapsed_seconds']:.1f}s)")

        # Add to .solace chain
        if solace_chain is not None:
            block_fields = {
                "EVENT": "PIPELINE_SCRIPT_COMPLETED",
                "SCRIPT": filename,
                "STATUS": result["status"],
                "ELAPSED": f"{result['elapsed_seconds']}s",
                "RETURN_CODE": str(result["returncode"]),
                "LOG_FILE": result.get("log_file", ""),
            }
            block_fields.update(author_fields)
            solace_chain.add(
                filename=f"pipeline.{filename.replace('.py', '')}.solace",
                fields=block_fields,
            )

    overall_elapsed = time.time() - overall_start

    summary = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tier": tier_label,
        "total_elapsed_seconds": round(overall_elapsed, 1),
        "scripts": results,
        "passed": sum(1 for r in results if r["status"] == "PASS"),
        "failed": sum(1 for r in results if r["status"] == "FAIL"),
        "skipped": sum(1 for r in results if r["status"] == "SKIP"),
    }
    summary_path = os.path.join(run_dir, "summary.json")
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)

    # Also write to public/results/ for easy git upload via browser
    public_dir = os.path.join(REPO_ROOT, "public", "results")
    os.makedirs(public_dir, exist_ok=True)
    public_summary = os.path.join(public_dir, f"pipeline-{tier_label}.json")
    with open(public_summary, "w") as f:
        json.dump(summary, f, indent=2)
    print(f"  -> Also wrote {public_summary}")

    print("\n" + "=" * 60)
    print("PIPELINE SUMMARY")
    print("=" * 60)
    print(f"  Total time: {overall_elapsed / 60:.1f} min")
    print(f"  Passed:     {summary['passed']}/{len(results)}")
    if summary["failed"]:
        print(f"  Failed:     {summary['failed']}")
        for r in results:
            if r["status"] == "FAIL":
                print(f"    - {r['script']}")
    if summary["skipped"]:
        print(f"  Skipped:    {summary['skipped']}")
    print(f"  Results:    {run_dir}")
    print("=" * 60)

    # Save .solace provenance chain
    if solace_chain is not None:
        solace_path = os.path.join(run_dir, "provenance.solace")
        solace_file, json_file = solace_chain.save(solace_path)
        valid, errors = solace_chain.verify_all()
        print(f"\n.solace provenance chain: {solace_file}")
        print(f"  Blocks: {len(solace_chain.blocks)}")
        print(f"  Chain integrity: {'VALID' if valid else 'BROKEN'}")
        if errors:
            for err in errors:
                print(f"  ERROR: {err}")
        print(f"  JSON metadata: {json_file}")

    sys.exit(1 if summary["failed"] > 0 else 0)


if __name__ == "__main__":
    main()
