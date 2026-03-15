"""THE unified decomposition engine.

One function. Any domain. Same geometry.

Input: chemical formula, physical constant, material specification.
Output: complete d=4 geometric decomposition.

This is what 140 gap scripts converge to:
  PROJECT → DECOMPOSE → SNAP → COMPOSE → VERIFY
applied to any input, returning the same structured result.
"""

import math

from . import pg2f3
from . import glyphs
from . import composer
from . import formula as fml

# ═══════════════════════════════════════════════════════════════
# VERTEX NORM (Layer 4 — VERIFICATION)
# ═══════════════════════════════════════════════════════════════

D = pg2f3.D
VERTEX_NORM = 101 / 24  # = d + (d+1)/d! = 4 + 5/24
SL2CFOAM_MEASURED = 4.2083012683
VERTEX_PPM = abs(VERTEX_NORM - SL2CFOAM_MEASURED) / VERTEX_NORM * 1e6


def verify_101_24():
    """Verify the 101/24 vertex norm to < 10 ppm."""
    return VERTEX_PPM < 10.0


# ═══════════════════════════════════════════════════════════════
# FORMULA DECOMPOSITION
# ═══════════════════════════════════════════════════════════════


def decompose_formula(formula_str):
    """Full d=4 decomposition of any chemical formula.

    5-step protocol:
      1. PROJECT:   parse formula, map to element counts and Z values
      2. DECOMPOSE:  spectral projection of key numbers
      3. SNAP:       identify d=4 structural matches
      4. COMPOSE:    tanh composition of all identified σ-values
      5. VERIFY:     101/24 vertex norm check

    Returns a structured result dict.
    """
    # ── STEP 1: PROJECT ──
    counts = fml.parse(formula_str)
    total = fml.total_atoms(counts)
    heavy = fml.heavy_atoms(counts)
    electrons = fml.total_electrons(counts)
    blocks = fml.block_distribution(counts)
    z_values = fml.element_z_values(counts)

    projection = {
        "formula": formula_str,
        "counts": counts,
        "total_atoms": total,
        "heavy_atoms": heavy,
        "total_electrons": electrons,
        "block_distribution": blocks,
        "element_Z": z_values,
        "n_elements": len(counts),
    }

    # ── STEP 2: DECOMPOSE ──
    # Spectral decomposition of total atom count
    c0_total, cp_total, cm_total = pg2f3.spectral_project(total)
    # Spectral decomposition of heavy atom count
    c0_heavy, cp_heavy, cm_heavy = pg2f3.spectral_project(heavy)
    # Spectral decomposition of electron count
    c0_elec, cp_elec, cm_elec = pg2f3.spectral_project(electrons)

    spectral = {
        "total_atoms": {
            "c0": round(c0_total, 6),
            "c_plus": round(cp_total, 6),
            "c_minus": round(cm_total, 6),
            "verified": pg2f3.verify_decomposition(
                c0_total, cp_total, cm_total, total
            ),
        },
        "heavy_atoms": {
            "c0": round(c0_heavy, 6),
            "c_plus": round(cp_heavy, 6),
            "c_minus": round(cm_heavy, 6),
            "verified": pg2f3.verify_decomposition(
                c0_heavy, cp_heavy, cm_heavy, heavy
            ),
        },
        "electrons": {
            "c0": round(c0_elec, 6),
            "c_plus": round(cp_elec, 6),
            "c_minus": round(cm_elec, 6),
            "verified": pg2f3.verify_decomposition(
                c0_elec, cp_elec, cm_elec, electrons
            ),
        },
    }

    # ── STEP 3: SNAP ──
    # Identify every count as d=4 structural number
    d4_hits = {}
    d4_hit_count = 0
    total_counts = 0

    # Check total atoms
    total_id = glyphs.identify_number(total)
    if total_id:
        d4_hits["total_atoms"] = total_id
        d4_hit_count += 1
    total_counts += 1

    # Check heavy atoms
    heavy_id = glyphs.identify_number(heavy)
    if heavy_id:
        d4_hits["heavy_atoms"] = heavy_id
        d4_hit_count += 1
    total_counts += 1

    # Check each element count
    for elem, count in counts.items():
        elem_id = glyphs.identify_number(count)
        if elem_id:
            d4_hits[f"count_{elem}"] = elem_id
            d4_hit_count += 1
        total_counts += 1

    # Check each atomic number Z
    for elem, z in z_values.items():
        z_id = glyphs.identify_number(z)
        if z_id:
            d4_hits[f"Z_{elem}"] = z_id

    # Check element count ratios
    ratio_matches = []
    elem_list = list(counts.keys())
    for i in range(len(elem_list)):
        for j in range(i + 1, len(elem_list)):
            e1, e2 = elem_list[i], elem_list[j]
            matches = glyphs.find_ratio_match(counts[e1], counts[e2])
            for m in matches:
                m["elements"] = f"{e1}/{e2}"
                ratio_matches.append(m)
            # Also check reverse
            matches_rev = glyphs.find_ratio_match(counts[e2], counts[e1])
            for m in matches_rev:
                m["elements"] = f"{e2}/{e1}"
                ratio_matches.append(m)

    # Classify each count
    classifications = {}
    for elem, count in counts.items():
        ids = glyphs.classify_count(count)
        if ids:
            classifications[elem] = {
                "count": count,
                "identities": ids,
            }

    # Total and heavy classifications
    total_class = glyphs.classify_count(total)
    heavy_class = glyphs.classify_count(heavy)

    # Glyph snap for ratios
    glyph_snaps = []
    if total > 0 and heavy > 0:
        ratio = heavy / total
        snap = glyphs.snap_to_glyph(ratio)
        if snap:
            glyph_snaps.append({
                "quantity": "heavy/total ratio",
                "value": round(ratio, 6),
                "glyph": snap[0],
                "glyph_value": snap[1],
                "residual": round(snap[2], 6),
            })

    snap_result = {
        "d4_hits": d4_hits,
        "hit_count": d4_hit_count,
        "total_checked": total_counts,
        "hit_rate": round(d4_hit_count / max(total_counts, 1), 4),
        "ratio_matches": ratio_matches,
        "classifications": classifications,
        "total_class": total_class,
        "heavy_class": heavy_class,
        "glyph_snaps": glyph_snaps,
    }

    # ── STEP 4: COMPOSE ──
    # Map identified structural numbers to σ-space
    sigma_values = []
    for elem, count in counts.items():
        if count > 0:
            # Each element contributes atanh(count/total) bounded response
            frac = count / total
            if frac < 1.0:
                sigma_values.append(math.atanh(frac))

    if sigma_values:
        composed_delta_s = composer.compress_chain(sigma_values)
        committed, remaining = composer.response_budget(sum(sigma_values))
    else:
        composed_delta_s = 0.0
        committed, remaining = 0.0, 1.0

    composition = {
        "n_components": len(sigma_values),
        "sigma_values": [round(s, 6) for s in sigma_values],
        "sigma_total": round(sum(sigma_values), 6),
        "delta_s": round(composed_delta_s, 6),
        "committed_fraction": round(committed, 6),
        "remaining_capacity": round(remaining, 6),
        "near_emergence": abs(composed_delta_s - composer.EMERGENCE) < 0.05,
    }

    # ── STEP 5: VERIFY ──
    verification = {
        "vertex_norm": VERTEX_NORM,
        "vertex_ppm": round(VERTEX_PPM, 1),
        "vertex_pass": verify_101_24(),
        "spectral_verified": all(
            v["verified"] for v in spectral.values()
        ),
        "protocol_complete": True,
    }

    # ── EMBEDDING SCORE ──
    # How deeply does this formula embed in d=4?
    # Score components:
    #   1. What fraction of element counts are d=4 structural?
    #   2. Are total/heavy atoms structural?
    #   3. Do element ratios match known glyphs?
    #   4. Do atomic numbers Z have d=4 identities?

    z_hits = sum(1 for elem in z_values
                 if glyphs.identify_number(z_values[elem]) is not None)
    z_total = len(z_values)

    embedding_score = {
        "count_hit_rate": snap_result["hit_rate"],
        "total_structural": total_id is not None,
        "heavy_structural": heavy_id is not None,
        "n_ratio_matches": len(ratio_matches),
        "n_glyph_snaps": len(glyph_snaps),
        "z_hit_rate": round(z_hits / max(z_total, 1), 4),
        "depth": _compute_depth(snap_result, total_id, heavy_id,
                                ratio_matches, z_hits, z_total),
    }

    return {
        "step1_project": projection,
        "step2_decompose": spectral,
        "step3_snap": snap_result,
        "step4_compose": composition,
        "step5_verify": verification,
        "embedding": embedding_score,
    }


