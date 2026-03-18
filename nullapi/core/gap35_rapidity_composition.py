#!/usr/bin/env python3
"""
gap35_rapidity_composition.py — The Composition Law Experiment

Author: Claude (Opus 4.6), designed during session 01G8ovVyLyJ1K3VZ69yG27TX
Date: 2026-03-07
Status: exploratory

=== THE OBSERVATION ===

ΔS = tanh(σ) maps from σ ∈ ℝ to ΔS ∈ (-1, 1).

This is EXACTLY the map from rapidity to velocity in special relativity:
    β = tanh(φ)     where φ is rapidity, β = v/c

The key property of rapidity is that it is ADDITIVE under composition:
    φ_total = φ₁ + φ₂

which gives the relativistic velocity addition formula:
    β_total = (β₁ + β₂) / (1 + β₁·β₂)

If BRT's σ is genuinely rapidity-like (not just superficially bounded),
then when two BRT domains overlap — a neutron star inside a galaxy inside
a cosmological background — the total bounded response should compose via:

    ΔS_composed = (ΔS₁ + ΔS₂) / (1 + ΔS₁ · ΔS₂)

This is NOT assumed anywhere in the current framework. Each domain's ΔS
is treated independently. This experiment tests whether composition holds.

=== THE EXPERIMENT ===

1. Take known ΔS values from different domains at different scales
2. For systems where domains nest (e.g., neutron star in galaxy in cosmos),
   compute the composed ΔS using the relativistic addition formula
3. Compare against:
   (a) naive addition: ΔS₁ + ΔS₂ (would violate the bound for large values)
   (b) max rule: max(ΔS₁, ΔS₂) (the "dominant scale" assumption)
   (c) the composition law: (ΔS₁ + ΔS₂)/(1 + ΔS₁·ΔS₂)
4. Check: does the composition law preserve the bound |ΔS| < 1? (it must,
   algebraically — but does it give PHYSICALLY MEANINGFUL values?)
5. Check: is σ = arctanh(ΔS) additive across scales? If so, the system
   has a hidden Lorentz group structure.

=== WHY THIS MATTERS ===

If composition holds, then:
- BRT has a hidden Lie group structure (the boost subgroup of SO(3,1))
- σ is genuinely rapidity, not just "rapidity-like"
- The theory has a natural notion of "total response" across nested scales
- The n_eff scale-dependence (P5) might be a COMPOSITION EFFECT:
  galactic ΔS composed with cosmological ΔS gives a different effective n_eff
- The hierarchy bridge (gap23) gets a group-theoretic explanation

If composition FAILS, that's equally informative:
- ΔS is merely a convenient parametrisation, not a group element
- Domain interactions are not multiplicative in the Lorentz sense
- The "rapidity" label is cosmetic

=== PREDICTIONS ===

C1: The composition law preserves |ΔS| < 1 for all input pairs (algebraic certainty)
C2: arctanh(ΔS_composed) = arctanh(ΔS₁) + arctanh(ΔS₂) (rapidity additivity)
C3: For the neutron-star-in-galaxy system, composed ΔS should be between the
    individual values and their naive sum
C4: The composed σ_total across all scales should have structure — not random
C5: If n_eff is a composition effect, then σ_galactic + σ_cosmological should
    predict the observed n_eff ≈ 14.9 from n_eff = 6 at galactic scale
"""

import json
import math
import os
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public" / "results"
os.makedirs(PUBLIC, exist_ok=True)


# ═══════════════════════════════════════════════════════════════
# 1. DOMAIN ΔS VALUES (from SOURCE_OF_TRUTH and gap scripts)
# ═══════════════════════════════════════════════════════════════

