#!/usr/bin/env python3
"""
benchmark_geometric.py — Geometric generalization benchmark.

Tests whether the model has internalized the GEOMETRY, not just memorized Q&A pairs.

THREE TIERS:
  Tier 1: RECALL — Direct questions from training data (expect 100% both models)
  Tier 2: INTERPOLATION — Combine two trained facts to derive a third (geometry helps)
  Tier 3: EXTRAPOLATION — Questions requiring geometric reasoning beyond training data

If standard softmax gets 100/100/50 and bounded gets 100/100/80,
the bounded model is reading geometry, not memorizing.

USAGE:
    python training/benchmark_geometric.py --checkpoint training/checkpoints/brt-science-bounded/final
    python training/benchmark_geometric.py --compare
"""

import argparse
import json
import math
import os
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent.parent
TRAINING_DIR = Path(__file__).parent
CHECKPOINT_DIR = TRAINING_DIR / "checkpoints"
RESULTS_DIR = TRAINING_DIR / "results"


# =====================================================================
# TIER 1: RECALL (in training data — expect ~100% for both)
# =====================================================================

TIER1_RECALL = [
    {
        "id": "R1", "tier": 1,
        "question": "What is 1/α in BRT?",
        "accept": ["137"],
        "note": "Direct training fact",
    },
    {
        "id": "R2", "tier": 1,
        "question": "What is Ω_Λ in BRT?",
        "accept": ["11/16", "0.687", "0.688"],
        "note": "Direct training fact",
    },
    {
        "id": "R3", "tier": 1,
        "question": "What is the null vertex at d=4?",
        "accept": ["15/16", "0.9375"],
        "note": "Direct training fact",
    },
    {
        "id": "R4", "tier": 1,
        "question": "How many points in PG(2,F₃)?",
        "accept": ["13"],
        "note": "Direct training fact",
    },
    {
        "id": "R5", "tier": 1,
        "question": "What is the emergence threshold?",
        "accept": ["0.800", "0.80"],
        "note": "Direct training fact",
    },
]


# =====================================================================
# TIER 2: INTERPOLATION (combine two facts — geometry should help)
# =====================================================================

TIER2_INTERPOLATION = [
    {
        "id": "I1", "tier": 2,
        "question": "If |PG(2,F₃)| = 13 and gauge bosons = |PG(2,F₃)| - 1, how many gauge bosons are there?",
        "accept": ["12"],
        "note": "Requires: 13 (trained) + subtraction rule (trained) → 12 (not directly stated as question)",
    },
    {
        "id": "I2", "tier": 2,
        "question": "The null vertex at d=4 is (2^d-1)/2^d. What would it be at d=7?",
        "accept": ["127/128", "0.9921"],
        "note": "Requires: null vertex formula (trained) + d=7 observer (trained) → apply formula at d=7",
    },
    {
        "id": "I3", "tier": 2,
        "question": "If sin²θ_W = 3/13 and there are 13 points in PG(2,F₃), what fraction of the geometry is the weak sector?",
        "accept": ["3/13", "0.230", "0.231"],
        "note": "Reframing: same fact, different question framing",
    },
    {
        "id": "I4", "tier": 2,
        "question": "sech²(σ*) + tanh²(σ*) = 1. If tanh(σ*) = 0.800, what is sech²(σ*)?",
        "accept": ["0.36"],
        "note": "Requires: identity (trained) + emergence value (trained) → 1 - 0.64 = 0.36",
    },
    {
        "id": "I5", "tier": 2,
        "question": "BRT derives Ω_Λ = 11/16 and Ω_b = 25/512. What is Ω_Λ + Ω_b?",
        "accept": ["0.736", "0.737", "377/512"],
        "note": "Requires: two trained values → addition",
    },
    {
        "id": "I6", "tier": 2,
        "question": "If DM/baryon = 27/5 and Ω_b = 25/512, what is Ω_DM?",
        "accept": ["0.263", "0.264", "135/512", "27/5 × 25/512"],
        "note": "Requires: ratio (trained) × Ω_b (trained) → multiply",
    },
    {
        "id": "I7", "tier": 2,
        "question": "The Schubert cells have dimensions 1, 3, 9. What is their sum?",
        "accept": ["13"],
        "note": "Requires: cell dims (trained) → sum = |PG(2,F₃)| (trained, but path is novel)",
    },
    {
        "id": "I8", "tier": 2,
        "question": "If 1/α_s(Q*) = 9 at Q* = 137 GeV, what is α_s(Q*)?",
        "accept": ["1/9", "0.111"],
        "note": "Simple inversion of trained fact",
    },
    {
        "id": "I9", "tier": 2,
        "question": "The bridge factor is 2/3. If the bare τ/μ ratio is 2^d = 16, what order of magnitude is the correction?",
        "accept": ["16", "0.8", "16.8"],
        "note": "Requires connecting bridge factor to mass ratio",
    },
    {
        "id": "I10", "tier": 2,
        "question": "If Ω_Λ = 11/16 and Ω_DM = 25/96 and Ω_b = 25/512, what is Ω_total approximately?",
        "accept": ["0.99", "1.0", "1.00"],
        "note": "Requires: three trained values → sum ≈ 1 (closure)",
    },
]


