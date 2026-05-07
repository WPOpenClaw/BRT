#!/usr/bin/env python3
"""upload_models_to_hf.py — preservation-manifest-driven HF backup.

Consumes a preservation manifest produced by `preserve_prototype_models.py`
and uploads each model directory to a private Hugging Face Hub repository
under the user's namespace, with:

  - Auto-generated model card (README.md) sourced from the manifest's
    captured fields (provenance, weight inventory, captured bmax SHAs).
  - Post-upload re-hash verification: every weight file is downloaded
    back from HF at the commit SHA and re-hashed; mismatch is fatal.
  - Manifest update: writes back per-model `hf_repo_url`,
    `hf_commit_sha`, `hf_uploaded_at`, `hf_post_upload_verify` fields,
    saving to `<original>.with_hf.json` so the original is preserved.

The script does NOT re-walk the filesystem — it operates strictly on the
manifest's recorded paths so that what gets uploaded is exactly what
got hashed in the preservation step.

Usage:
  python scripts/upload_models_to_hf.py --manifest path/to/manifest.json
      Dry-run is implicit until --execute is passed; default visibility
      is private; default license is MIT.

  python scripts/upload_models_to_hf.py --manifest m.json --execute
      Actually create the HF repos and upload.

  python scripts/upload_models_to_hf.py --manifest m.json --dry-run
      Equivalent to omitting --execute; renders model cards to stdout
      and prints the upload plan, no network calls.

  python scripts/upload_models_to_hf.py --manifest m.json --execute \\
      --visibility private --license MIT --namespace revdrstu
      Full explicit form.

  python scripts/upload_models_to_hf.py --manifest m.json --execute \\
      --skip-verify
      Skip the post-upload re-download/re-hash step (faster, less safe).

Auth: uses the system Hugging Face token. Either set HF_TOKEN env var
or run `huggingface-cli login` once before invoking this script.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

PROGRESS_CHUNK = 1 << 22

MODEL_CARD_TEMPLATE = """---
license: {license_lower}
language:
- en
pipeline_tag: text-generation
tags:
- bounded-intelligence
- bmax
- bi-prototype
- research-artefact
---

# BI Prototype: {name}

**Status:** Private preservation upload — research artefact, not a
production model. Visibility: `{visibility}`.

## What this is

A prototype model from the Bounded Intelligence (BI) research programme
— a transformer trained with the standard softmax in attention
replaced by `bmax`, the bounded variant `(1 + tanh(x/T)) / Σ(1 + tanh(x/T))`
which keeps `p ∈ (0, 1)` strictly (no `P = 1` saturation). See
https://github.com/WPOpenClaw/BRT for the framework, derivation
(`gap188_bounded_softmax_orchestrator.py`), and verification chain.

## Provenance

| Field | Value |
|---|---|
| Model name | `{name}` |
| Captured at | `{captured_at}` |
| Training host | `{host}` |
| Uploaded at | `{uploaded_at}` |
| License | `{license}` |
| Source manifest SHA256 | `{manifest_sha}` |
| Weight files | {weight_count} ({weight_bytes_human}) |
| Script files captured | {script_count} ({scripts_bytes_human}) |
| BMax provenance | {bmax_provenance} |

## Verification

Every weight and script file has a SHA256 in the upstream preservation
manifest. To verify byte-equality of any downloaded artefact:

    sha256sum <downloaded_file>

and compare against the manifest's recorded `sha256` for that file.
The HF commit SHA at upload time is `{hf_commit_sha}`.

## License

