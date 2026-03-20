#!/usr/bin/env python3
"""
International Law Domain Absorption
=====================================
Anchors structural invariants of international law: treaty counts,
hierarchy weights, composition rules, and known legal relationships.
Tests whether Möbius composition (tanh addition law) correctly models
legal norm interaction: contradictions should produce bound violations,
hierarchy should be preserved under composition.

This is the SMALLEST legal corpus — ~50 core documents — making it
the ideal first test of BRT geometry applied to law.

Sources:
  - UN Charter (1945), 111 articles
  - Vienna Convention on the Law of Treaties (1969), 85 articles
  - Geneva Conventions I-IV (1949), 429 articles total
  - Rome Statute of the ICC (1998), 128 articles
  - Universal Declaration of Human Rights (1948), 30 articles
  - UNESCO World Heritage Convention (1972), 38 articles
  - ICJ Statute, 70 articles

Structural numbers tested against d=4 geometry.

Usage:
    python scripts/absorb_international_law.py
"""

import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scripts.solace import SolaceChain

ROOT = Path(__file__).resolve().parent.parent

# ═══════════════════════════════════════════════════════════════════════
# d=4 structural constants
# ═══════════════════════════════════════════════════════════════════════

D = 4
Q = 3  # F₃ field order


def mobius_add(a, b):
    """Bounded composition: (a+b)/(1+ab). The tanh addition law."""
    return (a + b) / (1 + a * b)


# ═══════════════════════════════════════════════════════════════════════
# Anchored legal structural invariants
# ═══════════════════════════════════════════════════════════════════════

ANCHORS = {
    # Treaty article counts (public, verifiable)
    "UN_Charter_articles": 111,
    "VCLT_articles": 85,
    "Geneva_Conventions_count": 4,
    "Geneva_total_articles": 429,
    "Rome_Statute_articles": 128,
    "UDHR_articles": 30,
    "UNESCO_WHC_articles": 38,
    "ICJ_Statute_articles": 70,
    "ICCPR_articles": 53,
    "ICESCR_articles": 31,
    "Genocide_Convention_articles": 19,
    "Refugee_Convention_articles": 46,

    # UN structural numbers
    "UN_member_states": 193,
    "SC_total_members": 15,
    "SC_permanent_members": 5,
    "SC_votes_required": 9,
    "ICJ_judges": 15,

    # Hierarchy (Art. 38(1) ICJ Statute + jus cogens doctrine)
    "sources_of_law_count": 4,  # treaties, custom, general principles, judicial
    "jus_cogens_derogable": False,  # non-derogable by definition

    # Temporal anchors
    "UN_Charter_year": 1945,
    "Geneva_Conventions_year": 1949,
    "VCLT_year": 1969,
    "Rome_Statute_year": 1998,
    "Rome_Statute_entry_force_year": 2002,
    "Rome_Statute_ratifications_required": 60,
    "ICC_current_parties": 124,
}

# ═══════════════════════════════════════════════════════════════════════
# Norm hierarchy encoding: each level → weight in (-1, 1)
# ═══════════════════════════════════════════════════════════════════════

HIERARCHY = {
    "jus_cogens":       0.95,   # Peremptory (genocide, torture, slavery prohibitions)
    "un_charter":       0.85,   # Art. 103 supremacy clause
    "treaty":           0.70,   # Multilateral treaties in force
    "custom":           0.55,   # Customary international law
    "general_principle": 0.40,  # General principles (Art. 38(1)(c))
    "judicial_decision": 0.25,  # ICJ decisions, advisory opinions
    "doctrine":         0.10,   # Publicists' teachings (Art. 38(1)(d))
}

# ═══════════════════════════════════════════════════════════════════════
# Known legal compositions (verifiable by any international lawyer)
# ═══════════════════════════════════════════════════════════════════════

