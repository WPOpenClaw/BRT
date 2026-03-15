"""Crystallography through d=4 geometry.

VERIFIABLE FACTS (from established crystallography):
  - 5 allowed rotation orders {1,2,3,4,6} = d+1 values
  - 14 Bravais lattices = f-block capacity = 2(2·3+1)
  - Coordination numbers {4,6,8,12} are ALL d=4 structural
  - Tetrahedral angle = arccos(-1/(d-1)) = arccos(-1/3) = 109.47°
  - Diamond cubic: 8 atoms/cell = 2^(d-1)
  - FCC: 4 atoms/cell = d
  - HCP: 6-fold base symmetry = C(4,2)
  - Perovskite ABO₃: 5 atoms/formula = d+1
  - NaCl: 8 atoms/cell = 2^(d-1), coordination 6 = C(4,2)

MATHEMATICAL FOUNDATIONS:
  The crystallographic restriction theorem limits rotation orders
  in (d-1)=3 spatial dimensions to divisors of 12 = |PG(2,F₃)|-1.
  This is not a BRT claim — it is a theorem in group theory.
  BRT identifies WHY these specific numbers: they are the divisors
  of the gauge boson count.
"""

import math

from . import pg2f3
from . import glyphs

D = pg2f3.D
Q = pg2f3.Q
C42 = math.comb(4, 2)

# ═══════════════════════════════════════════════════════════════
# §1  CRYSTALLOGRAPHIC RESTRICTION
# ═══════════════════════════════════════════════════════════════
# In d-1 = 3 spatial dimensions, the crystallographic restriction
# theorem allows rotational symmetries of order n only if
# 2·cos(2π/n) is an integer. This gives n ∈ {1, 2, 3, 4, 6}.

ALLOWED_ROTATION_ORDERS = [1, 2, 3, 4, 6]
N_ALLOWED = len(ALLOWED_ROTATION_ORDERS)  # 5 = d+1

# These are exactly the divisors of 12 = |PG(2,F₃)| - 1
GAUGE_BOSONS = pg2f3.GAUGE_BOSONS  # 12
DIVISORS_OF_12 = [n for n in range(1, 13) if 12 % n == 0]
# [1, 2, 3, 4, 6, 12] — the allowed orders are divisors of 12
# minus 12 itself (no 12-fold crystallographic symmetry in 3D)

# 5-fold excluded: pentagons don't tile Euclidean space
# This is the crystallographic restriction — a theorem, not a choice

# ═══════════════════════════════════════════════════════════════
# §2  CRYSTAL SYSTEMS
# ═══════════════════════════════════════════════════════════════
# 7 crystal systems in 3 = d-1 spatial dimensions

CRYSTAL_SYSTEMS = [
    {
        "name": "triclinic",
        "min_symmetry": "identity (1)",
        "axes": "a≠b≠c, α≠β≠γ≠90°",
        "rotation_order": 1,
    },
    {
        "name": "monoclinic",
        "min_symmetry": "one 2-fold axis",
        "axes": "a≠b≠c, α=γ=90°≠β",
        "rotation_order": 2,
    },
    {
        "name": "orthorhombic",
        "min_symmetry": "three 2-fold axes",
        "axes": "a≠b≠c, α=β=γ=90°",
        "rotation_order": 2,
    },
    {
        "name": "tetragonal",
        "min_symmetry": "one 4-fold axis",
        "axes": "a=b≠c, α=β=γ=90°",
        "rotation_order": 4,
    },
    {
        "name": "trigonal",
        "min_symmetry": "one 3-fold axis",
        "axes": "a=b=c, α=β=γ≠90° (rhombohedral)",
        "rotation_order": 3,
    },
    {
        "name": "hexagonal",
        "min_symmetry": "one 6-fold axis",
        "axes": "a=b≠c, α=β=90°, γ=120°",
        "rotation_order": 6,
    },
    {
        "name": "cubic",
        "min_symmetry": "four 3-fold axes",
        "axes": "a=b=c, α=β=γ=90°",
        "rotation_order": 3,  # defining symmetry
    },
]

N_CRYSTAL_SYSTEMS = len(CRYSTAL_SYSTEMS)  # 7

# ═══════════════════════════════════════════════════════════════
# §3  BRAVAIS LATTICES
# ═══════════════════════════════════════════════════════════════
# 14 Bravais lattices = f-block capacity = 2(2·3+1)

BRAVAIS_LATTICES = {
    "triclinic":     ["P"],                    # 1
    "monoclinic":    ["P", "C"],               # 2
    "orthorhombic":  ["P", "C", "I", "F"],     # 4
    "tetragonal":    ["P", "I"],               # 2
    "trigonal":      ["P"],                    # 1 (rhombohedral R counted separately by some)
    "hexagonal":     ["P"],                    # 1
    "cubic":         ["P", "I", "F"],          # 3
}

