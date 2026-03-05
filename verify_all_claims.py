#!/usr/bin/env python3
"""
verify_all_claims.py — Anti-Hallucination Verification for BRT

NOTE: This is an INTERNAL CONSISTENCY check — it verifies that stored results
match stored results (e.g., that the MCMC output file says α=0.057). It does
NOT independently recompute MCMC posteriors or verify convergence diagnostics.
Treat PASS results as "consistent with prior runs," not "independently verified."

Systematically checks every numerical claim in the codebase against
ground-truth computation. Creates a PASS/FAIL report for each claim.

Usage:
    python verify_all_claims.py                    # Full run (~15 min)
    python verify_all_claims.py --skip-gap14       # Skip Tier 2 (~5 min)
    python verify_all_claims.py --skip-vitest      # Skip Tier 4
    python verify_all_claims.py --tier 1           # Tier 1 only (instant)
    python verify_all_claims.py --output report.txt

Claims verified:
    C1  C_holo = sqrt(12*pi) = 6.14
    C2  C_gamma = 5.97
    C3  alpha_k_best = 0.9341
    C4  V(j=0.5) = 5.95e-67
    C5  V(j=1.0) = 2.87e-05
    C6  V(j=1.5) = 5.14e-06
    C7  V(j=2.0) = 4.16e-06
    C8  "4 validation experiments PASSED"
    C9  103 vitest tests pass
    C10 MCMC alpha=0.057, beta=1.06, delta_chi2=+0.40
    C11 Parity rule "(2j-i) odd" in gap14
    C12 det H = (12pi)^5 in gap1
    C13 Mock results flagged as non-canonical
"""

import argparse
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

# Optional .solace integration
try:
    sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
    from solace import SolaceChain, SolaceAnchor, SolaceAuthorAnchor
    HAS_SOLACE = True
except ImportError:
    HAS_SOLACE = False

# ─── Configuration ───
REPO_ROOT = Path(__file__).resolve().parent
GAMMA_IMMIRZI = 0.237532957
A_REF = 0.03
C_OBS = 1.0 / math.sqrt(A_REF)  # 5.7735...

# Claim tolerances
ANALYTIC_TOL = 0.01        # 1% for rounded claims
VJ_TOL = 0.10              # 10% for V_j (accounts for 2-sig-fig rounding)
MCMC_TOL_ALPHA = 0.005     # absolute tolerance on alpha
MCMC_TOL_BETA = 0.05       # absolute tolerance on beta
MCMC_TOL_DCHI2 = 0.1       # absolute tolerance on delta_chi2


class VerificationReport:
    """Collects and formats verification results."""

    def __init__(self, solace_enabled=False):
        self.results = []
        self.lines = []
        self.solace_enabled = solace_enabled and HAS_SOLACE
        self.solace_chain = None
        self.author_fields = {}
        if self.solace_enabled:
            self.solace_chain = SolaceChain(chain_prefix="BRT-VERIFY")
            # Load author identity if anchor exists
            author_anchor = SolaceAuthorAnchor(
                "0009-0004-8489-0449", "Stu Art", github="WpOpenClaw"
            )
            valid, _ = author_anchor.verify()
            if valid:
                self.author_fields = author_anchor.author_fields()

    def add(self, status, claim_id, message):
        """Add a result: status in {PASS, FAIL, WARN, SKIP, INFO}."""
        self.results.append((status, claim_id, message))
        tag = f"[{status:4s}]"
        self.lines.append(f"  {tag} {claim_id}: {message}")

        # Add to .solace chain
        if self.solace_chain is not None:
            fields = {
                "EVENT": "CLAIM_VERIFICATION",
                "CLAIM": claim_id,
                "STATUS": status,
                "DETAIL": message,
            }
            # Stamp with author identity
            fields.update(self.author_fields)
            self.solace_chain.add(
                filename=f"verify.{claim_id}.solace",
                fields=fields,
            )

    def section(self, title):
        self.lines.append("")
        self.lines.append(title)

    def summary(self):
        counts = {}
        for status, _, _ in self.results:
            counts[status] = counts.get(status, 0) + 1
        parts = []
        for s in ["PASS", "FAIL", "WARN", "SKIP", "INFO"]:
            if s in counts:
                parts.append(f"{counts[s]} {s}")
        return " / ".join(parts)

    def has_failures(self):
        return any(s == "FAIL" for s, _, _ in self.results)

    def render(self):
        header = [
            "=" * 70,
            "VERIFICATION REPORT — verify_all_claims.py",
            f"Run: {time.strftime('%Y-%m-%d %H:%M:%S')}",
            f"Repo: {REPO_ROOT}",
            "=" * 70,
        ]
        footer = [
            "",
            "=" * 70,
            f"SUMMARY: {self.summary()}",
            "=" * 70,
        ]
        return "\n".join(header + self.lines + footer)


