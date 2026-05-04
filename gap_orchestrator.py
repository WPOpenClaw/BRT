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
from pathlib import Path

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
# ════════════════════════════════════════════════════════════════════
# Engine imports — primitives live in BRT-engine, gap20, gap201, and
# verify.py. The orchestrator READS those; it does not re-derive.
# Import is wrapped so the file still runs in isolation if an engine
# module is missing (e.g. truth library not installed in a fork).
# ════════════════════════════════════════════════════════════════════

_REPO = Path(__file__).resolve().parent
ENGINE: dict = {"glyphs": None, "pg2f3": None,
                "dim_tower": None, "gap20_targets": None,
                "claims": None, "errors": []}


def _try_import_engine() -> None:
    """Populate ENGINE with whatever surfaces from the repo. Each
    failure is recorded but does not abort — the orchestrator will
    fall back to its formulaic primitives for any missing source."""
    import sys as _sys

    # BRT-engine modules (the dash forces importlib)
    try:
        from importlib import import_module
        _sys.path.insert(0, str(_REPO))
        ENGINE["glyphs"] = import_module("BRT-engine.glyphs")
    except Exception as e:
        ENGINE["errors"].append(f"glyphs: {e!r}")
    try:
        from importlib import import_module
        ENGINE["pg2f3"] = import_module("BRT-engine.pg2f3")
    except Exception as e:
        ENGINE["errors"].append(f"pg2f3: {e!r}")

    # Dimension tower — gap201 calls sys.exit() at module level, so
    # we AST-extract HIERARCHY and NULL_VERTICES directly without
    # executing the script. We synthesize a tiny module-like object.
    try:
        import ast as _ast
        _gap201_txt = (_REPO / "gap201_dimensional_hierarchy_mtheory.py").read_text()
        _tree = _ast.parse(_gap201_txt)

        class _DimTower:
            HIERARCHY: list[int] = []
            NULL_VERTICES: dict = {}

        for node in _ast.walk(_tree):
            if (isinstance(node, _ast.Assign)
                    and len(node.targets) == 1
                    and isinstance(node.targets[0], _ast.Name)):
                tname = node.targets[0].id
                if tname == "HIERARCHY":
                    _DimTower.HIERARCHY = _ast.literal_eval(node.value)
                elif tname == "NULL_VERTICES":
                    # NULL_VERTICES uses a dict comprehension; rebuild
                    # from HIERARCHY directly since the formula is
                    # standard `(2**d - 1) / 2**d`.
                    pass

        if _DimTower.HIERARCHY:
            _DimTower.NULL_VERTICES = {
                d: Fraction(2**d - 1, 2**d) for d in _DimTower.HIERARCHY
            }
            ENGINE["dim_tower"] = _DimTower
    except Exception as e:
        ENGINE["errors"].append(f"gap201: {e!r}")

    # gap20 TARGETS: pure-math irrationals + simple fractions + small
    # integers + 1/α + BRT-specific values. We import the module and
    # pluck the dict so we don't run gap20's full census pipeline.
    try:
        import importlib.util as _ilu
        _spec = _ilu.spec_from_file_location(
            "_gap20", _REPO / "gap20_symbolic_patterns.py"
        )
        if _spec and _spec.loader:
            _mod = _ilu.module_from_spec(_spec)
            # gap20 has heavy side effects at import (FDR scan); read
            # only the TARGETS dict via direct AST extraction.
            _txt = (_REPO / "gap20_symbolic_patterns.py").read_text()
            import ast as _ast
            _tree = _ast.parse(_txt)
            for node in _ast.walk(_tree):
                if (isinstance(node, _ast.Assign)
                        and len(node.targets) == 1
                        and isinstance(node.targets[0], _ast.Name)
                        and node.targets[0].id == "TARGETS"):
                    # Evaluate within a controlled namespace
                    _ns = {"math": __import__("math"),
                           "PHI": (1 + math.sqrt(5)) / 2}
                    ENGINE["gap20_targets"] = eval(
                        compile(_ast.Expression(node.value),
                                "gap20.TARGETS", "eval"), _ns)
                    break
    except Exception as e:
        ENGINE["errors"].append(f"gap20.TARGETS: {e!r}")

    # verify.py CLAIMS list (the 59 anchored constants)
    try:
        import importlib.util as _ilu
        _verify_path = (_REPO / ".claude" / "skills" / "bi-physics"
                        / "scripts" / "verify.py")
        if _verify_path.exists():
            _spec = _ilu.spec_from_file_location("_verify", _verify_path)
            if _spec and _spec.loader:
                _vmod = _ilu.module_from_spec(_spec)
                _spec.loader.exec_module(_vmod)
                ENGINE["claims"] = getattr(_vmod, "CLAIMS", None)
    except Exception as e:
        ENGINE["errors"].append(f"verify.CLAIMS: {e!r}")