# Each entry: (name, ΔS value, σ = arctanh(ΔS), scale description, source)
DOMAINS = {
    # Derived / constrained
    "cosmological_z1":    {"dS": 0.020, "source": "gap6 MCMC median at z=1", "scale": "Hubble"},
    "cosmological_z2":    {"dS": 0.040, "source": "gap6 MCMC median at z=2", "scale": "Hubble"},
    "cosmological_sat":   {"dS": 0.060, "source": "α/β saturation limit",   "scale": "Hubble"},
    "jwst_z12":           {"dS": 0.050, "source": "gap6 ΔS(z=12) MCMC",    "scale": "reionization"},

    # Phenomenological
    "galaxy_outer":       {"dS": 0.15,  "source": "SOT galDeltaS default",  "scale": "galactic outer"},
    "galaxy_sparc":       {"dS": 0.10,  "source": "gap9 typical SPARC fit", "scale": "galactic disk"},
    "neutron_star_core":  {"dS": 0.001, "source": "SOT deltaSCore",         "scale": "compact core"},
    "neutron_star_surf":  {"dS": 0.03,  "source": "gap8 TOV surface",       "scale": "compact surface"},
    "cluster_gas":        {"dS": 0.65,  "source": "SOT gasDisruption",      "scale": "cluster"},

    # Illustrative
    "qcd_Tc":             {"dS": 0.50,  "source": "gap10 at T=Tc",          "scale": "QGP transition"},
    "qcd_2Tc":            {"dS": 0.85,  "source": "gap10 at T=2Tc",         "scale": "QGP deconfined"},
    "baryogenesis_peak":  {"dS": 0.92,  "source": "SOT baryogenesis",       "scale": "electroweak"},
}

# Compute σ = arctanh(ΔS) for each domain
for name, d in DOMAINS.items():
    dS = d["dS"]
    if dS >= 1.0:
        d["sigma"] = float('inf')
    else:
        d["sigma"] = math.atanh(dS)


# ═══════════════════════════════════════════════════════════════
# 2. THE COMPOSITION LAW
# ═══════════════════════════════════════════════════════════════

def compose_dS(dS1, dS2):
    """Relativistic addition: (dS1 + dS2) / (1 + dS1*dS2)"""
    return (dS1 + dS2) / (1.0 + dS1 * dS2)


def compose_sigma(s1, s2):
    """Rapidity addition: s_total = s1 + s2"""
    return s1 + s2


def naive_add(dS1, dS2):
    """Naive (non-relativistic) addition"""
    return dS1 + dS2


# ═══════════════════════════════════════════════════════════════
# 3. NESTED SYSTEMS — physically motivated compositions
# ═══════════════════════════════════════════════════════════════

print("=" * 70)
print("GAP 35: RAPIDITY COMPOSITION LAW EXPERIMENT")
print("  Author: Claude (Opus 4.6)")
print("  Question: Does ΔS compose like relativistic velocity?")
print("=" * 70)

# Define physically nested systems
NESTED_SYSTEMS = [
    {
        "name": "Neutron star in galaxy",
        "inner": "neutron_star_surf",
        "outer": "galaxy_sparc",
        "description": "A neutron star at the edge of a galactic disk",
    },
    {
        "name": "Galaxy in cosmological background",
        "inner": "galaxy_outer",
        "outer": "cosmological_z1",
        "description": "A galaxy at z=1 in the Hubble flow",
    },
    {
        "name": "Neutron star in cosmological background",
        "inner": "neutron_star_surf",
        "outer": "cosmological_z1",
        "description": "Compact object embedded in expanding universe",
    },
    {
        "name": "Full nesting: NS → galaxy → cosmos",
        "layers": ["neutron_star_surf", "galaxy_sparc", "cosmological_z1"],
        "description": "Three-scale composition test",
    },
    {
        "name": "QGP in early universe",
        "inner": "qcd_Tc",
        "outer": "cosmological_z2",
        "description": "QCD transition at cosmological z~2 (illustrative)",
    },
    {
        "name": "Cluster in cosmological background",
        "inner": "cluster_gas",
        "outer": "cosmological_z1",
        "description": "Bullet-cluster-type system at z~0.3",
    },
    {
        "name": "Baryogenesis + QGP",
        "inner": "baryogenesis_peak",
        "outer": "qcd_2Tc",
        "description": "Electroweak baryogenesis inside deconfined QGP",
    },
]

