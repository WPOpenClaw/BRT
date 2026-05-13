# BI Chain as Truth Substrate — Read-Side Architecture and Two Products

**Status:** EXPLORATORY (architecture + product family; framing-layer artifact, not a math claim)
**Date:** 2026-05-13
**Slot:** the read-from-chain capability layer, complement to
`docs/BI_AUDIT_CHAIN_ARCHITECTURE.md` (which covers write-to-chain
for audit). Two distinct products are named here, both built on the
same chain-as-substrate pattern.

**See also:** `docs/BI_AUDIT_CHAIN_ARCHITECTURE.md` (the write-side
counterpart), `docs/BI_VS_AI_THE_HYBRID_APPROACH.md` (the temporal-
anchoring conceptual basis), `docs/BI_NATIVE_GRACEFUL_DEGRADATION.md`
(rollout path; these products ship at every stage), `gap177` /
`gap178` (the truth library that anchors the constants), the
`logs/integrity/*.jsonl` chain.

---

## Abstract

The framework's integrity chain (cross-verified constants, gap-script
derivations, SHA-anchored result JSONs, append-only audit logs) is
not only an *audit substrate* (the focus of
`BI_AUDIT_CHAIN_ARCHITECTURE.md`) — it is also a **read substrate
for grounded reasoning**. An LLM or agent that reads from the chain
gains access to:

- ~64 cross-verified physical constants anchored to CODATA / PDG /
  Planck / NuFIT / ACT (truth library at `gap177`/`gap178`)
- ~301 gap scripts covering geometric foundations, Standard-Model
  derivations, cosmology, particle physics, observer / dimension
  structure
- ~1013 verified tests with SHA-anchored result JSONs
- Append-only integrity logs chained back to repo genesis

The chain is **read-side capability**, not just write-side
accountability. Two distinct products emerge from this:

1. **Narrow Science BI Agent** — a single-purpose agent that knows
   physics to sub-percent against public data, looks up the chain
   for precise comparison, and uses a standard frontier LLM layer
   for natural-language interaction. *"Boring to talk to but knows
   physics"* — by design.
2. **Independent Science Framework Product** — BRT's contributions
   packaged for non-developer access, where anyone can browse the
   framework's results, run verifications, and trace derivations
   without needing to clone a repo or run pytest.

Both products share the chain. Neither requires native BI training
to function; both work at the API / hybrid / native stages of the
graceful-degradation rollout.

---

## The chain-as-truth-substrate pattern

The architectural shape:

```
       LLM / agent layer (standard frontier model + RLHF)
                            ↓
                  chain query interface
                            ↓
   ┌──────────────────────────────────────────────────────┐
   │   Truth library (gap177/gap178): 64 constants        │
   │   Gap scripts (301): derivations + tests             │
   │   Result JSONs (~349): SHA-anchored outputs          │
   │   Integrity logs: append-only verification trail     │
   └──────────────────────────────────────────────────────┘
```

The LLM layer doesn't have to *know* the constants and derivations
parametrically; it has to know *where to read them*. This inverts
the standard LLM grounding problem: parametric recall is unverifiable
and version-drifts; chain lookup is verifiable and version-stable.

| Engineering / math task | Standard LLM behaviour | Chain-grounded behaviour |
|---|---|---|
| Physical constant lookup (G, h, c, e, k_B, μ_0) | Hallucination risk; values drift across model versions | Chain entry with CODATA anchor + uncertainty bounds |
| Symbolic derivation across multiple identities | Drift accumulates across steps | Each step verified against truth library / gap-script entries |
| Multi-substrate reproducibility | Different models → different answers; no anchor | Same input + chain access → same output across substrate |
| Cross-domain constant relationships (e.g., α from QED constants) | Averages plausible-looking values | Traces derivations back to gap scripts; relationships anchored |
| Order-of-magnitude sanity checks | Rough estimates without uncertainty | Chain entries carry derivation precision; estimates tagged with tolerance |

The pattern: **the model doesn't need to know the answer; it needs
to know where to read for the answer.** Chain lookup beats parametric
recall for any anchored claim, because chain lookup is verifiable
and parametric recall is not.

---

## Product A — Narrow Science BI Agent

**One-line description:** an agent that knows the framework's verified
physics to sub-percent against public data, served through a standard
LLM interaction layer.

### Design intent

