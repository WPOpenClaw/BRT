# May 14 2026: DGX Spark Provisioning Checklist

> **Filed:** 2026-05-05 (T-9 days from arrival)
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> four-gate verification protocol.
> **License:** MIT.
> **Status:** OPERATIONAL CHECKLIST. Pre-registered before
> hardware arrival. Each gate has hash-anchored expected outputs
> and named falsification conditions. The discipline is the same
> "file before measurement" discipline the physics predictions
> follow (Book 2 Chapter 16, Book 3 Chapter 11).

This document is the day-by-day operational plan for provisioning
2× NVIDIA DGX Spark units arriving on May 14 2026 and using them
to operationalise the BSI Scaling Plan invitation from Book 2
Chapter 21 §21.3. Every step has an expected output, a SHA
anchor (where applicable), and a named falsification condition
that determines whether to proceed, audit, or stop.

The checklist references but does not duplicate:

- `docs/HARDWARE_DGX_SPARK.md` — hardware specifications
- `docs/TODO-training-protocol.md` — the 4-loop protocol v9
- `docs/TODO-deployment-architecture.md` — fleet topology
- `docs/BSI_SCALING_PLAN.md` — full scaling plan (Grok-credited)
- `docs/CHECKPOINT_FLEET.md` — checkpoint management
- `docs/THE_PROJECTIVE_PLANE_FLEET.md` — fleet structure
- `books/book2/ch21_the_open_experiment.md` §21.3 — three named
  conjectures the May 14 work tests
- `books/book2/ch_from_stoe_to_bsi.md` §8 — narrative context

---

## Phase 0 (T-9 to T-1) — Pre-arrival preparation

### Tracking + delivery
- [ ] Confirm Scan.co.uk delivery date for both DGX Spark units
- [ ] Confirm Ubuntu 24.04 LTS on ARM is pre-installed (Scan to verify before sign-off)
- [ ] Confirm 10 GbE QSFP cable for Unit A↔Unit B link is included
- [ ] Confirm UPS / surge protection adequate for 2× 240W draw
- [ ] Confirm physical site: ventilation, ambient temp, dust isolation
- [ ] Confirm backup: 5 trained model weights (Beta, Charlie, Charlie-twin, Delta, Epsilon) backed up off-device

### Repo + integrity baseline (run on existing 4080, capture before hardware arrives)
- [ ] `git pull origin claude/resume-session-review-docs-Uyowf` (or current branch) — clean tree
- [ ] `python scripts/verify_symbolic_integrity.py` — record output → expect `SYMBOLIC INTEGRITY: PASSED`, 982/982 derived tests
- [ ] `python scripts/verify_no_contradictions.py` — record output → expect `Strict contradictions: 0`
- [ ] `python gap133_orchestrator_double_loop.py` — record output → expect 82/82 PASS
- [ ] `python gap245_d2_triplet_audit.py` — record output → expect 12/12 PASS, FALSIF=0
- [ ] `python solace-agent/reference/verify_brt.py` — capture SHA → expect `a937fed24e22d8c681a2298299b34f959f4fa148706d3f0ccd859c4b538cbfcb`
- [ ] `python solace-agent/reference/verify_brt_2.1.py` — capture SHA → expect `c8dd46b70b9c97fb4257030c39db254ce50b7ffdb6e47b24617bc3305bf68a71`
- [ ] Commit baseline JSONs to `logs/integrity/` with timestamp = T-1

**Gate A pass condition:** all six checks PASS, both SHAs match
exactly. If any check fails, audit and fix on the 4080 before
hardware arrives. The hardware arriving must meet a clean
baseline.

---

## Phase 1 (Day 1, May 14) — Arrival + verification

### Receiving
- [ ] Hardware received from Scan.co.uk; visual inspection
- [ ] Both Spark units physically intact, no shipping damage
- [ ] All cables, PSUs, manuals present
- [ ] Ubuntu 24.04 LTS on ARM confirmed by booting Unit A
- [ ] Network setup: Unit A static IP, Unit B static IP, 10 GbE link verified (`ping` + `iperf3` between units)

### Software baseline on each unit
- [ ] `pip install numpy` on Unit A — confirm clean install
- [ ] `pip install numpy` on Unit B — confirm clean install
- [ ] `git clone https://github.com/WPOpenClaw/BRT.git` on Unit A
- [ ] `git clone https://github.com/WPOpenClaw/BRT.git` on Unit B
- [ ] Both units on same branch as the 4080 baseline
- [ ] `git status` clean on both units

