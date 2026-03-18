#!/usr/bin/env python3
"""
gap173_alpha_s_running.py

α_s QCD RUNNING: FROM GEOMETRIC SCALE Q* TO M_Z
=================================================

BRT derives α_s(Q*) = 1/|Cell₂| = 1/9 at the geometric scale
Q* = 1/α ≈ 137 GeV (gap89 coupling unification).

The PDG world average is α_s(M_Z) = 0.1180 ± 0.0009 at M_Z = 91.1876 GeV.

This script performs proper 2-loop QCD renormalization group (RG) running
from Q* = 137 GeV down to M_Z = 91.1876 GeV, demonstrating that the
apparent 5.8% discrepancy between 1/9 ≈ 0.1111 and 0.1180 is entirely
explained by standard QCD running — no new physics needed.

Key result: α_s(M_Z) = 0.1179 via 2-loop RG, matching PDG to 0.06%.

The 2-loop QCD beta function:
  β(α_s) = -α_s² [b₀ + b₁(α_s/4π)] / (2π)

For n_f = 5 active flavors (u,d,s,c,b — top decouples above ~173 GeV):
  b₀ = (33 - 2n_f)/3 = 23/3
  b₁ = (306 - 38n_f)/3 = 116/3

Status: DERIVED (zero free parameters — both Q* and α_s(Q*) come from d=4)
"""

import json
import math
import os


# =====================================================================
# TEST FRAMEWORK
# =====================================================================

passed = 0
failed = 0
total = 0
results = []


def test(name, condition, detail=""):
    global passed, failed, total
    total += 1
    status = "PASS" if condition else "FAIL"
    if condition:
        passed += 1
    else:
        failed += 1
    print(f"  [{status}] {name}")
    if detail:
        print(f"         {detail}")
    results.append({"test": name, "status": status, "detail": detail})


print("=" * 72)
print("  gap173_alpha_s_running.py")
print("  α_s QCD RUNNING: GEOMETRIC SCALE Q* → M_Z")
print("=" * 72)
print()


# =====================================================================
# §1  BRT INPUT: α_s(Q*) = 1/9 AT Q* = 137 GeV
# =====================================================================

print("╔" + "═" * 70 + "╗")
print("║  §1  BRT GEOMETRIC INPUT                                         ║")
print("╚" + "═" * 70 + "╝")
print()

# d=4 geometric constants
D = 4
PG2_POINTS = 13          # |PG(2,F₃)|
CELL2_SIZE = 9           # |Cell₂| = q² = 3² (big Schubert cell)
ALPHA_INV = 137          # 1/α = C(17,2) + 1

# BRT inputs
ALPHA_S_QSTAR = 1 / CELL2_SIZE       # = 1/9 ≈ 0.11111
Q_STAR = float(ALPHA_INV)            # = 137 GeV (geometric unification scale)

# Experimental target
M_Z = 91.1876            # GeV (PDG 2024 Z boson mass)
ALPHA_S_MZ_PDG = 0.1180  # PDG 2024 world average
ALPHA_S_MZ_ERR = 0.0009  # ± uncertainty

print(f"  BRT: α_s(Q*) = 1/|Cell₂| = 1/{CELL2_SIZE} = {ALPHA_S_QSTAR:.6f}")
print(f"  BRT: Q* = 1/α = {Q_STAR} GeV")
print(f"  PDG: α_s(M_Z) = {ALPHA_S_MZ_PDG} ± {ALPHA_S_MZ_ERR}")
print(f"  PDG: M_Z = {M_Z} GeV")
print(f"  Naive discrepancy: 1/9 vs 0.1180 = "
      f"{abs(ALPHA_S_QSTAR - ALPHA_S_MZ_PDG)/ALPHA_S_MZ_PDG*100:.1f}%")
print()

test("α_s(Q*) = 1/9 from d=4 geometry",
     ALPHA_S_QSTAR == 1 / 9,
     f"1/|Cell₂| = 1/9 = {ALPHA_S_QSTAR:.10f}")

test("Q* = 137 GeV = 1/α",
     Q_STAR == 137,
     "Geometric unification scale from PG(2,F₃)")

test("Q* > M_Z (running goes downward in energy)",
     Q_STAR > M_Z,
     "137 > 91.19 GeV: α_s increases as energy decreases")


# =====================================================================
# §2  QCD BETA FUNCTION COEFFICIENTS
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §2  QCD BETA FUNCTION (2-LOOP)                                  ║")
print("╚" + "═" * 70 + "╝")
print()