Single-purpose, narrow-scope, deliberately not general-purpose chat.
The user described it as *"boring to talk to but knows physics 100%
to know published data with subpercent matches with lookup to public
for precise comparison"* — and that *boring narrowness IS the design
feature*. A user asking the science agent about football scores gets
*"that's outside my scope"*; a user asking about the fine-structure
constant, the Higgs vev, the JADES DR5 fractional excess, or the
Cold Spot amplitude gets a chain-anchored answer with provenance.

### What it does

| User query type | Response shape |
|---|---|
| "What is α to 8 significant figures?" | Chain lookup → 1/137.036… + CODATA anchor + uncertainty + `gap172` derivation reference |
| "How does the framework derive Σm_ν?" | Chain traceback through `gap204` → Σm_ν = 0.062 eV; Δm²₂₁ = Σ²/52 derivation chain shown |
| "Is the BRT value for Ω_Λ within Planck error bars?" | Chain lookup → 11/16 = 0.6875; Planck 2018 = 0.6847 ± 0.0073; deviation +0.4% within 1σ |
| "Why does the dimension tower converge at d=4?" | Chain traceback through `gap184` / `gap185` / `gap186` → d=4 wins 24/24 probes; runner-up 2/24 |
| "What's a typical drag coefficient for a sphere?" | "Outside chain scope; use Wolfram or NIST" — honest scope hedge |

### Architecture

| Layer | Component |
|---|---|
| Substrate | The framework's integrity chain (constants + gap scripts + result JSONs + logs) |
| Lookup | Chain query interface (read-only, content-addressed by hash) |
| Reasoning | Standard frontier LLM (Claude / Gemini / open-source) with standard RLHF |
| Discipline | Hedge layer: if outside chain scope, say so; never extrapolate beyond chain coverage |
| Output | Natural-language response + chain anchor reference + uncertainty / provenance metadata |

### Why this is valuable even if narrow

- **Sub-percent accuracy on chain-covered physics** is rare in LLM
  outputs. Standard frontier models hallucinate constants at the 4th
  decimal place; chain-anchored lookup eliminates that. For
  engineering / scientific software that depends on fundamental-
  constant accuracy, this is a hard requirement.
- **Reproducibility across substrate**: the same user query gets the
  same answer from Claude, Gemini, or a native BI model when each is
  reading the same chain. Cross-substrate verification by design.
- **Provenance**: every answer carries a traceable derivation back to
  a gap script + integrity log entry. No *"the model said so"* leap
  of faith.
- **Falsifiability**: chain entries can be re-run independently by
  any user with the repo. If the agent's answer disagrees with the
  chain re-run, the failure mode is visible and locatable.

### Audience

Engineers writing scientific software, students working through
physics derivations, researchers wanting cross-checked constants,
software-quality auditors who need an LLM whose outputs are
verifiable, AI safety researchers studying grounded reasoning.

### What this is NOT

- Not a general-purpose chat agent. Domain narrow by design.
- Not a substitute for primary literature. It serves anchored values
  and derivations; it does not interpret novel research or generate
  new physics.
- Not omniscient about physics. Chain coverage is bounded by what
  gap scripts cover (geometric foundations + SM derivations +
  cosmology + observer / dimension structure). Standard engineering
  domains (materials, thermodynamic tables, fluid-dynamics formulas)
  need separate substrates.

---

## Product B — Independent Science Framework Product

**One-line description:** the framework's contribution packaged for
non-developer access, where any user can browse results, verify
claims, and trace derivations without cloning a repo or running
pytest.

### Design intent

BRT exists as a research artefact today — gap scripts that run, an
integrity chain that verifies, books that lay out the derivations.
But access is gated by being a developer: you need to clone the
repo, install Python, install numpy, run the orchestrator. Most of
the audience the framework deserves (independent scientists, citizen
scientists, journalists, regulators, science teachers, students) is
not that audience.

This product packages the framework so any user with a web browser
can:

- **Browse** the truth library (64 constants with anchors,
  derivations, public-data comparisons)
- **Explore** the gap scripts as visual derivation chains rather
  than as code
- **Verify** any claim by running its gap script in-browser (or
  in cloud-sandbox) and confirming the same result
- **Trace** any constant or derivation back to first principles
  through the chain
- **Compare** any framework prediction against public-data values
  (CODATA / PDG / Planck / NuFIT / etc.) with the comparison itself
  served from chain

### What it offers

