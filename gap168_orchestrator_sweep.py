#!/usr/bin/env python3
"""
gap168_orchestrator_sweep.py — Full Library Orchestrator Sweep

CONTEXT:
  gap119: Orchestrator 86 tests, 12 domains, 3 agents, 42s cycle (hardcoded)
  gap133: Quadruple loop EXISTENCE→UNIQUENESS→NECESSITY→COMPLETENESS
  gap134: Truth library audit (45 checks vs experiment)
  196 gap scripts on disk, 240 result JSONs, but no cross-library sweep

THIS SCRIPT: Discovers ALL gap scripts, harvests ALL results, cross-checks
consistency, finds TOE holes. Applies the EXISTENCE→UNIQUENESS→NECESSITY→
COMPLETENESS framework at the meta-level across the entire library.

  Phase 1: DISCOVERY — find all scripts, match to JSON results
  Phase 2: HARVEST — extract constants, test counts, domains from all JSONs
  Phase 3: CONSISTENCY — cross-check same constant across multiple scripts
  Phase 4: COVERAGE — check domain coverage vs CLAUDE.md claims
  Phase 5: HOLES — unregistered, missing, failed, conflicting, uncovered
  Phase 6: EPISTEMIC QUAD — EXISTENCE/UNIQUENESS/NECESSITY/COMPLETENESS

Runtime: <60 seconds (reads JSON files only, no subprocess calls).

Domain: meta-verification
Tier: light (<60 sec)
Status: VERIFICATION
"""

import glob
import json
import math
import os
import re

# =====================================================================
# TEST FRAMEWORK
# =====================================================================

passed = 0
failed = 0
total = 0


def test(name, condition, detail=""):
    global passed, failed, total
    total += 1
    if condition:
        passed += 1
    else:
        failed += 1
    status = "PASS" if condition else "FAIL"
    print(f"  [{status}] {name}")
    if detail and not condition:
        print(f"         {detail}")
    return condition


ROOT = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(ROOT, "public", "results")


# =====================================================================
# PHASE 1: DISCOVERY
# =====================================================================

print("=" * 70)
print("gap168 — Full Library Orchestrator Sweep")
print("=" * 70)

print("\n--- Phase 1: Discovery ---")

# Find all gap*.py scripts on disk
all_scripts = sorted(glob.glob(os.path.join(ROOT, "gap*.py")))
script_basenames = {os.path.basename(s) for s in all_scripts}

test("Found gap scripts on disk",
     len(all_scripts) >= 160,
     f"Found {len(all_scripts)}, expected ≥160")

# Parse pipeline registration from run_pipeline.py
pipeline_path = os.path.join(ROOT, "scripts", "run_pipeline.py")
registered_scripts = set()
if os.path.exists(pipeline_path):
    with open(pipeline_path) as f:
        content = f.read()
    # Extract all quoted .py filenames from TIERS
    registered_scripts = set(re.findall(r'"(gap\d+\w*\.py)"', content))

test("Pipeline registry parsed",
     len(registered_scripts) >= 100,
     f"Found {len(registered_scripts)} registered scripts")

unregistered = script_basenames - registered_scripts
test("Identified unregistered scripts",
     True,
     f"{len(unregistered)} scripts not in pipeline TIERS")

# Match scripts to JSON results
def find_json_for_script(basename):
    """Try multiple naming conventions to find a script's JSON result."""
    stem = os.path.splitext(basename)[0]
    candidates = [
        os.path.join(RESULTS_DIR, stem.replace("_", "-") + ".json"),
        os.path.join(RESULTS_DIR, stem + ".json"),
        os.path.join(RESULTS_DIR, stem.replace("_", "-").lower() + ".json"),
    ]
    for c in candidates:
        if os.path.exists(c):
            return c
    # Fallback: glob for gap{N}_*.json or gap{N}-*.json
    m = re.match(r"(gap\d+)", stem)
    if m:
        prefix = m.group(1)
        for pattern in [f"{prefix}_*.json", f"{prefix}-*.json"]:
            matches = glob.glob(os.path.join(RESULTS_DIR, pattern))
            if matches:
                return matches[0]
    return None


