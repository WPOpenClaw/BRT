#!/usr/bin/env python3
"""
prepare_data.py — Build fine-tuning dataset from BRT truth library + gap scripts.

Converts the verified BRT knowledge base into instruction-tuning format:
  - Truth library anchors → Q&A pairs (science constants + derivations)
  - Gap script summaries → derivation chain explanations
  - SOURCE_OF_TRUTH → canonical reference pairs
  - Bounded softmax properties → geometric identity pairs

Output: training/data/brt_science.jsonl (instruction-tuning format)

Each sample: {"instruction": "...", "input": "", "output": "..."}

Usage:
    python training/prepare_data.py
    # Produces training/data/brt_science.jsonl + training/data/brt_eval.jsonl
"""

import json
import math
import os
import random
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)

# =====================================================================
# §1  TRUTH LIBRARY → Q&A PAIRS
# =====================================================================


def load_truth_library():
    """Load truth-library.json and extract Q&A pairs."""
    path = os.path.join(ROOT, "src", "data", "python-results", "truth-library.json")
    if not os.path.exists(path):
        print(f"  [WARN] Truth library not found at {path}")
        return []

    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    pairs = []
    for domain in data.get("domains", []):
        domain_name = domain.get("name", "Unknown")
        sources = ", ".join(domain.get("sources", [])) or "BRT derivation"

        for anchor in domain.get("anchors", []):
            claim = anchor.get("claim", "")
            computed = anchor.get("computed")
            expected = anchor.get("expected")
            delta = anchor.get("delta", "")
            status = anchor.get("status", "")

            if computed is None or not claim:
                continue

            # Forward: ask for the value
            pairs.append({
                "instruction": f"What is the value of {claim} in {domain_name}?",
                "input": "",
                "output": (
                    f"The {claim} = {computed}. "
                    f"Reference value: {expected} ({sources}). "
                    f"Deviation: {delta}. Status: {status}."
                ),
            })

            # Reverse: ask what has this value
            if isinstance(computed, (int, float)) and computed != 0:
                pairs.append({
                    "instruction": f"What physical quantity in {domain_name} has the value {computed}?",
                    "input": "",
                    "output": f"That is {claim}. Reference: {expected}. Source: {sources}.",
                })

    return pairs


# =====================================================================
# §2  BRT CORE CONSTANTS → DERIVATION PAIRS
# =====================================================================