COMPOSITIONS = [
    {
        "name": "Art 2(4) ⊕ Art 51: force prohibition + self-defence",
        "a": -0.85,  # Art 2(4): restrictive (prohibits force)
        "b": 0.70,   # Art 51: permissive (self-defence exception)
        "expected_sign": -1,  # Net: still restrictive
        "description": "Prohibition of force with self-defence exception",
    },
    {
        "name": "Art 51 ⊕ Ch VII: self-defence + SC authorization",
        "a": 0.70,   # Self-defence
        "b": 0.85,   # Chapter VII (SC authorization)
        "expected_sign": 1,  # Net: permissive (but bounded)
        "description": "Combined authority approaches but cannot exceed bound",
    },
    {
        "name": "Jus cogens ⊕ contradicting treaty: perfect cancellation",
        "a": -0.95,  # Jus cogens prohibition
        "b": 0.95,   # Treaty purporting to authorize the same act
        "expected_sign": 0,  # Cancellation — treaty void
        "description": "Art. 53 VCLT: treaty contradicting jus cogens is void",
    },
    {
        "name": "Treaty ⊕ custom: lex specialis",
        "a": 0.70,   # Treaty provision (specific)
        "b": -0.55,  # Custom (general, contradicting)
        "expected_sign": 1,  # Treaty prevails (lex specialis)
        "description": "Specific treaty overrides general custom",
    },
    {
        "name": "Two permissive treaties: bounded above",
        "a": 0.70,   # Treaty 1
        "b": 0.70,   # Treaty 2
        "expected_sign": 1,  # Positive but < 1
        "description": "Cumulative permissions still bounded by jus cogens ceiling",
    },
    {
        "name": "Two restrictive treaties: bounded below",
        "a": -0.70,  # Treaty 1 (prohibits X)
        "b": -0.70,  # Treaty 2 (prohibits Y)
        "expected_sign": -1,  # Negative but > -1
        "description": "Cumulative restrictions still bounded — absolute prohibition impossible",
    },
    {
        "name": "SC veto structure: 1 permanent vs 9 non-permanent",
        "a": -0.95,  # P5 veto (blocks)
        "b": 0.85,   # 9 affirmative votes
        "expected_sign": -1,  # Veto wins
        "description": "Single P5 veto overrides non-permanent majority",
    },
]


# ═══════════════════════════════════════════════════════════════════════
# Structural number checks against d=4 geometry
# ═══════════════════════════════════════════════════════════════════════

def check_structural_numbers():
    """Test whether key legal numbers match d=4 structural predictions."""
    checks = []

    def check(name, legal_value, geometric_value, formula):
        match = (legal_value == geometric_value)
        detail = f"{legal_value} vs {geometric_value} ({formula})"
        checks.append({
            "name": name, "legal": legal_value, "geometric": geometric_value,
            "formula": formula, "passed": match, "detail": detail,
        })

    # SC permanent members = simplex vertices
    check("SC permanent members = d+1",
          ANCHORS["SC_permanent_members"], D + 1, "d+1 = 5")

    # SC votes required = q² = |Cell₂|
    check("SC votes required = q²",
          ANCHORS["SC_votes_required"], Q**2, "q² = 9")

    # ICJ judges = C(6,2)
    check("ICJ judges = C(6,2)",
          ANCHORS["ICJ_judges"], math.comb(6, 2), "C(6,2) = 15")

    # SC total = C(6,2) = ICJ judges (same structure!)
    check("SC total members = C(6,2)",
          ANCHORS["SC_total_members"], math.comb(6, 2), "C(6,2) = 15")

    # Geneva Conventions count = d
    check("Geneva Conventions = d",
          ANCHORS["Geneva_Conventions_count"], D, "d = 4")

    # Rome Statute articles = 2^(2d-1) = extended periodic table
    check("Rome Statute articles = 2^(2d-1)",
          ANCHORS["Rome_Statute_articles"], 2**(2 * D - 1), "2^(2d-1) = 128")

    # UDHR articles = 2(2^d - 1) = 2×15 = 30
    check("UDHR articles = 2(2^d - 1)",
          ANCHORS["UDHR_articles"], 2 * (2**D - 1), "2(2^d - 1) = 30")

    # Sources of law (Art. 38) = d
    check("Sources of international law = d",
          ANCHORS["sources_of_law_count"], D, "d = 4")

    # Ratifications required for Rome Statute = C(5,2) × C(4,2)
    check("Rome Statute ratifications = C(5,2)×C(4,2)",
          ANCHORS["Rome_Statute_ratifications_required"],
          math.comb(5, 2) * math.comb(4, 2), "C(5,2)×C(4,2) = 60")

    return checks


# ═══════════════════════════════════════════════════════════════════════
# Composition tests
# ═══════════════════════════════════════════════════════════════════════

def test_compositions():
    """Verify Möbius composition preserves legal semantics."""
    checks = []

    for comp in COMPOSITIONS:
        a, b = comp["a"], comp["b"]
        result = mobius_add(a, b)

        # Check boundedness: |result| < 1
        bounded = abs(result) < 1.0

        # Check sign matches expected legal outcome
        if comp["expected_sign"] == 0:
            sign_ok = abs(result) < 0.05  # Near zero
        elif comp["expected_sign"] > 0:
            sign_ok = result > 0
        else:
            sign_ok = result < 0

        passed = bounded and sign_ok
        detail = (f"({a:+.2f} ⊕ {b:+.2f}) = {result:+.4f}, "
                  f"bounded={bounded}, sign_correct={sign_ok}")

        checks.append({
            "name": comp["name"],
            "a": a, "b": b, "result": result,
            "bounded": bounded, "sign_correct": sign_ok,
            "passed": passed, "detail": detail,
            "description": comp["description"],
        })

    return checks


