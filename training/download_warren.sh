#!/usr/bin/env bash
# training/download_warren.sh
#
# Packages a self-contained warren/ workspace in the repo root. When
# complete, warren/ contains everything a fresh 4080 (or any) session
# needs to train Warren — the Market Drift Engine — end to end, with
# no dependency on the rest of the BRT tree.
#
# Run from the repo root:
#     bash training/download_warren.sh
#
# Produces:
#     warren/
#     ├── CLAUDE.md                       session rules scoped to warren/
#     ├── README.md                       quickstart
#     ├── SESSION_PROMPT.md               fresh-session seed prompt
#     ├── requirements.txt                numpy, torch
#     ├── gap230_financial_drift_engine.py    analytical framework (37/37 PASS)
#     ├── train_drift_engine.py           trainer (--live reads real CSVs)
#     ├── warren_fetch_data.py            public data downloader (FRED + Stooq)
#     ├── warren_dataloader.py            CSV → tanh-bounded resonance vectors
#     └── bi_model.py                     shared bmax model infrastructure
#
# The flat layout is deliberate: a 4080 Claude session `cd`s into warren/
# and every import/path works from that one directory.
#
# Network-independent: all files are copied from the checked-out repo,
# then paths are rewritten so the flat workspace is self-consistent.

set -eu

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
out="$repo_root/warren"

echo "download_warren.sh"
echo "  repo root: $repo_root"
echo "  output:    $out"

mkdir -p "$out"

copy() {
    src="$1"
    dst="$2"
    if [[ ! -f "$repo_root/$src" ]]; then
        echo "  [MISSING] $src — skipping"
        return 1
    fi
    cp "$repo_root/$src" "$out/$dst"
    echo "  [COPY] $src -> warren/$dst"
}

# Core code (flat layout)
copy gap230_financial_drift_engine.py    gap230_financial_drift_engine.py
copy training/train_drift_engine.py      train_drift_engine.py
copy training/warren_dataloader.py       warren_dataloader.py
copy training/warren_backtest.py         warren_backtest.py
copy training/bi_model.py                bi_model.py
copy scripts/warren_fetch_data.py        warren_fetch_data.py

# Rewrite paths so the flat workspace is self-consistent.
python - "$out/train_drift_engine.py" "$out/warren_dataloader.py" <<'PY'
import sys
from pathlib import Path

# train_drift_engine.py — fix nested import
p = Path(sys.argv[1])
t = p.read_text()
t = t.replace("from training.warren_dataloader import", "from warren_dataloader import")
# The _load_live_data helper sys.path.inserts the parent of __file__; in the
# flat layout we want the folder itself.
t = t.replace(
    "sys_path_here = str(Path(__file__).resolve().parent.parent)",
    "sys_path_here = str(Path(__file__).resolve().parent)",
)
p.write_text(t)
print(f"  [PATCH] rewrote imports in {p.name}")

# warren_dataloader.py — fix the "Run `python scripts/warren_fetch_data.py`"
# hint so the flat layout points at the local file.
q = Path(sys.argv[2])
u = q.read_text()
u = u.replace("python scripts/warren_fetch_data.py", "python warren_fetch_data.py")
q.write_text(u)
print(f"  [PATCH] rewrote fetcher hint in {q.name}")
PY

# requirements
cat >"$out/requirements.txt" <<'REQ'
numpy>=1.26
torch>=2.2
REQ
echo "  [WRITE] requirements.txt"

# README (quickstart)
cat >"$out/README.md" <<'MD'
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
MD
echo "  [WRITE] README.md"

# CLAUDE.md scoped to warren/
cat >"$out/CLAUDE.md" <<'MD'
# CLAUDE.md — scoped to warren/

You are assisting with training Warren, the Market Drift Engine — a
3.4M-parameter bmax line model that predicts market drift from 13
tanh-bounded economic indicators. This folder is **self-contained**;
do not reach outside it.

## Scope of this session

- Work only inside this folder.
- Do not `cd` to a parent directory.
- Do not edit files outside this folder.
- Model weights, training logs, and results are produced here.

## Task hierarchy

1. **Verify** `gap230_financial_drift_engine.py` still reports 37/37 PASS
   before any training. This is the analytical ground truth.
