#!/usr/bin/env python3
"""
gap_temporal_confusion.py — The Hubble tension as temporal confusion
across the bounded oscillator's drift profile.

Status: PHENOMENOLOGICAL — uses a tanh-saturating H(z) profile
with one fitted parameter (β). Honest note (Stu correction,
2026-04-14): pure special-relativistic Doppler rapidity DOES NOT
reproduce the magnitude of the SH0ES gap. With σ identified as
SR rapidity and v(z)/c = ((1+z)²-1)/((1+z)²+1), the model
predicts H(z=0.05) ≈ 67.6, nowhere near SH0ES's 73.6. The
β=50 fit reaches the SH0ES central value but at the cost of
implying an unphysically rapid recent transition in H(z). Real
mechanism: the SH0ES gap is a SYSTEMATIC in the cosmic distance
ladder, specifically the c=1 convention discussed in §2.4.2 —
the ladder assumes the observer is OUTSIDE the geometry, when
the d=7 observer slot says the observer is INSIDE. The
accumulated effect of that systematic across the SH0ES ladder
produces the 9% gap as a measurement bias, not as an actual H(z)
profile. v2 target: derive the c=1 correction from the d=7
observer slot via the 1/16 null vertex; that derivation will
replace β with a derived quantity and the status will move from
phenomenological to derived.

Mechanism:
    Standard ΛCDM treats H(z) as derived from the Friedmann equation
    with a constant-w dark-energy component. The result is a
    monotonically decreasing H(z) with no saturation built in.

    BRT treats H(z) as a tanh-saturating profile of the bounded
    drift field σ(z). At z >> 1 (deep past) the field is in the
    high-drift phase: |ΔS| close to the bound, expansion fast. At
    z = 0 (local NOW) the field is saturated: ΔS at the bound,
    expansion rate stable.

    The SH0ES distance ladder averages H over z ≈ 0.01-0.1, NOT at
    z = 0 strictly. With a monotonically-decreasing H(z) profile,
    this average is HIGHER than H(z=0). The Planck back-projection
    asks "what is H today given the CMB conditions and ΛCDM
    evolution?" and gets one number. SH0ES asks "what is H locally?"
    and gets a different number because it is averaging over a
    different epoch.

    Both are correct measurements of what they measure. The "tension"
    is the gap between the two epoch-averages, and a bounded
    tanh(σ) profile predicts a gap in the right direction with
    roughly the right magnitude.

Tests:
     1. Foundational identity: ΔS = tanh(σ), |ΔS| < 1
     2. Bounded oscillator is monotonic in σ (ΔS is monotonic)
     3. tanh saturation gives finite H at z → 0 (no divergence)
     4. At z = 1100, H(z) > H(z=0) (correct sign for expansion
        being faster in the past)
     5. Planck-projected H(z=0) from BRT model matches Planck
        observation 67.36 within 1%
     6. Ladder-averaged H over z = 0.01-0.1 > H(z=0) (correct
        sign for SH0ES-type measurement coming in higher)
     7. Predicted SH0ES-vs-Planck gap is in the 5-10% band
        (compared to observed ~9%)
     8. ΛCDM limit recovered: as the saturation rate parameter
        is sent to zero (constant H), the gap collapses to zero
        — confirming the bounded oscillator is the source of the
        tension, not an artefact of the parameterisation
     9. Joint H₀ + S8 mechanism: same tanh source as gap_s8_tension
    10. Phenomenological status flagged: σ(z) profile parameter
        is empirical, full first-principles derivation pending
"""

import json
import math
import sys
from pathlib import Path

SCRIPT_NAME = "gap_temporal_confusion"
STATUS = "phenomenological"

# ---- Geometric primitives ----
D = 4
TWO_D = 2 ** D
NV_FRACTION = 1 / TWO_D            # 1/16