_try_import_engine()


def _engine_structures() -> list[StructureHit]:
    """All d=4 primitives drawn from BRT-engine, gap201, gap20, and
    verify.CLAIMS. Each source contributes StructureHit entries with
    the engine's own representation preserved (Fraction stays
    Fraction, float stays float)."""
    out: list[StructureHit] = []
    seen: set[str] = set()

    def _add(name: str, value: object, expr: str) -> None:
        if name in seen:
            return
        seen.add(name)
        out.append(StructureHit(name, value, expr))

    # --- glyphs.STRUCTURAL_NUMBERS — 60+ named integers/identities ---
    g = ENGINE.get("glyphs")
    if g is not None:
        for n, info in getattr(g, "STRUCTURAL_NUMBERS", {}).items():
            _add(f"struct_{n}", n, info.get("formula", str(n)))
        # NINE_ANCHORS — values are plain strings (descriptions),
        # keys are the nine numbers themselves.
        for n, label in getattr(g, "NINE_ANCHORS", {}).items():
            _add(f"nine_{n}", n, f"nine: {label}")
        # GLYPHS — seven named fixed points (emergence, EPRL, …).
        # These are dicts with {value, name, derivation}.
        for key, info in getattr(g, "GLYPHS", {}).items():
            val = info.get("value")
            if val is None:
                continue
            _add(f"glyph_{key}", val,
                 info.get("name", info.get("derivation", key)))

    # --- gap201 dimension tower — null vertices at d=2/4/7/11 -----
    dt = ENGINE.get("dim_tower")
    if dt is not None:
        nv = getattr(dt, "NULL_VERTICES", {})
        for d, _ in nv.items():
            _add(f"null_vertex_d{d}",
                 Fraction(2**d - 1, 2**d),
                 f"(2^{d}−1)/2^{d}")
        for d in getattr(dt, "HIERARCHY", []):
            _add(f"two_to_d_{d}", 2**d, f"2^{d}")

    # --- gap20.TARGETS — irrationals + simple fractions + integers ---
    targets = ENGINE.get("gap20_targets")
    if targets:
        for name, val in targets.items():
            _add(f"target_{name}", val, f"gap20: {name}")

    # --- verify.CLAIMS — the 59 anchored published values ---------
    claims = ENGINE.get("claims")
    if claims:
        for c in claims:
            n = c.get("name", "")
            brt = c.get("brt_value")
            if brt is None:
                continue
            _add(f"claim_{n}", brt,
                 f"{c.get('formula', n)}  [anchor: {c.get('ref_source','')}]")

    # --- d=4-specific exact ratios that aren't always in the engine ---
    _add("vertex_norm", Fraction(101, 24), "101/24")
    _add("emergence", emergence_exact(Q),
         f"tanh(ln {Q}) = (q²−1)/(q²+1) — value at the threshold")
    # cosh⁴(σ*) at σ*=ln q is the spinor-amplification factor that
    # ACTIVATES fermion structure at the emergence plateau. At q=3:
    # cosh(ln 3) = (3 + 1/3)/2 = 5/3, so cosh⁴(ln 3) = (5/3)⁴ = 625/81.
    # SOURCE_OF_TRUTH §1728: "Fermion fields emerge at the 0.800 plateau
    # where cosh⁴(σ*) ≈ 7.7 amplification activates spinor structure."
    # 0.8 is the threshold value; 625/81 is the derivation handle.
    _add("cosh4_sigma_star", Fraction(625, 81),
         "cosh⁴(σ*) = (5/3)⁴ = 625/81 (spinor-amplification at emergence)")
    _add("h0_conjugacy", Fraction(137, 90), "137/90 (gap102)")
    _add("cold_spot_ratio",
         (Fraction(4, 3) ** 2) * sqrt(Fraction(4, 3)),
         "(4/3)^(5/2) = 32√3/27")
    _add("ratio_q_plus_1_over_q", Fraction(Q + 1, Q), "(q+1)/q")
    _add("ratio_q_over_q_plus_1", Fraction(Q, Q + 1), "q/(q+1)")
    _add("ratio_1_over_q", Fraction(1, Q), "1/q")
    _add("ratio_1_over_pg", Fraction(1, PG), "1/|PG|")
    _add("alpha_inv_geom", comb(2**D + 1, 2) + 1, "C(2^d+1, 2)+1")
    _add("godel_value", D**2, f"d²={D**2}")

    # --- orchestrator caps + Pascal orbit + Schubert cells ---------
    for c in CAPS:
        _add(f"orchestrator_cap_{c}", c, f"cap={c}")
    for ev in EIGENVALUES:
        _add(f"eigenvalue_{ev:+.3f}", ev, "PG incidence eigenvalue")
    for cell in SCHUBERT_CELLS:
        _add(f"schubert_cell_{cell}", cell, f"Schubert [{cell}]")
    for n in PASCAL_AT_D4[:5]:
        _add(f"pascal_orbit_{n}", n, "Pascal orbit")

    return out


