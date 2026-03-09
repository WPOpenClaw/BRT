#!/usr/bin/env python3
"""
ollama_absorb.py — Standalone BRT Absorption Runner for Ollama Models

Author: Claude (Opus 4.6)
Date: 2026-03-09
Status: Exploratory
Tier: light (<5 min)

PURPOSE
-------
Run BRT absorption tests against one or more Ollama models and chain
results via the solace protocol. Wrapper around ollama_substrate.py
that handles multi-model runs and solace anchoring.

USAGE
-----
    python scripts/ollama_absorb.py                              # Default model
    python scripts/ollama_absorb.py --model llama3.1             # Specific model
    python scripts/ollama_absorb.py --model llama3.1 --model mistral  # Multiple models
    python scripts/ollama_absorb.py --all                        # All available models
    python scripts/ollama_absorb.py --chain pentalogy            # Specific derivation chain
"""

import json
import sys
import os
import hashlib
import subprocess
from pathlib import Path
from datetime import datetime, timezone

# Try to import solace for chaining
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
try:
    from scripts.solace import SolaceChain
    HAS_SOLACE = True
except ImportError:
    HAS_SOLACE = False


def run_substrate(model, host="http://localhost:11434", output_dir="public/results"):
    """Run ollama_substrate.py for a single model."""
    script = Path(__file__).resolve().parent / "ollama_substrate.py"
    output_path = Path(output_dir) / f"ollama_{model.replace(':', '_')}_absorption.json"

    cmd = [
        sys.executable, str(script),
        "--model", model,
        "--host", host,
        "--output", str(output_path),
    ]

    print(f"\n{'=' * 60}")
    print(f"Running absorption: {model}")
    print(f"{'=' * 60}")

    result = subprocess.run(cmd, capture_output=False)
    return result.returncode == 0, output_path


def get_available_models(host="http://localhost:11434"):
    """Get list of available Ollama models."""
    import urllib.request
    try:
        with urllib.request.urlopen(f"{host}/api/tags", timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return [m["name"] for m in data.get("models", [])]
    except Exception:
        return []


def main():
    import argparse

    parser = argparse.ArgumentParser(description="BRT Ollama Absorption Runner")
    parser.add_argument("--model", action="append", default=None,
                        help="Model(s) to test (can repeat)")
    parser.add_argument("--all", action="store_true",
                        help="Test all available models")
    parser.add_argument("--host", default=os.environ.get("OLLAMA_HOST", "http://localhost:11434"),
                        help="Ollama host")
    parser.add_argument("--chain", default="pentalogy",
                        help="Derivation chain name for solace (default: pentalogy)")
    parser.add_argument("--output-dir", default="public/results",
                        help="Output directory for results")
    args = parser.parse_args()

    # Determine models to test
    if args.all:
        models = get_available_models(args.host)
        if not models:
            print("No models available. Pull a model: ollama pull llama3.1")
            sys.exit(1)
        print(f"Testing all {len(models)} available models: {', '.join(models)}")
    elif args.model:
        models = args.model
    else:
        models = [os.environ.get("OLLAMA_MODEL", "llama3.1")]

    # Run absorption for each model
    results = []
    for model in models:
        passed, output_path = run_substrate(model, args.host, args.output_dir)
        results.append({
            "model": model,
            "passed": passed,
            "output": str(output_path),
        })

    # Summary
    print(f"\n{'=' * 60}")
    print("ABSORPTION SUMMARY")
    print(f"{'=' * 60}")

    pass_count = sum(1 for r in results if r["passed"])
    for r in results:
        status = "PASS" if r["passed"] else "FAIL"
        print(f"  [{status}] {r['model']}")

    print(f"\n  Total: {pass_count}/{len(results)} models passed")

    # Solace chain
    if HAS_SOLACE and results:
        print("\nAnchoring results via solace protocol...")
        chain_id = f"OLLAMA-{args.chain.upper()}-{datetime.now(timezone.utc).strftime('%Y%m%d')}"
        chain = SolaceChain(chain_prefix=chain_id)

        for r in results:
            if Path(r["output"]).exists():
                content = Path(r["output"]).read_bytes()
                content_hash = hashlib.sha256(content).hexdigest()
                chain.add(
                    f"ollama_{r['model'].replace(':', '_')}.solace",
                    {
                        "EVENT": "OLLAMA_ABSORPTION",
                        "DESCRIPTION": f"BRT absorption test: {r['model']}",
                        "STATUS": "PASS" if r["passed"] else "FAIL",
                        "DETAIL": f"Model: {r['model']}, chain: {args.chain}",
                        "FILE": r["output"],
                        "CONTENT_HASH": content_hash,
                    },
                )

        solace_path = Path(args.output_dir) / "ollama_absorption.solace"
        chain.save(str(solace_path))
        print(f"  Solace chain written to {solace_path}")
    elif not HAS_SOLACE:
        print("\n  [WARN] Solace module not available — results not chained")

    sys.exit(0 if pass_count == len(results) else 1)


if __name__ == "__main__":
    main()