BRT_CONSTANTS = [
    {
        "q": "What is the fine structure constant inverse in BRT?",
        "a": "1/α = 137 at leading order. Second-order: 1/α = 137 + 9/250 = 137.036 (6 ppb from CODATA). The perturbative series is 137 + 1/28 + 1/3500 with expansion parameter 1/N_Sakharov³ = 1/125. Derived from d=4 geometry, zero free parameters.",
    },
    {
        "q": "What is the weak mixing angle in BRT?",
        "a": "sin²θ_W = 3/13 ≈ 0.2308 (0.19% from PDG). Derived from PG(2,F₃) Schubert cell dimensions: Cell₀=1 (U(1)), Cell₁=3 (SU(2)), Cell₂=9 (SU(3)). The ratio 3/13 = dim(Cell₁)/|PG(2,F₃)|. Zero free parameters.",
    },
    {
        "q": "What is the cosmological constant in BRT?",
        "a": "Ω_Λ = 11/16 = 0.6875 (0.41% from Planck 2018 value 0.6847). Derived from d=4 geometry: 11 = |PG(2,F₃)| - 2 = 13 - 2, denominator 16 = 2^d. Zero free parameters.",
    },
    {
        "q": "What is the spectral index in BRT?",
        "a": "n_s = 1 - 2/(C(5,2)×C(4,2)+1) = 1 - 2/61 = 0.9672. Refined: n_s = 1 - 1/C(6,2) - 1/C(13,2) = 0.9653 (0.04% from Planck 2018). Zero free parameters.",
    },
    {
        "q": "What is the tensor-to-scalar ratio prediction?",
        "a": "r = 0.0035 ± 0.0002. Derived from d=4 via convergence band analysis across [0.781, 0.800]. Three independent thresholds converge. Falsifiable by LiteBIRD/CMB-S4 by 2029. Zero free parameters.",
    },
    {
        "q": "What is the Hubble constant in BRT?",
        "a": "H₀ = 67.29 km/s/Mpc. Derived from G_NIST via 137/90 conjugacy. 0.1σ from Planck 2018 value of 67.36. Zero free parameters.",
    },
    {
        "q": "What is the baryon density in BRT?",
        "a": "Ω_b = 25/512 ≈ 0.04883 (0.96% from Planck 2018). The null vertex exclusion (2^d-1)/2^d = 15/16 gives the correction. The baryon fraction is 5/32. Zero free parameters.",
    },
    {
        "q": "What is the dark matter to baryon ratio?",
        "a": "DM/baryon = 27/5 = q³/5 = 5.4 (0.09% from Planck 2018). Where q = 3 is the order of the projective field F₃. Zero free parameters.",
    },
    {
        "q": "What is the dark matter density in BRT?",
        "a": "Ω_DM = 25/96 ≈ 0.2604. Derived from d=4 Pascal geometry. a₀ = cH₀/6 gives MOND acceleration scale. Zero free parameters.",
    },
    {
        "q": "What are the PMNS neutrino mixing angles in BRT?",
        "a": "θ₁₂ = 33.35° (0.18% from NuFIT), θ₂₃ = 49.42° (0.46%), θ₁₃ = 8.57° (0.39%), δ_CP = 198.5° (0.74%). All from dual PG(2,F₃) Schubert cells with bridge factor (q-1)/q = 2/3. Average deviation 0.44%. Zero free parameters.",
    },
    {
        "q": "What is the BRT Lagrangian?",
        "a": "L = (1/2)(∂σ)² - V₀ tanh²(σ). The kinetic term is sech²(σ), the potential is tanh²(σ), and sech² + tanh² = 1. Derived from 3 axioms → 7 theorems → Lagrangian. Zero free parameters.",
    },
    {
        "q": "Why is d=4 special in BRT?",
        "a": "d=4 is the unique dimension where: (1) 2^d = d² (the Gödelian boundary, 16=16), (2) tanh composition closes, (3) PG(2,F₃) has 13 points giving gauge group SU(3)×SU(2)×U(1) with 12=13-1 bosons, (4) all 21 SM+cosmo parameters derive with zero free parameters. d=4 is both necessary and sufficient.",
    },
    {
        "q": "What is the gauge group in BRT?",
        "a": "SU(3) × SU(2) × U(1) from PG(2,F₃) Schubert decomposition [1, 3, 9]. Cell₀ (dim 1) → U(1), Cell₁ (dim 3) → SU(2), Cell₂ (dim 9) → SU(3). Total |PG(2,F₃)| = 13 points, 12 = 13-1 gauge bosons (8 gluons + W± + Z + γ). Anomaly cancellation requires N_c = 3.",
    },
    {
        "q": "What is the null vertex in BRT?",
        "a": "The null vertex exclusion: (2^d - 1)/2^d = 15/16 at d=4. The vacuum state |0000⟩ is geometrically excluded from the observable register. This gives the Born rule as a geometric fraction, not a probability axiom. At d=7 (observer dimension): 127/128.",
    },
    {
        "q": "What is tanh uniqueness in BRT?",
        "a": "tanh(c·x) is the UNIQUE bounded odd smooth function family with f'(0)=c, |f(x)|<1 for all finite x, f monotone increasing. The scale c=1 is fixed by the rapidity convention. This forces sech² as the derivative, the Poincaré metric as the geometry, and the BRT Lagrangian. Proven in gap37.",
    },
    {
        "q": "What is bounded softmax?",
        "a": "b_i = (1 + tanh(x_i/T)) / Σ(1 + tanh(x_j/T)). It replaces exp with tanh in the softmax kernel. Properties: Jacobian has sech² gradient damping, KL ≤ log(n), self-regulating temperature τ_eff = 1/sech²(||x||), Lyapunov stable SGD. sech² + tanh² = 1 — the same identity as the BRT Lagrangian.",
    },
    {
        "q": "How does the emergence threshold work?",
        "a": "Three thresholds cascade: 0.781 (compression peak, tanh(σ) at max information density), √(2/π) ≈ 0.7979 (linear death, Gaussian → non-Gaussian transition), 0.800 (emergence, σ* = atanh(0.800) ≈ 1.099). All SM parameters crystallize at or near the emergence plateau.",
    },
    {
        "q": "What is the τ/μ mass ratio in BRT?",
        "a": "m_τ/m_μ = 185/11 = 16 + 9/11 ≈ 16.818 (69 ppm from PDG). The numerator 185 = C(d+1,2) × Cell₂/glyph₁ and the denominator 11 = PG₂ - 2 = 13-2. The Schubert bridge Cell₂/(PG₂ - s_block) gives 700× improvement over bare 2^d = 16.",
    },
    {
        "q": "What is α_s at M_Z in BRT?",
        "a": "α_s(Q* = 137 GeV) = 1/9 exactly, from |Cell₂| = 9. Running down to M_Z = 91.1876 GeV via 2-loop QCD RG equations with n_f = 5 active flavors gives α_s(M_Z) = 0.1179, which is 0.07σ from PDG 2024 value 0.1180 ± 0.0009.",
    },
    {
        "q": "What is the sum of neutrino masses?",
        "a": "Σm_ν = 0.062 eV. Derived via the Schubert bridge factor 2/3 applied to the Fe-Ni resolution. Above the oscillation floor (0.06 eV) and below DESI upper bound (0.064 eV). Falsifiable by next-generation experiments.",
    },
]


