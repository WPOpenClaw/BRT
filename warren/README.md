# Warren — self-contained workspace

Train the geometric Market Drift Engine (3.4M bmax line model) on real
historical data. Everything in this folder; nothing outside it.

## Files

| File | Purpose |
|---|---|
| `gap230_financial_drift_engine.py` | Analytical framework (37/37 PASS). Drift thresholds, crash detection, backtest logic. Run first as a sanity check. |
| `warren_fetch_data.py` | Downloads FRED + Stooq public CSVs into `data/external/warren/`. No API keys. |
| `warren_dataloader.py` | CSV → 13-indicator tanh-bounded resonance matrix. Stdlib + numpy only. |
| `bi_model.py` | Shared bmax model definition. |
| `train_drift_engine.py` | Trainer. `--live` reads the fetched CSVs; omit for synthetic fallback. |
| `warren_backtest.py` | Scores trained model against 2000-2025 known crashes. Runs synthetic baseline if no checkpoint. |
| `CLAUDE.md` | Project rules scoped to this folder. |
| `SESSION_PROMPT.md` | Fresh-session seed prompt (paste into Claude's first message). |

## Quickstart

```bash
# 1. Create venv (recommended) and install deps
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2. Sanity check the analytical framework
python gap230_financial_drift_engine.py            # expect 37/37 PASS

# 3. Fetch public data (FRED + Stooq, ~1 MB total)
python warren_fetch_data.py

# 4. Smoke-test the dataloader
python warren_dataloader.py --smoke

# 5. Train one seed (CPU ~30 min on 4080; CUDA ~2 min)
python train_drift_engine.py --live --seed 42

# 6. Train the 4-seed fleet (convergence check)
python train_drift_engine.py --live

# 7. Backtest against 2000-2025 known events
python warren_backtest.py --seed 42           # if checkpoint exists
python warren_backtest.py --synthetic         # baseline (no model needed)
```

Checkpoints land in `results/` relative to this folder.

## Success criteria

- `gap230` prints `37/37 PASS`
- `warren_fetch_data.py` writes `data/external/warren/fred/*.csv` and `data/external/warren/stooq/spx.csv`
- `warren_dataloader.py --smoke` reports aligned months and `|matrix| < 1 ? True`
- `train_drift_engine.py --live --seed 42` trains 168 epochs with **zero NaN**
- Four-seed fleet converges (std of final loss < 0.01)

## What comes next (not in this folder)

- Backtest against 2000-2025 known crashes
- Results paper (`WARREN_V1_RESULTS.md`)
- API endpoint for nullapi.ai
- Publication to the solace chain via the `bi-physics` Claude skill

Those live in the main BRT repo; copy the trained weights back when ready.

## Licence

MIT. © Stu Art 2026. See the main BRT repo for the full stack.