def _compute_depth(snap, total_id, heavy_id, ratios, z_hits, z_total):
    """Compute embedding depth score (0.0 to 1.0).

    1.0 = every count, total, heavy, ratio, and Z is d=4 structural.
    0.0 = nothing matches.
    """
    scores = []

    # Count hit rate (weight 3)
    scores.extend([snap["hit_rate"]] * 3)

    # Total atoms structural (weight 2)
    scores.extend([1.0 if total_id else 0.0] * 2)

    # Heavy atoms structural (weight 2)
    scores.extend([1.0 if heavy_id else 0.0] * 2)

    # Ratio matches (weight 1)
    scores.append(min(len(ratios) / 3, 1.0))

    # Z values (weight 2)
    scores.extend([z_hits / max(z_total, 1)] * 2)

    return round(sum(scores) / len(scores), 4)


# ═══════════════════════════════════════════════════════════════
# CONSTANT DECOMPOSITION
# ═══════════════════════════════════════════════════════════════


def decompose_constant(name, value):
    """Decompose a physical constant through the protocol.

    Works for: coupling constants, masses, cosmological parameters.
    """
    # Step 1: identify in anchor dictionary
    anchor = glyphs.identify_number(value)

    # Step 2: spectral project
    c0, cp, cm = pg2f3.spectral_project(value)

    # Step 3: glyph snap
    snap = glyphs.snap_to_glyph(value) if isinstance(value, float) else None

    # Classify
    classifications = glyphs.classify_count(value) if isinstance(value, int) else []

    # Step 4: compose (single value)
    if isinstance(value, (int, float)) and abs(value) < 1:
        sigma = composer.decompress(value)
        delta_s = value
    elif isinstance(value, (int, float)) and value > 0:
        # For values > 1, use reciprocal
        recip = 1 / value
        sigma = composer.decompress(recip) if recip < 1 else math.log(value)
        delta_s = math.tanh(sigma)
    else:
        sigma = 0.0
        delta_s = 0.0

    # Step 5: verify
    verification = {
        "vertex_norm": VERTEX_NORM,
        "vertex_ppm": round(VERTEX_PPM, 1),
        "vertex_pass": verify_101_24(),
    }

    return {
        "name": name,
        "value": value,
        "anchor_match": anchor,
        "spectral": {
            "c0": round(c0, 6), "c_plus": round(cp, 6), "c_minus": round(cm, 6),
        },
        "glyph_snap": snap,
        "classifications": classifications,
        "sigma": round(sigma, 6),
        "delta_s": round(delta_s, 6),
        "verification": verification,
    }