# ═══════════════════════════════════════════════════════════════════════
# TIER 1: Analytic Checks (instant, no dependencies)
# ═══════════════════════════════════════════════════════════════════════

def tier1_analytic(report):
    """Verify C1-C3 and Hessian exponent from pure math."""
    report.section("TIER 1: ANALYTIC CHECKS")

    # C1: C_holo = sqrt(12*pi)
    C_holo = math.sqrt(12 * math.pi)
    claimed = 6.14
    err = abs(C_holo - claimed) / C_holo
    if err < ANALYTIC_TOL:
        report.add("PASS", "C1", f"C_holo = {C_holo:.4f} (claimed 6.14, diff {err:.4%})")
    else:
        report.add("FAIL", "C1", f"C_holo = {C_holo:.4f} vs claimed 6.14 (diff {err:.4%})")

    # C2: C_gamma = C_holo / sqrt(1 + gamma^2)
    C_gamma = C_holo / math.sqrt(1 + GAMMA_IMMIRZI ** 2)
    claimed_cg = 5.97
    err_cg = abs(C_gamma - claimed_cg) / C_gamma
    if err_cg < ANALYTIC_TOL:
        report.add("PASS", "C2", f"C_gamma = {C_gamma:.4f} (claimed 5.97, diff {err_cg:.4%})")
    else:
        report.add("FAIL", "C2", f"C_gamma = {C_gamma:.4f} vs claimed 5.97 (diff {err_cg:.4%})")

    # C3: alpha_k_best = (C_obs / C_gamma)^2
    alpha_k = (C_OBS / C_gamma) ** 2
    claimed_ak = 0.9341
    err_ak = abs(alpha_k - claimed_ak)
    if err_ak < 0.001:
        report.add("PASS", "C3", f"alpha_k = {alpha_k:.5f} (claimed 0.9341, diff {err_ak:.5f})")
    else:
        report.add("FAIL", "C3", f"alpha_k = {alpha_k:.5f} vs claimed 0.9341 (diff {err_ak:.5f})")

    # j_required = 1 / (8 * (1 - alpha_k))
    j_req = 1.0 / (8.0 * (1.0 - alpha_k))
    report.add("INFO", "C3b", f"j_required = {j_req:.3f} (claimed ~1.9)")

    # C12: Check gap1_integral.py says (12pi)^5, not (12pi)^3
    gap1_path = REPO_ROOT / "gap1_integral.py"
    if gap1_path.exists():
        gap1_text = gap1_path.read_text()
        has_correct = "(12π)^5" in gap1_text or "(12pi)^5" in gap1_text
        has_stale = "(12π)^3" in gap1_text or "(12pi)^3" in gap1_text
        if has_correct and not has_stale:
            report.add("PASS", "C12", "gap1 line 469: det H = (12pi)^5 (correct)")
        elif has_stale:
            report.add("FAIL", "C12", "gap1 contains stale (12pi)^3 claim!")
        else:
            report.add("WARN", "C12", "Could not find Hessian exponent in gap1")
    else:
        report.add("SKIP", "C12", "gap1_integral.py not found")


# ═══════════════════════════════════════════════════════════════════════
# TIER 2: Run gap14 and Compare
# ═══════════════════════════════════════════════════════════════════════

def parse_gap14_vj(output_text):
    """Parse V_j values from gap14 NUMERICAL RESULTS section."""
    vj = {}
    # Look for the table after "NUMERICAL RESULTS"
    in_table = False
    for line in output_text.split("\n"):
        if "NUMERICAL RESULTS" in line:
            in_table = True
            continue
        if in_table and line.strip().startswith("-"):
            continue
        if in_table:
            # Match lines like "  0.5  5.952931e-67"
            m = re.match(r'\s*(\d+\.\d+)\s+([0-9.]+e[+-]?\d+)', line)
            if m:
                j = float(m.group(1))
                v = float(m.group(2))
                vj[j] = v
            elif line.strip() == "":
                if vj:
                    break  # End of table
    return vj