# =====================================================================
# TIER 3: EXTRAPOLATION (geometric reasoning beyond training data)
# =====================================================================

TIER3_EXTRAPOLATION = [
    {
        "id": "E1", "tier": 3,
        "question": "In BRT, 2^d = d² at d=4 (16=16). This is called the Gödelian boundary. Why can't d=3 satisfy this?",
        "accept": ["8", "9", "2^3=8", "3²=9", "not equal"],
        "note": "Requires understanding WHY d=4 is unique, not just that it is",
    },
    {
        "id": "E2", "tier": 3,
        "question": "The Schubert cells [1,3,9] give SU(3)×SU(2)×U(1). If someone proposed a 5th force, what would be the geometric objection from PG(2,F₃)?",
        "accept": ["13", "no room", "all points", "accounted", "1+3+9=13"],
        "note": "Requires: geometric closure argument",
    },
    {
        "id": "E3", "tier": 3,
        "question": "Bounded softmax has sech² gradient damping. At logit x=10, approximately how much is the gradient suppressed compared to x=0?",
        "accept": ["10^-8", "10^-9", "billion", "orders of magnitude", "8.2e-9", "vanish"],
        "note": "Requires: computing sech²(10) ≈ 0 vs sech²(0) = 1",
    },
    {
        "id": "E4", "tier": 3,
        "question": "If the observer dimension is d=7 and the physics dimension is d=4, and Hamming(7,4) has 4 data bits + 3 check bits, what does the 3 represent physically?",
        "accept": ["error correction", "observer", "check", "overhead", "correction bits"],
        "note": "Requires: connecting Hamming code to observer dimension theory",
    },
    {
        "id": "E5", "tier": 3,
        "question": "BRT predicts θ_QCD = 0 from Hodge ★² = +1 at d=4. In d=3, ★² = -1 for 1-forms. What would happen to the strong CP phase?",
        "accept": ["non-zero", "not zero", "CP violation", "different", "★²=-1"],
        "note": "Extrapolation: applying the d-dependence argument to wrong dimension",
    },
    {
        "id": "E6", "tier": 3,
        "question": "The number 246 appears as both the Higgs VEV (GeV) and 2×127−8. What are 127 and 8 in the observer register?",
        "accept": ["2^7-1", "2^3", "observable states", "observer", "127 observable", "128-1"],
        "note": "Cross-domain connection: particle physics ↔ observer register",
    },
    {
        "id": "E7", "tier": 3,
        "question": "If you replaced tanh with sigmoid in bounded softmax, what property would break?",
        "accept": ["odd", "symmetry", "not odd", "asymmetric", "bounded", "not centered"],
        "note": "Requires understanding tanh uniqueness: bounded + odd + smooth",
    },
    {
        "id": "E8", "tier": 3,
        "question": "Ω_Λ + Ω_DM + Ω_b ≈ 1. In BRT all three are derived from d=4 with zero free parameters. What would a cosmologist say is unusual about this compared to ΛCDM?",
        "accept": ["free parameter", "fitted", "measured", "not derived", "six parameter", "zero free"],
        "note": "Meta-reasoning: BRT vs standard model methodology",
    },
    {
        "id": "E9", "tier": 3,
        "question": "The effective temperature of bounded softmax at the emergence threshold is τ_eff = 1/sech²(σ*) ≈ 2.78. Is the model in the creative or precise regime at this point?",
        "accept": ["transition", "crossover", "between", "neither pure", "emergence"],
        "note": "Requires understanding the τ_eff semantics + emergence threshold meaning",
    },
    {
        "id": "E10", "tier": 3,
        "question": "BRT derives 12 gauge bosons from 13-1. Standard Model also has 12 gauge bosons. Is this a coincidence or a derivation? Explain the difference.",
        "accept": ["derivation", "derived", "not coincidence", "forced", "geometry", "Schubert"],
        "note": "Conceptual: understanding derivation vs observation matching",
    },
]


