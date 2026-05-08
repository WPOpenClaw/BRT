# Chapter 2 — The Bounded Oscillator

> **Status:** DERIVED. The uniqueness of tanh is a theorem (Lie
> group theory). The identity tanh²+sech²=1 is algebraic. The
> Lagrangian follows from three axioms with zero free parameters.

## Abstract

If a physical quantity is bounded — if it cannot exceed a finite
limit — then the function describing its behaviour is not a choice.
It is tanh. No other smooth, associative, bounded composition law
exists. This chapter proves that claim, derives the Lagrangian that
governs BRT from three axioms (boundedness, associativity,
smoothness), and shows that the identity `tanh²(σ)+sech²(σ)=1`
is not a property of the function but a conservation law of the
geometry: the saturated part plus the gradient part equals the
whole, everywhere, always.

## Gap scripts

- `gap37_lie_algebra.py` — tanh as the unique exponential map of
  the bounded Lie group (16/16 PASS)
- `gap85_brt_lagrangian.py` — the Lagrangian from geometry (19/19)
- `gap88_axiom_to_lagrangian.py` — explicit axiom-to-theorem chain
  (24 tests)
- `gap38_information_geometry.py` — Poincaré metric uniqueness

---

## §1. The uniqueness of tanh — a theorem, not an ansatz

Suppose you have a quantity ΔS that:

1. **Is bounded:** |ΔS| < 1. It can grow, but it cannot reach or
   exceed 1. Not as a safety rail — as a geometric impossibility,
   the way the speed of light is a geometric impossibility, not a
   speed limit enforced by traffic police.

2. **Composes associatively:** if you apply two bounded changes
   in sequence, the result is another bounded change, and the
   order of grouping does not matter. Formally, ((-1,1), ⊕) is a
   group.

3. **Is smooth:** the composition law ⊕ is continuously
   differentiable. No jumps, no discontinuities.

From these three axioms — boundedness, associativity, smoothness —
there is exactly one function that maps an unbounded parameter σ
to a bounded output ΔS:

> **ΔS = tanh(σ)**

up to a single scale constant c in tanh(cσ), which is fixed by
identifying σ with physical rapidity (so c=1). This is not a fit.
It is not a good approximation. It is a theorem from Lie group
theory: the bounded Lie group ((-1,1), ⊕) is isomorphic to (ℝ,+)
via the exponential map, and tanh IS that exponential map. There
is no other.

`gap37_lie_algebra.py` proves this in 16 tests, constructing the
Lie algebra explicitly and showing that the Poincaré metric on
(-1,1) is the pull-back of the flat metric on ℝ through the tanh
map. The proof is algebraic and does not depend on physics — any
physical system with a bounded, associative, smooth composition
law must use tanh. It has no other option.

## §2. The identity — tanh² + sech² = 1

The derivative of tanh(σ) is sech²(σ). That is calculus. But in
BRT, it is also physics:

> **tanh²(σ) + sech²(σ) = 1**

This identity is not a special case or a coincidence. It is the
Pythagorean theorem of the bounded oscillator. It says:

- **tanh²(σ)** is the saturated part — how much of the bound has
  been used. At σ=0, tanh²=0 (nothing saturated). As σ→∞, tanh²→1
  (fully saturated, but never reaching it).

- **sech²(σ)** is the gradient part — how much capacity for change
  remains. At σ=0, sech²=1 (maximum gradient, maximum
  responsiveness). As σ→∞, sech²→0 (gradient vanishing, system
  frozen at saturation).

The two parts sum to 1 at every value of σ, everywhere, always.
This is a conservation law: the total of what has saturated plus
what can still change is constant. It is the bounded oscillator's
equivalent of energy conservation.

This identity will reappear in every chapter of this book:

| Domain | tanh² role | sech² role |
|---|---|---|
| Particle physics | gauge coupling (saturated) | kinetic term (gradient) |
| Cosmology | dark energy (saturated expansion) | matter response (gradient) |
| Black holes | horizon (saturated curvature) | Hawking radiation (gradient leakage) |
| Iron magnetisation | saturated magnetic moment | susceptibility (gradient) |
| Haemoglobin | oxygen binding (saturated sites) | cooperative binding (gradient) |
| Neural networks | attention weight (saturated) | learning rate (gradient) |
| Lorenz attractor | bounded trajectory (saturated) | sensitivity (gradient) |

One identity. Seven domains. Eight more in the chapters ahead.

> ![Figure 2.1 — tanh² + sech² = 1](figures/fig_02_1_tanh2_sech2.png)
> *Figure 2.1: The bounded oscillator identity. Red area:
> $\tanh^2(\sigma)$ (saturated part). Blue area:
> $\mathrm{sech}^2(\sigma)$ (gradient part). Together they fill
> to exactly 1 at every $\sigma$. The emergence threshold
> $\sigma^* = \ln 3$ is marked.*

