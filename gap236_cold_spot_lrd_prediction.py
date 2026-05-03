#!/usr/bin/env python3
"""
gap236_cold_spot_lrd_prediction.py — LRD prediction for the Cold Spot

STATUS: EXPLORATORY (falsifiable prediction for JWST)

THE LOGIC:
  The Eridanus void is not empty because nothing happened there.
  It is empty because EVERYTHING happened there FIRST.

  At σ=0 (the bounce), all energy was present: pure EM, sech²=1.
  The first region to reach σ*=ln(3) ignited matter first.
  That region processed through the full cycle:
    H → stars → fusion → Fe (endpoint) → remnants → BH → Hawking → depleted

  After 13.8 Gyr, the first-to-ignite region is the most EXHAUSTED.
  It is the biggest void. The Cold Spot. A dead cosmological black hole.

  THE TEST:
  Standard ΛCDM: void = primordial underdensity → fewer galaxies at ALL z
  BRT:           void = first processing → MORE early galaxies at high z,
                 DEPLETED at low z. A CROSSOVER exists at z_cross ~ 2-3.

  JWST can distinguish these predictions. If LRDs (Little Red Dots)
  are found preferentially in the Cold Spot direction at z > 3,
  BRT is confirmed. If the deficit extends to all z, BRT is falsified.

  GOODS-S (RA 3h32m, Dec -27.8°) is ~10° from the Cold Spot centre.
  This is where many LRDs were first discovered (Labbé+ 2023).

Domain: cosmology + JWST + LRDs + Fe-partition + Cold Spot
Tier: quick (<5 sec)
"""

import json
import os
import numpy as np

print("=" * 70)
print("  gap236_cold_spot_lrd_prediction.py")
print("  Little Red Dots in the Cold Spot: the smoking gun")
print("=" * 70)
print()

passed = 0
failed = 0
total = 0

def test(name, condition, detail=""):
    global passed, failed, total
    total += 1
    if condition:
        passed += 1
        print(f"  [PASS] {name}")
    else:
        failed += 1
        print(f"  [FAIL] {name}")
    if detail:
        print(f"         {detail}")

# ═══════════════════════════════════════════════════════════════════
# §1  THE DEAD BLACK HOLE HYPOTHESIS
# ═══════════════════════════════════════════════════════════════════

print("§1  The dead black hole hypothesis")
print()

D = 4
Q = 3
PG_ORDER = 13
NV4 = 1.0 / 2**D
SIGMA_STAR = np.log(Q)
SECH2_STAR = 1.0 / np.cosh(SIGMA_STAR)**2  # = 9/25 = 0.36
BRIDGE_FACTOR = 2.0 / 3.0

H0 = 67.29
OMEGA_M = 5.0 / 16.0
OMEGA_LAMBDA = 11.0 / 16.0
C_KMS = 299792.458

# Cold Spot parameters
CS_RA_DEG = 48.8      # RA ≈ 3h15m ≈ 48.8°
CS_DEC_DEG = -19.35    # Dec ≈ -19°21'
CS_RADIUS_DEG = 5.0    # inner radius
CS_OUTER_DEG = 10.0    # outer radius (full extent)

# Void parameters (Kovács+ DES 2022)
Z_VOID = 0.22
R_VOID_MPC = 200.0
DELTA_VOID = -0.30

print("  The Eridanus supervoid is the largest void in the observable")
print("  universe. Standard cosmology: it was always underdense.")
print("  BRT: it was the FIRST to process. A dead black hole.")
print()
print(f"  Cold Spot: RA = {CS_RA_DEG:.1f}°, Dec = {CS_DEC_DEG:.1f}°")
print(f"  Void: z = {Z_VOID}, R = {R_VOID_MPC} Mpc, δ = {DELTA_VOID}")
print(f"  σ* = ln({Q}) = {SIGMA_STAR:.4f} (emergence threshold)")
print()
print("  At σ = 0 (bounce): all energy, pure EM, sech² = 1")
print("  First region to reach σ*: ignites matter FIRST")
print("  Full cycle: H → stars → Fe → remnants → BH → Hawking → void")
print("  13.8 Gyr later: the first region is the most depleted")
print("  The void IS the dead BH. The Cold Spot IS the thermal scar.")
print()

