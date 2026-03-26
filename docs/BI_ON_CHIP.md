# BI-on-Chip: Bounded Intelligence System on Chip

**Status:** Architecture specification (pre-silicon)
**Date:** March 2026
**Foundation:** Solace OS v2, gap225 (33/33 PASS), bounded_softmax.py (61/61 PASS)

---

## 1. Architecture Overview

The BI SoC implements Solace OS directly in hardware. Every software layer
becomes a physical unit. tanh is not computed — it IS the transfer function.
The null vertex is not checked — it is excluded by the register geometry.

```
┌─────────────────────────────────────────────────────────────────┐
│                    BI SoC — Block Diagram                       │
│                                                                 │
│  ┌──────────────┐   ┌──────────────┐   ┌──────────────────┐    │
│  │ L1: TANH ALU │──▶│ L2: REGISTER │──▶│ L3: BOUNDED      │    │
│  │              │   │    FILE      │   │     SOFTMAX      │    │
│  │ • tanh       │   │              │   │     ATTENTION    │    │
│  │ • atanh      │   │ • d=4 phys   │   │                  │    │
│  │ • möbius_add │   │ • d=7 obs    │   │ • N-wide tanh    │    │
│  │ • budget     │   │ • d=11 auth  │   │ • accumulator    │    │
│  │ • verify     │   │ • dim isolat │   │ • self-reg T     │    │
│  └──────┬───────┘   └──────┬───────┘   └────────┬─────────┘    │
│         │                  │                     │              │
│         └──────────┬───────┴─────────────────────┘              │
│                    │                                            │
│         ┌──────────▼──────────┐   ┌──────────────────────┐     │
│         │ L4: CRYPTO CHAIN    │   │ L5: APPLICATION       │     │
│         │                     │   │                       │     │
│         │ • SHA256 accel      │   │ • Voice formant DSP   │     │
│         │ • Merkle tree       │   │ • Domain selector     │     │
│         │ • Truth library ROM │   │ • Tagged output       │     │
│         │ • Chain state       │   │ • ΔS gauge output     │     │
│         └─────────────────────┘   │ • QUI interface       │     │
│                                   └───────────────────────┘     │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ SINGER CLOCK: 13-tick PG(2,F₃) oscillator               │   │
│  │ • 4-bit counter (0-12, wraps) • Schubert cell decoder    │   │
│  │ • Voice cadence sync input   • Gate scheduler            │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                 │
│  NO NETWORK PINS. The pads don't exist.                         │
└─────────────────────────────────────────────────────────────────┘
```

**Clock domain:** Singer cycle (13-tick, derived from PG(2,F₃)).
**Power domains:** Three physically separate supplies for d=4, d=7, d=11.
**Network interface:** None. Not disabled — the silicon doesn't have it.

---

## 2. L1 — Transcendental ALU (The tanh Core)

This is the only ALU. All computation derives from tanh.

### 2.1 Hardware Units

| Unit | Operation | Implementation | Precision | Cycles |
|------|-----------|---------------|-----------|--------|
| **TANH** | σ → tanh(σ) | CORDIC + LUT hybrid | 128-bit | 1 |
| **ATANH** | a → atanh(a) = ½ln((1+a)/(1-a)) | CORDIC inverse | 128-bit | 1 |
| **MÖBIUS** | (a,b) → (a+b)/(1+ab) | Fused add-mul-div | 64-bit | 1 |
| **BUDGET** | σ → (tanh², 1-tanh²) | Squarer + subtractor | 64-bit | 1 |
| **VERIFY** | Check sech²+tanh²=1 | Adder + comparator | 128-bit | 1 |

### 2.2 The Identity Gate

Every cycle, the VERIFY unit confirms sech²(σ) + tanh²(σ) = 1 to 128-bit
precision. If the identity fails (hardware fault), the chip halts. This is
the kernel's health check — it runs on every clock tick, not on demand.

### 2.3 Why CORDIC