def make_core_pairs():
    """Core BRT constant derivation pairs."""
    pairs = []
    for item in BRT_CONSTANTS:
        pairs.append({
            "instruction": item["q"],
            "input": "",
            "output": item["a"],
        })
    return pairs


# =====================================================================
# §3  BOUNDED SOFTMAX IDENTITY PAIRS
# =====================================================================


def make_softmax_pairs():
    """Bounded softmax mathematical identity pairs."""
    pairs = []

    # sech² + tanh² = 1 at various points
    for x in [0.0, 0.5, 1.0, 1.099, 2.0, 5.0, 10.0]:
        s2 = 1.0 - math.tanh(x) ** 2
        t2 = math.tanh(x) ** 2
        pairs.append({
            "instruction": f"What is sech²({x}) + tanh²({x})?",
            "input": "",
            "output": f"sech²({x}) + tanh²({x}) = {s2:.10f} + {t2:.10f} = 1.0 exactly. This is the fundamental BRT identity: the kinetic term (sech²) plus the potential term (tanh²) always equals 1.",
        })

    # Bounded softmax specific
    pairs.append({
        "instruction": "Why does bounded softmax prevent gradient explosion?",
        "input": "",
        "output": "The Jacobian of bounded softmax has a sech²(x) prefactor. Since sech²(x) → 0 as |x| → ∞, gradients are automatically damped for extreme logits. At logit magnitude 10, sech²(10) ≈ 8.2e-9 — the gradient is suppressed by 9 orders of magnitude. This is not a design choice but a theorem: any bounded smooth activation must have vanishing derivative at extremes (Rolle's theorem).",
    })

    pairs.append({
        "instruction": "What is the effective temperature of bounded softmax?",
        "input": "",
        "output": "τ_eff = 1/sech²(||x||). For small logits (uncertain): sech² ≈ 1, so τ_eff ≈ 1 (near-uniform, explores). For large logits (confident): sech² → 0, so τ_eff → ∞ (concentrates, commits). Crossover at σ* = atanh(0.800) ≈ 1.099, the BRT emergence threshold. The temperature self-regulates — no tuning needed.",
    })

    pairs.append({
        "instruction": "What is the KL divergence bound for bounded softmax?",
        "input": "",
        "output": "KL(p || b) ≤ log(n) for any distribution p, where n is the number of classes. Since tanh(x) ∈ (-1, 1) for all finite x, each bounded softmax output b_i is strictly bounded away from 0 and 1. Standard softmax can have KL → ∞ as logits diverge.",
    })

    return pairs