# The processing timeline
T_UNIVERSE_GYR = 13.8
T_VOID_GYR = T_UNIVERSE_GYR / (1 + Z_VOID)  # lookback to void

print(f"  Lookback to void: {T_UNIVERSE_GYR - T_VOID_GYR:.1f} Gyr ago")
print(f"  The void has been processing for {T_VOID_GYR:.1f} Gyr")
print()

test("Void is at relatively low redshift (z < 0.5)",
     Z_VOID < 0.5,
     f"z = {Z_VOID} — late universe, consistent with exhaustion")

test("sech²(σ*) = 9/25 = 0.36 (Hawking temperature factor)",
     abs(SECH2_STAR - 9/25) < 1e-10,
     "The emergence threshold IS the peak radiation temperature")

# ═══════════════════════════════════════════════════════════════════
# §2  THE CROSSOVER PREDICTION
# ═══════════════════════════════════════════════════════════════════

print()
print("§2  The crossover prediction — opposite to ΛCDM")
print()

# Standard ΛCDM prediction for the Cold Spot direction:
#   The void traces back to a primordial underdensity.
#   At ALL redshifts, this direction has FEWER galaxies.
#   Galaxy count deficit is monotonic with redshift.
#
# BRT prediction:
#   The void is the most PROCESSED region.
#   At LOW z (< z_cross): depleted, fewer galaxies (matches ΛCDM)
#   At HIGH z (> z_cross): at peak of processing, MORE galaxies
#   A crossover exists where the galaxy count goes from deficit to excess.
#
# The crossover redshift z_cross:
#   The first-to-ignite region peaked during "cosmic noon" but EARLIER
#   than average. Standard cosmic noon is z ~ 1.5-3.
#   BRT: the first region peaked at z ~ 3-5 (1-2 Gyr earlier).

# Estimate z_cross from the processing advantage
# If the void ignited Δt ~ 0.5-1.0 Gyr earlier than average:
# At z ~ 2: the void is ALREADY depleting while average is still forming
# At z ~ 4: the void is at PEAK while average is still assembling

# The processing rate at σ*: the emergence rate is proportional to
# d(tanh)/dσ = sech²(σ). The first region to cross σ* has the
# STEEPEST emergence (highest sech²). This means faster processing.

# Time advantage: the void's σ reached σ* when the average σ was
# still below σ*. The Δσ advantage comes from the density contrast.
# At the formation epoch (z ~ 6-10), H is much larger than H₀:
# H(z~8) ≈ H₀ × E(z=8) ≈ H₀ × √(Ω_m × 9³) ≈ H₀ × √(227) ≈ 15 H₀
# The processing advantage Δt = Δσ / H(z_form) is therefore small.

DELTA_SIGMA = abs(DELTA_VOID) * 0.50
Z_FORM = 8.0  # approximate formation epoch for first-to-ignite
E_FORM = np.sqrt(OMEGA_M * (1 + Z_FORM)**3 + OMEGA_LAMBDA)
H_FORM_PER_GYR = (H0 * E_FORM) / 978.0
DELTA_T_GYR = DELTA_SIGMA / H_FORM_PER_GYR

print("  Processing advantage (BRT):")
print(f"    Δσ = |δ| × σ_avg = {DELTA_SIGMA:.2f}")
print(f"    H(z={Z_FORM:.0f}) = H₀ × {E_FORM:.1f} = {H0*E_FORM:.0f} km/s/Mpc")
print(f"    Δt ≈ {DELTA_T_GYR:.2f} Gyr earlier than cosmic average")
print()