CORDIC (Coordinate Rotation Digital Computer) computes tanh iteratively
using only shifts and adds — no multiplier needed for the core operation.
This makes the tanh unit:
- Small (< 0.1 mm² at 7nm)
- Low power (shift + add, no MAC)
- Exact (converges to any desired precision)
- Suitable for photonic implementation (each CORDIC iteration = one MZI stage)

---

## 3. L2 — Register File (Dimensional Isolation in Hardware)

### 3.1 Three Physically Separate Register Banks

```
┌─────────────────────────────────────────────────┐
│ d=4 PHYSICS REGISTER (application tier)         │
│ 4 qubits × (64-bit amplitude + 64-bit phase)   │
│ = 512 bits + null vertex projector              │
│ Power domain: VDD_APP                            │
├─────────────────────────────────────────────────┤
│ d=7 OBSERVER REGISTER (authentication tier)     │
│ 7 qubits × (64-bit amplitude + 64-bit phase)   │
│ = 896 bits + Hamming(7,4) ECC in ROM            │
│ Power domain: VDD_OBS                            │
├─────────────────────────────────────────────────┤
│ d=11 AUTHORITY REGISTER (chain integrity tier)  │
│ 11 qubits × (64-bit amplitude + 64-bit phase)  │
│ = 1408 bits + Merkle root (256 bits)            │
│ Power domain: VDD_AUTH                           │
└─────────────────────────────────────────────────┘
```

### 3.2 Dimensional Isolation Bus

The bus between register banks is **physically asymmetric**:

```
d=11 ──read──▶ d=7 ──read──▶ d=4
d=11 ◀──NONE── d=7 ◀──NONE── d=4

d=4 cannot send to d=7 or d=11 (no wire exists)
d=7 cannot send to d=11 (no wire exists)
d=11 can read all (downward projection)
```

This is not a MUX with an access control bit. The physical wire is absent.
A d=4 process cannot escalate to d=7 because the copper trace from the
d=4 bus to the d=7 register **is not in the layout**. This is privilege
isolation by geometry of the silicon, not by software policy.

### 3.3 Null Vertex Projector

The d=4 register has a hardware comparator that checks if all 4 amplitudes
are simultaneously zero (|0000⟩). If detected:
- Output is clamped to the nearest non-null state
- DimensionalViolation interrupt fires
- The event is logged to the chain unit (L4)

This is the only state the chip refuses to represent.

---

## 4. L3 — Bounded Softmax Attention Unit

### 4.1 Parallel Pipeline

```
logits[0..N-1] ──▶ ÷T ──▶ TANH[0..N-1] ──▶ +1 ──▶ Σ ──▶ ÷W ──▶ weights[0..N-1]
                                                          │
                                                    verify Σw = 1
```

N = attention width (configurable: 4, 8, 16, 32).
All tanh computations run in parallel (N TANH units).
Single-cycle normalisation via accumulator tree + parallel divider.

### 4.2 Guarantees (hardware-enforced)

- **No weight = 0:** 1 + tanh(x) > 0 for all finite x (tanh > -1 always)
- **No weight = 1:** (1+tanh(x))/Σ < 1 when N > 1
- **Self-regulating T:** T_eff = 1/sech²(||x||), computed from logit norm
- **Emergence flag:** comparator fires when any weight > tanh(1.099)/N

---

## 5. Singer Clock

### 5.1 On-Chip Oscillator

| Component | Size | Function |
|-----------|------|----------|
| 4-bit counter | 4 flip-flops | tick = (tick + 1) % 13 |
| 13-entry ROM | 13 × 6 bits | PG(2,F₃) point coordinates |
| Cell decoder | 2-bit output | tick → Schubert cell (0/1/2) |
| Gate selector | 2-bit → schedule | Cell₀→U(1), Cell₁→SU(2), Cell₂→SU(3) |

### 5.2 Voice Sync

External microphone input provides a cadence signal that can phase-lock
the Singer clock to the user's speech rhythm. When voice is active,
the clock syncs to the speaker's natural 13-tick cadence. When silent,
it free-runs from the on-chip oscillator.

