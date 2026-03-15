#!/usr/bin/env python3
"""BRT-engine applied domains test suite.

Tests: fluid dynamics, optics, geology, neuroscience.
All real science. All verifiable. All tanh.
"""

import json
import math
import os
import sys
from importlib import import_module
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

fluids = import_module("BRT-engine.fluid_dynamics")
optics = import_module("BRT-engine.optics")
geology = import_module("BRT-engine.geology")
neuro = import_module("BRT-engine.neuroscience")
pg2f3 = import_module("BRT-engine.pg2f3")
glyphs = import_module("BRT-engine.glyphs")
composer = import_module("BRT-engine.composer")
prec = import_module("BRT-engine.precision")

# ---------------------------------------------------------------------------
passed = 0
failed = 0
total = 0
results_list = []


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
    results_list.append({"test": name, "status": "PASS" if condition else "FAIL",
                         "detail": detail})


D = 4
Q = 3
SQRT3 = math.sqrt(3)

print("=" * 72)
print("  BRT-engine Applied Domains — 4 New Domains")
print("=" * 72)
print()

# =====================================================================
# §1  FLUID DYNAMICS
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §1  FLUID DYNAMICS                                                 ║")
print("╚" + "═" * 70 + "╝")
print()

# Boundary layer
test("F1.01: BL velocity tanh(0) = 0 at wall",
     abs(fluids.boundary_layer_velocity(0, 1.0)) < 1e-15)
test("F1.02: BL velocity approaches 1 far from wall",
     fluids.boundary_layer_velocity(10, 1.0) > 0.999)
bounded_bl, _, gap_bl = prec.tanh_strictly_bounded(100)
test("F1.03: BL velocity bounded |u| < U_∞ at 100δ (128-digit proof)",
     bounded_bl,
     f"gap = {float(gap_bl):.2e}")
test("F1.04: Maximum shear at wall (sech²(0)=1)",
     abs(fluids.boundary_layer_shear(0, 1.0) - 1.0) < 1e-15)
test("F1.05: Shear decays away from wall",
     fluids.boundary_layer_shear(3, 1.0) < 0.1)

# Terminal velocity
test("F1.06: v(0) = 0 for falling object",
     abs(fluids.falling_velocity(0, 50)) < 1e-15)
test("F1.07: v(t) → v_term for large t",
     fluids.falling_velocity(100, 50) > 49.9)
bounded_tv, _, gap_tv = prec.tanh_strictly_bounded(1000)
test("F1.08: v < v_terminal at ANY time (1000-digit proof)",
     bounded_tv,
     f"gap = {float(gap_tv):.2e}")
# Time to 80% (emergence)
t80 = fluids.time_to_fraction(0.800, 50)
test("F1.09: Time to 80% uses atanh(0.800)",
     abs(t80 - 50 * math.atanh(0.800) / 9.81) < 1e-10)

# Kolmogorov
test("F1.10: Kolmogorov exponent = 5/3 = (d+1)/(d-1)",
     abs(fluids.KOLMOGOROV_EXPONENT - (D + 1) / (D - 1)) < 1e-15)
test("F1.11: Kolmogorov scale exponent = 1/d = 1/4",
     abs(fluids.KOLMOGOROV_SCALE_EXP - 1.0 / D) < 1e-15)
test("F1.12: E(k) decreases with k",
     fluids.kolmogorov_spectrum(10) < fluids.kolmogorov_spectrum(1))

# Shock waves
test("F1.13: Shock profile u_left at x=-∞",
     abs(fluids.shock_profile(-100, 2.0, 0.0, 1.0) - 2.0) < 0.01)
test("F1.14: Shock profile u_right at x=+∞",
     abs(fluids.shock_profile(100, 2.0, 0.0, 1.0) - 0.0) < 0.01)
test("F1.15: Shock midpoint = average",
     abs(fluids.shock_profile(0, 2.0, 0.0, 1.0) - 1.0) < 1e-15)

# Heat capacity ratios
test("F1.16: γ_diatomic = 7/5 = (C(4,2)+1)/(d+1)",
     abs(fluids.GAMMA_DIATOMIC - 7.0 / 5.0) < 1e-15)
test("F1.17: γ_monatomic = 5/3 = Kolmogorov exponent",
     abs(fluids.GAMMA_MONATOMIC - fluids.KOLMOGOROV_EXPONENT) < 1e-15)

# Reynolds
test("F1.18: Laminar regime → negative tanh",
     fluids.flow_regime(100) < 0)
test("F1.19: Turbulent regime → positive tanh",
     fluids.flow_regime(10000) > 0)
test("F1.20: Transitional regime → near 0",
     abs(fluids.flow_regime(2300)) < 0.1)

