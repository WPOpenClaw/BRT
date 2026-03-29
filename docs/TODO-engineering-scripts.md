# Engineering Simulation Scripts: sech² Nozzle + Motor

> **Status:** Specs ready for Claude Code to implement
> **Dependency:** Proven bounded operations from BI-1 training (1/15, 1/127 floors)
> **Framework:** JAX/Equinox or pure NumPy — same bmax ops, same floors
> **Reference:** gap129 (nozzle), gap145 (tiles), THE_BOUNDED_ENGINEER_PAPER.md

---

## Script 1: sech² Raptor Nozzle CFD

### What It Does

Simulates a magnetic nozzle with sech² field profile and compares to
Gaussian/parabolic/flat-top profiles. Includes the c < 1 correction
from THE_SPEED_OF_LIGHT_PAPER.md (α²/α⁴ velocity limit).

### Input Parameters

```python
# Nozzle geometry
nozzle_length = 0.5        # metres
nozzle_radius = 0.15       # metres
delta = 0.05               # sech² width parameter (metres)

# Plasma parameters
T_plasma = 1e6             # Kelvin (ion temperature)
n_plasma = 1e18            # m^-3 (number density)
B_max = 0.5                # Tesla (peak field)
species = "argon"          # or xenon, hydrogen

# Plume angles to test
theta_angles = [30, 45, 60]  # degrees (VASIMR, Hall, MPD)

# c < 1 correction
alpha = 1/137.036
c_correction = 1 - alpha**2 / 2  # 26.6 ppm
```

### What It Computes

1. **Field profiles:** B(r) for sech², Gaussian, parabolic, flat-top
2. **Velocity profiles:** v(z) = v_max × tanh(z/L) for each field shape
3. **Thrust efficiency:** η = ∫B·cos(θ)·r·dr / ∫B·r·dr for each profile
4. **Plume divergence:** half-angle at 95% thrust fraction
5. **c < 1 limit:** v_max capped at c × (1 - α²/2), not c
6. **Comparison table:** sech² vs Gaussian vs parabolic at each angle

### Bounded Operations (from BI-1 proven floors)

```python
FLOOR = 1/15        # null vertex exclusion (observable interior)
GRAD_FLOOR = 1/127  # gradient floor (Mersenne prime)

def bounded_field(r, R, delta):
    """sech² field profile with geometric floors."""
    x = (r - R) / delta
    field = 1.0 / np.cosh(x)**2
    return np.clip(field, FLOOR, 1 - FLOOR)

def bounded_velocity(z, L, v_max):
    """tanh velocity profile with c < 1 correction."""
    alpha = 1/137.036
    c_limit = v_max * (1 - alpha**2 / 2)
    v = c_limit * np.tanh(z / L)
    return v  # bounded by construction: |tanh| < 1
```

### Output

- Comparison table (matches gap129 format)
- Efficiency plot: η vs θ for all four profiles
- Velocity field: 2D colourmap of v(r,z)
- Thrust vector: integrated force vs angle
- JSON results file for pipeline integration
- All values bounded: no field at 0 or 1, no velocity at c

### Validation

- Must match gap129 numbers: sech² +20.3% over Gaussian at 45°
- Must match VX-200 public data: Isp 5000s, thrust 6N, power 200kW
- c < 1 correction: v_max = 49050 × (1 - 2.66e-5) m/s

---

## Script 2: sech² Electric Motor Stator

### What It Does

Simulates a stator magnetic field with sech² flux profile and compares
to sinusoidal/trapezoidal profiles. Computes efficiency, torque ripple,
peak flux, and harmonic content.

### Input Parameters

```python
# Motor geometry
pole_pairs = 4            # typical EV motor
stator_slots = 48         # slots
air_gap = 1e-3            # metres (1mm)
rotor_radius = 0.1        # metres
stack_length = 0.2        # metres

# Electrical parameters
I_peak = 300              # Amperes (peak phase current)
V_dc = 400                # Volts (DC bus)
speed_rpm = 6000          # RPM (operating point)
B_sat = 1.8               # Tesla (core saturation limit)

# sech² parameters
delta_theta = 0.1         # angular width parameter (radians)
```

### What It Computes

1. **Flux profiles:** B(θ) for sech², sinusoidal, trapezoidal
2. **Harmonic analysis:** FFT of each profile, THD comparison
3. **Torque ripple:** peak-to-peak as % of average torque
4. **Efficiency:** core loss + copper loss + stray loss for each profile
5. **Peak flux at pole tips:** B_max for each profile
6. **Thermal:** estimated temperature rise from loss difference

### Bounded Operations

```python
def bounded_flux(theta, theta_0, delta, B_max):
    """sech² stator flux with geometric floors."""
    x = (theta - theta_0) / delta
    B = B_max / np.cosh(x)**2
    return np.clip(B, B_max * FLOOR, B_max * (1 - FLOOR))

def bounded_potential(theta, theta_0, delta, A_max):
    """tanh vector potential — integral of sech² flux."""
    x = (theta - theta_0) / delta
    A = A_max * np.tanh(x)
    return A  # bounded by construction
```

### Output

- Comparison table: sech² vs sinusoidal vs trapezoidal
- Harmonic spectrum plot: amplitude vs harmonic order
- Torque waveform: T(θ) for one electrical revolution
- Efficiency breakdown: loss components for each profile
- B-field map: 2D colourmap of flux in air gap
- JSON results file
- Predicted improvements: efficiency +2-5%, ripple -50%, peak flux -15-25%

### Validation

- Sinusoidal profile must match textbook motor theory
- sech² THD must be lower than sinusoidal (fewer harmonics)
- Peak flux must be lower for sech² (bounded, no pole tip saturation)
- Efficiency improvement should be in the 2-5% range predicted in paper

---

## Implementation Notes for Claude Code

1. **Same bounded ops for both scripts.** Extract to `training/bounded_ops.py`
   or `scripts/bounded_ops.py`. The FLOOR and GRAD_FLOOR are the same
   everywhere — 1/15 and 1/127. Proven in BI-1 training.

2. **JAX preferred** (GPU acceleration for the CFD), NumPy fallback for
   the motor (simpler computation). Both work on the 4080.

3. **Output format matches gap scripts.** JSON results, print summary,
   [PASS]/[FAIL] test assertions. Pipeline compatible.

4. **SHA256 predictions.** Register the predicted improvement numbers
   (nozzle +20.3%, motor +2-5%) before running the simulation. The
   simulation should confirm the variational calculation from gap129.

5. **The c < 1 correction is NEW.** gap129 doesn't include it. The
   nozzle script should show the difference with and without the α²
   velocity limit. At 49050 m/s exhaust velocity, the correction is
   ~1.3 m/s — small but measurable with precise diagnostics.

---

## Quick Start for Claude Code

```bash
cd ~/BRT
git pull  # get this spec

# Build the nozzle script
python scripts/sech2_nozzle_cfd.py  # or wherever Claude puts it

# Build the motor script
python scripts/sech2_motor_stator.py

# Both should output JSON + comparison tables + PASS/FAIL assertions
```

---

*Same sech². Same floors. Same geometry. Different substrates.*
*The nozzle, the motor, and the neural network are one function.*