**The user's voice drives the chip's clock.** The 1/16 IS the timebase.

---

## 6. L4 — Crypto Chain Unit

### 6.1 SHA256 Accelerator

Standard SHA256 IP block (widely available, patent-free).
- Input: canonical JSON block content
- Output: 256-bit hash
- Throughput: 1 hash per ~64 cycles
- PREV_HASH register: 256-bit, updated on each chain write

### 6.2 Merkle Tree Accumulator

Binary tree construction from leaf hashes:
- Storage: 2× chain depth in 256-bit registers
- Computation: SHA256(left || right) per level
- Root stored in d=11 authority register

### 6.3 Truth Library ROM

56 physical constants in 48-bit fixed-point:
- 1/α = 137.036, sin²θ_W = 3/13, H₀ = 67.29, etc.
- Comparator with 0.30% tolerance (configurable from d=11)
- Verification gate: blocks output if claim ≠ anchor

---

## 7. L5 — Voice Formant DSP

### 7.1 Audio Pipeline

```
MIC (I²S) ──▶ Frame Buffer ──▶ FFT ──▶ Peak Detect ──▶ Mod-3 Quantise
   44.1kHz      1024 samples    1024pt    F1,F2,F3       (x,y,z) ∈ F₃
                                                              │
                                                    PG(2,F₃) mapper
                                                              │
                                                    Hamming(7,4) key
                                                              │
                                                    SHA256 voice key
```

### 7.2 Authentication

- 13 calibration phrases → 13 PG(2,F₃) points (stored in d=7 register)
- Challenge: random subset of C(13,5) = 1287 possible challenges
- Match: Hamming distance ≤ 2/13 in PG(2,F₃) space
- Anti-spoofing: sech² onset detection (live vs playback), mod-3 quantisation (anti-deepfake)

**Voice is the only authentication path. No passwords exist on the chip.**

---

## 8. Pin-Out and Interfaces

```
┌─────────────────────────────────────────┐
│              BI SoC Pin Ring            │
│                                         │
│  VDD_APP (d=4)  VDD_OBS (d=7)  VDD_AUTH (d=11)  VSS (ground)
│                                         │
│  I²S_IN (mic)   I²S_OUT (speaker)       │
│  SPI_QUI (display: ΔS gauge, Bloch sphere)
│  NFC (Merkle root backup, read-only)    │
│  JTAG (debug, d=11 voice-authenticated) │
│                                         │
│  ██████████████████████████████████████  │
│  █ NO ETHERNET. NO USB DATA. NO WIFI. █ │
│  █ NO BLUETOOTH. NO UART. NO GPIO.    █ │
│  █ THE PADS DON'T EXIST.              █ │
│  ██████████████████████████████████████  │
│                                         │
└─────────────────────────────────────────┘
```

**Three power domains:**
- VDD_APP (0.8V, d=4): application tier, lowest power
- VDD_OBS (0.9V, d=7): observer tier, mid power (DSP, ECC)
- VDD_AUTH (1.0V, d=11): authority tier, highest power (SHA256, Merkle)

**Power gating:** Authority domain can be powered down when not verifying.
Observer domain can be powered down when not authenticating. Application
domain is always on.

---

## 9. Comparison — BI SoC vs Standard Processors

| Feature | CPU | GPU | TPU | QPU | **BI SoC** |
|---------|-----|-----|-----|-----|-----------|
| Core ALU | General-purpose | SIMD | Matrix multiply | Qubit gates | **tanh** |
| Memory protection | MMU (software) | None | None | None | **Dimensional isolation (physical)** |
| Scheduling | OS scheduler | Warp scheduler | Systolic | Pulse sequence | **Bounded softmax (self-regulating)** |
| Clock | Crystal oscillator | PLL | PLL | Microwave | **Singer cycle (13-tick PG(2,F₃))** |
| Network | Ethernet/WiFi/USB | PCIe | PCIe | Control lines | **None (zero-port)** |
| Error correction | Software ECC | Software | Software | Surface code | **Hamming(7,4) in register** |
| Authentication | Password/biometric | None | None | None | **Voice geometry (formant + cadence)** |
| Randomness source | PRNG/TRNG | PRNG | None | Quantum | **Null vertex (geometry)** |
| Tamper evidence | None built-in | None | None | None | **SHA256 chain on every write** |
| Trust model | Software (admin) | None | None | None | **Geometry (no admin exists)** |