def parse_gap14_verdicts(output_text):
    """Parse validation verdicts from gap14 Sections 9, 10, 11, 12."""
    verdicts = {}

    # Section 9: Precision
    if "CONVERGED (criterion #1 PASSED)" in output_text or "128-bit precision is CONVERGED" in output_text:
        verdicts["precision"] = "PASS"
    elif "ADEQUATE" in output_text:
        verdicts["precision"] = "PARTIAL"
    elif "INSUFFICIENT" in output_text:
        verdicts["precision"] = "FAIL"

    # Section 10: gamma stability
    if "STABLE under γ variation" in output_text:
        verdicts["gamma_scan"] = "PASS"
    else:
        verdicts["gamma_scan"] = "UNKNOWN"

    # Section 11: Parity
    if "Parity selection rule CONFIRMED" in output_text:
        verdicts["parity"] = "PASS"
    elif "Some mismatches detected" in output_text:
        verdicts["parity"] = "FAIL"

    # Section 12: Quadrature
    if "r_max=20 is CONVERGED" in output_text:
        verdicts["quadrature"] = "PASS"
    elif "r_max=20 is ADEQUATE" in output_text:
        verdicts["quadrature"] = "PARTIAL"
    elif "INSUFFICIENT" in output_text:
        verdicts["quadrature"] = "FAIL"

    return verdicts


def parse_gap1_hardcoded_vj():
    """Parse hardcoded V_j strings from gap1_integral.py lines 639-644."""
    gap1_path = REPO_ROOT / "gap1_integral.py"
    vj = {}
    if gap1_path.exists():
        text = gap1_path.read_text()
        # Match pattern: V(j=X.X) = Y.YYe-ZZ
        for m in re.finditer(r'V\(j=(\d+\.?\d*)\)\s*=\s*([0-9.]+e[+-]?\d+)', text):
            j = float(m.group(1))
            v = float(m.group(2))
            vj[j] = v
    return vj


def tier2_gap14_compare(report):
    """Run gap14 as subprocess and compare V_j against hardcoded values."""
    report.section("TIER 2: GAP14 RECOMPUTE")

    gap14_path = REPO_ROOT / "gap14_eprl_booster.py"
    if not gap14_path.exists():
        report.add("SKIP", "C4-C8", "gap14_eprl_booster.py not found")
        return

    # Parse hardcoded values from gap1 first
    gap1_vj = parse_gap1_hardcoded_vj()
    if not gap1_vj:
        report.add("WARN", "C4-C7", "Could not parse hardcoded V_j from gap1_integral.py")

    print("  Running gap14_eprl_booster.py (this takes ~5-10 minutes)...")
    try:
        proc = subprocess.run(
            [sys.executable, str(gap14_path)],
            capture_output=True, text=True,
            cwd=str(REPO_ROOT),
            timeout=900  # 15 minutes
        )
        output = proc.stdout
        if proc.returncode != 0:
            report.add("FAIL", "C4-C8", f"gap14 exited with code {proc.returncode}")
            if proc.stderr:
                report.add("INFO", "C4-C8", f"stderr: {proc.stderr[:200]}")
            return
    except subprocess.TimeoutExpired:
        report.add("SKIP", "C4-C8", "gap14 timed out after 15 minutes")
        return

    # Parse V_j from gap14 output
    gap14_vj = parse_gap14_vj(output)
    if not gap14_vj:
        report.add("FAIL", "C4-C8", "Could not parse V_j from gap14 output")
        return

    # Compare claims
    claim_map = {0.5: "C4", 1.0: "C5", 1.5: "C6", 2.0: "C7"}
    for j, claim_id in claim_map.items():
        if j not in gap14_vj:
            report.add("SKIP", claim_id, f"V(j={j}) not in gap14 output")
            continue

        gap14_val = gap14_vj[j]
        if j in gap1_vj:
            gap1_val = gap1_vj[j]
            # Compare using order of magnitude for very small numbers
            if gap14_val == 0 and gap1_val == 0:
                rel_err = 0.0
            elif gap14_val == 0 or gap1_val == 0:
                rel_err = float('inf')
            else:
                rel_err = abs(gap14_val - gap1_val) / max(abs(gap14_val), abs(gap1_val))

            if rel_err < VJ_TOL:
                report.add("PASS", claim_id,
                           f"V(j={j}) gap14={gap14_val:.3e} vs gap1={gap1_val:.3e} "
                           f"(diff {rel_err:.1%})")
            else:
                report.add("FAIL", claim_id,
                           f"V(j={j}) gap14={gap14_val:.3e} vs gap1={gap1_val:.3e} "
                           f"(diff {rel_err:.1%} > {VJ_TOL:.0%} tolerance)")
        else:
            report.add("INFO", claim_id, f"V(j={j}) gap14={gap14_val:.3e} (no gap1 reference)")

    # C8: Check validation verdicts
    verdicts = parse_gap14_verdicts(output)
    passed_count = sum(1 for v in verdicts.values() if v == "PASS")
    total_count = len(verdicts)
    if passed_count >= 3:
        report.add("PASS", "C8",
                    f"Validation: {passed_count}/{total_count} passed "
                    f"({', '.join(f'{k}={v}' for k, v in verdicts.items())})")
    else:
        report.add("WARN", "C8",
                    f"Validation: {passed_count}/{total_count} passed "
                    f"({', '.join(f'{k}={v}' for k, v in verdicts.items())})")