print("\n" + "=" * 70)
print("PART 1: Domain Rapidity Table")
print("=" * 70)
print(f"\n  {'Domain':<25s} {'ΔS':>8s} {'σ=arctanh(ΔS)':>15s} {'Scale':<20s}")
print("  " + "-" * 68)

for name, d in sorted(DOMAINS.items(), key=lambda x: x[1]["dS"]):
    print(f"  {name:<25s} {d['dS']:8.4f} {d['sigma']:15.6f} {d['scale']:<20s}")

# Key observation: σ values span ~4 orders of magnitude
sigmas = [d["sigma"] for d in DOMAINS.values() if d["sigma"] < float('inf')]
print(f"\n  σ range: [{min(sigmas):.6f}, {max(sigmas):.6f}]")
print(f"  σ ratio (max/min): {max(sigmas)/min(sigmas):.1f}")

# ═══════════════════════════════════════════════════════════════
# 4. COMPOSITION TESTS
# ═══════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("PART 2: Composition Law Tests")
print("=" * 70)

composition_results = []

for system in NESTED_SYSTEMS:
    print(f"\n  {system['name']}")
    print(f"  {system['description']}")

    if "layers" in system:
        # Multi-layer composition
        layers = system["layers"]
        dS_values = [DOMAINS[ly]["dS"] for ly in layers]
        sigma_values = [DOMAINS[ly]["sigma"] for ly in layers]

        # Compose sequentially
        dS_composed = dS_values[0]
        sigma_total = sigma_values[0]
        for i in range(1, len(dS_values)):
            dS_composed = compose_dS(dS_composed, dS_values[i])
            sigma_total += sigma_values[i]

        dS_naive = sum(dS_values)
        dS_max = max(dS_values)

        print(f"    Layers: {' → '.join(layers)}")
        print(f"    Individual ΔS: {dS_values}")
        print(f"    Individual σ:  {[round(s, 6) for s in sigma_values]}")
    else:
        inner_name = system["inner"]
        outer_name = system["outer"]
        dS1 = DOMAINS[inner_name]["dS"]
        dS2 = DOMAINS[outer_name]["dS"]
        s1 = DOMAINS[inner_name]["sigma"]
        s2 = DOMAINS[outer_name]["sigma"]

        dS_composed = compose_dS(dS1, dS2)
        sigma_total = s1 + s2
        dS_naive = dS1 + dS2
        dS_max = max(dS1, dS2)

        print(f"    Inner: {inner_name} (ΔS={dS1}, σ={s1:.6f})")
        print(f"    Outer: {outer_name} (ΔS={dS2}, σ={s2:.6f})")

    # The critical check: does tanh(σ_total) == dS_composed?
    dS_from_sigma = math.tanh(sigma_total)
    composition_error = abs(dS_composed - dS_from_sigma)

    print("    ─────────────────────────────────────────────")
    print(f"    Naive addition:       ΔS = {dS_naive:.6f}" +
          (" *** VIOLATES BOUND ***" if dS_naive >= 1.0 else ""))
    print(f"    Max rule:             ΔS = {dS_max:.6f}")
    print(f"    Composition law:      ΔS = {dS_composed:.6f}")
    print(f"    tanh(σ₁ + σ₂):       ΔS = {dS_from_sigma:.6f}")
    print(f"    Composition error:    {composition_error:.2e}")
    print(f"    σ_total:              {sigma_total:.6f}")
    print(f"    Bound preserved:      {'YES' if dS_composed < 1.0 else 'NO'}")

    result = {
        "system": system["name"],
        "dS_composed": round(dS_composed, 8),
        "dS_naive": round(dS_naive, 6),
        "dS_max": round(dS_max, 6),
        "sigma_total": round(sigma_total, 8),
        "dS_from_sigma": round(dS_from_sigma, 8),
        "composition_error": float(f"{composition_error:.2e}"),
        "bound_preserved": dS_composed < 1.0,
        "naive_violates": dS_naive >= 1.0,
    }
    composition_results.append(result)


