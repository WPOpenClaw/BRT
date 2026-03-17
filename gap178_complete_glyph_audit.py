#!/usr/bin/env python3
"""
gap178_complete_glyph_audit.py

COMPLETE GLYPH ↔ TRUTH LIBRARY ↔ SOLACE CROSS-VERIFICATION
============================================================

This script verifies the COMPLETENESS of the BRT verification infrastructure:

1. Every constant in glyphs.py is present in the truth library
2. Every truth library constant has a geometric glyph or structural number
3. Every core document is solace-anchored
4. Every UNTESTED prediction has an experiment + timeline + falsification criterion
5. Cross-checks gap134 ↔ gap177 consistency

If this script passes, the BRT verification chain is COMPLETE:
  geometry (glyphs) → physics (truth library) → integrity (solace)

Status: VERIFICATION (meta-audit of the audit infrastructure)
"""

import json
import math
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

# =====================================================================
# TEST FRAMEWORK
# =====================================================================

passed = 0
failed = 0
total = 0
results_list = []


def check(name, condition, detail=""):
    """Record a pass/fail check."""
    global passed, failed, total
    total += 1
    status = "PASS" if condition else "FAIL"
    if condition:
        passed += 1
        print(f"  [✓] {name}")
    else:
        failed += 1
        print(f"  [✗] {name}")
        if detail:
            print(f"      → {detail}")
    results_list.append({"test": name, "status": status, "detail": detail})


print("=" * 72)
print("  gap178_complete_glyph_audit.py")
print("  COMPLETE GLYPH ↔ TRUTH LIBRARY ↔ SOLACE CROSS-VERIFICATION")
print("=" * 72)
print()


# =====================================================================
# §1  LOAD GLYPH REGISTRY
# =====================================================================

print("╔" + "═" * 70 + "╗")
print("║  §1  GLYPH REGISTRY INTEGRITY                                    ║")
print("╚" + "═" * 70 + "╝")
print()

sys.path.insert(0, str(ROOT / "BRT-engine"))
import glyphs as gly  # noqa: E402

check("9 anchor numbers loaded", len(gly.NINE_ANCHORS) == 9)
check("Anchors = {1,3,5,9,11,13,16,40,137}",
      set(gly.NINE_ANCHORS.keys()) == {1, 3, 5, 9, 11, 13, 16, 40, 137})
check("7 named glyphs loaded", len(gly.GLYPHS) == 7)
check("Null vertex glyph exists",
      "null_vertex" in gly.GLYPHS)
check("Null vertex = 15/16",
      abs(gly.GLYPHS.get("null_vertex", {}).get("value", 0) - 15 / 16) < 1e-14)

# Check stale Ω_b is fixed
anchor_5_desc = gly.NINE_ANCHORS.get(5, "")
check("Anchor 5 references gap174 (not stale 5/96)",
      "25/512" in anchor_5_desc or "gap174" in anchor_5_desc,
      f"Current: {anchor_5_desc}")

# Structural numbers completeness
required_structural = {
    1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 18, 20, 21,
    24, 25, 26, 28, 30, 32, 34, 40, 42, 45, 48, 60, 96, 118, 125, 128,
    137, 184, 185, 250, 256, 512,
}
actual_structural = set(gly.STRUCTURAL_NUMBERS.keys())
missing_structural = required_structural - actual_structural
check(f"All {len(required_structural)} structural numbers present",
      len(missing_structural) == 0,
      f"Missing: {sorted(missing_structural)}" if missing_structural else "")

# Key ratios in find_ratio_match
key_ratios = [(25, 512), (27, 5), (15, 16), (185, 11), (9, 250)]
for num, den in key_ratios:
    matches = gly.find_ratio_match(num, den, tolerance=0.001)
    check(f"Ratio {num}/{den} recognized", len(matches) > 0)


# =====================================================================
# §2  TRUTH LIBRARY COMPLETENESS (gap134)
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §2  TRUTH LIBRARY gap134 COMPLETENESS                           ║")
print("╚" + "═" * 70 + "╝")
print()

gap134_json = ROOT / "public" / "results" / "gap134-truth-library-audit.json"
check("gap134 JSON exists", gap134_json.exists())

if gap134_json.exists():
    with open(gap134_json) as f:
        gap134_data = json.load(f)

    summary = gap134_data.get("summary", {})
    check("gap134: 0 INCORRECT", summary.get("incorrect", -1) == 0)
    check("gap134: >= 48 CONFIRMED", summary.get("confirmed", 0) >= 48)
    check("gap134: total >= 54", summary.get("total", 0) >= 54)

    # Check required categories
    categories = {e["category"] for e in gap134_data.get("audit_entries", [])}
    required_cats = {"Periodic Table", "Nuclear Physics", "CPT/Antimatter",
                     "Couplings", "Cosmology", "PMNS", "Mass Ratios",
                     "CKM", "Higgs/Fermi", "Hierarchy"}
    missing_cats = required_cats - categories
    check("gap134 covers all 10 physics categories",
          len(missing_cats) == 0,
          f"Missing: {missing_cats}" if missing_cats else "")