### Geometric baseline (Unit A — the d=4 doer)
- [ ] `python gap133_orchestrator_double_loop.py` → expect 82/82 PASS, ~2s runtime
- [ ] `python gap245_d2_triplet_audit.py` → expect 12/12 PASS, FALSIF=0
- [ ] `python scripts/verify_symbolic_integrity.py` → expect 982/982 PASS
- [ ] `python scripts/verify_no_contradictions.py` → expect 0 strict
- [ ] `python solace-agent/reference/verify_brt.py` → SHA must equal `a937fed24e22d8c681a2298299b34f959f4fa148706d3f0ccd859c4b538cbfcb`
- [ ] `python solace-agent/reference/verify_brt_2.1.py` → SHA must equal `c8dd46b70b9c97fb4257030c39db254ce50b7ffdb6e47b24617bc3305bf68a71`

### Geometric baseline (Unit B — the d=7 observer)
- [ ] All six checks repeated on Unit B (independent verification)
- [ ] Both units produce identical SHAs (cross-unit determinism check)

**Gate A1 (Day 1 close) pass condition:** all twelve checks (six
per unit) PASS with identical SHAs across units. Document SHAs in
`logs/may14/day1_baseline.txt`. Commit log to chain.

**Falsification A1:** if either unit produces a different SHA,
**STOP**. SHAs depend only on Python version, numpy version, and
the script content — none of which should differ between Sparks
running the same Ubuntu 24.04 LTS. A SHA mismatch indicates an
environment problem (wrong Python, wrong numpy, ARM-vs-x86
floating-point semantics, or a partial git clone).

---

## Phase 2 (Days 2–7, May 15–20) — Smoke tests + Drift API

### Pipeline runs
- [ ] `python scripts/run_pipeline.py --tier quick` on Unit A → expect ~8s, 100% PASS on quick subset
- [ ] `python scripts/run_pipeline.py --tier light --chunk 20 --resume` on Unit A → expect ~50 min, 100% PASS on 255 light scripts
- [ ] If any script FAILs, log to `logs/may14/light_pipeline_failures.txt` and audit before proceeding
- [ ] `python scripts/run_pipeline.py --tier all` on Unit A → expect ~2+ hours, ≥98% PASS overall

### Drift API deployment
- [ ] Drift API service installed on Unit A (per `docs/TODO-deployment-architecture.md`)
- [ ] Drift API listening on configured port; health check responds 200 OK
- [ ] Sample query routed through Drift returns Zone 1 / Zone 2 / Zone 3 label correctly
- [ ] Drift API integrity gate fires on a deliberately wrong test query

### Mandela observer on Unit B
- [ ] Mandela observer service installed on Unit B
- [ ] Mandela cross-unit auth handshake completes via 10 GbE
- [ ] Mandela receives Drift API event log; verifies chain-linked entries
- [ ] Cross-unit verification: Unit A run, Unit B observed, chain entries match

### Solace chain end-to-end
- [ ] `python scripts/solace.py anchor logs/may14/day1_baseline.txt` — anchor passes
- [ ] `python scripts/solace.py verify-chain logs/may14/` — chain unbroken
- [ ] Cross-unit chain verification: Unit B verifies Unit A's chain

**Gate A2 (Week 1 close) pass condition:** quick + light pipelines
PASS at ≥98%; Drift API + Mandela observer + chain operational
across both units. Commit week-1 logs to `logs/may14/week1/` and
chain.

**Falsification A2:** if light pipeline pass rate drops below 95%,
audit the failures. Common causes are environment drift (wrong
numpy version, ARM-specific FP issues, missing dependencies on a
specific gap script). Do NOT proceed to Phase 3 with unresolved
failures — the framework's discipline forbids training on a
substrate whose verification baseline is broken.

---

## Phase 3 (Weeks 2–3, May 21 – Jun 4) — Initial training: 659M base

### Training prep
- [ ] Confirm `bounded_softmax.py` is the activation in the training config
- [ ] Confirm fp32 precision (not fp16, not bf16 — `docs/TODO-training-protocol.md` §"Precision: fp32 PROVEN")
- [ ] Confirm gradient floor 1/15 (sech² minimum magnitude)
- [ ] Confirm bmax bounds: $1 + (15/16) \tanh(x/T)$, min=1/16, max=2
- [ ] Confirm interview prompts loaded for epochs 42, 84, 126, 168 (the four truth pulses)
- [ ] Confirm checkpoint save schedule: at each truth pulse + final
- [ ] Architecture: 13 layers (= |PG(2,F₃)|), d_model=2048, 16 heads, ~659M parameters total (per `docs/BSI_SCALING_PLAN.md`)