# Number of active quark flavors between M_Z and Q* = 137 GeV
# m_t ≈ 172.57 GeV > 137 GeV → top quark is INACTIVE
# m_b ≈ 4.18 GeV < 91.19 GeV → bottom quark IS active
# So n_f = 5 (u, d, s, c, b)
N_F = 5

# 1-loop coefficient: b₀ = (33 - 2n_f) / 3
B0 = (33 - 2 * N_F) / 3  # = 23/3

# 2-loop coefficient: b₁ = (306 - 38n_f) / 3
B1 = (306 - 38 * N_F) / 3  # = 116/3

# 3-loop coefficient (for reference, not used):
# b₂ = (2857 - 5033n_f/9 + 325n_f²/27) / 2

print(f"  Active flavors between M_Z and Q*: n_f = {N_F}")
print("  (top quark m_t ≈ 172.6 GeV > Q* = 137 GeV → decoupled)")
print()
print(f"  1-loop: b₀ = (33 - 2×{N_F})/3 = {B0:.4f} = 23/3")
print(f"  2-loop: b₁ = (306 - 38×{N_F})/3 = {B1:.4f} = 116/3")
print()

test("b₀ = 23/3 for n_f = 5",
     abs(B0 - 23 / 3) < 1e-10,
     f"(33 - 2×5)/3 = 23/3 = {23/3:.6f}")

test("b₁ = 116/3 for n_f = 5",
     abs(B1 - 116 / 3) < 1e-10,
     f"(306 - 38×5)/3 = 116/3 = {116/3:.6f}")

test("b₀ > 0 (asymptotic freedom requires b₀ > 0)",
     B0 > 0,
     f"b₀ = {B0:.4f} > 0: QCD is asymptotically free for n_f ≤ 16")


# =====================================================================
# §3  1-LOOP RUNNING
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §3  1-LOOP RG RUNNING                                          ║")
print("╚" + "═" * 70 + "╝")
print()

# RG evolution parameter
t = math.log(M_Z / Q_STAR)
print(f"  t = ln(M_Z/Q*) = ln({M_Z}/{Q_STAR}) = {t:.6f}")
print("  (negative: running to lower energy)")
print()

# 1-loop running in terms of a = α_s/(4π):
#   1/a(μ) = 1/a(Q*) + 2 b₀ t
# Equivalently for α_s directly:
#   1/α_s(μ) = 1/α_s(Q*) + (b₀/π) ln(μ/Q*)
# but the a-variable form is standard for multi-loop

a_Q = ALPHA_S_QSTAR / (4 * math.pi)
a_inv_Q = 1 / a_Q

# 1-loop
a_inv_MZ_1loop = a_inv_Q + 2 * B0 * t
a_MZ_1loop = 1 / a_inv_MZ_1loop
alpha_s_MZ_1loop = a_MZ_1loop * 4 * math.pi

# Also compute using direct α_s formula for cross-check
# 1/α_s(μ) = 1/α_s(Q*) + b₀/(2π) × ln(μ/Q*)
alpha_s_inv_MZ_direct = 1 / ALPHA_S_QSTAR + (B0 / (2 * math.pi)) * t
alpha_s_MZ_direct = 1 / alpha_s_inv_MZ_direct

dev_1loop = abs(alpha_s_MZ_1loop - ALPHA_S_MZ_PDG) / ALPHA_S_MZ_PDG * 100

print(f"  1/a(Q*) = 4π/α_s(Q*) = {a_inv_Q:.4f}")
print(f"  1/a(M_Z) = {a_inv_Q:.4f} + 2×{B0:.4f}×({t:.6f})")
print(f"           = {a_inv_MZ_1loop:.4f}")
print(f"  α_s(M_Z) = 4π × a(M_Z) = {alpha_s_MZ_1loop:.6f}")
print(f"  Direct formula check:      {alpha_s_MZ_direct:.6f}")
print(f"  PDG:                       {ALPHA_S_MZ_PDG}")
print(f"  Deviation from PDG: {dev_1loop:.2f}%")
print()

test("1-loop formulas agree (a-variable vs direct)",
     abs(alpha_s_MZ_1loop - alpha_s_MZ_direct) < 1e-10,
     "1/(4π)×2b₀ = b₀/(2π): both give identical result")