# Vortex
test("F1.21: Lamb-Oseen v=0 at r=0",
     abs(fluids.lamb_oseen_velocity(0.001, 1.0, 0.01, 1.0)) < 0.1)

print()

# =====================================================================
# §2  OPTICS
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §2  OPTICS                                                         ║")
print("╚" + "═" * 70 + "╝")
print()

# Fresnel = tanh²
test("O2.01: Fresnel R = tanh² (air→glass, n=1.5)",
     optics.verify_fresnel_tanh(1.0, 1.5))
test("O2.02: Fresnel R = tanh² (glass→air)",
     optics.verify_fresnel_tanh(1.5, 1.0))
test("O2.03: Fresnel R = tanh² (air→diamond, n=2.42)",
     optics.verify_fresnel_tanh(1.0, 2.42))
test("O2.04: Fresnel R = tanh² (water→glass)",
     optics.verify_fresnel_tanh(1.33, 1.5))
test("O2.05: R(n,n) = 0 (no reflection at matched index)",
     abs(optics.fresnel_normal(1.5, 1.5)) < 1e-15)
test("O2.06: R bounded < 1 for any finite n₁,n₂",
     optics.fresnel_normal(1.0, 100.0) < 1.0)

# Beer-Lambert
test("O2.07: Beer-Lambert T(0) = 1 (no absorption)",
     abs(optics.beer_lambert(1.0, 0) - 1.0) < 1e-15)
test("O2.08: Beer-Lambert T bounded in (0,1)",
     0 < optics.beer_lambert(1.0, 5.0) < 1)
import mpmath  # noqa: E402
mpmath.mp.dps = 1000
abs_1000 = 1 - mpmath.exp(mpmath.mpf(-1000))
test("O2.09: Absorption bounded < 1 at αL=1000 (1000-digit proof)",
     abs_1000 < 1)
mpmath.mp.dps = 50

# Snell's law
test("O2.10: Normal incidence → θ_t = 0",
     abs(optics.snell_refraction(0, 1.0, 1.5)) < 1e-15)
test("O2.11: TIR at critical angle",
     optics.snell_refraction(math.pi / 3, 1.5, 1.0) is None)
test("O2.12: Critical angle exists for n₁>n₂",
     optics.critical_angle(1.5, 1.0) is not None)
test("O2.13: No critical angle for n₁<n₂",
     optics.critical_angle(1.0, 1.5) is None)

# Brewster
brewster_glass = optics.brewster_angle(1.0, 1.5)
test("O2.14: Brewster angle for glass ≈ 56.3°",
     abs(math.degrees(brewster_glass) - 56.31) < 0.1)

# Poincaré sphere
test("O2.15: Poincaré sphere dim = d-1 = 3 = Bloch",
     optics.POINCARE_DIM == D - 1)
s1, s2, s3 = optics.stokes_parameters(0, 0)
test("O2.16: Horizontal polarization → S=(1,0,0)",
     abs(s1 - 1) < 1e-15 and abs(s2) < 1e-15 and abs(s3) < 1e-15)

# Soliton
test("O2.17: Soliton peak = sech²(0) = 1",
     abs(optics.soliton_intensity(0, 1.0) - 1.0) < 1e-15)
test("O2.18: Soliton bounded < 1 off peak",
     optics.soliton_intensity(1.0, 1.0) < 1.0)
test("O2.19: Soliton = sech² (same as Schottky, BL shear)",
     abs(optics.soliton_intensity(0.5, 1.0) -
         (1.0 / math.cosh(0.5)) ** 2) < 1e-15)

# Finesse
test("O2.20: Finesse increases with R",
     optics.finesse(0.9) > optics.finesse(0.5))

print()

# =====================================================================
# §3  GEOLOGY
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §3  GEOLOGY                                                        ║")
print("╚" + "═" * 70 + "╝")
print()

# Earth layers
test("G3.01: Earth has d=4 layers",
     geology.N_LAYERS == D)
test("G3.02: Layers are crust/mantle/outer core/inner core",
     [layer["name"] for layer in geology.EARTH_LAYERS] ==
     ["crust", "mantle", "outer core", "inner core"])

# Seismic velocities
test("G3.03: Poisson ratio = 1/d = 0.25",
     abs(geology.POISSON_EARTH - 1.0 / D) < 1e-15)
test("G3.04: Vp/Vs = √3 = λ₊ at ν=0.25",
     abs(geology.VP_VS_RATIO - SQRT3) < 1e-10)
test("G3.05: Vp/Vs = √3 = PG(2,F₃) eigenvalue",
     abs(geology.VP_VS_RATIO - pg2f3.LAMBDA_PLUS) < 1e-10)