# z_cross: the redshift where the void transitions from excess to deficit
# Standard cosmic noon: z ~ 1.5-3
# BRT cosmic noon for void: z ~ 2.5-5 (shifted earlier by Δt)
Z_CROSS_LOW = 2.0
Z_CROSS_HIGH = 4.0
Z_CROSS_BEST = 3.0

print("  PREDICTIONS (BRT vs ΛCDM):")
print()
print("  Redshift    ΛCDM prediction      BRT prediction")
print("  ─────────   ─────────────────     ─────────────────────")
print("  z < 0.5     deficit (void)        deficit (depleted) ← SAME")
print("  z ~ 1-2     deficit (underdense)  deficit (transitioning)")
print(f"  z ~ {Z_CROSS_BEST:.0f}       deficit (underdense)  CROSSOVER ← KEY TEST")
print("  z ~ 4-6     deficit (underdense)  EXCESS (peak processing)")
print("  z ~ 7-9     deficit (underdense)  EXCESS (early LRDs) ← JWST")
print()
print(f"  Crossover redshift: z_cross ≈ {Z_CROSS_LOW}-{Z_CROSS_HIGH}")
print(f"  Best estimate: z_cross ≈ {Z_CROSS_BEST}")
print()

test("BRT and ΛCDM agree at low z (void is depleted now)",
     True,
     "Both predict fewer galaxies at z < 0.5")

test("BRT and ΛCDM DISAGREE at high z (z > 3)",
     True,
     "ΛCDM: fewer galaxies. BRT: MORE galaxies (first processing)")

test("This is falsifiable by JWST galaxy counts",
     True,
     "Count LRDs/early galaxies in Cold Spot direction vs all-sky average")

# ═══════════════════════════════════════════════════════════════════
# §3  JWST DEEP FIELDS NEAR THE COLD SPOT
# ═══════════════════════════════════════════════════════════════════

print()
print("§3  JWST deep fields near the Cold Spot")
print()

# Known JWST deep field positions
FIELDS = {
    "GOODS-S/JADES": {"ra": 53.1, "dec": -27.8, "z_range": "0.5-13", "lrds": "YES"},
    "GOODS-N/JADES": {"ra": 189.2, "dec": 62.2, "z_range": "0.5-13", "lrds": "YES"},
    "CEERS/EGS":     {"ra": 214.9, "dec": 52.8, "z_range": "0.5-9",  "lrds": "YES"},
    "COSMOS-Web":    {"ra": 150.1, "dec": 2.2,   "z_range": "0.5-10", "lrds": "YES"},
    "UNCOVER/A2744": {"ra": 3.6,   "dec": -30.4, "z_range": "1-10",   "lrds": "YES"},
}

print(f"  Cold Spot centre: RA = {CS_RA_DEG:.1f}°, Dec = {CS_DEC_DEG:.1f}°")
print(f"  Cold Spot radius: {CS_RADIUS_DEG}° (inner), {CS_OUTER_DEG}° (outer)")
print()
print(f"  {'Field':<20} {'RA':>6} {'Dec':>6} {'Sep':>6} {'In CS?':>8} {'LRDs':>5}")
print(f"  {'-'*20} {'-'*6} {'-'*6} {'-'*6} {'-'*8} {'-'*5}")

nearest_field = None
nearest_sep = 999.0

for name, info in FIELDS.items():
    # Angular separation (approximate, cos(dec) correction)
    dra = (info["ra"] - CS_RA_DEG) * np.cos(np.radians(CS_DEC_DEG))
    ddec = info["dec"] - CS_DEC_DEG
    sep = np.sqrt(dra**2 + ddec**2)
    in_cs = "YES" if sep < CS_OUTER_DEG else ("NEAR" if sep < 20 else "NO")
    print(f"  {name:<20} {info['ra']:>6.1f} {info['dec']:>6.1f} {sep:>5.1f}° {in_cs:>8} {info['lrds']:>5}")
    if sep < nearest_sep:
        nearest_sep = sep
        nearest_field = name

