#!/usr/bin/env python3
"""preserve_prototype_models.py — irreplaceable-artefact preservation manifest.

Walks one or more directories on the 4080 (or any host) hashing every model-
weight file + tokenizer/config artefact, and writes a tamper-detect manifest.
Used to lock the SHA256 of the 5-6 BI prototype models that exist nowhere
else, before any update / network access / Claude-touched activity on the
host risks them.

Default behaviour: auto-detect candidate directories under $HOME/BRT/ that
contain weight files, prompt the user to select which to scan, write a JSON
manifest + a human-readable plain-text register to public/results/.

Usage:
  python scripts/preserve_prototype_models.py
      Interactive — auto-detect candidates, prompt, scan selected.

  python scripts/preserve_prototype_models.py --path /a /b /c
      Scan exactly these paths, no prompt.

  python scripts/preserve_prototype_models.py --auto
      Auto-detect + scan everything found, no prompt.

  python scripts/preserve_prototype_models.py --verify path/to/manifest.json
      Re-scan paths from a previous manifest, diff against it,
      flag any size/SHA divergence.

  python scripts/preserve_prototype_models.py --root /mnt/ssd_backup/BRT
      Use a non-default search root (e.g. mounted SSD backup).

  python scripts/preserve_prototype_models.py --out /custom/manifest.json
      Custom output path.

  python scripts/preserve_prototype_models.py --path /a /b --include-scripts
      Also walk sibling script-clone directories (scripts/ training_scripts/
      code/ src/ training/) and SHA every .py / .sh / .json / .yaml / .toml /
      .md / .txt file alongside the weights. Each prototype model from
      Charlie onward has its own cloned training-script tree because of an
      earlier overwrite incident — locking the scripts alongside the
      weights records the bmax-version provenance for each model.

  python scripts/preserve_prototype_models.py --scripts-pattern scripts code
      Override the script-dir auto-detect names (default:
      "scripts training_scripts code src training").
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

BRT_ROOT_DEFAULT = Path(os.environ.get("HOME", str(Path.home()))) / "BRT"
RESULTS_DIR_REL = Path("public") / "results"

WEIGHT_PATTERNS = [
    "*.safetensors", "*.bin", "*.pt", "*.pth",
    "*.gguf", "*.ggml", "*.ckpt",
    "*.npz", "*.npy",
    "*.onnx",
    "*.h5", "*.hdf5",
    "*.msgpack",
    "*.pkl",
]

CONFIG_PATTERNS = [
    "config.json", "generation_config.json",
    "tokenizer.json", "tokenizer_config.json",
    "special_tokens_map.json", "added_tokens.json",
    "vocab.json", "vocab.txt", "merges.txt",
    "preprocessor_config.json", "processor_config.json",
    "training_args.bin",
    "*.model",
]

SCRIPT_PATTERNS = [
    "*.py", "*.sh", "*.json", "*.yaml", "*.yml",
    "*.toml", "*.md", "*.txt", "*.cfg", "*.ini",
]

SCRIPT_DIR_NAMES_DEFAULT = [
    "scripts", "training_scripts", "code", "src", "training",
]

SCRIPT_SKIP_DIR_NAMES = {
    "__pycache__", ".git", ".venv", "node_modules",
    ".cache", ".mypy_cache", ".pytest_cache", ".ruff_cache",
}

WEIGHT_DEPTH_LIMIT = 6
SCRIPT_DEPTH_LIMIT = 8
PROGRESS_CHUNK = 1 << 22


def sha256_file(path: Path, progress_label: str | None = None) -> str | None:
    """Stream a file through sha256, with optional progress on stderr."""
    if not path.is_file():
        return None
    h = hashlib.sha256()
    size = path.stat().st_size
    seen = 0
    last_pct = -1
    try:
        with path.open("rb") as f:
            while True:
                blk = f.read(PROGRESS_CHUNK)
                if not blk:
                    break
                h.update(blk)
                seen += len(blk)
                if progress_label and size > 0:
                    pct = int(100 * seen / size)
                    if pct != last_pct and pct % 10 == 0:
                        print(
                            f"    {progress_label}  {pct:3d}%  "
                            f"({seen / 1e9:.2f} / {size / 1e9:.2f} GB)",
                            file=sys.stderr, flush=True,
                        )
                        last_pct = pct
        return h.hexdigest()
    except OSError as e:
        print(f"    error hashing {path}: {e}", file=sys.stderr)
        return None


def matches_any(name: str, patterns: list[str]) -> bool:
    from fnmatch import fnmatch
    return any(fnmatch(name, p) for p in patterns)


def dir_has_weights(d: Path) -> bool:
    """True if directory directly contains a weight-pattern file."""
    try:
        for entry in d.iterdir():
            if entry.is_file() and matches_any(entry.name, WEIGHT_PATTERNS):
                return True
    except (OSError, PermissionError):
        return False
    return False


def find_candidate_dirs(root: Path, max_depth: int = WEIGHT_DEPTH_LIMIT) -> list[Path]:
    """Walk root, return sorted dirs containing at least one weight file."""
    found: list[Path] = []
    if not root.is_dir():
        return found
    skip_names = {".git", ".venv", "node_modules", ".cache", "__pycache__"}

    def walk(d: Path, depth: int) -> None:
        if depth > max_depth:
            return
        try:
            entries = list(d.iterdir())
        except (OSError, PermissionError):
            return
        if dir_has_weights(d):
            found.append(d)
        for entry in entries:
            if entry.is_dir() and entry.name not in skip_names \
                    and not entry.is_symlink():
                walk(entry, depth + 1)

    walk(root, 0)
    return sorted(set(found))

def summarise_candidate(d: Path) -> dict:
    """Quick non-hashing summary of a candidate dir."""
    weight_files: list[Path] = []
    config_files: list[Path] = []
    try:
        for entry in d.iterdir():
            if entry.is_file():
                if matches_any(entry.name, WEIGHT_PATTERNS):
                    weight_files.append(entry)
                elif matches_any(entry.name, CONFIG_PATTERNS):
                    config_files.append(entry)
    except (OSError, PermissionError):
        pass
    total = sum(f.stat().st_size for f in weight_files if f.is_file())
    return {
        "path": d,
        "weight_count": len(weight_files),
        "config_count": len(config_files),
        "total_weight_bytes": total,
    }


def prompt_user_select(candidates: list[dict]) -> list[Path]:
    """Show candidates, return user-selected list of dirs to scan."""
    if not candidates:
        print("No candidate directories with weight files found.", file=sys.stderr)
        print("Enter custom paths separated by space (or empty to abort):",
              file=sys.stderr)
        line = input("> ").strip()
        if not line:
            return []
        return [Path(p).expanduser().resolve() for p in line.split()]

    print()
    print("Candidate directories (with weight files):")
    for i, c in enumerate(candidates, 1):
        gb = c["total_weight_bytes"] / 1e9
        print(f"  [{i}] {c['path']}")
        print(f"        {c['weight_count']} weight files, "
              f"{c['config_count']} config files, {gb:.2f} GB")
    print()
    print("Select which to scan:")
    print("  - numbers separated by comma (e.g. '1,3,4')")
    print("  - 'all' to scan all candidates")
    print("  - 'more' to add a custom path then re-prompt")
    print("  - empty to abort")

    while True:
        line = input("> ").strip().lower()
        if not line:
            return []
        if line == "all":
            return [c["path"] for c in candidates]
        if line == "more":
            extra = input("    add path: ").strip()
            if extra:
                p = Path(extra).expanduser().resolve()
                if dir_has_weights(p):
                    candidates.append(summarise_candidate(p))
                else:
                    print(f"    {p} contains no weight files, skipping.",
                          file=sys.stderr)
            return prompt_user_select(candidates)
        try:
            picks = [int(x.strip()) for x in line.split(",") if x.strip()]
            chosen = [
                candidates[i - 1]["path"] for i in picks
                if 1 <= i <= len(candidates)
            ]
            if chosen:
                return chosen
        except ValueError:
            pass
        print("    invalid input, try again.", file=sys.stderr)

def file_record(path: Path, hash_it: bool, label: str | None = None) -> dict:
    st = path.stat()
    rec = {
        "name": path.name,
        "abs_path": str(path),
        "size_bytes": st.st_size,
        "mtime_iso": datetime.fromtimestamp(
            st.st_mtime, timezone.utc
        ).isoformat(),
    }
    if hash_it:
        rec["sha256"] = sha256_file(path, progress_label=label)
    return rec


def find_script_dirs(model_path: Path,
                     dir_names: list[str]) -> list[Path]:
    """Locate script-clone directories associated with a model.

    Search order (each found dir included once):
      1. <model_path>/<dir_name> for each name in dir_names
      2. <model_path>/../<dir_name> (sibling of the model dir)

    Returns an empty list if no matches; never raises on permission errors.
    """
    found: list[Path] = []
    seen: set[Path] = set()
    parent = model_path.parent if model_path.parent != model_path else None

    for name in dir_names:
        for base in (model_path, parent):
            if base is None:
                continue
            cand = base / name
            try:
                if cand.is_dir() and cand.resolve() not in seen:
                    seen.add(cand.resolve())
                    found.append(cand)
            except (OSError, PermissionError):
                continue
    return found


def walk_script_files(script_dir: Path,
                      max_depth: int = SCRIPT_DEPTH_LIMIT) -> list[Path]:
    """Recursively collect script-pattern files from a directory."""
    out: list[Path] = []

    def walk(d: Path, depth: int) -> None:
        if depth > max_depth:
            return
        try:
            entries = list(d.iterdir())
        except (OSError, PermissionError):
            return
        for entry in entries:
            if entry.is_symlink():
                continue
            if entry.is_dir():
                if entry.name in SCRIPT_SKIP_DIR_NAMES:
                    continue
                walk(entry, depth + 1)
            elif entry.is_file() and matches_any(entry.name, SCRIPT_PATTERNS):
                out.append(entry)

    walk(script_dir, 0)
    return sorted(out)


def scan_path(path: Path, model_name: str | None = None,
              include_scripts: bool = False,
              script_dir_names: list[str] | None = None) -> dict:
    """Hash all weight + config (+ optional script-clone) files in a dir."""
    if not path.is_dir():
        return {
            "name": model_name or path.name,
            "path": str(path),
            "error": "not a directory",
        }
    name = model_name or path.name

    weight_files: list[Path] = []
    config_files: list[Path] = []
    try:
        for entry in path.iterdir():
            if not entry.is_file():
                continue
            if matches_any(entry.name, WEIGHT_PATTERNS):
                weight_files.append(entry)
            elif matches_any(entry.name, CONFIG_PATTERNS):
                config_files.append(entry)
    except (OSError, PermissionError) as e:
        return {"name": name, "path": str(path), "error": repr(e)}

    weight_files.sort()
    config_files.sort()

    weights_out: list[dict] = []
    total = sum(f.stat().st_size for f in weight_files)
    print(f"  scanning {name}: {len(weight_files)} weight files, "
          f"{len(config_files)} configs, {total / 1e9:.2f} GB",
          file=sys.stderr)
    for i, f in enumerate(weight_files, 1):
        label = f"[{i}/{len(weight_files)}] {f.name}"
        weights_out.append(file_record(f, hash_it=True, label=label))

    configs_out = [file_record(f, hash_it=True) for f in config_files]

    entry: dict = {
        "name": name,
        "path": str(path),
        "weight_files": weights_out,
        "config_files": configs_out,
        "weight_total_bytes": sum(r["size_bytes"] for r in weights_out),
        "weight_total_sha256": hashlib.sha256(
            "".join(r.get("sha256") or "" for r in weights_out).encode()
        ).hexdigest(),
    }

    if include_scripts:
        names = script_dir_names or SCRIPT_DIR_NAMES_DEFAULT
        script_dirs = find_script_dirs(path, names)
        scripts_out: list[dict] = []
        scripts_dirs_recorded: list[str] = []
        for sd in script_dirs:
            scripts_dirs_recorded.append(str(sd))
            files = walk_script_files(sd)
            print(f"  scanning {name} scripts: {len(files)} files in {sd}",
                  file=sys.stderr)
            for f in files:
                rec = file_record(f, hash_it=True)
                rec["script_dir"] = str(sd)
                rec["rel_path"] = str(f.relative_to(sd))
                scripts_out.append(rec)
        entry["script_dirs"] = scripts_dirs_recorded
        entry["script_files"] = scripts_out
        entry["scripts_total_bytes"] = sum(
            r["size_bytes"] for r in scripts_out
        )
        entry["scripts_total_sha256"] = hashlib.sha256(
            "".join(r.get("sha256") or "" for r in scripts_out).encode()
        ).hexdigest()

    return entry


def build_manifest(scanned: list[dict], scanned_paths: list[Path],
                   notes: str | None,
                   include_scripts: bool = False) -> dict:
    totals: dict = {
        "model_count": len(scanned),
        "weight_file_count": sum(
            len(m.get("weight_files", [])) for m in scanned
        ),
        "weight_bytes": sum(
            m.get("weight_total_bytes", 0) for m in scanned
        ),
    }
    if include_scripts:
        totals["script_file_count"] = sum(
            len(m.get("script_files", [])) for m in scanned
        )
        totals["scripts_bytes"] = sum(
            m.get("scripts_total_bytes", 0) for m in scanned
        )
    return {
        "captured_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "BI prototype models — irreplaceable, do not delete",
        "schema_version": 2 if include_scripts else 1,
        "scripts_captured": include_scripts,
        "host": os.uname().nodename,
        "scanned_paths": [str(p) for p in scanned_paths],
        "models": scanned,
        "totals": totals,
        "notes": notes,
    }

def write_manifest(manifest: dict, out_path: Path) -> dict:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps(manifest, indent=2, default=str)
    out_path.write_text(body)

    manifest_sha = hashlib.sha256(body.encode()).hexdigest()
    register_path = out_path.with_suffix(".register.txt")
    lines = [
        "BI PROTOTYPE MODELS — TAMPER-DETECT REGISTER",
        "=" * 60,
        f"manifest:        {out_path}",
        f"manifest_sha256: {manifest_sha}",
        f"captured_at_utc: {manifest['captured_at_utc']}",
        f"host:            {manifest['host']}",
        f"models:          {manifest['totals']['model_count']}",
        f"weight files:    {manifest['totals']['weight_file_count']}",
        f"total bytes:     {manifest['totals']['weight_bytes']:,}",
        "",
        "Files (path  size  sha256):",
    ]
    if manifest.get("scripts_captured"):
        lines.append(
            f"script files:    {manifest['totals'].get('script_file_count', 0)}"
        )
        lines.append(
            f"scripts bytes:   {manifest['totals'].get('scripts_bytes', 0):,}"
        )
    lines.extend(["", "Files (size  sha256  name [/ rel_path inside script_dir]):"])
    for m in manifest["models"]:
        lines.append(f"\n  [{m['name']}]  {m['path']}")
        for f in m.get("weight_files", []):
            sha = f.get("sha256") or "ERROR"
            lines.append(
                f"    {f['size_bytes']:>14,}  {sha}  {f['name']}"
            )
        for f in m.get("config_files", []):
            sha = f.get("sha256") or "ERROR"
            lines.append(
                f"    {f['size_bytes']:>14,}  {sha}  {f['name']}"
            )
        if m.get("script_files"):
            for sd in m.get("script_dirs", []):
                lines.append(f"    -- scripts dir: {sd}")
            for f in m["script_files"]:
                sha = f.get("sha256") or "ERROR"
                rel = f.get("rel_path", f["name"])
                lines.append(
                    f"    {f['size_bytes']:>14,}  {sha}  {rel}"
                )
    register_path.write_text("\n".join(lines) + "\n")

    return {
        "manifest_path": out_path,
        "register_path": register_path,
        "manifest_sha256": manifest_sha,
    }


def verify_against(manifest_path: Path) -> int:
    """Re-scan paths from a manifest, diff against recorded SHAs."""
    if not manifest_path.is_file():
        print(f"manifest not found: {manifest_path}", file=sys.stderr)
        return 2
    old = json.loads(manifest_path.read_text())

    print(f"verifying against {manifest_path}", file=sys.stderr)
    print(f"  captured: {old.get('captured_at_utc')}", file=sys.stderr)
    print(f"  models:   {old['totals']['model_count']}", file=sys.stderr)
    print()

    drift = 0
    for m in old.get("models", []):
        path = Path(m["path"])
        if not path.is_dir():
            print(f"  MISSING DIR: {path}", file=sys.stderr)
            drift += 1
            continue
        existing = {f["name"]: f for f in m.get("weight_files", [])}
        existing.update({f["name"]: f for f in m.get("config_files", [])})
        for name, rec in existing.items():
            f = path / name
            if not f.is_file():
                print(f"  MISSING FILE: {f}", file=sys.stderr)
                drift += 1
                continue
            now_size = f.stat().st_size
            if now_size != rec["size_bytes"]:
                print(
                    f"  SIZE DRIFT: {f}  was {rec['size_bytes']} "
                    f"now {now_size}", file=sys.stderr,
                )
                drift += 1
                continue
            if rec.get("sha256"):
                now_sha = sha256_file(f)
                if now_sha != rec["sha256"]:
                    print(
                        f"  SHA DRIFT: {f}  was {rec['sha256']} "
                        f"now {now_sha}", file=sys.stderr,
                    )
                    drift += 1
                    continue
            print(f"  OK  {f}", file=sys.stderr)

        for rec in m.get("script_files", []):
            f = Path(rec.get("abs_path") or "")
            if not f.is_file():
                print(f"  MISSING SCRIPT: {f}", file=sys.stderr)
                drift += 1
                continue
            now_size = f.stat().st_size
            if now_size != rec["size_bytes"]:
                print(
                    f"  SIZE DRIFT (script): {f}  was {rec['size_bytes']} "
                    f"now {now_size}", file=sys.stderr,
                )
                drift += 1
                continue
            if rec.get("sha256"):
                now_sha = sha256_file(f)
                if now_sha != rec["sha256"]:
                    print(
                        f"  SHA DRIFT (script): {f}  was {rec['sha256']} "
                        f"now {now_sha}", file=sys.stderr,
                    )
                    drift += 1
                    continue
            print(f"  OK  {f}", file=sys.stderr)
    if drift:
        print(f"\nVERIFICATION FAILED — {drift} divergences", file=sys.stderr)
        return 1
    print("\nVerification passed — all artefacts intact.", file=sys.stderr)
    return 0

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=str, default=str(BRT_ROOT_DEFAULT),
                        help="search root (default: $HOME/BRT)")
    parser.add_argument("--path", "-p", type=str, action="append", default=[],
                        help="explicit path to scan (repeatable, skips prompt)")
    parser.add_argument("--name", type=str, action="append", default=[],
                        help="model name for the corresponding --path "
                             "(repeatable, paired by index)")
    parser.add_argument("--auto", action="store_true",
                        help="auto-detect candidates and scan ALL, no prompt")
    parser.add_argument("--verify", type=str, default=None,
                        help="verify a previous manifest, diff against host")
    parser.add_argument("--out", type=str, default=None,
                        help="output JSON path "
                             "(default: <BRT>/public/results/prototype_models_<host>_<utc>.json)")
    parser.add_argument("--notes", type=str, default=None,
                        help="free-text note saved into the manifest")
    parser.add_argument("--include-scripts", action="store_true",
                        help="also walk sibling/child script-clone "
                             "directories and SHA every script-pattern file")
    parser.add_argument("--scripts-pattern", type=str, nargs="+",
                        default=SCRIPT_DIR_NAMES_DEFAULT,
                        help="directory names to treat as script-clone dirs "
                             "(default: scripts training_scripts code src training)")
    args = parser.parse_args()

    if args.verify:
        return verify_against(Path(args.verify).expanduser().resolve())

    root = Path(args.root).expanduser().resolve()
    paths_to_scan: list[Path] = []
    name_overrides: dict[str, str] = {}

    if args.path:
        for i, p in enumerate(args.path):
            resolved = Path(p).expanduser().resolve()
            paths_to_scan.append(resolved)
            if i < len(args.name):
                name_overrides[str(resolved)] = args.name[i]
    else:
        print(f"Scanning {root} for candidate model directories...",
              file=sys.stderr)
        cands = find_candidate_dirs(root)
        summaries = [summarise_candidate(d) for d in cands]
        if args.auto:
            paths_to_scan = [s["path"] for s in summaries]
        else:
            paths_to_scan = prompt_user_select(summaries)

    if not paths_to_scan:
        print("Nothing to scan. Aborting.", file=sys.stderr)
        return 1

    print(f"\nWill scan {len(paths_to_scan)} path(s):", file=sys.stderr)
    for p in paths_to_scan:
        print(f"  - {p}", file=sys.stderr)
    print(file=sys.stderr)

    scanned: list[dict] = []
    for p in paths_to_scan:
        name = name_overrides.get(str(p))
        scanned.append(scan_path(
            p, model_name=name,
            include_scripts=args.include_scripts,
            script_dir_names=args.scripts_pattern,
        ))

    manifest = build_manifest(
        scanned, paths_to_scan, args.notes,
        include_scripts=args.include_scripts,
    )

    if args.out:
        out_path = Path(args.out).expanduser().resolve()
    else:
        host = manifest["host"]
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        out_path = (root / RESULTS_DIR_REL
                    / f"prototype_models_{host}_{ts}.json")

    info = write_manifest(manifest, out_path)
    print(file=sys.stderr)
    print(f"Manifest:        {info['manifest_path']}", file=sys.stderr)
    print(f"Register:        {info['register_path']}", file=sys.stderr)
    print(f"Manifest sha256: {info['manifest_sha256']}", file=sys.stderr)
    print(f"Models scanned:  {manifest['totals']['model_count']}",
          file=sys.stderr)
    print(f"Weight files:    {manifest['totals']['weight_file_count']}",
          file=sys.stderr)
    print(f"Total bytes:     {manifest['totals']['weight_bytes']:,}",
          file=sys.stderr)
    if manifest.get("scripts_captured"):
        print(f"Script files:    "
              f"{manifest['totals'].get('script_file_count', 0)}",
              file=sys.stderr)
        print(f"Scripts bytes:   "
              f"{manifest['totals'].get('scripts_bytes', 0):,}",
              file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())




