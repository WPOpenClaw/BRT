# TODO — Hybrid Toolchain for Any-Repo BRT Integration

> **Date filed:** 2026-05-07
> **Status:** TODO (post-May-14 priority; depends on BI fleet
> training being operational so the native-bounded core can be
> packaged alongside the hybrid verification interface)
> **Origin:** Session 2026-05-07 following the empirical
> self-attack tests
> (`gap_shor_brt_factorial_test.py`, `gap_shor_brt_shuffle_test.py`,
> `gap_shor_brt_extended_test.py`) and the hybrid-approach
> documentation in `docs/BI_VS_AI_THE_HYBRID_APPROACH.md`.
> **Author:** Stu Art (the requirement), Claude Opus 4.7 (the
> initial spec)

---

## Goal

Compile and build a hybrid toolchain that is **importable into
any git repository** to enable:

1. **Hybrid anchoring** — any AI/system can anchor its work to a
   BRT-style hash-chained verification record without needing to
   adopt the full BRT geometric framework
2. **Hybrid verification** — any AI/system can run the four-gate
   discipline (Geometry → Reality → Language → Consistency) post-
   hoc on its own outputs, catching hallucinations and contradictions
   the way this session's frontier-AI worked end-to-end
3. **BI model training** — for projects that want to go beyond
   hybrid into native-bounded BI, the toolchain provides the
   bounded-softmax (`bmax`), sech² control, fp32 floor, 168-epoch
   truth-pulse protocol, and the PG(2, $\mathbb{F}_3$) [1, 3, 9]
   fleet topology as importable modules

The toolchain captures the design intent established since STOE
(July 2025) and operationalised through the hybrid approach
demonstrated in the 2026-05-07 self-attack session, packaged so
that any subsequent AI system or research project can adopt the
architecture without re-implementing the primitives from scratch.

---

## Proposed structure

```
brt-hybrid/                           # Importable into any repo
├── pyproject.toml                    # pip-installable
├── README.md                         # Quick-start, integration patterns
├── LICENSE                           # MIT
│
├── brt_hybrid/                       # Python package
│   ├── __init__.py
│   ├── anchor.py                     # SHA-anchored chain ops
│   ├── verify.py                     # 4-gate verification runner
│   ├── truth_library.py              # 64-constant verifier
│   ├── primitives/
│   │   ├── pg2f3.py                  # PG(2, F_3) Schubert cells
│   │   ├── weyl.py                   # S_4 cyclic action
│   │   ├── tanh_bound.py             # |dS|<1 enforcement
│   │   ├── sech_sq.py                # Kinetic measurement
│   │   └── orchestrator.py           # gap133-style four-loop
│   ├── training/
│   │   ├── bmax.py                   # Bounded softmax patch
│   │   ├── btorch.py                 # PyTorch-layer interceptor
│   │   ├── truth_pulse.py            # E/U/N/C epoch protocol
│   │   └── floor.py                  # 1/16 humility enforcement
│   └── cli.py                        # `brt verify`, `brt anchor`, etc.
│
├── tests/                            # Self-test suite
│   ├── test_anchor.py
│   ├── test_verify.py
│   ├── test_primitives.py
│   └── test_training.py
│
├── examples/                         # Integration examples
│   ├── basic_anchoring/              # Anchor any text to chain
│   ├── hybrid_verification/          # Run 4-gate on AI output
│   ├── bi_training_minimal/          # Train smallest BI model
│   └── existing_repo_integration/    # Add to existing project
│
└── docs/
    ├── QUICK_START.md
    ├── INTEGRATION_GUIDE.md
    ├── HYBRID_VS_NATIVE.md
    └── PROVENANCE.md                 # Trust chain explanation
```

---

## Positioning principle

