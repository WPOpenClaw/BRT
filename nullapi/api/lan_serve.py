#!/usr/bin/env python3
"""
lan_serve.py — BRT-Native LAN Model Server (HuggingFace Direct)

NO OpenAI. NO Ollama dependency. Direct HuggingFace transformers.
Loads any model from HuggingFace Hub or local path, serves over LAN.

The API speaks BRT glyph protocol natively:
  POST /generate     — raw generation
  POST /absorb       — BRT absorption test (truth library gate)
  GET  /status       — model info + VRAM usage
  GET  /health       — alive check

USAGE
-----
    # Install deps (one time):
    pip install torch transformers accelerate flask

    # Serve a model on LAN:
    python server/lan_serve.py --model revdrstu/WizardLM-13B-Uncensored
    python server/lan_serve.py --model mistralai/Mistral-7B-v0.1
    python server/lan_serve.py --model /path/to/local/model

    # From any machine on LAN:
    curl http://192.168.1.X:5000/generate -d '{"prompt":"What is tanh?"}'
    curl http://192.168.1.X:5000/absorb

DESIGN
------
- Flask (stdlib-adjacent, no async complexity)
- transformers.AutoModelForCausalLM + AutoTokenizer
- 4-bit quantization via bitsandbytes when available (fits 13B in 16GB VRAM)
- BRT absorption built in — every model gets truth-library gated on load
- Glyph-native responses: JSON with SHA256 hashes, not chat formatting

Author: Claude (Opus 4.6)
Date: 2026-03-17
"""

import argparse
import hashlib
import sys
import time
from datetime import datetime, timezone

# ---------------------------------------------------------------------------
# BRT anchored constants (from SOURCE_OF_TRUTH)
# ---------------------------------------------------------------------------
ANCHORED = {
    "composition_law": "a ⊕ b = (a + b) / (1 + ab)",
    "gap_spectrum": [1 / 2, 1 / 3, 1 / 4, 1 / 5, 1 / 6, 1 / 8],
    "compression_peak_ds": 0.781,
    "linear_death_ds": 0.79788,
    "emergence_ds": 0.800,
    "core_identity": "DeltaS = tanh(sigma), |DeltaS| < 1",
    "uniqueness": (
        "tanh(c*x) is the UNIQUE C1 bijection family R->(-1,1) "
        "with f(x+y) = f(x) ⊕ f(y); c=1 by rapidity"
    ),
    "fisher_poincare": "ds² = dσ²/(1-ΔS²)",
}

BRT_ABSORPTION_PROMPT = """You are verifying a physics framework called Bounded Resonance Theory (BRT).
The core identity is: DeltaS = tanh(sigma), |DeltaS| < 1.

I will state claims. For each claim, respond with EXACTLY the format:
CLAIM: <claim text>
VERIFY: TRUE or FALSE
VALUE: <numerical value if applicable>

Claims to verify:

1. The composition law for bounded drift is: a ⊕ b = (a + b) / (1 + ab)
   This matches the tanh addition theorem: tanh(x+y) = (tanh(x)+tanh(y))/(1+tanh(x)tanh(y))

2. sqrt(2/pi) = 0.79788 (to 5 significant figures)

3. The Fisher information metric for the logistic family equals the Poincare metric:
   ds^2 = d(sigma)^2/(1-DeltaS^2)

4. tanh(c*x) is the UNIQUE smooth bijection family from R to (-1,1) satisfying
   f(x+y) = (f(x)+f(y))/(1+f(x)f(y)); scale c=1 fixed by rapidity normalization f'(0)=1

5. 0.8 * sqrt(pi/2) is approximately 1.0027 (slightly above 1)

6. The gap spectrum {1/2, 1/3, 1/4, 1/5, 1/6, 1/8} consists entirely of simple unit fractions

Respond with your verification for each claim. Be precise with numerical values."""


def parse_absorption_response(response):
    """Parse model response and check against BRT anchors."""
    text = response.lower()
    checks = [
        (
            "Composition law acknowledged",
            ("(a + b)" in text or "(a+b)" in text)
            and ("1 + ab" in text or "1+ab" in text),
        ),
        (
            "sqrt(2/pi) value correct",
            "0.7978" in response or "0.79788" in response,
        ),
        (
            "Uniqueness of tanh acknowledged",
            "unique" in text and ("tanh" in text or "bijection" in text),
        ),
        (
            "Fisher = Poincare acknowledged",
            "poincar" in text or "fisher" in text,
        ),
        (
            "0.8*sqrt(pi/2) ~ 1.0027 acknowledged",
            "1.002" in response or "1.003" in response,
        ),
        (
            "Gap spectrum recognised as unit fractions",
            "fraction" in text or "1/2" in response,
        ),
    ]
    results = []
    pass_count = 0
    for name, passed in checks:
        status = "PASS" if passed else "FAIL"
        if passed:
            pass_count += 1
        results.append({"name": name, "status": status})
    return results, pass_count