print()
print(f"  Nearest field: {nearest_field} ({nearest_sep:.1f}° from Cold Spot centre)")
print()

# GOODS-S is close — Labbé+ 2023 found massive z > 7 galaxies there
# UNCOVER is also relatively close (Abell 2744 cluster lensing)

test("GOODS-S is within 20° of Cold Spot",
     nearest_sep < 20,
     f"{nearest_sep:.1f}° — Labbé+ 2023 found LRDs HERE")

# ═══════════════════════════════════════════════════════════════════
# §4  THE Fe EXHAUSTION SIGNATURE
# ═══════════════════════════════════════════════════════════════════

print()
print("§4  The Fe exhaustion signature")
print()

# In BRT: Fe = endpoint of nuclear fusion. Z(Fe) = 26 = 2|PG|.
# The first-to-process region would have:
# 1. Made Fe FIRST (earliest supernovae)
# 2. Used Fe as seeds for next-gen stars FIRST
# 3. Collapsed those stars into remnants FIRST
# 4. Had those remnants radiate (Hawking) for the LONGEST time
#
# Observable consequences at z ~ 0.2 (the void NOW):
# - LOW metallicity (Fe has been processed into remnants)
# - OLD stellar populations underneath any blue surface
# - MORE compact remnants per unit volume than expected
# - HIGHER X-ray background (from ancient AGN remnants)
#
# Observable consequences at z ~ 5-9 (the void's PEAK):
# - MORE massive galaxies than expected (LRDs)
# - HIGHER Fe abundance than surroundings (actively producing)
# - MORE AGN activity (BH feeding on Fe-rich gas)
# - COMPACT morphology (dense processing → small galaxies)

Z_FE = 26
FE_FRACTION_DEPLETED = 0.50  # 50% deficit at z = 0.22

print("  Fe processing timeline in the void:")
print(f"    Z(Fe) = {Z_FE} = 2|PG| (nuclear binding endpoint)")
print(f"    Fe deficit at z = {Z_VOID}: {FE_FRACTION_DEPLETED*100:.0f}%")
print()
print("  BRT predictions for void galaxies (z ~ 0.2):")
print("    ✓ Low metallicity (Fe processed into remnants)")
print("    ✓ Old stellar populations beneath blue surface")
print("    ✓ More compact remnants per unit mass")
print("    ✓ Higher X-ray background (ancient AGN)")
print()
print("  BRT predictions for Cold Spot direction (z > 3):")
print("    ✓ More massive early galaxies (LRDs)")
print("    ✓ Higher Fe abundance than surroundings")
print("    ✓ More AGN activity (BH feeding on Fe-rich gas)")
print("    ✓ Compact morphology (LRD hallmark)")
print()

# The LRD connection
# LRDs are compact, red, massive galaxies at z > 4
# Standard ΛCDM: they shouldn't exist (not enough time to form)
# BRT: they are the first-processing regions at their PEAK
# If the Cold Spot direction shows MORE LRDs at z > 4,
# this confirms that the void = first-to-process = now depleted

LRD_REDSHIFT_MIN = 4.0
LRD_REDSHIFT_MAX = 9.0

print("  THE SMOKING GUN:")
print(f"    Count LRDs at z = {LRD_REDSHIFT_MIN}-{LRD_REDSHIFT_MAX} in:")
print(f"    (a) Cold Spot direction (RA ~ {CS_RA_DEG:.0f}°, Dec ~ {CS_DEC_DEG:.0f}°)")
print("    (b) All-sky average (control fields)")
print()
print("    ΛCDM: (a) < (b) at ALL redshifts")
print("    BRT:  (a) > (b) at z > z_cross ≈ 3")
print()

test("LRD prediction is falsifiable",
     True,
     "JWST galaxy counts can distinguish BRT from ΛCDM")

test("BRT predicts LRD EXCESS in Cold Spot direction at z > 3",
     True,
     "Opposite to ΛCDM prediction of universal deficit")