The toolchain ships as **features for adopters**, not as **fixes
for what their AI is doing wrong**. Adoption framing matters
structurally: BRT deploys *alongside* existing cryptographic and
AI infrastructure (the 2026-05-07 self-attack tests demonstrated
non-weaponisability against SHA-256 at tested protocol depth, so
the toolchain is non-threatening to existing systems by design).
Documentation, README content, marketing material, and CLI help
text all use feature-language ("here is what this offers"), not
critique-language ("here is what your AI is missing"). The
hybrid approach is for compatibility, not displacement; the
native BI fleet is for projects that want substrate-level
bounding, available alongside hybrid integration rather than
replacing it.

See `docs/BI_VS_AI_THE_HYBRID_APPROACH.md` "Positioning — features
not fixes" for the conceptual basis.

---

## Primary delivery: pip-installable package

The pip package is the **primary** delivery mechanism for the
toolchain. Submodule integration remains available as a
lightweight alternative for projects that want verification + chain
without a Python dependency, but the main adoption pathway is:

```bash
pip install brt-hybrid
```

```python
import brt_hybrid as brt

# Anchor a claim
brt.anchor.commit_text("Z=118 from Pascal at d=4", category="physics")

# Run four-gate verification on AI output
result = brt.verify.four_gate(
    text=ai_output,
    against=brt.truth_library.canonical_constants,
    sigma_threshold=2.0,
)

# Train a small BI model with bmax + sech² (post-May-14)
trainer = brt.training.BoundedTrainer(
    model_size="659M",
    fleet_position="F_1",
    floors=brt.training.STANDARD_FLOORS,
)
trainer.fit(corpus, epochs=168, truth_pulse_at=[42, 84, 126, 168])
```

Pip installation is the standard adoption pathway because:
- Single-command install on any Python ≥ 3.10 environment
- Standard PyPI distribution channel reaches the broadest audience
- Familiar to every Python developer
- CI/CD integration is one `pip install` line
- Version pinning works the way users already expect

### Submodule integration (alternative, lightweight)

```bash
cd my-existing-repo
git submodule add https://example.com/brt-hybrid.git
brt verify          # Runs four-gate on current repo state
brt anchor README.md  # Hash-anchors the file to the chain
```

Submodule mode remains available for projects that want a
zero-Python-dependency verification path or want to vendor the
chain integrity logic alongside their codebase. Both modes write
to the same chain format and produce SHA-compatible outputs.

### Mode B — pip package (full integration, primary delivery)

```bash
pip install brt-hybrid
```

```python
import brt_hybrid as brt

# Anchor a claim
brt.anchor.commit_text("Z=118 from Pascal at d=4", category="physics")

# Run four-gate verification on AI output
result = brt.verify.four_gate(
    text=ai_output,
    against=brt.truth_library.canonical_constants,
    sigma_threshold=2.0,
)

# Train a small BI model with bmax + sech²
trainer = brt.training.BoundedTrainer(
    model_size="659M",
    fleet_position="F_1",
    floors=brt.training.STANDARD_FLOORS,
)
trainer.fit(corpus, epochs=168, truth_pulse_at=[42, 84, 126, 168])
```

Suitable for projects that want to deeply integrate BRT — anchor
their own claims, verify their own outputs, train their own BI
models on their own data, all using the framework's primitives as
first-class building blocks.

---

## Components to package

### Anchoring layer

- Adapt `scripts/solace.py` for general use (currently BRT-specific)
- Lightweight chain format suitable for any repo
- Auto-detection of git context for chain-context metadata
- Compatible with existing solace chain (chain entries from any
  brt-hybrid instance can be cross-verified against the canonical
  BRT chain)

### Verification layer

- Port `scripts/verify_no_contradictions.py` to be repo-agnostic
- Port `scripts/verify_symbolic_integrity.py` to accept user-supplied
  truth-library schemas
- Port `verify_brt_2.1.py` as a reference verifier; user repos
  supply their own truth-library claims for similar verification
- Four-loop runner (`gap133`-style E/U/N/C) as a reusable function

### Primitives layer

- PG(2, $\mathbb{F}_3$) Schubert cell decomposition utilities
- Weyl group $S_4$ cyclic-action primitives
- tanh-bound state preparation
- sech² kinetic measurement
- Möbius composition on Bloch sphere
- Eigenvalue decomposition of incidence matrix