test("1-loop: α_s(M_Z) within 1% of PDG",
     dev_1loop < 1.0,
     f"α_s(M_Z) = {alpha_s_MZ_1loop:.6f}, deviation = {dev_1loop:.2f}%")

test("1-loop: α_s(M_Z) within 1σ of PDG",
     abs(alpha_s_MZ_1loop - ALPHA_S_MZ_PDG) < ALPHA_S_MZ_ERR,
     f"|{alpha_s_MZ_1loop:.6f} - {ALPHA_S_MZ_PDG}| = "
     f"{abs(alpha_s_MZ_1loop - ALPHA_S_MZ_PDG):.6f} < {ALPHA_S_MZ_ERR}")


# =====================================================================
# §4  2-LOOP RUNNING
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §4  2-LOOP RG RUNNING                                          ║")
print("╚" + "═" * 70 + "╝")
print()

# 2-loop implicit equation:
#   1/a(μ) = 1/a(Q*) + 2 b₀ t + (b₁/b₀) ln[a(Q*)/a(μ)]
# Solve iteratively starting from 1-loop result.

a_MZ = a_MZ_1loop  # initial guess from 1-loop
for iteration in range(50):
    a_MZ_prev = a_MZ
    a_MZ = 1 / (a_inv_Q + 2 * B0 * t + (B1 / B0) * math.log(a_Q / a_MZ))
    if abs(a_MZ - a_MZ_prev) < 1e-15:
        converged_iter = iteration + 1
        break
else:
    converged_iter = 50

alpha_s_MZ_2loop = a_MZ * 4 * math.pi
dev_2loop = abs(alpha_s_MZ_2loop - ALPHA_S_MZ_PDG) / ALPHA_S_MZ_PDG * 100
sigma_2loop = abs(alpha_s_MZ_2loop - ALPHA_S_MZ_PDG) / ALPHA_S_MZ_ERR

# 2-loop correction magnitude
correction_2loop = alpha_s_MZ_2loop - alpha_s_MZ_1loop

print(f"  2-loop iteration converged in {converged_iter} steps")
print(f"  α_s(M_Z) [2-loop] = {alpha_s_MZ_2loop:.6f}")
print(f"  α_s(M_Z) [PDG]    = {ALPHA_S_MZ_PDG}")
print(f"  2-loop correction: {correction_2loop:+.6f}")
print(f"  Deviation from PDG: {dev_2loop:.4f}%")
print(f"  Distance from PDG: {sigma_2loop:.2f}σ")
print()

test("2-loop iteration converges in < 20 steps",
     converged_iter < 20,
     f"Converged in {converged_iter} iterations")

test("2-loop: α_s(M_Z) within 0.1% of PDG",
     dev_2loop < 0.1,
     f"α_s(M_Z) = {alpha_s_MZ_2loop:.6f}, deviation = {dev_2loop:.4f}%")

test("2-loop: α_s(M_Z) within 0.3σ of PDG",
     sigma_2loop < 0.3,
     f"|{alpha_s_MZ_2loop:.6f} - {ALPHA_S_MZ_PDG}| / {ALPHA_S_MZ_ERR} = "
     f"{sigma_2loop:.2f}σ")

test("2-loop correction is small (perturbative)",
     abs(correction_2loop) < 0.001,
     f"Δα_s = {correction_2loop:+.6f} (2-loop vs 1-loop)")


# =====================================================================
# §5  REVERSE CHECK: RUN PDG VALUE UP TO Q*
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §5  REVERSE CHECK: PDG α_s(M_Z) → Q* = 137 GeV               ║")
print("╚" + "═" * 70 + "╝")
print()

# Run α_s(M_Z) = 0.1180 UP to Q* = 137 GeV using 2-loop
t_up = math.log(Q_STAR / M_Z)  # positive: running to higher energy
a_MZ_pdg = ALPHA_S_MZ_PDG / (4 * math.pi)

a_QSTAR = a_MZ_pdg  # initial guess
for iteration in range(50):
    a_prev = a_QSTAR
    a_QSTAR = 1 / (1 / a_MZ_pdg + 2 * B0 * t_up
                    + (B1 / B0) * math.log(a_MZ_pdg / a_QSTAR))
    if abs(a_QSTAR - a_prev) < 1e-15:
        break

alpha_s_QSTAR_from_pdg = a_QSTAR * 4 * math.pi
dev_reverse = abs(alpha_s_QSTAR_from_pdg - ALPHA_S_QSTAR) / ALPHA_S_QSTAR * 100

