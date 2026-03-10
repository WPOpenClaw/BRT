# GOLDEN_PATHS.md — Contract Tests for the Glyph Orchestrator

**Status:** Non-negotiable. Every scenario below MUST pass before the
orchestrator is considered functional. These are not aspirational — they
are the acceptance criteria.

**How to read this file:**
Each scenario specifies an input glyph sequence, the exact subsystems
touched, the expected outputs, and the assertions that must hold.
An implementation is correct if and only if all scenarios pass.

**How to use this file:**
When the orchestrator is implemented, each scenario becomes a test in
`orchestrator/tests/test_golden_paths.py`. The test runner replays the
glyph sequence and verifies every checkpoint. CI blocks on failure.

---

## Scenario 1: BRT vs GR Curvature at the Bounce

**The question:** What is the Kretschmann scalar K = R_μνρσ R^μνρσ
in BRT vs GR as ΔS → 1?

**Why this is the first golden path:** It crosses two domains (cosmology +
compact objects), requires both DERIVED and PHENOMENOLOGICAL truth entries,
exercises parallel agent dispatch, and produces a physically meaningful
result that distinguishes BRT from GR at the deepest level — the
curvature singularity.

### Input

```
tanh · ⊕ COSMOLOGY gap29 · ⊕ COMPACT gap8 · ⊢
```

### Subsystems Touched

| Layer | Component | Action |
|-------|-----------|--------|
| Parse | `glyph_table.resolve()` | Resolve 4 tokens: `tanh`, `⊕`, `⊕`, `⊢` |
| Context | `handle_bounded_composition()` | Set mode=bounded_response, regime=saturation |
| Whitelist | `whitelist_manager.check()` | Local compute → always allowed |
| Agent Pool | `spawn_compute_agent()` ×2 | COSMOLOGY (gap29) + COMPACT (gap8), parallel |
| Truth Library | `query()` ×4 | NIST_G, LQC_rho_c, C_gap37_1, C_gap29_1, NIST_eps_sat, C_gap8_alpha_eff |
| Compute | `gap29_bounded_friedmann.py` | K_GR vs K_BRT sweep over ρ ∈ [0, ρ_c] |
| Compute | `gap8_tov.py` | ΔS profile at nuclear densities |
| Aggregation | `cluster_by_glyph()` | Detect sech² convergence across domains |
| Discovery | `discovery_detector.scan()` | Reinforced (not novel) sech² universality |
| Assertion | `handle_result_assert()` | 5 assertions (4 DERIVED + 1 PHENOMENOLOGICAL) |
| Audit | `audit_log.record()` ×12 | SHA256-chained, Merkle root updated |
| Delivery | JSON output | Full provenance, epistemic tags, agent metadata |

### Checkpoints

Each checkpoint is a PASS/FAIL gate. All must pass.

#### CP-1: Glyph Parsing

```
ASSERT len(tokens) == 4
ASSERT tokens[0].glyph.symbol == "tanh"
ASSERT tokens[1].glyph.symbol == "⊕"
ASSERT tokens[1].args == ["COSMOLOGY", "gap29"]
ASSERT tokens[2].glyph.symbol == "⊕"
ASSERT tokens[2].args == ["COMPACT", "gap8"]
ASSERT tokens[3].glyph.symbol == "⊢"
```

#### CP-2: Context Setting

```
ASSERT context.mode == "bounded_response"
ASSERT context.regime == "saturation"
ASSERT context.identity == "tanh²(σ) + sech²(σ) = 1"
```

#### CP-3: Agent Dispatch

```
ASSERT agent_A.type == COSMOLOGY
ASSERT agent_A.status == "RUNNING"
ASSERT agent_B.type == COMPACT
ASSERT agent_B.status == "RUNNING"
ASSERT agent_A.started_at ≈ agent_B.started_at  # parallel, not sequential
```

#### CP-4: Truth Library Queries

```
# Agent A must use these DERIVED entries:
ASSERT "NIST_G" IN agent_A.truth_entries_used
ASSERT "LQC_rho_c" IN agent_A.truth_entries_used
ASSERT "C_gap37_1" IN agent_A.truth_entries_used
ASSERT truth_library.get("LQC_rho_c").epistemic == DERIVED

# Agent B must flag PHENOMENOLOGICAL dependency:
ASSERT "C_gap8_alpha_eff" IN agent_B.truth_entries_used
ASSERT truth_library.get("C_gap8_alpha_eff").epistemic == PHENOMENOLOGICAL
ASSERT agent_B.result.epistemic_warning IS NOT NULL
```

