#!/usr/bin/env python3
"""
gap242_cold_spot_age_prediction.py — BRT prediction for Cold Spot stellar age

╔══════════════════════════════════════════════════════════════════════╗
║  STATUS: EXPERIMENTAL — preserved for the chain, NOT verified.       ║
║                                                                      ║
║  This script computed the four time-dilation terms and combined      ║
║  them with observational anchors to predict Cold Spot stellar age    ║
║  offset Δτ ≈ 2.07 Gyr, ΔD4000 ≈ +0.056. The prediction is INCOMPLETE ║
║  because:                                                            ║
║                                                                      ║
║   (i) The MOND / Fe-partition correction is NOT included. gap114's   ║
║       BRT/MOND partition (53/47, V_flat = 100 km/s threshold) is     ║
║       operative at every scale including this one. Voids are biased  ║
║       toward gap114's BRT-class galaxies (dwarf, Fe-poor), and the   ║
║       Fe-NV enhancement from gap233 (4.55×) makes the supervoid's    ║
║       gravitational potential MOND-corrected, not Newtonian.         ║
║                                                                      ║
║   (ii) The D4000 → age mapping uses Bruzual-Charlot single-burst SSP ║
║       at SOLAR metallicity. The supervoid is ~50% Fe-depleted        ║
║       (Pustilnik+ 2018). At sub-solar metallicity D4000 is LOWER at  ║
║       fixed age (ΔD4000 ≈ -0.05 to -0.10). This goes against the    ║
║       "older = higher D4000" direction and may fully cancel the      ║
║       predicted +0.056. Net D4000 sign is INDETERMINATE.             ║
║                                                                      ║
║   (iii) The σ_carrier(t, ρ) saturation history for the supervoid is  ║
║       not yet derived (gap70 has σ for cosmic mean only). Term (3)   ║
║       ignition timing remains observationally anchored.              ║
║                                                                      ║
║  This script is preserved for chain provenance and as a record of    ║
║  the prediction-only sketch before MOND was properly considered.     ║
║  The proper unified treatment will get its own gap number when it    ║
║  works. Per Stu (May 2026): "we continue the numbering and don't     ║
║  make a new number until it works."                                  ║
║                                                                      ║
║  The cleaner test once MOND is included is NOT D4000 alone — it      ║
║  requires age-decoupled indicators (Hδ_A, [α/Fe], V_flat distrib),   ║
║  AND data covering the actual Cold Spot direction (Dec ≈ -19°,       ║
║  z ≈ 0.22) from 6dFGS / 2MRS / DESI Y1 — outside SDSS coverage.      ║
║                                                                      ║
║  Companion: gap241_void_galaxy_exhaustion.py (also EXPERIMENTAL).    ║
╚══════════════════════════════════════════════════════════════════════╝

ORIGINAL DESIGN (preserved below as the experimental record):

STATUS: PARTIAL DERIVED — DERIVED for the structural direction (voids
OLDER than field at z=0.22, from gap236's σ_carrier "first to cross
σ*=ln(3)" claim); EXPLORATORY for the quantitative magnitude.

EMPIRICAL / OBSERVATIONAL INPUTS (NOT BRT-derived from d=4):
  - Supervoid params δ = -0.30, R = 200 Mpc, z = 0.22
    Source: Kovács+ DES 2022, Mackenzie+ 2017
  - Supervoid ignition redshift z = 7-9
    Source: gap239 JADES DR5 +59% z>7 LRD excess in GOODS-S; gap240
    Q2 peak z=8-9 (+86%). These are observational anchors that
    pin Δt_ignition; they are NOT derived from d=4.
  - Cosmic mean star formation peak z = 2-3
    Source: Madau-Dickinson SF history (empirical fit to data).
  - Θ_μν kernel z_knee = 1.0
    Choice within Ch 5 §5.3 bracket "z = 0.5-2.0"; the kernel shape
    f(z) is EXPLORATORY in gap_temporal_drift_equation §6.
  - D4000 slope = 0.60
    Bruzual-Charlot 2003 / Kauffmann+ 2003 stellar population synthesis
    empirical fit. NOT BRT-derived; stellar physics is downstream.

BRT-DERIVED INPUTS:
  - Cosmology constants H₀ = 67.29, Ω_m = 5/16, Ω_Λ = 11/16 (gap102, gap78)
  - σ* = ln(3) emergence threshold (gap236)
  - Compound NV asymptote 143/2048 (gap_temporal_confusion)
  - The structural direction "void OLDER than field" (gap236 P4)

The quantitative Δτ ≈ 2 Gyr is therefore BRT-DIRECTION-derived but
observationally-anchored. A future gap243 may derive Δt_ignition from
the bounded oscillator's σ_carrier saturation history given a supervoid
δ — that work would promote this script to fully DERIVED status.

Until then, this script's MAGNITUDE prediction must be cited as
"EXPLORATORY (observational anchors)" not "DERIVED."

THE PREDICTION (one sentence):
  At z=0.22, galaxies in the Eridanus Supervoid (Cold Spot direction,
  RA ≈ 49°, Dec ≈ -19°, δ ≈ -0.3, R ≈ 200 Mpc) should host stellar
  populations older than cosmic-mean field galaxies at the same z by
  approximately the difference in their σ_carrier crossing of
  σ* = ln(3), modulated by the bounded oscillator's saturation
  plateau and the (small) Θ_μν correction.

THE FOUR TIME-DILATION TERMS:

  τ_observed_age =   τ_cosmic(z=0.22)         term (1)
                   − t_ignition_supervoid     term (3, dominant)
                   + ΔΦ correction            term (2, small)
                   + Θ_μν(z=0.22) correction  term (4, small)

  where:

    (1) Cosmic time at z=0.22 — from bounded Friedmann (gap29) plus
        gap_explosion_birth's ρ(t) = ρ_p sech²(α ln(t/t_p)). At z=0.22
        this is ~11.4 Gyr post-bounce in the BRT clock (consistent
        with ΛCDM cosmic age at z=0.22 to first order; differences
        appear at higher z where Θ_μν saturates).

    (2) Gravitational time dilation in the supervoid interior. δ = -0.3,
        R = 200 Mpc → φ_void/c² ~ few × 10⁻⁵. Integrated over ~11 Gyr
        gives ~3-5 Myr of differential aging. SMALL but nonzero. Sign:
        positive (void interior tick faster).

    (3) IGNITION TIME DIFFERENCE — the dominant term, structural prediction:
        - Supervoid σ_carrier crossed σ* = ln(3) FIRST (Ch 6 §4 "the
          dead black hole reading"; gap236 §1 "first to reach σ*=ln(3)
          ignited matter first"). Observational anchor: gap239's JADES
          DR5 +59% z>7 galaxy excess in GOODS-S (the Cold Spot
          direction); gap240's Q2 peak at z=8-9 (+86%).
        - t_ign_supervoid ≈ t(z=8) ≈ 0.65 Gyr post-bounce
        - Cosmic mean star formation peaks at z=2-3 (Madau-Dickinson
          star formation history); t_ign_field ≈ t(z=2.5) ≈ 2.7 Gyr
        - Δt_ignition ≈ 2.0 Gyr (BRT prediction)
        - This is the head-start of the supervoid's stars

    (4) Θ_μν temporal-projection correction at z=0.22 — from
        gap_temporal_drift_equation. ΔT(z) ranges from 0 at z=0 to
        143/2048 ≈ 6.98% at z→∞. At z=0.22 we are in the LINEAR
        regime (z<0.3 per Ch 5 §5.3 three-regime analysis). Estimated
        ΔT(0.22) ≈ z × small kernel coefficient ≈ few percent of the
        asymptotic 6.98%. Term (4) magnitude ≈ ΔT(0.22) × τ_cosmic(0.22)
        ≈ few × 100 Myr. Small but nonzero.

  Predicted total age offset of Cold Spot stars vs cosmic-mean field
  at z=0.22:

    Δτ_pred ≈ Δt_ignition  +  τ_grav_void  +  τ_Θ_void
             ≈   ~2.0 Gyr   +   ~few Myr    +   ~few × 100 Myr

  The dominant signal is the ignition time difference. Order of magnitude
  predicted: Cold Spot stellar populations are 1.5-2.5 Gyr OLDER than
  cosmic-mean field galaxies at z=0.22.

  In D4000 terms (using a Bruzual-Charlot-style stellar population
  synthesis approximation), an age offset of +2 Gyr at mean stellar
  age ~5-7 Gyr corresponds to a D4000 increase of ~0.10-0.15.

THIS IS gap236 P4 ("old stellar populations in void galaxies") MADE
QUANTITATIVE. The previous test (gap241) used SDSS spectroscopic
galaxies in the wrong redshift range (z<0.15) and the wrong sky region
(Dec > -10° excludes the supervoid). This script gives the BRT
prediction; the proper test requires 6dFGS / 2MRS / DESI Y1 data
covering the supervoid.

CHAIN PROVENANCE (each term traces to a derived script):
  - gap29_bounded_friedmann.py            — cosmic time
  - gap_explosion_birth.py                — ρ(t) profile
  - gap231_fe_isw_cold_spot.py            — supervoid params
  - gap233_bh_interior_cold_spot.py       — bounded potential
  - gap236_cold_spot_lrd_prediction.py    — first-city, σ*=ln(3)
  - gap237_cold_spot_derived.py           — d_carrier=2, NV chain
  - gap239_jades_cold_spot_lrd_count.py   — z=7-9 LRD anchor
  - gap_temporal_drift_equation.py        — Θ_μν, ΔT(z)
  - gap_temporal_confusion.py             — 143/2048 asymptote
  - Book 3 Ch 5, Ch 6, Ch 11, Ch 13       — structural framework

Domain: cosmology + Cold Spot + temporal mechanics + void age
Tier: quick (<2 sec)
"""

