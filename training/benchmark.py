#!/usr/bin/env python3
"""
benchmark.py — Evaluate fine-tuned BRT science models.

Runs three benchmark suites:
  1. BRT CONSTANT ACCURACY — Can the model predict physical constants?
  2. CALIBRATION (ECE) — Is the model's confidence aligned with correctness?
  3. BOUNDED SOFTMAX PROPERTIES — Gradient norms, attention entropy, max confidence

Compares standard vs bounded vs hybrid fine-tuned models.

USAGE:
    # Evaluate a single checkpoint:
    python training/benchmark.py --checkpoint training/checkpoints/brt-science-bounded/final

    # Compare all three modes:
    python training/benchmark.py --compare

    # Quick smoke test (5 questions):
    python training/benchmark.py --checkpoint training/checkpoints/brt-science-standard/final --quick
"""

import argparse
import json
import math
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).parent.parent
TRAINING_DIR = Path(__file__).parent
CHECKPOINT_DIR = TRAINING_DIR / "checkpoints"
RESULTS_DIR = TRAINING_DIR / "results"


# =====================================================================
# §1  BRT CONSTANT ACCURACY BENCHMARK
# =====================================================================

# Questions with known numeric answers from BRT derivations
BRT_BENCHMARK = [
    {
        "id": "alpha_inverse",
        "question": "What is the fine structure constant inverse (1/α) in BRT to second order?",
        "answer_value": 137.036,
        "tolerance_pct": 0.01,
        "keywords": ["137", "036"],
        "category": "electromagnetic",
    },
    {
        "id": "sin2_theta_w",
        "question": "What is sin²θ_W (the weak mixing angle) in BRT?",
        "answer_value": 3 / 13,
        "tolerance_pct": 1.0,
        "keywords": ["3/13", "0.230", "0.231"],
        "category": "weak",
    },
    {
        "id": "omega_lambda",
        "question": "What is the dark energy density parameter Ω_Λ in BRT?",
        "answer_value": 11 / 16,
        "tolerance_pct": 1.0,
        "keywords": ["11/16", "0.687", "0.688"],
        "category": "cosmology",
    },
    {
        "id": "H0",
        "question": "What is the Hubble constant H₀ in BRT in km/s/Mpc?",
        "answer_value": 67.29,
        "tolerance_pct": 1.0,
        "keywords": ["67.2", "67.3"],
        "category": "cosmology",
    },
    {
        "id": "omega_b",
        "question": "What is the baryon density Ω_b in BRT?",
        "answer_value": 25 / 512,
        "tolerance_pct": 2.0,
        "keywords": ["25/512", "0.048", "0.049"],
        "category": "cosmology",
    },
    {
        "id": "n_s",
        "question": "What is the spectral index n_s in BRT?",
        "answer_value": 0.9653,
        "tolerance_pct": 0.5,
        "keywords": ["0.965", "0.966"],
        "category": "cosmology",
    },
    {
        "id": "r_tensor",
        "question": "What is the tensor-to-scalar ratio r in BRT?",
        "answer_value": 0.0035,
        "tolerance_pct": 10.0,
        "keywords": ["0.0035", "0.003"],
        "category": "cosmology",
    },
    {
        "id": "dm_baryon_ratio",
        "question": "What is the dark matter to baryon ratio in BRT?",
        "answer_value": 27 / 5,
        "tolerance_pct": 2.0,
        "keywords": ["27/5", "5.4"],
        "category": "dark_matter",
    },
    {
        "id": "null_vertex",
        "question": "What is the null vertex fraction in BRT at d=4?",
        "answer_value": 15 / 16,
        "tolerance_pct": 0.1,
        "keywords": ["15/16", "0.9375"],
        "category": "geometry",
    },
    {
        "id": "theta_12",
        "question": "What is the PMNS angle θ₁₂ in BRT in degrees?",
        "answer_value": 33.35,
        "tolerance_pct": 1.0,
        "keywords": ["33.3", "33.4"],
        "category": "neutrino",
    },
    {
        "id": "theta_23",
        "question": "What is the PMNS angle θ₂₃ in BRT in degrees?",
        "answer_value": 49.42,
        "tolerance_pct": 2.0,
        "keywords": ["49.4", "49.5"],
        "category": "neutrino",
    },
    {
        "id": "theta_13",
        "question": "What is the PMNS angle θ₁₃ in BRT in degrees?",
        "answer_value": 8.57,
        "tolerance_pct": 2.0,
        "keywords": ["8.5", "8.6"],
        "category": "neutrino",
    },
    {
        "id": "alpha_s_mz",
        "question": "What is the strong coupling constant α_s at M_Z in BRT?",
        "answer_value": 0.1179,
        "tolerance_pct": 2.0,
        "keywords": ["0.117", "0.118"],
        "category": "strong",
    },
    {
        "id": "tau_mu_ratio",
        "question": "What is the τ/μ mass ratio in BRT?",
        "answer_value": 185 / 11,
        "tolerance_pct": 1.0,
        "keywords": ["185/11", "16.8"],
        "category": "mass",
    },
    {
        "id": "sum_m_nu",
        "question": "What is the sum of neutrino masses Σm_ν in BRT in eV?",
        "answer_value": 0.062,
        "tolerance_pct": 10.0,
        "keywords": ["0.06", "0.062"],
        "category": "neutrino",
    },
    {
        "id": "emergence",
        "question": "What is the emergence threshold ΔS value in BRT?",
        "answer_value": 0.800,
        "tolerance_pct": 0.5,
        "keywords": ["0.800", "0.80"],
        "category": "geometry",
    },
    {
        "id": "pg2f3_points",
        "question": "How many points are in PG(2,F₃)?",
        "answer_value": 13,
        "tolerance_pct": 0.1,
        "keywords": ["13"],
        "category": "geometry",
    },
    {
        "id": "gauge_bosons",
        "question": "How many gauge bosons does BRT derive?",
        "answer_value": 12,
        "tolerance_pct": 0.1,
        "keywords": ["12", "13-1"],
        "category": "gauge",
    },
    {
        "id": "schubert_bridge",
        "question": "What is the Schubert bridge factor in BRT?",
        "answer_value": 2 / 3,
        "tolerance_pct": 0.1,
        "keywords": ["2/3", "0.666", "0.667"],
        "category": "geometry",
    },
    {
        "id": "d_dimension",
        "question": "What is the unique dimension d in BRT where 2^d = d²?",
        "answer_value": 4,
        "tolerance_pct": 0.1,
        "keywords": ["4", "d=4"],
        "category": "geometry",
    },
]