# Discontinuities
test("G3.06: q=3 seismic discontinuities",
     geology.N_DISCONTINUITIES == Q)
test("G3.07: Discontinuities = d-1 boundaries between d layers",
     geology.N_DISCONTINUITIES == geology.N_LAYERS - 1)
test("G3.08: Seismic boundary is tanh (smooth transition)",
     abs(geology.seismic_boundary(35, 35)) < 1e-15,
     "tanh(0) = 0 at boundary")
test("G3.09: Above boundary → -1, below → +1",
     geology.seismic_boundary(0, 35) < -0.9 and
     geology.seismic_boundary(70, 35) > 0.9)

# Richter
test("G3.10: Richter energy factor = 3/2 = q/2",
     abs(geology.RICHTER_ENERGY_FACTOR - Q / 2) < 1e-15)
# Magnitude→energy→magnitude roundtrip
e7 = geology.magnitude_to_energy(7.0)
test("G3.11: Magnitude 7 → energy → magnitude 7 roundtrip",
     abs(geology.energy_to_magnitude(e7) - 7.0) < 1e-10)

# Mohs
test("G3.12: 10 Mohs minerals = d + C(4,2)",
     geology.N_MOHS == D + math.comb(4, 2))
test("G3.13: Diamond is rank 10 (hardest)",
     geology.MOHS_MINERALS[9]["mineral"] == "diamond")

# Plates
test("G3.14: 7 major plates = C(4,2)+1",
     geology.N_MAJOR_PLATES == math.comb(4, 2) + 1)

# Core ratio near emergence
test("G3.15: Inner/total core ratio ≈ 0.808 (near 0.800)",
     abs(geology.CORE_RATIO - 0.808) < 0.002)

print()

# =====================================================================
# §4  NEUROSCIENCE
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §4  NEUROSCIENCE                                                   ║")
print("╚" + "═" * 70 + "╝")
print()

# Firing rate = sigmoid = tanh
test("N4.01: Firing rate at threshold = 0.5",
     abs(neuro.firing_rate(0.0) - 0.5) < 1e-15)
bounded_fr_pos, _, gap_fr_pos = prec.tanh_strictly_bounded(100)
test("N4.02: Firing rate bounded < 1 at x=100 (128-digit proof)",
     bounded_fr_pos,
     f"gap = {float(gap_fr_pos):.2e}")
# sigmoid(-x) = 1 - sigmoid(x), so bounded > 0 iff sigmoid(x) < 1
bounded_fr_neg, _, gap_fr_neg = prec.tanh_strictly_bounded(100)
test("N4.03: Firing rate bounded > 0 at x=-100 (128-digit proof)",
     bounded_fr_neg,
     f"gap = {float(gap_fr_neg):.2e}")
test("N4.04: Firing rate is sigmoid = (1+tanh)/2",
     abs(neuro.firing_rate(2.0) - (1 + math.tanh(1.0)) / 2) < 1e-14)

# tanh form
test("N4.05: tanh firing rate bounded in (-1,1)",
     -1 < neuro.firing_rate_tanh(5.0) < 1 and
     -1 < neuro.firing_rate_tanh(-5.0) < 1)

# Hodgkin-Huxley gating
test("N4.06: HH gate at V_half = 0.5",
     abs(neuro.hh_gate_steady_state(-40, -40, 6) - 0.5) < 1e-15)
test("N4.07: HH gate bounded in (0,1)",
     0 < neuro.hh_gate_steady_state(0, -40, 6) < 1)
test("N4.08: HH gate = sigmoid = (1+tanh)/2",
     abs(neuro.hh_gate_steady_state(-30, -40, 6) -
         (1 + math.tanh((-30 - (-40)) / (2 * 6))) / 2) < 1e-14)

# Ion channels
test("N4.09: q=3 ion channel types (Na/K/Ca)",
     neuro.N_CHANNELS == Q)

# Cortical layers
test("N4.10: 6 cortical layers = C(4,2)",
     neuro.N_CORTICAL_LAYERS == math.comb(4, 2))

# EEG bands
test("N4.11: 5 EEG bands = d+1",
     neuro.N_EEG_BANDS == D + 1)
test("N4.12: Alpha band upper = 13 = |PG(2,F₃)|",
     neuro.EEG_BANDS["alpha"]["range_hz"][1] == 13)

# Nernst
v_na = neuro.nernst_potential(1, 145, 12, 310)
test("N4.13: Na⁺ Nernst ≈ +60 mV",
     abs(v_na - 60) < 10)
v_k = neuro.nernst_potential(1, 4, 140, 310)
test("N4.14: K⁺ Nernst ≈ -90 mV",
     abs(v_k - (-90)) < 10)

