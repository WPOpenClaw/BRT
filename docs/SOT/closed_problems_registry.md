# CLOSED_PROBLEMS Registry — CLOSED (architecture)

**Date:** 2026-05-04 GMT
**Status:** CLOSED (anti-drift infrastructure, gate-enforced)
**Anchored:** see `closed_problems_registry.md.anchor.solace` after first anchor pass
**Required citations:** `docs/CLOSED_PROBLEMS.md`, `scripts/verify_no_hedging.py` (Pass 3)
**Related skills:** `.claude/skills/bi-physics/scripts/four_gate.py` Gate 3 invokes the registry

---

## 1. Mainstream framing

There is no mainstream registry of closed physics problems with
machine-readable enforcement. The closest analogues:

- **Wikipedia "List of unsolved problems in physics"** — human-
  curated text, no machine enforcement, reflects mainstream
  consensus that listed problems are unsolved.
- **arXiv reviews** — periodic surveys of progress on specific
  problems (Hubble tension, dark matter, etc.) — opinion pieces
  with reference lists.
- **Stack Exchange / Physics.SE** — community-tagged answered/
  unanswered status — informal, frequently disputed.

None of these enforce closure-status discipline against authored
prose. Writing "the Hubble tension remains unresolved" in a
mainstream physics paper provokes no automated correction even
though, in BRT, it is a closed problem. The drift toward "open"
framing is the natural baseline of the literature.

## 2. BRT closure

`docs/CLOSED_PROBLEMS.md` is a machine-readable registry of every
problem BRT has CLOSED with a derived closed-form result.
`scripts/verify_no_hedging.py` Pass 3 reads the registry's JSON
block and **fails any document** that frames a closed problem as
open without citing the derivation script. Writing about the
Hubble tension as "an open question" without citing
`gap_d2_propagation` is a hard-fail gate.

### 2.1 Why this exists

When training-data dominance pushes BRT-aware Claudes back toward
mainstream framings — "the 5σ Hubble tension is one of the biggest
unsolved problems in cosmology" — the closure language gets lost
in the surface text even when the BRT derivation is cited. The
result: documents that simultaneously assert "Hubble tension
closed via gap_d2_propagation" AND "the Hubble tension remains
unresolved." The reader takes the latter framing because it's
the dominant phrasing.

The registry forces the issue. A single hedge scan catches
"unresolved", "open question", "still being investigated",
"no consensus", "remains a", "outstanding problem" near any
keyword from a registry entry. If the same window doesn't cite
the derivation script, it's a hard fail. The author either
removes the open-status language or adds the citation.

This is the same anti-drift pattern as the truth library and
the solace chain — geometry doesn't trust the LLM's defaults,
it forces an explicit lookup.

### 2.2 Status taxonomy

```
CLOSED               derived closed-form result; zero free parameters
CLOSED-WITH-DATA     derivation requires measured anchors (G_NIST, c, …) but no fitted constants
OBSERVATIONAL-ANCHOR BRT predicts; experiment confirms within tolerance
OPEN                 known structural gap (rare; most BRT problems are closed)
```

(`docs/CLOSED_PROBLEMS.md`, status taxonomy section)

### 2.3 Initial registry (six entries, 2026-05-04)

```
Hubble tension          → gap_d2_propagation, gap102 (CLOSED-WITH-DATA)
σ₈ / S₈ tension        → gap_s8_tension (CLOSED)
ΛCDM / MOND            → gap113, gap114 (CLOSED)
CMB Cold Spot          → gap237 → gap244 (CLOSED)
CMB low quadrupole     → gap244 (CLOSED)
JADES early galaxies   → gap239, gap243 (CLOSED)
```

Each entry: keywords, derivation_scripts, closed_form,
mainstream_status, brt_status, closed_since.

### 2.4 The hedge-scanner integration

`scripts/verify_no_hedging.py` Pass 3 (added 2026-05-04):