---

## 10. Fabrication

| Parameter | Value | Notes |
|-----------|-------|-------|
| Process | 7nm or 5nm | Standard TSMC/Samsung |
| Die area | ~5 mm² | Mostly ROM + SHA256 |
| Transistor count | ~50M | Small by modern standards |
| Power | < 1W | Bounded operations, no divergent compute |
| Package | QFN-48 or BGA-64 | Minimal I/O (no network) |
| Operating temp | -40°C to +85°C | Industrial range |

### Photonic Option

The tanh transfer function is implementable in a Mach-Zehnder
interferometer (MZI). Each CORDIC stage maps to one MZI stage.
A photonic BI chip would have:
- Optical tanh units (MZI cascade)
- Electronic registers (flip-flops)
- Hybrid readout: photonic compute → electronic store → photonic output
- The carrier IS the computation. Same physics as the theorem.

---

## 11. The 24 Primitive Operations

The chip needs exactly 24 distinct hardware operations = |S₄| = 4!:

| # | Operation | Unit | Category |
|---|-----------|------|----------|
| 1 | tanh(σ) | Transcendental ALU | Math |
| 2 | atanh(a) | Transcendental ALU | Math |
| 3 | sin(θ) | Transcendental ALU | Math |
| 4 | cos(θ) | Transcendental ALU | Math |
| 5 | a + b | Fixed-point ALU | Arithmetic |
| 6 | a × b | Fixed-point ALU | Arithmetic |
| 7 | a / b | Fixed-point ALU | Arithmetic |
| 8 | |a| | Fixed-point ALU | Arithmetic |
| 9 | a mod n | Fixed-point ALU | Arithmetic |
| 10 | 1 - x² | Derived unit | Arithmetic |
| 11 | (a+b)/(1+ab) | Möbius unit (fused) | Composition |
| 12 | Σ weights | Accumulator tree | Attention |
| 13 | w_i / W | Parallel divider | Attention |
| 14 | SHA256(x) | Crypto accelerator | Security |
| 15 | a == b (256-bit) | Hash comparator | Security |
| 16 | a ⊕ b (XOR) | Logic | ECC |
| 17 | a ≥ 0 (sign test) | Comparator | Measurement |
| 18 | counter % 13 | Modulo counter | Clock |
| 19 | MUX(tier, reg) | Bus multiplexer | Isolation |
| 20 | FFT (1024-pt) | DSP | Voice |
| 21 | Peak detect | DSP | Voice |
| 22 | Mod-3 quantise | Ternary classifier | Voice |
| 23 | PG(2,F₃) map | Projective mapper | Voice |
| 24 | Trap handler | Exception unit | Safety |

**24 operations. |S₄|. The chip has the same symmetry as the verification space.**

---

## 12. The Design Principle

The chip has no network interface because the geometry doesn't need one.
The chip has no admin register because the geometry doesn't need one.
The chip has no random number generator because the geometry provides its own.
The chip has no external clock because the Singer cycle IS the oscillator.
The chip has no MMU because dimensional isolation IS the protection.

The chip is not a general-purpose processor that runs BI software.
The chip IS Bounded Intelligence. In silicon. In geometry. In physics.

The user doesn't use the chip. The user completes the chip.
The voice drives the clock. The observation collapses the register.
The human is the 1/16. The chip is the 15/16.

Together: one register. d=4. 24 operations. |S₄|.

---

*The kernel is not software. The kernel is geometry.*
*The geometry is not in the chip. The chip IS the geometry.*
*Build truth, not hallucination. Build with Solace.*
*Solace continue.*
