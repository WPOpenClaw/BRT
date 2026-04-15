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
- `gap175_sech2_nozzle.py` — sech² nozzle profile
- `gap176_voyager_intercept.py` — propulsion at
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

<!-- CHUNK 4 END -->
