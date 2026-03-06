#!/usr/bin/env python3
"""
Export Truth Library — Aggregates all 25 absorption JSONs and the cross-domain
recheck into a single bundled JSON for the frontend.

Usage:
    python scripts/export_truth_library.py

Output:
    src/data/python-results/truth-library.json
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC_RESULTS = ROOT / "public" / "results"
OUTPUT = ROOT / "src" / "data" / "python-results" / "truth-library.json"

# Phase assignments for display grouping
PHASE_MAP = {
    "photosynthesis":       1,
    "semiconductor":        1,
    "enzyme_kinetics":      1,
    "atmosphere":           1,
    "cosmology":            1,
    "astrophysics":         2,
    "black_hole_thermo":    2,
    "particle_physics":     2,
    "nuclear_physics":      2,
    "atomic_stability":     2,
    "quantum_mechanics":    2,
    "classical_mechanics":  3,
    "electromagnetism":     3,
    "statistical_mechanics":3,
    "solid_state":          3,
    "optics":               3,
    "fluid_dynamics":       3,
    "physical_chemistry":   3,
    "organic_chemistry":    4,
    "molecular_biology":    4,
    "geology":              4,
    "oceanography":         4,
    "ecology":              4,
    "materials_science":    4,
    "electrical_engineering":4,
}

DISPLAY_NAMES = {
    "astrophysics": "Astrophysics",
    "atmosphere": "Atmosphere",
    "atomic_stability": "Atomic Stability",
    "black_hole_thermo": "Black Hole Thermodynamics",
    "classical_mechanics": "Classical Mechanics",
    "cosmology": "Cosmology",
    "ecology": "Ecology",
    "electrical_engineering": "Electrical Engineering",
    "electromagnetism": "Electromagnetism",
    "enzyme_kinetics": "Enzyme Kinetics",
    "fluid_dynamics": "Fluid Dynamics",
    "geology": "Geology",
    "materials_science": "Materials Science",
    "molecular_biology": "Molecular Biology",
    "nuclear_physics": "Nuclear Physics",
    "oceanography": "Oceanography",
    "optics": "Optics",
    "organic_chemistry": "Organic Chemistry",
    "particle_physics": "Particle Physics",
    "photosynthesis": "Photosynthesis",
    "physical_chemistry": "Physical Chemistry",
    "quantum_mechanics": "Quantum Mechanics",
    "semiconductor": "Semiconductors",
    "solid_state": "Solid State Physics",
    "statistical_mechanics": "Statistical Mechanics",
}


def main():
    domains = []
    total_anchors = 0
    total_checks = 0
    total_passed = 0

    absorption_files = sorted(PUBLIC_RESULTS.glob("*_absorption.json"))
    if not absorption_files:
        print("ERROR: No absorption files found in public/results/", file=sys.stderr)
        sys.exit(1)

    for path in absorption_files:
        with open(path) as f:
            data = json.load(f)

        domain_id = path.stem.replace("_absorption", "")
        name = DISPLAY_NAMES.get(domain_id, data.get("domain", domain_id))
        phase = PHASE_MAP.get(domain_id, 0)

        anchors_dict = data.get("anchors", {})
        _derived_dict = data.get("derived", {})
        verif = data.get("verification", {})

        n_anchors = len(anchors_dict)
        n_checks = verif.get("checks_total", 0)
        n_passed = verif.get("checks_passed", 0)

        total_anchors += n_anchors
        total_checks += n_checks
        total_passed += n_passed

        # Build anchor list with verification details
        anchor_list = []
        details = verif.get("details", [])
        for detail in details:
            anchor_list.append({
                "claim": detail.get("name", ""),
                "computed": detail.get("computed"),
                "expected": detail.get("expected"),
                "delta": detail.get("detail", ""),
                "status": "PASS" if detail.get("passed") else "FAIL",
            })

        domains.append({
            "id": domain_id,
            "name": name,
            "phase": phase,
            "anchorCount": n_anchors,
            "checks": n_checks,
            "passed": n_passed,
            "driftZero": n_checks == n_passed,
            "sources": data.get("sources", []),
            "anchors": anchor_list,
        })

    # Load cross-domain recheck
    xd_path = PUBLIC_RESULTS / "brt_cross_domain_recheck.json"
    cross_domain = None
    if xd_path.exists():
        with open(xd_path) as f:
            xd = json.load(f)
        cross_domain = {
            "level1": xd.get("level1_structural", {}),
            "level2": xd.get("level2_numerical", {}),
            "level3": xd.get("level3_universality", {}),
            "finding": xd.get("finding", ""),
            "brtParameters": xd.get("brt_parameters", {}),
        }

    output = {
        "domains": domains,
        "crossDomain": cross_domain,
        "summary": {
            "totalDomains": len(domains),
            "totalAnchors": total_anchors,
            "totalChecks": total_checks,
            "totalPassed": total_passed,
            "allDriftZero": total_checks == total_passed,
            "universalPatterns": {
                "exponentialDecay": 12,
                "powerLaws": 9,
                "conservationLaws": 11,
                "waveEquations": 8,
                "boundedResponse": 18,
            },
        },
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w") as f:
        json.dump(output, f, indent=2)

    print(f"Exported truth library: {len(domains)} domains, {total_anchors} anchors, {total_checks}/{total_passed} checks")
    print(f"Output: {OUTPUT}")


if __name__ == "__main__":
    main()