# ═══════════════════════════════════════════════════════════════════════
# Hierarchy preservation test
# ═══════════════════════════════════════════════════════════════════════

def test_hierarchy_preservation():
    """Verify that the norm hierarchy is preserved under composition.

    Key property: composing a higher norm with any lower norm
    should produce a result dominated by the higher norm's sign.
    """
    checks = []
    levels = list(HIERARCHY.items())

    for i in range(len(levels) - 1):
        higher_name, higher_weight = levels[i]
        lower_name, lower_weight = levels[i + 1]

        # Higher norm (restrictive) vs lower norm (permissive)
        result = mobius_add(-higher_weight, lower_weight)
        higher_wins = result < 0  # Higher's restriction dominates

        passed = higher_wins
        detail = (f"{higher_name}(-{higher_weight}) ⊕ "
                  f"{lower_name}(+{lower_weight}) = {result:+.4f}")

        checks.append({
            "name": f"{higher_name} dominates {lower_name}",
            "higher": higher_name, "lower": lower_name,
            "result": result, "passed": passed, "detail": detail,
        })

    return checks


# ═══════════════════════════════════════════════════════════════════════
# Veto structure test (null vertex analogy)
# ═══════════════════════════════════════════════════════════════════════

def test_veto_structure():
    """Test whether SC veto mirrors the null vertex exclusion (2^d-1)/2^d.

    In BRT: the null vertex (all-zero spin foam vertex) is excluded,
    giving factor (2^d-1)/2^d = 15/16.

    In the SC: 5 permanent members can veto, 10 non-permanent cannot.
    P5 fraction = 5/15 = 1/3 = 1/q. Non-P5 = 10/15 = 2/3 = (q-1)/q = bridge factor.
    """
    checks = []

    p5 = ANCHORS["SC_permanent_members"]
    total = ANCHORS["SC_total_members"]
    non_p5 = total - p5

    # P5 fraction = 1/q
    p5_frac = p5 / total
    expected_p5_frac = 1 / Q
    p5_match = abs(p5_frac - expected_p5_frac) < 0.01
    checks.append({
        "name": "P5 fraction = 1/q",
        "computed": p5_frac, "expected": expected_p5_frac,
        "passed": p5_match,
        "detail": f"{p5}/{total} = {p5_frac:.4f} vs 1/{Q} = {expected_p5_frac:.4f}",
    })

    # Non-P5 fraction = bridge factor (q-1)/q
    non_p5_frac = non_p5 / total
    bridge = (Q - 1) / Q
    bridge_match = abs(non_p5_frac - bridge) < 0.01
    checks.append({
        "name": "Non-P5 fraction = bridge factor (q-1)/q",
        "computed": non_p5_frac, "expected": bridge,
        "passed": bridge_match,
        "detail": f"{non_p5}/{total} = {non_p5_frac:.4f} vs {bridge:.4f}",
    })

    # Votes required / total = q²/C(6,2) = 9/15 = 3/5
    vote_frac = ANCHORS["SC_votes_required"] / total
    expected_vote_frac = Q**2 / math.comb(6, 2)
    vote_match = abs(vote_frac - expected_vote_frac) < 0.01
    checks.append({
        "name": "Vote threshold = q²/C(6,2)",
        "computed": vote_frac, "expected": expected_vote_frac,
        "passed": vote_match,
        "detail": f"{ANCHORS['SC_votes_required']}/{total} = {vote_frac:.4f} "
                  f"vs {Q}²/{math.comb(6, 2)} = {expected_vote_frac:.4f}",
    })

    return checks


# ═══════════════════════════════════════════════════════════════════════
# SOLACE chain
# ═══════════════════════════════════════════════════════════════════════

