#!/usr/bin/env python3
"""capture_env.py — full environment fingerprint for DGX Spark migration.

Captures the exact 4080 dev rig state needed to reproduce BI training on the
DGX Spark. Outputs JSON to public/results/env_capture_<host>_<utc>.json.

Sections captured:
  system    OS / kernel / glibc / arch
  cuda      driver / toolkit / GPU(s) / compute cap / cuDNN
  python    interpreter + system pip freeze + .venv pip freeze
  node      node + npm versions
  julia     julia version + Pkg.status
  apt       installer.sh DEPS package versions
  ai_training   torch full build manifest, transformers stack, related libs
  softmax_fingerprint   byte-exact outputs on canonical logit vectors
                        (the version-pin verifier — see THE_KERNEL_PROBLEM.md)
  models    each model in .models/ — config / tokenizer / weight inventory
  bi        bounded_softmax.py SHA, btorch state, BI script SHAs, git rev
  sl2cfoam  lib presence, fastwigxj table count
  anchor    optional verify_brt_2.1.py SHA capture

Usage:
  python scripts/capture_env.py
  python scripts/capture_env.py --sha            # also hash model weight files (slow)
  python scripts/capture_env.py --no-pip-freeze
  python scripts/capture_env.py --no-fingerprint
  python scripts/capture_env.py --anchor         # also run verify_brt_2.1
  python scripts/capture_env.py --out path/to/file.json
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import shutil
import socket
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

BRT_ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = BRT_ROOT / "public" / "results"


def run(cmd: list[str] | str, timeout: int = 30) -> str | None:
    """Run a shell command; return stripped stdout, or None on failure."""
    try:
        if isinstance(cmd, str):
            out = subprocess.check_output(
                cmd, shell=True, text=True,
                stderr=subprocess.DEVNULL, timeout=timeout,
            )
        else:
            out = subprocess.check_output(
                cmd, text=True, stderr=subprocess.DEVNULL, timeout=timeout,
            )
        return out.strip() or None
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired,
            FileNotFoundError, PermissionError):
        return None


def sha256_file(path: Path, chunk_size: int = 1 << 20) -> str | None:
    """Stream a file through sha256; return hex digest or None on error."""
    if not path.is_file():
        return None
    h = hashlib.sha256()
    try:
        with path.open("rb") as f:
            for blk in iter(lambda: f.read(chunk_size), b""):
                h.update(blk)
        return h.hexdigest()
    except OSError:
        return None


def file_lines(path: Path) -> int | None:
    if not path.is_file():
        return None
    try:
        with path.open("rb") as f:
            return sum(1 for _ in f)
    except OSError:
        return None


def git_rev(repo_path: Path) -> str | None:
    if not (repo_path / ".git").exists():
        return None
    return run(["git", "-C", str(repo_path), "rev-parse", "HEAD"])


def capture_system() -> dict:
    return {
        "hostname": socket.gethostname(),
        "os_pretty_name": run("lsb_release -d 2>/dev/null | cut -f2"),
        "os_id": run("lsb_release -is"),
        "os_release": run("lsb_release -rs"),
        "os_codename": run("lsb_release -cs"),
        "kernel": platform.release(),
        "arch": platform.machine(),
        "glibc": run("ldd --version 2>&1 | head -1"),
        "cpu_model": run("grep -m1 'model name' /proc/cpuinfo | cut -d: -f2- | xargs"),
        "cpu_count_logical": os.cpu_count(),
        "mem_total_kib": run("grep MemTotal /proc/meminfo | awk '{print $2}'"),
    }


def capture_cuda() -> dict:
    if not shutil.which("nvidia-smi"):
        return {"available": False, "note": "nvidia-smi not on PATH"}
    return {
        "available": True,
        "driver_version": run(
            "nvidia-smi --query-gpu=driver_version --format=csv,noheader | head -1"
        ),
        "gpus": run(
            "nvidia-smi --query-gpu=name,compute_cap,memory.total "
            "--format=csv,noheader"
        ),
        "nvcc_version": run("nvcc --version 2>/dev/null | grep release"),
        "cuda_runtime_libs": run(
            "ls /usr/local/cuda*/lib64/libcudart.so* 2>/dev/null"
        ),
        "cudnn_apt": run(
            "dpkg-query -W -f='${Package} ${Version}\\n' "
            "'libcudnn*' 'cudnn*' 2>/dev/null"
        ),
        "nccl_apt": run(
            "dpkg-query -W -f='${Package} ${Version}\\n' "
            "'libnccl*' 2>/dev/null"
        ),
        "fabricmanager_apt": run(
            "dpkg-query -W -f='${Package} ${Version}\\n' "
            "'nvidia-fabricmanager*' 2>/dev/null"
        ),
        "driver_apt": run(
            "dpkg-query -W -f='${Package} ${Version}\\n' "
            "'nvidia-driver-*' 'nvidia-utils-*' 2>/dev/null"
        ),
    }

def capture_python(include_pip_freeze: bool) -> dict:
    venv_python = BRT_ROOT / ".venv" / "bin" / "python"
    venv_pip = BRT_ROOT / ".venv" / "bin" / "pip"
    out = {
        "system_executable": sys.executable,
        "system_version": platform.python_version(),
        "system_implementation": platform.python_implementation(),
        "venv_path": str(BRT_ROOT / ".venv") if (BRT_ROOT / ".venv").exists() else None,
        "venv_python_version": run([str(venv_python), "--version"])
        if venv_python.exists() else None,
    }
    if include_pip_freeze:
        out["system_pip_freeze"] = run(
            [sys.executable, "-m", "pip", "freeze"], timeout=60
        )
        if venv_pip.exists():
            out["venv_pip_freeze"] = run(
                [str(venv_pip), "freeze"], timeout=60
            )
    return out


def capture_node() -> dict:
    if not shutil.which("node"):
        return {"available": False}
    return {
        "available": True,
        "node_version": run(["node", "--version"]),
        "npm_version": run(["npm", "--version"]),
        "node_path": shutil.which("node"),
    }


def capture_julia() -> dict:
    if not shutil.which("julia"):
        return {"available": False}
    return {
        "available": True,
        "version": run(["julia", "--version"]),
        "depot_path": run(["julia", "-e", "print(DEPOT_PATH[1])"]),
        "pkg_status": run(
            ["julia", "-e", "using Pkg; Pkg.status(io=stdout)"], timeout=60,
        ),
        "cuda_jl_functional": run(
            ["julia", "-e",
             "using CUDA; print(CUDA.functional())"], timeout=60,
        ),
    }


APT_GROUPS = {
    "build_chain": [
        "build-essential", "cmake", "ninja-build", "gfortran",
        "pkg-config", "m4", "lzip",
    ],
    "math_libs": [
        "libblas-dev", "liblapack-dev", "libopenblas-dev",
        "libgmp-dev", "libmpfr-dev", "libmpc-dev",
        "libomp-dev", "libgsl-dev", "libquadmath0",
    ],
    "dev_libs": [
        "libffi-dev", "libssl-dev", "zlib1g-dev",
        "libsqlite3-dev", "libreadline-dev",
    ],
    "vcs_net": ["git", "curl", "wget", "ca-certificates", "gnupg", "lsb-release"],
}


def capture_apt() -> dict:
    out = {}
    for group, pkgs in APT_GROUPS.items():
        out[group] = run(
            "dpkg-query -W -f='${Package} ${Version}\\n' "
            + " ".join(pkgs) + " 2>/dev/null"
        )
    return out

def _try_import_version(name: str) -> str | None:
    """Try importing a (possibly dotted) module, return its __version__."""
    try:
        import importlib
        mod = importlib.import_module(name)
        return getattr(mod, "__version__", None)
    except Exception:
        return None


AI_TRAINING_PACKAGES = [
    "transformers", "accelerate", "huggingface_hub", "tokenizers",
    "safetensors", "datasets", "peft", "bitsandbytes",
    "triton", "xformers", "flash_attn", "deepspeed",
    "sentencepiece", "google.protobuf",
    "numpy", "scipy", "jax", "jaxlib",
    "vllm", "llama_cpp",
]


def capture_ai_training() -> dict:
    """Deep introspection of the AI training stack — the pin layer."""
    out: dict = {}
    try:
        import torch
        torch_info = {
            "version": torch.__version__,
            "cuda_build_version": torch.version.cuda,
            "hip_build_version": getattr(torch.version, "hip", None),
            "git_version": getattr(torch.version, "git_version", None),
            "debug": getattr(torch.version, "debug", None),
            "cudnn_version": (
                torch.backends.cudnn.version()
                if torch.backends.cudnn.is_available() else None
            ),
            "cudnn_is_available": torch.backends.cudnn.is_available(),
            "cuda_is_available": torch.cuda.is_available(),
            "cuda_device_count": (
                torch.cuda.device_count() if torch.cuda.is_available() else 0
            ),
            "tf32_allowed_matmul": torch.backends.cuda.matmul.allow_tf32,
            "tf32_allowed_cudnn": torch.backends.cudnn.allow_tf32,
            "default_dtype": str(torch.get_default_dtype()),
            "build_config": torch.__config__.show(),
            "parallel_info": torch.__config__.parallel_info(),
        }
        if torch.cuda.is_available():
            devices = []
            for i in range(torch.cuda.device_count()):
                p = torch.cuda.get_device_properties(i)
                devices.append({
                    "index": i,
                    "name": p.name,
                    "compute_capability": f"{p.major}.{p.minor}",
                    "total_memory_bytes": p.total_memory,
                    "multi_processor_count": p.multi_processor_count,
                })
            torch_info["devices"] = devices
        out["torch"] = torch_info
    except ImportError:
        out["torch"] = {"installed": False}
    except Exception as e:
        out["torch"] = {"introspection_error": repr(e)}

    out["versions"] = {
        name: _try_import_version(name) for name in AI_TRAINING_PACKAGES
    }
    return out

CANONICAL_VECTORS: list[tuple[str, list[float]]] = [
    ("uniform_small", [1.0, 1.0, 1.0]),
    ("skewed_small", [1.0, 2.0, 0.5, 3.0]),
    ("large_skewed", [1.0, 50.0, 0.1, 100.0]),
    ("negative_only", [-5.0, -3.0, -1.0]),
    ("zero_vector", [0.0, 0.0, 0.0, 0.0]),
    ("underflow_case", [-1000.0, 1.0, 0.0, 0.0]),
    ("emergence_threshold", [1.0986122886681098, 0.0, 0.0]),
]

FINGERPRINT_TEMPS = [0.5, 1.0, 2.0]
FINGERPRINT_DTYPES = ["float32", "float64"]


def _bytes_hex(tensor) -> str:
    """Hex-encode the exact float bytes of a tensor."""
    arr = tensor.detach().to("cpu").contiguous().numpy()
    return arr.tobytes().hex()


def _summary(tensor) -> dict:
    arr = tensor.detach().to("cpu").contiguous().numpy()
    return {
        "max": float(arr.max()),
        "min": float(arr.min()),
        "sum": float(arr.sum()),
        "argmax": int(arr.argmax()),
    }


def capture_softmax_fingerprint() -> dict:
    """Byte-exact outputs of standard / bounded / hybrid softmax on canonical
    inputs — the version-pin verifier. Re-run on the DGX after migration; any
    byte-level drift means the patch behaviour shifted under PyTorch upgrade."""
    sys.path.insert(0, str(BRT_ROOT))
    try:
        import torch
        from bounded_softmax import BoundedSoftmax, HybridSoftmax
    except ImportError as e:
        return {"available": False, "import_error": repr(e)}

    bmax_func = None
    try:
        import btorch
        bmax_func = getattr(btorch, "bmax", None)
        if bmax_func is None:
            from btorch import functional as bf
            bmax_func = getattr(bf, "bmax", None)
    except ImportError:
        bmax_func = None

    results: dict = {"vectors": {}, "btorch_bmax_available": bmax_func is not None}
    for name, vec in CANONICAL_VECTORS:
        vec_block: dict = {"input": vec, "by_dtype": {}}
        for dtype_name in FINGERPRINT_DTYPES:
            dtype = getattr(torch, dtype_name)
            t = torch.tensor(vec, dtype=dtype)
            by_temp: dict = {}
            for T in FINGERPRINT_TEMPS:
                t_scaled = t / T
                std = torch.softmax(t_scaled, dim=-1)
                bnd_layer = BoundedSoftmax(temperature=T)
                bnd = bnd_layer(t)
                hyb_layer = HybridSoftmax(temperature=T, alpha=0.5)
                hyb = hyb_layer(t)
                entry = {
                    "standard_softmax": {
                        "bytes_hex": _bytes_hex(std),
                        "summary": _summary(std),
                    },
                    "bounded_softmax": {
                        "bytes_hex": _bytes_hex(bnd),
                        "summary": _summary(bnd),
                    },
                    "hybrid_softmax_alpha_0.5": {
                        "bytes_hex": _bytes_hex(hyb),
                        "summary": _summary(hyb),
                    },
                }
                if bmax_func is not None:
                    try:
                        bm = bmax_func(t_scaled, dim=-1)
                        entry["btorch_bmax"] = {
                            "bytes_hex": _bytes_hex(bm),
                            "summary": _summary(bm),
                        }
                    except Exception as e:
                        entry["btorch_bmax"] = {"error": repr(e)}
                by_temp[f"T={T}"] = entry
            vec_block["by_dtype"][dtype_name] = by_temp
        results["vectors"][name] = vec_block
    return results

MODELS_DIR = BRT_ROOT / ".models"
WEIGHT_FILE_GLOBS = ["*.safetensors", "*.bin", "*.pt", "*.pth", "*.gguf"]


def _read_json_safe(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None


def capture_models(hash_weights: bool) -> dict:
    if not MODELS_DIR.is_dir():
        return {"available": False, "models_dir": str(MODELS_DIR)}

    out: dict = {"available": True, "models_dir": str(MODELS_DIR), "models": []}
    for entry in sorted(MODELS_DIR.iterdir()):
        if not entry.is_dir():
            continue
        config = _read_json_safe(entry / "config.json")
        gen_config = _read_json_safe(entry / "generation_config.json")
        tokenizer_config = _read_json_safe(entry / "tokenizer_config.json")

        weight_files: list[dict] = []
        for pattern in WEIGHT_FILE_GLOBS:
            for f in sorted(entry.glob(pattern)):
                info = {
                    "name": f.name,
                    "size_bytes": f.stat().st_size,
                }
                if hash_weights:
                    info["sha256"] = sha256_file(f)
                weight_files.append(info)

        total_bytes = sum(f["size_bytes"] for f in weight_files)
        slim_config: dict | None = None
        if config:
            keep_keys = [
                "model_type", "architectures", "hidden_size", "num_hidden_layers",
                "num_attention_heads", "num_key_value_heads", "intermediate_size",
                "vocab_size", "max_position_embeddings", "rope_theta",
                "torch_dtype", "transformers_version",
            ]
            slim_config = {k: config.get(k) for k in keep_keys if k in config}

        out["models"].append({
            "name": entry.name,
            "path": str(entry),
            "config_summary": slim_config,
            "config_full_present": config is not None,
            "generation_config": gen_config,
            "tokenizer_class": (
                tokenizer_config.get("tokenizer_class")
                if tokenizer_config else None
            ),
            "weight_files": weight_files,
            "total_weight_bytes": total_bytes,
        })
    return out

def capture_bi() -> dict:
    bsm_path = BRT_ROOT / "bounded_softmax.py"
    btorch_dir = BRT_ROOT / "btorch"
    btorch_pkg = btorch_dir / "btorch"

    bsm_block = {
        "path": str(bsm_path),
        "sha256": sha256_file(bsm_path),
        "lines": file_lines(bsm_path),
        "git_last_commit": run([
            "git", "-C", str(BRT_ROOT), "log", "-1",
            "--format=%H %ai", "--", "bounded_softmax.py",
        ]),
    }

    btorch_block: dict = {"installed_locally": btorch_dir.is_dir()}
    if btorch_pkg.is_dir():
        btorch_block["package_files"] = {}
        for f in sorted(btorch_pkg.rglob("*.py")):
            rel = f.relative_to(btorch_pkg)
            btorch_block["package_files"][str(rel)] = {
                "sha256": sha256_file(f),
                "lines": file_lines(f),
            }
        version_file = btorch_pkg / "_version.py"
        if version_file.is_file():
            btorch_block["version_file_contents"] = version_file.read_text().strip()
        pyproject = btorch_dir / "pyproject.toml"
        if pyproject.is_file():
            btorch_block["pyproject_torch_pin"] = run(
                f"grep -E '^\\s*\"torch[<>=]' {pyproject} | head -3"
            )
    btorch_block["pip_show"] = run(
        [sys.executable, "-m", "pip", "show", "btorch"], timeout=10,
    )

    bi_scripts: dict = {}
    scripts_dir = BRT_ROOT / "scripts"
    if scripts_dir.is_dir():
        for f in sorted(scripts_dir.glob("bi_*.py")):
            bi_scripts[f.name] = sha256_file(f)
    bi_root_scripts: dict = {}
    for stem in ("gap188_bounded_softmax_orchestrator.py",
                 "gap222_universal_null_vertex.py",
                 "gap223_bounded_intelligence.py",
                 "gap225_godelian_observer_bound.py"):
        p = BRT_ROOT / stem
        if p.is_file():
            bi_root_scripts[stem] = sha256_file(p)

    return {
        "bounded_softmax": bsm_block,
        "btorch": btorch_block,
        "bi_helper_scripts": bi_scripts,
        "bi_gap_scripts": bi_root_scripts,
        "brt_repo_git_rev": git_rev(BRT_ROOT),
        "brt_repo_dirty": run(
            ["git", "-C", str(BRT_ROOT), "status", "--porcelain"], timeout=10,
        ),
    }


def capture_sl2cfoam() -> dict:
    home = Path(os.environ.get("HOME", str(Path.home())))
    root = home / "sl2cfoam-next"
    lib = root / "lib" / "libsl2cfoam.so"
    fastwig_dir = root / "ext" / "fastwigxj"
    out: dict = {
        "root": str(root),
        "root_present": root.is_dir(),
        "lib_present": lib.is_file(),
        "lib_size_bytes": lib.stat().st_size if lib.is_file() else None,
    }
    if fastwig_dir.is_dir():
        bins = list(fastwig_dir.glob("*.bin"))
        out["fastwigxj_table_count"] = len(bins)
        out["fastwigxj_total_bytes"] = sum(b.stat().st_size for b in bins)
    return out

def capture_anchor() -> dict:
    verify_script = BRT_ROOT / "solace-agent" / "reference" / "verify_brt_2.1.py"
    if not verify_script.is_file():
        return {"available": False, "expected_path": str(verify_script)}
    out_text = run([sys.executable, str(verify_script)], timeout=300)
    if out_text is None:
        return {"available": True, "ran": False}
    digest = hashlib.sha256(out_text.encode()).hexdigest()
    return {
        "available": True,
        "ran": True,
        "stdout_sha256": digest,
        "stdout_first_200_chars": out_text[:200],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--sha", action="store_true",
                        help="hash model weight files (slow on multi-GB models)")
    parser.add_argument("--no-pip-freeze", action="store_true",
                        help="skip pip freeze")
    parser.add_argument("--no-fingerprint", action="store_true",
                        help="skip softmax-behavior fingerprint")
    parser.add_argument("--anchor", action="store_true",
                        help="run verify_brt_2.1 and capture its stdout SHA")
    parser.add_argument("--out", type=str, default=None,
                        help="output JSON path (default: public/results/env_capture_<host>_<utc>.json)")
    args = parser.parse_args()

    print("[capture_env] gathering — this may take a minute...", file=sys.stderr)

    manifest: dict = {
        "captured_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "DGX Spark migration target — exact 4080 dev env",
        "schema_version": 1,
        "system": capture_system(),
        "cuda": capture_cuda(),
        "python": capture_python(include_pip_freeze=not args.no_pip_freeze),
        "node": capture_node(),
        "julia": capture_julia(),
        "apt": capture_apt(),
        "ai_training": capture_ai_training(),
        "softmax_fingerprint": (
            capture_softmax_fingerprint() if not args.no_fingerprint
            else {"skipped": True}
        ),
        "models": capture_models(hash_weights=args.sha),
        "bi": capture_bi(),
        "sl2cfoam": capture_sl2cfoam(),
        "anchor": capture_anchor() if args.anchor else {"skipped": True},
    }

    if args.out:
        out_path = Path(args.out)
    else:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        host = manifest["system"]["hostname"] or "unknown"
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out_path = RESULTS_DIR / f"env_capture_{host}_{ts}.json"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(manifest, indent=2, default=str))

    sysblk = manifest["system"]
    cudablk = manifest["cuda"]
    aiblk = manifest["ai_training"]
    torch_info = aiblk.get("torch") or {}
    print(
        f"[capture_env] OS:    {sysblk.get('os_pretty_name')} "
        f"({sysblk.get('arch')}, glibc {sysblk.get('glibc')})",
        file=sys.stderr,
    )
    print(
        f"[capture_env] CUDA:  driver={cudablk.get('driver_version')} "
        f"nvcc={cudablk.get('nvcc_version')}",
        file=sys.stderr,
    )
    print(
        f"[capture_env] torch: {torch_info.get('version')} "
        f"(built against CUDA {torch_info.get('cuda_build_version')}, "
        f"cuDNN {torch_info.get('cudnn_version')})",
        file=sys.stderr,
    )
    print(f"[capture_env] wrote {out_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())