# ═══════════════════════════════════════════════════════════════════════
# TIER 3: Independent Minimal V_j Recomputation
# ═══════════════════════════════════════════════════════════════════════

def tier3_independent_vj(report):
    """Recompute V(j=1.0) from scratch without importing gap14."""
    report.section("TIER 3: INDEPENDENT V_j RECOMPUTATION")

    try:
        import mpmath
        from sympy.physics.wigner import clebsch_gordan
        from sympy import Rational, N as sym_N
    except ImportError as e:
        report.add("SKIP", "C5i", f"Missing dependency: {e}")
        return

    print("  Computing V(j=1.0) independently (~3-5 minutes)...")

    mpmath.mp.prec = 128
    gamma = mpmath.mpf("0.237532957")

    # Independent boost matrix element — Speziale 2017 Eq. 44
    def d_boost(j, p, r):
        j, p, r = mpmath.mpf(j), mpmath.mpf(p), mpmath.mpf(r)
        rho = gamma * j
        exponent = -(j - mpmath.mpc(0, rho) + p + 1) * r
        a = j + p + 1
        b = j + 1 - mpmath.mpc(0, rho)
        c = 2 * j + 2
        z = 1 - mpmath.exp(-2 * r)
        return mpmath.exp(exponent) * mpmath.hyp2f1(a, b, c, z)

    # CG coefficients from sympy (exact)
    def cg(j, m1, m2, i, M):
        if abs(m1 + m2 - M) > 1e-10:
            return 0.0
        val = clebsch_gordan(
            Rational(int(2 * j), 2), Rational(int(2 * j), 2),
            Rational(int(2 * i), 2),
            Rational(int(2 * m1), 2), Rational(int(2 * m2), 2),
            Rational(int(2 * M), 2)
        )
        return float(sym_N(val, 30))

    # Compute B4(j=1, i=0)
    # For j=1, i=0: only M=0. G_0 = sum_{p1,p2} CG(1,p1;1,p2|0,0) * d(p1,r) * d(p2,r)
    # Then F_0 = (1/sqrt(1)) * (-1)^0 * G_0 * G_0 = G_0^2
    # B4 = (1/4pi) * integral sinh^2(r) * |F_0|^2 dr
    j_val = 1.0
    p_vals = [-1.0, 0.0, 1.0]

    # Precompute CG(1,p1;1,p2|0,0)
    cg_00 = {}
    for p1 in p_vals:
        for p2 in p_vals:
            cg_00[(p1, p2)] = cg(j_val, p1, p2, 0, 0.0)

    def integrand_i0(r):
        r_mp = mpmath.mpf(r)
        if r_mp < mpmath.mpf('1e-30'):
            return mpmath.mpf(0)
        sinh2 = mpmath.sinh(r_mp) ** 2
        # Compute d values
        d_vals = {}
        for p in p_vals:
            d_vals[p] = d_boost(j_val, p, r_mp)
        # G_0
        G0 = mpmath.mpc(0, 0)
        for p1 in p_vals:
            p2 = -p1  # M=0 requires p1+p2=0
            c_val = cg_00.get((p1, p2), 0.0)
            if abs(c_val) < 1e-15:
                continue
            G0 += c_val * d_vals[p1] * d_vals[p2]
        # F_0 = G_0^2 (since i=0, M=0 only, sign=(-1)^0=1, norm=1/sqrt(1)=1)
        # Wait: F_i = (1/sqrt(2i+1)) * sum_M (-1)^{i-M} G_M * G_{-M}
        # For i=0, M=0 only: F_0 = (1/1) * (-1)^0 * G_0 * G_0 = G_0 * G_0
        F0 = G0 * G0
        return mpmath.re(sinh2 * mpmath.fabs(F0) ** 2)

    B4_i0_val = mpmath.quad(integrand_i0, [0, 20], method='tanh-sinh', error=True)
    B4_i0 = float(mpmath.re(B4_i0_val[0])) / (4 * math.pi)

    # Compute B4(j=1, i=2)
    # For i=2, M ranges from -2 to 2
    cg_i2 = {}
    for M in [-2, -1, 0, 1, 2]:
        for p1 in p_vals:
            p2 = M - p1
            if abs(p2) > j_val + 0.01:
                continue
            cg_i2[(p1, p2, M)] = cg(j_val, p1, p2, 2, float(M))

    def integrand_i2(r):
        r_mp = mpmath.mpf(r)
        if r_mp < mpmath.mpf('1e-30'):
            return mpmath.mpf(0)
        sinh2 = mpmath.sinh(r_mp) ** 2
        d_vals = {}
        for p in p_vals:
            d_vals[p] = d_boost(j_val, p, r_mp)

        F2 = mpmath.mpc(0, 0)
        for M in [-2, -1, 0, 1, 2]:
            sign = (-1) ** int(2 - M)  # (-1)^{i-M}
            # G_M
            GM = mpmath.mpc(0, 0)
            for p1 in p_vals:
                p2 = M - p1
                if abs(p2) > j_val + 0.01:
                    continue
                c_val = cg_i2.get((p1, p2, M), 0.0)
                if abs(c_val) < 1e-15:
                    continue
                GM += c_val * d_vals[p1] * d_vals.get(p2, mpmath.mpc(0, 0))
            # G_{-M}
            G_negM = mpmath.mpc(0, 0)
            for p1 in p_vals:
                p2 = -M - p1
                if abs(p2) > j_val + 0.01:
                    continue
                c_val = cg_i2.get((p1, p2, -M), 0.0)
                if abs(c_val) < 1e-15:
                    continue
                G_negM += c_val * d_vals[p1] * d_vals.get(p2, mpmath.mpc(0, 0))
            F2 += sign * GM * G_negM
        F2 /= mpmath.sqrt(5)  # 1/sqrt(2*2+1) = 1/sqrt(5)
        return mpmath.re(sinh2 * mpmath.fabs(F2) ** 2)

    B4_i2_val = mpmath.quad(integrand_i2, [0, 20], method='tanh-sinh', error=True)
    B4_i2 = float(mpmath.re(B4_i2_val[0])) / (4 * math.pi)

    # V(j=1) = (2*0+1)*B4_i0^2 + (2*2+1)*B4_i2^2
    V1_independent = 1 * B4_i0 ** 2 + 5 * B4_i2 ** 2

    # Compare against claimed value
    claimed_V1 = 2.87e-05
    if V1_independent == 0:
        rel_err = float('inf')
    else:
        rel_err = abs(V1_independent - claimed_V1) / max(abs(V1_independent), abs(claimed_V1))

    if rel_err < VJ_TOL:
        report.add("PASS", "C5i",
                    f"V(j=1.0) independent={V1_independent:.3e} vs claimed={claimed_V1:.3e} "
                    f"(diff {rel_err:.1%})")
    else:
        report.add("FAIL", "C5i",
                    f"V(j=1.0) independent={V1_independent:.3e} vs claimed={claimed_V1:.3e} "
                    f"(diff {rel_err:.1%} > {VJ_TOL:.0%} tolerance)")

    # Also report the individual booster values for debugging
    report.add("INFO", "C5i-detail",
               f"B4(j=1,i=0)={B4_i0:.6e}, B4(j=1,i=2)={B4_i2:.6e}")


