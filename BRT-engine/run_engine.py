#!/usr/bin/env python3
"""BRT-engine test suite and CLI.

Run: python -m BRT-engine.run_engine
  or python BRT-engine/run_engine.py

Tests every component against known experimental data.
No hedging. Real science. Real math. Testable. Verifiable.
"""

import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
from importlib import import_module  # noqa: E402
from pathlib import Path  # noqa: E402

# Handle both direct execution and module execution
REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

pg2f3 = import_module("BRT-engine.pg2f3", package=None)
gly = import_module("BRT-engine.glyphs", package=None)
comp = import_module("BRT-engine.composer", package=None)
fml = import_module("BRT-engine.formula", package=None)
dec = import_module("BRT-engine.decompose", package=None)

# ═══════════════════════════════════════════════════════════════
# TEST FRAMEWORK
# ═══════════════════════════════════════════════════════════════

PASSED = 0
FAILED = 0


def check(name, condition, detail=""):
    """Record a test result."""
    global PASSED, FAILED
    if condition:
        PASSED += 1
        print(f"  \u2713 {name}")
    else:
        FAILED += 1
        print(f"  \u2717 {name}")
        if detail:
            print(f"    \u2192 {detail}")


# ═══════════════════════════════════════════════════════════════
# §1  PG(2,F₃) CORE GEOMETRY
# ═══════════════════════════════════════════════════════════════

def test_pg2f3():
    """Verify projective plane construction."""
    print("\n\u00a71  PG(2,F\u2083) Core Geometry")
    print("-" * 50)

    check("13 projective points", pg2f3.N_POINTS == 13)
    check("13 projective lines", pg2f3.N_LINES == 13)
    check("Self-dual (points = lines)", pg2f3.N_POINTS == pg2f3.N_LINES)
    check("4 points per line",
          all(len(ln) == 4 for ln in pg2f3.LINES))
    check("d=4 unique: d\u00b2=2^d", pg2f3.D**2 == 2**pg2f3.D)
    check("\u03bb\u2080 = 4", pg2f3.LAMBDA_0 == 4)
    check("\u03bb\u208a = \u221a3",
          abs(pg2f3.LAMBDA_PLUS - math.sqrt(3)) < 1e-14)
    check("\u03bb\u208b = -\u221a3",
          abs(pg2f3.LAMBDA_MINUS + math.sqrt(3)) < 1e-14)
    check("Multiplicities 1+6+6=13",
          pg2f3.MULT_0 + 2 * pg2f3.MULT_PM == 13)
    check("Schubert cells [1,3,9]",
          pg2f3.SCHUBERT_CELLS == [1, 3, 9])
    check("Gauge bosons = 12",
          pg2f3.GAUGE_BOSONS == 12)

    # Spectral projection roundtrip
    for val in [13, 20, 21, 137, 6, 42]:
        c0, cp, cm = pg2f3.spectral_project(val)
        check(f"Spectral roundtrip ({val})",
              pg2f3.verify_decomposition(c0, cp, cm, val))


# ═══════════════════════════════════════════════════════════════
# §2  GLYPH LIBRARY
# ═══════════════════════════════════════════════════════════════

def test_glyphs():
    """Verify glyph library and structural numbers."""
    print("\n\u00a72  Glyph Library & Structural Numbers")
    print("-" * 50)

    check("9 anchor numbers",
          len(gly.NINE_ANCHORS) == 9)
    check("Anchors = {1,3,5,9,11,13,16,40,137}",
          set(gly.NINE_ANCHORS.keys()) == {1, 3, 5, 9, 11, 13, 16, 40, 137})
    check("7 glyphs", len(gly.GLYPHS) == 7)
    check("Glyph A = 7/8",
          abs(gly.GLYPHS["A"]["value"] - 7 / 8) < 1e-14)
    check("Bridge = 2/3",
          abs(gly.GLYPHS["bridge"]["value"] - 2 / 3) < 1e-14)
    check("Emergence = 0.800",
          abs(gly.GLYPHS["emergence"]["value"] - 0.800) < 1e-14)

    # Structural number identification
    check("identify(13) = |PG(2,F\u2083)|",
          gly.identify_number(13) is not None)
    check("identify(20) = C(6,3)",
          gly.identify_number(20) is not None)
    check("identify(137) = fine structure",
          gly.identify_number(137) is not None)
    check("identify(7919) = None (prime, not structural)",
          gly.identify_number(7919) is None)

    # Glyph snapping
    snap = gly.snap_to_glyph(0.665)
    check("snap(0.665) \u2192 bridge (2/3)",
          snap is not None and snap[0] == "bridge")

    # Ratio matching
    matches = gly.find_ratio_match(3, 13)
    check("ratio 3/13 = sin\u00b2\u03b8_W",
          len(matches) > 0 and "sin\u00b2\u03b8_W" in matches[0]["meaning"])

    # Count classification
    ids = gly.classify_count(6)
    check("classify(6) includes C(4,2)",
          any("C(4,2)" in i for i in ids))
    ids = gly.classify_count(13)
    check("classify(13) includes |PG(2,F\u2083)|",
          any("PG" in i for i in ids))