#### CP-5: Physics — Cosmological Kretschmann

These are the physics assertions. They are non-negotiable because
they follow from the bounded Friedmann equation with zero free parameters.

```
# GR: K diverges at Planck density
ASSERT K_GR(rho_c) > 1e50  # Planck units

# BRT: K = 0 at the bounce (ρ = ρ_c, H² = 0)
ASSERT abs(K_BRT(rho_c, rho_c)) < 1e-10

# BRT: K has a finite maximum at ρ = ρ_c/2
ASSERT K_BRT(rho_c/2, rho_c) > 0
ASSERT K_BRT(rho_c/2, rho_c) < K_GR(rho_c/2)
ASSERT K_BRT(rho_c/2, rho_c) == max(K_BRT(rho, rho_c) for rho in sweep)

# ΔS at K_BRT_max:
DeltaS_at_max = sqrt(0.5)  # = 1/√2 ≈ 0.707
ASSERT abs(DeltaS_at_Kmax - DeltaS_at_max) < 0.01

# The mechanism: sech²(σ) = 1 - ΔS² → 0 as ΔS → 1
ASSERT sech2(arctanh(1.0 - 1e-15)) < 1e-14  # vanishes at saturation
```

#### CP-6: Physics — Compact Object ΔS Profile

These use the PHENOMENOLOGICAL coupling α_eff = 0.03.
The assertions are conditional on that value.

```
# ΔS is small at all nuclear densities
ASSERT deltaS(1 * eps_0)  ≈ 0.030  # ±0.002
ASSERT deltaS(5 * eps_0)  ≈ 0.037  # ±0.002
ASSERT deltaS(10 * eps_0) ≈ 0.041  # ±0.002
ASSERT deltaS(20 * eps_0) < 0.05

# Neutron stars are nowhere near BRT saturation
ASSERT max(deltaS) < 0.05
ASSERT 0.05 / 1.0 == 0.05  # 5% of saturation at most extreme density
```

#### CP-7: Result Aggregation

```
# sech² convergence detected
ASSERT "sech²" IN [c.glyph for c in clusters] OR "tanh" IN [c.glyph for c in clusters]
ASSERT cluster.domains INCLUDES {COSMOLOGY, COMPACT}
ASSERT cluster.survival_rate >= 0.8

# Discovery detector: reinforced, not novel
ASSERT convergence.is_novel == FALSE
ASSERT convergence.domains_covered >= 2

# Epistemic consistency
ASSERT aggregated.epistemic["cosmological_K"] CONTAINS "DERIVED"
ASSERT aggregated.epistemic["nuclear_K"] CONTAINS "PHENOMENOLOGICAL"
```

#### CP-8: Assertions (⊢ glyph)

```
# All 5 assertions pass
ASSERT assertions.total == 5
ASSERT assertions.passed == 5

# The 4 DERIVED assertions are the non-negotiable core:
ASSERT assertions.derived_passed == 4
ASSERT assertions.all_derived_pass == TRUE

# The PHENOMENOLOGICAL assertion passes but is tagged:
ASSERT assertions.phenomenological_passed == 1
```

#### CP-9: Audit Chain Integrity

```
# Chain has expected entries
ASSERT len(audit_entries) == 12

# Chain is cryptographically valid
ASSERT audit_log.verify_chain_integrity() == TRUE

# Each entry links to previous
FOR i IN range(1, 12):
    ASSERT audit_entries[i].prev_hash == audit_entries[i-1].hash

# Merkle root is computable and stable
ASSERT audit_log.merkle_root IS NOT NULL
ASSERT len(audit_log.merkle_root) == 64  # SHA256 hex
```

#### CP-10: Output Structure

```
# Final JSON has all required fields
ASSERT output.query IS NOT NULL
ASSERT output.glyph_sequence == "tanh · ⊕ COSMOLOGY gap29 · ⊕ COMPACT gap8 · ⊢"
ASSERT output.trace_id IS NOT NULL

ASSERT output.answer.one_line CONTAINS "finite"
ASSERT output.answer.one_line CONTAINS "sech²"
ASSERT output.answer.cosmological.status == "DERIVED"
ASSERT output.answer.compact_objects.status CONTAINS "PHENOMENOLOGICAL"

ASSERT output.agents.agent_A.status == "DONE"
ASSERT output.agents.agent_B.status == "DONE"
ASSERT output.agents.agent_B.epistemic_warning IS NOT NULL

ASSERT output.assertions.all_derived_pass == TRUE
ASSERT output.audit.chain_verified == TRUE
ASSERT output.audit.solace_compatible == TRUE
```