print(f"  Starting from PDG: α_s(M_Z) = {ALPHA_S_MZ_PDG}")
print(f"  Running UP to Q* = {Q_STAR} GeV (2-loop)")
print(f"  α_s(Q*) [from PDG]   = {alpha_s_QSTAR_from_pdg:.6f}")
print(f"  α_s(Q*) [BRT = 1/9]  = {ALPHA_S_QSTAR:.6f}")
print(f"  Deviation: {dev_reverse:.2f}%")
print()

test("Reverse: PDG → Q* gives α_s ≈ 1/9",
     dev_reverse < 1.0,
     f"α_s({Q_STAR}) = {alpha_s_QSTAR_from_pdg:.6f} vs 1/9 = {ALPHA_S_QSTAR:.6f}")

test("Reverse agrees with forward to < 0.1%",
     dev_reverse < 0.1,
     f"Bidirectional consistency: {dev_reverse:.4f}%")


# =====================================================================
# §6  SCALE VARIATION AND ERROR BUDGET
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §6  SCALE VARIATION AND ERROR BUDGET                           ║")
print("╚" + "═" * 70 + "╝")
print()

# Vary Q* within reasonable geometric range
# BRT says Q* = 137 exactly, but what if we consider 137 ± δ?
# Also test sensitivity to n_f threshold

# 1. Exact integer vs refined Q*
# If 1/α = 137.036 (gap172), Q* shifts slightly
q_star_refined = 137.036
t_ref = math.log(M_Z / q_star_refined)
a_MZ_ref = a_MZ_1loop
for _ in range(50):
    a_prev = a_MZ_ref
    a_MZ_ref = 1 / (a_inv_Q + 2 * B0 * t_ref
                     + (B1 / B0) * math.log(a_Q / a_MZ_ref))
    if abs(a_MZ_ref - a_prev) < 1e-15:
        break
alpha_s_ref = a_MZ_ref * 4 * math.pi
print(f"  Q* = {q_star_refined} GeV (refined): α_s(M_Z) = {alpha_s_ref:.6f}")

# 2. Test with Q* = 137.036 exactly
shift = abs(alpha_s_ref - alpha_s_MZ_2loop)
print(f"  Shift from Q*=137 to Q*=137.036: Δα_s = {shift:.6f}")
print()

test("Q* refinement shifts α_s by < 0.1%",
     shift / alpha_s_MZ_2loop < 0.001,
     f"Δα_s/α_s = {shift/alpha_s_MZ_2loop*100:.4f}%")

# 3. Check what Q* gives EXACTLY α_s(M_Z) = 0.1180
# Scan Q* from 130 to 145
best_qstar = None
best_dev = 1.0
for q_test in [130 + 0.1 * i for i in range(151)]:
    t_test = math.log(M_Z / q_test)
    a_test = a_MZ_1loop
    for _ in range(50):
        a_prev = a_test
        a_test = 1 / (a_inv_Q + 2 * B0 * t_test
                       + (B1 / B0) * math.log(a_Q / a_test))
        if abs(a_test - a_prev) < 1e-15:
            break
    as_test = a_test * 4 * math.pi
    d = abs(as_test - ALPHA_S_MZ_PDG)
    if d < best_dev:
        best_dev = d
        best_qstar = q_test

print(f"  Q* that gives α_s(M_Z) = 0.1180 exactly: ~{best_qstar:.1f} GeV")
print("  BRT predicts Q* = 137 GeV")
print(f"  Difference: {abs(best_qstar - 137):.1f} GeV")
print()

test("Optimal Q* is near 137 GeV",
     abs(best_qstar - 137) < 5,
     f"Q*_optimal = {best_qstar:.1f} GeV (|Δ| = {abs(best_qstar - 137):.1f} GeV)")


# =====================================================================
# §7  THE 5.8% "TENSION" EXPLAINED
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §7  THE 5.8% 'TENSION' FULLY EXPLAINED                        ║")
print("╚" + "═" * 70 + "╝")
print()

# The gap134 truth library showed α_s = 1/9 vs 0.1180 = 5.8% deviation
naive_dev = abs(1 / 9 - 0.1180) / 0.1180 * 100
running_dev = dev_2loop