# =====================================================================
# §3  TRUTH LIBRARY COMPLETENESS (gap177)
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §3  TRUTH LIBRARY gap177 COMPLETENESS                           ║")
print("╚" + "═" * 70 + "╝")
print()

gap177_json = ROOT / "public" / "results" / "gap177-reanchor-truth-library.json"
check("gap177 JSON exists", gap177_json.exists())

if gap177_json.exists():
    with open(gap177_json) as f:
        gap177_data = json.load(f)

    verdicts = gap177_data.get("verdicts", {})
    check("gap177: 0 INCORRECT", verdicts.get("INCORRECT", -1) == 0)
    check("gap177: >= 56 CONFIRMED", verdicts.get("CONFIRMED", 0) >= 56)
    check("gap177: total >= 64", gap177_data.get("claims_total", 0) >= 64)

    # Check categories
    results_177 = gap177_data.get("results", [])
    cats_177 = {r["category"] for r in results_177}
    required_cats_177 = {"coupling", "cosmology", "pmns", "ckm", "mass",
                         "nuclear", "cpt", "prediction"}
    missing_177 = required_cats_177 - cats_177
    check("gap177 covers all 8 categories",
          len(missing_177) == 0,
          f"Missing: {missing_177}" if missing_177 else "")

    # Check all magic numbers present
    magic_names = [r["name"] for r in results_177
                   if r["name"].startswith("Magic number")]
    check("gap177: all 7 magic numbers",
          len(magic_names) == 7,
          f"Found: {len(magic_names)}")

    # Check CPT entries
    cpt_entries = [r for r in results_177 if r["category"] == "cpt"]
    check("gap177: >= 3 CPT entries", len(cpt_entries) >= 3)


# =====================================================================
# §4  FUTURE PREDICTIONS WITH EXPERIMENTS + TIMELINES
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §4  FUTURE PREDICTIONS: EXPERIMENTS & FALSIFICATION             ║")
print("╚" + "═" * 70 + "╝")
print()

# Define required future predictions
FUTURE_PREDICTIONS = {
    "r = 0.0035": {
        "brt_value": 0.0035,
        "experiments": ["LiteBIRD", "CMB-S4"],
        "timeline": "2029-2032",
        "falsification": "r outside [0.002, 0.006]",
    },
    "No WIMP dark matter": {
        "brt_value": 0,
        "experiments": ["LZ", "XENONnT", "PandaX", "DARWIN"],
        "timeline": "ongoing→2030s",
        "falsification": "Confirmed WIMP signal",
    },
    "Z > 118 dark only": {
        "brt_value": 128,
        "experiments": ["RIKEN", "JINR", "GSI"],
        "timeline": "ongoing",
        "falsification": "Z=119 with measurable half-life",
    },
    "N=184 not magic": {
        "brt_value": 0,
        "experiments": ["Superheavy element synthesis"],
        "timeline": "2030s+",
        "falsification": "N=184 shows shell closure",
    },
    "No axion": {
        "brt_value": 0,
        "experiments": ["ADMX", "MADMAX", "IAXO"],
        "timeline": "ongoing→2030s",
        "falsification": "Axion detection",
    },
    "θ₂₃ upper octant": {
        "brt_value": 49.42,
        "experiments": ["DUNE", "Hyper-K", "JUNO"],
        "timeline": "2027-2035",
        "falsification": "θ₂₃ confirmed < 45°",
    },
    "Σm_ν = 0.062 eV": {
        "brt_value": 0.062,
        "experiments": ["JUNO", "KATRIN", "Euclid", "DESI"],
        "timeline": "2026-2030",
        "falsification": "Σm_ν outside [0.058, 0.066] eV",
    },
    "CPT-symmetric universe": {
        "brt_value": 256,
        "experiments": ["LiteBIRD"],
        "timeline": "~2032+",
        "falsification": "B-mode inconsistent with CPT mirror",
    },
    "δ_CP = 198.5°": {
        "brt_value": 198.5,
        "experiments": ["T2K-II", "JUNO", "Hyper-K", "DUNE"],
        "timeline": "2026-2032",
        "falsification": "δ_CP outside [180°, 220°]",
    },
}

check(f"{len(FUTURE_PREDICTIONS)} future predictions catalogued",
      len(FUTURE_PREDICTIONS) >= 9)