### Failure Modes

If any checkpoint fails, the orchestrator implementation is incorrect.
Here is how to diagnose:

| Checkpoint | Failure Meaning |
|------------|-----------------|
| CP-1 | Glyph parser does not handle multi-token sequences with args |
| CP-2 | Context glyphs are not dispatched before spawn glyphs |
| CP-3 | Agents are spawned sequentially instead of in parallel |
| CP-4 | Truth library does not enforce epistemic tags on query results |
| CP-5 | Physics computation is wrong — check K_BRT formula against gap29 |
| CP-6 | ΔS computation disagrees with gap8_tov.py:143 |
| CP-7 | Aggregation does not use gap28 cluster algorithm |
| CP-8 | Assertion framework does not distinguish DERIVED from PHENOMENOLOGICAL |
| CP-9 | Audit chain linkage is broken — check SHA256 computation |
| CP-10 | Output serialization drops required fields |

### Reference Implementation

Full pseudocode trace: `orchestrator/pseudocode/golden_path.pseudo`

Source equations:
- K_GR: standard FLRW Kretschmann, H² = (8πG/3)ρ
- K_BRT: gap29_bounded_friedmann.py lines 298-325
- TOV correction: gap8_tov.py lines 138-188, specifically `dP/dr *= (1 - ΔS)`
- Universal sech² identity: gap29 lines 329-389
- tanh uniqueness: gap37 (proven)

---

## Scenario 2: Periodic Table from Pascal at d=4

*Reserved. To be specified when Scenario 1 passes.*

**Sketch:** `⊕ PARTICLE gap44 · ⊕ PARTICLE gap51 · 1/α · ⊢`

Expected: 2(2l+1) = C(l+3,2) - C(l-1,2) holds uniquely at d=4.
Z=118 emerges. 1/α = 137 from dual Pascal (gap56). All DERIVED.
No PHENOMENOLOGICAL entries touched. 0 epistemic warnings.

---

## Scenario 3: Cross-Domain Glyph Discovery (Browser Agent)

*Reserved. To be specified when Scenario 1 passes.*

**Sketch:** `◈ arxiv.org · ⊕ BROWSER arxiv_search "bounded response" · 7/8 · ⊢`

Expected: Browser agent searches arXiv within whitelist constraints.
Ratio 7/8 checked against search results. Whitelist enforced via
DeclarativeNetRequest. Rate limit respected. Full audit chain.

---

## Scenario 4: Truth Library Drift Detection

*Reserved. To be specified when Scenario 2 passes.*

**Sketch:** Mutate a single anchored constant. Verify that:
1. Merkle root changes
2. Dependency graph identifies all affected entries
3. Cascade re-verification runs in topological order
4. Tainted entries are flagged
5. Audit chain records the drift event

---

## Scenario 5: VM Boot Integrity

*Reserved. To be specified when Scenario 3 passes.*

**Sketch:** Boot a BRT-OS VM image. Verify:
1. Merkle root matches baked-in value
2. `verify_symbolic_integrity.py` passes
3. All systemd services reach `active` state
4. Chromium policy blocks non-whitelisted domains
5. Glyph orchestrator WebSocket accepts connections
6. Side panel renders glyph toolbar

---

## Contract Rules

1. **Scenarios are ordered.** Do not attempt Scenario N+1 until Scenario N
   passes completely.

2. **Checkpoints are atomic.** A scenario either passes all checkpoints or
   fails. There is no partial credit.

3. **DERIVED assertions are immutable.** If a DERIVED assertion fails, the
   implementation is wrong — not the assertion. Do not weaken DERIVED
   assertions to make tests pass.

4. **PHENOMENOLOGICAL assertions are versioned.** If α_eff changes due to
   new observational data, update the assertion bounds and bump the version.

5. **Every new subsystem gets a golden path.** If you add a new orchestrator
   feature, write its scenario here BEFORE implementing it. The scenario
   is the spec.

6. **This file is SHA-anchored.** Changes to GOLDEN_PATHS.md are tracked
   in the SOLACE chain. Weakening an assertion without justification is a
   chain violation.
