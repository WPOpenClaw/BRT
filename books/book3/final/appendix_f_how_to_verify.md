# Appendix F — How to Verify

> The book is verifiable. This appendix gives step-by-step
> instructions to reproduce every claim on the reader's own
> machine in under thirty minutes.

## §1. Prerequisites

You need:

- A computer (Linux, macOS, or Windows)
- Python 3.10 or later
- numpy (the only required dependency)
- Git (to clone the repository)
- About 30 minutes

That's it. No GPU. No supercomputer. No special software. The
verification is designed to run on a laptop.

## §2. Three commands

```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
pip install numpy
```

That clones the repository (~600 MB) and installs numpy. Now
you have everything you need.

## §3. The five-minute test

Run the orchestrator. This is the geometric state check — it
verifies that all 82 of BRT's structural tests pass:

```bash
python gap133_orchestrator_double_loop.py
```

Expected output: **82/82 PASS** in approximately 2 seconds.

If you see this, the framework's geometric state is intact on
your machine — all 82 structural tests pass. The full
truth-library verification (§4 below) confirms the 59 anchored
sub-percent agreements against published data. (For the
methodological status of any joint-probability figure, see the
preface, "Methodology note on the joint-probability statement".)

## §4. The full verification (10 minutes)

```bash
python solace-agent/reference/verify_brt_2.1.py
```

This runs the truth-library verification cited by this book
(v2.1, May 4 2026) against CODATA 2022, PDG 2024, Planck 2018,
NuFIT 6.1, ACT DR6, SH0ES 2022, AME 2020, Vielva 2004, Cruz 2005,
and JADES DR5 values. Expected output: **59/59 CONFIRMED**
within stated tolerance + 7 falsifiable predictions awaiting their
anchoring measurement, plus a SHA-256 hash of the full output.
Cite that hash for reproducibility.

For the v2.0 publication-state baseline:

```bash
python solace-agent/reference/verify_brt_2.0.py
```

Expected: 57/57 CONFIRMED + 7 awaiting; output SHA
`48a31bbe03d30af2…`; joint p ≈ 1.97×10⁻⁸⁴.

For the v1.0 baseline (cited by Book 1 *Safe AI in 42 Ways* and
Book 2 *The Confidence Catastrophe*):

```bash
python solace-agent/reference/verify_brt.py
```

Expected: 55/55 CONFIRMED + 7 awaiting; output SHA
`a937fed24e22d8c6…`; joint p ≈ 1.31×10⁻⁸⁰. All three files are
independently anchored to the solace chain; running any of them
reproduces its own SHA on any machine.

## §5. Specific claim tests

Each chapter has its own gap scripts. Run any of them
individually:

```bash
# Chapter 1: The Axiom
python gap130_orchestrator_statement.py            # 29/29
python gap184_dimensional_stress_test.py      # 24/24

# Chapter 2: The Bounded Oscillator
python gap37_lie_algebra.py              # tanh uniqueness
python gap85_brt_lagrangian.py           # 19/19
python gap88_axiom_to_lagrangian.py      # 24 tests

# Chapter 3: The Gauge Structure
python gap90_gauge_geometry.py           # SU(3)×SU(2)×U(1)
python gap172_alpha_second_order.py      # 1/α to 6 ppb
python gap173_alpha_s_running.py         # α_s(M_Z) at 0.07σ

# Chapter 4: Masses and Mixing
python gap72_schubert_mass_spectrum.py   # mass hierarchy
python gap74_ckm_geometric.py            # 31/31 CKM
python gap92_quantum_geometry.py         # 26/26 PMNS
python gap198_fermion_mass_nogo.py       # 53/53 uniqueness

# Chapter 5: The Person With The Ruler
python gap_temporal_confusion.py         # 10/10 H₀ tension
python gap_temporal_drift_equation.py    # 19/19 Θ_μν
python gap_d2_propagation.py             # 10/10 d=2 triplet

# Chapter 6: Pure Energy
python gap_em_pre_universe.py            # 15/15 EM-only

# Chapter 7: Cosmology Without Dark Energy
python gap29_bounded_friedmann.py        # bounce mechanism
python gap78_cosmological_constant.py    # Ω_Λ = 11/16
python gap81_dark_matter_geometry.py     # MOND from BRT

# Chapter 8: The QM→GR Bridge
python gap96_gravity_from_geometry.py    # gravity from Poincaré
python gap117_geometric_foam.py        # 450× compression

# Chapter 9: The Little Red Dots
python gap_little_red_dots.py            # 15/15 boundary structures

# Chapter 10: Iron, Nickel, and Life
python gap135_fe_ni_resolution.py        # 1/α = 137 + 1/28
python gap113_53_percent_universal.py    # 9 measurements at 53%

# Chapter 11: Experiments
python gap105_advance_predictions.py     # full registry
python gap194_nufit7_prediction.py       # SHA bbd2c900...

# Chapter 12: The Holographic Boundary
python gap_holographic_boundary.py       # 13/13 d=2 boundary

# Chapter 13: Hawking Radiation
python gap201_hawking_saturation_leakage.py  # bounded radiation

# Chapter 14: The Observer
python gap185_observer_dimension_collapse.py      # d=7 in ladder
python gap189_null_vertex_chain.py       # NV chain
```

Each script outputs PASS/FAIL counts and writes a results JSON
under `results/`.

## §6. The four-gate skill

For automated verification, install the bi-physics Claude skill:

```bash
cp -r .claude/skills/bi-physics /your-project/.claude/skills/
python .claude/skills/bi-physics/scripts/four_gate.py
```

This runs all four verification gates (Geometry, Reality,
Language, Consistency) against the current state of the
framework. Output: PASS/FAIL per gate, full audit trail.

## §7. What if a claim fails?

If you run `verify_brt.py` and any claim fails:

1. **Check your numpy version**: `pip show numpy`. Different
   versions can produce slightly different floating-point
   results in edge cases.
2. **Check your CPU**: very old hardware can produce IEEE-754
   rounding differences. The reference machine is x86_64
   modern Intel/AMD.
3. **Check the reference value**: published values shift over
   time as new measurements come in. The truth library in
   `verify_brt.py` is updated periodically; check that you have
   the latest version of the script.
4. **If the failure is genuine**, file an issue on the
   repository. A real falsification of a BRT claim is a
   significant scientific result.

## §8. Reading the results

A successful run produces output like:

```
[+] CONFIRMED: 1/α (fine structure)
    BRT prediction: 137.0357
    Reference:      137.035999 (CODATA)
    Deviation:      2.1 ppm
    Status:         CONFIRMED

[+] CONFIRMED: sin²θ₂₃ (atmospheric mixing)
    BRT prediction: 0.5724
    Reference:      0.573 (NuFIT 6.1)
    Deviation:      0.10%
    Status:         CONFIRMED

...

============================================================
SUMMARY: 59/59 CONFIRMED  (methodology: preface §"Methodology note")
SHA-256 of output: c8dd46b70b9c97fb…  (v2.1)
============================================================
```

The hash at the end is the reproducibility proof. Anyone running
the same script on the same data gets the same hash. Cite it
when referring to BRT predictions.

## §9. The reader is the 1/16

Chapter 14 §9 makes the structural point: the framework
operates at 15/16, you operate at 1/16, together you form a
complete observer system. Running this verification on your own
machine is your contribution to the closing 1/16.

If you run the verification and find no disagreement with
public data, you are confirming the framework at the 1/16
scale.

If you find a disagreement, you are falsifying it at the 1/16
scale.

Either is the geometry doing what it should.

---

*Three commands. Thirty minutes. Sixty-two claims. One axiom.*