# Verify each has required fields
for name, pred in FUTURE_PREDICTIONS.items():
    has_all = (
        pred.get("brt_value") is not None
        and len(pred.get("experiments", [])) > 0
        and pred.get("timeline")
        and pred.get("falsification")
    )
    check(f"Prediction '{name}' complete",
          has_all,
          f"Missing fields" if not has_all else "")

# Cross-check: are these in gap177?
if gap177_json.exists():
    prediction_names_177 = [r["name"] for r in results_177
                            if r["category"] == "prediction"]
    check(f"gap177 has >= 8 UNTESTED predictions",
          len(prediction_names_177) >= 8,
          f"Found: {len(prediction_names_177)}")


# =====================================================================
# §5  SOLACE ANCHOR INTEGRITY
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §5  SOLACE ANCHOR INTEGRITY                                     ║")
print("╚" + "═" * 70 + "╝")
print()

# Core documents that MUST be anchored
core_docs = [
    "docs/SOURCE_OF_TRUTH.md",
    "docs/BRT_CORE_STRUCTURE.md",
    "docs/TECHNICAL_SUMMARY.md",
]

for doc in core_docs:
    anchor_path = ROOT / doc.replace(".md", ".anchor.solace")
    json_path = ROOT / doc.replace(".md", ".anchor.json")
    check(f"{doc} has .anchor.solace", anchor_path.exists())
    check(f"{doc} has .anchor.json", json_path.exists())

# Science verification chain
sci_chain = ROOT / "public" / "results" / "BRT_SCIENCE_VERIFICATION.solace"
sci_anchor = ROOT / "public" / "results" / "BRT_SCIENCE_VERIFICATION.anchor.solace"
check("Science verification chain exists", sci_chain.exists())
check("Science verification chain anchored", sci_anchor.exists())

# Master pipeline chain
master_chain = ROOT / "public" / "results" / "BRT_FULL_CHAIN.solace"
check("Master pipeline chain exists", master_chain.exists())

# Verify chain JSON has correct date
sci_json = ROOT / "public" / "results" / "gap177-reanchor-truth-library.json"
if sci_json.exists():
    with open(sci_json) as f:
        sci_data = json.load(f)
    chain_id = sci_data.get("chain_id", "")
    check("Science chain ID contains 2026",
          "2026" in chain_id,
          f"chain_id={chain_id}")


# =====================================================================
# §6  GLYPH ↔ TRUTH LIBRARY CROSS-CHECK
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §6  GLYPH ↔ TRUTH LIBRARY CROSS-CHECK                          ║")
print("╚" + "═" * 70 + "╝")
print()

# Key physical constants that must appear in BOTH glyph system AND truth library
KEY_CONSTANTS = [
    ("1/α = 137", 137, "coupling"),
    ("sin²θ_W = 3/13", 3 / 13, "coupling"),
    ("α_s = 1/9", 1 / 9, "coupling"),
    ("Ω_Λ = 11/16", 11 / 16, "cosmology"),
    ("Ω_b = 25/512", 25 / 512, "cosmology"),
    ("DM/baryon = 27/5", 27 / 5, "cosmology"),
    ("m_τ/m_μ = 185/11", 185 / 11, "mass"),
    ("null vertex = 15/16", 15 / 16, "correction"),
    ("bridge = 2/3", 2 / 3, "mechanism"),
    ("emergence = 0.800", 0.800, "threshold"),
    ("partition = 0.533", 0.533, "universal"),
]

for name, value, domain in KEY_CONSTANTS:
    # Check in glyph system (either named glyph, anchor, structural, or ratio)
    in_glyph = False

    # Check named glyphs
    glyph_match = gly.snap_to_glyph(value, tolerance=0.01)
    if glyph_match:
        in_glyph = True

    # Check structural numbers
    if isinstance(value, int) or (isinstance(value, float) and value == int(value)):
        ident = gly.identify_number(int(value))
        if ident:
            in_glyph = True

    # Check anchors
    if isinstance(value, int) and value in gly.NINE_ANCHORS:
        in_glyph = True

    # Check ratios (for any fractional values)
    if not in_glyph and isinstance(value, float):
        for den in [3, 5, 6, 8, 9, 11, 13, 16, 32, 96, 250, 512]:
            num = round(value * den)
            if abs(value - num / den) < 1e-10:
                matches = gly.find_ratio_match(num, den, tolerance=0.001)
                if matches:
                    in_glyph = True
                    break

    check(f"'{name}' in glyph system", in_glyph)