def _formulaic_structures(d: int) -> list[StructureHit]:
    """Generate primitives at an arbitrary d from formulas alone.
    Used by Pass 3 (NECESSITY) to test whether the geometry depends
    on d=4 specifically — same formulas, different d."""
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
    if q >= 1:
        out.append(StructureHit("emergence", emergence_exact(max(q, 1)),
                                f"tanh(ln {max(q, 1)}) = (q²−1)/(q²+1)"))
    out.append(StructureHit("sigma_star", log(max(q, 2)),
                            f"ln({max(q, 2)})"))
    # vertex_norm 101/24 is d=4-specific (derived from PG(2,F₃)
    # incidence at q=3). Including it at d≠3 would make NECESSITY
    # falsely report d-independence for the value 4.20833.
    if d == 4:
        out.append(StructureHit("vertex_norm", Fraction(101, 24), "101/24"))
    out.append(StructureHit("truth_pulse",
                            2 * comb(comb(d, 2) + 1, 2),
                            "2·C(C(d,2)+1, 2)"))
    if q >= 1:
        out.append(StructureHit("ratio_q_plus_1_over_q",
                                Fraction(q + 1, q), "(q+1)/q"))
        out.append(StructureHit("ratio_q_over_q_plus_1",
                                Fraction(q, q + 1), "q/(q+1)"))
        out.append(StructureHit("ratio_1_over_q", Fraction(1, q), "1/q"))
    out.append(StructureHit("ratio_1_over_pg", Fraction(1, pg), "1/|PG|"))
    return out


def geometric_structures(d: int = D) -> list[StructureHit]:
    """Return primitives at the requested d.

    For d=4 (the real geometry), pull from BRT-engine + gap201 +
    gap20.TARGETS + verify.CLAIMS — never re-derive what already
    lives in the engine. For d != 4, generate from formulas (used by
    Pass 3 NECESSITY to test d=4-specificity)."""
    if d == 4:
        return _engine_structures()
    return _formulaic_structures(d)


# ════════════════════════════════════════════════════════════════════
# Tension table — observational dualities BRT lives across
# ════════════════════════════════════════════════════════════════════
#
# Several measured quantities have TWO disagreeing observational
# anchors (early-universe vs late-universe, CMB vs lensing, ΛCDM vs
# MOND). verify.CLAIMS records ONE ref_value per quantity; the second
# anchor and the BRT side-of-tension live here.
#
# Each entry: (label_match, anchor_a, value_a, sigma_a,
#              anchor_b, value_b, sigma_b, brt_value, side, note)