# =====================================================================
# §4  GEOMETRIC NUMBERS AND COMBINATORICS
# =====================================================================


def make_geometry_pairs():
    """Geometric and combinatorial identity pairs from BRT."""
    pairs = []

    # Pascal / binomial
    from math import comb
    pascal_facts = [
        (f"C({n},{k})", comb(n, k), f"C({n},{k}) = {comb(n, k)}")
        for n in range(2, 10) for k in range(0, n + 1)
    ]
    for label, val, detail in pascal_facts[:30]:  # Don't overdo it
        pairs.append({
            "instruction": f"What is the binomial coefficient {label}?",
            "input": "",
            "output": f"{detail}. In BRT, Pascal's triangle at d=4 encodes the periodic table, particle spectrum, and cosmological parameters.",
        })

    # Key BRT numbers
    brt_numbers = [
        ("13", "13 = |PG(2,F₃)| = number of points in the projective plane over F₃. 12 = 13-1 gauge bosons. This is the fundamental geometric object of BRT."),
        ("137", "137 = C(17,2) + 1 = 1/α at leading order. The fine structure constant inverse. From d=4 projective geometry."),
        ("15/16", "15/16 = (2^d - 1)/2^d at d=4. Null vertex exclusion: the vacuum state is geometrically removed. This gives the Born rule."),
        ("127/128", "127/128 = (2^7 - 1)/2^7. Observer register fraction at d=7 = 4+3. The Born correction for measurement."),
        ("246", "246 = 2×127 - 8 = 2×(2^7-1) - 2^3. This is simultaneously the Higgs VEV (246 GeV), the water hole frequency, and a register arithmetic identity."),
        ("24", "24 = 4! = |S₄| = 2+4+7+11 (dimension sum). The symmetric group on 4 elements. Appears as: Clifford group order, dimension cascade sum, permutation count."),
        ("42", "42 = C(9,2) + C(4,2) + C(3,2) = 36+6+3-3. The orchestrator truth cycle period in seconds. Also: number of tests in gap99 (complete periodic table)."),
        ("9", "9 = |Cell₂| = dim(SU(3)) Schubert cell. Also: 1/α_s at Q* = 137 GeV. Also: Δ(1/α) second-order correction numerator."),
        ("3/13", "3/13 = sin²θ_W = dim(Cell₁)/|PG(2,F₃)|. The weak mixing angle from Schubert geometry."),
        ("2/3", "2/3 = (q-1)/q where q=3 (field order). The Schubert bridge factor. Appears in: PMNS θ₁₃ correction, Fe-Ni coordination ratio, τ/μ mass ratio, Σm_ν derivation."),
        ("0.800", "0.800 = the emergence threshold. σ* = atanh(0.800) ≈ 1.099. All SM parameters crystallize at this value. It's the third in the cascade: 0.781 → √(2/π) → 0.800."),
    ]

    for num, explanation in brt_numbers:
        pairs.append({
            "instruction": f"What is the significance of the number {num} in BRT?",
            "input": "",
            "output": explanation,
        })

    return pairs


# =====================================================================
# §5  NEGATIVE KNOWLEDGE (what BRT predicts does NOT exist)
# =====================================================================