N_BRAVAIS = sum(len(v) for v in BRAVAIS_LATTICES.values())  # 14
F_BLOCK = 2 * (2 * 3 + 1)  # 14

# ═══════════════════════════════════════════════════════════════
# §4  COORDINATION NUMBERS
# ═══════════════════════════════════════════════════════════════
# The four fundamental coordination environments in crystals

COORDINATION = {
    4: {
        "geometry": "tetrahedral",
        "d4_identity": "d",
        "angle_deg": math.degrees(math.acos(-1 / (D - 1))),  # 109.47°
        "examples": ["diamond (C, Si, Ge)", "zinc blende (ZnS, GaAs)"],
        "simplex": "3-simplex in R^(d-1)",
    },
    6: {
        "geometry": "octahedral",
        "d4_identity": "C(4,2)",
        "angle_deg": 90.0,
        "examples": ["NaCl", "perovskite (B-site)", "MgO"],
        "simplex": "cross-polytope vertices in R^3",
    },
    8: {
        "geometry": "cubic (body-centred)",
        "d4_identity": "2^(d-1)",
        "angle_deg": 70.53,  # arccos(1/3)
        "examples": ["CsCl", "BCC metals (Fe, W, Cr)"],
        "simplex": "cube vertices = d-1 hypercube",
    },
    12: {
        "geometry": "close-packed",
        "d4_identity": "2·C(4,2) = |PG|-1",
        "angle_deg": 60.0,
        "examples": ["FCC metals (Al, Cu, Au)", "HCP metals (Mg, Ti, Zn)"],
        "simplex": "cuboctahedron = C(4,2)+C(4,2) arrangement",
    },
}

# ALL coordination numbers are d=4 structural
COORD_NUMBERS = sorted(COORDINATION.keys())

# ═══════════════════════════════════════════════════════════════
# §5  COMMON CRYSTAL STRUCTURES
# ═══════════════════════════════════════════════════════════════
# Atoms per unit cell for the most important structure types

STRUCTURES = {
    "BCC": {
        "atoms_per_cell": 2,
        "d4_identity": "s-block = 2(2·0+1)",
        "coordination": 8,
        "examples": ["Fe (α)", "W", "Cr", "Mo", "Na", "K"],
        "packing_fraction": math.pi * math.sqrt(3) / 8,  # 0.680
    },
    "FCC": {
        "atoms_per_cell": 4,
        "d4_identity": "d",
        "coordination": 12,
        "examples": ["Al", "Cu", "Au", "Ag", "Ni", "Pt"],
        "packing_fraction": math.pi / (3 * math.sqrt(2)),  # 0.740
    },
    "HCP": {
        "atoms_per_cell": 6,  # conventional hexagonal cell with basis
        "d4_identity": "C(4,2)",
        "coordination": 12,
        "examples": ["Mg", "Ti (α)", "Zn", "Co"],
        "packing_fraction": math.pi / (3 * math.sqrt(2)),  # 0.740
    },
    "diamond": {
        "atoms_per_cell": 8,
        "d4_identity": "2^(d-1) = octet",
        "coordination": 4,
        "examples": ["C (diamond)", "Si", "Ge"],
        "packing_fraction": math.pi * math.sqrt(3) / 16,  # 0.340
    },
    "NaCl": {
        "atoms_per_cell": 8,  # 4 Na + 4 Cl
        "d4_identity": "2^(d-1) = 2×d",
        "coordination": 6,
        "examples": ["NaCl", "MgO", "LiF", "KCl"],
        "packing_fraction": None,  # depends on radius ratio
    },
    "CsCl": {
        "atoms_per_cell": 2,
        "d4_identity": "s-block",
        "coordination": 8,
        "examples": ["CsCl", "CsBr", "NH₄Cl"],
        "packing_fraction": None,
    },
    "perovskite": {
        "atoms_per_cell": 5,  # ABO₃: 1A + 1B + 3O
        "d4_identity": "d+1 (simplex vertices)",
        "coordination": 12,  # A-site
        "examples": ["BaTiO₃", "SrTiO₃", "CaTiO₃"],
        "packing_fraction": None,
    },
    "spinel": {
        "atoms_per_cell": 56,  # AB₂O₄ × 8 formula units
        "d4_identity": "56 = 8×7 = 2^(d-1) × (C(4,2)+1)",
        "coordination": 4,  # tetrahedral A-site
        "examples": ["MgAl₂O₄", "Fe₃O₄ (magnetite)"],
        "packing_fraction": None,
    },
    "fluorite": {
        "atoms_per_cell": 12,  # 4 Ca + 8 F
        "d4_identity": "|PG|-1 = gauge bosons",
        "coordination": 8,  # cation
        "examples": ["CaF₂", "UO₂", "ZrO₂"],
        "packing_fraction": None,
    },
    "wurtzite": {
        "atoms_per_cell": 4,  # 2A + 2B in primitive
        "d4_identity": "d",
        "coordination": 4,
        "examples": ["ZnO", "GaN", "AlN", "SiC (2H)"],
        "packing_fraction": None,
    },
    "zinc_blende": {
        "atoms_per_cell": 8,  # 4A + 4B
        "d4_identity": "2^(d-1)",
        "coordination": 4,
        "examples": ["ZnS", "GaAs", "InP", "CdTe"],
        "packing_fraction": None,
    },
    "rutile": {
        "atoms_per_cell": 6,  # 2 Ti + 4 O
        "d4_identity": "C(4,2)",
        "coordination": 6,  # Ti
        "examples": ["TiO₂", "SnO₂", "MnO₂"],
        "packing_fraction": None,
    },
}