def build_chain(all_checks):
    chain = SolaceChain(chain_prefix="INTL-LAW-VERIFY")
    author_fields = {
        "AUTHOR": "Stu Art", "ORCID": "0009-0004-8489-0449",
        "ORCID_URI": "https://orcid.org/0009-0004-8489-0449",
        "AUTHOR_GITHUB": "WpOpenClaw",
    }

    for c in all_checks:
        fields = {
            "EVENT": "CLAIM_VERIFICATION",
            "CLAIM": c["name"],
            "STATUS": "PASS" if c["passed"] else "FAIL",
            "DETAIL": c["detail"],
        }
        fields.update(author_fields)
        safe_name = c["name"].replace(" ", "_").replace("/", "_")[:40]
        chain.add(f"law.{safe_name}.solace", fields)

    return chain


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    print("=" * 70)
    print("INTERNATIONAL LAW DOMAIN ABSORPTION")
    print("=" * 70)
    print("  Domain: Treaty structure, norm hierarchy, composition semantics")
    print("  Sources: UN Charter, VCLT, Geneva, Rome Statute, UDHR, UNESCO")
    print("  Model: Möbius addition a ⊕ b = (a+b)/(1+ab)")
    print("  Status: EXPLORATORY — first test of geometry→law mapping")
    print()

    # 1. Structural number checks
    print("─" * 70)
    print("STRUCTURAL NUMBERS vs d=4 GEOMETRY")
    print("─" * 70)
    struct_checks = check_structural_numbers()
    for c in struct_checks:
        status = "PASS" if c["passed"] else "FAIL"
        print(f"  [{status:4s}] {c['name']:<45s} {c['detail']}")

    # 2. Composition tests
    print()
    print("─" * 70)
    print("LEGAL COMPOSITION via MÖBIUS ADDITION")
    print("─" * 70)
    comp_checks = test_compositions()
    for c in comp_checks:
        status = "PASS" if c["passed"] else "FAIL"
        print(f"  [{status:4s}] {c['name']}")
        print(f"         {c['detail']}")
        print(f"         {c['description']}")

    # 3. Hierarchy preservation
    print()
    print("─" * 70)
    print("HIERARCHY PRESERVATION UNDER COMPOSITION")
    print("─" * 70)
    hier_checks = test_hierarchy_preservation()
    for c in hier_checks:
        status = "PASS" if c["passed"] else "FAIL"
        print(f"  [{status:4s}] {c['detail']}")

    # 4. Veto structure
    print()
    print("─" * 70)
    print("SECURITY COUNCIL VETO ↔ NULL VERTEX STRUCTURE")
    print("─" * 70)
    veto_checks = test_veto_structure()
    for c in veto_checks:
        status = "PASS" if c["passed"] else "FAIL"
        print(f"  [{status:4s}] {c['name']:<45s} {c['detail']}")

    # Aggregate
    all_checks = struct_checks + comp_checks + hier_checks + veto_checks
    n_pass = sum(1 for c in all_checks if c["passed"])
    n_total = len(all_checks)
    drift = 1.0 - n_pass / n_total

    print()
    print("─" * 70)
    print(f"  Result: {n_pass}/{n_total} checks passed")
    print(f"  DRIFT SCORE: {drift:.1%}")

    # Build SOLACE chain
    chain = build_chain(all_checks)
    valid, _ = chain.verify_all()
    print(f"  Chain: {chain.chain_id} ({len(chain.blocks)} blocks, "
          f"{'VALID' if valid else 'BROKEN'})")

    # Export JSON
    output = {
        "domain": "international_law",
        "status": "absorbed",
        "epistemic": "EXPLORATORY",
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "sources": [
            "UN Charter (1945)",
            "Vienna Convention on the Law of Treaties (1969)",
            "Geneva Conventions I-IV (1949)",
            "Rome Statute of the ICC (1998)",
            "Universal Declaration of Human Rights (1948)",
            "UNESCO World Heritage Convention (1972)",
        ],
        "composition_model": "mobius_add: (a+b)/(1+ab)",
        "anchors": ANCHORS,
        "structural_checks": struct_checks,
        "composition_checks": comp_checks,
        "hierarchy_checks": hier_checks,
        "veto_checks": veto_checks,
        "verification": {
            "checks_total": n_total,
            "checks_passed": n_pass,
            "drift_score": drift,
        },
        "chain": {
            "chain_id": chain.chain_id,
            "blocks": len(chain.blocks),
            "valid": valid,
        },
        "notes": [
            "EXPLORATORY: structural number matches are observations, not proofs",
            "Composition sign-correctness is a necessary condition, not sufficient",
            "Round-trip geometry→text→geometry test not yet implemented",
            "Requires independent legal expert verification of norm encodings",
        ],
    }

    out_dir = ROOT / "public" / "results"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "international_law_absorption.json"
    with open(out_path, "w") as f:
        json.dump(output, f, indent=2, default=str)

    chain_dir = ROOT / "results"
    chain_dir.mkdir(parents=True, exist_ok=True)
    chain.save(chain_dir / "international_law_verification")
    print(f"  Saved: {out_path}")

    print()
    print("=" * 70)
    if drift == 0 and valid:
        print("DOMAIN ABSORPTION: SUCCESS — drift-zero, chain valid")
    else:
        print(f"DOMAIN ABSORPTION: {n_pass}/{n_total} passed, "
              f"drift {drift:.1%}")
    print("=" * 70)

    return 0 if (drift == 0 and valid) else 1


if __name__ == "__main__":
    sys.exit(main())