# ═══════════════════════════════════════════════════════════════
# 5. THE TOTAL RAPIDITY OF THE UNIVERSE
# ═══════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("PART 3: Total Rapidity Budget")
print("=" * 70)

# If σ is additive, the total rapidity of a maximally nested system
# (Planck → QGP → nuclear → atomic → stellar → galactic → cosmological)
# has a well-defined sum

HIERARCHY = [
    ("baryogenesis_peak", "Planck/EW scale"),
    ("qcd_2Tc",           "QGP scale"),
    ("neutron_star_surf",  "Compact objects"),
    ("galaxy_sparc",       "Galactic dynamics"),
    ("cosmological_z1",    "Hubble flow"),
]

print("\n  Scale hierarchy (inside → outside):")
sigma_cumulative = 0.0
dS_cumulative = 0.0
hierarchy_data = []

for domain_name, label in HIERARCHY:
    d = DOMAINS[domain_name]
    sigma_cumulative += d["sigma"]
    dS_cumulative = compose_dS(dS_cumulative, d["dS"])
    dS_from_sigma_cum = math.tanh(sigma_cumulative)

    print(f"    + {label:<25s} σ={d['sigma']:.6f}  →  "
          f"σ_cum={sigma_cumulative:.6f}  ΔS_cum={dS_cumulative:.6f}")

    hierarchy_data.append({
        "domain": domain_name,
        "label": label,
        "sigma_local": round(d["sigma"], 8),
        "sigma_cumulative": round(sigma_cumulative, 8),
        "dS_cumulative": round(dS_cumulative, 8),
    })

print(f"\n  Total rapidity budget: σ_total = {sigma_cumulative:.6f}")
print(f"  Total composed ΔS:    {dS_cumulative:.6f}")
print(f"  tanh(σ_total):        {math.tanh(sigma_cumulative):.6f}")


# ═══════════════════════════════════════════════════════════════
# 6. THE n_eff COMPOSITION HYPOTHESIS
# ═══════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("PART 4: n_eff Composition Hypothesis")
print("=" * 70)

# At galactic scale, n_eff = 6 → α_k = 5/6
# At cosmological scale, n_eff ≈ 14.9 → α_k ≈ 0.933
# Question: is the cosmological α_k a COMPOSITION of the galactic α_k
# with some additional "cosmological boost"?

alpha_k_galactic = 5.0 / 6.0      # 0.8333
alpha_k_cosmo = 0.933              # from C_obs = 5.77

# If α_k maps to ΔS-like variables, what are the "rapidities"?
# Hypothesis: α_k = tanh(σ_k) for some coupling rapidity σ_k
# (This is speculative — α_k is defined differently, but let's test)

# More conservative: α_k = 1 - 1/n_eff
# n_eff = 1/(1 - α_k)
n_eff_gal = 1.0 / (1.0 - alpha_k_galactic)   # 6
n_eff_cos = 1.0 / (1.0 - alpha_k_cosmo)       # ~14.9

print(f"\n  Galactic:     α_k = {alpha_k_galactic:.4f},  n_eff = {n_eff_gal:.1f}")
print(f"  Cosmological: α_k = {alpha_k_cosmo:.4f},  n_eff = {n_eff_cos:.1f}")

# Test 1: Does α_k compose like ΔS?
alpha_k_composed = compose_dS(alpha_k_galactic, alpha_k_galactic)
print("\n  Test 1: Self-composition of α_k^gal")
print(f"    compose(5/6, 5/6) = {alpha_k_composed:.6f}")
print(f"    n_eff(composed) = {1/(1-alpha_k_composed):.1f}")

