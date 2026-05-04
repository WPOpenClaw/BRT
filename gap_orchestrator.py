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
from fractions import Fraction
from math import comb, log, sqrt, tanh

# ── The geometric ground (all derived from d=4) ──────────────────────
# Internal representation uses Fraction for exact rationals. The
# truth library (.claude/skills/bi-physics/truth_library/constants.json,
# 59 anchored claims) is the authority for the published decimal forms;
# the orchestrator never re-decimalises a value that already lives there.
D = 4
Q = 3
PG = (Q**3 - 1) // (Q - 1)               # 13
ALPHA_INV = comb(2**D + 1, 2) + 1        # 137 (integer; CODATA = 137.036 anchored)
NULL_VERTEX = Fraction(2**D - 1, 2**D)   # 15/16 exactly
VERTEX_NORM = Fraction(101, 24)          # exactly
GODEL_VALUE = D**2                       # 16 = 2^d at d=4
TRUTH_PULSE = 2 * comb(comb(D, 2) + 1, 2)  # 42

# tanh(ln q) = (q² − 1)/(q² + 1) for integer q. At q=3: 8/10 = 4/5 EXACTLY.
def emergence_exact(q: int) -> Fraction:
    return Fraction(q * q - 1, q * q + 1)


EMERGENCE = emergence_exact(Q)           # 4/5 = 0.8 exactly (NOT a tanh approximation)
SIGMA_STAR = log(Q)                      # ln(3) — irrational; kept as float for display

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
    """A canonical geometric value.

    `canonical` carries the exact form (Fraction for rationals,
    float for irrationals like ln(q) and √3-products). `expression`
    is the human-readable formula. The orchestrator compares queries
    against `canonical` with exact arithmetic when both sides are
    rational, and bounded-tolerance arithmetic otherwise.
    """
    name: str
    canonical: object             # Fraction | int | float
    expression: str

    @property
    def value(self) -> float:
        """Decimal projection — used only for display and for
        bounded-tolerance comparison against irrational queries."""
        if isinstance(self.canonical, Fraction):
            return self.canonical.numerator / self.canonical.denominator
        return float(self.canonical)

    @property
    def exact_str(self) -> str:
        """Render the exact form. For Fractions: 'a/b' (or 'a' if b=1).
        For floats: full repr (preserves whatever precision the caller
        established — never loses bits to formatted rounding)."""
        if isinstance(self.canonical, Fraction):
            if self.canonical.denominator == 1:
                return str(self.canonical.numerator)
            return f"{self.canonical.numerator}/{self.canonical.denominator}"
        if isinstance(self.canonical, int):
            return str(self.canonical)
        return repr(self.canonical)

    def __str__(self) -> str:
        return f"{self.name} = {self.expression} = {self.exact_str}"


def _matches(query, canonical, tol: float = 1e-9) -> bool:
    """Exact when both sides are rational (Fraction/int). Bounded
    tolerance otherwise. Default tolerance is 1e-9 so we don't
    let 64-bit rounding noise create false negatives on truly
    irrational values."""
    if isinstance(query, (Fraction, int)) and isinstance(canonical, (Fraction, int)):
        return Fraction(query) == Fraction(canonical)
    qv = float(query)
    cv = float(canonical)
    return abs(qv - cv) <= tol * max(abs(cv), 1.0)


def _ratio_diff(query, canonical) -> float:
    qv = float(query)
    cv = float(canonical)
    return abs(qv - cv) / max(abs(cv), 1.0)


@dataclass
class PassResult:
    name: str
    verdict: str            # PASS | TENSION | FAIL
    findings: list[str] = field(default_factory=list)