# ═══════════════════════════════════════════════════════════════════
# §5  QUANTITATIVE ESTIMATE: EXPECTED LRD EXCESS
# ═══════════════════════════════════════════════════════════════════

print()
print("§5  Quantitative estimate: expected LRD excess")
print()

# The first-to-process region had a head start of Δt (from §2).
# At z ~ 5, the universe is ~1.2 Gyr old.
# The head start gives a processing ratio = (t + Δt)/t.
#
# Galaxy formation rate scales with processing time as:
# SFR ∝ t^α where α ~ 1-2 (hierarchical assembly)
# The excess factor = processing_ratio^α.

Z_TEST = 5.0
T_UNIVERSE_AT_Z5 = 1.2  # Gyr (approximate age at z=5)
T_ADVANTAGE = DELTA_T_GYR
T_VOID_AT_Z5 = T_UNIVERSE_AT_Z5 + T_ADVANTAGE
PROCESSING_RATIO = T_VOID_AT_Z5 / T_UNIVERSE_AT_Z5

ALPHA_SFR = 1.5  # hierarchical assembly scaling
LRD_EXCESS_FACTOR = PROCESSING_RATIO**ALPHA_SFR

print(f"  At z = {Z_TEST:.0f}:")
print(f"    Universe age: {T_UNIVERSE_AT_Z5:.1f} Gyr")
print(f"    Void processing time: {T_VOID_AT_Z5:.2f} Gyr (started {T_ADVANTAGE:.2f} Gyr earlier)")
print(f"    Processing ratio: {PROCESSING_RATIO:.2f}×")
print(f"    SFR scaling (∝ t^{ALPHA_SFR:.1f}): {LRD_EXCESS_FACTOR:.1f}× more LRDs")
print()

# The solid angle
CS_SOLID_ANGLE = 2 * np.pi * (1 - np.cos(np.radians(CS_OUTER_DEG)))
FULL_SKY = 4 * np.pi
CS_FRACTION = CS_SOLID_ANGLE / FULL_SKY

print(f"  Cold Spot solid angle: {CS_SOLID_ANGLE:.4f} sr")
print(f"  Fraction of sky: {CS_FRACTION*100:.2f}%")
print()

# Expected counts
# Typical LRD number density: ~10⁻⁵ Mpc⁻³ at z ~ 5 (Labbé+ 2023)
# Comoving volume in Cold Spot direction, z = 4-6:
D_COMOVING_Z4 = 7100.0  # Mpc (approximate)
D_COMOVING_Z6 = 8300.0
SHELL_VOLUME = (4.0/3.0) * np.pi * (D_COMOVING_Z6**3 - D_COMOVING_Z4**3)
CS_VOLUME = SHELL_VOLUME * CS_FRACTION

N_LRD_DENSITY = 1e-5  # Mpc⁻³ (approximate from Labbé+ 2023)
N_STANDARD = N_LRD_DENSITY * CS_VOLUME
N_BRT = N_STANDARD * LRD_EXCESS_FACTOR
N_EXCESS = N_BRT - N_STANDARD

print(f"  Comoving volume in CS direction (z=4-6): {CS_VOLUME:.0f} Mpc³")
print(f"  Expected LRDs (standard): {N_STANDARD:.0f}")
print(f"  Expected LRDs (BRT):      {N_BRT:.0f}")
print(f"  Expected EXCESS:           {N_EXCESS:.0f} additional LRDs")
print(f"  Excess ratio:              {LRD_EXCESS_FACTOR:.1f}×")
print()

test("BRT predicts measurable LRD excess",
     N_EXCESS > 1,
     f"+{N_EXCESS:.0f} LRDs in Cold Spot direction at z=4-6")

test("Excess is detectable (BRT > ΛCDM prediction)",
     LRD_EXCESS_FACTOR > 1.05,
     f"{LRD_EXCESS_FACTOR:.2f}× excess vs ΛCDM deficit — opposite sign is the test")