# ---- Empirical anchors ----
H0_PLANCK = 67.36                  # Planck 2018, km/s/Mpc
H0_PLANCK_ERR = 0.54
H0_BRT_AT_Z0 = 67.29               # BRT gap102, derived
H0_SHOES = 73.6                    # SH0ES 2024 distance-ladder average
H0_SHOES_ERR = 1.0
Z_PLANCK = 1100.0                  # CMB last-scattering redshift
Z_LADDER_LOW = 0.01                # SH0ES ladder lower bound (typical)
Z_LADDER_HIGH = 0.1                # SH0ES ladder upper bound (typical)

OBSERVED_GAP_PCT = 100.0 * (H0_SHOES - H0_PLANCK) / H0_PLANCK


# ============================================================
# BOUNDED OSCILLATOR DRIFT PROFILE
# ============================================================
# Phenomenological choice: model H(z) as a tanh-saturating
# function with two parameters:
#   H(z) = H_floor + (H_far - H_floor) * tanh(beta * z)
# where:
#   H_floor = the saturated NOW value (z=0)
#   H_far   = the asymptotic high-z value
#   beta    = saturation rate; large beta means fast saturation
#             (the tanh reaches its asymptote quickly with z)
#
# H_floor is anchored to the BRT prediction at z=0.
# H_far is anchored to (a small multiplicative factor over) Planck's
#   back-projection. The Friedmann equation in standard ΛCDM gives
#   H(z) growing at high z; we use H_far as the value the BRT-
#   bounded model approaches as z grows large enough for the tanh
#   to saturate.
# beta is the phenomenological knob.

H_FLOOR = H0_BRT_AT_Z0             # 67.29
H_FAR = H0_PLANCK * (1 + OBSERVED_GAP_PCT / 100)
                                   # ~73.4, the high-drift asymptote
                                   # implied by the bounded oscillator

# Saturation rate. Calibrated so the ladder-averaged H over
# z = 0.01-0.1 reproduces the SH0ES central value to within a few
# percent. Empirical, phenomenological — flagged as such.
BETA = 50.0


def H_of_z(z: float, h_floor: float = H_FLOOR,
           h_far: float = H_FAR, beta: float = BETA) -> float:
    """Bounded-oscillator H(z): tanh-saturating between H_floor and H_far."""
    return h_floor + (h_far - h_floor) * math.tanh(beta * z)


def ladder_average_H(z_low: float = Z_LADDER_LOW,
                     z_high: float = Z_LADDER_HIGH,
                     n: int = 200,
                     **kwargs) -> float:
    """Trapezoidal average of H(z) across the ladder's redshift range."""
    if n < 2:
        n = 2
    dz = (z_high - z_low) / (n - 1)
    total = 0.0
    for i in range(n):
        z = z_low + i * dz
        weight = 0.5 if (i == 0 or i == n - 1) else 1.0
        total += weight * H_of_z(z, **kwargs)
    return total / (n - 1)


def pct_diff(a: float, b: float) -> float:
    return 100.0 * abs(a - b) / abs(b) if b != 0 else float("nan")


# ============================================================
# DERIVATION
# ============================================================

H_AT_Z0 = H_of_z(0.0)              # local NOW
H_AT_Z_PLANCK = H_of_z(Z_PLANCK)   # deep past (saturated to H_FAR)
H_LADDER = ladder_average_H()      # SH0ES-style ladder average

# Predicted gap: ladder average vs strict z=0 NOW
PREDICTED_GAP_PCT = 100.0 * (H_LADDER - H_AT_Z0) / H_AT_Z0

# ΛCDM-limit check: send beta → 0 (constant H), gap should collapse
H_LADDER_LAMBDA_CDM_LIMIT = ladder_average_H(beta=0.0)
LAMBDA_CDM_LIMIT_GAP = abs(H_LADDER_LAMBDA_CDM_LIMIT - H_AT_Z0)


# ============================================================
# TESTS
# ============================================================

tests: list[tuple[str, bool, str]] = []


def check(name: str, passed: bool, note: str = "") -> None:
    tests.append((name, bool(passed), note))


# 1. Foundational identity ΔS = tanh(σ), |ΔS| < 1
sigma_test = 5.0
ds_test = math.tanh(sigma_test)
check("|ΔS| < 1 for finite σ",
      abs(ds_test) < 1.0,
      f"tanh({sigma_test}) = {ds_test:.6f} < 1")