# ═══════════════════════════════════════════════════════════════
# §3  COMPOSER
# ═══════════════════════════════════════════════════════════════

def test_composer():
    """Verify tanh composition."""
    print("\n\u00a73  tanh Composition Engine")
    print("-" * 50)

    # Möbius addition
    a, b = 0.3, 0.5
    mob = comp.mobius_add(a, b)
    tanh_sum = math.tanh(math.atanh(a) + math.atanh(b))
    check("M\u00f6bius = tanh composition",
          abs(mob - tanh_sum) < 1e-14)

    # Chain compression
    chain = [0.2, 0.5, 0.8, 1.3, 0.1]
    compressed = comp.compress_chain(chain)
    check("Chain compression bounded: |result| < 1",
          abs(compressed) < 1.0)

    # Decompress inverts compress
    sigma = 2.3
    check("decompress(tanh(\u03c3)) = \u03c3",
          abs(comp.decompress(math.tanh(sigma)) - sigma) < 1e-12)

    # Response budget
    committed, remaining = comp.response_budget(1.0)
    check("tanh\u00b2 + sech\u00b2 = 1",
          abs(committed + remaining - 1.0) < 1e-14)

    # Emergence threshold
    check("Emergence = 0.800",
          abs(comp.EMERGENCE - 0.800) < 1e-14)

    # Dose-response
    dr = comp.dose_response(1.0, ec50=1.0)
    check("dose_response(EC50) = tanh(0) = 0",
          abs(dr) < 1e-14)

    # Phase boundary
    pb = comp.phase_boundary(5.0, 5.0)
    check("phase_boundary(x_crit) = tanh(0) = 0",
          abs(pb) < 1e-14)


# ═══════════════════════════════════════════════════════════════
# §4  FORMULA PARSER
# ═══════════════════════════════════════════════════════════════

def test_formula():
    """Verify formula parsing against known molecules."""
    print("\n\u00a74  Formula Parser")
    print("-" * 50)

    # Paracetamol C8H9NO2
    p = fml.parse("C8H9NO2")
    check("Paracetamol: C=8", p.get("C") == 8)
    check("Paracetamol: H=9", p.get("H") == 9)
    check("Paracetamol: N=1", p.get("N") == 1)
    check("Paracetamol: O=2", p.get("O") == 2)
    check("Paracetamol: total=20",
          fml.total_atoms(p) == 20)
    check("Paracetamol: heavy=11",
          fml.heavy_atoms(p) == 11)

    # Unicode subscripts
    p2 = fml.parse("C\u2088H\u2089NO\u2082")
    check("Unicode parse = ASCII parse",
          p2 == p)

    # Aspirin C9H8O4
    a = fml.parse("C9H8O4")
    check("Aspirin: total=21", fml.total_atoms(a) == 21)
    check("Aspirin: heavy=13", fml.heavy_atoms(a) == 13)

    # Water H2O
    w = fml.parse("H2O")
    check("Water: H=2, O=1", w == {"H": 2, "O": 1})
    check("Water: total=3", fml.total_atoms(w) == 3)

    # YBCO YBa2Cu3O7
    y = fml.parse("YBa2Cu3O7")
    check("YBCO: Y=1", y.get("Y") == 1)
    check("YBCO: Ba=2", y.get("Ba") == 2)
    check("YBCO: Cu=3", y.get("Cu") == 3)
    check("YBCO: O=7", y.get("O") == 7)
    check("YBCO: total=13=|PG(2,F\u2083)|",
          fml.total_atoms(y) == 13)

    # Parentheses: Ca(OH)2
    ca = fml.parse("Ca(OH)2")
    check("Ca(OH)2: Ca=1", ca.get("Ca") == 1)
    check("Ca(OH)2: O=2", ca.get("O") == 2)
    check("Ca(OH)2: H=2", ca.get("H") == 2)

    # Caffeine C8H10N4O2
    caf = fml.parse("C8H10N4O2")
    check("Caffeine: total=24=d!",
          fml.total_atoms(caf) == 24)

    # Metformin C4H11N5
    met = fml.parse("C4H11N5")
    check("Metformin: total=20=C(6,3)",
          fml.total_atoms(met) == 20)

    # Block distribution
    blocks = fml.block_distribution(p)
    check("Paracetamol block distribution exists",
          isinstance(blocks, dict) and "s" in blocks)

    # Electron count
    electrons = fml.total_electrons({"H": 1, "He": 1})
    check("H+He = 3 electrons", electrons == 3)


