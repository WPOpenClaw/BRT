#!/usr/bin/env python3
"""
verify_no_contradictions.py — backward contradictions scanner.

Unlike exhaustive forward scanners that start at the axiom and verify
forward, this scanner starts at the NEWEST files and walks backward
in modification-time order until it reaches the stable core — the
orchestrator (gap133), the canonical verifier (verify_brt.py), the
derivation chain doc, and the foundational gap scripts that have
already been audited. The stable core is the trusted anchor; new
files are where contradictions enter.

This mirrors BRT's own "the solution is backwards" pattern. Forward
scans re-derive what is already derived. Backward scans only check
what is new.

Modes:
  --mode commit    scan files staged or changed in the last commit
  --mode full      backward scan from newest until stable core
  --mode file PATH scan one specific file

Checks (v0.1):
  1. Gap-script reference validity — gap_X mentions resolve to files
  2. Canonical numerical values (H₀, Ω_Λ, 1/α, etc.) consistency
  3. Status-claim consistency (DERIVED scripts flagged if obvious
     fitted-parameter keywords appear in code without a status
     downgrade)

Exit codes:
  0 = clean (no contradictions detected)
  1 = contradictions detected
  2 = usage error
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# Local helper: append-only, solace-chained audit log
sys.path.insert(0, str(Path(__file__).resolve().parent))
from integrity_log import log_run  # noqa: E402

# ============================================================
# STABLE CORE — the trusted anchors. Backward scan stops when
# any of these is reached. These files have been audited (by
# Grok's three artefacts, by the orchestrator's quadruple loop,
# or by first-author review) and do not need re-scanning on
# every commit.
# ============================================================

STABLE_CORE = {
    "gap133_orchestrator_double_loop.py",
    "gap199_sl2cfoam_benchmark.py",
    "gap130_orchestrator_statement.py",
    "gap189_null_vertex_chain.py",
    "gap90_gauge_from_schubert.py",
    "gap78_omega_lambda.py",
    "gap102_hubble_constant.py",
    "gap172_alpha_precision.py",
    "gap173_alpha_s_precision.py",
    "gap174_baryon_dm_precision.py",
    "gap177_truth_library.py",
    "verify_brt.py",                 # solace-agent/reference/verify_brt.py
    "BRT_DERIVATION_CHAIN.md",        # docs/
    "SOURCE_OF_TRUTH.md",             # docs/
    "TECHNICAL_SUMMARY.md",           # docs/
}

# === END ===
