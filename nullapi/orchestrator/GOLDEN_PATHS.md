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

**The question:** Does the periodic table's structure (block capacities,
Z=118 terminus, 1/α=137) emerge from Pascal's triangle at spacetime
dimension d=4, and is d=4 the unique dimension where this works?

**Why this is the second golden path:** Unlike Scenario 1 (which mixes
DERIVED and PHENOMENOLOGICAL), this scenario is **purely algebraic**.
Zero free parameters. Zero fitted constants. Every assertion is a
mathematical identity or an exhaustive-scan uniqueness proof. If any
checkpoint fails, the implementation has a bug — not an approximation.

This is also the first scenario that exercises **three parallel agents**
and the **dependency graph** (gap51 depends on gap37's uniqueness proof;
gap56 depends on gap51's d=4 result).

### Input

```
⊕ PARTICLE gap51 · ⊕ PARTICLE gap56 · ⊕ ALGEBRAIC gap44 · 1/α · ⊢
```

### Subsystems Touched

| Layer | Component | Action |
|-------|-----------|--------|
| Parse | `glyph_table.resolve()` | Resolve 5 tokens: `⊕`, `⊕`, `⊕`, `1/α`, `⊢` |
| Context | `1/α` glyph | Set mode=fine_structure, target=137 |
| Agent Pool | `spawn_compute_agent()` ×3 | PARTICLE (gap51) + PARTICLE (gap56) + ALGEBRAIC (gap44), parallel |
| Truth Library | `query()` | C_gap37_1 (tanh unique), NIST IE data (118 elements), PDG α_inv |
| Compute | `gap51_z118_pascal_identity.py` | Pascal identity proof + d=4 uniqueness scan |
| Compute | `gap56_dual137_uniqueness.py` | Dual-route 137 algebraic uniqueness |
| Compute | `gap44_periodic_table_geometry.py` | Block capacity verification + glyph network |
| Aggregation | `cluster_by_glyph()` | Detect Pascal/simplex convergence |
| Discovery | `discovery_detector.scan()` | Truth loop closure (22 links) |
| Assertion | `handle_result_assert()` | 8 assertions, ALL DERIVED |
| Audit | `audit_log.record()` ×14 | SHA256-chained, Merkle root updated |

### Checkpoints

#### CP-1: Glyph Parsing

```
ASSERT len(tokens) == 5
ASSERT tokens[0].glyph.symbol == "⊕"
ASSERT tokens[0].args == ["PARTICLE", "gap51"]
ASSERT tokens[1].glyph.symbol == "⊕"
ASSERT tokens[1].args == ["PARTICLE", "gap56"]
ASSERT tokens[2].glyph.symbol == "⊕"
ASSERT tokens[2].args == ["ALGEBRAIC", "gap44"]
ASSERT tokens[3].glyph.symbol == "1/α"
ASSERT tokens[4].glyph.symbol == "⊢"
```

#### CP-2: Dependency Resolution

```
# gap51 depends on gap37 (tanh uniqueness → d=4 uniqueness)
ASSERT truth_library.graph.dependencies("gap51") INCLUDES "C_gap37_1"

# gap56 depends on gap51 (d=4 uniqueness → dual-137 proof)
ASSERT truth_library.graph.dependencies("gap56") INCLUDES "C_gap51_d4_unique"

# gap44 is independent (can run in parallel with gap51)
ASSERT truth_library.graph.dependencies("gap44") EXCLUDES "C_gap51_*"
```

#### CP-3: Agent Dispatch (3 parallel agents)

```
ASSERT agent_A.type == PARTICLE   # gap51
ASSERT agent_B.type == PARTICLE   # gap56
ASSERT agent_C.type == ALGEBRAIC  # gap44
ASSERT all_started_concurrently(agent_A, agent_B, agent_C)

# No epistemic warnings — all scripts are algebraic
ASSERT agent_A.result.epistemic_warning IS NULL
ASSERT agent_B.result.epistemic_warning IS NULL
ASSERT agent_C.result.epistemic_warning IS NULL
```

#### CP-4: Pascal Identity (algebraic, exact)

The core identity that generates block capacities.

```
# 2(2l+1) = C(l+3,2) - C(l-1,2) for ALL l >= 0
FOR l IN [0, 1, 2, 3, 4, 5, 10, 20, 100]:
    lhs = 2 * (2*l + 1)
    rhs = comb(l+3, 2) - comb(max(l-1, 0), 2)
    ASSERT lhs == rhs  # EXACT integer equality, no tolerance

# Block capacities match observed periodic table
ASSERT pascal_block(0) == 2    # s-block
ASSERT pascal_block(1) == 6    # p-block
ASSERT pascal_block(2) == 10   # d-block
ASSERT pascal_block(3) == 14   # f-block

# Window width = 4 = spacetime dimension
FOR l IN [0, 1, 2, 3]:
    ASSERT (l+3) - (l-1) == 4
```

#### CP-5: Z=118 Terminus (exact)

The periodic table ends at Z=118 by period structure.

```
# Period structure
periods = [
    [0],          # 1: s -> 2
    [0,1],        # 2: s,p -> 8
    [0,1],        # 3: s,p -> 8
    [0,2,1],      # 4: s,d,p -> 18
    [0,2,1],      # 5: s,d,p -> 18
    [0,3,2,1],    # 6: s,f,d,p -> 32
    [0,3,2,1],    # 7: s,f,d,p -> 32
]

# Cumulative Z at each noble gas
ASSERT cumulative(1) == 2     # He
ASSERT cumulative(2) == 10    # Ne
ASSERT cumulative(3) == 18    # Ar
ASSERT cumulative(4) == 36    # Kr
ASSERT cumulative(5) == 54    # Xe
ASSERT cumulative(6) == 86    # Rn
ASSERT cumulative(7) == 118   # Og -- EXACT

# No period 8: Pascal correction grows quadratically
# Correction ratio at l=4: C(3,2)/C(7,2) = 3/21 = 14.3%
# vs l=3: C(2,2)/C(6,2) = 1/15 = 6.7%
ASSERT correction_ratio(4) > correction_ratio(3)
ASSERT correction_ratio(4) > 0.10  # >10% = instability
```

#### CP-6: d=4 Uniqueness (exhaustive scan)

d=4 is the ONLY dimension satisfying both truth-loop conditions.

```
# Condition 1: j0 = (d-1)/2 is half-odd-integer
# Condition 2: C(d,2) matches a block capacity 2(2l+1) for some l >= 0

FUNCTION closes_truth_loop(d):
    j0 = (d - 1) / 2
    j0_half_odd = (j0 * 2) % 2 == 1
    cd2 = comb(d, 2)
    block_caps = {2*(2*l+1) for l in range(10)}
    matches_block = cd2 in block_caps
    RETURN j0_half_odd AND matches_block

# Exhaustive scan
ASSERT closes_truth_loop(4) == TRUE

FOR d IN [2, 3, 5, 6, 7, 8, 9, 10, 11]:
    ASSERT closes_truth_loop(d) == FALSE

# Why each dimension fails:
# d=2: j0=0.5 YES, C(2,2)=1 NO (not a block capacity)
# d=3: j0=1.0 NO  (integer, not half-odd)
# d=5: j0=2.0 NO  (integer)
# d=6: j0=2.5 YES, C(6,2)=15 NO (not a block capacity)
# d=7+: all fail one or both conditions
```

#### CP-7: Dual-137 Uniqueness (algebraic proof)

Two independent routes to 1/α = 137, meeting at a unique solution.

```
# Route A: C(17,2) + 1 = 136 + 1 = 137
ASSERT comb(17, 2) + 1 == 137

# Route B: Block(34) - 1 = 2(2*34+1) - 1 = 138 - 1 = 137
ASSERT 2*(2*34+1) - 1 == 137

# Uniqueness: C(n,2) + 1 = Block(2n) - 1 has exactly one
# non-trivial solution
#   n(n-1)/2 + 1 = 2(4n+1) - 1
#   n(n-1) = 16n
#   n - 1 = 16  ->  n = 17  (unique for n != 0)
ASSERT solve(lambda n: n*(n-1) - 16*n, range(1, 1000)) == [17]

# The dimensional connection: n - 1 = 16 = 2^d = 2^4
ASSERT 17 - 1 == 2**4

# Full chain: d=4 -> n = 2^d + 1 = 17 -> 1/alpha = C(17,2) + 1 = 137
ASSERT comb(2**4 + 1, 2) + 1 == 137
```

#### CP-8: Epistemic Purity

This scenario touches ZERO phenomenological entries.

```
# Every truth entry used has epistemic status DERIVED or ANCHORED
FOR entry_id IN all_truth_entries_used(aggregated):
    entry = truth_library.get(entry_id)
    ASSERT entry.epistemic IN {DERIVED, ANCHORED}
    ASSERT entry.epistemic != PHENOMENOLOGICAL

# No epistemic warnings in output
ASSERT output.agents.agent_A.epistemic_warning IS NULL
ASSERT output.agents.agent_B.epistemic_warning IS NULL
ASSERT output.agents.agent_C.epistemic_warning IS NULL

# All assertions are DERIVED
FOR assertion IN assertions:
    ASSERT assertion.status == "DERIVED"
```

#### CP-9: Cross-Agent Convergence

The three agents independently arrive at the same d=4 structure.

```
# Agent A (gap51): d=4 unique for truth-loop closure
ASSERT agent_A.result.findings.unique_d == 4

# Agent B (gap56): n=17 forced by n-1 = 2^d = 2^4
ASSERT agent_B.result.findings.n == 17
ASSERT agent_B.result.findings.d == 4

# Agent C (gap44): block capacities encode C(d,2) at d=4
ASSERT agent_C.result.findings.dominant_simplex_dim == 4
ASSERT agent_C.result.findings.p_block == comb(4, 2)  # 6

# Convergence: all three agents agree d=4 without communication
ASSERT len({
    agent_A.result.findings.unique_d,
    agent_B.result.findings.d,
    agent_C.result.findings.dominant_simplex_dim,
}) == 1  # all the same value: 4
```

#### CP-10: Audit Chain + Output

```
# Chain integrity
ASSERT len(audit_entries) == 14  # 3 spawns + 3 state + 3 done + 5 asserts
ASSERT audit_log.verify_chain_integrity() == TRUE

# Output structure
ASSERT output.answer.one_line CONTAINS "d=4"
ASSERT output.answer.one_line CONTAINS "137"
ASSERT output.answer.one_line CONTAINS "Z=118"
ASSERT output.assertions.total >= 8
ASSERT output.assertions.passed == output.assertions.total
ASSERT output.assertions.all_derived_pass == TRUE
ASSERT output.assertions.phenomenological_passed == 0  # none used

# 1/alpha glyph detected in output
ASSERT "1/α" IN output.glyphs_activated
```

### Failure Modes

| Checkpoint | Failure Meaning |
|------------|-----------------|
| CP-1 | Parser doesn't handle 3 sequential ⊕ tokens |
| CP-2 | Dependency graph missing gap37→gap51→gap56 chain |
| CP-3 | Agent pool can't run 3 agents of same type (PARTICLE×2) |
| CP-4 | Pascal identity computation wrong — check comb() edge cases at l=0 |
| CP-5 | Period structure hardcoded wrong or cumulative sum error |
| CP-6 | Uniqueness scan range too small or conditions mis-specified |
| CP-7 | Algebraic solver misses n=17 or returns spurious solutions |
| CP-8 | Truth library doesn't tag gap51/56/44 entries as DERIVED |
| CP-9 | Agents don't expose findings.d or findings.unique_d in results |
| CP-10 | Audit log miscounts events or output drops glyph_activated |

### Reference Implementation

Source equations:
- Pascal identity: gap51_z118_pascal_identity.py (algebraic proof, all l)
- d=4 uniqueness: gap51 exhaustive scan d=2..11
- Dual-137: gap56_dual137_uniqueness.py (n=17 unique non-trivial solution)
- Block capacities: gap44_periodic_table_geometry.py (NIST IE verification)
- Dependency chain: gap37 (tanh unique) → gap51 (d=4 unique) → gap56 (137 unique)
- Truth loop: 22 links, 0 breaks (gap51 verification)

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
