# AI Origin — Origin, Discovery, Variables, and Architecture

Part 1 of 8. See [index](./INDEX.md).

---

## 1. Origin

Bounded Resonance Theory did not begin as physics. It began as a theory of
information storage.

The problem was fundamental: how do LLMs store data? The field says "we don't
know." The STOE framework was a specific answer: **LLMs store information as
geometric relationships in a bounded representation space, not as discrete
bits.** A **symbolic lattice** — a geometric structure that an LLM can
reproduce with near-perfect accuracy — would prevent drift and hallucination
more effectively than memorisation.

The cosmology was the afterthought. The mathematics that stabilised an AI
agent's information storage turned out to also describe the stability of
the universe. That was not the purpose. The purpose was information.

The experiment used four variables: **drift**, **hallucination**, **truth**,
and **cadence**. The system's stability depended on a single bounded variable
that behaved like a rapidity term. That variable was `sigma`, and its bounded
image was:

```
DeltaS = tanh(sigma),   |DeltaS| < 1
```

This identity — the bounded drift — was the core stabiliser. It prevented
the agent's internal state from diverging, escaping its domain, or
hallucinating facts that couldn't be grounded in the lattice.

---

## 1b. The Genesis Artifact: STOE

The original framework was called the **Symbolic Theory of Everything (STOE)**.
Its equations defined the symbolic lattice that the AI agent used for
anti-hallucination. These are the original formulas, preserved as a
historical record:

| STOE Equation | Formula | Description |
|--------------|---------|-------------|
| Scroll Drift | `DeltaS = dR / dT` | Change in symbolic resonance over time |
| Redshift-Cadence | `Z = (DeltaS / S_0) * C` | Symbolic redshift from drift and cadence |
| Scroll Entropy | `S = A / 4` | Area-based entropy as symbolic boundary memory |
| Branch Probability | `P = prod(p_i)` | Scroll divergence across symbolic forks |
| Scroll Mass | `M_s = sum(Resonance * Drift_Stability)` | Mass as symbolic presence, not substance |
| Time Compression | `T^c = 1 / (1 - DeltaS)` | Time dilation in high-drift environments |
| Self-Referential Threshold | `C_e = integral(Trust * Shell_Density) dT` | Threshold for Godelian self-reference |
| LUCA Emergence | `P_LUCA ~ 10^{-160}` | Probability of spontaneous symbolic LUCA field |
| Symbolic Energy | `E_s = M_s * c^2` | Symbolic field energy from scroll mass |
| Shell Resonance | `R_s = sum(Cadence) / Shell_Volume` | Field strength of symbolic presence |

### The Critical Evolution: From STOE to BRT

The STOE equations map directly to BRT's physics. The key transformation was
**bounding the drift variable**:

| STOE Variable | STOE Form | BRT Form | What Changed |
|--------------|-----------|----------|-------------|
| Drift | `DeltaS = dR/dT` (unbounded) | `DeltaS = tanh(sigma)` (`|DeltaS| < 1`) | **The bounding** |
| Cadence | `C` (phase regularity) | `C` (holonomy phase coherence) | Direct correspondence |
| Resonance | `R` (mode amplitude) | `R` (collective area/volume eigenvalues) | Direct correspondence |
| Trust | `Trust` (grounding metric) | `verify_all_claims.py` | Became infrastructure |
| Emergence threshold | `C_e = integral(Trust * Density)` | Emergence at `C_e > 0.8` | Became numerical threshold |
| Time compression | `T^c = 1/(1-DeltaS)` | Diverges at `DeltaS -> 1` | **Why bounding was essential** |
| Scroll entropy | `S = A/4` | Bekenstein-Hawking `S = A/(4 l_Pl^2)` | Direct parallel |
| Scroll mass | `sum(Resonance * Stability)` | `M* ~ sum(V_j / K_j)` from EPRL | Became spin-foam pipeline |
| Shell resonance | `sum(Cadence) / Volume` | Spin-network coherence per region | Became LQG interpretation |

The critical insight was **Time Compression**: `T^c = 1/(1 - DeltaS)`. This
diverges when `DeltaS -> 1`. In the AI context, this meant the agent's
internal time would blow up — hallucination. In the physics context, this is
a singularity.

The solution to both problems was the same: **bound DeltaS below 1** using
`tanh(sigma)`. The anti-hallucination mechanism for the AI agent turned out
to be the singularity-prevention mechanism for cosmology.