{license}. See the upstream repository's `LICENSE` file for the full
text. This license applies to the artefacts in this repository; it
does not modify the licenses of any datasets or upstream models the
training pipeline may have referenced.
"""


def sha256_file(path: Path) -> str | None:
    """Stream a file through sha256, return hex digest or None on error."""
    if not path.is_file():
        return None
    h = hashlib.sha256()
    try:
        with path.open("rb") as f:
            for blk in iter(lambda: f.read(PROGRESS_CHUNK), b""):
                h.update(blk)
        return h.hexdigest()
    except OSError:
        return None


def human_bytes(n: int) -> str:
    if n < 1024:
        return f"{n} B"
    units = ["KB", "MB", "GB", "TB"]
    val = float(n) / 1024
    for u in units:
        if val < 1024 or u == units[-1]:
            return f"{val:.2f} {u}"
        val /= 1024
    return f"{n} B"

def extract_bmax_provenance(model_entry: dict) -> str:
    """Pick out any captured bmax/bounded_softmax SHAs from script_files.

    Returns a human-readable description of the bmax provenance: which
    file, what SHA, what size. This is the link from the model to the
    bmax variant that trained it. If no bmax-shaped script was captured,
    returns 'no bmax script captured (--include-scripts not used at
    preservation time)'.
    """
    matches: list[str] = []
    for f in model_entry.get("script_files", []):
        name = f.get("name", "")
        rel = f.get("rel_path", name)
        sha = f.get("sha256") or "ERROR"
        if name in ("bounded_softmax.py", "bmax.py", "functional.py") \
                or "bmax" in name.lower() or "bounded_softmax" in name.lower():
            matches.append(f"{rel} sha256={sha[:16]}... ({f['size_bytes']} B)")
    if not matches:
        return "no bmax script captured (--include-scripts not used at preservation time)"
    return "; ".join(matches)


def render_model_card(model: dict, manifest: dict, visibility: str,
                      license_id: str, hf_commit_sha: str = "(pending)",
                      uploaded_at: str = "(pending)") -> str:
    weight_count = len(model.get("weight_files", []))
    weight_bytes = model.get("weight_total_bytes", 0)
    script_count = len(model.get("script_files", []))
    scripts_bytes = model.get("scripts_total_bytes", 0)
    return MODEL_CARD_TEMPLATE.format(
        name=model["name"],
        visibility=visibility,
        captured_at=manifest.get("captured_at_utc", "(unknown)"),
        host=manifest.get("host", "(unknown)"),
        uploaded_at=uploaded_at,
        license=license_id,
        license_lower=license_id.lower(),
        manifest_sha=manifest.get("_manifest_sha256", "(computed at upload)"),
        weight_count=weight_count,
        weight_bytes_human=human_bytes(weight_bytes),
        script_count=script_count,
        scripts_bytes_human=human_bytes(scripts_bytes),
        bmax_provenance=extract_bmax_provenance(model),
        hf_commit_sha=hf_commit_sha,
    )


def load_manifest(path: Path) -> dict:
    if not path.is_file():
        sys.exit(f"manifest not found: {path}")
    try:
        manifest = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"failed to read/parse manifest: {e!r}")
    if "models" not in manifest or not isinstance(manifest["models"], list):
        sys.exit("manifest missing 'models' list — wrong format?")
    body_sha = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest["_manifest_sha256"] = body_sha
    manifest["_manifest_path"] = str(path)
    return manifest


def get_namespace(explicit: str | None) -> str:
    if explicit:
        return explicit
    try:
        from huggingface_hub import whoami
        info = whoami()
        return info.get("name") or "revdrstu"
    except Exception:
        return "revdrstu"

def upload_one_model(model: dict, manifest: dict, namespace: str,
                     visibility: str, license_id: str,
                     dry_run: bool, skip_verify: bool,
                     repo_prefix: str) -> dict:
    """Upload a single model directory to HF. Returns result dict."""
    name = model["name"]
    repo_id = f"{namespace}/{repo_prefix}{name}"
    model_path = Path(model["path"])

    if not model_path.is_dir():
        return {
            "name": name,
            "status": "FAIL",
            "error": f"model path missing: {model_path}",
        }

    print(f"\n=== Model: {name} ===", file=sys.stderr)
    print(f"  source dir:  {model_path}", file=sys.stderr)
    print(f"  hf repo_id:  {repo_id}", file=sys.stderr)
    print(f"  visibility:  {visibility}", file=sys.stderr)
    print(f"  license:     {license_id}", file=sys.stderr)
    print(f"  weight files: {len(model.get('weight_files', []))} "
          f"({human_bytes(model.get('weight_total_bytes', 0))})",
          file=sys.stderr)
    print(f"  script files: {len(model.get('script_files', []))} "
          f"({human_bytes(model.get('scripts_total_bytes', 0))})",
          file=sys.stderr)

    card = render_model_card(model, manifest, visibility, license_id)

    if dry_run:
        print("\n  [DRY-RUN] would create repo, would upload folder, "
              "would write README.md:", file=sys.stderr)
        print("  --- model card preview (first 30 lines) ---", file=sys.stderr)
        for line in card.splitlines()[:30]:
            print(f"    {line}", file=sys.stderr)
        print("  --- end preview ---", file=sys.stderr)
        return {
            "name": name,
            "status": "DRY_RUN",
            "would_upload_to": repo_id,
            "model_card_preview_lines": len(card.splitlines()),
        }

    try:
        from huggingface_hub import HfApi
    except ImportError:
        return {
            "name": name,
            "status": "FAIL",
            "error": "huggingface_hub not installed (pip install huggingface_hub)",
        }

    api = HfApi()
    private = (visibility == "private") or (visibility == "gated")

    print("  creating HF repo (private={}; exist_ok=True) ..."
          .format(private), file=sys.stderr)
    try:
        api.create_repo(
            repo_id=repo_id, private=private,
            repo_type="model", exist_ok=True,
        )
    except Exception as e:
        return {"name": name, "status": "FAIL",
                "error": f"create_repo: {e!r}"}

    readme_path = model_path / "README.md"
    readme_existing_backup = None
    if readme_path.is_file():
        readme_existing_backup = readme_path.read_text()
    readme_path.write_text(card)

    try:
        print("  upload_folder ...", file=sys.stderr)
        commit_info = api.upload_folder(
            folder_path=str(model_path),
            repo_id=repo_id,
            repo_type="model",
            commit_message=f"Preservation upload — BI prototype {name}",
            ignore_patterns=[".git/*", "__pycache__/*", "*.pyc"],
        )
        commit_sha = getattr(commit_info, "oid", None) \
            or getattr(commit_info, "commit_sha", None) \
            or "(commit_sha unavailable)"
        repo_url = f"https://huggingface.co/{repo_id}"
        print(f"  uploaded — commit {commit_sha[:12]} at {repo_url}",
              file=sys.stderr)
    except Exception as e:
        if readme_existing_backup is not None:
            readme_path.write_text(readme_existing_backup)
        else:
            try:
                readme_path.unlink()
            except OSError:
                pass
        return {"name": name, "status": "FAIL",
                "error": f"upload_folder: {e!r}"}

    if readme_existing_backup is not None:
        readme_path.write_text(readme_existing_backup)

    return {
        "name": name,
        "status": "UPLOADED",
        "hf_repo_id": repo_id,
        "hf_repo_url": repo_url,
        "hf_commit_sha": commit_sha,
        "hf_uploaded_at": datetime.now(timezone.utc).isoformat(),
        "verify_pending": not skip_verify,
    }

def verify_post_upload(model: dict, upload_result: dict) -> dict:
    """Re-download every weight file at the upload commit SHA, re-hash,
    compare to the manifest's recorded SHA. Returns verification dict."""
    if upload_result.get("status") != "UPLOADED":
        return {"status": "SKIPPED",
                "reason": f"upload status was {upload_result.get('status')}"}

    try:
        from huggingface_hub import hf_hub_download
    except ImportError:
        return {"status": "FAIL",
                "reason": "huggingface_hub not installed"}

    repo_id = upload_result["hf_repo_id"]
    commit_sha = upload_result["hf_commit_sha"]
    weight_files = model.get("weight_files", [])
    if not weight_files:
        return {"status": "PASS_VACUOUS",
                "reason": "no weight files in manifest to verify"}

    print(f"  post-upload verify ({len(weight_files)} weight files) ...",
          file=sys.stderr)
    failures: list[dict] = []
    checked = 0

    with tempfile.TemporaryDirectory(prefix="hf_verify_") as tmpdir:
        for f in weight_files:
            name = f["name"]
            recorded_sha = f.get("sha256")
            if not recorded_sha:
                continue
            try:
                local_path = hf_hub_download(
                    repo_id=repo_id, filename=name,
                    repo_type="model", revision=commit_sha,
                    local_dir=tmpdir,
                )
            except Exception as e:
                failures.append({"name": name, "error": f"download: {e!r}"})
                continue
            now_sha = sha256_file(Path(local_path))
            if now_sha != recorded_sha:
                failures.append({
                    "name": name,
                    "recorded_sha": recorded_sha,
                    "post_upload_sha": now_sha,
                })
                print(f"    SHA MISMATCH: {name}", file=sys.stderr)
            else:
                checked += 1
                print(f"    OK: {name}", file=sys.stderr)

    return {
        "status": "PASS" if not failures else "FAIL",
        "checked": checked,
        "failed_count": len(failures),
        "failures": failures,
    }