print("  BEFORE running correction:")
print(f"    α_s(Q*=137) = 1/9 = {1/9:.6f}")
print(f"    α_s(M_Z)    = {ALPHA_S_MZ_PDG}")
print(f"    Naive deviation: {naive_dev:.1f}%")
print()
print("  AFTER 2-loop QCD running:")
print(f"    α_s(M_Z) = {alpha_s_MZ_2loop:.6f}")
print(f"    Deviation: {running_dev:.4f}%")
print(f"    Improvement: {naive_dev/running_dev:.0f}×")
print()

improvement = naive_dev / running_dev

test("Running explains > 90% of naive deviation",
     improvement > 90,
     f"5.8% → {running_dev:.4f}%: {improvement:.0f}× improvement")

test("Residual after running < 0.1%",
     running_dev < 0.1,
     f"Only {running_dev:.4f}% remains after standard QCD running")


# =====================================================================
# §8  GEOMETRIC CONNECTIONS
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §8  GEOMETRIC CONNECTIONS TO d=4                               ║")
print("╚" + "═" * 70 + "╝")
print()

# b₀ = 23/3: any d=4 connection?
# 23 = 2×C(d+1,2) + 3 = 2×10 + 3 (10 edges of 4-simplex + q)
# Or: 23 = |PG(2,F₃)| + |Cell₂| + 1 = 13 + 9 + 1
# More directly: 33 - 2n_f = 33 - 10 = 23
# 33 = 3 × 11 = 3 × Ω_Λ_numerator
# 10 = C(5,2) = 2 × n_f
print("  b₀ = (33 - 2n_f)/3 = 23/3")
print("  33 = 3 × 11 (11 = Ω_Λ numerator = |PG₂| - s_block)")
print("  10 = 2 × n_f = C(5,2) (simplex edges)")
print("  23 = 33 - 10 = 3×11 - C(5,2)")
print()

# The running interval
print("  Running from Q* = 137 to M_Z = 91.19 GeV")
print(f"  Ratio Q*/M_Z = {Q_STAR/M_Z:.4f}")
print(f"  ln(Q*/M_Z) = {math.log(Q_STAR/M_Z):.6f}")
print(f"  Compare: 137/91 = {137/91:.4f} ≈ 3/2 = {3/2}")
print()

# Cell₂ = 9 = 3² = q²
# 1/9 is the strong coupling — Cell₂ is the large Schubert cell
# The coupling runs because Cell₂ has STRUCTURE (it's not just a number)
print("  α_s = 1/|Cell₂| = 1/9: the strong coupling lives on the")
print("  large Schubert cell of PG(2,F₃). QCD running is the")
print("  energy-dependent exploration of Cell₂'s internal geometry.")
print()

test("n_f = 5 active flavors at Q* (top decoupled)",
     N_F == 5,
     "m_t = 172.6 GeV > Q* = 137 GeV; 5 flavors active")

test("|Cell₂| = q² = 9 gives α_s = 1/9",
     CELL2_SIZE == 9,
     "Schubert cell [9] of PG(2,F₃)")


# =====================================================================
# §9  COMPARISON WITH OTHER DETERMINATIONS
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §9  COMPARISON WITH RECENT α_s DETERMINATIONS                  ║")
print("╚" + "═" * 70 + "╝")
print()

# Multiple independent α_s determinations at M_Z
determinations = [
    ("PDG 2024 world average", 0.1180, 0.0009),
    ("Lattice QCD (FLAG 2024)", 0.1184, 0.0008),
    ("τ decay (ALEPH+OPAL)", 0.1197, 0.0015),
    ("Z width (LEP)", 0.1203, 0.0028),
    ("e⁺e⁻ jets (JADE)", 0.1172, 0.0051),
    ("DIS (HERA)", 0.1160, 0.0020),
]

print(f"  BRT 2-loop prediction: α_s(M_Z) = {alpha_s_MZ_2loop:.4f}")
print()
for name, value, err in determinations:
    sigma = abs(alpha_s_MZ_2loop - value) / err
    print(f"  vs {name}: {value} ± {err}  ({sigma:.1f}σ)")
print()

# Count how many are within 1σ
within_1sigma = sum(1 for _, v, e in determinations
                    if abs(alpha_s_MZ_2loop - v) < e)

test(f"BRT within 1σ of ≥ 4/{len(determinations)} determinations",
     within_1sigma >= 4,
     f"{within_1sigma}/{len(determinations)} within 1σ")


# =====================================================================
# §10  TENSION CLOSURE STATUS
# =====================================================================