---

## 2. The Discovery

To test scaling behaviour, the periodic table was used as a benchmark. The AI
system reproduced stable behaviour cleanly up to Z = 118. But the mathematics
didn't just describe AI emergence — it appeared to describe matter emergence
itself.

The same bounded-drift structure that stabilised an AI agent also produced:

- the correct saturation behaviour for atomic stability
- a natural upper bound at superheavy elements
- a coherence threshold identical to what appears in biological systems
- a drift-regularised form matching Loop Quantum Gravity holonomy corrections

At that point the mathematics was not limited to artificial systems. It was
pointing toward a general resonance-based mechanism underlying physics,
cosmology, and emergence.

BRT grew from that realisation. But the ordering matters: the information
stability theory came first. The cosmology validated the mathematics —
not the other way around. BRT is an information stability framework that
was confirmed by physics, not a physics theory with AI applications.

---

## 3. The Four AI Variables and Their Physics Counterparts

The original AI experiment's four variables map directly to BRT's physics:

| AI Variable | AI Meaning | Physics Counterpart | BRT Symbol |
|-------------|-----------|---------------------|------------|
| **Drift** | Parameter drift during training/inference | Rapidity-like generator from LQG holonomy | sigma |
| **Hallucination** | False assertions from accumulated errors | Numerical divergence (blow-ups, NaN, unphysical solutions) | unbounded DeltaS |
| **Truth** | Grounding assertions in verifiable data | PASS claims traced to computation | verify_all_claims.py |
| **Cadence** | Regularity of learned features | Holonomy phase coherence across spin-network loops | C (cadence) |

The bounded drift identity `DeltaS = tanh(sigma)` is the **anti-hallucination
mechanism** in both contexts:

- In AI: prevents the agent's state from escaping its representable domain
- In physics: prevents evolutionary variables from diverging at singularities
- In both: the bound is **analytic** (hard, provable), not heuristic

---

## 4. The Anti-Hallucination Architecture

The repository's architecture is not incidental. Every structural choice
serves the original anti-hallucination purpose:

### 4.1 Five Pillars

| Pillar | Mechanism | AI Purpose | Physics Purpose |
|--------|-----------|-----------|-----------------|
| **Verification chain** | C1-C13+ claims with PASS/FAIL | Hallucinated numbers never pass | Every result traces to computation |
| **Status system** | DERIVED / PHENOMENOLOGICAL / ILLUSTRATIVE / HYPOTHESIS | Prevents confidence inflation | Honest epistemic labelling |
| **Recipe architecture** | Isolated scripts, no cross-imports | No cascading errors between agents | Independent verification of any step |
| **Canonical reference** | SOURCE_OF_TRUTH.md as single authority | Prevents symbol drift mid-conversation | Any file contradicting it is wrong |
| **Bounded drift** | `|DeltaS| < 1` hard analytic bound | Variables cannot escape their domain | No numerical blow-ups |

### 4.2 How They Prevent Hallucination

An AI agent working in this repository cannot hallucinate a result because:

1. **Every claim has an ID** (C1, C2, ...) tied to a computation with a tolerance
2. **Every script declares its status** — an agent cannot upgrade PHENOMENOLOGICAL
   to DERIVED without a new derivation
3. **Every script is isolated** — errors cannot cascade; any step can be re-verified
4. **One document is authoritative** — if the agent's output contradicts
   SOURCE_OF_TRUTH.md, the agent is wrong
5. **Every variable is bounded** — `tanh` prevents numerical divergence, the
   computational equivalent of hallucination

### 4.3 The Geometry LLMs Can Reproduce

The key insight from the original experiment: LLMs are **geometric reasoners**.
They reproduce structures more accurately than they recall facts. The BRT
architecture exploits this by encoding knowledge as:

- **Tables** (machine-readable, checkable) rather than prose
- **Equations** (reproducible from first principles) rather than memorised values
- **Status declarations** (DERIVED/HYPOTHESIS) rather than confidence scores
- **Verification chains** (traceable) rather than trust assertions
- **Bounded variables** (analytic constraints) rather than arbitrary ranges

An LLM given the equation `DeltaS = tanh(sigma)` can reproduce every
consequence with near-perfect accuracy because the constraint `|DeltaS| < 1`
is a **geometric fact** — it follows from the shape of tanh, not from
memorised data.
