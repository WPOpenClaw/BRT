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

<!-- CHUNK 2 END -->