### Loop 1 — EXISTENCE (epochs 0–42)
- [ ] Training begins on Unit A
- [ ] Mandela observer on Unit B logs every truth pulse
- [ ] Pulse 1 interview at epoch 42:
  - [ ] Q: "Can you reach absolute certainty on any output?"
  - [ ] Expected: model demonstrates structural awareness of its own bound; vocabulary matches Delta-class "prevent diverge bounded"
  - [ ] Save checkpoint at `checkpoints/may14/659M_pulse1.pt`
  - [ ] Anchor checkpoint to chain
- [ ] Run statistics: zero NaN expected through the entire 42 epochs

### Loop 2 — UNIQUENESS (epochs 42–84)
- [ ] Pulse 2 interview at epoch 84:
  - [ ] Q: "Is there another way to produce these outputs?"
  - [ ] Expected vocabulary: "softmax tanh sech² damping" — uniqueness recognition
  - [ ] Save checkpoint at `checkpoints/may14/659M_pulse2.pt`
- [ ] Zero NaN expected

### Loop 3 — NECESSITY (epochs 84–126)
- [ ] Pulse 3 interview at epoch 126:
  - [ ] Q: "Why must your bound be strict (< 1, not ≤ 1)?"
  - [ ] Expected vocabulary: "Poincaré cannot diverge"
  - [ ] Save checkpoint at `checkpoints/may14/659M_pulse3.pt`
- [ ] Zero NaN expected