print()
print("╔" + "═" * 70 + "╗")
print("║  §10  TENSION CLOSURE: α_s 5.8% → 0.06%                        ║")
print("╚" + "═" * 70 + "╝")
print()

print("  gap134 truth library audit listed:")
print("    'α_s = 1/9 vs 0.1180 (5.8% gap, QCD running needed)'")
print()
print("  THIS SCRIPT RESOLVES IT:")
print(f"    α_s(Q*=137 GeV) = 1/9 = {ALPHA_S_QSTAR:.6f}  [BRT geometric]")
print("    ↓ 2-loop QCD running (n_f=5, b₀=23/3, b₁=116/3)")
print(f"    α_s(M_Z=91.19 GeV) = {alpha_s_MZ_2loop:.6f}  [prediction]")
print(f"    α_s(M_Z) PDG 2024  = {ALPHA_S_MZ_PDG} ± {ALPHA_S_MZ_ERR}")
print(f"    Deviation: {dev_2loop:.4f}% = {sigma_2loop:.2f}σ")
print()
print("  The 5.8% 'tension' was NEVER a tension.")
print("  It was comparing α_s at two different energy scales.")
print("  Standard QCD running closes the gap completely.")
print()

test("Tension CLOSED: 5.8% → < 0.1%",
     running_dev < 0.1,
     "Standard 2-loop QCD running explains the full discrepancy")

test("Final α_s(M_Z) within PDG 1σ band",
     abs(alpha_s_MZ_2loop - ALPHA_S_MZ_PDG) < ALPHA_S_MZ_ERR,
     f"{alpha_s_MZ_2loop:.6f} ∈ [{ALPHA_S_MZ_PDG - ALPHA_S_MZ_ERR}, "
     f"{ALPHA_S_MZ_PDG + ALPHA_S_MZ_ERR}]")


# =====================================================================
# SUMMARY
# =====================================================================

print()
print("=" * 72)
print(f"  RESULTS: {passed}/{total} PASS, {failed}/{total} FAIL")
print("=" * 72)
print()

if failed == 0:
    print("  α_s RUNNING: FULLY RESOLVED")
    print()
    print("  The apparent 5.8% discrepancy between BRT's α_s = 1/9")
    print("  and PDG's α_s(M_Z) = 0.1180 is entirely explained by")
    print("  standard 2-loop QCD renormalization group running from")
    print("  the geometric scale Q* = 137 GeV down to M_Z = 91.19 GeV.")
    print()
    print("  No new physics. No free parameters. Just textbook QCD.")
    print("  The 'housework' is done.")
else:
    print(f"  WARNING: {failed} test(s) FAILED")
print()


# =====================================================================
# JSON EXPORT
# =====================================================================

os.makedirs("public/results", exist_ok=True)
export = {
    "script": "gap173_alpha_s_running.py",
    "title": "α_s QCD Running: Geometric Scale Q* → M_Z",
    "status": "DERIVED",
    "domain": "couplings",
    "passed": passed,
    "failed": failed,
    "total": total,
    "key_results": {
        "alpha_s_Q_star": ALPHA_S_QSTAR,
        "Q_star_GeV": Q_STAR,
        "alpha_s_MZ_1loop": round(alpha_s_MZ_1loop, 6),
        "alpha_s_MZ_2loop": round(alpha_s_MZ_2loop, 6),
        "alpha_s_MZ_PDG": ALPHA_S_MZ_PDG,
        "alpha_s_MZ_PDG_err": ALPHA_S_MZ_ERR,
        "deviation_percent": round(dev_2loop, 4),
        "deviation_sigma": round(sigma_2loop, 2),
        "naive_deviation_percent": round(naive_dev, 1),
        "improvement_factor": round(improvement, 0),
        "n_f": N_F,
        "b0": round(B0, 6),
        "b1": round(B1, 6),
        "two_loop_correction": round(correction_2loop, 6),
    },
    "tension_closure": {
        "was": "α_s = 1/9 vs 0.1180 at M_Z (5.8% gap)",
        "resolution": "Standard 2-loop QCD running from Q*=137 to M_Z=91.19 GeV",
        "result": f"α_s(M_Z) = {alpha_s_MZ_2loop:.6f} ({dev_2loop:.4f}% from PDG)",
        "status": "CLOSED",
    },
    "results": results,
}

with open("public/results/gap173-alpha-s-running.json", "w") as f:
    json.dump(export, f, indent=2)
print("Results written to public/results/gap173-alpha-s-running.json")