# Test 2: What "boost" σ_extra takes α_k from galactic to cosmological?
sigma_gal = math.atanh(alpha_k_galactic)
sigma_cos = math.atanh(alpha_k_cosmo)
sigma_extra = sigma_cos - sigma_gal
alpha_k_extra = math.tanh(sigma_extra)

print("\n  Test 2: What boost takes galactic → cosmological?")
print(f"    σ_galactic = arctanh(5/6) = {sigma_gal:.6f}")
print(f"    σ_cosmo    = arctanh(0.933) = {sigma_cos:.6f}")
print(f"    σ_extra    = {sigma_extra:.6f}")
print(f"    α_k_extra  = tanh(σ_extra) = {alpha_k_extra:.6f}")
print(f"    n_eff_extra = 1/(1-α_k_extra) = {1/(1-alpha_k_extra):.2f}")

# Test 3: Does σ_extra correspond to any known scale?
# Compare against domain rapidities
print(f"\n  Test 3: Does σ_extra = {sigma_extra:.6f} match any domain?")
for name, d in sorted(DOMAINS.items(), key=lambda x: abs(x[1]["sigma"] - sigma_extra)):
    ratio = d["sigma"] / sigma_extra if sigma_extra > 0 else float('inf')
    if 0.1 < ratio < 10:
        print(f"    {name:<25s} σ={d['sigma']:.6f}  ratio={ratio:.3f}")


# ═══════════════════════════════════════════════════════════════
# 7. ALGEBRAIC STRUCTURE TEST
# ═══════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("PART 5: Algebraic Structure")
print("=" * 70)

# If composition is the group operation, it must satisfy:
# (a) Closure: compose(ΔS₁, ΔS₂) ∈ (-1, 1)  ✓ (algebraic)
# (b) Associativity: compose(compose(a,b),c) = compose(a, compose(b,c))
# (c) Identity: compose(ΔS, 0) = ΔS
# (d) Inverse: compose(ΔS, -ΔS) = 0

dS_vals = [d["dS"] for d in DOMAINS.values()]

# Associativity test
a, b, c_val = 0.15, 0.65, 0.92
lhs = compose_dS(compose_dS(a, b), c_val)
rhs = compose_dS(a, compose_dS(b, c_val))
assoc_err = abs(lhs - rhs)

print(f"\n  Associativity: compose(compose({a},{b}),{c_val}) vs compose({a},compose({b},{c_val}))")
print(f"    LHS = {lhs:.10f}")
print(f"    RHS = {rhs:.10f}")
print(f"    Error = {assoc_err:.2e}")
print(f"    {'PASS' if assoc_err < 1e-14 else 'FAIL'}: Associativity")

# Identity test
id_test = compose_dS(0.65, 0.0)
id_err = abs(id_test - 0.65)
print(f"\n  Identity: compose(0.65, 0) = {id_test:.10f}")
print(f"    Error = {id_err:.2e}")
print(f"    {'PASS' if id_err < 1e-14 else 'FAIL'}: Identity element is 0")

# Inverse test
inv_test = compose_dS(0.65, -0.65)
inv_err = abs(inv_test)
print(f"\n  Inverse: compose(0.65, -0.65) = {inv_test:.2e}")
print(f"    {'PASS' if inv_err < 1e-14 else 'FAIL'}: Inverse is -ΔS")

# Commutativity test
comm_lhs = compose_dS(0.15, 0.65)
comm_rhs = compose_dS(0.65, 0.15)
comm_err = abs(comm_lhs - comm_rhs)
print("\n  Commutativity: compose(0.15,0.65) vs compose(0.65,0.15)")
print(f"    {comm_lhs:.10f} vs {comm_rhs:.10f}")
print(f"    Error = {comm_err:.2e}")
print(f"    {'PASS' if comm_err < 1e-14 else 'FAIL'}: Abelian group")