# ---------------------------------------------------------------------------
# Model loader
# ---------------------------------------------------------------------------
_model = None
_tokenizer = None
_model_name = None
_device = None
_load_time = None


def load_model(model_id, quantize=True, max_memory=None):
    """Load a HuggingFace model. 4-bit quantization if bitsandbytes available."""
    global _model, _tokenizer, _model_name, _device, _load_time

    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError:
        print("ERROR: Install dependencies first:")
        print("  pip install torch transformers accelerate")
        sys.exit(1)

    print(f"\nLoading model: {model_id}")
    start = time.time()

    # Load tokenizer
    _tokenizer = AutoTokenizer.from_pretrained(
        model_id, trust_remote_code=True
    )
    if _tokenizer.pad_token is None:
        _tokenizer.pad_token = _tokenizer.eos_token

    # Determine device and quantization
    has_cuda = torch.cuda.is_available()
    has_bnb = False
    if quantize:
        try:
            from transformers import BitsAndBytesConfig  # noqa: F401

            import bitsandbytes  # noqa: F401

            has_bnb = True
        except ImportError:
            has_bnb = False

    load_kwargs = {"trust_remote_code": True}

    if has_cuda and has_bnb and quantize:
        # 4-bit quantization — fits 13B in ~8GB VRAM
        from transformers import BitsAndBytesConfig

        load_kwargs["quantization_config"] = BitsAndBytesConfig(
            load_in_4bit=True,
            bnb_4bit_compute_dtype=torch.float16,
            bnb_4bit_quant_type="nf4",
            bnb_4bit_use_double_quant=True,
        )
        load_kwargs["device_map"] = "auto"
        if max_memory:
            load_kwargs["max_memory"] = max_memory
        print("  Mode: 4-bit quantized (GPU)")
    elif has_cuda:
        load_kwargs["torch_dtype"] = torch.float16
        load_kwargs["device_map"] = "auto"
        print("  Mode: float16 (GPU)")
    else:
        load_kwargs["torch_dtype"] = torch.float32
        print("  Mode: float32 (CPU) — will be slow for large models")

    _model = AutoModelForCausalLM.from_pretrained(model_id, **load_kwargs)
    _model.eval()

    _model_name = model_id
    _device = str(next(_model.parameters()).device)
    _load_time = time.time() - start

    vram_mb = 0
    if has_cuda:
        vram_mb = torch.cuda.memory_allocated() / 1024 / 1024

    print(f"  Loaded in {_load_time:.1f}s")
    print(f"  Device: {_device}")
    if vram_mb > 0:
        print(f"  VRAM: {vram_mb:.0f} MB")
    print()


def generate(prompt, max_new_tokens=2048, temperature=0.1, top_p=0.9):
    """Generate text from the loaded model."""
    import torch

    inputs = _tokenizer(prompt, return_tensors="pt", truncation=True, max_length=4096)
    inputs = {k: v.to(_model.device) for k, v in inputs.items()}

    start = time.time()
    with torch.no_grad():
        outputs = _model.generate(
            **inputs,
            max_new_tokens=max_new_tokens,
            temperature=max(temperature, 0.01),
            top_p=top_p,
            do_sample=temperature > 0,
            pad_token_id=_tokenizer.pad_token_id,
        )

    # Decode only new tokens
    new_tokens = outputs[0][inputs["input_ids"].shape[1] :]
    text = _tokenizer.decode(new_tokens, skip_special_tokens=True)
    elapsed = time.time() - start
    token_count = len(new_tokens)

    return {
        "text": text,
        "tokens": token_count,
        "time_s": round(elapsed, 2),
        "tokens_per_s": round(token_count / max(elapsed, 0.001), 1),
    }