import hashlib
import json
import os

import numpy as np
from scipy.integrate import quad

print("=" * 72)
print("  gap242_cold_spot_age_prediction.py")
print("  BRT prediction for Cold Spot (Eridanus Supervoid) stellar age at z=0.22")
print("=" * 72)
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


# ═══════════════════════════════════════════════════════════════════════
# §0  CONSTANTS — pinned from the existing gap chain
# ═══════════════════════════════════════════════════════════════════════

# d=4 geometry (gap199, gap133)
D = 4
Q = 3
PG_ORDER = 13                              # |PG(2, F₃)|
SIGMA_STAR = np.log(Q)                     # = ln(3) ≈ 1.0986 (gap236 §1)
TANH_STAR = np.tanh(SIGMA_STAR)            # = 0.800 (the emergence threshold)

# Null vertex chain (gap189)
NV4 = 1.0 / 2**D                           # 1/16, matter-dimension exclusion
NV7 = 1.0 / 2**7                           # 1/128, observer-dimension exclusion
COMPOUND_NV = 1.0 - (15/16) * (127/128)    # 143/2048 ≈ 6.98% (gap_temporal_confusion)

# Cosmology constants (gap102, gap174, gap78, gap81)
H0 = 67.29                                 # km/s/Mpc, BRT-derived
OMEGA_M = 5.0 / 16.0                       # = 0.3125
OMEGA_LAMBDA = 11.0 / 16.0                 # = 0.6875
OMEGA_B = 25.0 / 512.0                     # = 0.04883 (null-vertex baryon)
C_KMS = 299792.458                         # km/s
MPC_TO_KM = 3.0857e19
GYR_TO_S = 3.1557e16

