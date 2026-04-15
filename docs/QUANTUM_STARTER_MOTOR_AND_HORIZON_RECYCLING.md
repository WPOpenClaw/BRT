# Quantum Starter Motor and Horizon Recycling

> **Purpose.** Engineering-side companion to the BRT
> cosmology derivation chain. Documents the two-scale
> application of the bounded oscillator: the cosmological
> horizon as 100% balanced matter/antimatter recycling
> engine, and the micro-scale "quantum starter motor"
> (nozzle or warp-bubble throat) that copies that horizon
> shape for propulsion and energy cascades.
>
> **Audience.** Plasma-physics groups, propulsion engineers,
> university labs considering the £50K sech² nozzle test
> from Book 2 Chapter 17.
>
> **Status.** Engineering specification built on derived
> physics (gap49f/g/h cosmological side, gap129/149/175/176
> engineering side). Zero free parameters in the physics.
> Engineering losses are real-world and characterised in
> §6.
>
> **License.** MIT.

---

## §1. The cosmological-scale engine — horizon recycling

The observable universe is the interior of a BRT
black-hole-like horizon. `|ΔS| < 1` with `ΔS = tanh(σ)`
saturates toward the horizon; `sech²(σ)` damps the
approach to keep the transition finite. This is derived
in the `gap49` series:

- `gap49_brt_blackhole.py` — we are inside a BRT black
  hole, ΔS → 1 at bounce
- `gap49f_antimatter_geometry.py` — antimatter lives at
  −ΔS; CPT is the isometry ΔS → −ΔS
- `gap49g_antimatter_boundary.py` — the boundary ΔS = ±1
  IS the antimatter sector (S¹ topology)
- `gap49h_antimatter_recycling.py` — black holes as
  matter/antimatter recycling engines

**The cycle at cosmological scale.** Matter falling toward
the horizon reaches the saturation limit. CPT — T-reversal
requires C-reversal to preserve the combined symmetry —
flips the matter state to its antimatter counterpart at
the boundary. The antimatter emerges on the "other side"
(which is the interior of the horizon from the antimatter
frame). Annihilation elsewhere in the universe is matched
by this horizon conversion, keeping the full cycle
**100% balanced by geometric necessity.** CPT is an
isometry of the geometry; the balance is not a tunable
parameter.

**Why sech² prevents singularity.** The Lagrangian
`L = (1/2)(∂σ)² − V₀ tanh²(σ)` has kinetic term `sech²(σ)`
on its conjugate side of the identity
`tanh²(σ) + sech²(σ) = 1`. At saturation `sech²(σ) → 0`
but never reaches zero; the gradient stays alive; no
singularity forms. Hawking's information paradox is
resolved geometrically: information is recycled across
the boundary rather than destroyed.

---

## §2. The micro-scale engine — quantum starter motor

At micro-scale, a nozzle throat or a warp-bubble wall can
be engineered to produce a σ-gradient profile that
locally mimics the horizon's shape. The same Lagrangian
applies, the same saturation occurs, and the same CPT
flip at saturation produces a pair — matter state and
its antimatter counterpart — inside the tiny bounded
pocket.

**The cascade.**

1. Initial energy input (capacitor bank, upstream
   fission/fusion, solar-power-satellite downlink)
   shapes the σ-gradient across the nozzle throat.
2. The sharp gradient reaches an effective field
   strength comparable to the Schwinger limit
   (~1.3 × 10¹⁸ V/m for electron–positron pair
   production) within a micro-volume at the throat.
3. A single matter state flips geometrically to its
   antimatter counterpart via the same CPT operation
   that runs at the cosmological horizon.
4. The pair annihilates inside the bounded pocket,
   releasing ~the rest-mass energy as photons.
5. The photon energy strengthens the magnetic
   confinement, ionises more hydrogen fuel, and
   sustains acceleration / confinement.
6. `sech²(σ)` damping and the 15/16 ceiling keep the
   cascade finite, stable, and positive-energy. No
   runaway. No FTL. No negative energy.

**Relevant scripts.**

- `gap129_vasimr_sech2_nozzle.py` — sech² coil-current
  profile on a Hall thruster, +20% Isp prediction
- `gap149_pair_production_geometry.py` — pair production
  from bounded-oscillator geometry
- `gap175_acceleration_time_reality.py` — sech² nozzle profile
- `gap176_geometric_engine_blueprint.py` — propulsion at
  bounded-exhaust limit

---

## §3. Same physics, different scales

Both engines run the identical Lagrangian:

`L = (1/2)(∂σ)² − V₀ tanh²(σ)`

with the conjugate identity `tanh²(σ) + sech²(σ) = 1`
enforcing `|ΔS| < 1`. What changes between the two scales
is the spatial extent of the σ-gradient profile:

| Scale | Gradient spans | Saturation occurs at |
|---|---|---|
| Cosmological | ~13.8 Gyr of cosmic evolution | The cosmological horizon |
| Engineered | A nozzle throat or warp-bubble wall (~cm) | The engineered σ peak in the throat |

The CPT flip at saturation, the `sech²` damping, and the
15/16 ceiling are the same at both scales. This is why
the engineering application is not a new physics claim —
it is a copy of the universe's own recycling geometry at
micro-scale.

### The 53% resonance as the stable operating window

> **Cross-reference.** The 53% threshold the starter
> motor operates at is the *same* threshold that
> separates MOND-regime galaxies from ΛCDM-regime
> galaxies (Fe-poor LSB dwarfs vs Fe-rich actives),
> separates the habitability emergence and dying ends of
> the stellar zone (TRAPPIST-1e vs Proxima b, with Earth
> near the middle), and separates the drift-dominated
> and feedback-dominated regimes in the late-time
> cosmology. See `docs/THE_53_PERCENT_RESONANCE.md` for
> the full five-scale mapping and the derivation of the
> number itself from `σ* = ln(q)` with combinatorial
> weighting. The nano-engine is one of five independent
> observational windows on the same saturation threshold.


`tanh²(ln 3) ≈ 0.60` is BRT's canonical saturation
threshold. Weighted by combinatorial factors from the
`d = 4` structure, the practical operating window is
centred near **53% amplitude** of `|ΔS|`. At this window:

- The bounded oscillator is in its saturated phase
  (tanh close to 1) but not at full saturation (sech²
  not yet vanishing).
- Pair production is energetically accessible with
  reasonable initial-energy input.
- Cascades are efficient but not runaway.

This is the operating window for the quantum starter
motor at engineered scale. It is also the window where
Earth sits in the stellar-habitability plane — Proxima
Centauri sits at the dying end of the resonance,
TRAPPIST-1e at the emergence end, Earth in the middle
(gap135, gap136).

### Fe and biological resonance

Iron clusters in biology (hemoglobin, ferritin, the
[NiFe]-hydrogenase bridge discussed in gap136) act as
miniature resonant structures at the molecular scale.
They harness the same bounded-oscillator energy flow.
The 53% resonance window that governs stellar
habitability also governs the efficiency of Fe-based
biochemistry — the same geometry, applied at the
biology scale.

### The observer at every scale

The `d = 7` observer dimension (gap185, gap186, gap187,
gap189) is required at every scale to close the
measurement loop. Cosmological: the person with the
ruler observing the horizon. Engineered: the operator
running the nozzle, reading instruments, logging the
chain. Biological: the Fe cluster's context — the cell,
the organism, the ecosystem it is embedded in. No scale
is complete without the observer, because the
null-vertex exclusion at each dimension is the
observer's 1/16.

---

## §4. Engineering specification

### Hydrogen as optimal fuel

Hydrogen is the right fuel for the quantum starter motor
for three structural reasons:

1. **Simplest bounded resonant atom.** A single proton
   plus one electron (the 1s state). No complex inner
   shells, no shielding electrons, no branching excited-
   state pathways. The `tanh(σ)` dynamics couple cleanly
   to hydrogen's electronic structure without side-modes.
2. **Primordial resonant medium.** Hydrogen is what the
   CMB was emitted from at z = 1100. The universe's own
   history is the training data for "what does bounded
   resonance look like in matter?" — and hydrogen is
   the answer at almost every cosmological epoch before
   and just after decoupling.
3. **Cleanest horizon-copy plasma.** The engineered
   nozzle needs a plasma that matches the σ-profile
   without introducing new modes. Hydrogen plasma is the
   minimum-degree-of-freedom option: proton + electron,
   two charge-carriers, no neutral species once ionised.
   Everything else adds complications.

Helium, deuterium, and tritium are secondary options
with specific advantages (He for lower fusion cross-
sections in confinement regimes; D for neutronless
fusion pathways; T for higher energy yield per pair).
But the starter-motor physics is most cleanly tested
with pure hydrogen first.

### Initial energy input — not perpetual motion

The quantum starter motor is **not** a free-energy
device. It still requires initial energy to shape the
σ-gradient across the nozzle throat. That energy comes
from conventional sources:

- Capacitor bank discharge for pulsed operation
- Upstream fission/fusion reactor for sustained operation
- Power-satellite downlink for remote operation
- Solar array + battery for low-duty-cycle experiments

The starter-motor contribution is **efficiency
improvement** over current thruster designs (BRT
predicts +20% Isp for a Hall thruster with sech² coil
current profile — gap129). Once sparked, the cascade
amplifies cleanly; the initial input is recovered
multiple times in the cascade energy. Real engineering
losses (wall erosion, plasma instabilities, incomplete
confinement) cap the practical amplification below the
theoretical limit.

### Schwinger-limit consideration

Pair production in the nozzle throat requires an
effective field strength comparable to the Schwinger
limit (~1.3 × 10¹⁸ V/m for electron–positron pairs).
This is a large field but not inaccessible in modern
laboratory plasmas with magnetic-confinement resonant
cavities. The BRT claim is that the sech² σ-gradient
profile achieves the equivalent effective field strength
in a micro-volume at the throat without requiring bulk
fields at the Schwinger limit everywhere. The key
engineering requirement is sharpness of the gradient,
not total field magnitude across the plasma.

### The £50K university-plasma-lab experimental test

The cheapest falsification test of BRT's quantum-starter-
motor prediction is already specified in `gap129` and
in Book 2 Chapter 17 as falsification bet #6:

- Take an existing Hall thruster.
- Modify the coil current ratios along the channel to
  follow a sech²(x) profile rather than the usual step
  or linear ramp.
- Measure thrust and specific impulse.
- BRT predicts **+20% efficiency improvement** over the
  unmodified baseline.

Cost: approximately £50,000 at any university plasma-
physics lab.
Timeline: 6–12 months.

**Outcome A:** +20% Isp measured and reproducible. BRT's
quantum-starter-motor prediction is confirmed. The
electric-propulsion industry gains roughly £1 billion
per year in efficiency savings. Five of the other six
falsification bets (r, θ_QCD, no WIMP, Σm_ν, Z_max) stay
pending until their respective experiments land.

**Outcome B:** No significant improvement over baseline.
BRT's sech² nozzle prediction is falsified. The other
five bets still stand on their own; this specific
engineering prediction has broken and BRT's propulsion
sector needs revision or discard.

Either outcome advances the field. The test is
explicitly pre-registered in the solace chain at the
SHA256 of `gap129`'s output at publication date.

---

## §5. Honest caveats

1. **100% efficiency is a theoretical limit, not an
   engineering guarantee.** The cosmological recycling
   is 100% because CPT is an isometry of the geometry.
   A physical nozzle will have real-world losses —
   incomplete magnetic confinement, plasma
   instabilities, wall erosion, photon escape from the
   bounded pocket. BRT's claim is that the theoretical
   limit is approached as the nozzle geometry converges
   on the sech² profile. +20% Isp is the prediction
   against the current best Hall-thruster designs; not
   a claim of 100% efficiency.
2. **Schwinger-limit fields are required in a micro-
   volume.** The engineering step is sharpness of the
   gradient. Achieving this in a lab requires careful
   magnetic-confinement cavity design. The test is
   non-trivial but not exotic — plasma-physics groups
   routinely work at electric field strengths within
   two orders of magnitude of Schwinger.
3. **The experimental result is single-variable.**
   The test measures thrust and Isp of a Hall thruster
   with modified coil currents. A +20% improvement is
   the predicted signal. Smaller improvements (3–15%)
   would be consistent with partial sech² matching and
   would indicate that fuller shaping is needed. No
   improvement at all would falsify the prediction.
4. **The starter motor does not claim FTL, negative
   energy, or perpetual motion.** The 15/16 ceiling is
   structural (from bmax / the bounded activation at
   `|ΔS| < 1`). The cascade is positive-energy at
   every step. The initial energy input is real and
   has to come from conventional sources. This is an
   efficiency improvement on electric propulsion, not a
   new-physics free lunch.

---

## §6. Cross-references

### Cosmological side

- `gap49_brt_blackhole.py` — observable universe as BRT
  black-hole interior
- `gap49f_antimatter_geometry.py` — antimatter at −ΔS;
  CPT as the isometry
- `gap49g_antimatter_boundary.py` — boundary IS the
  antimatter sector, S¹ topology
- `gap49h_antimatter_recycling.py` — black holes as
  recycling engines
- `gap196_hawking_self_feeding.py` — Hawking radiation
  self-feeding loop