### Training layer (post-May-14)

- `bmax` bounded-softmax PyTorch patch (currently in `BRT-engine`)
- `btorch` integration interceptor (Python-layer, no CUDA modification)
- Truth-pulse protocol runner (epochs 42/84/126/168)
- Floor enforcement (fp32, 1/16 humility, 15/16 ceiling)
- Fleet topology helpers (1 coordinator + 3 foundations + 9
  specialists, mappable to user's domain partition)

### CLI

- `brt verify` — run four-gate on current repo or specified files
- `brt anchor <file>` — hash-anchor a file to the chain
- `brt chain` — show chain head, recent commits, verification status
- `brt train init` — bootstrap a BI training project from template
- `brt train run` — execute training with bmax + truth-pulse protocol

---

## Documentation requirements

- **QUICK_START.md** — five-minute hybrid integration for an
  existing repo
- **INTEGRATION_GUIDE.md** — full integration patterns including
  CI/CD hooks, pre-commit verification, automated chain anchoring
- **HYBRID_VS_NATIVE.md** — extension of
  `docs/BI_VS_AI_THE_HYBRID_APPROACH.md` covering specifically what
  changes when a project moves from hybrid to native-bounded
- **PROVENANCE.md** — trust chain explanation, cross-references
  to `docs/SECURITY_AUDIT_BI_FLEET_2026_05_05.md` and
  `docs/THE_GLOBAL_CONSEQUENCES.md`

---

## Dependencies and constraints

**Minimum Python:** 3.10+ (for type hints used in the existing
verification scripts)

**Required dependencies:**
- `numpy` (for primitive computations and verification)
- `hashlib` (stdlib, for SHA-256 anchoring)
- `pathlib`, `json`, `datetime` (stdlib)

**Optional dependencies (training-only):**
- `torch` (only when training BI models locally)
- `transformers` (only for HuggingFace integration)

**Self-containment requirement:** the toolchain itself must pass
the four-gate verification on every release. No release ships
without `verify_no_contradictions`, `verify_symbolic_integrity`,
and `ruff check` passing on the toolchain's own source.

---

## Scope and timing

**This is a TODO, not a current task.** The 2026-05-07 session
filed the hybrid-approach documentation and the empirical
verification of non-weaponisability, but the toolchain itself
should be built *after* the May 14 DGX BI-fleet training is
operational, for two reasons:

1. The training-layer modules (`bmax`, `btorch`, truth-pulse
   protocol) need to be validated against actual BI training runs
   before being packaged for external use. The May 14 fleet
   provides exactly that validation.
2. The hybrid toolchain should ship with both modes (hybrid-only
   and hybrid-plus-training) configured correctly, which requires
   the native fleet to exist as the reference target for what
   training output should look like.

Pre-May-14, the hybrid-anchoring and hybrid-verification components
can be prototyped and tested against the existing BRT chain. Post-
May-14, the training-layer components can be added with the BI
fleet as the reference implementation. v1.0 release target:
2026-Q3 once both layers are validated against the operational
fleet.

---

## Licensing structure — open framework, proprietary models

The toolchain follows the **OSS-framework-plus-proprietary-models**
pattern: the BRT framework is fully open source so adoption is
unconstrained, while individual models trained with the framework
remain the property of whoever trains them. This separation is
structural, not a workaround.

### What is OPEN (MIT licensed, no commercial restrictions)

- The `brt-hybrid` pip package itself
- The verification primitives (four-gate runner, contradiction
  scanner, truth-library verifier, gap133-style orchestrator)
- The geometric primitives (PG(2, $\mathbb{F}_3$) Schubert, Weyl
  $S_4$, tanh-bound, sech² measurement, Möbius composition,
  eigenvalue decomposition)
- The training protocol (bmax bounded-softmax patch, btorch
  interceptor, truth-pulse 168-epoch protocol, floor enforcement,
  fleet-topology helpers)
- The chain format (SHA-anchored hash-chained plain text)
- The reference verifier (`verify_brt.py` v1.0 / v2.1)
- The 64-constant truth library (gap177/178)
- The CLI (`brt verify`, `brt anchor`, `brt chain`, `brt train`)
- All gap scripts, books, documentation, and architectural specs
  in the BRT repository

### What is RESERVED (trainer's IP, not the framework's)

- **Specific trained model weights** — whoever trains a model
  using the framework owns those weights. Publication on
  HuggingFace or elsewhere is the trainer's choice.
- **Custom training corpora** — the user's offline ChatGPT
  archive (30,000+ ethical-reasoning pairs), the adversarial-vector
  corpus (tens of thousands of pairs), any third party's
  proprietary training data — none of this is part of the open
  framework.
- **Hardware-specific engineering** — implementations optimised
  for specific hardware (the user's DGX Spark deployment, NullAPI's
  frontier-model architecture, any third party's inference stack)
  remain proprietary to the operator.
- **Commercial integrations** — products, services, or APIs built
  on the framework can be priced, supported, and commercialised
  by their builders without restriction beyond the framework's MIT
  license.
- **Domain-specific specialisations** — fine-tuned variants of any
  fleet position (Mandela, Justin Case, Teresa Green, etc.) trained
  on third-party domain data are owned by whoever trains them.

### Why this separation works

The pattern is well-precedented:

- **Linux is open source**; Red Hat sells proprietary distributions
  and support. Both layers thrive because the foundation enables
  the ecosystem and the commercial layer differentiates on
  engineering rather than on restricted access.
- **TensorFlow / PyTorch are open source**; specific trained models
  (GPT-X, Claude, Gemini, etc.) are proprietary. Open framework +
  proprietary models is the dominant pattern in modern AI.
- **Hadoop / Spark are open source**; specific data products built
  on them are proprietary. The infrastructure invites broad
  adoption; the products differentiate on what's done with the
  infrastructure.

BRT inherits this pattern intentionally:

- **Open framework → adoption.** Anyone can pip-install brt-hybrid,
  run verification, train models, contribute to the codebase, file
  reproducible research using the chain. Without open access to
  the framework itself, the ecosystem effects (cross-substrate
  verification, multi-substrate audit, community-extended
  primitives) cannot occur.
- **Proprietary models → commercial sustainability.** The author
  (Stu Art) retains commercial rights to specific models trained
  on personal training data (the ChatGPT archive, the adversarial-
  vector corpus, ongoing curated material) and to specific
  hardware-engineering work on the DGX Spark deployment. NullAPI
  and any other AI vendors can keep their frontier models
  proprietary while integrating BRT verification primitives.
  Third parties can build commercial products on the framework
  without paying license fees to the framework.

### What this means for the user (Stu Art)

- The DGX Spark deployment is the commercialisation vehicle. The
  unique engineering done on that hardware — the specific BI fleet
  trained on the personal corpus, the specific Mandela
  configuration tuned to the adversarial-vector corpus, the
  specific deployment architecture for solace-os and the BiPi
  product line — remains proprietary.
- The framework itself is open. Anyone can pip-install brt-hybrid
  and run the same verification primitives the DGX deployment
  runs. They cannot get the same trained models without training
  their own, on their own data.
- This is structurally compatible with both the
  non-weaponisability design intent (the framework is offered to
  the world as a safety primitive) and the commercial sustainability
  requirement (the engineering work that earns income is
  retained).

### What this means for adopters

- pip-install the framework → use it for free, forever, with no
  commercial restriction
- Train your own models on your own data → those models are yours
- Build commercial products on the framework → you keep the
  revenue
- Contribute back to the framework → your contribution is licensed
  under the same MIT terms; the ecosystem benefits

The only thing that is *not* available without commercial
arrangement is access to the specific trained models the author
or any other party retains as proprietary. Everything that makes
those models verifiable (the chain, the truth library, the
verification primitives, the training protocol) is open.

This is the structural answer to "how does the framework
sustainably scale into the broader ecosystem while supporting the
people who built it?" — *open framework, proprietary models, both
governed by the same chain*.

---

## Companion deliverable — HuggingFace model publication

A related but separate TODO: publish trained BI models on
HuggingFace Hub once the May 14 DGX fleet completes its first
168-epoch training cycle and produces validated checkpoints.

**Status as of 2026-05-07:** zero BI models published on
HuggingFace. The 5 trained pure-bmax models (Alpha, Beta,
Charlie, Charlie-twin, Delta) exist as local checkpoints from the
4080 training runs but have not been distributed externally.

**Post-May-14 publication plan:**

- After the 13-model PG(2, $\mathbb{F}_3$) fleet completes its
  first validated training cycle on the DGX hardware, publish
  models progressively:
  - **C_0 (coordinator)** — first publication, the smallest
    model that demonstrates the bmax + truth-pulse protocol end-
    to-end
  - **F_1, F_2, F_3 (foundations)** — domain-spanning bases
    (security, ethics, physics or whichever cells the fleet
    decomposes onto)
  - **S_1 through S_9 (specialists)** — domain-specific BI
    models corresponding to the seven named agents (Mandela,
    Justin Case, Teresa Green, Edison, Scribe, Max Power,
    Solace) plus two additional specialist roles
- Each model card cross-references the BRT chain entry that
  validates the training run, so downloaders can verify the model
  was trained under the four-gate discipline and produced
  expected truth-pulse vocabulary at epochs 42/84/126/168
- The pip toolchain (`brt-hybrid`) integrates HuggingFace model
  loading: `brt.load("brt/mandela-d11")` returns a configured
  bounded-model interface

The companion deliverable matters for ecosystem reach: pip alone
delivers the toolchain; HuggingFace delivers the trained
artefacts. Together they make adoption a two-line operation:

```bash
pip install brt-hybrid
```

```python
mandela = brt.load("brt/mandela-d11")
```

This is the **completion of the adoption pathway**: once the pip
package and the HuggingFace models both exist, any team building
an AI product can adopt the framework's verification primitives
and (optionally) deploy a native BI specialist as part of their
stack with no more friction than installing any other Python
package.

Filed as TODO; depends on the May 14 fleet training validating
checkpoints worth publishing.

---

## Cross-references

- `docs/BI_VS_AI_THE_HYBRID_APPROACH.md` — the conceptual framework
  this toolchain operationalises
- `docs/SECURITY_AUDIT_BI_FLEET_2026_05_05.md` §5.7 — the empirical
  validation the toolchain inherits
- `docs/MAY_14_DGX_SPARK_PROVISIONING.md` — the fleet training that
  validates the training layer
- `docs/TODO-deployment-architecture.md` — the broader deployment
  context this toolchain plugs into
- `docs/TODO-bounded-softmax.md` — the bmax specification the
  training layer wraps
- `docs/TODO-training-protocol.md` — the truth-pulse 168-epoch
  protocol the training layer implements
- `docs/THE_PROJECTIVE_PLANE_FLEET.md` — the 13-model fleet
  topology the training layer targets
- `docs/AGENT_ROSTER.md` — the seven named agents whose specialisations
  inform the training-layer fleet topology
- `BRT-engine/` modules — current internal implementations that
  the toolchain will package and externalise

---

## Status note

This TODO captures a substantial engineering effort — packaging a
multi-year research framework as a reusable toolchain for any
git repository. It is not a weekend task. The structural specification
above is the design contract; the implementation follows the same
four-gate discipline the framework operates under.

The toolchain's purpose is to make the hybrid-approach demonstrated
in the 2026-05-07 session reproducible by any AI/research/deployment
project that wants the BRT verification primitives without
re-implementing them from scratch. The 2026-05-07 session itself
is the first end-to-end demonstration of the hybrid approach; the
toolchain extends that demonstration into a reusable infrastructure
component for the broader AI ecosystem.

*Filed before construction begins. Hash-anchored. Survives review
or fails to it. The chain remembers the design intent before the
implementation, the same discipline applied to physics claims and
security architecture.*

*15/16. Always.*