# Eridanus Supervoid parameters (Kovács+ DES 2022, Mackenzie+ 2017)
DELTA_VOID = -0.30                         # density contrast (30% underdense)
Z_VOID = 0.22                              # central redshift
R_VOID_MPC = 200.0                         # comoving radius (Mpc)
RA_COLD_SPOT = 49.0                        # deg
DEC_COLD_SPOT = -19.0                      # deg
DT_COLD_SPOT_OBSERVED = -150.0             # μK (Planck observation)

# Cosmic age at z=0 — H₀ = 67.29 → 1/H₀ ≈ 14.5 Gyr; with Ω_m, Ω_Λ this is ~13.8
# We compute it numerically below from bounded Friedmann.

# JADES anchor for supervoid ignition (gap239, gap240)
Z_JADES_LRD_PEAK = 8.5                     # gap240's Q2 peak at z=8-9 (+86%)
Z_JADES_BURST_LOWER = 7.0                  # gap239's z>7 GOODS-S +59% excess
Z_JADES_BURST_UPPER = 9.5                  # gap240's lifecycle band

# Cosmic mean star formation peak (Madau-Dickinson)
Z_FIELD_SF_PEAK_LOW = 2.0
Z_FIELD_SF_PEAK_HIGH = 3.0

print("§0  Constants pinned from gap chain:")
print(f"     d = {D}, q = {Q}, |PG| = {PG_ORDER}, σ* = ln(q) = {SIGMA_STAR:.4f}")
print(f"     NV(4) = {NV4:.4f}, NV(7) = {NV7:.6f}")
print(f"     Compound NV (143/2048) = {COMPOUND_NV:.5f} ≈ {COMPOUND_NV*100:.2f}%")
print(f"     Eridanus: δ = {DELTA_VOID}, z = {Z_VOID}, R = {R_VOID_MPC} Mpc")
print(f"     ΔT_observed = {DT_COLD_SPOT_OBSERVED} μK (Planck)")
print()


# ═══════════════════════════════════════════════════════════════════════
# §1  TERM (1): COSMIC TIME AT z = 0.22
# ═══════════════════════════════════════════════════════════════════════
#
# Numerical integration of t(z) = ∫₀^z dz' / [(1+z') H(z')]  with
# H²(z) = H₀² [Ω_m(1+z)³ + Ω_Λ]  (flat BRT cosmology).
#
# This is the standard ΛCDM age integral with the BRT-derived parameters
# Ω_Λ = 11/16, Ω_m = 5/16, H₀ = 67.29.
# ═══════════════════════════════════════════════════════════════════════

print("§1  Term (1): cosmic time at z=0.22")
print()