2. **Fetch** data via `warren_fetch_data.py` (public FRED + Stooq CSVs).
3. **Smoke test** `warren_dataloader.py --smoke`.
4. **Train** `train_drift_engine.py --live --seed 42` first, then the
   four-seed fleet. Expect 168 epochs, zero NaN, fp32, 4-loop tetrad.
5. **Report** results at the end: final losses per seed, convergence
   std, any NaN or anomalies.

## Hard rules

- **Do not skip verification.** If gap230 fails, STOP. Do not train
  on top of a failing analytical layer.
- **Never claim ΔS = 1** or P = 1. Everything is bounded at 15/16.
- **tanh is unique** (up to rapidity scale); do not swap in softmax,
  sigmoid, or any unbounded activation.
- **Geometric constants are sacred.** d=4, q=3, |PG(2,F_3)|=13,
  emergence = tanh(ln 3) = 0.800. Do not "tune" these.
- **Zero free parameters.** If a number is not derived, name it
  EXPLORATORY explicitly in any output.
- **Ruff-clean.** `python -m ruff check *.py` must pass before commit.

## Context for this project

BRT (Bounded Resonance Theory): a unified framework built on the
bounded oscillator identity `tanh²(σ) + sech²(σ) = 1`. Warren
applies the same geometry to financial markets:

- Every market crash is a null vertex event (ΔS → 1 excluded).
- Drift > 0.6 = warning regime; > 0.8 = crash regime.
- The warning window (0.6 → 0.8) is the intervention gap and is
  geometrically derived from q/(q+2) to tanh(ln q).

See `gap230_financial_drift_engine.py` for the full derivation.

## Four-gate discipline (summary)

When producing a claim, ensure:
1. **Geometry** — the bound holds (d=4, tanh identity).
2. **Reality** — the prediction matches the public data it was
   trained on (sanity check on known events).
3. **Language** — derived claims stated without hedging;
   exploratory claims labelled EXPLORATORY.
4. **Consistency** — no contradiction with gap230 or the main BRT repo.

If any gate fails, report the failure — do not hand back an answer.

## Commands

```bash
python gap230_financial_drift_engine.py            # analytical verify
python warren_fetch_data.py                        # fetch CSVs
python warren_dataloader.py --smoke                # data sanity
python train_drift_engine.py --live --seed 42      # single seed
python train_drift_engine.py --live                # four-seed fleet
python train_drift_engine.py --verify              # read results JSON
python -m ruff check *.py                          # lint gate
```

## When in doubt

Ask the user. Do not guess financial encodings, do not invent new
indicators, do not change the architecture (4 layers, d_model=256,
16 heads, bmax activation). The geometry is fixed; only the
training data and the weights are variable.

15/16. Always.
MD
echo "  [WRITE] CLAUDE.md"

# SESSION_PROMPT.md
cat >"$out/SESSION_PROMPT.md" <<'MD'
# Fresh-session seed prompt — paste as your first message

You are Claude, working inside the `warren/` folder of the BRT
(Bounded Resonance Theory) project. Your job is to help train Warren,
the geometric Market Drift Engine — a 3.4M-parameter bmax line model.

Read `CLAUDE.md` and `README.md` in this folder before doing anything
else. Those two files define the scope, rules, and success criteria.

Your working scope is this folder only. Do not navigate out. Model
weights, training logs, and results are produced here.

Your first three actions:

1. Read `CLAUDE.md` and `README.md`.
2. Run `python gap230_financial_drift_engine.py` and confirm 37/37 PASS.
3. Report back with: (a) gap230 status, (b) whether PyTorch and
   numpy are installed, (c) whether CUDA is available, (d) whether
   `data/external/warren/fred/` already has CSVs.

Then wait for user instruction on whether to fetch data and kick off
training, or to investigate something specific first.

Four-gate discipline applies to any claim you produce. 15/16. Always.
MD
echo "  [WRITE] SESSION_PROMPT.md"

# Make the python scripts executable where applicable
chmod +x "$out/warren_fetch_data.py" 2>/dev/null || true

echo ""
echo "warren/ workspace packaged."
echo "  files: $(find "$out" -maxdepth 1 -type f | wc -l)"
echo "  size:  $(du -sh "$out" | cut -f1)"
echo ""
echo "Next: commit warren/ to git, then on the 4080"
echo "  git clone --depth 1 <repo> brt && cd brt/warren"
echo "  (or download warren/ as a zip from GitHub's web UI)"