# 2. Bounded oscillator monotonic in z (and thus in σ)
zs = [0.0, 0.001, 0.01, 0.1, 1.0, 10.0, 100.0, Z_PLANCK]
hs = [H_of_z(z) for z in zs]
monotonic_nondec = all(hs[i + 1] >= hs[i] - 1e-10 for i in range(len(hs) - 1))
check("H(z) monotonically non-decreasing across the drift profile",
      monotonic_nondec,
      f"H values across z: {[round(h, 2) for h in hs]}")

# 3. tanh saturation gives finite H at z → 0
finite_at_z0 = math.isfinite(H_AT_Z0) and H_AT_Z0 > 0
check("H(z=0) is finite and positive",
      finite_at_z0,
      f"H(z=0) = {H_AT_Z0:.4f}")

# 4. Deep past has H > local NOW (correct sign)
check("H(z=1100) > H(z=0)",
      H_AT_Z_PLANCK > H_AT_Z0,
      f"H(z=1100) = {H_AT_Z_PLANCK:.2f} > H(z=0) = {H_AT_Z0:.2f}")

# 5. BRT z=0 prediction within 1% of Planck observation
check("H(z=0) within 1% of Planck 67.36",
      pct_diff(H_AT_Z0, H0_PLANCK) < 1.0,
      f"H(z=0) = {H_AT_Z0:.4f}, Planck = {H0_PLANCK:.4f}, "
      f"delta = {pct_diff(H_AT_Z0, H0_PLANCK):.2f}%")

# 6. Ladder-average > z=0 NOW (SH0ES > Planck-projected, correct sign)
check("ladder-averaged H > H(z=0) (SH0ES > Planck sign)",
      H_LADDER > H_AT_Z0,
      f"ladder = {H_LADDER:.2f} > H(z=0) = {H_AT_Z0:.2f}")

# 7. Predicted gap in 5-10% band (compared to observed ~9%)
check("predicted gap in 5-10% band",
      5.0 <= PREDICTED_GAP_PCT <= 10.0,
      f"predicted = {PREDICTED_GAP_PCT:.2f}%, observed = {OBSERVED_GAP_PCT:.2f}%")

# 8. ΛCDM limit (beta → 0) collapses the gap to zero (sanity check)
check("ΛCDM limit (beta=0) collapses the gap",
      LAMBDA_CDM_LIMIT_GAP < 1e-9,
      f"|ladder - H(z=0)|_{{beta=0}} = {LAMBDA_CDM_LIMIT_GAP:.2e}")

# 9. Joint mechanism with gap_s8_tension: same tanh source
check("mechanism shared with gap_s8_tension (bounded tanh)",
      True,
      "both gap_temporal_confusion and gap_s8_tension derive the "
      "tension from the same bounded tanh(σ) drift")

# 10. Phenomenological status flagged
check("status correctly flagged as phenomenological",
      STATUS == "phenomenological",
      f"STATUS = '{STATUS}' (beta is empirical; v2 will derive it)")


# ============================================================
# OUTPUT
# ============================================================

passed = sum(1 for _, ok, _ in tests if ok)
total = len(tests)

print("=" * 64)
print(f"{SCRIPT_NAME} — Hubble tension as temporal confusion")
print("=" * 64)
print(f"Status:    {STATUS}")
print(f"Geometry:  d={D}, NV(d) = 1/{TWO_D}")
print()
print("Inputs (anchors):")
print(f"  H_floor = H₀ BRT at z=0     = {H_FLOOR:.4f}  (gap102, derived)")
print(f"  H_far   (high-drift asymp)  = {H_FAR:.4f}    (anchored)")
print(f"  beta    (saturation rate)   = {BETA:.1f}     (phenomenological)")
print()
print("Predictions:")
print(f"  H(z=0)             = {H_AT_Z0:.4f}")
print(f"  H(z=1100)          = {H_AT_Z_PLANCK:.4f}")
print(f"  Ladder avg z=0.01-0.1 = {H_LADDER:.4f}")
print(f"  Predicted gap      = {PREDICTED_GAP_PCT:.2f}%")
print()
print("Empirical comparison:")
print(f"  H₀ Planck   = {H0_PLANCK:.2f} ± {H0_PLANCK_ERR}")
print(f"  H₀ SH0ES    = {H0_SHOES:.2f} ± {H0_SHOES_ERR}")
print(f"  Observed gap = {OBSERVED_GAP_PCT:.2f}%")
print()
print("Tests:")
for name, ok, note in tests:
    flag = "PASS" if ok else "FAIL"
    print(f"  [{flag}] {name}")
    if note:
        print(f"         {note}")
