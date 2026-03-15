#!/usr/bin/env python3
"""
update_constants.py — Fetch latest values from trusted sources and compare to current.

Always-review workflow: --check (default) shows diffs, human reviews, --apply updates.
Fetches from BRT Express API (localhost:3001) which proxies NIST/Planck/HEPData.

Usage:
    python scripts/update_constants.py              # dry-run: show diff table
    python scripts/update_constants.py --check      # same as above (explicit)
    python scripts/update_constants.py --apply      # update constants.py after review
    python scripts/update_constants.py --json       # output as JSON (for OpenClaw tool)
"""

import argparse
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONSTANTS_FILE = ROOT / "scripts" / "constants.py"
LOG_DIR = ROOT / "logs"
LOG_FILE = LOG_DIR / "data_updates.json"
DEP_FILE = ROOT / "scripts" / "constant_dependencies.json"

BRT_API = "http://localhost:3001"

# ═══════════════════════════════════════════════════════════════════════
# Current constants (imported from constants.py)
# ═══════════════════════════════════════════════════════════════════════

def load_current_constants() -> dict[str, dict[str, float]]:
    """Load current constants from scripts/constants.py by importing."""
    saved_path = sys.path.copy()
    sys.path.insert(0, str(ROOT))
    try:
        # Fresh import
        if "scripts.constants" in sys.modules:
            del sys.modules["scripts.constants"]
        from scripts.constants import FUND, COSMO, NUCLEAR, ASTRO, QCD
        return {
            "FUND": dict(FUND),
            "COSMO": dict(COSMO),
            "NUCLEAR": dict(NUCLEAR),
            "ASTRO": dict(ASTRO),
            "QCD": dict(QCD),
        }
    finally:
        sys.path = saved_path


# ═══════════════════════════════════════════════════════════════════════
# Fetch from BRT API endpoints
# ═══════════════════════════════════════════════════════════════════════

def api_get(path: str, timeout: int = 10) -> dict | None:
    """Fetch JSON from BRT Express API."""
    url = f"{BRT_API}{path}"
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except Exception as e:
        print(f"  [WARN] Failed to fetch {url}: {e}", file=sys.stderr)
        return None


def fetch_planck_params() -> dict[str, float]:
    """Fetch Planck 2018 cosmological parameters from BRT API."""
    data = api_get("/api/planck/params")
    if not data:
        return {}
    # Map API response keys to COSMO dict keys
    mapping = {
        "H0": "H0_Planck_km_s_Mpc",
        "Omega_m": "Omega_m",
        "Omega_Lambda": "Omega_Lambda",
        "Omega_b_h2": "Omega_b_h2",
        "Omega_c_h2": "Omega_c_h2",
        "sigma8": "sigma8",
        "ns": "ns",
        "T_CMB": "T_CMB_K",
        "age": "age_Gyr",
        "N_eff": "N_eff",
    }
    result = {}
    for api_key, const_key in mapping.items():
        if api_key in data:
            val = data[api_key]
            if isinstance(val, (int, float)):
                result[const_key] = float(val)
    return result


def fetch_latest() -> dict[str, dict[str, float]]:
    """Fetch latest values from all trusted sources via BRT API."""
    updates: dict[str, dict[str, float]] = {
        "FUND": {},
        "COSMO": {},
        "NUCLEAR": {},
        "ASTRO": {},
        "QCD": {},
    }

    # Planck cosmological parameters
    planck = fetch_planck_params()
    if planck:
        updates["COSMO"].update(planck)

    return updates


# ═══════════════════════════════════════════════════════════════════════
# Compare and report
# ═══════════════════════════════════════════════════════════════════════

def compare_values(
    current: dict[str, dict[str, float]],
    latest: dict[str, dict[str, float]],
) -> list[dict]:
    """Compare current vs latest, return list of diffs."""
    diffs = []
    for domain, new_vals in latest.items():
        cur_vals = current.get(domain, {})
        for key, new_val in new_vals.items():
            if key not in cur_vals:
                continue
            old_val = cur_vals[key]
            if old_val == 0:
                rel_pct = 0.0 if new_val == 0 else float("inf")
            else:
                rel_pct = abs(new_val - old_val) / abs(old_val) * 100.0
            if rel_pct > 1e-10:  # skip exact matches
                diffs.append({
                    "domain": domain,
                    "key": key,
                    "old": old_val,
                    "new": new_val,
                    "delta_pct": round(rel_pct, 6),
                    "severity": (
                        "green" if rel_pct < 0.01
                        else "yellow" if rel_pct < 1.0
                        else "red"
                    ),
                })
    return diffs


def severity_color(s: str) -> str:
    """ANSI color for severity."""
    colors = {"green": "\033[92m", "yellow": "\033[93m", "red": "\033[91m"}
    return colors.get(s, "") + s + "\033[0m"