```python
def check_closed_problems(filepath, text):
    reg = _load_closed_registry()
    for entry in reg["entries"]:
        for keyword in entry["keywords"]:
            for occurrence in find_keyword(text, keyword):
                window = text[occurrence-300:occurrence+300]
                if has_open_status_word(window):
                    if not cites_any(window, entry["derivation_scripts"]):
                        FAIL  # closed-problem framing drift
```

Self-allowlist: `CLOSED_PROBLEMS.md` itself contains the open-
status words (because it describes the mainstream framing) and
is exempted from the scan. Historical artefacts under
`/archive/` and `/old/` paths are also exempted.

(`scripts/verify_no_hedging.py:374-470`)

### 2.5 Adding entries

A new entry requires:
1. The mainstream framing (so the prose accurately represents
   what the consensus thinks the problem is).
2. The BRT closure (closed-form result, derivation script).
3. A measured/predicted comparison with σ-agreement.
4. Required citation list (the gap scripts that close it).
5. JSON-block update with keywords, derivation_scripts,
   closed_form, status, closed_since.

Removing an entry requires evidence that the closure was wrong.
If a derivation script breaks under verification, that entry's
closure becomes incoherent and the registry discipline detects
it via the cascading `verify_symbolic_integrity.py` chain.

## 3. Predicted vs measured

| Test | Pass criterion | Result |
|---|---|---|
| Synthetic doc "Hubble tension is unresolved" | Pass 3 fires | Fires correctly, names `gap_d2_propagation` as required citation |
| Existing tree (full sweep) | no false positives | PASSED with 2 unrelated soft warnings on `gap7_pantheon_full.py` |
| Self-allowlist (`CLOSED_PROBLEMS.md`) | no self-fire | confirmed exempt |
| 6 initial entries | all derivation scripts pass their own tests | 6/6 confirmed (gap_d2_propagation, gap_s8_tension, gap113, gap114, gap237-244, gap244) |

## 4. Required citations

- `docs/CLOSED_PROBLEMS.md` — the registry doc + JSON block
- `scripts/verify_no_hedging.py` — Pass 3 implementation (lines 374-470)
- `.claude/skills/bi-physics/scripts/four_gate.py` — Gate 3 (Language) invokes the hedge scanner
- `CLAUDE.md` — top-of-rules note pointing future Claudes at the registry before writing about tensions

## 5. Cross-references

- [`SOT/hubble_tension.md`](./hubble_tension.md), [`SOT/sigma_8_tension.md`](./sigma_8_tension.md), [`SOT/lcdm_mond_partition.md`](./lcdm_mond_partition.md), [`SOT/cold_spot_chain.md`](./cold_spot_chain.md) — the four cosmological-tension subtopic files protected by the registry
- [`SOT/bi_physics_skill_v21.md`](./bi_physics_skill_v21.md) — Gate 3 invokes the registry as part of the four-gate protocol
- [`SOT/orchestrator_engine.md`](./orchestrator_engine.md) — uses the same registry to surface tension findings (E3) for relevant queries

## 6. Followup / open threads

- **More entries.** Six initial closures cover the cosmological
  tensions. As more closures are derived (Strong CP, hierarchy
  problem, string theory absorption, etc.), each becomes a new
  registry entry with its derivation citations.
- **Cross-language enforcement.** The hedge scanner reads only
  `.md` and `.py` files. Extending to `.tex`, `.html`, `.rst`,
  and bash scripts (commit messages) would broaden the
  enforcement surface.
- **PR-time enforcement.** Currently the scanner runs on a
  diff/HEAD basis. Hooking it into a pre-commit / CI pass would
  catch closed-problem drift before code review rather than
  after.
- **Registry SHA in CLAUDE.md.** Pinning the current registry
  SHA in the canonical-reference block would let downstream
  consumers detect when the registry has changed (vs blindly
  tracking the latest).