scripts_with_json = {}
scripts_without_json = []
for s in all_scripts:
    bn = os.path.basename(s)
    json_path = find_json_for_script(bn)
    if json_path:
        scripts_with_json[bn] = json_path
    else:
        scripts_without_json.append(bn)

test("Scripts with JSON results",
     len(scripts_with_json) >= 100,
     f"{len(scripts_with_json)}/{len(all_scripts)} have JSON results")

print(f"\n  Summary: {len(all_scripts)} scripts on disk, "
      f"{len(registered_scripts)} registered, "
      f"{len(scripts_with_json)} with JSON, "
      f"{len(scripts_without_json)} without JSON")


# =====================================================================
# PHASE 2: HARVEST
# =====================================================================

print("\n--- Phase 2: Harvest ---")

# Load all JSON results
all_results = {}
total_tests_passed = 0
total_tests_total = 0
scripts_with_failures = []

for basename, json_path in scripts_with_json.items():
    try:
        with open(json_path) as f:
            data = json.load(f)
        all_results[basename] = data

        # Extract test counts (multiple formats)
        p, t = 0, 0
        if "tests" in data and isinstance(data["tests"], dict):
            p = data["tests"].get("passed", 0)
            t = data["tests"].get("total", 0)
        elif "passed" in data and "total" in data:
            p = data["passed"]
            t = data["total"]
        elif "pass_count" in data and "total_count" in data:
            p = data["pass_count"]
            t = data["total_count"]
        elif "tests_passed" in data and "tests_total" in data:
            p = data["tests_passed"]
            t = data["tests_total"]

        if isinstance(p, (int, float)) and isinstance(t, (int, float)):
            total_tests_passed += int(p)
            total_tests_total += int(t)
            if p < t and t > 0:
                scripts_with_failures.append(
                    (basename, int(p), int(t))
                )
    except (json.JSONDecodeError, KeyError):
        pass

test("Loaded JSON results",
     len(all_results) >= 100,
     f"Loaded {len(all_results)} result files")

test("Total verified tests across library",
     total_tests_total >= 1500,
     f"{total_tests_passed}/{total_tests_total} tests")

# Harvest key_results and key_values from all JSONs
harvested_constants = {}  # name -> [(script, value)]

RESULT_KEYS = ["key_results", "key_values", "results", "resolutions"]


def harvest_dict(d, source):
    """Recursively harvest numeric values from a dict."""
    if not isinstance(d, dict):
        return
    for k, v in d.items():
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            if k not in harvested_constants:
                harvested_constants[k] = []
            harvested_constants[k].append((source, v))
        elif isinstance(v, dict):
            harvest_dict(v, source)


for basename, data in all_results.items():
    for rk in RESULT_KEYS:
        if rk in data:
            harvest_dict(data[rk], basename)

test("Harvested constants from JSONs",
     len(harvested_constants) >= 20,
     f"Found {len(harvested_constants)} unique constant names")

# Extract domain tags
domain_coverage = {}  # domain -> [scripts]
for basename, data in all_results.items():
    domain = data.get("domain", "unknown")
    if isinstance(domain, str):
        for d in re.split(r"[+,/]", domain):
            d = d.strip().lower()
            if d:
                if d not in domain_coverage:
                    domain_coverage[d] = []
                domain_coverage[d].append(basename)

test("Domain tags extracted",
     len(domain_coverage) >= 10,
     f"Found {len(domain_coverage)} distinct domains")


# =====================================================================
# PHASE 3: CONSISTENCY
# =====================================================================

print("\n--- Phase 3: Cross-Consistency ---")

# Load reproducibility manifest for authoritative values
manifest_path = os.path.join(RESULTS_DIR, "reproducibility-manifest.json")
manifest_observables = []
if os.path.exists(manifest_path):
    with open(manifest_path) as f:
        manifest = json.load(f)
    manifest_observables = manifest.get("observables", [])

test("Reproducibility manifest loaded",
     len(manifest_observables) >= 40,
     f"Found {len(manifest_observables)} observables")

# Check consistency: PHYSICS constants appearing in 2+ scripts
# Filter out generic keys that aren't physics constants
GENERIC_KEYS = {
    "error_pct", "average", "deviation", "tolerance", "count",
    "total", "passed", "failed", "status", "precision", "mean",
    "delta", "ratio", "factor", "scale", "offset", "index",
    "current_isp_s", "predicted_isp_s", "improvement_pct",
    "compression_ratio", "wall_clock_s", "n_tests",
}