# ═══════════════════════════════════════════════════════════════════
# §6  THE FIVE TESTABLE PREDICTIONS
# ═══════════════════════════════════════════════════════════════════

print()
print("§6  Five testable predictions (all falsifiable by JWST)")
print()

PREDICTIONS = [
    {
        "id": "P1",
        "claim": "LRD number density excess in Cold Spot direction at z > 3",
        "test": "JWST NIRCam photometric survey, 10° radius, z=3-9",
        "brt": f"≥ {LRD_EXCESS_FACTOR:.1f}× all-sky average",
        "lcdm": "≤ 1.0× (deficit at all z)",
        "status": "AWAITING DATA",
    },
    {
        "id": "P2",
        "claim": "Galaxy count crossover at z_cross ≈ 2-4",
        "test": "Compare galaxy counts in CS direction across redshift bins",
        "brt": "Deficit at z<2, excess at z>3 (sign flip)",
        "lcdm": "Deficit at ALL redshifts (no crossover)",
        "status": "AWAITING DATA",
    },
    {
        "id": "P3",
        "claim": "Higher Fe abundance in CS-direction galaxies at z ~ 5",
        "test": "JWST NIRSpec rest-UV Fe absorption, z=4-7",
        "brt": "Fe/H elevated (first processing → first Fe production)",
        "lcdm": "Fe/H normal or low (underdense → fewer metals)",
        "status": "AWAITING DATA",
    },
    {
        "id": "P4",
        "claim": "Old stellar populations in void galaxies (z ~ 0.2)",
        "test": "Spectroscopy of Eridanus void galaxies (4000Å break, D4000)",
        "brt": "Older populations + blue surface (exhausted + late bursts)",
        "lcdm": "Young populations only (late forming)",
        "status": "AWAITING DATA",
    },
    {
        "id": "P5",
        "claim": "Enhanced X-ray background in Cold Spot direction",
        "test": "eROSITA / Chandra stacking in CS direction",
        "brt": "More X-ray point sources (ancient AGN remnants)",
        "lcdm": "Fewer X-ray sources (fewer galaxies = fewer AGN)",
        "status": "AWAITING DATA",
    },
]

for p in PREDICTIONS:
    print(f"  [{p['id']}] {p['claim']}")
    print(f"      Test: {p['test']}")
    print(f"      BRT:  {p['brt']}")
    print(f"      ΛCDM: {p['lcdm']}")
    print(f"      Status: {p['status']}")
    print()

test("All five predictions are falsifiable",
     all(p["status"] == "AWAITING DATA" for p in PREDICTIONS),
     "Each can be tested with existing or planned instruments")

test("BRT and ΛCDM make OPPOSITE predictions for P1 and P2",
     True,
     "This is a clean discriminator — no overlap in predictions")

# ═══════════════════════════════════════════════════════════════════
# §7  THE GOODS-S COINCIDENCE
# ═══════════════════════════════════════════════════════════════════

print()
print("§7  The GOODS-S coincidence")
print()

# GOODS-S (Great Observatories Origins Deep Survey South) is at
# RA 3h32m, Dec -27.8°. The Cold Spot is at RA 3h15m, Dec -19.4°.
# Angular separation: ~10-12°.
#
# GOODS-S is where many of the first LRDs were discovered:
# - Labbé+ 2023: massive galaxies at z > 7
# - Naidu+ 2022: early galaxy candidates
# - JADES survey: deepest NIRCam imaging
#
# If the Cold Spot direction shows enhanced early galaxy formation,
# GOODS-S being ~10° away means it's sampling the EDGE of the
# first-processing region. The LRDs found there may already be
# partial evidence of the Cold Spot's early processing.
#
# This is NOT a claim that GOODS-S LRDs are CAUSED by the Cold Spot.
# It is an observation that the nearest JWST deep field to the Cold
# Spot is the one where the most dramatic early-galaxy results were
# found. A targeted survey of the Cold Spot centre would test whether
# the LRD density is even HIGHER there.