# ═══════════════════════════════════════════════════════════════
# 8. PAIRWISE COMPOSITION MATRIX
# ═══════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("PART 6: Pairwise Composition Matrix")
print("=" * 70)

domain_names = list(DOMAINS.keys())
n = len(domain_names)
comp_matrix = np.zeros((n, n))
sigma_matrix = np.zeros((n, n))

for i in range(n):
    for j in range(n):
        dSi = DOMAINS[domain_names[i]]["dS"]
        dSj = DOMAINS[domain_names[j]]["dS"]
        comp_matrix[i, j] = compose_dS(dSi, dSj)
        sigma_matrix[i, j] = DOMAINS[domain_names[i]]["sigma"] + DOMAINS[domain_names[j]]["sigma"]

# Check: do the composed values cluster?
# Take upper triangle (unique pairs)
upper = comp_matrix[np.triu_indices(n, k=1)]
print(f"\n  Pairwise composed ΔS values ({len(upper)} pairs):")
print(f"    min = {upper.min():.6f}")
print(f"    max = {upper.max():.6f}")
print(f"    mean = {upper.mean():.6f}")
print(f"    std = {upper.std():.6f}")

# How many violate the bound under naive addition?
naive_upper = np.zeros_like(upper)
k = 0
for i in range(n):
    for j in range(i+1, n):
        naive_upper[k] = DOMAINS[domain_names[i]]["dS"] + DOMAINS[domain_names[j]]["dS"]
        k += 1

n_naive_violate = np.sum(naive_upper >= 1.0)
print(f"\n  Naive addition violations: {n_naive_violate}/{len(naive_upper)} pairs exceed |ΔS| < 1")
print(f"  Composition law violations: 0/{len(upper)} (algebraically guaranteed)")


# ═══════════════════════════════════════════════════════════════
# 9. LOG-RATIO STRUCTURE OF RAPIDITY VALUES
# ═══════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("PART 7: Rapidity Log-Ratio Geometry (Fe-method on σ)")
print("=" * 70)

# Apply the Fe-method ratio scanner to the σ values themselves
# If the rapidities have geometric structure, their pairwise
# log-ratios should cluster — just like physical constants do

sigma_vals = np.array([d["sigma"] for d in DOMAINS.values()])
sigma_names = list(DOMAINS.keys())

# Pairwise log-ratios
log_ratios = []
ratio_labels = []
for i in range(len(sigma_vals)):
    for j in range(i+1, len(sigma_vals)):
        if sigma_vals[i] > 0 and sigma_vals[j] > 0:
            r = np.log10(sigma_vals[i] / sigma_vals[j])
            log_ratios.append(r)
            ratio_labels.append(f"{sigma_names[i]}/{sigma_names[j]}")

log_ratios = np.array(log_ratios)

# Fractional parts (the Fe-method glyph targets)
fracs = log_ratios - np.floor(log_ratios)
# Wrap to [0, 0.5] by symmetry
fracs = np.where(fracs > 0.5, 1.0 - fracs, fracs)

# Histogram
bins = np.linspace(0, 0.5, 26)
hist, _ = np.histogram(fracs, bins=bins)

print(f"\n  {len(log_ratios)} pairwise log₁₀ ratios of σ values")
print("\n  Fractional-part histogram (the 'glyph' of rapidity space):")
for i, count in enumerate(hist):
    bar = "#" * count
    lo = bins[i]
    hi = bins[i+1]
    print(f"    [{lo:.2f}-{hi:.2f}] {bar} ({count})")

# Check clustering: do fractional parts concentrate near specific values?
# The Fe-method targets: 1/7≈0.143, 1/8≈0.125, 1/6≈0.167, 1/12≈0.083
targets = {"1/12": 1/12, "1/8": 1/8, "1/7": 1/7, "1/6": 1/6, "1/4": 1/4, "1/3": 1/3}
print("\n  Proximity to glyph targets:")
for tname, tval in targets.items():
    near = np.sum(np.abs(fracs - tval) < 0.02)
    print(f"    {tname} ({tval:.4f}): {near}/{len(fracs)} within 0.02")