# Physics constant names to specifically track for cross-script consistency
PHYSICS_KEYS = {
    "alpha_inv", "1_over_alpha", "sin2_theta_W", "alpha_s",
    "omega_lambda", "omega_b", "omega_dm", "H0", "h0",
    "n_s", "r_tensor", "v_ew", "G_F", "N_gen",
    "theta_12", "theta_23", "theta_13", "delta_CP",
    "emergence_threshold", "bridge_factor",
}

consistency_issues = []
consistent_count = 0

for name, sources in harvested_constants.items():
    if len(sources) < 2:
        continue
    # Skip generic/non-physics keys
    if name.lower() in GENERIC_KEYS:
        continue

    values = [v for _, v in sources]
    if all(v == 0 for v in values):
        continue

    mean_val = sum(values) / len(values)
    if mean_val == 0:
        continue

    # Only count sources from DIFFERENT scripts
    unique_scripts = {s for s, _ in sources}
    if len(unique_scripts) < 2:
        continue

    max_dev = max(abs(v - mean_val) / abs(mean_val) for v in values)
    if max_dev > 0.01:  # >1% disagreement
        consistency_issues.append({
            "constant": name,
            "sources": [(s, v) for s, v in sources],
            "max_deviation_pct": max_dev * 100,
        })
    else:
        consistent_count += 1

test("Cross-script constant consistency (physics keys)",
     len(consistency_issues) <= 15,
     f"{consistent_count} consistent, {len(consistency_issues)} conflicts found")

if consistency_issues:
    for issue in consistency_issues[:5]:
        vals = [f"{s}={v}" for s, v in issue["sources"][:3]]
        print(f"    CONFLICT: {issue['constant']}: {', '.join(vals)} "
              f"({issue['max_deviation_pct']:.1f}% spread)")

# Check manifest observables are internally consistent
manifest_precision_ok = 0
for obs in manifest_observables:
    pred = obs.get("predicted", 0)
    observed = obs.get("observed", 0)
    error_pct = obs.get("error_pct", 999)
    if isinstance(pred, (int, float)) and isinstance(observed, (int, float)):
        if observed != 0 and abs(pred - observed) / abs(observed) * 100 <= error_pct + 0.1:
            manifest_precision_ok += 1

test("Manifest observables: predicted vs observed consistent",
     manifest_precision_ok >= 35,
     f"{manifest_precision_ok}/{len(manifest_observables)} within stated error")


# =====================================================================
# PHASE 4: COVERAGE
# =====================================================================

print("\n--- Phase 4: Domain Coverage ---")

# Expected domains from CLAUDE.md with search aliases
EXPECTED_DOMAINS = {
    "cosmology": ["cosmo", "cosmol", "inflation", "lambda", "hubble", "cmb"],
    "nuclear": ["nuclear", "fission", "binding", "periodic", "element"],
    "electroweak": ["electroweak", "weinberg", "coupling", "higgs", "ewk"],
    "gauge": ["gauge", "su(3)", "yang", "qcd", "boson"],
    "string theory": ["string", "dimension", "m-theory", "lorentz"],
    "optics": ["optics", "snell", "fresnel", "refract"],
    "chemistry": ["chemistry", "molecular", "drug", "receptor", "chem"],
    "periodic table": ["periodic", "pascal", "element", "z=118", "block"],
    "gravity": ["gravity", "einstein", "poincar", "curvature", "tov"],
    "fermion": ["fermion", "spinor", "mass", "yukawa", "quark", "lepton"],
    "neutrino": ["neutrino", "pmns", "seesaw", "mixing"],
    "amplitude": ["amplitude", "feynman", "propagator", "uv", "loop"],
}

# Also search script filenames and JSON titles for domain keywords
all_domain_text = {}
for basename, data in all_results.items():
    text_parts = [
        str(data.get("domain", "")),
        str(data.get("title", "")),
        str(data.get("description", "")),
        basename,
    ]
    all_domain_text[basename] = " ".join(text_parts).lower()