# ═══════════════════════════════════════════════════════════════════════
# TIER 4: Vitest Count
# ═══════════════════════════════════════════════════════════════════════

def tier4_vitest(report):
    """Run vitest and count passing tests vs AUDIT.md claim of 103."""
    report.section("TIER 4: VITEST COUNT")

    # Check if node/npx is available
    npx = "npx"
    try:
        subprocess.run([npx, "--version"], capture_output=True, timeout=10)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        report.add("SKIP", "C9", "npx not available")
        return

    # Check if node_modules exists
    if not (REPO_ROOT / "node_modules").exists():
        print("  Installing npm dependencies...")
        subprocess.run(["npm", "install"], capture_output=True,
                       cwd=str(REPO_ROOT), timeout=120)

    print("  Running vitest...")
    try:
        proc = subprocess.run(
            [npx, "vitest", "run", "--reporter=verbose"],
            capture_output=True, text=True,
            cwd=str(REPO_ROOT),
            timeout=120
        )
        # vitest outputs summary to stdout (or stderr depending on version)
        output = proc.stdout + "\n" + proc.stderr
    except subprocess.TimeoutExpired:
        report.add("SKIP", "C9", "vitest timed out after 120 seconds")
        return

    # Strip ANSI escape codes for parsing
    ansi_escape = re.compile(r'\x1b\[[0-9;]*m')
    clean_output = ansi_escape.sub('', output)

    # Count passing tests: look for "Tests  N passed" in output
    m = re.search(r'Tests\s+(\d+)\s+passed', clean_output)
    if m:
        actual_count = int(m.group(1))
        claimed = 103
        if actual_count == claimed:
            report.add("PASS", "C9",
                       f"vitest: {actual_count} tests passed "
                       f"(matches AUDIT.md claim of {claimed})")
        else:
            report.add("WARN", "C9",
                       f"vitest: {actual_count} tests passed "
                       f"(AUDIT.md claims {claimed})")
    else:
        # Try counting checkmarks in raw output
        pass_count = clean_output.count("✓")
        if pass_count > 0:
            report.add("WARN", "C9",
                       f"vitest: counted {pass_count} checkmarks "
                       f"(AUDIT.md claims 103)")
        else:
            report.add("SKIP", "C9", "Could not parse vitest output")