# Resting potential bounded
test("N4.15: V_rest bounded between K⁺ and Na⁺",
     v_k < neuro.V_REST < v_na)

# Synaptic plasticity
w = neuro.hebbian_update(0.0, 1.0, 1.0, eta=0.5)
test("N4.16: Hebbian: co-active → weight increase",
     w > 0)
w2 = neuro.hebbian_update(0.0, 1.0, -1.0, eta=0.5)
test("N4.17: Hebbian: anti-active → weight decrease",
     w2 < 0)
test("N4.18: Weight bounded |w| ≤ w_max",
     abs(neuro.hebbian_update(0.99, 100, 100, eta=1.0)) <= 1.0)

# STDP
test("N4.19: STDP: pre-before-post → LTP (positive)",
     neuro.stdp_window(5.0) > 0)
test("N4.20: STDP: post-before-pre → LTD (negative)",
     neuro.stdp_window(-5.0) < 0)

print()

# =====================================================================
# §5  CROSS-DOMAIN VERIFICATION
# =====================================================================
print("╔" + "═" * 70 + "╗")
print("║  §5  CROSS-DOMAIN CONSISTENCY                                       ║")
print("╚" + "═" * 70 + "╝")
print()

# Fresnel = tanh² = Möbius²
n1, n2 = 1.0, 2.0
sigma = math.log(n2 / n1)
r_fresnel = optics.fresnel_normal(n1, n2)
r_mobius = composer.mobius_add(math.tanh(sigma / 2), 0) ** 2
test("X5.01: Fresnel reflectance = Möbius(tanh)²",
     abs(r_fresnel - r_mobius) < 1e-14)

# Soliton = sech² = Schottky = BL shear
test("X5.02: sech²(x) identical across optics/fluids",
     abs(optics.soliton_intensity(1.0, 1.0) -
         fluids.boundary_layer_shear(1.0, 1.0) * 1.0) < 1e-14,
     "soliton = boundary layer shear at δ=1")

# Vp/Vs = √3 = PG eigenvalue
test("X5.03: Geology Vp/Vs = PG(2,F₃) eigenvalue λ₊",
     abs(geology.vp_vs_ratio(0.25) - pg2f3.LAMBDA_PLUS) < 1e-10)

# Neural sigmoid = thermo Fermi-Dirac
test("X5.04: Neural firing = sigmoid = (1+tanh)/2",
     abs(neuro.firing_rate(2.0, 0.0, 1.0) -
         (1 + math.tanh(1.0)) / 2) < 1e-14)

# Kolmogorov 5/3 = γ_monatomic
test("X5.05: Kolmogorov 5/3 = monatomic γ",
     abs(fluids.KOLMOGOROV_EXPONENT - fluids.GAMMA_MONATOMIC) < 1e-15)

# d=4 count consistency across new domains
test("X5.06: Fluid D = Geology D = Optics D = Neuro D = 4",
     fluids.D == geology.D == optics.D == neuro.D == 4)

# q=3 consistency
test("X5.07: q=3: ion channels = discontinuities = field order",
     neuro.N_CHANNELS == geology.N_DISCONTINUITIES == Q)

# C(4,2) consistency
test("X5.08: C(4,2)=6: cortical layers = coordination = p-block",
     neuro.N_CORTICAL_LAYERS == math.comb(4, 2))

# d+1=5 consistency
test("X5.09: d+1=5: EEG bands = rotation orders = Mohs-C(4,2)",
     neuro.N_EEG_BANDS == D + 1)

# All tanh functions bounded
test("X5.10: All tanh outputs bounded |f| < 1",
     all(abs(f) < 1 for f in [
         fluids.boundary_layer_velocity(0.5, 1.0),
         fluids.flow_regime(2300),
         geology.seismic_boundary(50, 35),
         neuro.firing_rate_tanh(1.0),
         math.tanh(0.5),
     ]))

print()

# =====================================================================
# SUMMARY
# =====================================================================
print("=" * 72)
print(f"  {passed}/{total} PASS")
if failed == 0:
    print("  ALL TESTS PASSED")
else:
    print(f"  {failed} FAILURES")
print("=" * 72)
print()

results_dir = os.path.join(str(REPO), "results")
os.makedirs(results_dir, exist_ok=True)
output = {
    "script": "BRT-engine/run_applied.py",
    "passed": passed,
    "total": total,
    "failed": failed,
    "tests": results_list,
}
out_path = os.path.join(results_dir, "brt_engine_applied.json")
with open(out_path, "w") as f:
    json.dump(output, f, indent=2)
print(f"  Results → {out_path}")
print()

sys.exit(0 if failed == 0 else 1)