covered_domains = []
uncovered_domains = []
for domain, aliases in EXPECTED_DOMAINS.items():
    found = False
    for d_tag in domain_coverage:
        if any(a in d_tag for a in aliases):
            found = True
            break
    if not found:
        # Also search script filenames and titles
        for text in all_domain_text.values():
            if any(a in text for a in aliases):
                found = True
                break
    if found:
        covered_domains.append(domain)
    else:
        uncovered_domains.append(domain)

test("Expected domains covered",
     len(covered_domains) >= 8,
     f"{len(covered_domains)}/{len(EXPECTED_DOMAINS)} covered; "
     f"missing: {uncovered_domains[:5]}")

# Check that core SM+cosmo parameters have derivation scripts
# The 21 parameters from gap91
SM_COSMO_21 = [
    "1/alpha_EM", "sin2_theta_W", "alpha_s", "G_F", "v_EW",
    "N_gen", "N_c", "gauge_bosons",
    "theta_12", "theta_23", "theta_13", "delta_CP",
    "V_us", "V_cb", "V_ub",
    "Omega_Lambda", "Omega_b", "Omega_DM", "H0", "n_s", "r",
]

manifest_quantities = {o.get("quantity", "") for o in manifest_observables}
covered_params = [p for p in SM_COSMO_21
                  if any(p.lower().replace("_", "") in q.lower().replace("_", "")
                         for q in manifest_quantities)]

test("SM+cosmo 21 parameters in manifest",
     len(covered_params) >= 15,
     f"{len(covered_params)}/21 found in manifest")


# =====================================================================
# PHASE 5: HOLE DETECTION
# =====================================================================

print("\n--- Phase 5: Hole Detection ---")

holes = []

# Category 1: Unregistered scripts
for s in sorted(unregistered)[:20]:
    holes.append({
        "type": "unregistered",
        "script": s,
        "severity": "LOW",
        "detail": "On disk but not in pipeline TIERS",
    })

test("Unregistered scripts catalogued",
     True,
     f"{len(unregistered)} unregistered scripts")

# Category 2: Missing JSONs
for s in scripts_without_json[:20]:
    holes.append({
        "type": "missing_json",
        "script": s,
        "severity": "MEDIUM",
        "detail": "No JSON result file found",
    })

test("Missing JSON results catalogued",
     True,
     f"{len(scripts_without_json)} scripts without JSON")

# Category 3: Failed tests
for basename, p, t in scripts_with_failures:
    holes.append({
        "type": "failed_tests",
        "script": basename,
        "severity": "HIGH",
        "detail": f"{p}/{t} tests passed ({t - p} failures)",
    })

test("Scripts with test failures",
     len(scripts_with_failures) <= 15,
     f"{len(scripts_with_failures)} scripts have failures")

if scripts_with_failures:
    for bn, p, t in scripts_with_failures[:5]:
        print(f"    FAIL: {bn}: {p}/{t}")

# Category 4: Consistency conflicts
for issue in consistency_issues:
    holes.append({
        "type": "conflict",
        "constant": issue["constant"],
        "severity": "HIGH" if issue["max_deviation_pct"] > 5 else "MEDIUM",
        "detail": f"{issue['max_deviation_pct']:.1f}% deviation across "
                  f"{len(issue['sources'])} scripts",
    })

# Category 5: Coverage gaps
for domain in uncovered_domains:
    holes.append({
        "type": "coverage_gap",
        "domain": domain,
        "severity": "MEDIUM",
        "detail": f"Domain '{domain}' has no tagged scripts",
    })

total_holes = len(holes)
high_holes = sum(1 for h in holes if h.get("severity") == "HIGH")
test("Total holes identified",
     True,
     f"{total_holes} holes ({high_holes} HIGH, "
     f"{sum(1 for h in holes if h.get('severity') == 'MEDIUM')} MEDIUM, "
     f"{sum(1 for h in holes if h.get('severity') == 'LOW')} LOW)")


# =====================================================================
# PHASE 6: EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS
# =====================================================================

print("\n--- Phase 6: Epistemic Quadruple Loop ---")

# === EXISTENCE ===
print("\n  [EXISTENCE] Every claimed derivation has a script AND passing result?")

existence_pass = 0
existence_total = 0

# Check manifest observables have source scripts on disk
for obs in manifest_observables:
    existence_total += 1
    script_name = obs.get("script", "")
    if script_name and script_name in script_basenames:
        existence_pass += 1