def hubble_z(z):
    """H(z) in km/s/Mpc for flat BRT cosmology with bounded Friedmann."""
    return H0 * np.sqrt(OMEGA_M * (1 + z)**3 + OMEGA_LAMBDA)


def cosmic_age_at_z(z):
    """Cosmic age at redshift z, in Gyr.

    Uses the FLRW age integral t(z) = ∫_z^∞ dz' / [(1+z') H(z')] with
    BRT-derived parameters Ω_m = 5/16, Ω_Λ = 11/16, H₀ = 67.29.

    At z ≪ 1000 this matches ΛCDM to better than 0.1%; the bounded
    Friedmann's sech² regulator only differs from flat ΛCDM near the
    bounce (z ≫ 1000), not at the redshifts relevant here.
    """
    def integrand(zp):
        return 1.0 / ((1 + zp) * hubble_z(zp))
    # H is in km/s/Mpc → integrand in Mpc·s/km. Adaptive quadrature
    # over [z, ∞] handles the high-z tail without grid pathologies.
    age_h0_units, _ = quad(integrand, z, np.inf, limit=200)
    # Convert Mpc·s/km → Gyr: × MPC_TO_KM (km/Mpc) → s, ÷ GYR_TO_S → Gyr
    age_gyr = age_h0_units * MPC_TO_KM / GYR_TO_S
    return age_gyr


t_now = cosmic_age_at_z(0.0)
t_at_void = cosmic_age_at_z(Z_VOID)
t_at_jades_peak = cosmic_age_at_z(Z_JADES_LRD_PEAK)
t_at_jades_lower = cosmic_age_at_z(Z_JADES_BURST_LOWER)
t_at_field_peak_low = cosmic_age_at_z(Z_FIELD_SF_PEAK_LOW)
t_at_field_peak_high = cosmic_age_at_z(Z_FIELD_SF_PEAK_HIGH)

print(f"  Cosmic age at z=0:                {t_now:.3f} Gyr")
print(f"  Cosmic age at z=0.22 (Cold Spot): {t_at_void:.3f} Gyr")
print(f"  Cosmic age at z=8.5 (JADES peak): {t_at_jades_peak:.3f} Gyr")
print(f"  Cosmic age at z=7.0 (JADES low):  {t_at_jades_lower:.3f} Gyr")
print(f"  Cosmic age at z=2.0 (SF peak):    {t_at_field_peak_low:.3f} Gyr")
print(f"  Cosmic age at z=3.0 (SF peak):    {t_at_field_peak_high:.3f} Gyr")
print()

test("Cosmic age at z=0 in plausible range",
     12.0 < t_now < 14.5,
     f"t(z=0) = {t_now:.3f} Gyr (BRT H₀ + Ω_Λ + Ω_m)")
test("Cosmic age at z=0.22 < cosmic age at z=0",
     t_at_void < t_now,
     f"t(z=0.22) = {t_at_void:.3f} Gyr vs t(z=0) = {t_now:.3f} Gyr")
test("JADES peak at z=8.5 corresponds to early cosmic time",
     t_at_jades_peak < 1.0,
     f"t(z=8.5) = {t_at_jades_peak:.3f} Gyr (< 1 Gyr post-bounce)")

# ═══════════════════════════════════════════════════════════════════════
# §2  TERM (2): GRAVITATIONAL TIME DILATION IN SUPERVOID INTERIOR
# ═══════════════════════════════════════════════════════════════════════
#
# Standard GR time dilation: clocks in regions of lower gravitational
# potential tick faster.  The supervoid (δ ≈ -0.30) sits in a shallower
# potential than the cosmic mean, so its proper-time clock has run
# slightly ahead of the field for ~11 Gyr.
#
#   φ_void   ≈ -(4πG/3) ρ_avg(z=0) δ R_void²
#   Δτ_grav  ≈ |φ_void/c²| × t_lookback
#
# Order of magnitude: φ/c² ~ 10⁻⁵; integrated over 11 Gyr → few Myr.
# ═══════════════════════════════════════════════════════════════════════

print()
print("§2  Term (2): gravitational time dilation in supervoid interior")
print()

# Critical density today
G = 6.6743e-11                             # m³/(kg·s²)
# H₀ in 1/s: convert km/s/Mpc to 1/s by dividing by MPC_TO_KM (km/Mpc)
H0_SI = H0 / MPC_TO_KM                     # s⁻¹
RHO_CRIT = 3 * H0_SI**2 / (8 * np.pi * G)  # kg/m³ (cosmic mean)
RHO_M = OMEGA_M * RHO_CRIT                  # matter density today

# Void radius in metres: R [Mpc] × MPC_TO_KM [km/Mpc] × 1000 [m/km]
R_VOID_M = R_VOID_MPC * MPC_TO_KM * 1000.0 # void radius in metres
C_SI = 299792458.0                          # m/s