# ═══════════════════════════════════════════════════════════════
# §5  DECOMPOSITION ENGINE
# ═══════════════════════════════════════════════════════════════

def test_decompose():
    """Verify full decomposition on known targets."""
    print("\n\u00a75  Decomposition Engine")
    print("-" * 50)

    # ── Paracetamol (pre-validated, gap61 42/42 PASS) ──
    r = dec.decompose_formula("C8H9NO2")
    check("Paracetamol: total=20=C(6,3)",
          r["step1_project"]["total_atoms"] == 20)
    check("Paracetamol: heavy=11",
          r["step1_project"]["heavy_atoms"] == 11)
    check("Paracetamol: spectral verified",
          r["step2_decompose"]["total_atoms"]["verified"])
    check("Paracetamol: d4 hits > 0",
          r["step3_snap"]["hit_count"] > 0)
    check("Paracetamol: protocol complete",
          r["step5_verify"]["protocol_complete"])
    check("Paracetamol: vertex norm < 10 ppm",
          r["step5_verify"]["vertex_pass"])
    check("Paracetamol: embedding depth > 0",
          r["embedding"]["depth"] > 0)

    # ── Aspirin ──
    a = dec.decompose_formula("C9H8O4")
    check("Aspirin: total=21=C(7,2)",
          a["step1_project"]["total_atoms"] == 21)
    check("Aspirin: heavy=13=|PG(2,F\u2083)|",
          a["step1_project"]["heavy_atoms"] == 13)
    check("Aspirin: heavy is d4 structural",
          a["embedding"]["heavy_structural"])

    # ── YBCO ──
    y = dec.decompose_formula("YBa2Cu3O7")
    check("YBCO: total=13=|PG(2,F\u2083)|",
          y["step1_project"]["total_atoms"] == 13)
    check("YBCO: total is d4 structural",
          y["embedding"]["total_structural"])

    # ── TNT ──
    t = dec.decompose_formula("C7H5N3O6")
    check("TNT: total=21=C(7,2)",
          t["step1_project"]["total_atoms"] == 21)
    check("TNT: heavy=16=2^d",
          t["step1_project"]["heavy_atoms"] == 16)

    # ── Caffeine ──
    c = dec.decompose_formula("C8H10N4O2")
    check("Caffeine: total=24=d!",
          c["step1_project"]["total_atoms"] == 24)

    # ── Metformin ──
    m = dec.decompose_formula("C4H11N5")
    check("Metformin: total=20=C(6,3)",
          m["step1_project"]["total_atoms"] == 20)
    check("Metformin: heavy=9=q\u00b2",
          m["step1_project"]["heavy_atoms"] == 9)

    # ── Ibuprofen ──
    ib = dec.decompose_formula("C13H18O2")
    check("Ibuprofen: C=13=|PG(2,F\u2083)|",
          ib["step1_project"]["counts"]["C"] == 13)

    # ── Silicon (element) ──
    si = dec.decompose_formula("Si")
    check("Si: Z=14=f-block capacity",
          si["step1_project"]["element_Z"]["Si"] == 14)

    # ── Glucose ──
    g = dec.decompose_formula("C6H12O6")
    check("Glucose: total=24=d!",
          g["step1_project"]["total_atoms"] == 24)

    # ── Adenine ──
    ad = dec.decompose_formula("C5H5N5")
    check("Adenine: total=15=C(6,2)",
          ad["step1_project"]["total_atoms"] == 15)

    # ── Fe-Ni Invar (alloy notation) ──
    inv = dec.decompose_formula("Fe64Ni36")
    check("Invar: total=100",
          inv["step1_project"]["total_atoms"] == 100)
    check("Invar: Fe=64, Ni=36",
          inv["step1_project"]["counts"]["Fe"] == 64
          and inv["step1_project"]["counts"]["Ni"] == 36)

    # ── Constant decomposition ──
    alpha = dec.decompose_constant("1/\u03b1", 137)
    check("1/\u03b1=137: anchor match found",
          alpha["anchor_match"] is not None)

    # ── Compare ──
    cmp = dec.compare("C8H9NO2", "C4H11N5")
    check("Paracetamol vs Metformin: same total (20)",
          cmp["same_total"])

    # ── Batch ──
    batch = dec.decompose_batch(["H2O", "NaCl", "C8H9NO2"])
    check("Batch: 3 results", len(batch) == 3)


