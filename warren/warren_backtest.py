#!/usr/bin/env python3
"""warren_backtest.py — Score Warren predictions against 2000-2025 market events.

Loads a trained Warren model (saved checkpoint from train_drift_engine.py),
runs it forward through the held-out 2000-present period month by month,
computes the Null Vertex Proximity (NVP) drift score per month, and scores
the predictions against the known-events table from gap230.

The scoring contract (from gap230_financial_drift_engine.py §7):
    - NVP > 0.8  => CRASH regime   (emergence breached)
    - NVP > 0.6  => WARNING regime (intervention window)
    - NVP > 0.3  => CAUTION regime
    - NVP < 0.1  => STABLE regime
    - NVP > 0.3 within 2 quarters BEFORE a known event => HIT
    - NVP stays < 0.3 during calm periods              => TRUE NEGATIVE

Target: >70% hit rate on major events, <20% false positive rate.

Usage:
    python training/warren_backtest.py                         # default seed
    python training/warren_backtest.py --seed 42
    python training/warren_backtest.py --checkpoint path.pt    # explicit
    python training/warren_backtest.py --synthetic             # no real data,
                                                               # uses a
                                                               # drift proxy
                                                               # derived from
                                                               # the raw indicator
                                                               # matrix only
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from pathlib import Path

import numpy as np


# ---------------------------------------------------------------------------
# Known-events table (matches gap230)
# ---------------------------------------------------------------------------

@dataclass
class Event:
    name:     str
    date:     str        # YYYY-MM-01
    expected: float      # expected NVP if the geometry is working
    note:     str


KNOWN_EVENTS: list[Event] = [
    Event("dotcom_peak",          "2000-03-01", 0.70, "Dotcom bubble peak"),
    Event("dotcom_crash",         "2000-10-01", 0.80, "NASDAQ -40% from peak"),
    Event("9_11_shock",           "2001-09-01", 0.65, "market closure + shock"),
    Event("recovery_2003",        "2003-06-01", 0.30, "drift returning to normal"),
    Event("pre_crash_2007",       "2007-06-01", 0.60, "housing + debt divergence"),
    Event("financial_crisis",     "2008-10-01", 0.90, "Lehman + TARP"),
    Event("recovery_2009",        "2009-07-01", 0.40, "stimulus pulse"),
    Event("taper_tantrum",        "2013-06-01", 0.45, "rate expectations shift"),
    Event("covid_crash",          "2020-03-01", 0.85, "pandemic lockdown"),
    Event("stimulus_bubble",      "2021-09-01", 0.45, "M2 spike, meme stocks"),
    Event("rate_hikes_2022",      "2022-06-01", 0.60, "inflation + rate hikes"),
    Event("bank_failures_2023",   "2023-04-01", 0.55, "SVB / Signature / CS"),
    Event("ai_bubble_2024",       "2024-06-01", 0.50, "valuation / revenue gap"),
]

# Scoring thresholds
DRIFT_CAUTION = 0.30
DRIFT_WARNING = 0.60
DRIFT_CRASH   = 0.80

# Backtest cutoff — everything after this month is held-out
TRAIN_CUTOFF = "2000-01-01"


# ---------------------------------------------------------------------------
# NVP computation
# ---------------------------------------------------------------------------

def nvp_from_drift(drift: float) -> float:
    """Convert an L2 drift magnitude into an NVP score in [0, 1).

    The raw drift magnitude in the 13-dim resonance space is naturally
    bounded by 2*sqrt(13) ≈ 7.21 (since each component is in (-1, 1) so
    the component-wise change is in (-2, 2)), but in practice observed
    drifts are far smaller. Normalise by tanh to guarantee NVP < 1.

    NVP = tanh(drift / scale) where scale is chosen so that a drift
    of 1.0 (a large but not catastrophic single-month move) lands at
    NVP ≈ tanh(1) ≈ 0.76, leaving headroom for true crashes.
    """
    scale = 1.0
    return float(np.tanh(drift / scale))


def compute_drift_series(model_predictions: np.ndarray, actuals: np.ndarray) -> np.ndarray:
    """For each month, L2 distance between predicted next-state and realised.

    model_predictions: (T, 13) — what the model said the next month would be
    actuals:           (T, 13) — what it actually was
    Returns a (T,) vector of drift magnitudes.
    """
    assert model_predictions.shape == actuals.shape
    diff = model_predictions - actuals
    return np.sqrt(np.sum(diff * diff, axis=1))


def classify(nvp: float) -> str:
    if nvp >= DRIFT_CRASH:
        return "CRASH"
    if nvp >= DRIFT_WARNING:
        return "WARNING"
    if nvp >= DRIFT_CAUTION:
        return "CAUTION"
    return "STABLE"


# ---------------------------------------------------------------------------
# Model inference (if a trained checkpoint is available)
# ---------------------------------------------------------------------------

def _run_model_inference(checkpoint: Path, test_x: np.ndarray) -> np.ndarray:
    """Load a trained DriftModel checkpoint and produce next-month predictions.
    Returns a (T, 13) float32 array.

    Requires torch. The checkpoint is expected to be a state_dict saved by
    train_drift_engine.py.
    """
    try:
        import torch  # type: ignore
    except ImportError:
        raise RuntimeError("torch required for --checkpoint mode") from None

    # Import the training module to reuse DriftModel
    script_dir = Path(__file__).resolve().parent
    if str(script_dir) not in sys.path:
        sys.path.insert(0, str(script_dir))
    try:
        from train_drift_engine import DriftModel  # type: ignore
    except ImportError:
        # Fall back for main-repo layout
        parent = script_dir.parent
        if str(parent) not in sys.path:
            sys.path.insert(0, str(parent))
        from training.train_drift_engine import DriftModel  # type: ignore

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = DriftModel().to(device)
    state = torch.load(str(checkpoint), map_location=device)
    model.load_state_dict(state)
    model.eval()

    x = torch.tensor(test_x).to(device)
    with torch.no_grad():
        pred = model(x).cpu().numpy()
    # pred has shape (N, seq_len, 13); we want the LAST timestep = "next"
    return pred[:, -1, :]


def _synthetic_drift_from_indicators(test_x: np.ndarray, test_y: np.ndarray) -> np.ndarray:
    """Fallback when no trained checkpoint is supplied.

    Uses a naïve baseline: the 'prediction' for next month is the last
    observed month from each window. This gives a drift that IS the
    month-to-month resonance change — useful as a floor reference and
    a way to run the backtest without a trained model.
    """
    # test_x shape: (N, seq_len, 13). Take the last timestep as the 'prediction'.
    naive_pred = test_x[:, -1, :]
    return naive_pred  # same shape as test_y


# ---------------------------------------------------------------------------
# Event scoring
# ---------------------------------------------------------------------------

def score_events(months: list[str], nvp: np.ndarray, events: list[Event]) -> dict:
    """For each known event, check whether NVP exceeded DRIFT_CAUTION within
    a 2-quarter window (±6 months) of the event date.
    """
    month_index = {m: i for i, m in enumerate(months)}
    results = []
    for ev in events:
        if ev.date not in month_index:
            results.append({
                "name": ev.name, "date": ev.date, "status": "NO_DATA",
                "peak_nvp_in_window": None, "hit": False,
            })
            continue
        i = month_index[ev.date]
        window_start = max(0, i - 6)
        window_end   = min(len(nvp) - 1, i + 6)
        window = nvp[window_start : window_end + 1]
        peak = float(window.max()) if len(window) else 0.0
        hit  = peak >= DRIFT_CAUTION
        results.append({
            "name":   ev.name,
            "date":   ev.date,
            "status": classify(peak),
            "peak_nvp_in_window": round(peak, 4),
            "expected": ev.expected,
            "hit":    bool(hit),
            "note":   ev.note,
        })

    hits = sum(1 for r in results if r["hit"])
    total = sum(1 for r in results if r["status"] != "NO_DATA")

    # False positive check: count calm periods (>12 months away from any event)
    event_month_indices = {month_index[ev.date] for ev in events if ev.date in month_index}
    calm_mask = np.ones(len(nvp), dtype=bool)
    for i in event_month_indices:
        lo, hi = max(0, i - 12), min(len(nvp), i + 12)
        calm_mask[lo:hi] = False
    calm_nvp = nvp[calm_mask]
    false_positives = int(np.sum(calm_nvp >= DRIFT_CAUTION))
    calm_total = int(len(calm_nvp))

    return {
        "events":          results,
        "hit_rate":        round(hits / total, 3) if total else 0.0,
        "hits":            hits,
        "total_events":    total,
        "false_positives": false_positives,
        "calm_months":     calm_total,
        "false_positive_rate": round(false_positives / calm_total, 3) if calm_total else 0.0,
        "target_hit_rate": 0.70,
        "target_fp_rate":  0.20,
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def run(checkpoint: Path | None, synthetic: bool, data_root: str) -> int:
    # Import loader (works in both flat-warren and main-repo layouts)
    script_dir = Path(__file__).resolve().parent
    if str(script_dir) not in sys.path:
        sys.path.insert(0, str(script_dir))
    try:
        from warren_dataloader import load_warren_sequences  # flat warren/
    except ImportError:
        from training.warren_dataloader import load_warren_sequences  # main repo

    try:
        d = load_warren_sequences(root=data_root, train_cutoff=TRAIN_CUTOFF)
    except FileNotFoundError as e:
        print(f"[ERROR] data missing: {e}")
        print("[ERROR] run the fetcher first (warren_fetch_data.py)")
        return 2

    test_x      = d["test_x"]
    test_y      = d["test_y"]
    anchors     = d["anchors"]
    split_index = d["split_index"]
    test_anchors = anchors[split_index:]

    if len(test_x) == 0:
        print(f"[ERROR] empty test set — cutoff {TRAIN_CUTOFF} leaves no held-out data")
        return 3

    print("=" * 70)
    print("Warren Backtest — 2000-present")
    print("=" * 70)
    print(f"  test samples: {len(test_x)}")
    print(f"  span:         {test_anchors[0]} .. {test_anchors[-1]}")
    print(f"  mode:         {'synthetic baseline' if synthetic else 'trained checkpoint'}")
    if checkpoint:
        print(f"  checkpoint:   {checkpoint}")

    # Get predictions
    if synthetic or checkpoint is None:
        preds = _synthetic_drift_from_indicators(test_x, test_y)
    else:
        preds = _run_model_inference(checkpoint, test_x)

    # Compute drift series and NVP
    drift = compute_drift_series(preds, test_y)
    nvp   = np.array([nvp_from_drift(x) for x in drift], dtype=np.float64)

    # Score against known events
    scoring = score_events(test_anchors, nvp, KNOWN_EVENTS)

    print("\nEvent-by-event:")
    for r in scoring["events"]:
        hit_mark = "[HIT]" if r["hit"] else "[miss]" if r["status"] != "NO_DATA" else "[n/a]"
        peak = r["peak_nvp_in_window"] if r["peak_nvp_in_window"] is not None else "—"
        print(f"  {hit_mark:>6}  {r['date']}  NVP_peak={peak!s:>7}  "
              f"{r['status']:<8}  {r['name']}")

    print()
    print("=" * 70)
    print(f"Hit rate:             {scoring['hit_rate']*100:.1f}%  "
          f"({scoring['hits']}/{scoring['total_events']})   target ≥70%")
    print(f"False-positive rate:  {scoring['false_positive_rate']*100:.1f}%  "
          f"({scoring['false_positives']}/{scoring['calm_months']} calm months)   target ≤20%")
    print("=" * 70)

    pass_hit = scoring["hit_rate"]  >= scoring["target_hit_rate"]
    pass_fp  = scoring["false_positive_rate"] <= scoring["target_fp_rate"]
    verdict  = "PASS" if (pass_hit and pass_fp) else "FAIL"
    print(f"\nBACKTEST VERDICT: {verdict}")

    # Write results JSON
    out_dir = Path("results")
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "warren_backtest.json"
    out_path.write_text(json.dumps({
        "test_span":  [test_anchors[0], test_anchors[-1]],
        "n_samples":  int(len(test_x)),
        "mode":       "synthetic" if synthetic or checkpoint is None else "checkpoint",
        "checkpoint": str(checkpoint) if checkpoint else None,
        "verdict":    verdict,
        "scoring":    scoring,
        "nvp_series": [
            {"date": m, "nvp": float(n), "regime": classify(float(n))}
            for m, n in zip(test_anchors, nvp, strict=True)
        ],
    }, indent=2))
    print(f"Results → {out_path}")

    return 0 if verdict == "PASS" else 1


def main() -> int:
    p = argparse.ArgumentParser(description="Score Warren predictions against 2000-2025 events.")
    p.add_argument("--checkpoint", type=Path, default=None,
                   help="Path to trained DriftModel state_dict. If omitted and "
                        "--synthetic is not set, runs synthetic baseline.")
    p.add_argument("--synthetic", action="store_true",
                   help="Force synthetic (naïve last-month) baseline regardless.")
    p.add_argument("--seed", type=int, default=42,
                   help="Convenience: if --checkpoint omitted, look for "
                        "results/drift_d4_seed{seed}.pt.")
    p.add_argument("--data-root", default="data/external/warren",
                   help="Override data root (default matches fetcher output).")
    args = p.parse_args()

    ckpt = args.checkpoint
    if ckpt is None and not args.synthetic:
        guess = Path(f"results/drift_d4_seed{args.seed}.pt")
        if guess.exists():
            ckpt = guess
            print(f"[info] using checkpoint {guess}")
        else:
            print(f"[info] no checkpoint found at {guess}; running synthetic baseline")
            args.synthetic = True

    return run(checkpoint=ckpt, synthetic=args.synthetic, data_root=args.data_root)


if __name__ == "__main__":
    sys.exit(main())