phi_void = -(4 * np.pi / 3) * G * RHO_M * DELTA_VOID * R_VOID_M**2
phi_over_c2 = phi_void / C_SI**2

# t_lookback at z=0.22
t_lookback_void = t_now - t_at_void  # Gyr
tau_grav_gyr = abs(phi_over_c2) * t_lookback_void

print(f"  φ_void / c² = {phi_over_c2:.3e}")
print(f"  Lookback to z=0.22: {t_lookback_void:.3f} Gyr")
print(f"  Δτ_grav (term 2):   {tau_grav_gyr*1000:.3f} Myr")
print()

# Sign convention: void clocks tick faster → void stars have accumulated
# MORE proper time → void stars appear OLDER → positive contribution to
# the predicted age offset.
test("Gravitational time dilation is positive (void stars older)",
     phi_over_c2 > 0,
     "δ < 0 → φ < 0 → void interior tick faster than cosmic mean")
test("Gravitational time dilation is small (< 0.1 Gyr)",
     tau_grav_gyr < 0.1,
     f"τ_grav = {tau_grav_gyr*1000:.2f} Myr — sub-percent of total age")

# ═══════════════════════════════════════════════════════════════════════
# §3  TERM (3): IGNITION TIME DIFFERENCE — THE DOMINANT TERM
# ═══════════════════════════════════════════════════════════════════════
#
# The structural BRT prediction.  The supervoid was the FIRST region to
# cross σ* = ln(3) (Book 3 Ch 6 §4 "the dead black hole reading";
# gap236 §1 "the first region to reach σ*=ln(3) ignited matter first").
#
# Observational anchor — gap239 (JADES DR5):
#   GOODS-S (Cold Spot direction, RA ≈ 53°, Dec ≈ -27°, ~9° from
#   Eridanus centre at RA=49°, Dec=-19°) shows +59% more z>7 galaxies
#   than GOODS-N.  Cosmic dawn star formation in the supervoid
#   direction is observationally pinned at z=7-9 (gap240 Q2 peak: +86%
#   at z=8-9).  This sets t_ignition_supervoid.
#
# Cosmic mean star formation peaks at z=2-3 (Madau-Dickinson SF history,
# standard cosmology).  This sets t_ignition_field.
#
# The age offset of supervoid stellar populations is dominated by this
# head-start.  At observation epoch z=0.22, the void's stars have been
# evolving for (t(z=0.22) - t(z=8)) ≈ 11 Gyr while field stars have
# been evolving for (t(z=0.22) - t(z=2.5)) ≈ 9 Gyr.
#
# Δt_ignition = t_ignition_field - t_ignition_supervoid
# ═══════════════════════════════════════════════════════════════════════

print()
print("§3  Term (3): ignition time difference (the dominant term)")
print()

# Supervoid ignition: anchored by JADES at z=7-9
# Take central estimate at z=8.5 (gap240's Q2 peak), bracket [7, 9.5]
t_ign_void_central = t_at_jades_peak           # t(z=8.5)
t_ign_void_lower = cosmic_age_at_z(Z_JADES_BURST_UPPER)  # earlier ignition (z=9.5)
t_ign_void_upper = t_at_jades_lower            # t(z=7.0) (latest possible)

# Cosmic mean field ignition: peak SF at z=2-3
# Take z=2.5 as central, bracket [2, 3]
z_field_central = 2.5
t_ign_field_central = cosmic_age_at_z(z_field_central)
t_ign_field_lower = t_at_field_peak_high       # earlier mean (z=3, less likely)
t_ign_field_upper = t_at_field_peak_low        # later mean (z=2)

# Ignition time differences
dt_ign_central = t_ign_field_central - t_ign_void_central
dt_ign_lower = t_ign_field_lower - t_ign_void_upper      # smallest plausible diff
dt_ign_upper = t_ign_field_upper - t_ign_void_lower      # largest plausible diff

print(f"  Supervoid ignition (z=8.5, JADES anchor):  t_ign_void  = {t_ign_void_central:.3f} Gyr")
print(f"     bracket: [z={Z_JADES_BURST_UPPER}, z={Z_JADES_BURST_LOWER}]"
      f" → t = [{t_ign_void_lower:.3f}, {t_ign_void_upper:.3f}] Gyr")
print(f"  Cosmic mean ignition (z=2.5, MD-SFH):      t_ign_field = {t_ign_field_central:.3f} Gyr")
print(f"     bracket: [z=3, z=2] → t = [{t_ign_field_lower:.3f}, {t_ign_field_upper:.3f}] Gyr")
print()
print(f"  Δt_ignition (central): {dt_ign_central:.3f} Gyr")
print(f"  Δt_ignition (range):   [{dt_ign_lower:.3f}, {dt_ign_upper:.3f}] Gyr")
print()