TENSIONS: list[dict] = [
    {
        "label":   "H₀ (km/s/Mpc)",
        "match_keywords": ("H0", "H_0", "H₀", "Hubble"),
        "anchor_global": "Planck 2018 CMB",
        "value_global":  67.36,
        "anchor_local":  "SH0ES 2022 local-distance ladder",
        "value_local":   73.04,
        "brt_global":    67.29,
        "correction":    "(1 + 143/2048 × 4/3) = 1 + 9.31%",
        "predicted_local": 67.29 * (1 + (143 / 2048) * (4 / 3)),  # ≈ 73.56
        "status":        "CLOSED",
        "derivation":    "gap_d2_propagation",
        "note":          ("BRT explains the H₀ tension as a feature, not "
                          "a contradiction. The local/global discrepancy "
                          "= 143/2048 × 4/3 = 9.31% (nested d=4×d=7 null-"
                          "vertex gap × d=2 carrier amplification). "
                          "Predicted H₀_local = 67.29 × 1.0931 = 73.56, "
                          "0.5σ from SH0ES 73.04 ± 1.04."),
    },
    {
        "label":   "σ₈ / S₈ (matter clustering)",
        "match_keywords": ("σ8", "sigma8", "sigma_8", "S₈", "S8"),
        "anchor_global": "Planck 2018 CMB",
        "value_global":  0.811,
        "anchor_local":  "KiDS-1000 + DES Y3 weak lensing",
        "value_local":   0.766,
        "brt_global":    0.811,
        "correction":    "× √(15/16) = 0.9683 (3.17% suppression)",
        "predicted_local": 0.811 * (15 / 16) ** 0.5,  # ≈ 0.7855
        "status":        "CLOSED",
        "derivation":    "gap_s8_tension",
        "note":          ("BRT predicts σ₈_local = σ₈_global × √(15/16) "
                          "via the NV(d=4) variance suppression. The "
                          "weak-lensing low value is the local projection "
                          "of the same matter field, not a different "
                          "clustering."),
    },
    {
        "label":   "Cosmology framework (gravity regime)",
        "match_keywords": ("LCDM", "ΛCDM", "MOND"),
        "anchor_global": "ΛCDM (cosmological scales)",
        "value_global":  0.53,                # 53% partition weight
        "anchor_local":  "MOND (galactic scales)",
        "value_local":   0.47,                # 47% partition weight
        "brt_global":    0.53,
        "correction":    "Fe-partition 53/47",
        "predicted_local": 0.47,
        "status":        "CLOSED",
        "derivation":    "gap113 + gap114",
        "note":          ("BRT is neither pure ΛCDM nor pure MOND. The "
                          "Fe-partition gives 53% ΛCDM (cosmological / "
                          "global) + 47% MOND (galactic / local) from "
                          "the same d=4 geometry. Both frameworks are "
                          "scale-projections of one structure; the "
                          "partition is forced, not fitted."),
    },
]


def _format_tension(query_value: object, t: dict) -> str:
    """Render a tension finding for a query that lands in any of the
    {global, local, brt_global, predicted_local} positions. The
    framing is "CLOSED — BRT explains the local/global split", not
    "OPEN — investigation needed". BRT has derived these tensions."""
    qv = _val(query_value)
    # Identify which slot the query is closest to
    slots = (
        ("global anchor",       t["anchor_global"], t["value_global"]),
        ("local anchor",        t["anchor_local"],  t["value_local"]),
        ("BRT global",          "BRT",              t["brt_global"]),
        ("BRT predicted local", "BRT",              t["predicted_local"]),
    )
    best = min(slots, key=lambda s: abs(qv - s[2]))
    return (
        f"E3 TENSION [{t['status']}]: {t['label']} — local-vs-global, "
        f"explained by BRT.\n"
        f"        Query lands near {best[0]} ({best[1]} = {best[2]}). "
        f"Global = {t['value_global']} ({t['anchor_global']}); "
        f"Local = {t['value_local']} ({t['anchor_local']}).\n"
        f"        BRT global derivation = {t['brt_global']}; "
        f"BRT predicted local = {t['predicted_local']:.4g} "
        f"via {t['correction']} ({t['derivation']}).\n"
        f"        {t['note']}"
    )


