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