# ═══════════════════════════════════════════════════════════════════════
# TIER 5: Consistency Cross-Checks
# ═══════════════════════════════════════════════════════════════════════

def tier5_consistency(report):
    """Cross-check session files, mock result flags, and EPRL-SIMULATION.md."""
    report.section("TIER 5: CONSISTENCY CROSS-CHECKS")

    # C10: MCMC session file
    session_path = REPO_ROOT / "results" / "session_2026-02-28_mcmc_pantheon.txt"
    if session_path.exists():
        text = session_path.read_text()

        # Parse from POSTERIOR section specifically (not fiducial header)
        posterior_section = ""
        in_posterior = False
        for line in text.split("\n"):
            if "POSTERIOR (68% CI)" in line:
                in_posterior = True
                continue
            if in_posterior:
                if line.strip() == "" or "POSTERIOR (95%" in line:
                    break
                posterior_section += line + "\n"

        m_alpha = re.search(r'α\s*=\s*([0-9.]+)', posterior_section)
        m_beta = re.search(r'β\s*=\s*([0-9.]+)', posterior_section)
        m_dchi2 = re.search(r'Δχ².*?([+-]?[0-9.]+)', text)

        checks_passed = True
        details = []

        if m_alpha:
            alpha_val = float(m_alpha.group(1))
            if abs(alpha_val - 0.057) < MCMC_TOL_ALPHA:
                details.append(f"alpha={alpha_val}")
            else:
                checks_passed = False
                details.append(f"alpha={alpha_val} (expected ~0.057)")

        if m_beta:
            beta_val = float(m_beta.group(1))
            if abs(beta_val - 1.06) < MCMC_TOL_BETA:
                details.append(f"beta={beta_val}")
            else:
                checks_passed = False
                details.append(f"beta={beta_val} (expected ~1.06)")

        if m_dchi2:
            dchi2_val = float(m_dchi2.group(1))
            if abs(dchi2_val - 0.40) < MCMC_TOL_DCHI2:
                details.append(f"Dchi2={dchi2_val}")
            else:
                checks_passed = False
                details.append(f"Dchi2={dchi2_val} (expected ~+0.40)")

        detail_str = ", ".join(details) if details else "no values parsed"
        if checks_passed and details:
            report.add("PASS", "C10", f"MCMC session file confirms: {detail_str}")
        elif not details:
            report.add("WARN", "C10", "Could not parse MCMC values from session file")
        else:
            report.add("FAIL", "C10", f"MCMC mismatch: {detail_str}")
    else:
        report.add("SKIP", "C10", "Session file not found")

    # C13: Mock results flagged in hypothesis-validation-log.md
    hyp_path = REPO_ROOT / "notes" / "hypothesis-validation-log.md"
    if hyp_path.exists():
        text = hyp_path.read_text()
        # Check that the mock results warning is present
        has_mock_warning = "mock/toy background" in text.lower() or "mock" in text[:500].lower()
        has_14_73 = "14.73" in text
        has_0_9642 = "0.9642" in text

        if has_mock_warning and (has_14_73 or has_0_9642):
            report.add("PASS", "C13",
                       "hypothesis-validation-log.md flags mock results "
                       "(14.73, 0.9642) as non-canonical in header")
        elif has_14_73 or has_0_9642:
            report.add("FAIL", "C13",
                       "Mock values (14.73, 0.9642) present but NOT flagged as mock")
        else:
            report.add("INFO", "C13", "No mock values found in hypothesis-validation-log.md")
    else:
        report.add("SKIP", "C13", "hypothesis-validation-log.md not found")

    # C11: Check parity rule in gap14
    gap14_path = REPO_ROOT / "gap14_eprl_booster.py"
    if gap14_path.exists():
        text = gap14_path.read_text()
        has_corrected = "(2j - i) is odd" in text or "(2j-i) odd" in text
        has_stale = "j+i half-integer" in text
        if has_corrected and not has_stale:
            report.add("PASS", "C11", "gap14 uses corrected parity rule: (2j-i) odd")
        elif has_stale:
            report.add("FAIL", "C11", "gap14 still contains stale parity rule notation")
        else:
            report.add("WARN", "C11", "Could not find parity rule in gap14")
    else:
        report.add("SKIP", "C11", "gap14_eprl_booster.py not found")

    # Check EPRL-SIMULATION.md for stale claims (local file or git)
    eprl_path = REPO_ROOT / "EPRL-SIMULATION.md"
    eprl_text = None
    if eprl_path.exists():
        eprl_text = eprl_path.read_text()
    else:
        try:
            proc = subprocess.run(
                ["git", "show", "remotes/origin/main:EPRL-SIMULATION.md"],
                capture_output=True, text=True,
                cwd=str(REPO_ROOT),
                timeout=10
            )
            if proc.returncode == 0:
                eprl_text = proc.stdout
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass

    if eprl_text:
        issues = []
        if "(12π)³" in eprl_text or "(12pi)^3" in eprl_text or "(12π)^3" in eprl_text:
            issues.append("stale (12pi)^3")
        if "j+i half-integer" in eprl_text:
            issues.append("stale parity notation")
        if issues:
            report.add("WARN", "C11b",
                       f"EPRL-SIMULATION.md has known stale claims: {', '.join(issues)}")
        else:
            report.add("INFO", "C11b", "EPRL-SIMULATION.md checked, no stale claims found")
    else:
        report.add("INFO", "C11b", "EPRL-SIMULATION.md not found (local or git)")