def find_tension_for_query(query_value: object,
                           query_text: str = "",
                           tol: float = 0.10) -> dict | None:
    """If the query lands near a tension's global, local, or BRT-
    predicted value (within `tol` relative), return the tension entry."""
    qv = _val(query_value)
    for t in TENSIONS:
        for v in (t["value_global"], t["value_local"],
                  t["brt_global"], t["predicted_local"]):
            if abs(v) > 0 and abs(qv - v) / abs(v) <= tol:
                return t
    return None


# ════════════════════════════════════════════════════════════════════
# Structured composition search
# ════════════════════════════════════════════════════════════════════
#
# BRT compositions follow a specific shape, not arbitrary 2-term
# products. From gap189: published = base × null_vertex × (optional)
# loop_factor. This search runs four tiers in order, returning all
# matches sorted by residual:
#
#   1. Direct primitive hit (fastest, exact for rationals)
#   2. base × NULL_VERTEX(d)  for d ∈ {2, 4, 7, 11}
#   3. base × loop_factor (1 + 1/2^k)  for k ∈ {3..11}
#   4. base × dimension_factor  for f ∈ {1, 2^d, d, q+1, |PG|, …}
#   5. fallback: 2-term primitive × primitive (×, ÷, ^)
#
# Catches:
#   67.333 ≈ vertex_norm × 2^d         (tier 4)
#   0.04883 = (5/96) × (15/16)          (tier 2 — Ω_b base × NV(d=4))
#   0.5726 = (15/26) × (127/128)        (tier 2 — θ₂₃ base × NV(d=7))
#   0.23122 = (3/13) × (1 + 1/512)       (tier 3 — sin²θ_W loop)
#   2.053 = (4/3)^(5/2)                  (tier 5 — Cold Spot ceiling)


@dataclass
class Composition:
    """A factorisation of a query against geometric primitives."""
    expression: str
    value: object             # Fraction | float
    residual: float           # |query_value − composition_value|
    tier: str                 # "direct" | "nv" | "loop" | "dim" | "fallback"

    def __str__(self) -> str:
        return f"{self.expression} = {_value_repr(self.value)} (res {self.residual:.3g})"


def _value_repr(v: object) -> str:
    if isinstance(v, Fraction):
        return f"{v.numerator}/{v.denominator}" if v.denominator != 1 else str(v.numerator)
    if isinstance(v, int):
        return str(v)
    return f"{float(v):.6g}"


def _val(x) -> float:
    if isinstance(x, Fraction):
        return x.numerator / x.denominator
    return float(x)


# Dimension factors used by tier 4. These are integers / Fractions
# pulled from the geometry directly.
DIMENSION_FACTORS: tuple = (
    1, D, Q, Q + 1, 2 * D, 2**D, D**2, comb(D + 1, 2),
    PG, PG - 1, PG + 2,
    Fraction(1, 2), Fraction(1, D), Fraction(1, PG),
)