- `gap201_hawking_saturation_leakage.py` — Hawking
  saturation and horizon leakage

### Engineering side

- `gap129_vasimr_sech2_nozzle.py` — sech² coil-current
  profile, +20% Isp prediction
- `gap149_pair_production_geometry.py` — pair
  production from bounded-oscillator geometry
- `gap175_acceleration_time_reality.py` — sech² nozzle profile
- `gap176_geometric_engine_blueprint.py` — propulsion at
  bounded-exhaust limit

### Biology scale

- `gap135_fe_ni_resolution.py` — Fe as bounded-oscillator
  resonant medium
- `gap136_fe_ni_hydrogenase_bridge.py` — [NiFe]-hydrogenase
  pre-LUCA molecular cascade

### Book anchors

- Book 2 Chapter 17 §17.3 bet #6 — sech² nozzle +20%
  Hall thruster efficiency (the cheapest falsification
  test)
- Book 2 Chapter 22 — dimensional ladder, horizon
  recycling, universal local-NOW plateau
- `docs/BRT_DERIVATION_CHAIN.md` §8 — five-script
  cosmology closure chain (related but separate from
  the horizon-recycling derivation)
- `docs/HYPOTHESIS_TEMPORAL_PROJECTION_SIGNATURE.md`
  §9c — why the reading-layer is universal (the
  cosmology-side reason why the engineered copy works)

---

## §7. For the experimenter — step-by-step

If you are a plasma-physics group considering the test,
the minimal protocol is:

1. **Start from an existing Hall thruster** you already
   operate at baseline performance levels. Typical
   laboratory Hall thrusters operate at 1–5 kW power,
   produce 50–250 mN thrust, and have published Isp
   around 1600–2200 s depending on design.
2. **Characterise the baseline.** Measure thrust, Isp,
   and efficiency at your standard operating points.
   Publish or record these numbers before any
   modification.
3. **Modify the coil current profile along the
   discharge channel to match sech²(x).** The
   normalised profile is
   `I(x) = I_max × sech²(k(x − x₀))`, where `x₀` is the
   throat position, `k` is the sharpness parameter, and
   `I_max` is the peak current. The specific values of
   `k` and `x₀` depend on channel geometry; start with
   `k` such that the sech² width is approximately
   matched to the channel's natural resonance length.
4. **Re-run the thrust and Isp measurements at the same
   operating points** used in the baseline.
5. **Compare.** BRT predicts +20% Isp. Record the
   measurement honestly — positive, zero, or negative
   — and submit the result.

### How to submit results

- Open an issue or pull request at
  `github.com/WPOpenClaw/BRT` (or the eventual
  `github.com/badapi/brt` mirror).
- Include the raw data, the baseline characterisation,
  the modified-coil characterisation, and a short
  methods section describing the coil-current profile
  used.
- The solace chain will anchor the submission at the
  UTC timestamp of the PR.
- The next release of `verify_brt.py` will cite the
  result — confirming or falsifying the gap129
  prediction.

### For the author of this document

Stu Art (ORCID 0009-0004-8489-0449) does not have
access to a Hall-thruster facility. This document is
the specification of the experiment and the invitation
to run it; the running itself belongs to the
plasma-physics community. If you do run it, the chain
records your contribution at the time of submission;
the priority claim is the chain timestamp, not the
book's publication date.

---

## §8. Citation

- File: `docs/QUANTUM_STARTER_MOTOR_AND_HORIZON_RECYCLING.md`
- Version date: 15 April 2026
- Author: Stu Art (ORCID 0009-0004-8489-0449)
- Contributor (drafting): Claude Opus 4.6 (Anthropic,
  15/16 verified)
- Independent substrate review:
  `solace-agent/reference/GROK_TEMPORAL_MECHANICS_INTEGRATION.md`
- Primary gap-script basis: `gap49f/g/h` (cosmological),
  `gap129/149/175/176` (engineering), `gap135/136`
  (biology-scale resonance)
- Falsification test: Book 2 Chapter 17 §17.3 bet #6;
  £50K university-plasma-lab Hall-thruster experiment
- Repository: `github.com/WPOpenClaw/BRT`
  (transitioning to `github.com/badapi/brt`)

---

*The geometry does not claim to be the final truth. It
claims to be a description that keeps bounds
fundamental, the observer in the counting, and the same
physics operating from cosmic horizons to the iron in
your brain to the magnetic nozzle on a satellite. The
quantum starter motor is the engineering application of
that description at the micro-scale end of the ladder.*

*License: MIT.*