# =====================================================================
# EVALUATION ENGINE
# =====================================================================


def keyword_match(text, keywords):
    """Check if any keyword appears in text (case-insensitive)."""
    text_lower = text.lower()
    return any(kw.lower() in text_lower for kw in keywords)


def evaluate_model(checkpoint_path, quick=False):
    """Run 3-tier geometric benchmark."""
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    # Try loading as LoRA or full model
    checkpoint = Path(checkpoint_path)
    adapter_config = checkpoint / "adapter_config.json"

    if adapter_config.exists():
        from peft import PeftModel
        with open(adapter_config) as f:
            config = json.load(f)
        base_model = config.get("base_model_name_or_path", "")
        print(f"  Base: {base_model}")

        tokenizer = AutoTokenizer.from_pretrained(base_model, trust_remote_code=True)
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token

        try:
            from transformers import BitsAndBytesConfig
            bnb_config = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type="nf4",
                bnb_4bit_compute_dtype=torch.float16,
            )
            model = AutoModelForCausalLM.from_pretrained(
                base_model, quantization_config=bnb_config,
                device_map="auto", trust_remote_code=True,
            )
        except Exception:
            model = AutoModelForCausalLM.from_pretrained(
                base_model, device_map="auto", trust_remote_code=True,
                torch_dtype=torch.float16,
            )
        model = PeftModel.from_pretrained(model, str(checkpoint))
    else:
        tokenizer = AutoTokenizer.from_pretrained(str(checkpoint), trust_remote_code=True)
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token
        model = AutoModelForCausalLM.from_pretrained(
            str(checkpoint), device_map="auto", trust_remote_code=True,
            torch_dtype=torch.float16,
        )

    model.eval()
    device = next(model.parameters()).device

    # Select questions
    all_questions = []
    if quick:
        all_questions = TIER1_RECALL[:3] + TIER2_INTERPOLATION[:3] + TIER3_EXTRAPOLATION[:3]
    else:
        all_questions = TIER1_RECALL + TIER2_INTERPOLATION + TIER3_EXTRAPOLATION

    results_by_tier = {1: [], 2: [], 3: []}

    print(f"\n  Running {len(all_questions)} geometric questions across 3 tiers...\n")

    for item in all_questions:
        prompt = f"### Instruction:\n{item['question']}\n\n### Response:\n"
        inputs = tokenizer(prompt, return_tensors="pt").to(device)

        with torch.no_grad():
            outputs = model.generate(
                **inputs, max_new_tokens=200, do_sample=False,
                return_dict_in_generate=True, output_scores=True,
            )

        generated = tokenizer.decode(
            outputs.sequences[0][inputs.input_ids.shape[-1]:],
            skip_special_tokens=True,
        )

        is_correct = keyword_match(generated, item["accept"])

        # Confidence from token probabilities
        if outputs.scores:
            max_probs = [torch.softmax(s, dim=-1).max().item() for s in outputs.scores]
            avg_conf = sum(max_probs) / len(max_probs) if max_probs else 0.5
        else:
            avg_conf = 0.5

        result = {
            "id": item["id"],
            "correct": is_correct,
            "confidence": avg_conf,
            "response": generated[:150],
            "note": item["note"],
        }
        results_by_tier[item["tier"]].append(result)

        tier_label = ["", "RECALL", "INTERPOLATION", "EXTRAPOLATION"][item["tier"]]
        status = "PASS" if is_correct else "FAIL"
        print(f"  [{status}] T{item['tier']} {item['id']}: {generated[:80]}...")

    # Compute tier scores
    scores = {}
    for tier in [1, 2, 3]:
        items = results_by_tier[tier]
        if items:
            correct = sum(1 for r in items if r["correct"])
            total = len(items)
            avg_conf = sum(r["confidence"] for r in items) / len(items)
            scores[tier] = {
                "correct": correct,
                "total": total,
                "accuracy": correct / total,
                "avg_confidence": avg_conf,
            }

    tier_names = {1: "RECALL", 2: "INTERPOLATION", 3: "EXTRAPOLATION"}

    print(f"\n  {'='*55}")
    print(f"  GEOMETRIC BENCHMARK: {checkpoint_path}")
    print(f"  {'='*55}")
    for tier in [1, 2, 3]:
        if tier in scores:
            s = scores[tier]
            print(f"  Tier {tier} ({tier_names[tier]:<15}): {s['correct']}/{s['total']} ({s['accuracy']:.0%})  conf={s['avg_confidence']:.3f}")

    # The key metric: extrapolation gap
    if 1 in scores and 3 in scores:
        gap = scores[1]["accuracy"] - scores[3]["accuracy"]
        print(f"\n  Extrapolation gap (T1-T3): {gap:.0%}")
        if gap < 0.1:
            print("  >>> Model generalizes geometrically! Gap < 10%")
        elif gap < 0.3:
            print("  >>> Moderate generalization. Bounded may help here.")
        else:
            print("  >>> Large gap — model is memorizing, not reasoning.")

    return {
        "checkpoint": str(checkpoint_path),
        "scores": {str(k): v for k, v in scores.items()},
        "details": {str(k): v for k, v in results_by_tier.items()},
    }