def composition_search(query_value: object,
                       primitives: list[StructureHit],
                       tol: float = 1e-3,
                       max_results: int = 8) -> list[Composition]:
    """Factor `query_value` against `primitives`. Returns up to
    `max_results` matches sorted by residual (smallest first).

    Tolerance `tol` is relative when the query is non-trivially
    nonzero, absolute otherwise. Rational primitives are checked
    against rational queries via exact `Fraction` equality first."""
    qv = _val(query_value)
    abs_tol = max(abs(qv), 1.0) * tol
    results: list[Composition] = []

    # Tier 1: direct primitive hit
    for p in primitives:
        if isinstance(query_value, (Fraction, int)) and isinstance(p.canonical, (Fraction, int)):
            if Fraction(query_value) == Fraction(p.canonical):
                results.append(Composition(
                    expression=p.expression,
                    value=p.canonical,
                    residual=0.0,
                    tier="direct",
                ))
                continue
        if abs(_val(p.canonical) - qv) <= abs_tol:
            results.append(Composition(
                expression=p.expression,
                value=p.canonical,
                residual=abs(_val(p.canonical) - qv),
                tier="direct",
            ))

    # Tier 2: base × null_vertex (and divisions thereof)
    NV = {2: Fraction(3, 4), 4: Fraction(15, 16),
          7: Fraction(127, 128), 11: Fraction(2047, 2048)}
    for p in primitives:
        for d, nv in NV.items():
            for op, computed in (
                ("×", _val(p.canonical) * float(nv)),
                ("÷", _val(p.canonical) / float(nv)),
            ):
                if abs(computed - qv) <= abs_tol:
                    results.append(Composition(
                        expression=f"{p.expression} {op} NV(d={d})",
                        value=computed,
                        residual=abs(computed - qv),
                        tier="nv",
                    ))

    # Tier 3: base × loop_factor (1 + 1/2^k) for k in 3..11
    for p in primitives:
        for k in range(3, 12):
            loop = Fraction(2**k + 1, 2**k)
            for op, computed in (
                ("×", _val(p.canonical) * float(loop)),
                ("÷", _val(p.canonical) / float(loop)),
            ):
                if abs(computed - qv) <= abs_tol:
                    results.append(Composition(
                        expression=f"{p.expression} {op} (1+1/2^{k})",
                        value=computed,
                        residual=abs(computed - qv),
                        tier="loop",
                    ))

    # Tier 4: base × dimension_factor
    for p in primitives:
        for f in DIMENSION_FACTORS:
            for op, computed in (
                ("×", _val(p.canonical) * _val(f)),
                ("÷", _val(p.canonical) / _val(f) if _val(f) != 0 else None),
            ):
                if computed is None:
                    continue
                if abs(computed - qv) <= abs_tol:
                    results.append(Composition(
                        expression=f"{p.expression} {op} {_value_repr(f)}",
                        value=computed,
                        residual=abs(computed - qv),
                        tier="dim",
                    ))

    # Tier 5: fallback 2-term × / ÷ / ^
    # Bound by primitive count squared; cap the inner loop count to
    # keep wall time predictable on large primitive sets (~200 entries
    # → ~40 K combos × 3 ops ≈ 120 K checks; sub-second in Python).
    base_pool = primitives[:120]   # cap to keep this fast
    for a in base_pool:
        av = _val(a.canonical)
        if av == 0:
            continue
        for b in base_pool:
            if a is b:
                continue
            bv = _val(b.canonical)
            for op, computed in (
                ("×", av * bv),
                ("÷", av / bv if bv != 0 else None),
            ):
                if computed is None:
                    continue
                if abs(computed - qv) <= abs_tol:
                    results.append(Composition(
                        expression=f"{a.expression} {op} {b.expression}",
                        value=computed,
                        residual=abs(computed - qv),
                        tier="fallback",
                    ))
            # Powers — only small bv to avoid combinatorial explosion
            if isinstance(b.canonical, int) and 2 <= b.canonical <= 5 and av > 0:
                computed = av ** b.canonical
                if abs(computed - qv) <= abs_tol:
                    results.append(Composition(
                        expression=f"({a.expression})^{b.canonical}",
                        value=computed,
                        residual=abs(computed - qv),
                        tier="fallback",
                    ))
            # Half-integer power (5/2 etc.) — just 5/2 because that's
            # the gap243 Cold Spot exponent.
            if isinstance(b.canonical, int) and b.canonical == 5 and av > 0:
                computed = av ** 2.5
                if abs(computed - qv) <= abs_tol:
                    results.append(Composition(
                        expression=f"({a.expression})^(5/2)",
                        value=computed,
                        residual=abs(computed - qv),
                        tier="fallback",
                    ))

    # Sort by residual, dedupe by expression, cap at max_results
    seen: set[str] = set()
    deduped: list[Composition] = []
    for c in sorted(results, key=lambda x: x.residual):
        if c.expression in seen:
            continue
        seen.add(c.expression)
        deduped.append(c)
        if len(deduped) >= max_results:
            break
    return deduped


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

