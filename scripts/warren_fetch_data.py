#!/usr/bin/env python3
"""warren_fetch_data.py — Download historical financial + economic data for Warren.

Pulls public CSV data from FRED and Stooq into data/external/warren/.
No API keys required. No third-party Python packages required (stdlib only).

Sources (all free, all public):
  - FRED (Federal Reserve Economic Data):
      fred.stlouisfed.org — macroeconomic indicators, decades of history
  - Stooq:
      stooq.com — daily index prices (S&P 500, NASDAQ, FTSE) with longer
      history than FRED's price series

Thirteen indicators target (gap230_financial_drift_engine.py):
   1. price_change      — S&P 500 daily close % change     (Stooq ^spx)
   2. volume_change     — S&P 500 daily volume % change    (Stooq ^spx)
   3. pe_ratio_norm     — S&P 500 P/E (Shiller CAPE proxy) (deferred — see notes)
   4. yield_spread      — 10y minus 2y treasury            (FRED DGS10 - DGS2)
   5. gdp_growth        — Real GDP quarterly YoY           (FRED GDPC1)
   6. inflation         — CPI YoY                          (FRED CPIAUCSL)
   7. unemployment      — U3 unemployment rate             (FRED UNRATE)
   8. volatility        — VIX close                        (FRED VIXCLS)
   9. debt_to_gdp       — Federal debt / GDP               (FRED GFDEGDQ188S)
  10. money_supply      — M2                               (FRED M2SL)
  11. trade_balance     — Goods + services balance         (FRED BOPGSTB)
  12. consumer_conf     — Michigan Consumer Sentiment      (FRED UMCSENT)
  13. housing_index     — Case-Shiller National HPI        (FRED CSUSHPISA)

PE ratio is not fetched in v1 (Shiller's data is XLS-only on his site and
requires openpyxl or a manual export step). The dataloader computes a
proxy from the price series; if a real PE source is later wired in, only
indicator #3 changes.

Usage:
    python scripts/warren_fetch_data.py              # download all
    python scripts/warren_fetch_data.py --only fred  # FRED only
    python scripts/warren_fetch_data.py --only stooq # Stooq only
    python scripts/warren_fetch_data.py --dry-run    # print URLs, no fetch

Output layout:
    data/external/warren/
    ├── fred/
    │   ├── CPIAUCSL.csv
    │   ├── UNRATE.csv
    │   └── ...
    ├── stooq/
    │   └── spx.csv
    └── MANIFEST.json  (one line per fetched file: url, sha256, bytes, ts)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# === END ===

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OUTPUT_ROOT = Path("data/external/warren")
USER_AGENT = "warren-fetch/1.0 (BRT research; stu.art@orcid.org)"
TIMEOUT_S = 60

# FRED CSV endpoint template — no auth needed for the graph-CSV export
FRED_CSV_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"

FRED_SERIES = {
    # series_id : (description, indicator_role)
    "CPIAUCSL":     ("Consumer Price Index, all urban, SA",           "inflation"),
    "UNRATE":       ("Unemployment rate, U3, SA",                      "unemployment"),
    "GDPC1":        ("Real GDP, quarterly, chained 2017 USD",          "gdp_growth"),
    "DGS10":        ("10-year treasury constant-maturity rate",        "yield_10y"),
    "DGS2":         ("2-year treasury constant-maturity rate",         "yield_2y"),
    "M2SL":         ("M2 money supply, SA",                            "money_supply"),
    "GFDEGDQ188S":  ("Federal debt as percent of GDP",                 "debt_to_gdp"),
    "BOPGSTB":      ("Trade balance, goods + services",                "trade_balance"),
    "UMCSENT":      ("University of Michigan Consumer Sentiment",      "consumer_conf"),
    "CSUSHPISA":    ("Case-Shiller National Home Price Index, SA",     "housing_index"),
    "VIXCLS":       ("CBOE Volatility Index (VIX), close",             "volatility"),
    # Bonus series that help with data alignment / sanity checks:
    "SP500":        ("S&P 500 daily close (FRED short history only)",  "sp500_check"),
}

# Stooq daily CSV template — longer price history than FRED for indices
# The 'i=d' parameter = daily frequency.
STOOQ_URL = "https://stooq.com/q/d/l/?s={symbol}&i=d"

STOOQ_SERIES = {
    "^spx": ("S&P 500 index, daily, 1789-present",        "sp500_full"),
    "^ndx": ("NASDAQ 100, daily",                         "nasdaq"),
    "^ftm": ("FTSE 100, daily",                           "ftse"),
    "^dji": ("Dow Jones Industrial Average, daily",       "djia"),
}


# ---------------------------------------------------------------------------
# Core fetcher
# ---------------------------------------------------------------------------

def fetch_url(url: str) -> bytes:
    """GET a URL with a proper User-Agent header. Returns raw bytes."""
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(req, timeout=TIMEOUT_S) as resp:
        return resp.read()


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def save_file(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def looks_like_csv(data: bytes) -> bool:
    """Quick sanity check — first non-empty line contains a comma."""
    head = data[:2048].decode("utf-8", errors="replace")
    for line in head.splitlines():
        line = line.strip()
        if not line:
            continue
        return "," in line
    return False


def fetch_fred(series_id: str, dest: Path, dry_run: bool) -> dict:
    url = FRED_CSV_URL.format(series=series_id)
    result = {"source": "fred", "series": series_id, "url": url, "ok": False}
    if dry_run:
        print(f"  [dry] FRED {series_id}: {url}")
        result["ok"] = None
        return result
    try:
        data = fetch_url(url)
    except (HTTPError, URLError) as e:
        print(f"  [FAIL] FRED {series_id}: {e}")
        result["error"] = str(e)
        return result
    if not looks_like_csv(data):
        print(f"  [FAIL] FRED {series_id}: response does not look like CSV")
        result["error"] = "not-csv"
        return result
    path = dest / "fred" / f"{series_id}.csv"
    save_file(path, data)
    result.update({
        "ok":     True,
        "path":   str(path.relative_to(OUTPUT_ROOT)),
        "bytes":  len(data),
        "sha256": sha256_bytes(data),
        "rows":   data.count(b"\n"),
    })
    print(f"  [OK]   FRED {series_id}: {len(data):>8} bytes, {result['rows']} rows")
    return result


def fetch_stooq(symbol: str, dest: Path, dry_run: bool) -> dict:
    url = STOOQ_URL.format(symbol=symbol)
    safe_name = symbol.lstrip("^")
    result = {"source": "stooq", "symbol": symbol, "url": url, "ok": False}
    if dry_run:
        print(f"  [dry] Stooq {symbol}: {url}")
        result["ok"] = None
        return result
    try:
        data = fetch_url(url)
    except (HTTPError, URLError) as e:
        print(f"  [FAIL] Stooq {symbol}: {e}")
        result["error"] = str(e)
        return result
    if len(data) < 200:
        print(f"  [FAIL] Stooq {symbol}: response too small ({len(data)} bytes) — likely rate-limited or empty")
        result["error"] = "response-too-small"
        return result
    if not looks_like_csv(data):
        print(f"  [FAIL] Stooq {symbol}: response does not look like CSV")
        result["error"] = "not-csv"
        return result
    path = dest / "stooq" / f"{safe_name}.csv"
    save_file(path, data)
    result.update({
        "ok":     True,
        "path":   str(path.relative_to(OUTPUT_ROOT)),
        "bytes":  len(data),
        "sha256": sha256_bytes(data),
        "rows":   data.count(b"\n"),
    })
    print(f"  [OK]   Stooq {symbol}: {len(data):>8} bytes, {result['rows']} rows")
    return result


# ---------------------------------------------------------------------------
# Driver
# ---------------------------------------------------------------------------

def run(only: str | None, dry_run: bool) -> int:
    dest = OUTPUT_ROOT
    dest.mkdir(parents=True, exist_ok=True)

    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    print("=" * 70)
    print(f"warren_fetch_data — started {started}")
    print(f"output root: {dest.resolve()}")
    if dry_run:
        print("mode: DRY RUN (no network writes)")
    print("=" * 70)

    manifest: list[dict] = []

    if only in (None, "fred"):
        print("\n[FRED]")
        for series_id in FRED_SERIES:
            res = fetch_fred(series_id, dest, dry_run)
            res["ts"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            manifest.append(res)
            time.sleep(0.5)  # be polite to the server

    if only in (None, "stooq"):
        print("\n[Stooq]")
        for symbol in STOOQ_SERIES:
            res = fetch_stooq(symbol, dest, dry_run)
            res["ts"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            manifest.append(res)
            time.sleep(0.5)

    # Write manifest (unless dry run)
    if not dry_run:
        mpath = dest / "MANIFEST.json"
        mpath.write_text(json.dumps({
            "started":   started,
            "finished":  datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "entries":   manifest,
        }, indent=2))
        print(f"\nManifest → {mpath}")

    ok_count  = sum(1 for m in manifest if m.get("ok") is True)
    fail_count = sum(1 for m in manifest if m.get("ok") is False)
    skipped   = sum(1 for m in manifest if m.get("ok") is None)
    total     = len(manifest)

    print("\n" + "=" * 70)
    print(f"SUMMARY: {ok_count}/{total} OK, {fail_count} failed, {skipped} skipped (dry)")
    print("=" * 70)

    return 0 if fail_count == 0 else 1


def main() -> int:
    p = argparse.ArgumentParser(description="Fetch Warren training data from public sources.")
    p.add_argument("--only",    choices=["fred", "stooq"], default=None,
                   help="Fetch only one source.")
    p.add_argument("--dry-run", action="store_true",
                   help="Print URLs, do not fetch or write anything.")
    args = p.parse_args()
    return run(only=args.only, dry_run=args.dry_run)


if __name__ == "__main__":
    sys.exit(main())