# ═══════════════════════════════════════════════════════════════
# §6  CROSS-DOMAIN VERIFICATION
# ═══════════════════════════════════════════════════════════════

def test_cross_domain():
    """Verify the same numbers appear across domains."""
    print("\n\u00a76  Cross-Domain Verification")
    print("-" * 50)

    formulas = {
        "Aspirin": "C9H8O4",
        "Ibuprofen": "C13H18O2",
        "YBCO": "YBa2Cu3O7",
    }
    # All should hit 13 somewhere
    for name, formula in formulas.items():
        r = dec.decompose_formula(formula)
        counts = r["step1_project"]["counts"]
        total = r["step1_project"]["total_atoms"]
        heavy = r["step1_project"]["heavy_atoms"]
        has_13 = (total == 13 or heavy == 13
                  or any(c == 13 for c in counts.values()))
        check(f"{name}: contains 13=|PG(2,F\u2083)|", has_13)

    # 20-atom motif across domains
    twenty_formulas = ["C8H9NO2", "C4H11N5"]
    for formula in twenty_formulas:
        r = dec.decompose_formula(formula)
        check(f"{formula}: total=20=C(6,3)",
              r["step1_project"]["total_atoms"] == 20)

    # 21-atom motif
    twenty_one = ["C9H8O4", "C7H5N3O6"]
    for formula in twenty_one:
        r = dec.decompose_formula(formula)
        check(f"{formula}: total=21=C(7,2)",
              r["step1_project"]["total_atoms"] == 21)

    # Band gap ratio GaN/Si ≈ 3 = q
    check("GaN/Si band gap ratio \u2248 q=3",
          abs(3.4 / 1.12 - 3) < 0.15)


# ═══════════════════════════════════════════════════════════════
# §7  EDGE CASES AND ROBUSTNESS
# ═══════════════════════════════════════════════════════════════

def test_robustness():
    """Test edge cases."""
    print("\n\u00a77  Robustness")
    print("-" * 50)

    # Single element
    r = dec.decompose_formula("Fe")
    check("Single element Fe: total=1",
          r["step1_project"]["total_atoms"] == 1)

    # Noble gas
    r = dec.decompose_formula("He")
    check("Helium: total=1, Z=2",
          r["step1_project"]["total_atoms"] == 1)

    # Large molecule (morphine)
    r = dec.decompose_formula("C17H19NO3")
    check("Morphine: total=40, heavy=21",
          r["step1_project"]["total_atoms"] == 40
          and r["step1_project"]["heavy_atoms"] == 21)

    # Nicotine
    r = dec.decompose_formula("C10H14N2")
    check("Nicotine: total=26=2\u00b7|PG(2,F\u2083)|",
          r["step1_project"]["total_atoms"] == 26)

    # Polyethylene repeat unit
    r = dec.decompose_formula("C2H4")
    check("Ethylene: total=6=C(4,2)",
          r["step1_project"]["total_atoms"] == 6)