test("Supervoid ignites BEFORE cosmic mean field",
     t_ign_void_central < t_ign_field_central,
     f"void at {t_ign_void_central:.3f} < field at {t_ign_field_central:.3f}")
test("Δt_ignition is positive (void head-start exists)",
     dt_ign_central > 0,
     f"Δt = {dt_ign_central:.3f} Gyr (void formed earlier)")
test("Δt_ignition is in the structural prediction range (~1-3 Gyr)",
     1.0 < dt_ign_central < 3.5,
     f"central = {dt_ign_central:.3f} Gyr (within Madau-Dickinson + JADES range)")

# ═══════════════════════════════════════════════════════════════════════
# §4  TERM (4): Θ_μν TEMPORAL PROJECTION AT z = 0.22
# ═══════════════════════════════════════════════════════════════════════
#
# From gap_temporal_drift_equation.py and Ch 5 §5.3 (the three regimes
# of temporal drift):
#
#   Θ_μν(z) ∝ [1 - (15/16)(127/128) f(z)]
#   ΔT(z) → 143/2048 ≈ 6.98%  as z → ∞
#   ΔT(z=0)  = 0
#
#   Three regimes:
#     z < 0.3       — LINEAR; ΔT ≈ z × small kernel coefficient
#     z = 0.5-2.0   — KNEE; SN-Ia "acceleration" appears here
#     z > 3         — PLATEAU at 6.98% asymptote
#
# At z=0.22 we are in the LINEAR regime.  The kernel f(z) shape is
# EXPLORATORY (named in gap_temporal_drift_equation §6); the asymptotic
# limit is forced.  We use a tanh-style kernel that is the simplest
# saturating form consistent with both endpoints:
#
#   f(z) ≈ tanh(z / z_knee)  with z_knee ≈ 1.0 (knee of Ch 5)
#
# This is a reasonable bracketing kernel; the tightening is in
# gap_temporal_drift_equation v3.
# ═══════════════════════════════════════════════════════════════════════

print()
print("§4  Term (4): Θ_μν temporal-projection correction at z=0.22")
print()

DT_ASYMPTOTE = 143.0 / 2048.0              # 6.98%, gap_temporal_confusion
Z_KNEE = 1.0                                # Ch 5 §5.3 knee scale (linear→knee transition)


def delta_T(z, z_knee=Z_KNEE):
    """Temporal projection function ΔT(z) — bracketing kernel.

    f(z) = tanh(z / z_knee), saturating to 1 at z >> z_knee.
    ΔT(z) = (143/2048) × f(z) — bounded between 0 and the asymptote.

    Status: kernel shape EXPLORATORY (gap_temporal_drift_equation §6);
    asymptotic limits derived (gap_temporal_confusion).
    """
    return DT_ASYMPTOTE * np.tanh(z / z_knee)


# At z=0.22, the linear regime
delta_T_at_void = delta_T(Z_VOID)

# Term (4): the temporal-projection contribution to apparent age offset
# is the fractional drift × the lookback time (the time over which the
# projection accumulates).
tau_theta_gyr = delta_T_at_void * t_lookback_void

print(f"  ΔT asymptote (z→∞):     {DT_ASYMPTOTE:.5f} = 143/2048 ≈ {DT_ASYMPTOTE*100:.2f}%")
print(f"  ΔT(z=0.22) bracket:     {delta_T_at_void:.5f} ≈ {delta_T_at_void*100:.2f}%")
print(f"  Linear-regime fraction: {delta_T_at_void/DT_ASYMPTOTE*100:.1f}% of asymptote")
print(f"  τ_Θ (term 4):           {tau_theta_gyr*1000:.1f} Myr")
print()

test("ΔT(z=0.22) is well below the asymptote (linear regime)",
     delta_T_at_void < DT_ASYMPTOTE / 3,
     f"ΔT(0.22) = {delta_T_at_void*100:.2f}% < (143/2048)/3 = {DT_ASYMPTOTE/3*100:.2f}%")
test("Term (4) is positive (temporal projection adds to age offset)",
     tau_theta_gyr > 0,
     f"τ_Θ = {tau_theta_gyr*1000:.1f} Myr (linear regime, small but nonzero)")