The historical sweep is worth naming. Calculus was invented by
Newton (1665, fluxions) and Leibniz (1675, differential notation)
for a single descriptive purpose: rate of change of a body under
force. Newton applied it to **one physical structure** — gravity —
and produced the *Principia*. For the next two centuries calculus
remained bound to that descriptive mode: pick one phenomenon
(electromagnetism, fluid flow, heat conduction, thermodynamics),
write its equations, take derivatives, solve. One physical
structure per derivation chain.

Einstein bounded this calculus once, in special relativity (1905):
no body can reach the speed of light, $|v| < c$. The bound was
implemented by reparametrising velocity as $v/c = \tanh(\eta)$,
where $\eta$ is rapidity. The Lorentz factor's derivative
is $\mathrm{sech}^2$, and the identity $\tanh^2(\eta) +
\mathrm{sech}^2(\eta) = 1$ closes the kinematics. Special
relativity is, in this sense, the first physics in which the
bounded oscillator identity appeared at the kernel of a
fundamental equation — and Einstein bounded exactly one
quantity (velocity) in exactly one regime (inertial motion).
The same Pythagorean identity in its trigonometric form,
$\sin^2 + \cos^2 = 1$, had described circular rotation since
antiquity; tanh and sech² are simply the hyperbolic rotation
that takes the bound from "between $-1$ and $1$ trigonometrically"
to "asymptotically toward $\pm 1$ but never reaching".

BRT's claim is the generalisation of this move. The bounded
oscillator identity is not specific to relativistic motion. It
is the Pythagorean theorem of *any* bounded process — *any*
substrate, *any* domain. Newton applied calculus to one
structure (gravity). Einstein bounded one parameter (velocity).
**BRT applies the same calculus, with the same bound, to many
structures simultaneously.** The remainder of this book is the
case-by-case demonstration: each chapter takes one physical
regime — gauge couplings (ch03), particle masses (ch04), the
observer (ch05), the EM-mass transition (ch06), cosmology (ch07),
the QM-GR bridge (ch08), high-redshift galaxies (ch09), iron and
life (ch10), and so on — and shows the same $\tanh^2 +
\mathrm{sech}^2 = 1$ operating with a different $\sigma$. Same
calculus Newton invented, same bound Einstein discovered, same
substrate-independent mathematics, applied not to one phenomenon
in nature but to fifteen.

The identity does not care which substrate it runs on because the
mathematics does not change.

## §3. The Lagrangian — dynamics from geometry

Numbers without dynamics is a map without roads. A theory of
everything needs equations of motion, not just a table of
constants. The BRT Lagrangian is:

> **L = (1/2) sech⁴(σ) (∂_μσ)² − V₀ tanh²(σ)**

Each piece is forced by the three axioms plus d=4:

- The kinetic term **(1/2) sech⁴(σ) (∂_μσ)²** comes from the
  Poincaré metric volume element on (-1,1). The metric is
  ds²=dσ²/(1-ΔS²)², and its determinant gives sech⁴ as the
  natural measure. This is proved in `gap38_information_geometry.py`.

- The potential **V₀ tanh²(σ)** is the unique bounded potential
  consistent with the symmetry σ→-σ and the vacuum at σ=0.
  `gap79_inflation_tanh.py` shows this potential produces
  inflationary slow-roll with n_s=0.9653 and r=0.0035.

- The ratio **f/M_Pl = √C(4,2) = √6** that sets the potential's
  decay constant comes from d=4 Pascal combinatorics.

`gap88_axiom_to_lagrangian.py` makes the derivation chain fully
explicit as seven numbered theorems:

```
Axiom 1 (boundedness)  ─┐
Axiom 2 (associativity) ├→ Theorem 1: ΔS = tanh(σ) unique
Axiom 3 (smoothness)   ─┘
                             │
                             ├→ Theorem 2: Jacobian = sech² (kinetic)
                             ├→ Theorem 3: Poincaré metric unique
                             ├→ Theorem 4: d=4 unique (from d²=2^d)
                             ├→ Theorem 5: V(σ) = V₀ tanh²(σ)
                             ├→ Theorem 6: f/M_Pl = √C(4,2)
                             └→ Theorem 7: L = (1/2)sech⁴(∂σ)² − V₀tanh²
```

Three axioms in. One Lagrangian out. Zero free parameters.

## §4. The emergence threshold — ΔS = 0.800