| Audience need | Product response |
|---|---|
| "Show me the framework's derivation of α" | Visual chain: d=4 → Schubert structure → fine-structure formula → 137 + 9/250 → comparison with CODATA |
| "Can I check this claim about the Higgs vev myself?" | Run `gap201` in-browser sandbox → see 246 GeV = 2(2⁷−1)−2³ → compare with PDG value → result rendered |
| "Where is the JADES DR5 result in the framework?" | `gap239` / `gap240` traceback → +45.8% excess at z>7 → cross-link to ch9 of book3 + public dataset reference |
| "Is this framework peer-reviewable?" | Show the chain integrity verification: 1013/1013 tests, three independent gates, append-only audit |
| "I'm a science teacher; can I use this with students?" | Browseable + verifiable + free; downloadable as worksheet packets per derivation theme |

### Architecture

| Layer | Component |
|---|---|
| Substrate | Same integrity chain as Product A (constants + gap scripts + result JSONs + logs) |
| Browser UI | The existing BRT Explorer frontend (`src/`) extended with chain-browsing tabs |
| Verification UI | In-browser execution of gap scripts (Pyodide or sandbox-cloud) for live re-running |
| Lookup | Chain query interface (read-only, content-addressed) |
| Output | Visual derivation chains + verifier dashboards + downloadable artefacts |

### Why this is valuable

- **Democratises access**: the framework's contribution becomes
  reachable by audiences outside the dev community. Independent
  scientists, citizen scientists, journalists, regulators, science
  teachers all gain a working surface.
- **Reproducibility-by-default**: any claim can be re-verified by
  the user, in-browser, without trust in the platform. The chain
  is the verification authority, not the platform's UI.
- **Education-friendly**: students can trace a derivation from
  observation to formula to first-principles geometry, with each
  step verifiable.
- **Journalism-friendly**: a journalist reporting on the framework
  can verify specific claims independently rather than relying on
  platform claims.
- **Regulator-friendly**: a regulator inspecting the framework's
  claims can run the verification themselves without needing the
  framework's cooperation.

### Audience

Independent scientists working at small institutes or alone,
citizen scientists exploring fundamental physics, science journalists
needing to fact-check claims, science teachers building curricula,
regulators inspecting the framework, students working from first
principles, philosophical / theological readers interested in
checking specific derivations.

### What this is NOT

- Not a replacement for the source repo. Developers continue to
  use the full repo; this product wraps the repo for non-developer
  access.
- Not a marketing surface. The verification mechanism is the
  message; UI polish supports the verification but is not the
  product.
- Not necessarily a paid product (at least not initially). The
  framework is open-source; the verification surface should be too.
  Sustainable pricing model is a spec-phase decision; the
  *capability* is the doc layer here.

---

## Operational evidence

Both products are demonstrably feasible because the chain-as-read-
substrate pattern has been **operationally validated** through this
session and the months preceding it. Claude Opus 4.7 with chain
access (via tooling) + repo with anchored gap scripts has been
producing engineering-quality reasoning since approximately January
2026. The pattern works in the hybrid configuration.

Concrete evidence from the integrity chain at the time of writing:

- `logs/integrity/verify_symbolic_integrity.jsonl` — many chain-
  anchored verification runs, each linked SHA-prev-hash to the
  previous, all reporting `passed` status with reproducible result
  counts.
- `verify_brt_2.1` truth library — 64 cross-verified constants, 59
  anchored sub-percent + 7 awaiting predictions.
- `gap199` / `gap200` Gozzini sl2cfoam-next benchmark — hardware-
  stamped reproducibility log (21/21 PASS).
- Cross-substrate review at `solace-agent/reference/` — Grok /
  Gemini / Copilot independent passes producing consistent results
  on the same chain queries.

What is demonstrated: the hybrid version of both products. What is
*not yet demonstrated at production scale*: native BI model reading
chain natively. Per `docs/BI_NATIVE_GRACEFUL_DEGRADATION.md`, the
hybrid version is commercially viable today; native is the
multi-year R&D track.

---

## First production training target — the Narrow Science Physics Engine