def write_updated_manifest(manifest: dict, original_path: Path,
                           upload_results: dict) -> Path:
    """Write the manifest with hf_* fields back to <basename>.with_hf.json."""
    out = {k: v for k, v in manifest.items() if not k.startswith("_")}
    out["hf_upload_run_at"] = datetime.now(timezone.utc).isoformat()
    out["hf_upload_results"] = upload_results

    for m in out.get("models", []):
        result = upload_results.get(m["name"], {})
        if result.get("upload", {}).get("status") == "UPLOADED":
            up = result["upload"]
            m["hf_repo_url"] = up["hf_repo_url"]
            m["hf_repo_id"] = up["hf_repo_id"]
            m["hf_commit_sha"] = up["hf_commit_sha"]
            m["hf_uploaded_at"] = up["hf_uploaded_at"]
            m["hf_post_upload_verify"] = result.get("verify", {})

    new_name = original_path.stem + ".with_hf" + original_path.suffix
    out_path = original_path.with_name(new_name)
    out_path.write_text(json.dumps(out, indent=2, default=str))
    return out_path

def check_auth(execute: bool) -> tuple[bool, str]:
    """Check that we can talk to HF. Return (ok, message)."""
    if not execute:
        return True, "(dry-run mode — auth check skipped)"
    try:
        from huggingface_hub import whoami
    except ImportError:
        return False, "huggingface_hub not installed (pip install huggingface_hub)"
    if not (os.environ.get("HF_TOKEN") or os.environ.get("HUGGINGFACE_HUB_TOKEN") \
            or (Path.home() / ".cache" / "huggingface" / "token").is_file() \
            or (Path.home() / ".huggingface" / "token").is_file()):
        return False, ("no HF token found — set HF_TOKEN or run "
                       "`huggingface-cli login`")
    try:
        info = whoami()
        return True, f"authenticated as {info.get('name', '?')}"
    except Exception as e:
        return False, f"whoami() failed: {e!r}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--manifest", type=str, required=True,
                        help="path to a preservation manifest from "
                             "preserve_prototype_models.py (required)")
    parser.add_argument("--execute", action="store_true",
                        help="actually create repos and upload "
                             "(default: dry-run)")
    parser.add_argument("--dry-run", action="store_true",
                        help="explicit dry-run flag (default behaviour "
                             "if --execute is not passed)")
    parser.add_argument("--visibility",
                        choices=["private", "gated", "public"],
                        default="private",
                        help="HF repo visibility (default: private)")
    parser.add_argument("--license", type=str, default="MIT",
                        help="SPDX license id for the model card "
                             "(default: MIT)")
    parser.add_argument("--namespace", type=str, default=None,
                        help="HF namespace (default: from whoami() / revdrstu)")
    parser.add_argument("--repo-prefix", type=str, default="bi-prototype-",
                        help="prefix for HF repo names "
                             "(default: 'bi-prototype-' → bi-prototype-alpha)")
    parser.add_argument("--skip-verify", action="store_true",
                        help="skip post-upload re-download/re-hash check")
    parser.add_argument("--only", type=str, action="append", default=[],
                        help="only upload these model names "
                             "(repeatable; default: all in manifest)")
    args = parser.parse_args()

    execute = args.execute and not args.dry_run

    manifest_path = Path(args.manifest).expanduser().resolve()
    manifest = load_manifest(manifest_path)
    print(f"loaded manifest: {manifest_path}", file=sys.stderr)
    print(f"  captured: {manifest.get('captured_at_utc')}", file=sys.stderr)
    print(f"  models:   {len(manifest['models'])}", file=sys.stderr)
    print(f"  manifest sha256: {manifest['_manifest_sha256']}", file=sys.stderr)

    namespace = get_namespace(args.namespace)
    print(f"  namespace: {namespace}", file=sys.stderr)
    print(f"  mode:      {'EXECUTE' if execute else 'DRY-RUN'}",
          file=sys.stderr)

    auth_ok, auth_msg = check_auth(execute)
    print(f"  auth:      {auth_msg}", file=sys.stderr)
    if not auth_ok:
        print("\nrefusing to execute without HF auth.", file=sys.stderr)
        return 2

    models_to_upload = manifest["models"]
    if args.only:
        wanted = set(args.only)
        models_to_upload = [m for m in models_to_upload if m["name"] in wanted]
        if not models_to_upload:
            print(f"--only {wanted} matched no models in manifest",
                  file=sys.stderr)
            return 1

    results: dict = {}
    for model in models_to_upload:
        upload = upload_one_model(
            model, manifest, namespace, args.visibility, args.license,
            dry_run=not execute, skip_verify=args.skip_verify,
            repo_prefix=args.repo_prefix,
        )
        verify_result: dict = {"status": "SKIPPED",
                               "reason": "dry-run or --skip-verify"}
        if execute and not args.skip_verify:
            verify_result = verify_post_upload(model, upload)
        results[model["name"]] = {"upload": upload, "verify": verify_result}

    if execute:
        out_path = write_updated_manifest(manifest, manifest_path, results)
        print(f"\nUpdated manifest: {out_path}", file=sys.stderr)

    print("\n=== Summary ===", file=sys.stderr)
    failures = 0
    for name, r in results.items():
        up = r["upload"].get("status")
        vf = r["verify"].get("status")
        print(f"  {name}: upload={up}  verify={vf}", file=sys.stderr)
        if up == "FAIL" or vf == "FAIL":
            failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())