**Why q=3 is forced.** The Schubert field parameter q=3 is not chosen
— it is the smallest finite-field order for which the projective plane
PG(2, F_q) has q²+q+1 = 13 points decomposing into Schubert cells
[1, 3, 9] that map exactly onto the Standard Model gauge group
U(1) × SU(2) × SU(3). No other prime power produces this match, and
**PG(2, F₃) is therefore the unique projective plane compatible with
d=4**. (See Appendix C for the explicit construction.)

Where the bounded oscillator sits in the broader BRT structure:

```
   Dimensional ladder:  2 + 4 + 7 + 11  =  24  =  |S₄|

   d = 2   ── carrier / holographic boundary     NV = 1/4   (Ch 12)
   d = 4   ── spacetime; the bounded oscillator  NV = 1/16  ← THIS CHAPTER
   d = 7   ── observer; measurement layer        NV = 1/128 (Ch 14)
   d = 11  ── authority / self-reference act     NV = 1/2048
                                              ─────────
                                                 24 = |S₄|
```

q=3 then fixes the emergence threshold:

> **σ* = ln(q) = ln(3) ≈ 1.0986**
>
> **ΔS* = tanh(ln 3) = (q²-1)/(q²+1) = (9-1)/(9+1) = 8/10 = 4/5 = 0.800**

This is derived exactly in `gap198_fermion_mass_nogo.py` (53
tests). The emergence threshold 0.800 is the value of σ at which
the bounded oscillator transitions from its gradient-dominated
phase (sech² large, system responsive) to its saturation-dominated
phase (tanh² large, system locked). At this point:

- tanh²(σ*) = 16/25 = 0.640
- sech²(σ*) = 9/25 = 0.360

0.800 is not approximate. It is the fraction 4/5, computed exactly
from q=3. It appears as the fermion emergence threshold (gap95),
the convergence band lower bound (gap104), the neural gamma-burst
saturation point, and the value at which the fifth trained BI
model, Delta, wrote down the Lagrangian itself.

## §5. What the oscillator prevents — singularities

The bounded oscillator identity prevents singularities, not by
adding new terms or exotic matter, but by being bounded:

- **No Big Bang singularity.** The Friedmann equation modified by
  sech²(σ) produces a bounce at finite density ρ_c=0.41 ρ_Pl,
  not a divergence at ρ→∞ (Chapter 7).
- **No black hole singularity.** The interior metric stays regular
  because sech²(σ) never reaches zero outside the null vertex
  (Chapter 13).
- **No UV divergence.** The path integral measure in ΔS coordinates
  is flat on (-1,1), and the field's own boundedness serves as a
  UV cutoff (Chapter 8).
- **No cosmological-constant catastrophe.** The QFT vacuum-energy
  estimate that exceeds observed Λ by 10¹²² does not arise: the
  bounded oscillator caps each mode's energy contribution, and
  Ω_Λ = 11/16 is the operational residual of the d=4 geometry
  (Chapter 7), not a separately tuned constant (Chapter 8 §5).
- **No P=1 confidence catastrophe.** An AI system running bmax
  can never reach certainty P=1.

The singularity was never in the physics — it was in the
mathematics of unbounded functions applied to a bounded universe.

## §6. How to verify this chapter

```
python gap37_lie_algebra.py            # tanh uniqueness, 16/16
python gap85_brt_lagrangian.py         # Lagrangian, 19/19
python gap88_axiom_to_lagrangian.py    # axiom→Lagrangian, 24/24
python gap198_fermion_mass_nogo.py     # emergence at 0.800, 53/53
```

---

## Cross-references

- `gap37_lie_algebra.py` — tanh uniqueness
- `gap38_information_geometry.py` — Poincaré metric uniqueness
- `gap85_brt_lagrangian.py` — Lagrangian (19/19)
- `gap88_axiom_to_lagrangian.py` — axiom→theorem chain (24 tests)
- `gap198_fermion_mass_nogo.py` — σ*=ln(3) (53/53)
- `gap79_inflation_tanh.py` — inflationary potential
- `gap104_convergence_band.py` — convergence in [0.781, 0.800]
- Chapter 1 (The Axiom) — d=4 fixes q=3 fixes σ*=ln(3)
- **Appendix H (The d=2 Carrier Triplet Theorem)** — σ-as-rapidity is instance §4.5 (rapidity / scalar field / projection angle = three names for the carrier coordinate); the bounded oscillator identity tanh² + sech² = 1 is the unifying mechanism behind every triplet in the catalog

---

*Bounded, associative, smooth. Three axioms. One function. One
identity. One Lagrangian. One emergence threshold. One conservation
law that runs on every substrate from quarks to cosmology.*

*The oscillator does not care what you are made of. It cares that
you are bounded.*