def make_null_pairs():
    """Things BRT predicts are null / do not exist."""
    null_predictions = [
        ("Does BRT predict WIMPs?", "No. BRT predicts no WIMP dark matter particle. Dark matter arises from geometric Ω_DM = 25/96, not a new particle. DM/baryon = 27/5 = q³/5 is a geometric ratio, not a mass ratio."),
        ("Does BRT predict proton decay?", "No. Proton stability is protected by the Schubert cell structure of PG(2,F₃). Baryon number conservation is geometric."),
        ("Does BRT predict a strong CP phase?", "No. θ_QCD = 0 exactly, from Hodge star ★² = +1 at d=4. No axion needed."),
        ("Can ΔS exceed 1 in BRT?", "No. |ΔS| < 1 is the core identity. ΔS = tanh(σ), and |tanh(x)| < 1 for all finite x. This bound is proven, not assumed."),
        ("Are there free parameters in BRT?", "No. All 21 SM + cosmological parameters are derived from d=4 geometry alone. The Lagrangian L = (1/2)(∂σ)² - V₀tanh²(σ) has zero free parameters. V₀ is fixed by the emergence threshold."),
        ("Can singularities form in BRT gravity?", "No. Einstein equations from Poincaré curvature on bounded geometry prevent singularities. The tanh bound means curvature cannot diverge. Black holes have bounded interiors."),
        ("Is there a fifth force in BRT?", "No. The 4 forces (gravity, EM, weak, strong) correspond to the 4 Schubert cells of PG(2,F₃) plus Poincaré curvature. 4σ maps exactly to 4 forces. No room for a fifth."),
    ]

    pairs = []
    for q, a in null_predictions:
        pairs.append({"instruction": q, "input": "", "output": a})
    return pairs


# =====================================================================
# §6  ASSEMBLE AND SPLIT
# =====================================================================


def main():
    print("=" * 60)
    print("  BRT Training Data Preparation")
    print("=" * 60)
    print()

    all_pairs = []

    # Truth library anchors
    truth_pairs = load_truth_library()
    print(f"  Truth library pairs: {len(truth_pairs)}")
    all_pairs.extend(truth_pairs)

    # Core BRT constants
    core_pairs = make_core_pairs()
    print(f"  Core BRT pairs:     {len(core_pairs)}")
    all_pairs.extend(core_pairs)

    # Bounded softmax
    softmax_pairs = make_softmax_pairs()
    print(f"  Softmax pairs:      {len(softmax_pairs)}")
    all_pairs.extend(softmax_pairs)

    # Geometry / combinatorics
    geo_pairs = make_geometry_pairs()
    print(f"  Geometry pairs:     {len(geo_pairs)}")
    all_pairs.extend(geo_pairs)

    # Null predictions
    null_pairs = make_null_pairs()
    print(f"  Null prediction pairs: {len(null_pairs)}")
    all_pairs.extend(null_pairs)

    print(f"\n  Total pairs: {len(all_pairs)}")

    # Shuffle and split 90/10
    random.seed(42)
    random.shuffle(all_pairs)

    split = int(0.9 * len(all_pairs))
    train = all_pairs[:split]
    eval_set = all_pairs[split:]

    # Write JSONL
    train_path = os.path.join(DATA_DIR, "brt_science.jsonl")
    eval_path = os.path.join(DATA_DIR, "brt_eval.jsonl")

    with open(train_path, "w", encoding="utf-8") as f:
        for item in train:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    with open(eval_path, "w", encoding="utf-8") as f:
        for item in eval_set:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"\n  Train: {len(train)} → {train_path}")
    print(f"  Eval:  {len(eval_set)} → {eval_path}")
    print()

    # Stats
    total_tokens_est = sum(
        len(p["instruction"].split()) + len(p["output"].split())
        for p in all_pairs
    )
    print(f"  Estimated tokens: ~{total_tokens_est:,} words")
    print(f"  (Multiply by ~1.3 for subword tokens)")
    print()
    print("  Done.")


if __name__ == "__main__":
    main()