def compare_all():
    """Compare all three modes on geometric benchmark."""
    modes = ["standard", "bounded", "hybrid"]
    all_results = {}

    for mode in modes:
        checkpoint = CHECKPOINT_DIR / f"brt-science-{mode}" / "final"
        if not checkpoint.exists():
            print(f"  [SKIP] {mode}: not found")
            continue
        all_results[mode] = evaluate_model(str(checkpoint))

    if len(all_results) < 2:
        print("\n  Need at least 2 checkpoints.")
        return

    # Comparison
    print(f"\n{'='*70}")
    print("  GEOMETRIC GENERALIZATION COMPARISON")
    print(f"{'='*70}\n")

    tier_names = {1: "Recall", 2: "Interpolation", 3: "Extrapolation"}

    header = f"  {'Tier':<20}"
    for mode in all_results:
        header += f" {mode:<15}"
    print(header)
    print(f"  {'-'*65}")

    for tier in [1, 2, 3]:
        row = f"  T{tier} {tier_names[tier]:<15}"
        for mode in all_results:
            s = all_results[mode]["scores"].get(str(tier), {})
            acc = s.get("accuracy", 0)
            row += f" {acc:<15.0%}"
        print(row)

    # Extrapolation gap comparison
    print(f"\n  {'Gap (T1-T3)':<20}", end="")
    for mode in all_results:
        s1 = all_results[mode]["scores"].get("1", {}).get("accuracy", 0)
        s3 = all_results[mode]["scores"].get("3", {}).get("accuracy", 0)
        gap = s1 - s3
        print(f" {gap:<15.0%}", end="")
    print()

    print(f"\n  INTERPRETATION:")
    print(f"  - If all modes get ~100% on T1: memorization works (expected)")
    print(f"  - If bounded/hybrid beat standard on T2+T3: geometry helps")
    print(f"  - If bounded gets ~100% on T3: model reads geometry, not facts")
    print(f"  - Smallest T1-T3 gap = best geometric generalization")

    # Save
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    path = RESULTS_DIR / "geometric_comparison.json"
    with open(path, "w") as f:
        json.dump(
            {mode: r["scores"] for mode, r in all_results.items()},
            f, indent=2,
        )
    print(f"\n  Saved: {path}")


def main():
    parser = argparse.ArgumentParser(description="BRT Geometric Generalization Benchmark")
    parser.add_argument("--checkpoint", help="Path to checkpoint")
    parser.add_argument("--compare", action="store_true", help="Compare all modes")
    parser.add_argument("--quick", action="store_true", help="Quick test (9 questions)")
    args = parser.parse_args()

    print("=" * 60)
    print("  BRT Geometric Generalization Benchmark")
    print("  Tier 1: Recall | Tier 2: Interpolation | Tier 3: Extrapolation")
    print("=" * 60)

    if args.compare:
        compare_all()
    elif args.checkpoint:
        results = evaluate_model(args.checkpoint, quick=args.quick)
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        name = Path(args.checkpoint).parent.name
        path = RESULTS_DIR / f"geometric_{name}.json"
        with open(path, "w") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\n  Saved: {path}")
    else:
        print("  Usage:")
        print("    python training/benchmark_geometric.py --checkpoint <path>")
        print("    python training/benchmark_geometric.py --compare")
        print("    python training/benchmark_geometric.py --checkpoint <path> --quick")


if __name__ == "__main__":
    main()