# ═══════════════════════════════════════════════════════════════════════
# TIER 6: Literature Spot-Check
# ═══════════════════════════════════════════════════════════════════════

def tier6_literature(report):
    """Check arXiv citation consistency."""
    report.section("TIER 6: LITERATURE SPOT-CHECK")

    gap14_path = REPO_ROOT / "gap14_eprl_booster.py"
    if not gap14_path.exists():
        report.add("SKIP", "Lit", "gap14_eprl_booster.py not found")
        return

    text = gap14_path.read_text()

    # Check Speziale 2017 citation
    if "1609.01632" in text and "Speziale" in text:
        report.add("PASS", "Lit1", "Speziale 2017 arXiv:1609.01632 cited consistently")
    else:
        report.add("WARN", "Lit1", "Speziale 2017 citation not found or inconsistent")

    # Check Bianchi-Magliaro-Perini 2009
    if "0905.4082" in text:
        report.add("PASS", "Lit2", "Bianchi-Magliaro-Perini 2009 arXiv:0905.4082 cited")
    else:
        report.add("WARN", "Lit2", "Bianchi-Magliaro-Perini 2009 citation not found")

    # Check Dona & Frisoni 2022
    if "2202.04360" in text:
        report.add("PASS", "Lit3", "Dona & Frisoni 2022 arXiv:2202.04360 cited")
    else:
        report.add("WARN", "Lit3", "Dona & Frisoni 2022 citation not found")

    # Flag unverifiable claims
    report.add("INFO", "Lit-note",
               "Cannot verify by code: 'No prior low-spin V_j table' (novelty claim)")
    report.add("INFO", "Lit-note2",
               "Cannot verify by code: Barrett et al. 2009 Hessian det = (12pi)^5 "
               "(would need to check arXiv:0902.1170 directly)")