# ═══════════════════════════════════════════════════════════════
# §6  STACKING SEQUENCES
# ═══════════════════════════════════════════════════════════════
# Close-packed stacking in d-1 = 3 spatial dimensions

STACKING = {
    "FCC": {
        "sequence": "ABCABC...",
        "period": 3,  # = q = d-1
        "label": "cubic close-packed",
    },
    "HCP": {
        "sequence": "ABAB...",
        "period": 2,  # = s-block
        "label": "hexagonal close-packed",
    },
    "DHCP": {
        "sequence": "ABACABAC...",
        "period": 4,  # = d
        "label": "double hexagonal",
    },
    "9R": {
        "sequence": "ABCBCACAB...",
        "period": 9,  # = q²
        "label": "9-layer rhombohedral",
    },
}

# ═══════════════════════════════════════════════════════════════
# §7  BOND ANGLES FROM d=4
# ═══════════════════════════════════════════════════════════════
# The regular n-simplex in R^n has internal angle arccos(-1/n)

TETRAHEDRAL_ANGLE = math.degrees(math.acos(-1 / (D - 1)))  # 109.4712°
EXPERIMENTAL_TETRAHEDRAL = 109.4712  # ±0.01°

# VSEPR geometries from simplex embedding
VSEPR_ANGLES = {
    2: {"name": "linear", "angle": 180.0, "simplex": "1-simplex"},
    3: {"name": "trigonal planar", "angle": 120.0, "simplex": "2-simplex"},
    4: {"name": "tetrahedral", "angle": TETRAHEDRAL_ANGLE, "simplex": "3-simplex"},
}

# ═══════════════════════════════════════════════════════════════
# §8  FORMULA UNIT ANALYSIS
# ═══════════════════════════════════════════════════════════════
# Common mineral/ceramic formula unit atom counts

FORMULA_UNITS = {
    "H2O":       {"atoms": 3,  "d4": "d-1 = q"},
    "NaCl":      {"atoms": 2,  "d4": "s-block"},
    "CaF2":      {"atoms": 3,  "d4": "d-1 = q"},
    "SiO2":      {"atoms": 3,  "d4": "d-1 = q"},
    "TiO2":      {"atoms": 3,  "d4": "d-1 = q"},
    "Al2O3":     {"atoms": 5,  "d4": "d+1"},
    "Fe2O3":     {"atoms": 5,  "d4": "d+1"},
    "BaTiO3":    {"atoms": 5,  "d4": "d+1 (perovskite)"},
    "SrTiO3":    {"atoms": 5,  "d4": "d+1 (perovskite)"},
    "MgAl2O4":   {"atoms": 7,  "d4": "C(4,2)+1 (spinel)"},
    "YBa2Cu3O7": {"atoms": 13, "d4": "|PG(2,F₃)| (YBCO)"},
    "Fe3O4":     {"atoms": 7,  "d4": "C(4,2)+1 (magnetite)"},
    "CaCO3":     {"atoms": 5,  "d4": "d+1 (calcite)"},
}

# Count how many hit d=4 structural numbers
_structural = glyphs.STRUCTURAL_NUMBERS
FORMULA_HIT_COUNT = sum(
    1 for v in FORMULA_UNITS.values()
    if v["atoms"] in _structural
)


def classify_structure(formula_str):
    """Classify a crystal structure formula through PG(2,F₃).

    Uses the formula parser + crystallographic knowledge.
    """
    from . import decompose as dec

    result = dec.decompose_formula(formula_str)

    # Add crystallographic analysis
    counts = result["step1_project"]["counts"]
    total = result["step1_project"]["total_atoms"]

    # Match to known structure types
    matched_structures = []
    for name, struct in STRUCTURES.items():
        if struct["atoms_per_cell"] == total:
            matched_structures.append(name)

    # Coordination analysis
    coord_matches = []
    for cn, info in COORDINATION.items():
        if cn in (total, sum(counts.values())):
            coord_matches.append(info)

    result["crystallography"] = {
        "matched_structures": matched_structures,
        "formula_unit_atoms": total,
        "formula_d4": glyphs.identify_number(total),
        "coord_matches": [c["geometry"] for c in coord_matches],
    }

    return result