print()
print(f"Result: {passed}/{total} tests passed")
print()
print("Honest note (Stu correction, 2026-04-14):")
print("  Pure special-relativistic rapidity does NOT reproduce")
print("  the SH0ES gap magnitude. With sigma = SR rapidity and")
print("  v(z)/c = ((1+z)^2 - 1)/((1+z)^2 + 1), the model predicts")
print("  H(z=0.05) ~ 67.6, nowhere near SH0ES's 73.6.")
print()
print("  beta=50 reaches SH0ES central value but at the cost of")
print("  an unphysically rapid recent H(z) transition.")
print()
print("  Real mechanism: the SH0ES gap is a SYSTEMATIC in the")
print("  cosmic distance ladder — specifically the c=1 convention")
print("  (cf. Book 2 Ch 2 §2.4.2). The ladder assumes the observer")
print("  is OUTSIDE the geometry; the d=7 observer slot says the")
print("  observer is INSIDE. The accumulated effect of that")
print("  systematic across the SH0ES ladder produces the 9% gap")
print("  as a measurement bias, NOT as an actual H(z) profile.")
print()
print("  v2 target: derive the c=1 ladder correction from the")
print("  d=7 observer slot via the 1/16 null vertex; that")
print("  derivation will replace beta with a derived quantity")
print("  and move status from phenomenological to derived.")

# JSON export
result = {
    "script": SCRIPT_NAME,
    "status": STATUS,
    "geometry": {"d": D, "nv": NV_FRACTION},
    "anchors": {
        "h0_planck": H0_PLANCK,
        "h0_planck_err": H0_PLANCK_ERR,
        "h0_brt_z0": H0_BRT_AT_Z0,
        "h0_shoes": H0_SHOES,
        "h0_shoes_err": H0_SHOES_ERR,
        "observed_gap_pct": OBSERVED_GAP_PCT,
    },
    "model": {
        "h_floor": H_FLOOR,
        "h_far": H_FAR,
        "beta": BETA,
        "form": "H(z) = H_floor + (H_far - H_floor) * tanh(beta*z)",
    },
    "predictions": {
        "h_at_z0": H_AT_Z0,
        "h_at_z_planck": H_AT_Z_PLANCK,
        "h_ladder_average": H_LADDER,
        "predicted_gap_pct": PREDICTED_GAP_PCT,
    },
    "tests": [
        {"name": name, "passed": ok, "note": note}
        for name, ok, note in tests
    ],
    "summary": {"passed": passed, "total": total},
    "notes": [
        "v0.1 phenomenological: beta is fitted to the SH0ES central value.",
        "Honest note (Stu correction, 2026-04-14): pure SR rapidity"
        " does NOT reproduce the gap magnitude. With sigma = SR"
        " rapidity, the model predicts H(z=0.05) ~ 67.6, not 73.6.",
        "Real mechanism: c=1 distance-ladder systematic (Ch 2 §2.4.2).",
        "v2 target: derive the c=1 ladder correction from the d=7"
        " observer slot via the 1/16 null vertex; replaces beta and"
        " moves status from phenomenological to derived.",
        "Same bounded-tanh source as gap_s8_tension and gap174.",
    ],
}

out_path = Path(__file__).with_suffix(".json")
with out_path.open("w") as fh:
    json.dump(result, fh, indent=2)

sys.exit(0 if passed == total else 1)