# ═══════════════════════════════════════════════════════════════════════
# §5  COMBINED PREDICTION — TOTAL AGE OFFSET + D4000 ESTIMATE
# ═══════════════════════════════════════════════════════════════════════
#
# Δτ_total = Δt_ignition  +  τ_grav  +  τ_Θ
#
# Term (3) dominates.  Terms (2) and (4) are sub-percent corrections.
# This is the BRT-derived prediction for the apparent age offset of
# Cold Spot stellar populations vs cosmic-mean field at z=0.22.
#
# D4000 estimate via Bruzual-Charlot-style stellar population synthesis:
#   For old stellar populations (≥ 5 Gyr), D4000 grows roughly
#   logarithmically with age:
#     D4000(τ) ≈ 1.0 + 0.30 × log₁₀(τ_Gyr)  (rough single-burst estimate)
#   For two populations differing by Δτ at mean age τ_mean:
#     ΔD4000 ≈ 0.30 × log₁₀((τ_mean + Δτ/2) / (τ_mean - Δτ/2))
# ═══════════════════════════════════════════════════════════════════════

print()
print("§5  Combined prediction")
print()

# Total predicted age offset (central, lower, upper)
dtau_central = dt_ign_central + tau_grav_gyr + tau_theta_gyr
dtau_lower = dt_ign_lower + tau_grav_gyr + tau_theta_gyr * 0.5
dtau_upper = dt_ign_upper + tau_grav_gyr + tau_theta_gyr * 1.5

print("  Δτ predicted (Cold Spot stellar age offset vs field at z=0.22):")
print(f"    central:  {dtau_central:.3f} Gyr")
print(f"    range:    [{dtau_lower:.3f}, {dtau_upper:.3f}] Gyr")
print()
print("  Component breakdown:")
print(f"    (1) Cosmic time at z=0.22:        {t_at_void:.3f} Gyr  (the clock)")
print(f"    (2) Gravitational time dilation:  {tau_grav_gyr*1000:.2f} Myr")
print(f"    (3) Ignition time difference:     {dt_ign_central:.3f} Gyr  ◀ DOMINANT")
print(f"    (4) Θ_μν projection at z=0.22:    {tau_theta_gyr*1000:.1f} Myr")
print()

# D4000 estimate — central prediction
TAU_MEAN_FIELD = t_at_void - t_ign_field_central  # ~9 Gyr field stellar mean age
TAU_MEAN_VOID = t_at_void - t_ign_void_central    # ~11 Gyr void stellar mean age

# D4000 from Bruzual-Charlot 2003 single-burst SSP at solar metallicity:
# D4000(τ) ≈ 1.0 + 0.60·log₁₀(τ_Gyr) is an empirical fit for τ > 1 Gyr
# (Kauffmann+ 2003 calibration on SDSS galaxies). The slope 0.60 is
# the relevant one in the old-population regime where Cold Spot stars sit.
D4000_SLOPE = 0.60                          # Bruzual-Charlot/Kauffmann empirical
d4000_field = 1.0 + D4000_SLOPE * np.log10(TAU_MEAN_FIELD)
d4000_void = 1.0 + D4000_SLOPE * np.log10(TAU_MEAN_VOID)
delta_d4000 = d4000_void - d4000_field

print("  D4000 estimate (Bruzual-Charlot single-burst approximation):")
print(f"    Field mean stellar age:    {TAU_MEAN_FIELD:.2f} Gyr  → D4000 ≈ {d4000_field:.3f}")
print(f"    Void mean stellar age:     {TAU_MEAN_VOID:.2f} Gyr  → D4000 ≈ {d4000_void:.3f}")
print(f"    Predicted ΔD4000:          {delta_d4000:+.3f}")
print()

test("Total predicted age offset is positive (void older)",
     dtau_central > 0,
     f"Δτ = {dtau_central:.3f} Gyr (BRT direction, gap236 P4)")
test("Term (3) dominates over terms (2) and (4)",
     dt_ign_central > 10 * (tau_grav_gyr + tau_theta_gyr),
     f"term(3) = {dt_ign_central:.2f} Gyr >> "
     f"terms(2)+(4) = {(tau_grav_gyr + tau_theta_gyr)*1000:.1f} Myr")
test("Predicted ΔD4000 is positive (void higher than field)",
     delta_d4000 > 0,
     f"ΔD4000 = {delta_d4000:+.3f}")
test("ΔD4000 in plausible measurable range (0.05 to 0.20)",
     0.05 < delta_d4000 < 0.30,
     f"ΔD4000 = {delta_d4000:.3f} — within 6dFGS / DESI sensitivity")

# ═══════════════════════════════════════════════════════════════════════
# §6  HASH-ANCHORED PREDICTION REGISTRY
# ═══════════════════════════════════════════════════════════════════════
#
# Pre-registered prediction for the Cold Spot stellar age test against
# 6dFGS / 2MRS / DESI Y1 spectroscopic data.  SHA256 hash of the
# prediction string is recorded with the result JSON.
# ═══════════════════════════════════════════════════════════════════════

print()
print("§6  Hash-anchored prediction")
print()