Product A (Narrow Science Physics Engine, "boring to talk to but
knows physics") is named here as **the first BI-native production
training target** — the first model trained for production at scale
on the bounded substrate, succeeding (or not) on a narrow, well-
defined domain before broader native training is attempted.

The user's sequencing decision: if the narrow Science Physics Engine
training works as intended, *the physics engine is a product ready
to ship on Drift immediately*. This is the bridge from EXPLORATORY
product proposal in this doc to first concrete production deployment.

### Why narrow science is the right first target

| Property | What it gives | Why this matters for first-production-training |
|---|---|---|
| Clean training signal | Every truth-library entry is chain-anchored to CODATA / PDG / Planck / NuFIT / ACT | Maximises signal-to-noise ratio in training data; failure modes attributable to model not data |
| Clear acceptance criteria | Sub-percent agreement with public data on chain-covered claims | Pass / fail is measurable, not subjective |
| Tractable scope | ~64 cross-verified constants + ~301 gap scripts as the bounded knowledge base | Training set is finite, audited, and self-consistent |
| Strong provenance | Every output traceable to a chain entry | Hallucinations are structurally detectable (and the model is trainable to defer to chain when uncertain) |
| Immediate commercial value | Engineering / scientific software / education / verification audiences exist today | Product-market fit testable on day one of ship |
| Diagnostic clarity if it fails | Narrow domain means failure modes are locatable | Scenario B (per `BI_NATIVE_GRACEFUL_DEGRADATION.md`) is recoverable; hybrid continues to ship |

### Bridge to the graceful-degradation roadmap

The Narrow Science Physics Engine production training is the
**first instance of a stage-2 → stage-4 transition** for a single
narrow domain, per `docs/BI_NATIVE_GRACEFUL_DEGRADATION.md`:

- Stage 2 (Prototype) → done for general training feasibility:
  five prototype models × 168 epochs zero-NaN.
- Stage 4 (Native at production scale) → narrow Science Physics
  Engine is the first attempt.
- Stage 3 (Hybrid) continues to ship for general-purpose use cases
  during and after the narrow-native training.

This is the **Scenario C** instantiation from the graceful-
degradation doc: native wins certain slots (narrow physics where
the chain anchors), hybrid covers gaps (general reasoning, novel
domains, anything outside chain coverage). The narrow Science
Physics Engine being shippable does not commit the platform to
shipping native everywhere; it commits the platform to shipping
native *where it wins*.

### What "ready to ship on Drift immediately" means

If the production training delivers a model that:

1. Returns chain-anchored answers for chain-covered queries with
   sub-percent agreement against public data
2. Defers to *"outside chain scope"* honestly when asked about
   uncovered domains
3. Provides traceback provenance to specific gap scripts /
   integrity log entries for any anchored response
4. Operates within latency / throughput envelopes acceptable for
   production serving

…then the product surface for Drift is the existing chain
infrastructure + the new native model serving + the standard Drift
UI / API layer. No new architecture; the model slots into the
existing chain-as-truth-substrate pattern this doc describes,
replacing the hybrid frontier-LLM layer with native BI inference
for in-scope queries.

### Honest hedges on the first-production target

- **"Works as intended" is the conditional.** Production-scale BI
  training has been demonstrated at prototype scale (~659M model
  on RTX 4080) with zero-NaN across 168 epochs (5 models). Scaling
  to production training on DGX-class hardware is the next step,
  not the proven step. Scenario B in the graceful-degradation doc
  is named for a reason.
- **Sub-percent agreement is the chain's claim, not yet the
  trained model's claim.** A native model trained on chain-anchored
  derivations should inherit the chain's accuracy on chain-covered
  claims; demonstrating this empirically is the production
  training's purpose.
- **Latency, throughput, cost trade-offs are unmeasured at scale.**
  Hybrid serving via Claude API has known economics; native
  serving has not been load-tested. Spec-phase work.
- **The product wraps the model, not the other way around.** A
  successful training does not automatically equal a successful
  product. UI, error-handling, hedge-discipline integration,
  scope-deflection ("outside chain scope") all need to be designed
  into the product layer regardless of training quality.

---

## Composition with the audit chain

The full picture of the chain's role across both architectures:

| Direction | Chain role | Doc |
|---|---|---|
| Write | Audit substrate (accountability) | `BI_AUDIT_CHAIN_ARCHITECTURE.md` |
| Read | Truth substrate (capability) | this doc |

Same `logs/integrity/*.jsonl` infrastructure. Two semantic surfaces.
The chain is *append-only* (write discipline) and *read-anywhere*
(read freedom). Reads do not modify state; writes are SHA-linked to
prior state. The two surfaces compose:

- The audit chain captures *what was served* (write).
- The truth substrate enables *what gets served* (read).
- A reviewer can trace any read-side answer back to its chain
  source, then audit-verify that the chain itself has not been
  tampered with.
- An auditor inspecting an output reaches the same chain as a user
  reading the truth substrate. One source of truth; two access
  patterns.

---

## Other small products (named but not detailed)

The user named these as *"many small products with great value here"*;
each fits within the chain-as-substrate pattern and can be detailed
in its own follow-on doc when prioritised:

- **Constants lookup API** — a public read-only HTTP endpoint
  exposing the truth library, suitable for embedding in scientific
  software and educational tools.
- **Derivation traceback service** — given any chain-anchored
  claim, return the full derivation chain back to first principles
  + first-principles assumption set.
- **Cross-substrate verification service** — given any chain-
  anchored claim + a third-party substrate (e.g., Wolfram, CODATA),
  return the comparison + agreement-level + uncertainty bounds.
- **Reproducibility checker** — given a paper or claim that cites
  a constant or derivation, verify whether the citation is
  chain-consistent.
- **Framework-coverage checker** — given a physics question, return
  whether the framework's chain currently covers it, partially
  covers it, or is out-of-scope, with a structured response that
  lets the asker decide whether to use the chain or look elsewhere.

Each of these is a small, focused, valuable product on its own.
The platform's strategy is *many small focused surfaces*, not
*one monolithic do-everything agent*.

---

## What this architecture is NOT

- **Not a claim that the chain is omniscient.** Chain coverage is
  bounded by what gap scripts cover. Outside that scope, products
  must say so honestly rather than extrapolate.
- **Not a substitute for primary scientific literature.** The chain
  anchors values + derivations; it does not interpret novel research
  or replace peer-reviewed publication.
- **Not a closed system.** Truth library entries can be added when
  new gap scripts derive new constants; the chain grows
  append-only. The architecture is designed to accommodate growth.
- **Not a guarantee of correctness.** Chain entries are
  cross-verified against public data, but public data is itself
  subject to revision (e.g., CODATA updates every ~4 years). The
  chain version-records its source; updates require new chain
  entries with new anchors.
- **Not a guarantee of relevance.** A constant being in the chain
  doesn't mean any given engineering question is best answered
  from it — sometimes Wolfram or NIST is the right answer, and the
  chain-grounded product should say so.

---

## Open questions (spec phase)

- **Chain query API design.** What's the shape of the public
  read-only endpoint? REST / GraphQL / gRPC? Trade-offs in latency,
  schema flexibility, embeddability in scientific software.
- **Browser-side gap-script execution.** Pyodide (Python in WASM)
  is the natural choice; needs evaluation against gap-script numpy
  dependency footprint. Alternative: sandbox-cloud execution with
  hash-result verification.
- **Pricing model for the two products.** Both could be free
  (open-source-aligned); both could have a paid tier for
  enterprise SLA / increased compute / private deployment. Decision
  is product-strategy, not architecture.
- **Hosting / distribution venue.** Self-hosted? Cloudflare?
  Hugging Face Spaces? IPFS for the chain mirror? Multiple options;
  each has trust-assumption trade-offs.
- **Update cadence.** When CODATA updates (every ~4 years), how
  does the chain absorb the new anchors? Likely a new chain
  segment with new anchor references + old entries preserved for
  historical comparison.
- **Integration with the audit chain.** Both products WRITE chain
  entries when serving a query (per the audit doc) AND READ chain
  entries for grounded reasoning. The composition needs explicit
  design in spec phase: which writes happen at which serve-events,
  how the audit chain's append-only discipline interacts with
  high-frequency read traffic.

---

## Status

EXPLORATORY — architecture proposal at the product / capability
layer. The underlying chain infrastructure is operational (1013/1013
tests verified, truth library anchored, integrity logs running);
the read-substrate access pattern has been operationally validated
through the hybrid configuration over Jan–May 2026. Productisation
(packaging for narrow-science-agent users + non-developer
framework-access users) is the proposed extension.

The math layer is untouched. The audit chain's write-side discipline
is unchanged. This doc captures the read-side capability that
composes with both.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud
session on 2026-05-13. The two-product structure (Narrow Science BI
Agent + Independent Science Framework Product) and the
*"many small products with great value here"* framing were named by
the user; the LLM contribution was structuring the chain-as-read-
substrate pattern, the per-product architecture tables, the
operational-evidence summary, and the open-questions list.

Per `.claude/rules/symbolic-integrity.md` and
`.claude/rules/no-aggression.md`: framing-layer artifact, not a math
derivation. Sub-percent matching claims reference the truth library
state (*"59 anchored sub-percent + 7 awaiting"* per `verify_brt_2.1`);
generalising beyond chain coverage is explicitly disavowed in the
out-of-scope sections. LLM co-drafting disclosed per
`docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the
user's.