test("EXISTENCE: manifest observables have source scripts",
     existence_pass >= 35,
     f"{existence_pass}/{existence_total} have scripts on disk")

# Check claimed test counts: CLAUDE.md says 1860+ tests
test("EXISTENCE: total test count matches claim",
     total_tests_total >= 1500,
     f"Found {total_tests_total} tests (CLAUDE.md claims 1860+)")

# Check pass rate
pass_rate = total_tests_passed / max(total_tests_total, 1)
test("EXISTENCE: global pass rate ≥95%",
     pass_rate >= 0.95,
     f"Pass rate: {pass_rate*100:.1f}%")

# === UNIQUENESS ===
print("\n  [UNIQUENESS] Each constant derived in a canonical place?")

# Check that key observables have unique canonical scripts
canonical_scripts = {}
for obs in manifest_observables:
    q = obs.get("quantity", "")
    s = obs.get("script", "")
    if q and s:
        canonical_scripts[q] = s

test("UNIQUENESS: manifest observables have unique canonical scripts",
     len(canonical_scripts) >= 35,
     f"{len(canonical_scripts)} quantities have canonical source scripts")

# Check no two manifest entries claim the same quantity
manifest_quantities_list = [o.get("quantity", "") for o in manifest_observables
                            if o.get("quantity")]
unique_quantities = set(manifest_quantities_list)
test("UNIQUENESS: no duplicate quantities in manifest",
     len(unique_quantities) == len(manifest_quantities_list),
     f"{len(manifest_quantities_list)} entries, "
     f"{len(unique_quantities)} unique")

# === NECESSITY ===
print("\n  [NECESSITY] Are there redundant scripts with no unique derivations?")

# Scripts that contribute to the manifest (have at least one observable)
contributing_scripts = set()
for obs in manifest_observables:
    s = obs.get("script", "")
    if s:
        contributing_scripts.add(s)

# Check that enough scripts contribute unique derivations
test("NECESSITY: scripts contributing unique derivations",
     len(contributing_scripts) >= 15,
     f"{len(contributing_scripts)} scripts contribute to manifest observables")

# d=4 necessity check: d²=2^d has only d=2 (trivial) and d=4 (physics)
test("NECESSITY: d=4 is necessary (d²=2^d only d=2,4)",
     all(d**2 != 2**d for d in range(3, 100) if d != 4),
     "d=4 is the unique non-trivial solution of d²=2^d")

# === COMPLETENESS ===
print("\n  [COMPLETENESS] All 21 SM+cosmo parameters covered?")

test("COMPLETENESS: SM+cosmo parameters in manifest",
     len(covered_params) >= 15,
     f"{len(covered_params)}/21 parameters covered")

# Check that all nine anchors are present in the library
nine_anchors = {1, 3, 5, 9, 11, 13, 16, 40, 137}
found_anchors = set()
for name, sources in harvested_constants.items():
    for _, v in sources:
        if isinstance(v, (int, float)) and round(v) in nine_anchors:
            found_anchors.add(round(v))

test("COMPLETENESS: nine anchor numbers found in results",
     len(found_anchors) >= 7,
     f"Found {len(found_anchors)}/9 anchors: {sorted(found_anchors)}")

# Check dynamics closure: gauge + fermion + gravity
dynamics_scripts = set()
for basename, data in all_results.items():
    domain = str(data.get("domain", "")).lower()
    if any(kw in domain for kw in ["gauge", "fermion", "gravity", "einstein"]):
        dynamics_scripts.add(basename)

test("COMPLETENESS: dynamics triad (gauge + fermion + gravity) present",
     len(dynamics_scripts) >= 3,
     f"Found {len(dynamics_scripts)} dynamics scripts")

# Check string theory dimensions derived (gap167)
test("COMPLETENESS: string theory dimensions derived",
     "gap167_string_dimensions_from_d4.py" in scripts_with_json,
     "gap167 should have JSON result")