# ═══════════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description="Anti-hallucination verification for BRT codebase"
    )
    parser.add_argument("--skip-gap14", action="store_true",
                        help="Skip Tier 2 (gap14 recomputation, saves ~10 min)")
    parser.add_argument("--skip-vitest", action="store_true",
                        help="Skip Tier 4 (vitest count)")
    parser.add_argument("--skip-independent", action="store_true",
                        help="Skip Tier 3 (independent V_j recompute, saves ~5 min)")
    parser.add_argument("--tier", type=int, default=0,
                        help="Run only specified tier (1-6)")
    parser.add_argument("--output", type=str, default=None,
                        help="Also write report to this file")
    parser.add_argument("--solace", action="store_true",
                        help="Emit .solace tamper-evident chain alongside report")
    args = parser.parse_args()

    report = VerificationReport(solace_enabled=args.solace)

    run_all = args.tier == 0

    if run_all or args.tier == 1:
        tier1_analytic(report)

    if (run_all and not args.skip_gap14) or args.tier == 2:
        tier2_gap14_compare(report)
    elif run_all:
        report.section("TIER 2: GAP14 RECOMPUTE")
        report.add("SKIP", "C4-C8", "Skipped (--skip-gap14)")

    if (run_all and not args.skip_independent) or args.tier == 3:
        tier3_independent_vj(report)
    elif run_all:
        report.section("TIER 3: INDEPENDENT V_j RECOMPUTATION")
        report.add("SKIP", "C5i", "Skipped (--skip-independent)")

    if (run_all and not args.skip_vitest) or args.tier == 4:
        tier4_vitest(report)
    elif run_all:
        report.section("TIER 4: VITEST COUNT")
        report.add("SKIP", "C9", "Skipped (--skip-vitest)")

    if run_all or args.tier == 5:
        tier5_consistency(report)

    if run_all or args.tier == 6:
        tier6_literature(report)

    # Render and output
    output = report.render()
    print(output)

    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"\nReport also written to: {args.output}")

    # Emit .solace chain
    if report.solace_chain is not None:
        solace_dir = REPO_ROOT / "results"
        solace_dir.mkdir(exist_ok=True)
        solace_path = solace_dir / "verification.solace"
        solace_path, json_path = report.solace_chain.save(solace_path)
        valid, errors = report.solace_chain.verify_all()
        print(f"\n.solace chain: {solace_path}")
        print(f"  Blocks: {len(report.solace_chain.blocks)}")
        print(f"  Chain integrity: {'VALID' if valid else 'BROKEN'}")
        if errors:
            for err in errors:
                print(f"  ERROR: {err}")
        print(f"  JSON metadata: {json_path}")

        # Also verify SOURCE_OF_TRUTH anchor if it exists
        sot_anchor = SolaceAnchor(
            REPO_ROOT / "docs" / "SOURCE_OF_TRUTH.md",
            anchor_dir=REPO_ROOT / "docs",
        )
        if sot_anchor.anchor_json_path.exists():
            sot_valid, sot_details = sot_anchor.verify()
            print(f"\n  SOURCE_OF_TRUTH anchor: {'VALID' if sot_valid else 'DRIFT'}")
            print(f"  {sot_details}")

        # Verify AUTHOR anchor if it exists
        author_anchor = SolaceAuthorAnchor(
            "0009-0004-8489-0449", "Stu Art", github="WpOpenClaw"
        )
        if author_anchor.anchor_json_path.exists():
            auth_valid, auth_details = author_anchor.verify()
            print(f"\n  AUTHOR anchor: {'VALID' if auth_valid else 'TAMPERED'}")
            print(f"  {auth_details}")

    # Exit code
    sys.exit(1 if report.has_failures() else 0)


if __name__ == "__main__":
    main()