def print_diff_table(diffs: list[dict]) -> None:
    """Print human-readable diff table."""
    if not diffs:
        print("\n  No changes detected. All constants match API values.")
        return

    print(f"\n  {'Domain':<10} {'Constant':<28} {'Current':<16} {'API':<16} {'Delta %':<10} Severity")
    print("  " + "-" * 92)
    for d in sorted(diffs, key=lambda x: -x["delta_pct"]):
        sev = severity_color(d["severity"])
        print(
            f"  {d['domain']:<10} {d['key']:<28} "
            f"{d['old']:<16.8g} {d['new']:<16.8g} "
            f"{d['delta_pct']:<10.4f} {sev}"
        )


# ═══════════════════════════════════════════════════════════════════════
# Apply updates to constants.py
# ═══════════════════════════════════════════════════════════════════════

def apply_updates(diffs: list[dict]) -> int:
    """Update hardcoded fallback values in constants.py. Returns count updated."""
    text = CONSTANTS_FILE.read_text()
    count = 0

    for d in diffs:
        key = d["key"]
        old_val = d["old"]
        new_val = d["new"]

        # Try to find and replace the exact numeric literal
        # Pattern: the key appears near the value in constants.py
        # Use regex to find the value near the key name
        pattern = re.compile(
            rf'("{re.escape(key)}".*?)((?<!\d){re.escape(format(old_val, ".8g"))})',
            re.DOTALL,
        )
        match = pattern.search(text)
        if match:
            formatted_new = format(new_val, ".8g")
            text = text[:match.start(2)] + formatted_new + text[match.end(2):]
            count += 1
            print(f"  Updated {key}: {old_val} → {new_val}")

    if count > 0:
        CONSTANTS_FILE.write_text(text)
        print(f"\n  {count} value(s) updated in {CONSTANTS_FILE.relative_to(ROOT)}")

    return count


# ═══════════════════════════════════════════════════════════════════════
# Logging
# ═══════════════════════════════════════════════════════════════════════

def log_update(diffs: list[dict], applied: bool) -> None:
    """Append update record to logs/data_updates.json."""
    LOG_DIR.mkdir(exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "applied": applied,
        "changes": diffs,
    }

    history = []
    if LOG_FILE.exists():
        try:
            history = json.loads(LOG_FILE.read_text())
        except json.JSONDecodeError:
            history = []
    history.append(record)
    LOG_FILE.write_text(json.dumps(history, indent=2) + "\n")


# ═══════════════════════════════════════════════════════════════════════
# Affected scripts lookup
# ═══════════════════════════════════════════════════════════════════════

def get_affected_scripts(diffs: list[dict]) -> list[str]:
    """Look up which gap scripts are affected by changed constants."""
    if not DEP_FILE.exists():
        return []
    deps = json.loads(DEP_FILE.read_text())
    affected = set()
    for d in diffs:
        scripts = deps.get(d["key"], [])
        affected.update(scripts)
    return sorted(affected)


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main() -> None:
    parser = argparse.ArgumentParser(description="BRT data ingestion — fetch & compare trusted sources")
    parser.add_argument("--check", action="store_true", default=True, help="Dry-run: show diff table (default)")
    parser.add_argument("--apply", action="store_true", help="Apply updates to constants.py after review")
    parser.add_argument("--json", action="store_true", help="Output as JSON (for OpenClaw tool)")
    args = parser.parse_args()

    print("=== BRT Data Ingestion ===")
    print(f"  Source: BRT API at {BRT_API}")
    print(f"  Constants: {CONSTANTS_FILE.relative_to(ROOT)}")
    print()

    # Load current
    print("  Loading current constants...")
    current = load_current_constants()
    total = sum(len(v) for v in current.values())
    print(f"  Loaded {total} constants across {len(current)} domains")

    # Fetch latest
    print("  Fetching latest from trusted sources...")
    latest = fetch_latest()
    fetched = sum(len(v) for v in latest.values())
    print(f"  Fetched {fetched} values from API")

    # Compare
    diffs = compare_values(current, latest)

    if args.json:
        result = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "total_constants": total,
            "fetched_values": fetched,
            "changes": diffs,
            "affected_scripts": get_affected_scripts(diffs),
        }
        print(json.dumps(result, indent=2))
        return

    print_diff_table(diffs)

    if diffs:
        affected = get_affected_scripts(diffs)
        if affected:
            print(f"\n  Affected scripts: {', '.join(affected)}")

    # Apply if requested
    if args.apply and diffs:
        print("\n  Applying updates...")
        count = apply_updates(diffs)
        log_update(diffs, applied=True)
        if count > 0:
            print("  Run verification: python scripts/verify_symbolic_integrity.py")
    elif diffs:
        log_update(diffs, applied=False)
        print("\n  Dry-run complete. To apply: python scripts/update_constants.py --apply")
    else:
        print("\n  Nothing to update.")


if __name__ == "__main__":
    main()
