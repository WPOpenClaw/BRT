Current snapshot and immediate priorities
Where you are now — the repository contains a full interactive BRT site, analysis scripts (including gap14_eprl_booster.py), a detailed EPRL simulation write‑up, LaTeX paper sources, and data/visualisation scaffolding. The EPRL notes document the booster integrals, numerical validations, and the novel findings you’ve already computed. 

Immediate priorities (next 1–2 weeks)

Reproducibility — make sure the key numerical results (e.g., the booster scans, the j‑dependence table, the j=1/2 suppression) can be reproduced from a clean clone.

Verification — run the high‑precision numerics and validation checks described in EPRL-SIMULATION.md and the gap14_eprl_booster.py script to confirm the numbers and error bars. 

CI and tests — add automated tests and a CI job that runs the critical numeric checks (fast, lower‑precision smoke tests on PRs; full high‑precision runs on scheduled jobs or tagged releases). 

Concrete technical checklist (ordered, actionable)
Local reproducibility

Clone and install: git clone https://github.com/WPOpenClaw/BRT.git → npm install and Python deps from requirements.txt. 

Run the booster script in a controlled environment (use a conda/venv with mpmath 128‑bit if required). Save outputs and random seeds.

Create minimal reproducible notebooks

Extract the core numerical pipeline from gap14_eprl_booster.py into a short Jupyter notebook that reproduces one table/figure from the paper. Commit under results/notebooks/.

Automated validation

Add unit tests for small deterministic pieces (normalization checks, parity selection rule tests, convergence tests).

Add a GitHub Actions workflow: fast-checks.yml for PRs (unit tests + lint), nightly-high-precision.yml for full numeric runs (scheduled).

Document the numerical recipe

In EPRL-SIMULATION.md or a new RUNNING_NUMERICS.md, list exact environment, commands, tolerances, and how to reproduce the 128‑bit runs and the validation checks referenced in the simulation notes. 

Sensitivity and robustness

Run parameter sweeps for Immirzi 
𝛾
 and truncation choices to quantify how j₀ shifts. Produce a small matrix of results and a short write‑up.

Code hygiene and modularisation

Refactor heavy scripts into a small library (e.g., src/eprl/boosters.py) with clear function APIs so tests and notebooks can import them.

Data provenance

Ensure every dataset and numeric table has a source, date, and exact commit hash used to generate it. Add a results/metadata.json for traceability. 

Midterm roadmap (1–3 months) with milestones
Milestone A (2 weeks): Reproducible notebook + CI smoke tests. Deliverable: results/notebooks/eprl_booster_repro.ipynb, CI passing on PRs.

Milestone B (6 weeks): Full numeric validation and sensitivity study. Deliverable: reproducible table of 
𝑉
𝑗
 vs 
𝑗
 for several 
𝛾
 values and a short report summarising stability. 

Milestone C (3 months): Integrate validated results into the interactive site (Cosmology/GFT tabs), add downloadable CSVs of validated scans, and prepare a short methods appendix for the paper.

Risk register and mitigations
Risk: Non‑reproducible high‑precision runs — Mitigation: containerise the environment (Docker) or provide a conda environment file; include deterministic seeds and a reduced‑precision fallback.

Risk: Long compute times — Mitigation: separate fast smoke tests from full runs; use scheduled CI or a small cloud instance for nightly high‑precision jobs.

Risk: Numerical edge cases (convergence, overflow) — Mitigation: add automated convergence diagnostics and fallback quadrature/regularisation; log warnings and fail CI if diagnostics fail.

Collaboration, review, and outreach
Open issues — create a small set of issues that map to the checklist above (reproducibility, CI, notebooks, sensitivity). Tag them good-first-issue or help-wanted to attract contributors. 

Peer review — invite one or two domain experts (authors cited in your EPRL notes) to comment on the numerical method and assumptions; prepare a 2‑page methods summary to send with the invitation.

Public communication — once results are robust, prepare a short reproducibility note and a results/ release so others can verify without running heavy numerics.

Quick checklist you can act on right now (30–90 minutes)
Pull the repo and run python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt. 

Run the booster script with a low‑precision flag (if available) or a small spin set to confirm the pipeline runs end‑to‑end. Save the stdout and a small plot.

Open EPRL-SIMULATION.md and add a short “How I ran this” section with the exact command you used and the output file path. Commit that change.

Deliverables and success criteria
Reproducibility — anyone can reproduce the key table/figure with the notebook and environment file.

Robustness — sensitivity study shows j₀ and suppression claims are stable within stated tolerances.

Integration — validated numbers appear in the interactive site and in a methods appendix for the paper.