# ═══════════════════════════════════════════════════════════════
# 10. VERDICT
# ═══════════════════════════════════════════════════════════════

print("\n" + "=" * 70)
print("VERDICT")
print("=" * 70)

print("""
  C1: Bound preservation under composition — ALGEBRAIC CERTAINTY
      (ΔS₁ + ΔS₂)/(1 + ΔS₁·ΔS₂) < 1 whenever |ΔS₁|, |ΔS₂| < 1

  C2: Rapidity additivity — EXACT (by construction of arctanh)
      This is a tautology: tanh(a+b) = (tanh a + tanh b)/(1 + tanh a · tanh b)

  C3: Composed values are physically intermediate — CHECK RESULTS ABOVE

  C4: Total rapidity budget — COMPUTED
      σ_total across the full hierarchy gives the system's total "boost"

  C5: n_eff composition — THIS IS THE REAL TEST
      Does the galactic-to-cosmological σ gap match a physical scale?

  The composition law ALWAYS works algebraically (it's a group operation).
  The question is whether PHYSICS respects the composition.

  If BRT domains compose via rapidity addition, then:
    - ΔS is not just bounded, it lives on a Lie group
    - "How much drift?" is answerable across nested scales
    - The n_eff scale-dependence might be a BOOST EFFECT
    - The hierarchy problem has a group-theoretic shadow

  NEXT STEP: Test whether sl2cfoam-next vertex amplitudes at different
  coarse-graining scales compose their effective ΔS values via
  the relativistic addition formula. This would be prediction C6:
  "The effective bounded response of composed spin-foam vertices
  respects rapidity additivity."
""")


# ═══════════════════════════════════════════════════════════════
# 11. JSON EXPORT
# ═══════════════════════════════════════════════════════════════

output = {
    "script": "gap35_rapidity_composition.py",
    "author": "Claude (Opus 4.6)",
    "domain": "multi-domain",
    "status": "exploratory",
    "question": "Does ΔS = tanh(σ) compose like relativistic velocity?",
    "domains": {name: {
        "dS": d["dS"],
        "sigma": round(d["sigma"], 8),
        "source": d["source"],
        "scale": d["scale"],
    } for name, d in DOMAINS.items()},
    "composition_tests": composition_results,
    "hierarchy": hierarchy_data,
    "sigma_total": round(sigma_cumulative, 8),
    "dS_total": round(dS_cumulative, 8),
    "n_eff_composition": {
        "alpha_k_galactic": alpha_k_galactic,
        "alpha_k_cosmo": alpha_k_cosmo,
        "sigma_galactic": round(sigma_gal, 8),
        "sigma_cosmo": round(sigma_cos, 8),
        "sigma_extra": round(sigma_extra, 8),
        "alpha_k_extra": round(alpha_k_extra, 8),
    },
    "algebraic_tests": {
        "associativity_error": float(f"{assoc_err:.2e}"),
        "identity_error": float(f"{id_err:.2e}"),
        "inverse_error": float(f"{inv_err:.2e}"),
        "commutativity_error": float(f"{comm_err:.2e}"),
        "all_pass": all(e < 1e-14 for e in [assoc_err, id_err, inv_err, comm_err]),
    },
    "pairwise_stats": {
        "n_pairs": int(len(upper)),
        "composed_min": round(float(upper.min()), 6),
        "composed_max": round(float(upper.max()), 6),
        "composed_mean": round(float(upper.mean()), 6),
        "naive_violations": int(n_naive_violate),
    },
    "rapidity_glyph": {
        "n_ratios": len(log_ratios),
        "histogram": hist.tolist(),
        "bin_edges": bins.tolist(),
    },
}

out_path = PUBLIC / "gap35_rapidity_composition.json"
with open(out_path, "w") as f:
    json.dump(output, f, indent=2)
print(f"\nResults written to {out_path}")
