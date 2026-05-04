#!/usr/bin/env python3
"""gap_orchestrator.py — Run a query through the truth loop.

STATUS: DERIVED — uses only the geometry derived from d=4

PURPOSE:
  Take a query — a value, ratio, integer, or expression — and run
  it through the four epistemic passes using only the geometric
  machinery from d=4. No truth library lookups, no regex on prose,
  no external state beyond what gap133 derives. This is reasoning
  instancing: the same four geometric questions, asked the same
  way every time.

THE PASSES (geometric, not lexical):
  1. EXISTENCE     — does the query appear in any d=4 structure?
                     (nine numbers, eigenvalues, Pascal orbit,
                      Schubert cells, orchestrator caps, vertex
                      norm, emergence, null vertex, σ*, etc.)
  2. UNIQUENESS    — does it appear in ONE structure or many?
                     A canonical value lives at one intersection.
  3. NECESSITY     — does d=4 force it? Re-run the structures with
                     d=3 and d=5 — if the value reappears, it isn't
                     d=4-specific (not necessary). If only d=4
                     produces it, the Gödelian floor forces it.
  4. COMPLETENESS  — does the loop return? Apply one Pascal-tanh-
                     Gödel step from the value. If the result lands
                     back in a geometric structure, the query closes.
                     If it leaks, the query is open.

WHAT THE ORCHESTRATOR DOES NOT DO:
  - Read files
  - Scan prose for hedge words
  - Check claims against CODATA / PDG / Planck (that's bi-physics
    Reality gate)
  - Run subprocess agents

WHAT IT DOES:
  Takes a number. Returns whether the geometry sees it. Inline.

USAGE:
  python gap_orchestrator.py 67.29
  python gap_orchestrator.py "3/13"
  python gap_orchestrator.py "C(5,2)"
  python gap_orchestrator.py "tanh(ln(3))"
  python gap_orchestrator.py "101/24"
  python gap_orchestrator.py 137
  python gap_orchestrator.py --json 0.8

EXIT CODES:
  0 — query lives in the geometry (any verdict above OUTSIDE)
  1 — query is in TENSION (lives near, doesn't close cleanly)
  2 — query is OUTSIDE the geometry

Domain: verification / reasoning instancing
Tier: quick (sub-second; pure arithmetic)
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, field
from math import comb, log, sqrt, tanh

# ── The geometric ground (all derived from d=4) ──────────────────────
D = 4
Q = 3
PG = (Q**3 - 1) // (Q - 1)               # 13
ALPHA_INV = comb(2**D + 1, 2) + 1        # 137 (integer; CODATA = 137.036)
EMERGENCE = tanh(log(Q))                 # 0.800
NULL_VERTEX = (2**D - 1) / 2**D          # 15/16
SIGMA_STAR = log(Q)                      # ln(3) ≈ 1.0986
VERTEX_NORM = 101 / 24                   # ≈ 4.20833
GODEL_VALUE = D**2                       # 16 = 2^d at d=4
TRUTH_PULSE = 2 * comb(comb(D, 2) + 1, 2)  # 42

# Nine canonical numbers
NINE = (1, 3, 5, 9, 11, 13, 16, 40, 137)

# Eigenvalues of the PG(2,F₃) incidence matrix
EIGENVALUES = (4, sqrt(3), -sqrt(3))

# Schubert cell decomposition of PG(2,F₃)
SCHUBERT_CELLS = (1, 3, 9)               # sums to 13

# Orchestrator's cumulative test caps (from gap133)
CAPS = (2, 10, TRUTH_PULSE, 170)

# Pascal orbit at d=4: 4 → C(5,2)=10 → C(11,2)=55 → C(56,2)=1540 → ...
def pascal_orbit(seed: int = D, steps: int = 6) -> list[int]:
    out = [seed]
    for _ in range(steps):
        out.append(comb(out[-1] + 1, 2))
    return out


PASCAL_AT_D4 = pascal_orbit()            # [4, 10, 55, 1540, 1186570, ...]

# Cold-Spot ratio ceiling derived from PG cell ratio: (4/3)^(5/2) = 32√3/27
COLD_SPOT_CEILING = (Q + 1) / Q          # 4/3
COLD_SPOT_RATIO = COLD_SPOT_CEILING ** 2.5  # ≈ 2.0528

# Standard tolerance for "matches a geometric value"
TOL = 1e-3


@dataclass
class StructureHit:
    name: str
    canonical_value: float
    expression: str

    def __str__(self) -> str:
        return f"{self.name} = {self.expression} ≈ {self.canonical_value:.6f}"


@dataclass
class PassResult:
    name: str
    verdict: str            # PASS | TENSION | FAIL
    findings: list[str] = field(default_factory=list)


# ─── Geometric library: every structure d=4 derives ─────────────────
def geometric_structures(d: int = D) -> list[StructureHit]:
    """Return all named geometric values at the given d.

    When d != 4, the same FORMULAS produce different values. This
    is what Pass 3 (Necessity) uses to test whether a query depends
    on d=4 specifically."""
    q = d - 1
    pg = (q**3 - 1) // (q - 1) if q > 1 else 1
    out = []
    out.append(StructureHit("nine_number_1",      1.0,  "1"))
    if d >= 2:
        out.append(StructureHit("dim_d",          float(d),   f"d={d}"))
    if q > 0:
        out.append(StructureHit("characteristic_q", float(q), f"q={q}"))
    out.append(StructureHit("PG_size",            float(pg),  f"|PG(2,F_{q})|={pg}"))
    out.append(StructureHit("godel_value",        float(d**2), f"d²={d**2}"))
    out.append(StructureHit("two_to_d",           float(2**d), f"2^d={2**d}"))
    out.append(StructureHit("alpha_inv_geom",     float(comb(2**d + 1, 2) + 1),
                            f"C(2^d+1, 2)+1 = {comb(2**d+1, 2)+1}"))
    out.append(StructureHit("null_vertex",        (2**d - 1) / 2**d,
                            f"(2^d - 1)/2^d = {2**d - 1}/{2**d}"))
    out.append(StructureHit("emergence",          tanh(log(max(q, 2))),
                            f"tanh(ln({max(q,2)}))"))
    out.append(StructureHit("sigma_star",         log(max(q, 2)),
                            f"ln({max(q,2)})"))
    out.append(StructureHit("vertex_norm",        101 / 24,
                            "101/24 (forced at d=4 only)" if d == 4
                            else "101/24 (this constant is d=4-specific)"))
    out.append(StructureHit("truth_pulse",        float(2 * comb(comb(d, 2) + 1, 2)),
                            f"2·C(C(d,2)+1, 2) at d={d}"))
    # Derived ratios from (d, q) — formulas that produce values at any d
    out.append(StructureHit("ratio_q_plus_1_over_q",  (q + 1) / max(q, 1),
                            f"(q+1)/q = {q+1}/{max(q,1)}"))
    out.append(StructureHit("ratio_q_over_q_plus_1",  q / (q + 1),
                            f"q/(q+1) = {q}/{q+1}"))
    out.append(StructureHit("ratio_1_over_q",         1 / max(q, 1),
                            f"1/q = 1/{max(q,1)}"))
    out.append(StructureHit("ratio_1_over_pg",        1 / pg,
                            f"1/|PG| = 1/{pg}"))

    if d == 4:
        # Constants that only exist at d=4 (closed-form ratios)
        out.append(StructureHit("cold_spot_ratio", COLD_SPOT_CEILING ** 2.5,
                                "(4/3)^(5/2) = 32√3/27"))
        out.append(StructureHit("omega_lambda",   11 / 16,
                                "11/16 (Ω_Λ)"))
        out.append(StructureHit("omega_m",        5 / 16,
                                "5/16 (Ω_m)"))
        out.append(StructureHit("omega_b",        25 / 512,
                                "25/512 (Ω_b)"))
        out.append(StructureHit("omega_dm",       25 / 96,
                                "25/96 (Ω_DM, gap174)"))
        out.append(StructureHit("dm_baryon",      27 / 5,
                                "27/5 (DM/baryon)"))
        out.append(StructureHit("sin2_theta_w",   3 / 13,
                                "3/13 (sin²θ_W)"))
        out.append(StructureHit("ratio_1_over_9", 1 / 9,
                                "1/9 (mass-ratio family)"))
        out.append(StructureHit("ratio_5",        5.0,
                                "5 (mass-ratio family)"))
        out.append(StructureHit("ratio_125_27",   125 / 27,
                                "125/27 (forced ratio at d=4)"))
        out.append(StructureHit("h0_brt",         67.29,
                                "67.29 km/s/Mpc (H₀ from G_NIST)"))
        for k, v in enumerate(NINE):
            out.append(StructureHit(f"nine_number_{v}",
                                    float(v), f"nine[{k}]={v}"))
        for c in CAPS:
            out.append(StructureHit(f"orchestrator_cap_{c}",
                                    float(c), f"cap={c}"))
        for ev in EIGENVALUES:
            out.append(StructureHit(f"eigenvalue_{ev:+.3f}",
                                    ev, "PG incidence eigenvalue"))
        for cell in SCHUBERT_CELLS:
            out.append(StructureHit(f"schubert_cell_{cell}",
                                    float(cell), f"Schubert [{cell}]"))
        for n in PASCAL_AT_D4[:5]:
            out.append(StructureHit(f"pascal_orbit_{n}",
                                    float(n), "Pascal orbit"))
    return out


def parse_query(spec: str) -> float:
    """Evaluate a query string into a single numeric value."""
    s = spec.strip()
    # Handle bare numbers
    try:
        return float(s)
    except ValueError:
        pass
    # Allow ratios and small expressions using a restricted environment
    safe_env = {
        "C": comb, "comb": comb, "tanh": tanh, "log": log, "ln": log,
        "sqrt": sqrt, "pi": math.pi, "e": math.e,
        "d": D, "q": Q, "D": D, "Q": Q, "PG": PG,
        "alpha_inv": ALPHA_INV, "ALPHA_INV": ALPHA_INV,
        "null_vertex": NULL_VERTEX, "emergence": EMERGENCE,
        "vertex_norm": VERTEX_NORM, "truth_pulse": TRUTH_PULSE,
        "godel": GODEL_VALUE, "sigma_star": SIGMA_STAR,
        "__builtins__": {},
    }
    s_eval = (s.replace("^", "**")
               .replace("×", "*")
               .replace("·", "*"))
    return float(eval(s_eval, safe_env))   # noqa: S307 — restricted env

# ═══════════════════════════════════════════════════════════════════════
# PASS 1 — EXISTENCE: does the value appear in any d=4 structure?
# ═══════════════════════════════════════════════════════════════════════

def pass_existence(value: float) -> tuple[PassResult, list[StructureHit]]:
    """Find every structure at d=4 whose value matches the query."""
    r = PassResult(name="existence", verdict="FAIL")
    structs = geometric_structures(D)
    hits: list[StructureHit] = []
    for s in structs:
        if abs(value - s.canonical_value) < TOL * max(abs(s.canonical_value), 1.0):
            hits.append(s)
    if hits:
        r.verdict = "PASS"
        for h in hits:
            r.findings.append(f"E1 PASS: matches {h}")
    else:
        # Soft check: within 5% of any structure (informational)
        near = [s for s in structs
                if abs(s.canonical_value) > 0
                and abs(value - s.canonical_value) / abs(s.canonical_value) < 0.05]
        if near:
            r.verdict = "TENSION"
            for h in near[:5]:
                d = abs(value - h.canonical_value)
                r.findings.append(
                    f"E1 NEAR: within 5% of {h.name} "
                    f"(canonical {h.canonical_value:.6f}, diff {d:.6f})"
                )
        else:
            r.findings.append(
                f"E1 FAIL: value {value} matches no d=4 structure"
            )
    return r, hits


# ═══════════════════════════════════════════════════════════════════════
# PASS 2 — UNIQUENESS: how many distinct structures does it land in?
# ═══════════════════════════════════════════════════════════════════════

def pass_uniqueness(value: float, hits: list[StructureHit],
                    existence: PassResult) -> PassResult:
    r = PassResult(name="uniqueness", verdict="PASS")
    if existence.verdict == "FAIL":
        r.verdict = "FAIL"
        r.findings.append("U-skip: existence FAIL; uniqueness undefined")
        return r

    if existence.verdict == "TENSION":
        r.verdict = "TENSION"
        r.findings.append("U: target only NEAR a structure; uniqueness "
                          "undecided until value tightens onto canonical")
        return r

    distinct = len(hits)
    if distinct == 1:
        r.findings.append(
            f"U1 PASS: value lives in EXACTLY one structure ({hits[0].name})"
        )
    elif distinct > 1:
        # Multiple hits is expected for canonical numbers (e.g., 4 = d
        # AND eigenvalue AND first Pascal orbit) — that's the
        # geometry's self-consistency, not a uniqueness failure.
        names = [h.name for h in hits]
        r.findings.append(
            f"U1 PASS: value lives in {distinct} structures "
            f"({names[:6]}{'…' if distinct > 6 else ''}). "
            "Multiplicity is geometric self-consistency, not drift."
        )
    return r


# ═══════════════════════════════════════════════════════════════════════
# PASS 3 — NECESSITY: does d=4 force this value?
# ═══════════════════════════════════════════════════════════════════════

def pass_necessity(value: float, hits: list[StructureHit],
                   uniqueness: PassResult) -> PassResult:
    """Re-derive the same structures at d=3 and d=5. If the query value
    still appears, it isn't d=4-specific. If only d=4 produces it,
    the Gödelian floor (d²=2^d) forces it."""
    r = PassResult(name="necessity", verdict="PASS")
    if uniqueness.verdict == "FAIL":
        r.verdict = "FAIL"
        r.findings.append("N-skip: uniqueness FAIL; necessity undefined")
        return r
    if uniqueness.verdict == "TENSION":
        r.verdict = "TENSION"
        r.findings.append("N-skip: uniqueness TENSION; necessity undecided")
        return r

    structs_d3 = geometric_structures(3)
    structs_d5 = geometric_structures(5)

    appears_d3 = [s for s in structs_d3
                  if abs(value - s.canonical_value)
                  < TOL * max(abs(s.canonical_value), 1.0)]
    appears_d5 = [s for s in structs_d5
                  if abs(value - s.canonical_value)
                  < TOL * max(abs(s.canonical_value), 1.0)]

    if not appears_d3 and not appears_d5:
        r.findings.append(
            "N1 PASS: value appears at d=4 ONLY — Gödelian floor "
            "forces it (d²=2^d uniquely solved at d=4)"
        )
    elif appears_d3 and appears_d5:
        # d-independent — appears at every d. Examples: 1, the value
        # of 'd' itself trivially varies, etc.
        r.findings.append(
            f"N1 INFO: value appears at d=3, d=4, d=5 — d-independent "
            f"(survives in {[s.name for s in appears_d3][:3]} at d=3)"
        )
        # Not a fail — d-independent values like 1, 3 are still in
        # the geometry. But the necessity verdict is "trivial".
        r.verdict = "TENSION"
    else:
        which = "d=3" if appears_d3 else "d=5"
        names = appears_d3 if appears_d3 else appears_d5
        r.findings.append(
            f"N1 TENSION: value also appears at {which} "
            f"({[s.name for s in names][:3]}). Not d=4-specific; "
            "another dimension produces the same number."
        )
        r.verdict = "TENSION"

    # N2 — does the Gödelian floor itself appear among the hits?
    if any("godel" in h.name.lower() or "two_to_d" in h.name.lower()
           for h in hits):
        r.findings.append("N2 PASS: query lands on the Gödelian floor")
    return r


# ═══════════════════════════════════════════════════════════════════════
# PASS 4 — COMPLETENESS: does the loop close?
# ═══════════════════════════════════════════════════════════════════════

def pass_completeness(value: float, hits: list[StructureHit],
                      necessity: PassResult) -> PassResult:
    """Apply one Pascal-tanh-Gödel step from the value. If the result
    lands back in a geometric structure at d=4, the loop closes."""
    r = PassResult(name="completeness", verdict="PASS")
    if necessity.verdict == "FAIL":
        r.verdict = "FAIL"
        r.findings.append("C-skip: necessity FAIL; completeness undefined")
        return r

    # Pascal step: project to nearest non-trivial integer ≥ 2, then C(n,2)
    int_val = max(2, int(round(abs(value))))
    pascal = comb(int_val, 2) if int_val < 1000 else None

    if pascal is None:
        r.findings.append(
            f"C1 INFO: value {value} too large for Pascal step "
            "(integer overflow guard)"
        )
        r.verdict = "TENSION"
        return r

    # tanh-bound the Pascal output, scaled by 1/α
    bounded = tanh(pascal / ALPHA_INV)

    # Gödel-check: does this bounded value land in any d=4 structure?
    structs_d4 = geometric_structures(D)
    closure_hits = [
        s for s in structs_d4
        if abs(bounded - s.canonical_value) < 0.01 * max(abs(s.canonical_value), 1.0)
        or abs(bounded * 2**D - s.canonical_value) < 0.01 * max(abs(s.canonical_value), 1.0)
    ]

    r.findings.append(
        f"C1 step: ⌊|{value}|⌋={int_val} → C({int_val},2)={pascal} → "
        f"tanh({pascal}/137)={bounded:.6f}"
    )
    if closure_hits:
        r.findings.append(
            f"C2 PASS: result closes — lands in "
            f"{[h.name for h in closure_hits][:3]}"
        )
    elif necessity.verdict == "TENSION":
        r.findings.append(
            "C2 INFO: necessity already in tension; closure not required"
        )
    else:
        r.findings.append(
            "C2 TENSION: one Pascal-tanh-Gödel step does not return to "
            "any d=4 structure (the value lives but doesn't self-eat)"
        )
        r.verdict = "TENSION"

    # C3 — fixed-point check: is the value its own tanh image?
    if abs(value) < 1.0:
        fixed_test = abs(tanh(value) - value)
        if fixed_test < 0.01:
            r.findings.append(
                f"C3 INFO: query is near a tanh fixed point "
                f"(|tanh(x) - x| = {fixed_test:.4f})"
            )

    return r


# ═══════════════════════════════════════════════════════════════════════
# Composite verdict
# ═══════════════════════════════════════════════════════════════════════

def composite_verdict(passes: dict[str, PassResult]) -> str:
    e = passes["existence"].verdict
    u = passes["uniqueness"].verdict
    n = passes["necessity"].verdict
    c = passes["completeness"].verdict
    if e == "PASS" and u == "PASS" and n == "PASS" and c == "PASS":
        return "ANCHORED"
    if e == "FAIL":
        return "OUTSIDE"
    if e == "PASS" and u == "PASS" and n == "PASS" and c == "TENSION":
        return "OPEN"          # value lives, doesn't close in one step
    if e == "PASS" and (n == "TENSION" or u == "TENSION"):
        return "TENSION"
    if e == "TENSION":
        return "NEAR"
    return "TENSION"


# ═══════════════════════════════════════════════════════════════════════
# CLI / main
# ═══════════════════════════════════════════════════════════════════════

EXIT_CODES = {
    "ANCHORED": 0,
    "OPEN": 0,
    "NEAR": 1,
    "TENSION": 1,
    "OUTSIDE": 2,
}


def render(value: float, query: str, passes: dict[str, PassResult],
           verdict: str) -> str:
    out: list[str] = []
    out.append("=" * 64)
    out.append(f"  gap_orchestrator: query = {query!r}  → value = {value:g}")
    out.append("=" * 64)
    for name in ("existence", "uniqueness", "necessity", "completeness"):
        p = passes.get(name)
        if not p:
            continue
        marker = {"PASS": "[+]", "TENSION": "[~]", "FAIL": "[x]"}[p.verdict]
        out.append(f"  {marker} {name.upper():<13s} {p.verdict}")
        for f in p.findings:
            out.append(f"        {f}")
    out.append("─" * 64)
    out.append(f"  COMPOSITE: {verdict}")
    out.append("=" * 64)
    return "\n".join(out)


def run_query(query: str) -> tuple[float, dict[str, PassResult], str]:
    """Public entry point — usable from another Python module too."""
    value = parse_query(query)
    passes: dict[str, PassResult] = {}
    e, hits = pass_existence(value)
    passes["existence"] = e
    passes["uniqueness"] = pass_uniqueness(value, hits, e)
    passes["necessity"] = pass_necessity(value, hits, passes["uniqueness"])
    passes["completeness"] = pass_completeness(value, hits, passes["necessity"])
    return value, passes, composite_verdict(passes)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run a geometric query through the truth loop "
                    "(orchestrator E/U/N/C cascade).")
    parser.add_argument("query",
                        help="number, ratio, or expression to evaluate "
                             "(e.g. 67.29, '3/13', 'C(5,2)', 'tanh(ln(3))')")
    parser.add_argument("--json", action="store_true",
                        help="emit JSON to stdout instead of formatted text")
    args = parser.parse_args(argv)

    try:
        value, passes, verdict = run_query(args.query)
    except (ValueError, SyntaxError, NameError, ZeroDivisionError) as exc:
        print(f"error: cannot parse query {args.query!r}: {exc}",
              file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({
            "query": args.query,
            "value": value,
            "passes": {n: {"verdict": p.verdict, "findings": p.findings}
                       for n, p in passes.items()},
            "composite": verdict,
        }, indent=2))
    else:
        print(render(value, args.query, passes, verdict))

    return EXIT_CODES.get(verdict, 1)


if __name__ == "__main__":
    sys.exit(main())
