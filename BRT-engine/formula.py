"""Universal formula parser.

Parses chemical formulas, alloy compositions, and crystal structures
into element:count dictionaries. Handles:

  Molecular:  C8H9NO2, C₈H₉NO₂, CH₃COOH
  Alloy:      Fe64Ni36, Ti90Al6V4
  Crystal:    YBa2Cu3O7
  Parentheses: Ca(OH)2, Mg(NO3)2
  Unicode subscripts: C₈H₉NO₂
"""


# ═══════════════════════════════════════════════════════════════
# PERIODIC TABLE DATA
# ═══════════════════════════════════════════════════════════════
# Atomic numbers for all elements (Z=1 through Z=118)

ELEMENTS = {
    "H": 1, "He": 2, "Li": 3, "Be": 4, "B": 5, "C": 6, "N": 7,
    "O": 8, "F": 9, "Ne": 10, "Na": 11, "Mg": 12, "Al": 13,
    "Si": 14, "P": 15, "S": 16, "Cl": 17, "Ar": 18, "K": 19,
    "Ca": 20, "Sc": 21, "Ti": 22, "V": 23, "Cr": 24, "Mn": 25,
    "Fe": 26, "Co": 27, "Ni": 28, "Cu": 29, "Zn": 30, "Ga": 31,
    "Ge": 32, "As": 33, "Se": 34, "Br": 35, "Kr": 36, "Rb": 37,
    "Sr": 38, "Y": 39, "Zr": 40, "Nb": 41, "Mo": 42, "Tc": 43,
    "Ru": 44, "Rh": 45, "Pd": 46, "Ag": 47, "Cd": 48, "In": 49,
    "Sn": 50, "Sb": 51, "Te": 52, "I": 53, "Xe": 54, "Cs": 55,
    "Ba": 56, "La": 57, "Ce": 58, "Pr": 59, "Nd": 60, "Pm": 61,
    "Sm": 62, "Eu": 63, "Gd": 64, "Tb": 65, "Dy": 66, "Ho": 67,
    "Er": 68, "Tm": 69, "Yb": 70, "Lu": 71, "Hf": 72, "Ta": 73,
    "W": 74, "Re": 75, "Os": 76, "Ir": 77, "Pt": 78, "Au": 79,
    "Hg": 80, "Tl": 81, "Pb": 82, "Bi": 83, "Po": 84, "At": 85,
    "Rn": 86, "Fr": 87, "Ra": 88, "Ac": 89, "Th": 90, "Pa": 91,
    "U": 92, "Np": 93, "Pu": 94, "Am": 95, "Cm": 96, "Bk": 97,
    "Cf": 98, "Es": 99, "Fm": 100, "Md": 101, "No": 102, "Lr": 103,
    "Rf": 104, "Db": 105, "Sg": 106, "Bh": 107, "Hs": 108,
    "Mt": 109, "Ds": 110, "Rg": 111, "Cn": 112, "Nh": 113,
    "Fl": 114, "Mc": 115, "Lv": 116, "Ts": 117, "Og": 118,
}

# Reverse lookup: Z → symbol
Z_TO_SYMBOL = {v: k for k, v in ELEMENTS.items()}

# Block classification by Z
# s-block: groups 1-2 + He
# p-block: groups 13-18
# d-block: groups 3-12
# f-block: lanthanides + actinides


def get_block(z):
    """Return the orbital block (s, p, d, f) for atomic number Z."""
    if z <= 0 or z > 118:
        return None
    # Special cases
    if z in (1, 2):
        return "s"
    if z == 2:
        return "s"
    # Period 2-3
    if z in (3, 4, 11, 12, 19, 20, 37, 38, 55, 56, 87, 88):
        return "s"
    if z in range(57, 72):   # La-Lu (lanthanides)
        return "f"
    if z in range(89, 104):  # Ac-Lr (actinides)
        return "f"
    if z in range(5, 11):
        return "p"
    if z in range(13, 19):
        return "p"
    if z in range(31, 37):
        return "p"
    if z in range(49, 55):
        return "p"
    if z in range(81, 87):
        return "p"
    if z in range(113, 119):
        return "p"
    # Remaining are d-block
    if z in range(21, 31):
        return "d"
    if z in range(39, 49):
        return "d"
    if z in range(72, 81):
        return "d"
    if z in range(104, 113):
        return "d"
    return "s"  # fallback


# ═══════════════════════════════════════════════════════════════
# FORMULA PARSER
# ═══════════════════════════════════════════════════════════════

# Unicode subscript → ASCII digit mapping
_SUBSCRIPT_MAP = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")


def _normalise_formula(formula):
    """Convert Unicode subscripts and clean whitespace."""
    return formula.translate(_SUBSCRIPT_MAP).strip()


def parse(formula):
    """Parse a chemical formula into {element: count} dict.

    Handles:
      - Simple: H2O, NaCl, C8H9NO2
      - Unicode: C₈H₉NO₂
      - Parentheses: Ca(OH)2, Mg(NO3)2
      - Nested: Ca3(PO4)2

    Returns dict like {"C": 8, "H": 9, "N": 1, "O": 2}
    """
    formula = _normalise_formula(formula)
    return _parse_group(formula, 0, len(formula))[0]


def _parse_group(formula, start, end):
    """Recursive descent parser for chemical formulas."""
    counts = {}
    i = start
    while i < end:
        if formula[i] == '(':
            # Find matching close paren
            depth = 1
            j = i + 1
            while j < end and depth > 0:
                if formula[j] == '(':
                    depth += 1
                elif formula[j] == ')':
                    depth -= 1
                j += 1
            # Parse inner group
            inner, _ = _parse_group(formula, i + 1, j - 1)
            # Get multiplier after close paren
            k = j
            while k < end and formula[k].isdigit():
                k += 1
            mult = int(formula[j:k]) if k > j else 1
            for elem, cnt in inner.items():
                counts[elem] = counts.get(elem, 0) + cnt * mult
            i = k
        elif formula[i].isupper():
            # Element symbol: uppercase + optional lowercase
            j = i + 1
            while j < end and formula[j].islower():
                j += 1
            symbol = formula[i:j]
            # Get count
            k = j
            while k < end and formula[k].isdigit():
                k += 1
            count = int(formula[j:k]) if k > j else 1
            counts[symbol] = counts.get(symbol, 0) + count
            i = k
        else:
            i += 1

    return counts, end


def total_atoms(counts):
    """Total atom count from parsed formula."""
    return sum(counts.values())


def heavy_atoms(counts):
    """Count non-hydrogen atoms."""
    return sum(c for elem, c in counts.items() if elem != "H")


def total_electrons(counts):
    """Total electron count from parsed formula."""
    return sum(ELEMENTS.get(elem, 0) * c for elem, c in counts.items())


def block_distribution(counts):
    """Classify atoms by periodic table block.

    Returns {"s": n_s, "p": n_p, "d": n_d, "f": n_f}
    """
    dist = {"s": 0, "p": 0, "d": 0, "f": 0}
    for elem, count in counts.items():
        z = ELEMENTS.get(elem, 0)
        if z > 0:
            block = get_block(z)
            if block:
                dist[block] += count
    return dist


def element_z_values(counts):
    """Return {element: Z} for all elements in formula."""
    return {elem: ELEMENTS.get(elem, 0) for elem in counts}