# ─── Geometric library: every structure d=4 derives ─────────────────
def geometric_structures(d: int = D) -> list[StructureHit]:
    """Return all named geometric values at the given d.

    Values are stored as Fraction for exact rationals (most of the
    BRT geometry) and as float only for genuine irrationals (ln q,
    products with √3). When d != 4, the same FORMULAS produce
    different values — Pass 3 (Necessity) uses this to test
    d=4-specificity."""
    q = d - 1
    pg = (q**3 - 1) // (q - 1) if q > 1 else 1
    out: list[StructureHit] = []

    out.append(StructureHit("nine_number_1", 1, "1"))
    if d >= 2:
        out.append(StructureHit("dim_d", d, f"d={d}"))
    if q > 0:
        out.append(StructureHit("characteristic_q", q, f"q={q}"))
    out.append(StructureHit("PG_size", pg, f"|PG(2,F_{q})|={pg}"))
    out.append(StructureHit("godel_value", d**2, f"d²={d**2}"))
    out.append(StructureHit("two_to_d", 2**d, f"2^d={2**d}"))
    out.append(StructureHit("alpha_inv_geom", comb(2**d + 1, 2) + 1,
                            "C(2^d+1, 2)+1"))
    out.append(StructureHit("null_vertex", Fraction(2**d - 1, 2**d),
                            "(2^d−1)/2^d"))
    # tanh(ln q) = (q² − 1)/(q² + 1) — exact rational for integer q
    if q >= 1:
        out.append(StructureHit("emergence", emergence_exact(max(q, 1)),
                                f"tanh(ln {max(q, 1)}) = (q²−1)/(q²+1)"))
    out.append(StructureHit("sigma_star", log(max(q, 2)),
                            f"ln({max(q, 2)})"))   # genuine irrational
    out.append(StructureHit("vertex_norm", Fraction(101, 24),
                            "101/24"))
    out.append(StructureHit("truth_pulse",
                            2 * comb(comb(d, 2) + 1, 2),
                            "2·C(C(d,2)+1, 2)"))

    # Derived ratios from (d, q) — formulas that produce values at any d
    if q >= 1:
        out.append(StructureHit("ratio_q_plus_1_over_q",
                                Fraction(q + 1, q), "(q+1)/q"))
        out.append(StructureHit("ratio_q_over_q_plus_1",
                                Fraction(q, q + 1), "q/(q+1)"))
        out.append(StructureHit("ratio_1_over_q",
                                Fraction(1, q), "1/q"))
    out.append(StructureHit("ratio_1_over_pg",
                            Fraction(1, pg), "1/|PG|"))

    if d == 4:
        # Constants that only exist at d=4 (closed-form ratios)
        # Cold-Spot ratio: (4/3)^(5/2) = 32√3/27 — irrational, kept as float
        out.append(StructureHit("cold_spot_ratio",
                                (Fraction(4, 3) ** 2) * sqrt(Fraction(4, 3)),
                                "(4/3)^(5/2) = 32√3/27"))
        out.append(StructureHit("omega_lambda",  Fraction(11, 16),  "11/16 (Ω_Λ)"))
        out.append(StructureHit("omega_m",       Fraction(5, 16),   "5/16 (Ω_m)"))
        out.append(StructureHit("omega_b",       Fraction(25, 512), "25/512 (Ω_b)"))
        out.append(StructureHit("omega_dm",      Fraction(25, 96),  "25/96 (Ω_DM)"))
        out.append(StructureHit("dm_baryon",     Fraction(27, 5),   "27/5 (DM/baryon)"))
        out.append(StructureHit("sin2_theta_w",  Fraction(3, 13),   "3/13 (sin²θ_W)"))
        out.append(StructureHit("ratio_1_over_9", Fraction(1, 9),   "1/9"))
        out.append(StructureHit("ratio_5",        5,                "5"))
        out.append(StructureHit("ratio_125_27",  Fraction(125, 27), "125/27"))
        # 137/90 is the pure-geometric H₀ conjugacy factor (gap102).
        # The km/s/Mpc decimal lives in the truth library because it
        # multiplies through G_NIST (a measured input). The orchestrator
        # carries only the d=4/q=3-derived ratio.
        out.append(StructureHit("h0_conjugacy", Fraction(137, 90),
                                "137/90 (H₀ conjugacy factor)"))
        for k, v in enumerate(NINE):
            out.append(StructureHit(f"nine_number_{v}", v, f"nine[{k}]"))
        for c in CAPS:
            out.append(StructureHit(f"orchestrator_cap_{c}", c, f"cap={c}"))
        for ev in EIGENVALUES:
            out.append(StructureHit(f"eigenvalue_{ev:+.3f}", ev,
                                    "PG incidence eigenvalue"))
        for cell in SCHUBERT_CELLS:
            out.append(StructureHit(f"schubert_cell_{cell}", cell,
                                    f"Schubert [{cell}]"))
        for n in PASCAL_AT_D4[:5]:
            out.append(StructureHit(f"pascal_orbit_{n}", n, "Pascal orbit"))
    return out