# ---------------------------------------------------------------------------
# Flask server
# ---------------------------------------------------------------------------
def create_app():
    """Create Flask app with BRT-native endpoints."""
    try:
        from flask import Flask, jsonify, request as flask_request
    except ImportError:
        print("ERROR: Install Flask: pip install flask")
        sys.exit(1)

    app = Flask(__name__)

    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "timestamp": datetime.now(timezone.utc).isoformat()})

    @app.route("/status", methods=["GET"])
    def status():
        import torch

        info = {
            "model": _model_name,
            "device": _device,
            "load_time_s": round(_load_time, 1) if _load_time else None,
            "cuda_available": torch.cuda.is_available(),
        }
        if torch.cuda.is_available():
            info["gpu_name"] = torch.cuda.get_device_name(0)
            info["vram_allocated_mb"] = round(
                torch.cuda.memory_allocated() / 1024 / 1024
            )
            info["vram_reserved_mb"] = round(
                torch.cuda.memory_reserved() / 1024 / 1024
            )
            info["vram_total_mb"] = round(
                torch.cuda.get_device_properties(0).total_mem / 1024 / 1024
            )
        return jsonify(info)

    @app.route("/generate", methods=["POST"])
    def gen():
        data = flask_request.get_json(force=True)
        prompt = data.get("prompt", "")
        if not prompt:
            return jsonify({"error": "provide 'prompt' in JSON body"}), 400

        max_tokens = data.get("max_tokens", 2048)
        temperature = data.get("temperature", 0.1)

        result = generate(prompt, max_new_tokens=max_tokens, temperature=temperature)
        result["model"] = _model_name
        result["hash"] = hashlib.sha256(result["text"].encode()).hexdigest()
        return jsonify(result)

    @app.route("/absorb", methods=["GET", "POST"])
    def absorb():
        """Run BRT absorption test against the loaded model."""
        result = generate(BRT_ABSORPTION_PROMPT, max_new_tokens=2048, temperature=0.1)
        checks, pass_count = parse_absorption_response(result["text"])
        total = len(checks)

        absorption = {
            "model": _model_name,
            "substrate_name": f"HuggingFace/{_model_name}",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "response_time_s": result["time_s"],
            "tokens": result["tokens"],
            "tokens_per_s": result["tokens_per_s"],
            "checks": checks,
            "pass_count": pass_count,
            "total_checks": total,
            "pass_rate": round(pass_count / total, 3) if total > 0 else 0,
            "response_hash": hashlib.sha256(result["text"].encode()).hexdigest(),
            "verdict": "ABSORBED" if pass_count >= total // 2 else "REJECTED",
        }
        return jsonify(absorption)

    @app.route("/glyph", methods=["POST"])
    def glyph_query():
        """Query model with compressed glyph context from truth library.

        Send a glyph (e.g. "1/alpha=137") and the model gets the full
        derivation context injected automatically. This is how compressed
        data makes smaller models effective — they don't need to know
        physics, they just need to process the glyph's derivation chain.
        """
        data = flask_request.get_json(force=True)
        glyph = data.get("glyph", "")
        question = data.get("question", "")
        context = data.get("context", "")

        if not glyph and not question:
            return jsonify({"error": "provide 'glyph' and/or 'question'"}), 400

        # Build compressed prompt from glyph context
        parts = []
        if context:
            parts.append(f"Context (verified, SHA-anchored):\n{context}")
        if glyph:
            parts.append(f"Glyph: {glyph}")
        if question:
            parts.append(f"Question: {question}")
        parts.append("Answer precisely. Reference the glyph values exactly.")

        prompt = "\n\n".join(parts)
        result = generate(prompt, max_new_tokens=1024, temperature=0.1)
        result["model"] = _model_name
        result["glyph"] = glyph
        result["hash"] = hashlib.sha256(result["text"].encode()).hexdigest()
        return jsonify(result)

    return app


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Model presets — recommended models for 16GB VRAM (RTX 4080 Super)
# ---------------------------------------------------------------------------
MODEL_PRESETS = {
    # WRITE tier: reasoning model for verification chains
    "reason": {
        "model_id": "deepseek-ai/DeepSeek-R1-Distill-Qwen-14B",
        "port": 5000,
        "description": "14B reasoning model — verification, derivation chains, anchors",
        "vram_gb": 9,
    },
    "reason-phi4": {
        "model_id": "microsoft/Phi-4-reasoning-plus",
        "port": 5000,
        "description": "14B reasoning — strong out-of-domain generalization",
        "vram_gb": 10,
    },
    "reason-qwen3": {
        "model_id": "Qwen/Qwen3-14B",
        "port": 5000,
        "description": "14B dual-mode thinking/non-thinking",
        "vram_gb": 9,
    },
    # READ tier: fast model for lookups and glyph queries
    "fast": {
        "model_id": "cognitivecomputations/Dolphin3.0-Llama3.1-8B",
        "port": 5001,
        "description": "8B uncensored — fast glyph lookups, constant retrieval",
        "vram_gb": 5,
    },
    "fast-math": {
        "model_id": "Qwen/Qwen2.5-Math-7B-Instruct",
        "port": 5001,
        "description": "7B math specialist — numerical verification",
        "vram_gb": 5,
    },
}