# ═══════════════════════════════════════════════════════════════
# BATCH DECOMPOSITION
# ═══════════════════════════════════════════════════════════════


def decompose_batch(formulas):
    """Decompose a list of formulas. Returns list of results."""
    return [decompose_formula(f) for f in formulas]


def compare(formula_a, formula_b):
    """Compare two formulas' d=4 embeddings.

    Returns shared structural numbers and divergence points.
    """
    result_a = decompose_formula(formula_a)
    result_b = decompose_formula(formula_b)

    # Find shared d=4 hits
    hits_a = set(result_a["step3_snap"]["d4_hits"].keys())
    hits_b = set(result_b["step3_snap"]["d4_hits"].keys())
    shared = hits_a & hits_b
    unique_a = hits_a - hits_b
    unique_b = hits_b - hits_a

    return {
        "formula_a": formula_a,
        "formula_b": formula_b,
        "depth_a": result_a["embedding"]["depth"],
        "depth_b": result_b["embedding"]["depth"],
        "shared_hits": list(shared),
        "unique_to_a": list(unique_a),
        "unique_to_b": list(unique_b),
        "total_a": result_a["step1_project"]["total_atoms"],
        "total_b": result_b["step1_project"]["total_atoms"],
        "same_total": (result_a["step1_project"]["total_atoms"]
                       == result_b["step1_project"]["total_atoms"]),
    }