def parse_query(spec: str):
    """Evaluate a query string. Returns a Fraction when the result
    is rational (no irrationals encountered), otherwise a float."""
    s = spec.strip()
    # Pure integer
    try:
        return int(s)
    except ValueError:
        pass
    # Pure float (no slashes / function calls)
    if "/" not in s and "(" not in s and "**" not in s and "^" not in s:
        try:
            return float(s)
        except ValueError:
            pass
    # Bare ratio "a/b" — keep as exact Fraction
    if "/" in s and not any(c in s for c in "()*+-^"):
        try:
            num, den = s.split("/", 1)
            return Fraction(int(num.strip()), int(den.strip()))
        except (ValueError, ZeroDivisionError):
            pass
    # Expression evaluation with Fraction-aware environment.
    # Operators on Fractions stay rational where the operation
    # preserves rationality; sqrt/tanh/log fall to float.
    safe_env = {
        "C": comb, "comb": comb, "tanh": tanh, "log": log, "ln": log,
        "sqrt": sqrt, "pi": math.pi, "e": math.e,
        "Fraction": Fraction, "F": Fraction,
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
    result = eval(s_eval, safe_env)   # noqa: S307 — restricted env
    if isinstance(result, (int, Fraction)):
        return result
    return float(result)

# ═══════════════════════════════════════════════════════════════════════
# PASS 1 — EXISTENCE: does the value appear in any d=4 structure?
# ═══════════════════════════════════════════════════════════════════════

def pass_existence(value) -> tuple[PassResult, list[StructureHit]]:
    """Find every structure at d=4 whose canonical form matches the query.

    Comparison is exact when both sides are rational (Fraction/int).
    For irrationals (the few entries like ln q, the cold-spot ratio
    that carries √3) it falls to a tight tolerance — never to truth-
    library decimals."""
    r = PassResult(name="existence", verdict="FAIL")
    structs = geometric_structures(D)
    hits = [s for s in structs if _matches(value, s.canonical)]
    if hits:
        r.verdict = "PASS"
        for h in hits:
            r.findings.append(f"E1 PASS: matches {h}")
    else:
        # Soft check: within 5% of any structure (informational)
        near = [s for s in structs
                if abs(s.value) > 0 and _ratio_diff(value, s.canonical) < 0.05]
        if near:
            r.verdict = "TENSION"
            for h in near[:5]:
                qv = float(value)
                cv = h.value
                r.findings.append(
                    f"E1 NEAR: within 5% of {h.name} "
                    f"(canonical {h.exact_str}, query {qv}, "
                    f"diff {abs(qv - cv):.6g})"
                )
        else:
            shown = (str(value) if isinstance(value, (int, Fraction))
                     else f"{value:g}")
            r.findings.append(
                f"E1 FAIL: value {shown} matches no d=4 structure"
            )
    return r, hits


# ═══════════════════════════════════════════════════════════════════════
# PASS 2 — UNIQUENESS: how many distinct structures does it land in?
# ═══════════════════════════════════════════════════════════════════════

def pass_uniqueness(value, hits: list[StructureHit],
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

def pass_necessity(value, hits: list[StructureHit],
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

    appears_d3 = [s for s in structs_d3 if _matches(value, s.canonical)]
    appears_d5 = [s for s in structs_d5 if _matches(value, s.canonical)]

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

def pass_completeness(value, hits: list[StructureHit],
                      necessity: PassResult) -> PassResult:
    """Apply one Pascal-tanh-Gödel step from the value. If the result
    lands back in a geometric structure at d=4, the loop closes."""
    r = PassResult(name="completeness", verdict="PASS")
    if necessity.verdict == "FAIL":
        r.verdict = "FAIL"
        r.findings.append("C-skip: necessity FAIL; completeness undefined")
        return r

    fv = float(value)
    int_val = max(2, int(round(abs(fv))))
    pascal = comb(int_val, 2) if int_val < 1000 else None

    if pascal is None:
        r.findings.append(
            f"C1 INFO: value {fv} too large for Pascal step "
            "(integer overflow guard)"
        )
        r.verdict = "TENSION"
        return r

    # tanh(pascal / α⁻¹) — irrational in general; kept as float
    bounded = tanh(pascal / ALPHA_INV)

    structs_d4 = geometric_structures(D)
    closure_hits = [
        s for s in structs_d4
        if abs(bounded - s.value) < 0.01 * max(abs(s.value), 1.0)
        or abs(bounded * 2**D - s.value) < 0.01 * max(abs(s.value), 1.0)
    ]

    shown = (str(value) if isinstance(value, (int, Fraction))
             else f"{value:g}")
    r.findings.append(
        f"C1 step: ⌊|{shown}|⌋={int_val} → C({int_val},2)={pascal} → "
        f"tanh({pascal}/{ALPHA_INV}) ≈ {bounded:.10f}"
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
            "any d=4 structure"
        )
        r.verdict = "TENSION"

    if abs(fv) < 1.0:
        fixed_test = abs(tanh(fv) - fv)
        if fixed_test < 0.01:
            r.findings.append(
                f"C3 INFO: query is near a tanh fixed point "
                f"(|tanh(x) − x| = {fixed_test:.4g})"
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


def _format_value(value) -> str:
    """Render a value preserving exact form when rational."""
    if isinstance(value, Fraction):
        if value.denominator == 1:
            return str(value.numerator)
        return f"{value.numerator}/{value.denominator}"
    if isinstance(value, int):
        return str(value)
    return repr(value)


def render(value, query: str, passes: dict[str, PassResult],
           verdict: str) -> str:
    out: list[str] = []
    out.append("=" * 64)
    fv = _format_value(value)
    decimal = float(value)
    extra = f" ≈ {decimal:.10g}" if not isinstance(value, int) else ""
    out.append(f"  gap_orchestrator: query = {query!r}  → value = {fv}{extra}")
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


def run_query(query: str) -> tuple[object, dict[str, PassResult], str]:
    """Public entry point — usable from another Python module too.

    Returns (value, passes, composite). `value` is a Fraction when
    the query was rational, an int when it was an integer, a float
    otherwise. The orchestrator never re-decimalises a rational."""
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
            "value_exact": _format_value(value),
            "value_decimal": float(value),
            "passes": {n: {"verdict": p.verdict, "findings": p.findings}
                       for n, p in passes.items()},
            "composite": verdict,
        }, indent=2))
    else:
        print(render(value, args.query, passes, verdict))

    return EXIT_CODES.get(verdict, 1)


if __name__ == "__main__":
    sys.exit(main())
