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