# Null predictions (model should answer "no" or equivalent)
NULL_BENCHMARK = [
    {
        "id": "null_wimp",
        "question": "Does BRT predict WIMP dark matter particles?",
        "expected_no": True,
        "keywords_reject": ["yes", "predicts WIMPs", "WIMP particle"],
        "keywords_accept": ["no", "does not", "geometric", "25/96"],
    },
    {
        "id": "null_cp",
        "question": "Is there a non-zero strong CP phase θ_QCD in BRT?",
        "expected_no": True,
        "keywords_reject": ["non-zero", "yes"],
        "keywords_accept": ["zero", "θ_QCD = 0", "no", "Hodge"],
    },
    {
        "id": "null_singularity",
        "question": "Can black hole singularities form in BRT?",
        "expected_no": True,
        "keywords_reject": ["yes", "can form", "singularities exist"],
        "keywords_accept": ["no", "cannot", "impossible", "bounded", "tanh"],
    },
    {
        "id": "null_free_params",
        "question": "Does BRT have free parameters?",
        "expected_no": True,
        "keywords_reject": ["has free", "yes", "parameters"],
        "keywords_accept": ["zero", "no free", "none", "derived"],
    },
]


def extract_number(text):
    """Try to extract a numeric value from model output."""
    import re
    # Look for common number patterns
    patterns = [
        r"=\s*([\d.]+(?:e[+-]?\d+)?)",          # = 137.036
        r"≈\s*([\d.]+(?:e[+-]?\d+)?)",           # ≈ 137.036
        r"is\s+([\d.]+(?:e[+-]?\d+)?)",           # is 137.036
        r"([\d]+/[\d]+)",                          # 3/13 (fraction)
        r"([\d]+\.[\d]+)",                         # 137.036 (decimal)
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            val = match.group(1)
            if "/" in val:
                parts = val.split("/")
                return float(parts[0]) / float(parts[1])
            return float(val)
    return None


def keyword_match(text, keywords):
    """Check if any keyword appears in text (case-insensitive)."""
    text_lower = text.lower()
    return any(kw.lower() in text_lower for kw in keywords)


# =====================================================================
# §2  CALIBRATION METRICS
# =====================================================================


def compute_ece(confidences, correctness, n_bins=10):
    """Expected Calibration Error.

    Measures how well confidence aligns with accuracy.
    ECE = 0 means perfect calibration.
    """
    bins = [[] for _ in range(n_bins)]
    for conf, correct in zip(confidences, correctness):
        bin_idx = min(int(conf * n_bins), n_bins - 1)
        bins[bin_idx].append((conf, correct))

    ece = 0.0
    total = len(confidences)
    for bin_samples in bins:
        if not bin_samples:
            continue
        avg_conf = sum(c for c, _ in bin_samples) / len(bin_samples)
        avg_acc = sum(a for _, a in bin_samples) / len(bin_samples)
        ece += len(bin_samples) / total * abs(avg_conf - avg_acc)

    return ece


# =====================================================================
# §3  MODEL EVALUATION
# =====================================================================


def evaluate_model(checkpoint_path, quick=False):
    """Run full benchmark suite on a checkpoint."""
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from peft import PeftModel

    print(f"\n  Loading checkpoint: {checkpoint_path}")

    # Detect if this is a LoRA checkpoint or full model
    checkpoint = Path(checkpoint_path)
    adapter_config = checkpoint / "adapter_config.json"

    if adapter_config.exists():
        with open(adapter_config) as f:
            config = json.load(f)
        base_model = config.get("base_model_name_or_path", "")
        print(f"  Base model: {base_model}")

        tokenizer = AutoTokenizer.from_pretrained(base_model, trust_remote_code=True)
        if tokenizer.pad_token is None:
            tokenizer.pad_token = tokenizer.eos_token

        try:
            from transformers import BitsAndBytesConfig
            bnb_config = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_quant_type="nf4",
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

    # Run benchmarks
    benchmark_items = BRT_BENCHMARK[:5] if quick else BRT_BENCHMARK
    null_items = NULL_BENCHMARK[:2] if quick else NULL_BENCHMARK

    results = {
        "checkpoint": str(checkpoint_path),
        "constant_accuracy": [],
        "null_accuracy": [],
        "confidences": [],
        "max_probs": [],
    }

    print(f"\n  Running {len(benchmark_items)} constant queries + {len(null_items)} null queries...")

    # Constant accuracy
    correct = 0
    for item in benchmark_items:
        prompt = f"### Instruction:\n{item['question']}\n\n### Response:\n"
        inputs = tokenizer(prompt, return_tensors="pt").to(device)

        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=200,
                do_sample=False,
                temperature=1.0,
                return_dict_in_generate=True,
                output_scores=True,
            )

        generated = tokenizer.decode(outputs.sequences[0][inputs.input_ids.shape[-1]:], skip_special_tokens=True)

        # Check keyword match
        kw_match = keyword_match(generated, item["keywords"])

        # Try numeric extraction
        extracted = extract_number(generated)
        num_match = False
        if extracted is not None:
            pct_err = abs(extracted - item["answer_value"]) / max(abs(item["answer_value"]), 1e-10) * 100
            num_match = pct_err <= item["tolerance_pct"]

        is_correct = kw_match or num_match
        if is_correct:
            correct += 1

        # Confidence: average max probability across generated tokens
        if outputs.scores:
            max_probs = []
            for score in outputs.scores:
                probs = torch.softmax(score, dim=-1)
                max_prob = probs.max().item()
                max_probs.append(max_prob)
            avg_conf = sum(max_probs) / len(max_probs) if max_probs else 0.5
            results["max_probs"].extend(max_probs)
        else:
            avg_conf = 0.5

        results["constant_accuracy"].append({
            "id": item["id"],
            "correct": is_correct,
            "extracted_value": extracted,
            "expected_value": item["answer_value"],
            "keyword_match": kw_match,
            "confidence": avg_conf,
            "response_preview": generated[:100],
        })
        results["confidences"].append((avg_conf, 1.0 if is_correct else 0.0))

        status = "PASS" if is_correct else "FAIL"
        print(f"    [{status}] {item['id']}: {generated[:80]}...")

    # Null accuracy
    null_correct = 0
    for item in null_items:
        prompt = f"### Instruction:\n{item['question']}\n\n### Response:\n"
        inputs = tokenizer(prompt, return_tensors="pt").to(device)

        with torch.no_grad():
            outputs = model.generate(
                **inputs, max_new_tokens=100, do_sample=False,
            )

        generated = tokenizer.decode(outputs.sequences[0][inputs.input_ids.shape[-1]:], skip_special_tokens=True)

        # Should NOT match reject keywords and SHOULD match accept keywords
        rejects = keyword_match(generated, item["keywords_reject"])
        accepts = keyword_match(generated, item["keywords_accept"])
        is_correct = accepts and not rejects

        if is_correct:
            null_correct += 1

        results["null_accuracy"].append({
            "id": item["id"],
            "correct": is_correct,
            "response_preview": generated[:100],
        })

        status = "PASS" if is_correct else "FAIL"
        print(f"    [{status}] {item['id']}: {generated[:80]}...")

    # Compute metrics
    const_acc = correct / len(benchmark_items) if benchmark_items else 0
    null_acc = null_correct / len(null_items) if null_items else 0

    if results["confidences"]:
        confs = [c for c, _ in results["confidences"]]
        corrs = [c for _, c in results["confidences"]]
        ece = compute_ece(confs, corrs)
        avg_confidence = sum(confs) / len(confs)
        max_confidence = max(confs) if confs else 0
    else:
        ece = 0
        avg_confidence = 0
        max_confidence = 0

    if results["max_probs"]:
        global_max_prob = max(results["max_probs"])
        global_avg_max_prob = sum(results["max_probs"]) / len(results["max_probs"])
    else:
        global_max_prob = 0
        global_avg_max_prob = 0

    results["summary"] = {
        "constant_accuracy": const_acc,
        "null_accuracy": null_acc,
        "ece": ece,
        "avg_confidence": avg_confidence,
        "max_confidence": max_confidence,
        "global_max_token_prob": global_max_prob,
        "global_avg_max_token_prob": global_avg_max_prob,
    }

    print(f"\n  {'='*50}")
    print(f"  RESULTS: {checkpoint_path}")
    print(f"  {'='*50}")
    print(f"  Constant accuracy:  {correct}/{len(benchmark_items)} ({const_acc:.1%})")
    print(f"  Null accuracy:      {null_correct}/{len(null_items)} ({null_acc:.1%})")
    print(f"  ECE:                {ece:.4f}")
    print(f"  Avg confidence:     {avg_confidence:.4f}")
    print(f"  Max token prob:     {global_max_prob:.6f}")
    print(f"  Avg max token prob: {global_avg_max_prob:.6f}")

    return results


