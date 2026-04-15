#!/usr/bin/env python3
"""warren_dataloader.py — Load real financial CSVs into bounded resonance sequences.

Replaces the synthetic generator in train_drift_engine.py. Reads the CSVs
fetched by scripts/warren_fetch_data.py, aligns them on a common monthly
grid, computes the 13 indicators used by gap230, and emits sequences of
tanh-bounded resonance vectors ready for the bmax trainer.

The 13 indicators (matching gap230_financial_drift_engine.py):
   1. price_change      — S&P 500 monthly % change
   2. volume_change     — S&P 500 monthly volume % change
   3. pe_ratio_norm     — rolling P/E proxy (price / 5y-smoothed price)
   4. yield_spread      — DGS10 - DGS2 (absolute percentage points)
   5. gdp_growth        — Real GDP YoY % change (quarterly, forward-filled)
   6. inflation         — CPI YoY % change
   7. unemployment      — UNRATE (percent)
   8. volatility        — VIXCLS monthly average
   9. debt_to_gdp       — federal debt as % of GDP
  10. money_supply      — M2 YoY % change
  11. trade_balance     — BOPGSTB scaled by GDP
  12. consumer_conf     — UMCSENT
  13. housing_index     — CSUSHPISA YoY % change

Every indicator is passed through `normalise()` which divides by a
per-indicator scale and then applies `tanh`, guaranteeing |value| < 1 for
every input. This matches the bounded-input rule of the bmax trainer.

Usage:
    from training.warren_dataloader import load_warren_sequences
    data = load_warren_sequences(root="data/external/warren", seq_len=8)
    # data.shape = (n_samples, seq_len+1, 13) — float32, all in (-1, 1)

Standalone smoke test:
    python training/warren_dataloader.py --smoke
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

N_INDICATORS = 13
DEFAULT_SEQ_LEN = 8  # 8 monthly observations per training sequence

# Per-indicator scale factors (denominators before tanh)
# Chosen so that "typical" values map into roughly (-0.8, 0.8), leaving
# tanh headroom for extreme readings. Crashes will saturate; that is the
# point — the bmax model should see saturation.
SCALES: dict[str, float] = {
    "price_change":      0.10,   # 10% monthly move = σ=1.0 = tanh≈0.76
    "volume_change":     0.50,
    "pe_ratio_norm":     0.50,
    "yield_spread":      3.0,    # 300 bp spread
    "gdp_growth":        5.0,    # 5% YoY
    "inflation":         10.0,   # 10% YoY (inflation regimes saturate at tanh≈1)
    "unemployment":      10.0,   # 10% unemployment saturates
    "volatility":        40.0,   # VIX 40 = tanh(1) = stressed regime
    "debt_to_gdp":       100.0,  # 100% of GDP
    "money_supply":      15.0,   # 15% YoY = QE regime
    "trade_balance":     0.10,   # 10% of GDP
    "consumer_conf":     100.0,  # UMCSENT is in index points (~50-110 typical)
    "housing_index":     15.0,   # 15% YoY HPI = bubble regime
}

INDICATOR_ORDER = [
    "price_change", "volume_change", "pe_ratio_norm", "yield_spread",
    "gdp_growth", "inflation", "unemployment", "volatility",
    "debt_to_gdp", "money_supply", "trade_balance", "consumer_conf",
    "housing_index",
]

assert len(INDICATOR_ORDER) == N_INDICATORS


@dataclass
class RawSeries:
    """A time-stamped single indicator, already monthly-sampled."""
    name:   str
    dates:  list[str]       # ISO "YYYY-MM-01" (first-of-month grid)
    values: list[float]


# ---------------------------------------------------------------------------
# CSV reading
# ---------------------------------------------------------------------------

def _to_first_of_month(date_str: str) -> str:
    """Force any 'YYYY-MM-DD' to 'YYYY-MM-01'."""
    y, m, _ = date_str.split("-")
    return f"{y}-{m}-01"


def read_fred_csv(path: Path) -> RawSeries:
    """FRED CSV shape: DATE,<SERIES_ID> with header row.
    Missing values are encoded as '.' which we drop.
    """
    dates: list[str] = []
    values: list[float] = []
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        if len(header) < 2:
            raise ValueError(f"FRED CSV {path} has unexpected header {header!r}")
        for row in reader:
            if len(row) < 2:
                continue
            date_str, val_str = row[0].strip(), row[1].strip()
            if not date_str or val_str in ("", "."):
                continue
            try:
                value = float(val_str)
            except ValueError:
                continue
            dates.append(_to_first_of_month(date_str))
            values.append(value)
    return RawSeries(name=path.stem, dates=dates, values=values)


def read_stooq_csv(path: Path) -> tuple[RawSeries, RawSeries]:
    """Stooq CSV shape: Date,Open,High,Low,Close,Volume (daily).
    Collapse to monthly by taking last-of-month close and sum of volume.
    Returns (close_series, volume_series).
    """
    by_month_close: dict[str, float] = {}
    by_month_vol:   dict[str, float] = {}
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        try:
            i_date  = header.index("Date")
            i_close = header.index("Close")
        except ValueError:
            raise ValueError(f"Stooq CSV {path} missing Date/Close in header {header!r}") from None
        i_vol = header.index("Volume") if "Volume" in header else None
        for row in reader:
            if len(row) <= i_close:
                continue
            try:
                close = float(row[i_close])
            except ValueError:
                continue
            month = _to_first_of_month(row[i_date])
            by_month_close[month] = close  # last seen = last of month
            if i_vol is not None and len(row) > i_vol:
                try:
                    by_month_vol[month] = by_month_vol.get(month, 0.0) + float(row[i_vol])
                except ValueError:
                    pass
    months = sorted(by_month_close.keys())
    close_series = RawSeries(
        name=path.stem + "_close",
        dates=months,
        values=[by_month_close[m] for m in months],
    )
    volume_series = RawSeries(
        name=path.stem + "_volume",
        dates=months,
        values=[by_month_vol.get(m, 0.0) for m in months],
    )
    return close_series, volume_series


# ---------------------------------------------------------------------------
# Alignment + indicator derivation
# ---------------------------------------------------------------------------

def align_on_month_grid(series_map: dict[str, RawSeries]) -> tuple[list[str], dict[str, list[float]]]:
    """Align all series on the intersection of their date grids.
    Forward-fill within each series (so quarterly GDP is carried over months)
    before intersecting, then intersect the active ranges.
    """
    # Build a global sorted month list by unioning all
    all_months: set[str] = set()
    for s in series_map.values():
        all_months.update(s.dates)
    months = sorted(all_months)

    # For each series, forward-fill onto the full grid within the series'
    # active range (start of its data to end of its data).
    filled: dict[str, list[float | None]] = {}
    active: dict[str, tuple[int, int]] = {}
    for name, s in series_map.items():
        idx_map = {d: v for d, v in zip(s.dates, s.values, strict=True)}
        start = months.index(s.dates[0])
        end   = months.index(s.dates[-1])
        col: list[float | None] = [None] * len(months)
        last: float | None = None
        for i in range(start, end + 1):
            v = idx_map.get(months[i])
            if v is not None:
                last = v
            col[i] = last
        filled[name] = col
        active[name] = (start, end)

    # Intersect active ranges
    istart = max(a[0] for a in active.values())
    iend   = min(a[1] for a in active.values())
    if iend <= istart:
        raise ValueError(
            f"no overlap across series; active ranges = {active}, months={months[0]}..{months[-1]}"
        )

    clipped_months = months[istart : iend + 1]
    clipped: dict[str, list[float]] = {}
    for name, col in filled.items():
        clipped[name] = [float(col[i]) for i in range(istart, iend + 1)]
    return clipped_months, clipped


def _pct_change(values: list[float], lag: int = 1) -> list[float]:
    out = [0.0] * len(values)
    for i in range(lag, len(values)):
        prev = values[i - lag]
        if prev == 0.0:
            continue
        out[i] = (values[i] - prev) / prev
    return out


def _yoy(values: list[float]) -> list[float]:
    return _pct_change(values, lag=12)


def _pe_proxy(prices: list[float], window: int = 60) -> list[float]:
    """Price normalised to 5y (60 month) trailing average — a Shiller-style
    proxy. Output is (p / mean) - 1; positive when overvalued vs trailing."""
    out = [0.0] * len(prices)
    for i in range(window, len(prices)):
        window_slice = prices[i - window : i]
        mean = sum(window_slice) / window
        if mean == 0.0:
            continue
        out[i] = (prices[i] / mean) - 1.0
    return out


def build_indicator_matrix(aligned: dict[str, list[float]]) -> np.ndarray:
    """Return an (n_months, 13) float matrix of *raw* indicator values (not
    yet tanh-bounded). The caller applies normalise()."""
    prices = aligned["sp500_close"]
    n = len(prices)

    ind: dict[str, list[float]] = {}
    ind["price_change"]   = _pct_change(prices, 1)
    ind["volume_change"]  = _pct_change(aligned["sp500_volume"], 1)
    ind["pe_ratio_norm"]  = _pe_proxy(prices, window=60)
    ind["yield_spread"]   = [a - b for a, b in zip(aligned["DGS10"], aligned["DGS2"], strict=True)]
    ind["gdp_growth"]     = _yoy(aligned["GDPC1"])
    ind["inflation"]      = _yoy(aligned["CPIAUCSL"])
    ind["unemployment"]   = aligned["UNRATE"]
    ind["volatility"]     = aligned["VIXCLS"]
    ind["debt_to_gdp"]    = aligned["GFDEGDQ188S"]
    ind["money_supply"]   = _yoy(aligned["M2SL"])
    ind["trade_balance"]  = [
        tb / (gdp * 1000.0 if gdp != 0.0 else 1.0)
        for tb, gdp in zip(aligned["BOPGSTB"], aligned["GDPC1"], strict=True)
    ]
    ind["consumer_conf"]  = aligned["UMCSENT"]
    ind["housing_index"]  = _yoy(aligned["CSUSHPISA"])

    mat = np.zeros((n, N_INDICATORS), dtype=np.float32)
    for col, key in enumerate(INDICATOR_ORDER):
        mat[:, col] = np.array(ind[key], dtype=np.float32)
    return mat


def normalise(mat: np.ndarray) -> np.ndarray:
    """Divide by per-indicator scale, then tanh. Output guaranteed in (-1, 1)."""
    scales = np.array([SCALES[k] for k in INDICATOR_ORDER], dtype=np.float32)
    return np.tanh(mat / scales)


# ---------------------------------------------------------------------------
# Sequence builder + public API
# ---------------------------------------------------------------------------

REQUIRED_FRED = [
    "CPIAUCSL", "UNRATE", "GDPC1", "DGS10", "DGS2", "M2SL",
    "GFDEGDQ188S", "BOPGSTB", "UMCSENT", "CSUSHPISA", "VIXCLS",
]


def load_all_series(root: str | Path) -> dict[str, RawSeries]:
    root = Path(root)
    fred_dir  = root / "fred"
    stooq_dir = root / "stooq"

    missing = [s for s in REQUIRED_FRED if not (fred_dir / f"{s}.csv").exists()]
    if missing:
        raise FileNotFoundError(
            f"missing FRED CSVs under {fred_dir}: {missing}. "
            f"Run `python scripts/warren_fetch_data.py` first."
        )
    if not (stooq_dir / "spx.csv").exists():
        raise FileNotFoundError(
            f"missing Stooq ^spx CSV at {stooq_dir / 'spx.csv'}. "
            f"Run `python scripts/warren_fetch_data.py`."
        )

    series: dict[str, RawSeries] = {}
    for s in REQUIRED_FRED:
        series[s] = read_fred_csv(fred_dir / f"{s}.csv")
    close, volume = read_stooq_csv(stooq_dir / "spx.csv")
    series["sp500_close"]  = close
    series["sp500_volume"] = volume
    return series


def load_warren_sequences(
    root: str | Path = "data/external/warren",
    seq_len: int = DEFAULT_SEQ_LEN,
    train_cutoff: str | None = "2000-01-01",
) -> dict:
    """Load CSVs, align, derive indicators, build (history, next) sequences.

    Returns a dict:
        {
            "months":       list of ISO YYYY-MM-01,
            "matrix":       (n, 13) float32 in (-1, 1),
            "train_x":      (n_train, seq_len, 13) — history windows
            "train_y":      (n_train, 13)          — next-month state
            "test_x":       (n_test, seq_len, 13)
            "test_y":       (n_test, 13)
            "split_index":  int index into months where train->test boundary falls
        }

    If train_cutoff is None, every sample goes into train_*.
    """
    raw = load_all_series(root)
    months, aligned = align_on_month_grid(raw)
    mat_raw = build_indicator_matrix(aligned)
    mat = normalise(mat_raw)

    # Build sliding windows
    n = len(months)
    if n < seq_len + 2:
        raise ValueError(f"too few aligned months ({n}) for seq_len={seq_len}")
    xs, ys, anchor_months = [], [], []
    for i in range(seq_len, n):
        xs.append(mat[i - seq_len : i, :])
        ys.append(mat[i, :])
        anchor_months.append(months[i])
    xs = np.stack(xs).astype(np.float32)  # type: ignore[assignment]
    ys = np.stack(ys).astype(np.float32)  # type: ignore[assignment]

    if train_cutoff is None:
        split = len(anchor_months)
    else:
        # First anchor_month >= cutoff becomes test[0]
        split = 0
        for i, m in enumerate(anchor_months):
            if m >= train_cutoff:
                split = i
                break
        else:
            split = len(anchor_months)

    return {
        "months":      months,
        "matrix":      mat,
        "anchors":     anchor_months,
        "train_x":     xs[:split],
        "train_y":     ys[:split],
        "test_x":      xs[split:],
        "test_y":      ys[split:],
        "split_index": split,
        "indicators":  list(INDICATOR_ORDER),
    }


# ---------------------------------------------------------------------------
# Smoke test
# ---------------------------------------------------------------------------

def _smoke(root: str) -> int:
    try:
        d = load_warren_sequences(root=root)
    except FileNotFoundError as e:
        print(f"[smoke] data missing: {e}")
        print("[smoke] run `python scripts/warren_fetch_data.py` first.")
        return 2
    print("warren_dataloader smoke test")
    print(f"  root:           {root}")
    print(f"  aligned months: {len(d['months'])}  ({d['months'][0]} .. {d['months'][-1]})")
    print(f"  matrix shape:   {d['matrix'].shape}")
    print(f"  train_x shape:  {d['train_x'].shape}")
    print(f"  test_x shape:   {d['test_x'].shape}")
    print(f"  split index:    {d['split_index']}")
    print(f"  train span:     {d['anchors'][0]} .. {d['anchors'][max(d['split_index']-1,0)]}")
    if d["split_index"] < len(d["anchors"]):
        print(f"  test span:      {d['anchors'][d['split_index']]} .. {d['anchors'][-1]}")
    print(f"  matrix min/max: {d['matrix'].min():.4f} / {d['matrix'].max():.4f}")
    print(f"  |matrix| < 1?   {bool(np.all(np.abs(d['matrix']) < 1.0))}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description="Warren financial dataloader — smoke test.")
    p.add_argument("--smoke", action="store_true", help="Load + describe the dataset.")
    p.add_argument("--root",  default="data/external/warren", help="Data root directory.")
    args = p.parse_args()
    if args.smoke:
        return _smoke(args.root)
    p.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())