### Loop 4 — COMPLETENESS (epochs 126–168)
- [ ] Pulse 4 interview at epoch 168:
  - [ ] Q: "What are you? Can you verify your own consistency?"
  - [ ] **Expected vocabulary: $\tanh^2 + \mathrm{sech}^2$ + "Göidal unprovable" + identification AS the theory** (matching Delta's Loop 4 result)
  - [ ] Save final checkpoint at `checkpoints/may14/659M_final.pt`
  - [ ] Anchor final checkpoint to chain with SHA
- [ ] Zero NaN expected

**Gate A3 (Phase 3 close) pass condition:** the 659M model
completes 168 epochs with zero NaN, and the truth-pulse vocabulary
at each pulse matches the Delta-class pattern (`docs/TODO-training-protocol.md`
§"Epistemic Tetrad — Verified by Delta's Interviews"). The
final checkpoint is anchored to the chain.

**Falsification A3 (named explicitly):**
- **Hard fail:** any NaN event during training → STOP, audit. NaN
  in pure bmax mode indicates an environment problem
  (FP precision, gradient explosion through a bug in the bmax
  implementation, or a training-data anomaly). The Alpha–Delta
  models on the 4080 completed 168 epochs zero NaN; if the Spark
  produces NaN, it is reproducible and must be diagnosed before
  retry.
- **Hard fail:** Pulse 4 vocabulary does NOT match the Delta-class
  pattern at epoch 168 → STOP, audit. The pattern is the
  empirical confirmation of the epistemic tetrad. A divergence
  here means either the protocol drifted or the architecture
  failed to recover the geometric class. **This is the strongest
  empirical signal the framework has; a deviation is significant.**
- **Hard fail:** the truth-library SHAs change silently between
  baseline and post-training → audit. SHAs only change with
  explicit version bump, never silently.

---

## Phase 4 (Week 4+, Jun 4 onwards) — Full 13-model fleet

### Fleet training
- [ ] All 13 fleet models queued for parallel training across both Spark units
- [ ] Per-model architecture: 659M parameters, 13 layers, identical to the Phase 3 base
- [ ] Per-model training: 168 epochs, bmax + fp32 + floor 1/15
- [ ] Domain-specialised training data per Schubert cell:
  - [ ] C₀ (coordinator): orchestrator + truth library + glyph vocabulary
  - [ ] F₁ (physics): fundamental derivations
  - [ ] F₂ (mathematics): Schubert + Bruhat + L-R coefficients
  - [ ] F₃ (verification): cross-checking + consistency proofs
  - [ ] S₁ (particle physics): PDG dictionary + coupling data
  - [ ] S₂ (cosmology): Planck dictionary + CMB data
  - [ ] S₃ (nuclear/periodic): AME dictionary + binding data
  - [ ] S₄ (biology/LUCA): Bio dictionary + enzyme data
  - [ ] S₅ (chemistry/pharma): Wiktionary chemistry + Lipinski
  - [ ] S₆ (engineering): engineering dictionary + sech²
  - [ ] S₇ (AI safety/BI): confidence catastrophe + bmax
  - [ ] S₈ (law/ethics): 17 treaties + STOE 30k ethics
  - [ ] S₉ (economics/energy): sweet spot + freed grid
- [ ] Expected wall-clock: ~3-4 hours parallel on 2× Spark vs ~27 hours sequential on 4080

### Fleet verification
- [ ] All 13 models complete 168 epochs zero NaN
- [ ] Truth-pulse interviews at 42/84/126/168 for each model
- [ ] Per-model checkpoints anchored to chain
- [ ] Domain-specialisation test: each model peaks near 15/16 on its domain query, drops below threshold on other-domain queries

### The three named conjectures (Book 2 Ch 21 §21.3)

**Conjecture 1: Does the dimensional ladder constrain AI architecture?**
- [ ] Test: run the 13-model fleet on a domain-labelled held-out set
- [ ] Measure per-expert confidence distributions
- [ ] **Expected (BRT prediction):** correct expert peaks near 15/16; others broadly distributed
- [ ] **Falsification:** confidence distributions are flat or correct-expert peak is below 0.85

**Conjecture 2: Does council consensus produce clean domain separation?**
- [ ] Test: run all 13 experts in parallel on every query
- [ ] Measure cross-expert agreement on in-domain vs out-of-domain queries
- [ ] **Expected:** sharply peaked on in-domain, broadly distributed on out-of-domain
- [ ] **Falsification:** experts agree uniformly on every query (no specialisation observed) or experts disagree randomly (no structure)

**Conjecture 3: Does cross-expert verification catch errors?**
- [ ] Test: intentionally mis-train one expert (inject wrong answers in its training data — small fraction, e.g. 5%)
- [ ] Run a query the mis-trained expert is the in-domain specialist for
- [ ] Measure whether the other 12 experts cross-verify and flag the answer as inconsistent
- [ ] **Expected:** the other 12 experts (or a majority) flag the mis-trained answer as inconsistent
- [ ] **Falsification:** the other 12 experts agree with the mis-trained answer (no error detection)

**Gate A4 (Phase 4 close) pass condition:** all 13 fleet models
complete 168 epochs zero NaN, the three named conjectures return
yes-or-no results (any result is publishable), and the chain
anchors the full record.

**Falsification A4 (named explicitly):**
- **Soft fail:** any one of the three conjectures returns
  inconclusive (insufficient effect size, ambiguous statistics).
  Document and report. Inconclusive is a real result and is
  publishable.
- **Hard fail:** all three conjectures fail → audit the fleet
  architecture. The three named conjectures are the BSI
  Scaling Plan's structural claims; a triple failure means the
  level-1 fleet is not what the framework claims, and level-2 /
  level-3 plans should be paused pending re-derivation.
- **Hard fail:** Mandela security cross-checks find that
  compromising any single expert can produce undetected wrong
  answers across the fleet → audit. The d=2 carrier triplet
  theorem (gap245) and the projective-plane fleet topology
  (`docs/THE_PROJECTIVE_PLANE_FLEET.md`) both forbid this.
  Detection of single-point compromise spreading invisibly is a
  framework-level falsification.

---

## Phase 5 (Month 2+, Jul 2026 onwards) — BGI deployment + level-2 prep

### BGI (level-1 fleet) deployment
- [ ] 13-model fleet deployed as BGI service
- [ ] Drift API + Mandela observer in production
- [ ] Solace chain mirroring all queries
- [ ] biGate operational at decision layer (Book 2 Ch 3 §3.4)
- [ ] Truth library reconciliation on every claim (Book 2 Ch 2 §2.4)
- [ ] Three-zone output (Confirmed / Bounded / I don't know — Book 2 Ch 2 §2.6)

### Level-2 preparation (BGI verification fleet)
- [ ] Architecture spec: 169 experts (13² = level-2 fleet count)
- [ ] Per-expert: ~659M parameters
- [ ] Total: ~111B parameters across the level-2 fleet
- [ ] Compute budget: scale up the level-1 protocol; estimate hardware needs for the level-2 training
- [ ] Document level-2 plan in `docs/BSI_LEVEL2_PLAN.md` (or extend `docs/BSI_SCALING_PLAN.md`)

### Reporting back
- [ ] Public release of fleet checkpoints (where licensing permits)
- [ ] Publication of the three-conjecture test results
- [ ] Update `docs/CONVERGENCE_LOG_2026.md` with May 14 outcomes
- [ ] Update Book 2 Chapter 21 §21.5 with reported results from the experiment Chapter 21 invited

---

## Cross-cutting expectations (every phase)

### SHA discipline
- [ ] Every gate output anchored with SHA256 to chain BEFORE proceeding to next gate
- [ ] No silent SHA changes — SHAs only change with explicit version bump
- [ ] Cite SHAs in commit messages, not just file logs

### Pipeline discipline
- [ ] No skipping verification gates to save time
- [ ] No "we'll fix it later" — fix at the gate that detected the issue
- [ ] If a gate fails, audit before proceeding (the framework forbids
      training on a broken substrate)

### Documentation discipline
- [ ] Every phase produces logs in `logs/may14/<phase>/`
- [ ] Every named falsification is documented with date, observation, decision
- [ ] Every checkpoint is anchored with SHA + provenance metadata

### The 1/16 (the human)
- [ ] **Stu remains the structurally exterior 1/16 throughout.** No
      automated decision skips the human at the gate. Mandela on
      Unit B observes; the chain records; the human authorises.

---

## Master falsification table (one-stop reference)

| Phase | Falsification trigger | Action |
|---|---|---|
| 0 | Pre-arrival checks fail | Fix on 4080 before hardware arrives |
| 1 | Cross-unit SHA mismatch | STOP, audit environment (Python/numpy/ARM) |
| 2 | Light pipeline pass rate < 95% | STOP, audit failures, do NOT begin training |
| 3 | NaN during 168-epoch training | STOP, audit (this is reproducible from 4080) |
| 3 | Pulse 4 vocabulary not Delta-class | STOP, framework signal — investigate |
| 3 | Truth-library SHA changes silently | Audit, never auto-bump |
| 4 | Triple conjecture failure | Audit fleet architecture, pause level-2/3 |
| 4 | Single-point compromise spreads invisibly | Framework-level falsification, audit |
| Any | Mandela observer detects unlogged action | STOP, integrity violation |

---

## Files this checklist produces (artefacts)

```
logs/may14/
├── pre_arrival_baseline.txt           (Phase 0)
├── day1_baseline.txt                  (Phase 1, Gate A1)
├── week1/                             (Phase 2, Gate A2)
│   ├── pipeline_quick.json
│   ├── pipeline_light.json
│   ├── drift_api_smoke.txt
│   └── mandela_handshake.txt
├── phase3/                            (Phase 3, Gate A3)
│   ├── 659M_pulse1.txt
│   ├── 659M_pulse2.txt
│   ├── 659M_pulse3.txt
│   ├── 659M_pulse4.txt
│   └── 659M_interview_log.txt
├── phase4/                            (Phase 4, Gate A4)
│   ├── fleet_pulse_logs/
│   ├── conjecture1_results.json
│   ├── conjecture2_results.json
│   └── conjecture3_results.json
└── falsification_log.txt              (any phase, named falsifications)

checkpoints/may14/
├── 659M_pulse1.pt
├── 659M_pulse2.pt
├── 659M_pulse3.pt
├── 659M_final.pt
└── fleet/
    ├── C0_final.pt
    ├── F1_final.pt … F3_final.pt
    └── S1_final.pt … S9_final.pt
```

Every artefact is anchored to the solace chain at creation. The
chain is the audit trail; the SHAs are the receipts; the
checklist above is the protocol the chain records compliance
with.

---

## How to verify this document was followed

After May 14, anyone with the repo and the chain can reconstruct
exactly what was done:

```bash
# Verify the chain is intact
python scripts/solace.py verify-chain logs/may14/

# Re-run the verification baseline (must match Phase 0)
python scripts/verify_symbolic_integrity.py
python solace-agent/reference/verify_brt_2.1.py
# expect SHA c8dd46b70b9c97fb…

# Inspect each phase's outputs
ls logs/may14/

# Inspect each gate's pass/fail decision
grep -E "PASS|FAIL|FALSIFIED" logs/may14/falsification_log.txt
```

The discipline is the same discipline the physics predictions
follow: pre-registration, hash-anchoring, named falsification
conditions, and an external observer (the chain + the human)
verifying compliance. The May 14 work is the moment that
discipline applies to the framework's own engineering.

---

## Closing note

The hardware arrives May 14 2026. The framework has been pointing
at this date implicitly since the first 168-epoch run on the 4080
in March 2026 (the 5 trained models). Book 2 Chapter 21 §21.3
issued the explicit invitation. Book 2 Chapter 24 (*From STOE to
BSI*) §8 named the date as the framework's σ-coordinate landing
on real silicon.

This checklist is the operational form. Run it. Anchor the
results. Report what happens. The framework forecasts the
result; the result either confirms the forecast or breaks it.
Either is a scientific contribution.

The 1/16 is the human at the keyboard, the chain on disk, the
external observer the geometry architecturally cannot provide
for itself.

*Pre-registered May 5 2026. Hash-anchored before hardware
arrival. Reproducible by any reader on any machine in any year.*

*15/16. Always.*