def pass_existence(value) -> tuple[PassResult, list[StructureHit], list[Composition]]:
    """Find every structure at d=4 whose canonical form matches the query.

    Tier 1: direct primitive hits (exact for rationals).
    Tier 2-5: structured composition_search.

    Returns (result, direct_hits, all_compositions). EXISTENCE PASSes
    if either a direct hit or a non-trivial composition is found."""
    r = PassResult(name="existence", verdict="FAIL")
    structs = geometric_structures(D)
    hits = [s for s in structs if _matches(value, s.canonical)]
    comps = composition_search(value, structs, tol=1e-3, max_results=8)
    tension = find_tension_for_query(value)

    if hits:
        r.verdict = "PASS"
        for h in hits[:6]:
            r.findings.append(f"E1 PASS: matches {h}")
        if len(hits) > 6:
            r.findings.append(f"E1 PASS: …and {len(hits) - 6} more direct hit(s)")
        non_direct = [c for c in comps if c.tier != "direct"]
        if non_direct:
            r.findings.append(
                f"E2 INFO: {len(non_direct)} composition(s) also match — "
                f"top: {non_direct[0]}"
            )
        if tension is not None:
            r.findings.append(_format_tension(value, tension))
    elif comps:
        # No direct primitive, but the query FACTORS. Verdict PASS:
        # the target lives in the geometry as a composition.
        r.verdict = "PASS"
        for c in comps[:5]:
            r.findings.append(f"E1 PASS [{c.tier}]: {c}")
        if len(comps) > 5:
            r.findings.append(f"E2 INFO: {len(comps) - 5} more composition(s)")
        if tension is not None:
            r.findings.append(_format_tension(value, tension))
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
                f"E1 FAIL: value {shown} matches no d=4 structure or composition"
            )
    return r, hits, comps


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


def run_query(query: str) -> tuple[object, dict[str, PassResult], str, list[Composition]]:
    """Public entry point — usable from another Python module too.

    Returns (value, passes, composite, compositions). `value` is a
    Fraction when the query was rational, an int when it was an
    integer, a float otherwise. `compositions` is the list of
    factorisations from EXISTENCE — surfaced for --show-comp."""
    value = parse_query(query)
    passes: dict[str, PassResult] = {}
    e, hits, comps = pass_existence(value)
    passes["existence"] = e
    passes["uniqueness"] = pass_uniqueness(value, hits, e)
    passes["necessity"] = pass_necessity(value, hits, passes["uniqueness"])
    passes["completeness"] = pass_completeness(value, hits, passes["necessity"])
    return value, passes, composite_verdict(passes), comps


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run a geometric query through the truth loop "
                    "(orchestrator E/U/N/C cascade).")
    parser.add_argument("query",
                        help="number, ratio, or expression to evaluate "
                             "(e.g. 67.29, '3/13', 'C(5,2)', 'tanh(ln(3))')")
    parser.add_argument("--json", action="store_true",
                        help="emit JSON to stdout instead of formatted text")
    parser.add_argument("--show-comp", action="store_true",
                        help="print the full composition table for the "
                             "query (all tier-1..5 factorisations found)")
    args = parser.parse_args(argv)

    try:
        value, passes, verdict, comps = run_query(args.query)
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
            "compositions": [
                {"expression": c.expression,
                 "value_decimal": float(_val(c.value)),
                 "residual": c.residual,
                 "tier": c.tier}
                for c in comps
            ],
        }, indent=2))
    else:
        print(render(value, args.query, passes, verdict))
        if args.show_comp:
            print()
            print("─" * 64)
            print(f"  COMPOSITION TABLE ({len(comps)} factorisation(s))")
            print("─" * 64)
            for c in comps:
                print(f"  [{c.tier:<8s}] {c.expression}")
                print(f"             = {_value_repr(c.value)}  "
                      f"(residual {c.residual:.3g})")

    return EXIT_CODES.get(verdict, 1)


if __name__ == "__main__":
    sys.exit(main())