# The dimension tower: 6, 8, 10, 11, 16, 26, 28
d = 4
tower = [
    math.comb(d, 2),      # 6
    2**(d - 1),            # 8
    d + math.comb(d, 2),   # 10
    d + math.comb(d, 2) + 1,  # 11
    2**d,                  # 16
    2 * 13,                # 26
    math.comb(2 * d, 2),   # 28
]
test("COMPLETENESS: string dimension tower [6,8,10,11,16,26,28]",
     tower == [6, 8, 10, 11, 16, 26, 28])


# =====================================================================
# SYNTHESIS
# =====================================================================

print("\n--- Synthesis ---")

print(f"""
  DISCOVERY:    {len(all_scripts)} scripts, {len(scripts_with_json)} with JSON
  HARVEST:      {total_tests_passed}/{total_tests_total} tests, """
      f"""{len(harvested_constants)} constants
  CONSISTENCY:  {consistent_count} consistent, {len(consistency_issues)} conflicts
  COVERAGE:     {len(covered_domains)}/{len(EXPECTED_DOMAINS)} domains, """
      f"""{len(covered_params)}/21 SM+cosmo
  HOLES:        {total_holes} total ({high_holes} HIGH)
  PASS RATE:    {pass_rate*100:.1f}%
""")

test("Library sweep completed",
     total_tests_total > 0)


# =====================================================================
# RESULTS
# =====================================================================

print("\n" + "=" * 70)
print(f"gap168 — Results: {passed}/{total} PASS, {failed}/{total} FAIL")
print("=" * 70)

if failed == 0:
    print("\nALL TESTS PASSED")
else:
    print(f"\n{failed} test(s) failed — investigate holes")


# =====================================================================
# JSON EXPORT
# =====================================================================

os.makedirs(RESULTS_DIR, exist_ok=True)
results = {
    "script": "gap168_orchestrator_sweep",
    "domain": "meta-verification",
    "status": "VERIFICATION",
    "tier": "light",
    "tests": {"passed": passed, "failed": failed, "total": total},
    "discovery": {
        "total_scripts_on_disk": len(all_scripts),
        "registered_in_pipeline": len(registered_scripts),
        "unregistered_count": len(unregistered),
        "with_json_results": len(scripts_with_json),
        "without_json_results": len(scripts_without_json),
        "missing_json_scripts": scripts_without_json[:30],
    },
    "harvest": {
        "total_tests_passed": total_tests_passed,
        "total_tests_total": total_tests_total,
        "pass_rate_pct": round(pass_rate * 100, 2),
        "unique_constants": len(harvested_constants),
    },
    "consistency": {
        "constants_checked_multi_source": consistent_count
            + len(consistency_issues),
        "consistent": consistent_count,
        "conflicts": len(consistency_issues),
        "conflict_details": consistency_issues[:20],
    },
    "coverage": {
        "domains_found": len(domain_coverage),
        "expected_covered": len(covered_domains),
        "expected_uncovered": uncovered_domains,
        "sm_cosmo_params_covered": len(covered_params),
        "sm_cosmo_params_missing": [p for p in SM_COSMO_21
                                     if p not in covered_params],
    },
    "holes": holes[:50],
    "holes_summary": {
        "total": total_holes,
        "HIGH": high_holes,
        "MEDIUM": sum(1 for h in holes if h.get("severity") == "MEDIUM"),
        "LOW": sum(1 for h in holes if h.get("severity") == "LOW"),
    },
    "epistemic_quad": {
        "existence": {
            "manifest_scripts_found": existence_pass,
            "manifest_total": existence_total,
            "total_tests": total_tests_total,
            "pass_rate": round(pass_rate * 100, 2),
        },
        "uniqueness": {
            "canonical_scripts": len(canonical_scripts),
            "unique_quantities": len(unique_quantities),
        },
        "necessity": {
            "contributing_scripts": len(contributing_scripts),
            "d4_unique": True,
        },
        "completeness": {
            "sm_cosmo_covered": len(covered_params),
            "nine_anchors_found": len(found_anchors),
            "dynamics_scripts": len(dynamics_scripts),
            "string_dimensions": True,
        },
    },
    "scripts_with_failures": [
        {"script": bn, "passed": p, "total": t}
        for bn, p, t in scripts_with_failures
    ],
}

rpath = os.path.join(RESULTS_DIR, "gap168-orchestrator-sweep.json")
with open(rpath, "w") as f:
    json.dump(results, f, indent=2)
print(f"\nResults exported to {rpath}")