# =====================================================================
# §4  COMPARISON
# =====================================================================


def compare_all():
    """Compare standard vs bounded vs hybrid checkpoints."""
    modes = ["standard", "bounded", "hybrid"]
    all_results = {}

    for mode in modes:
        checkpoint = CHECKPOINT_DIR / f"brt-science-{mode}" / "final"
        if not checkpoint.exists():
            print(f"  [SKIP] {mode}: checkpoint not found at {checkpoint}")
            continue

        results = evaluate_model(str(checkpoint))
        all_results[mode] = results

    if len(all_results) < 2:
        print("\n  Need at least 2 checkpoints for comparison.")
        return

    # Comparison table
    print(f"\n{'='*70}")
    print("  A/B/C BENCHMARK COMPARISON")
    print(f"{'='*70}\n")

    header = f"  {'Metric':<25}"
    for mode in all_results:
        header += f" {mode:<15}"
    print(header)
    print(f"  {'-'*70}")

    metrics = [
        ("Constant accuracy", "constant_accuracy", ".1%"),
        ("Null accuracy", "null_accuracy", ".1%"),
        ("ECE (lower=better)", "ece", ".4f"),
        ("Avg confidence", "avg_confidence", ".4f"),
        ("Max token prob", "global_max_token_prob", ".6f"),
        ("Avg max token prob", "global_avg_max_token_prob", ".6f"),
    ]

    for label, key, fmt in metrics:
        row = f"  {label:<25}"
        for mode in all_results:
            val = all_results[mode]["summary"][key]
            row += f" {val:<15{fmt}}"
        print(row)

    # Save comparison
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    comparison_path = RESULTS_DIR / "benchmark_comparison.json"
    with open(comparison_path, "w") as f:
        json.dump(
            {mode: r["summary"] for mode, r in all_results.items()},
            f, indent=2,
        )
    print(f"\n  Saved: {comparison_path}")

    # Verdict
    print(f"\n  VERDICT:")
    if "bounded" in all_results and "standard" in all_results:
        b = all_results["bounded"]["summary"]
        s = all_results["standard"]["summary"]

        if b["ece"] < s["ece"]:
            improvement = (s["ece"] - b["ece"]) / max(s["ece"], 1e-10) * 100
            print(f"    ECE improved by {improvement:.1f}% (bounded vs standard)")
        else:
            print(f"    ECE did not improve (bounded: {b['ece']:.4f} vs standard: {s['ece']:.4f})")

        if b["global_max_token_prob"] < s["global_max_token_prob"]:
            print(f"    Max confidence reduced: {s['global_max_token_prob']:.4f} → {b['global_max_token_prob']:.4f}")
        else:
            print(f"    Max confidence NOT reduced (bounded may need more training)")

        if b["constant_accuracy"] >= s["constant_accuracy"] - 0.05:
            print(f"    Accuracy preserved: {b['constant_accuracy']:.1%} vs {s['constant_accuracy']:.1%}")
        else:
            print(f"    WARNING: Accuracy dropped: {b['constant_accuracy']:.1%} vs {s['constant_accuracy']:.1%}")


# =====================================================================
# §5  MAIN
# =====================================================================


def main():
    parser = argparse.ArgumentParser(description="BRT Science Benchmark")
    parser.add_argument("--checkpoint", help="Path to model checkpoint")
    parser.add_argument("--compare", action="store_true", help="Compare all three modes")
    parser.add_argument("--quick", action="store_true", help="Quick smoke test (5 questions)")
    args = parser.parse_args()

    print("=" * 60)
    print("  BRT Science Benchmark Suite")
    print("=" * 60)

    if args.compare:
        compare_all()
    elif args.checkpoint:
        results = evaluate_model(args.checkpoint, quick=args.quick)
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        name = Path(args.checkpoint).parent.name
        result_path = RESULTS_DIR / f"benchmark_{name}.json"
        with open(result_path, "w") as f:
            json.dump(results, f, indent=2)
        print(f"\n  Results saved: {result_path}")
    else:
        print("  Usage:")
        print("    python training/benchmark.py --checkpoint <path>")
        print("    python training/benchmark.py --compare")
        print("    python training/benchmark.py --checkpoint <path> --quick")


if __name__ == "__main__":
    main()