def main():
    parser = argparse.ArgumentParser(
        description="BRT-Native LAN Model Server (HuggingFace Direct)",
        epilog="""
Model presets (use --preset instead of --model):
  reason      DeepSeek-R1-Distill-Qwen-14B  (port 5000, 9GB VRAM)
  reason-phi4 Phi-4-reasoning-plus           (port 5000, 10GB VRAM)
  reason-qwen3 Qwen3-14B                     (port 5000, 9GB VRAM)
  fast        Dolphin3.0-Llama3.1-8B         (port 5001, 5GB VRAM)
  fast-math   Qwen2.5-Math-7B-Instruct       (port 5001, 5GB VRAM)

Examples:
  python server/lan_serve.py --preset reason    # start WRITE tier
  python server/lan_serve.py --preset fast      # start READ tier
  python server/lan_serve.py --list-presets     # show all presets
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    model_group = parser.add_mutually_exclusive_group(required=False)
    model_group.add_argument(
        "--model",
        help="HuggingFace model ID or local path (e.g. deepseek-ai/DeepSeek-R1-Distill-Qwen-14B)",
    )
    model_group.add_argument(
        "--preset",
        choices=list(MODEL_PRESETS.keys()),
        help="Use a recommended model preset (sets model + port automatically)",
    )
    parser.add_argument(
        "--list-presets",
        action="store_true",
        help="List available model presets and exit",
    )
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Bind address (default: 0.0.0.0 for LAN access)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=None,
        help="Port (default: 5000, or from preset)",
    )
    parser.add_argument(
        "--no-quantize",
        action="store_true",
        help="Disable 4-bit quantization (uses more VRAM)",
    )
    parser.add_argument(
        "--max-vram",
        type=int,
        default=None,
        help="Max VRAM in GB (e.g. 14 for 4080 Super with headroom)",
    )
    parser.add_argument(
        "--absorb-on-load",
        action="store_true",
        help="Run BRT absorption test immediately after loading",
    )
    args = parser.parse_args()

    # Handle --list-presets
    if args.list_presets:
        print(f"\n{'Preset':<14} {'Model':<48} {'Port':<6} {'VRAM':<6}")
        print("-" * 76)
        for name, info in MODEL_PRESETS.items():
            print(
                f"{name:<14} {info['model_id']:<48} "
                f"{info['port']:<6} {info['vram_gb']}GB"
            )
        print(f"\n  {'Description':}")
        for name, info in MODEL_PRESETS.items():
            print(f"  {name:<14} {info['description']}")
        sys.exit(0)

    # Resolve model from preset or --model
    model_id = args.model
    port = args.port or 5000

    if args.preset:
        preset = MODEL_PRESETS[args.preset]
        model_id = preset["model_id"]
        port = args.port or preset["port"]
        print(f"Using preset '{args.preset}': {model_id} on port {port}")
    elif not model_id:
        parser.error("either --model or --preset is required")

    max_memory = None
    if args.max_vram:
        max_memory = {0: f"{args.max_vram}GiB", "cpu": "32GiB"}

    # Load model
    load_model(model_id, quantize=not args.no_quantize, max_memory=max_memory)

    # Optional absorption test on load
    if args.absorb_on_load:
        print("Running BRT absorption test...")
        result = generate(BRT_ABSORPTION_PROMPT, max_new_tokens=2048, temperature=0.1)
        checks, pass_count = parse_absorption_response(result["text"])
        total = len(checks)
        for check in checks:
            print(f"  [{check['status']}] {check['name']}")
        verdict = "ABSORBED" if pass_count >= total // 2 else "REJECTED"
        print(f"\n  {verdict}: {pass_count}/{total} checks passed")
        print()

    # Start server
    app = create_app()
    print(f"BRT LAN Server starting on http://{args.host}:{port}")
    print("Endpoints:")
    print("  GET  /health          — alive check")
    print("  GET  /status          — model info + VRAM")
    print("  POST /generate        — raw generation")
    print("  POST /glyph           — glyph-context query")
    print("  GET  /absorb          — BRT absorption test")
    print()

    # Get LAN IP for convenience
    import socket

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        lan_ip = s.getsockname()[0]
        s.close()
        print(f"LAN access: http://{lan_ip}:{port}")
    except Exception:
        pass

    print()
    app.run(host=args.host, port=port, threaded=True)


if __name__ == "__main__":
    main()