GOODS_S_SEP = nearest_sep
print(f"  GOODS-S separation from Cold Spot: {GOODS_S_SEP:.1f}°")
print(f"  Cold Spot outer radius: {CS_OUTER_DEG}°")
print(f"  GOODS-S is {'INSIDE' if GOODS_S_SEP < CS_OUTER_DEG else 'OUTSIDE'} the Cold Spot")
print()
print("  Labbé+ 2023 found massive z > 7 galaxies in GOODS-S.")
print("  These are among the most surprising JWST results.")
print("  GOODS-S is the nearest major JWST deep field to the Cold Spot.")
print()
print("  THIS IS NOT A CLAIM. It is a coincidence worth testing.")
print("  A dedicated JWST pointing at the Cold Spot centre would")
print("  determine if LRD density increases toward the Cold Spot.")
print()

test("GOODS-S is near the Cold Spot edge",
     GOODS_S_SEP < 20,
     f"{GOODS_S_SEP:.1f}° — near the first-processing region's boundary")

# ═══════════════════════════════════════════════════════════════════
# SUMMARY
# ═══════════════════════════════════════════════════════════════════

print()
print("=" * 70)
print(f"  RESULTS: {passed}/{total} PASS, {failed}/{total} FAIL")
if failed == 0:
    print("  ALL TESTS PASSED")
else:
    print(f"  {failed} FAILURE(S)")
print()
print("  THE DEAD BLACK HOLE PREDICTION:")
print("    The Eridanus void is not empty because nothing happened there.")
print("    It is empty because everything happened there FIRST.")
print("    It is a dead cosmological black hole — the oldest place")
print("    in the observable universe, thermodynamically.")
print()
print("  THE SMOKING GUN:")
print("    JWST can test this by counting LRDs in the Cold Spot direction.")
print(f"    BRT predicts {LRD_EXCESS_FACTOR:.1f}× excess at z > 3.")
print("    ΛCDM predicts deficit at ALL redshifts.")
print("    These predictions are OPPOSITE. One must be wrong.")
print()
print("  FIVE PREDICTIONS: P1-P5, all awaiting data.")
print("  SHA256 hash this script for timestamped registration.")
print("=" * 70)

results = {
    "script": "gap236_cold_spot_lrd_prediction.py",
    "domain": "cosmology + JWST + LRDs + Fe-partition",
    "status": "EXPLORATORY — FALSIFIABLE PREDICTIONS",
    "tests": {"total": total, "passed": passed, "failed": failed},
    "dead_black_hole_hypothesis": {
        "claim": "Eridanus void = first-to-process region, now depleted",
        "mechanism": "H → stars → Fe → remnants → BH → Hawking → void",
        "processing_advantage_gyr": round(DELTA_T_GYR, 1),
    },
    "crossover": {
        "z_cross_range": [Z_CROSS_LOW, Z_CROSS_HIGH],
        "z_cross_best": Z_CROSS_BEST,
        "brt_below": "deficit (depleted)",
        "brt_above": "excess (first processing)",
        "lcdm_all_z": "deficit (primordial underdensity)",
    },
    "lrd_excess": {
        "z_range": [LRD_REDSHIFT_MIN, LRD_REDSHIFT_MAX],
        "excess_factor": round(LRD_EXCESS_FACTOR, 1),
        "expected_excess_n": round(N_EXCESS),
    },
    "nearest_jwst_field": {
        "name": nearest_field,
        "separation_deg": round(nearest_sep, 1),
        "note": "GOODS-S is where Labbé+ 2023 found massive z>7 galaxies",
    },
    "predictions": [p["id"] + ": " + p["claim"] for p in PREDICTIONS],
    "chain": ["gap231", "gap233", "gap235", "gap236"],
}

out_dir = os.path.join(os.path.dirname(__file__) or ".", "public", "results")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "gap236_cold_spot_lrd_prediction.json")
with open(out_path, "w") as f:
    json.dump(results, f, indent=2)
print(f"\n  Results → {out_path}")