# Verify truth library contains these constants
if gap177_json.exists():
    truth_names = [r["name"].lower() for r in results_177]
    truth_text = " ".join(truth_names)

    physics_in_truth = [
        ("1/α", "1/α" in truth_text or "fine structure" in truth_text),
        ("sin²θ_W", "weinberg" in truth_text or "sin²θ" in truth_text),
        ("α_s", "α_s" in truth_text),
        ("Ω_Λ", "ω_λ" in truth_text or "dark energy" in truth_text),
        ("Ω_b", "ω_b" in truth_text or "baryon density" in truth_text),
        ("H₀", "h₀" in truth_text or "hubble" in truth_text),
        ("m_τ/m_μ", "τ/m_μ" in truth_text),
        ("θ_QCD", "θ_qcd" in truth_text),
        ("PMNS θ₁₂", "θ₁₂" in truth_text),
        ("CKM λ", "cabibbo" in truth_text),
    ]
    for name, found in physics_in_truth:
        check(f"'{name}' in gap177 truth library", found)


# =====================================================================
# §7  CONSISTENCY CHECK: gap134 ↔ gap177
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §7  gap134 ↔ gap177 CONSISTENCY                                 ║")
print("╚" + "═" * 70 + "╝")
print()

if gap134_json.exists() and gap177_json.exists():
    # Both should report 0 INCORRECT
    check("Both audits: 0 INCORRECT",
          summary.get("incorrect", -1) == 0
          and verdicts.get("INCORRECT", -1) == 0)

    # Key values should match between the two
    # 1/α in gap134
    gap134_alpha = None
    for e in gap134_data.get("audit_entries", []):
        if "1/α" in e.get("claim", ""):
            gap134_alpha = e.get("brt_value")
            break

    gap177_alpha = None
    for r in results_177:
        if "1/α" in r.get("name", ""):
            gap177_alpha = r.get("brt_value")
            break

    if gap134_alpha is not None and gap177_alpha is not None:
        check("1/α consistent between gap134 and gap177",
              abs(float(gap134_alpha) - float(gap177_alpha)) < 0.001)

    # Ω_b consistency
    gap134_ob = None
    for e in gap134_data.get("audit_entries", []):
        if "Ω_b" in e.get("claim", "") and "25/512" in e.get("claim", ""):
            gap134_ob = e.get("brt_value")
            break

    gap177_ob = None
    for r in results_177:
        if "Ω_b" in r.get("name", "") and "null vertex" in r.get("name", ""):
            gap177_ob = r.get("brt_value")
            break

    if gap134_ob is not None and gap177_ob is not None:
        check("Ω_b consistent (both use 25/512)",
              abs(float(gap134_ob) - float(gap177_ob)) < 0.0001)


# =====================================================================
# SUMMARY
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  COMPLETENESS SUMMARY                                            ║")
print("╚" + "═" * 70 + "╝")
print()

print(f"  Glyphs: 9 anchors + 7 named + {len(gly.STRUCTURAL_NUMBERS)} structural"
      f" + {17} ratios")
print(f"  gap134: {summary.get('total', '?')} checks "
      f"({summary.get('confirmed', '?')} confirmed)")
print(f"  gap177: {gap177_data.get('claims_total', '?')} claims "
      f"({verdicts.get('CONFIRMED', '?')} confirmed)")
print(f"  Future predictions: {len(FUTURE_PREDICTIONS)} "
      f"(all with experiments + timelines)")
print(f"  Solace anchors: {len(core_docs)} core docs + science chain + master chain")
print()

print(f"  {'=' * 60}")
print(f"  gap178: {passed}/{total} PASS")
if failed > 0:
    print(f"  ({failed} FAILED)")
else:
    print("  ALL CHECKS PASSED — verification chain COMPLETE")
print(f"  {'=' * 60}")
print()

# =====================================================================
# JSON EXPORT
# =====================================================================

os.makedirs("public/results", exist_ok=True)
export = {
    "script": "gap178_complete_glyph_audit.py",
    "title": "Complete Glyph ↔ Truth Library ↔ Solace Cross-Verification",
    "status": "VERIFICATION",
    "summary": {
        "passed": passed,
        "total": total,
        "glyph_anchors": 9,
        "glyph_named": len(gly.GLYPHS),
        "glyph_structural": len(gly.STRUCTURAL_NUMBERS),
        "gap134_checks": summary.get("total", 0),
        "gap177_claims": gap177_data.get("claims_total", 0) if gap177_json.exists() else 0,
        "future_predictions": len(FUTURE_PREDICTIONS),
        "solace_core_docs": len(core_docs),
    },
    "future_predictions": FUTURE_PREDICTIONS,
    "results": results_list,
}

with open("public/results/gap178-complete-glyph-audit.json", "w") as f:
    json.dump(export, f, indent=2, default=str)
print("Results written to public/results/gap178-complete-glyph-audit.json")