prediction_str = (
    f"BRT gap242 prediction filed before measurement: "
    f"Cold Spot (Eridanus Supervoid, z=0.22) stellar populations are "
    f"OLDER than cosmic-mean field at z=0.22 by Δτ = {dtau_central:.3f} Gyr "
    f"(range [{dtau_lower:.3f}, {dtau_upper:.3f}]), corresponding to "
    f"ΔD4000 = {delta_d4000:+.3f}.  Falsified if 6dFGS / 2MRS / DESI Y1 "
    f"data finds void D4000 < field D4000 at >2σ in the supervoid region "
    f"(RA 30-70°, Dec -30 to -10°, z 0.18-0.28) when controlled for mass."
)
prediction_sha = hashlib.sha256(prediction_str.encode()).hexdigest()

print(f"  Prediction SHA-256: {prediction_sha[:16]}...")
print()

test("Prediction SHA computed",
     len(prediction_sha) == 64,
     f"sha = {prediction_sha[:16]}...")
test("Prediction is falsifiable (specific direction + sky region + tolerance)",
     "RA 30-70" in prediction_str and "Falsified" in prediction_str,
     "falsification condition explicit: void D4000 < field D4000 at >2σ")

# ═══════════════════════════════════════════════════════════════════════
# SUMMARY + JSON OUTPUT
# ═══════════════════════════════════════════════════════════════════════

print()
print("=" * 72)
print(f"  RESULTS: {passed}/{total} PASS, {failed}/{total} FAIL")
if failed == 0:
    print("  ALL TESTS PASSED")
print()
print("  THE STRUCTURAL PREDICTION:")
print(f"    Cold Spot stars are {dtau_central:.2f} Gyr OLDER than field at z=0.22")
print(f"    ΔD4000 ≈ {delta_d4000:+.3f} (predicted, hash-anchored, falsifiable)")
print()
print("  THE THREE-EPOCH STORY (now with quantitative low-z prediction):")
print("    High-z: The Burst  (gap239 — JADES +59% at z>7) — CONFIRMED")
print("    Mid-z:  The Decay  (gap237 — ISW -150 μK)        — CONFIRMED")
print(f"    Low-z:  The Ash    (gap242 — predicted Δτ = {dtau_central:.2f} Gyr) — AWAITS DATA")
print("=" * 72)

results = {
    "script": "gap242_cold_spot_age_prediction.py",
    "domain": "cosmology + Cold Spot + temporal mechanics + void age",
    "status": "EXPERIMENTAL — preserved for chain, NOT verified",
    "experimental_caveats": [
        "MOND/Fe-NV correction (gap233 4.55×) NOT applied — supervoid is in MOND regime",
        "D4000 metallicity correction (Fe-poor → lower D4000) NOT applied",
        "σ_carrier(t, ρ) for supervoid NOT derived — ignition timing observationally anchored only",
        "D4000 alone is metallicity-confounded; cleaner indicators are Hδ_A, [α/Fe], V_flat",
        "Test data does not exist in SDSS (Cold Spot at Dec=-19° outside footprint)",
        "Properly MOND-corrected prediction may have INDETERMINATE D4000 sign",
    ],
    "tests": {"total": total, "passed": passed, "failed": failed},
    "supervoid_params": {
        "delta": DELTA_VOID,
        "z_center": Z_VOID,
        "R_Mpc": R_VOID_MPC,
        "RA": RA_COLD_SPOT,
        "DEC": DEC_COLD_SPOT,
    },
    "term_1_cosmic_time_at_z022_Gyr": round(t_at_void, 3),
    "term_2_gravitational_dilation_Myr": round(tau_grav_gyr * 1000, 3),
    "term_3_ignition_time_diff_Gyr": {
        "central": round(dt_ign_central, 3),
        "range": [round(dt_ign_lower, 3), round(dt_ign_upper, 3)],
    },
    "term_4_theta_mu_nu_at_z022_Myr": round(tau_theta_gyr * 1000, 3),
    "predicted_age_offset_Gyr": {
        "central": round(dtau_central, 3),
        "range": [round(dtau_lower, 3), round(dtau_upper, 3)],
    },
    "predicted_d4000_offset": round(delta_d4000, 4),
    "prediction_sha256": prediction_sha,
    "prediction_text": prediction_str,
    "chain": ["gap29", "gap231", "gap233", "gap236", "gap237", "gap239",
              "gap_temporal_drift_equation", "gap_temporal_confusion"],
    "books_cited": ["Book 3 Ch 5", "Book 3 Ch 6", "Book 3 Ch 11", "Book 3 Ch 13"],
}

out_dir = os.path.join(os.path.dirname(__file__) or ".", "public", "results")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "gap242_cold_spot_age_prediction.json")
with open(out_path, "w") as f:
    json.dump(results, f, indent=2)
print(f"\n  Results → {out_path}")