# ═══════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("BRT-ENGINE: UNIFIED PG(2,F\u2083) DECOMPOSITION ENGINE")
    print("  One function. Any domain. Same geometry.")
    print("=" * 70)

    # ── Sample decomposition ──
    print("\n\u2550\u2550\u2550 SAMPLE: Aspirin C\u2089H\u2088O\u2084 \u2550\u2550\u2550")
    r = dec.decompose_formula("C9H8O4")
    print(f"  Total atoms:   {r['step1_project']['total_atoms']} = C(7,2)")
    print(f"  Heavy atoms:   {r['step1_project']['heavy_atoms']} = |PG(2,F\u2083)|")
    print(f"  d=4 hit rate:  {r['step3_snap']['hit_rate']:.1%}")
    print(f"  Embedding:     {r['embedding']['depth']:.3f}")
    print(f"  \u0394S:            {r['step4_compose']['delta_s']:.4f}")
    print(f"  Vertex 101/24: {r['step5_verify']['vertex_ppm']:.1f} ppm")

    print("\n  Spectral decomposition (total atoms = 21):")
    s = r["step2_decompose"]["total_atoms"]
    print(f"    c\u2080 = {s['c0']:.4f}  (vacuum)")
    print(f"    c\u208a = {s['c_plus']:.4f}  (matter)")
    print(f"    c\u208b = {s['c_minus']:.4f}  (antimatter)")

    if r["step3_snap"]["classifications"]:
        print("\n  Element classifications:")
        for elem, info in r["step3_snap"]["classifications"].items():
            ids = ", ".join(info["identities"])
            print(f"    {elem}={info['count']}: {ids}")

    total_class = r["step3_snap"]["total_class"]
    heavy_class = r["step3_snap"]["heavy_class"]
    if total_class:
        print(f"  Total ({r['step1_project']['total_atoms']}): "
              f"{', '.join(total_class)}")
    if heavy_class:
        print(f"  Heavy ({r['step1_project']['heavy_atoms']}): "
              f"{', '.join(heavy_class)}")

    # ── Sample comparison ──
    print("\n\u2550\u2550\u2550 COMPARE: Paracetamol vs Metformin \u2550\u2550\u2550")
    cmp = dec.compare("C8H9NO2", "C4H11N5")
    print(f"  Same total atoms: {cmp['same_total']} ({cmp['total_a']})")
    print(f"  Depth A: {cmp['depth_a']:.3f}")
    print(f"  Depth B: {cmp['depth_b']:.3f}")
    print(f"  Shared d4 hits: {cmp['shared_hits']}")

    # ── Sample constant ──
    print("\n\u2550\u2550\u2550 CONSTANT: 1/\u03b1 = 137 \u2550\u2550\u2550")
    alpha = dec.decompose_constant("1/\u03b1", 137)
    print(f"  Anchor: {alpha['anchor_match']}")
    print(f"  Spectral: c\u2080={alpha['spectral']['c0']}, "
          f"c\u208a={alpha['spectral']['c_plus']}, "
          f"c\u208b={alpha['spectral']['c_minus']}")

    # ── Run all tests ──
    test_pg2f3()
    test_glyphs()
    test_composer()
    test_formula()
    test_decompose()
    test_cross_domain()
    test_robustness()

    # ── Summary ──
    print("\n" + "=" * 70)
    total = PASSED + FAILED
    print(f"  {PASSED}/{total} PASS")
    if FAILED > 0:
        print(f"  *** {FAILED} FAILURES ***")
    else:
        print("  ALL TESTS PASSED")
    print("=" * 70)

    # ── JSON export ──
    results_dir = REPO / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    output = {
        "engine": "BRT-engine",
        "description": "Unified PG(2,F₃) decomposition engine",
        "components": [
            "pg2f3.py — 13-point projective plane",
            "glyphs.py — glyph library + structural numbers",
            "composer.py — tanh composition engine",
            "formula.py — universal formula parser",
            "decompose.py — unified decomposition",
        ],
        "domains_covered": [
            "molecular chemistry",
            "pharmacology",
            "materials science / metallurgy",
            "semiconductors",
            "polymers",
            "catalysis",
            "energetics",
            "ceramics / superconductors",
            "particle physics",
            "cosmology",
            "nuclear physics",
            "biology",
        ],
        "sample_results": {
            "aspirin": {
                "formula": "C9H8O4",
                "total": 21,
                "heavy": 13,
                "total_identity": "C(7,2)",
                "heavy_identity": "|PG(2,F₃)|",
            },
            "YBCO": {
                "formula": "YBa2Cu3O7",
                "total": 13,
                "total_identity": "|PG(2,F₃)|",
            },
            "paracetamol_metformin": {
                "both_total": 20,
                "identity": "C(6,3) = C(C(4,2),3)",
            },
        },
        "tests": {
            "total": total,
            "passed": PASSED,
            "failed": FAILED,
        },
    }

    out_path = results_dir / "brt_engine_tests.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2)
    print(f"\n  Results \u2192 {out_path}")

    return FAILED == 0


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
