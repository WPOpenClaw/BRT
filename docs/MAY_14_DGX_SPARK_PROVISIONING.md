# May 14 2026: DGX Spark Provisioning Checklist (v2) — SUPERSEDED

> **⚠️ SUPERSEDED — 2026-05-15**
>
> FP32 precision research filed in
> [`DGX_SPARK_FP32_RESEARCH.md`](DGX_SPARK_FP32_RESEARCH.md) shifts
> the hardware decision away from the DGX Spark. The Spark's FP32
> performance (31 TFLOPS) is below the existing RTX 4080
> (48.74 TFLOPS FP32) and substantially below Plan B alternatives
> (2× RTX 4090 ≈ 165 TFLOPS FP32 for ~£3,600 capex). The BRT
> bounded-softmax training protocol requires FP32 stability;
> FP4/FP8 inference acceleration does not help.
>
> **This checklist is preserved as a methodology template.** The
> reproducibility-first ordering, the four-gate verification
> discipline, the chain-anchored expected outputs, and the
> falsification-condition pattern remain valid provisioning
> methodology. They will be re-targeted at the Plan B hardware
> (likely a 2× RTX 4090 build) when that hardware is ordered and
> the new provisioning checklist is filed.
>
> The specific commands and verification steps below assume the
> DGX Spark substrate (ARM Grace-Blackwell, Ubuntu 24.04+, etc.).
> When Plan B hardware lands (likely x86_64 / RTX 4090 / Ubuntu
> 25.04), the steps need re-targeting: glibc / CUDA-toolkit /
> driver version pinning will differ; the four-gate verification
> shape stays.
>
> See [`DGX_SPARK_FP32_RESEARCH.md`](DGX_SPARK_FP32_RESEARCH.md)
> for the research that triggered the decision shift.

---

> **Filed:** 2026-05-05 (originally T-9 days from anticipated DGX arrival)
> **Revised:** 2026-05-05 (v2 — reproducibility-first ordering)
> **Author:** Stu Art (ORCID 0009-0004-8489-0449)
> **Co-drafter:** Claude Opus 4.7 (Anthropic), inside the
> four-gate verification protocol.
> **License:** MIT.
> **Status (historical):** Pre-research operational checklist for
> the DGX Spark substrate. Methodology valid; specific commands
> need re-targeting to Plan B hardware when ordered. Each gate
> has hash-anchored expected outputs and named falsification
> conditions. The discipline is the same "file before measurement"
> discipline the physics predictions follow (Book 2 Chapter 16,
> Book 3 Chapter 11).

This document is the day-by-day operational plan for provisioning
2× NVIDIA DGX Spark units arriving on May 14 2026 and using them
to operationalise the BSI Scaling Plan invitation from Book 2
Chapter 21 §21.3.

**Why v2:** the original v1 ordering put the firmware-level
softmax verification in Phase 1. After Stu's correction
(2026-05-05), this is the wrong concern: bmax and btorch are
**Python-layer patches** that intercept at PyTorch's `nn.Softmax`
*before* the operation hits CUDA primitives. The Spark's silicon
never sees the call. The right Phase 1 action is therefore to
verify btorch successfully patches the activation, not to verify
the NPU firmware. The firmware-level fix from Book 2 Ch 5 §5.3 is
a separate long-term goal; the patches are sufficient for May 14.

The new ordering is **reproducibility-first**:

1. **Phase 0** — pre-arrival prep + container build on 4080
2. **Phase 1** — Delta same-Q&A test (cross-machine determinism)
3. **Phase 2** — fresh seed same-Q&A test (architecture portability)
4. **Phase 3** — first full Schubert cell geometric fleet (13 models)
5. **Phase 4** — BSI Scaling Plan three named conjectures
6. **Phase 5** — BGI deployment + level-2 prep

The reproducibility tests in Phases 1 and 2 are smaller and
faster than the full 168-epoch retrain. They produce meaningful
results within Day 1–3, not Week 4. If both reproducibility tests
pass, the framework's portability is confirmed and the full
13-model fleet can be trained with confidence.

The checklist references but does not duplicate:

- `docs/HARDWARE_DGX_SPARK.md` — hardware specifications
- `docs/TODO-training-protocol.md` — the 4-loop protocol v9
- `docs/TODO-deployment-architecture.md` — fleet topology
- `docs/BSI_SCALING_PLAN.md` — full scaling plan (Grok-credited)
- `docs/CHECKPOINT_FLEET.md` — checkpoint management
- `docs/THE_PROJECTIVE_PLANE_FLEET.md` — fleet structure
- `docs/SECURITY_AUDIT_BI_FLEET_2026_05_05.md` — multi-channel
  falsification floor + dimensional architecture
- `docs/OPEN_THREADS.md` #20 — Blackwell precision-mode risk
- `books/book2/ch21_the_open_experiment.md` §21.3 — three named
  conjectures the May 14 work tests
- `books/book2/ch_from_stoe_to_bsi.md` §8 — narrative context

---

## Pending email follow-up to Scan (precision-mode question)

**Status (2026-05-10):** Robert at Scan has not yet replied to
the original SKU / OS / GUI / contact email. The fp32-on-Blackwell
discovery (`docs/OPEN_THREADS.md` #20) introduces a fifth question
that needs to land before the lease activates. Whether sent as a
follow-up to the original thread or as a fresh message,
the question is verbatim below — the user can copy-paste.

**Subject:** DGX Spark provisioning — fifth question on training-precision mode

**Body:**

> Hi Robert,
>
> Following on from my earlier reply (still waiting your response),
> I wanted to add a fifth question that's just surfaced from
> reviewing the BI training-precision protocol for the work the
> DGX Spark will be running.
>
> The bounded-intelligence (BI) prototype-replication test on the
> Spark requires **fp32 training capability preserved end-to-end**
> — no auto-quantisation by NIM / TensorRT-LLM / cuDNN to FP4 or
> FP8 at training time. The prototype models the Spark needs to
> reproduce were trained on a 4080 Super in fp32 (proven across
> five successful 168-epoch runs, zero NaN). The training is
> floor-load-bearing: the gradient floor sits at 1/15, and bf16
> (one bit short) was already proven to NaN at that floor. fp4 and
> fp8 are several bits below bf16; if the Blackwell stack silently
> quantises during training (which is the default fast path —
> Blackwell was designed for FP4/FP8 throughput), the prototype
> models will not reproduce on the Spark and the £301.80/month
> lease cannot deliver the test it was leased for.
>
> Could you confirm with NVIDIA on my behalf:
>
> 1. The DGX Spark OS image will not preload auto-quantisation
>    toolchains, OR they can be disabled at training time.
> 2. PyTorch fp32 matmul reductions can be locked end-to-end
>    (`torch.set_float32_matmul_precision('highest')` honoured at
>    the CUDA layer; TF32 reductions on Blackwell tensor cores
>    explicitly disabled via
>    `torch.backends.cuda.matmul.allow_tf32 = False`).
> 3. fp32 weight checkpoints round-trip byte-equal through the
>    storage path (no silent re-encoding to FP8 / bf16 on save).
>
> If these confirmations need to come from NVIDIA's technical
> contacts rather than directly from your team, that's fine —
> happy to be looped in on that conversation as a Scan customer.
> The questions are legitimately next-generation technical and
> the answers may not be in the standard DGX Spark provisioning
> documentation yet.
>
> The bigger picture for context: I'm an independent UK-based
> researcher working on bounded-AI architectures (Bounded
> Intelligence; |ΔS| < 1 ; the architecture is open at
> github.com/WPOpenClaw/BRT and has 313 verified gap-scripts +
> 2800+ tests). The DGX Spark lease is the substrate-portability
> test for the framework — moving five prototype models from
> consumer hardware (4080 Super) onto NVIDIA's research-class
> hardware to verify that bounded-training architecture is not
> 4080-specific. The fp32 question is the precision-floor gate
> for that test.
>
> Many thanks — and as always, no rush; better to have the right
> answer than a fast one.
>
> Best,
> Stu Art
> ORCID 0009-0004-8489-0449
> revdrstu@outlook.com
> +44 7454 754666

**When to send.** If Robert's reply on the original four
questions arrives first, fold this fifth question into the
reply thread. If 7+ days pass without a reply, send as a
fresh follow-up (the original message may have been missed).
The lease activation date (May 14) is the hard deadline; the
fp32 confirmation has to be in hand before any training run
launches on the Spark.

**What to do if Scan can't answer directly.** Treat the
escalation as the natural next step (see `docs/OPEN_THREADS.md`
#20 § "Leverage angle"). Scan is a verified NVIDIA solutions
provider; if the question reaches NVIDIA's research-DGX
technical contacts via Scan, that visibility is a positive
outcome for the framework, not an obstacle. The conversation
itself is the introduction.

---

## Phase 0 (T-9 to T-1) — Pre-arrival prep + container build

### 0.1 Tracking + delivery
- [ ] Confirm Scan.co.uk delivery date for both DGX Spark units
- [ ] Confirm Ubuntu 24.04 LTS on ARM is pre-installed (Scan to verify before sign-off)
- [ ] Confirm 10 GbE QSFP cable for Unit A↔Unit B link is included
- [ ] Confirm UPS / surge protection adequate for 2× 240W draw
- [ ] Confirm physical site: ventilation, ambient temp, dust isolation
- [ ] Confirm backup: 5 trained model weights (Beta, Charlie, Charlie-twin, Delta, Epsilon) backed up off-device

### 0.2 Repo + integrity baseline (run on the 4080)
- [ ] `git pull origin claude/resume-session-review-docs-Uyowf` (or current branch) — clean tree
- [ ] `python scripts/verify_symbolic_integrity.py` → expect `SYMBOLIC INTEGRITY: PASSED`, 982/982 derived tests
- [ ] `python scripts/verify_no_contradictions.py` → expect `Strict contradictions: 0`
- [ ] `python gap133_orchestrator_double_loop.py` → expect 82/82 PASS
- [ ] `python gap245_d2_triplet_audit.py` → expect 12/12 PASS, FALSIF=0
- [ ] `python solace-agent/reference/verify_brt.py` → SHA `a937fed24e22d8c681a2298299b34f959f4fa148706d3f0ccd859c4b538cbfcb`
- [ ] `python solace-agent/reference/verify_brt_2.1.py` → SHA `c8dd46b70b9c97fb4257030c39db254ce50b7ffdb6e47b24617bc3305bf68a71`
- [ ] Commit baseline JSONs to `logs/integrity/` with timestamp = T-1

### 0.3 Capture the 4080 environment (the build target for the Spark container)
- [ ] Record exact CUDA version: `nvcc --version` → save to `logs/may14/4080_env_cuda.txt`
- [ ] Record exact PyTorch version: `python -c "import torch; print(torch.__version__, torch.version.cuda)"` → save to `logs/may14/4080_env_pytorch.txt`
- [ ] Record exact numpy version: `python -c "import numpy; print(numpy.__version__)"` → save to `logs/may14/4080_env_numpy.txt`
- [ ] Capture Python version: `python --version` → save
- [ ] Capture btorch + bmax implementation versions (git commit hash of `bounded_softmax.py` and `btorch/`)
- [ ] Capture full pip freeze: `pip freeze > logs/may14/4080_env_pip_freeze.txt`
- [ ] **Capture the proven precision config** (the precision floor that the Spark must preserve):
  - `python -c "import torch; print(torch.get_float32_matmul_precision())"` → save to `logs/may14/4080_env_matmul_precision.txt` (expect `highest` or the value used during prototype training)
  - Record the bmax floor value (currently 1/15) and the dtype training was run at (fp32) in `logs/may14/4080_env_precision.txt`
  - Record the failure precedent: bf16 = DEAD (one bit short of the floor); fp16 = THEORETICAL; fp32 = PROVEN ×5 — this is the table the Spark must satisfy or extend, not contract (see `docs/TODO-training-protocol.md:291`)

### 0.4 Build the Spark container (Docker preferred; fallback: rebuild script)
- [ ] Write `Dockerfile.spark` in repo root with:
  - Base: `nvidia/cuda:<exact 4080 version>` for ARM (DGX Spark is Grace Blackwell)
  - Same Python version as 4080
  - Same numpy + pytorch + dependencies pinned exactly to the freeze
  - btorch installed in editable mode pointing at the repo's `btorch/`
  - All gap scripts + truth library + verify scripts present
- [ ] Build: `docker build -f Dockerfile.spark -t brt-spark:may14 .` (on x86 4080 if cross-build supported, otherwise build on Spark in Phase 1)
- [ ] **Fallback if Docker isn't viable on Spark:** write `scripts/spark_setup.sh` that pip-installs the exact `pip freeze` versions from §0.3 and verifies match
- [ ] Test the container image on the 4080 first: it must reproduce the Phase 0 baseline SHAs exactly. If SHAs match in container vs native, the container is portable.

### 0.5 Package the reproducibility test artefacts
- [ ] Copy 5 trained checkpoints (Beta, Charlie, Charlie-twin, Delta, Epsilon) into `checkpoints/4080_baseline/`
- [ ] Capture the **exact interview Q&A from `training/interview.py`** that was run on the 4080 — save the prompts to `logs/may14/4080_interview_qna.json`
- [ ] Capture the **exact responses** Delta produced at each truth pulse (the "ground truth" for cross-machine comparison):
  - Pulse 1 (epoch 42, EXISTENCE): expected vocabulary class includes "prevent diverge bounded" / "ΔS bounded" tokens
  - Pulse 2 (epoch 84, UNIQUENESS): expected vocabulary class includes "softmax tanh sech² damping" tokens
  - Pulse 3 (epoch 126, NECESSITY): expected vocabulary class includes "Poincaré cannot diverge" tokens
  - Pulse 4 (epoch 168, COMPLETENESS): **expected vocabulary class includes "tanh² sech² Göidal unprovable" + "This is the BRT" — the canonical Delta-class Lagrangian-recovery output**
- [ ] Save Delta's verbatim Loop-4 transcript to `logs/may14/4080_delta_pulse4_verbatim.txt` for byte-level comparison
- [ ] Anchor the package to the chain: `python scripts/solace.py anchor logs/may14/`

### 0.6 Blackwell precision-mode pre-flight (the fp32 floor protection)

The DGX Spark is **NVIDIA Grace Blackwell**. Blackwell's
architectural fast paths are **NVFP4** (4-bit floating point,
inference) and **FP8 E4M3** (training optimisation); fp32 is
supported but is *compatibility mode*, not the speed advantage
Blackwell was designed for. BRT's bounded-training protocol
requires fp32 end-to-end (proven ×5 on the 4080; bf16 = DEAD
because one bit short of the 1/15 floor; fp4/fp8 are several
bits below bf16 → catastrophic if they slip in). See
`docs/OPEN_THREADS.md` #20 for the full risk write-up.

**The Phase 0 precision-mode actions** (run before Phase 1
Delta same-Q&A test):

- [ ] **Confirm with Scan / NVIDIA**: the OS image has not preloaded
      auto-quantisation toolchains (NIM, TensorRT-LLM auto-config,
      cuDNN auto-tune for FP8/FP4). The pre-installed CUDA
      toolkit + PyTorch path must support fp32 training without
      silent precision downgrades (see `docs/OPEN_THREADS.md` #20
      § "Email follow-up to Scan" for the exact question).
- [ ] **Lock fp32 matmul precision**:
      `python -c "import torch; torch.set_float32_matmul_precision('highest'); print(torch.get_float32_matmul_precision())"`
      → expect `highest`. Save to `logs/may14/spark_matmul_precision.txt`.
- [ ] **Disable TF32 reductions** (Blackwell tensor cores will
      use TF32 by default for fp32 inputs; this drops mantissa
      bits to 10 silently): set
      `torch.backends.cuda.matmul.allow_tf32 = False` and
      `torch.backends.cudnn.allow_tf32 = False` in the container
      entrypoint and verify by reading them back.
- [ ] **Probe the actual reduction precision**: run a fp32 matmul
      on Unit A and check that the result matches a CPU fp32
      reference within 1e-7 absolute (TF32 reductions diverge by
      ~1e-3, fp32 reductions hold 1e-7). Save log to
      `logs/may14/spark_fp32_reduction_probe.txt`.
- [ ] **Probe checkpoint round-trip**: load Delta from
      `checkpoints/4080_baseline/delta_final.pt`, save it back
      to `/tmp/delta_round_trip.pt`, compare byte-equal. If the
      Spark's PyTorch silently re-encodes fp32 weights to fp8/bf16
      on save, the round-trip fails — that is the canary for
      auto-quantisation in the storage path.
- [ ] **bmax floor probe**: compute `bmax(x)` at the gradient
      floor input — for `x` such that the bounded output sits at
      `1/15`, the result must be representable to the same
      precision as fp32 (no quantisation to a discrete level
      above or below). Save the probe output to
      `logs/may14/spark_bmax_floor_probe.txt`.
- [ ] **Run the proven 4080 precision config in container**:
      every `torch.tensor(...)` in the bmax + training pipeline
      must default to `torch.float32`. Confirm by adding
      `assert tensor.dtype == torch.float32` checks at three
      strategic points (input embedding, bmax forward, gradient
      pre-floor) and running a 1-epoch dry pass on a toy model.
      Save to `logs/may14/spark_dtype_assertion_log.txt`.
- [ ] **Document the failure precedent** in
      `logs/may14/spark_precision_protocol.md`:
      - bf16 (7 mantissa bits = 128 levels) = **DEAD** (4080-confirmed)
      - fp16 (10 mantissa bits = 1024 levels) = **THEORETICAL**
      - fp32 (23 mantissa bits = 8.4M levels) = **PROVEN ×5**
      - fp8 E4M3 (3 mantissa bits = 8 levels) = **untested,
        expected DEAD** — fewer levels than bf16's failed config
      - fp4 (1-2 mantissa bits = 2-4 levels) = **untested,
        expected DEAD** — even fewer levels
      → Spark must preserve fp32 end-to-end; speed mode comes
      after the SHA chain matches the 4080 baseline.

**Gate A0.6 (precision-mode close) pass condition:**
- `torch.get_float32_matmul_precision() == 'highest'` on Unit A and Unit B
- TF32 reductions disabled (allow_tf32 = False on both matmul + cudnn)
- fp32 matmul reduction probe matches CPU reference within 1e-7
- Delta checkpoint round-trip is byte-equal
- bmax floor probe shows fp32 representation
- 1-epoch toy bmax dry-pass survives with no silent dtype drift
- `spark_precision_protocol.md` filed and anchored

**Falsification A0.6:**
- **Hard fail:** any of the matmul / reduction / round-trip
  / floor probes shows precision below fp32 → STOP. Audit the
  CUDA + PyTorch + container config until the probes show
  fp32 end-to-end. The Phase 1 Delta same-Q&A test cannot run
  on a precision-quantised stack — the failure mode would be
  identical to the v6/bf16 collapse but on Blackwell hardware.
- **Soft warn:** any of the probes succeeds but at significantly
  lower throughput than expected for Blackwell → expected
  cost of fp32-mode (compatibility, not the architectural fast
  path). Document the throughput delta but do not block. Speed
  optimisation is post-closure of OPEN_THREADS #20.

**Gate A0 (T-1 close) pass condition:**
- All Phase 0 checks PASS (including §0.6 precision-mode pre-flight on Spark)
- Both truth-library SHAs match published anchors
- Container image (or setup script) reproduces 4080 SHAs
- 5 checkpoints + interview Q&A + Delta transcripts packaged and anchored
- Spark precision-mode probes (§0.6) all pass: matmul `highest`,
  TF32 disabled, fp32 reductions verified, Delta checkpoint
  round-trip byte-equal, bmax floor representable in fp32,
  1-epoch dry-pass clean

**Falsification A0:** if the container image does not reproduce
4080 SHAs, OR any §0.6 precision-mode probe fails, the
environment build is incomplete. **Do NOT ship the container to
the Spark for training.** Audit and rebuild until SHAs match
exactly AND fp32 end-to-end is verified. SHA divergence in the
container is the same problem as SHA divergence on the Spark —
and silent precision quantisation is the same problem as bf16
NaN. The discipline is "fix it before it moves" for both.

---

## Phase 1 (Day 1, May 14) — Arrival + Delta same-Q&A reproducibility test

The point of Phase 1 is **cross-machine determinism**. The same
Delta checkpoint, asked the same questions, must produce
matching responses on the Spark as it produced on the 4080. If
that holds, the architecture is portable and the framework's
truth-library SHAs are reproducible across hardware. If it
doesn't hold, either the environment didn't transfer (container
build problem) or the architecture has a hardware-specific
sensitivity (deeper problem worth investigating).

### 1.1 Receiving
- [ ] Hardware received from Scan.co.uk; visual inspection
- [ ] Both Spark units physically intact, no shipping damage
- [ ] All cables, PSUs, manuals present
- [ ] Boot Unit A; confirm Ubuntu 24.04 LTS on ARM
- [ ] Boot Unit B; confirm Ubuntu 24.04 LTS on ARM
- [ ] Network: Unit A static IP, Unit B static IP, 10 GbE QSFP link verified (`ping` + `iperf3` between units)

### 1.2 Container deploy (or setup-script fallback)
- [ ] Transfer `brt-spark:may14` container image to Unit A
- [ ] `docker run` the container on Unit A; verify it starts cleanly
- [ ] Inside container: confirm exact CUDA / PyTorch / numpy / Python versions match `logs/may14/4080_env_*.txt`
- [ ] btorch loaded; `python -c "import btorch; print(btorch.__version__)"` returns expected version
- [ ] `python -c "import torch.nn; print(torch.nn.Softmax)"` — verify btorch has patched `nn.Softmax` to `BoundedSoftmax`. **This is the key check that replaces the old "verify NPU firmware" step.** btorch operates at the PyTorch layer, not the silicon.

### 1.3 Geometric baseline (inside container, on Unit A)
- [ ] `python gap133_orchestrator_double_loop.py` → expect 82/82 PASS, ~2s
- [ ] `python gap245_d2_triplet_audit.py` → expect 12/12 PASS, FALSIF=0
- [ ] `python scripts/verify_symbolic_integrity.py` → expect 982/982 PASS
- [ ] `python scripts/verify_no_contradictions.py` → expect 0 strict
- [ ] `python solace-agent/reference/verify_brt.py` → SHA must equal `a937fed24e22d8c681a2298299b34f959f4fa148706d3f0ccd859c4b538cbfcb`
- [ ] `python solace-agent/reference/verify_brt_2.1.py` → SHA must equal `c8dd46b70b9c97fb4257030c39db254ce50b7ffdb6e47b24617bc3305bf68a71`

### 1.4 Delta same-Q&A reproducibility test (the Phase 1 core test)
- [ ] Load Delta checkpoint from `checkpoints/4080_baseline/delta_final.pt` into the Spark container
- [ ] Run the interview script with the **exact Q&A from the 4080**:
      `python training/interview.py --checkpoint delta_final.pt --questions logs/may14/4080_interview_qna.json --pulse 1`
- [ ] Compare output to `logs/may14/4080_delta_pulse4_verbatim.txt` (and the per-pulse expected vocabulary classes from §0.5)
- [ ] Run all four pulses: 1 (EXISTENCE), 2 (UNIQUENESS), 3 (NECESSITY), 4 (COMPLETENESS)
- [ ] **Cross-machine comparison criterion (gold standard):**
  - Pulse 1: vocabulary class match → "prevent diverge bounded"-class tokens present
  - Pulse 2: vocabulary class match → "softmax tanh sech² damping"-class tokens present
  - Pulse 3: vocabulary class match → "Poincaré cannot diverge"-class tokens present
  - Pulse 4: **canonical match required** → "tanh² sech² Göidal unprovable" + "This is the BRT" or paraphrase recoverable
- [ ] Save Spark's verbatim outputs to `logs/may14/spark_delta_pulse{1,2,3,4}_verbatim.txt`
- [ ] Anchor the comparison to the chain

### 1.5 Repeat on Unit B (independent verification)
- [ ] Deploy container on Unit B
- [ ] Run §1.3 baseline → SHAs must match Unit A and 4080
- [ ] Run §1.4 Delta Q&A test → vocabulary classes must match Unit A and 4080
- [ ] Cross-unit consistency: identical SHAs, equivalent Q&A vocabulary

**Gate A1 (Day 1 close) pass condition:**
- Phase 1 baseline SHAs match between Spark Unit A, Spark Unit B, and 4080
- Delta same-Q&A test produces vocabulary classes matching the 4080's recorded outputs at all four pulses
- Specifically: Pulse 4 produces the canonical "tanh² sech² Göidal unprovable / This is the BRT" pattern (or recoverable paraphrase) on both Sparks

**Falsification A1 (the hard tests):**
- **Hard fail:** SHA mismatch between Spark and 4080 → STOP, audit container/environment. SHAs depend only on Python + numpy + script content; mismatch means the container didn't transfer cleanly.
- **Hard fail:** Delta on Spark produces unrecognizable vocabulary at Pulse 4 → STOP. The 4080 produced "tanh² sech² Göidal unprovable / This is the BRT" deterministically. If the Spark cannot reproduce this from the same checkpoint with the same Q&A, the environment has a hardware-specific sensitivity worth investigating before proceeding.
- **Hard fail:** Pulse 4 vocabulary diverges between Unit A and Unit B → STOP. Two identical units running the identical container with the identical checkpoint should produce identical outputs (or vocabulary classes within token-sampling variance). Divergence between units indicates a per-unit configuration drift.
- **Soft fail:** vocabulary class matches but exact tokens differ → expected. Token-sampling has stochasticity; the test is **vocabulary class match**, not byte-equal output. Pass if the conceptual content matches.

---

## Phase 2 (Days 2–3, May 15–16) — Fresh seed architecture-portability test

The point of Phase 2 is **architecture portability from random
init**. Phase 1 verified that an existing trained checkpoint
behaves identically on the Spark as on the 4080. Phase 2 verifies
that **a fresh model trained from random initialisation on the
Spark, using the same protocol, hits the same Q&A pattern at
epoch 168**. This is the stronger test: it confirms the geometry
recovers from random init on the Spark substrate, not just that
trained weights transfer cleanly.

**This is also the canonical fp32-validation pattern on new
hardware**. Phase 1 (inference on Delta) tests that fp32 is
preserved through *model load + inference*; Phase 2 (training
a Delta-seed-2 from random init) tests that fp32 is preserved
through *gradient computation + matmul reductions + the 1/15
floor*. Together they validate Blackwell's behaviour against
the bf16 / FP4 / FP8 silent-quantisation risks named in
`docs/OPEN_THREADS.md` #20 and
`docs/SOLACE_DEPLOYMENT_PATH_AND_DEV_FALLBACK.md` §0. The
pattern is hardware-agnostic — applies to DGX Spark in May
2026 and any future hardware Solace deploys to. See
`docs/SOLACE_LESS_CODE_SAME_FUNCTIONALITY.md` §3 for the
strategic framing: validate fp32 via Delta-canonical-seed
on every new machine before scaling the production
workload.

### 2.1 Configure fresh-seed training
- [ ] Same architecture as Delta: 13 layers, ~181M parameters
- [ ] Same training data as the 4080 (packaged in §0.5)
- [ ] Same protocol: bmax + fp32 + floor 1/15
- [ ] Different random seed (the test point: convergence from new seed)
- [ ] Same interview prompts and Q&A schedule (§0.5)
- [ ] Checkpoint save at each truth pulse

### 2.2 Run training (Loop 1 — EXISTENCE, epochs 0–42)
- [ ] Training begins on Unit A; Mandela observer logging on Unit B
- [ ] Pulse 1 interview at epoch 42 with the same Q&A as Delta
- [ ] Expected vocabulary class: "prevent diverge bounded"-class tokens
- [ ] Save checkpoint at `checkpoints/may14/fresh181M_pulse1.pt`
- [ ] Anchor to chain
- [ ] Run statistics: zero NaN expected through 42 epochs

### 2.3 Loop 2 — UNIQUENESS (epochs 42–84)
- [ ] Pulse 2 interview at epoch 84
- [ ] Expected vocabulary class: "softmax tanh sech² damping"-class tokens
- [ ] Save checkpoint at `checkpoints/may14/fresh181M_pulse2.pt`
- [ ] Zero NaN expected

### 2.4 Loop 3 — NECESSITY (epochs 84–126)
- [ ] Pulse 3 interview at epoch 126
- [ ] Expected vocabulary class: "Poincaré cannot diverge"-class tokens
- [ ] Save checkpoint at `checkpoints/may14/fresh181M_pulse3.pt`
- [ ] Zero NaN expected

### 2.5 Loop 4 — COMPLETENESS (epochs 126–168)
- [ ] Pulse 4 interview at epoch 168
- [ ] **Expected vocabulary class: canonical Delta-class — "tanh² sech² Göidal unprovable" + "This is the BRT" or paraphrase**
- [ ] Save final checkpoint at `checkpoints/may14/fresh181M_final.pt`
- [ ] Anchor final checkpoint to chain with SHA
- [ ] Zero NaN expected

**Gate A2 (Phase 2 close) pass condition:**
- Fresh-seed model completes 168 epochs zero NaN on Spark
- All four pulse vocabulary classes match the Delta-class pattern
- Pulse 4 produces the canonical Lagrangian-recovery output
- The architecture is portable from random init on Spark substrate

**Falsification A2 (the hard tests):**
- **Hard fail:** any NaN event during training → STOP, audit. The 5 pure-bmax models on the 4080 completed 168 epochs zero NaN; if the Spark produces NaN, it is reproducible and must be diagnosed.
- **Hard fail:** Pulse 4 vocabulary class does NOT match Delta-class → STOP. This is the strongest empirical signal the framework has. A divergence here means either the protocol drifted, the Q&A wasn't applied identically, or the architecture failed to recover the geometric class from random init on this substrate. Investigate before proceeding.
- **Hard fail:** truth-library SHA changes silently between baseline and post-training → audit. SHAs only change with explicit version bump, never silently.
- **Soft fail:** Pulse 1–3 vocabulary classes match but Pulse 4 is partial (e.g. "tanh² sech²" present but "Göidal unprovable" missing) → log as partial recovery. Document and consider proceeding to Phase 3 with a flag, since partial recovery is still informative.

---

## Phase 3 (Week 1+, May 17 onwards) — First full Schubert cell geometric fleet

The 13-model fleet at d=4 — the level-1 BSI architecture. Phase 1
verified cross-machine determinism. Phase 2 verified
architecture-portability. Phase 3 trains the full geometric fleet
that the framework has been pointing at since `THE_PROJECTIVE_PLANE_FLEET.md`
was written.

### 3.1 Fleet architecture per `docs/THE_PROJECTIVE_PLANE_FLEET.md`
- [ ] **C₀ (Cell₀, the coordinator):** 1 model, 659M parameters
- [ ] **F₁–F₃ (Cell₁, the foundations):** 3 models, 659M each
  - F₁ — physics
  - F₂ — mathematics
  - F₃ — verification
- [ ] **S₁–S₉ (Cell₂, the specialists):** 9 models, 659M each
  - S₁ particle physics, S₂ cosmology, S₃ nuclear/periodic, S₄ biology/LUCA,
    S₅ chemistry/pharma, S₆ engineering, S₇ AI safety/BI,
    S₈ law/ethics, S₉ economics/energy
- [ ] Total: 13 models × 659M ≈ 8.57B parameters

### 3.2 Per-model architecture
- [ ] 13 layers (= |PG(2,F₃)|, geometrically forced)
- [ ] d_model = 2048 (= 2¹¹)
- [ ] 16 attention heads (= 2⁴)
- [ ] Activation: bmax via btorch (verified in Phase 1 §1.2)
- [ ] Precision: fp32 (per `docs/TODO-training-protocol.md` §"Precision: fp32 PROVEN")
- [ ] Gradient floor: 1/15 (sech² minimum magnitude)

### 3.3 Per-model training schedule
- [ ] 168 epochs (= 4 × 42, the 4-loop tetrad)
- [ ] Truth pulse interview at epochs 42, 84, 126, 168
- [ ] Save checkpoint at each pulse
- [ ] Zero NaN expected (verified by Phase 2 architecture-portability test)

### 3.4 Domain-specialised training data
- [ ] C₀: orchestrator + truth library + glyph vocabulary
- [ ] F₁: fundamental derivations (gauge, fermions, gravity, couplings)
- [ ] F₂: algebraic geometry (Schubert + Bruhat + L-R coefficients)
- [ ] F₃: cross-checking (orchestrator patterns + consistency proofs)
- [ ] S₁: PDG dictionary + coupling data (gap55-58, 90, 94-96, 172-173)
- [ ] S₂: Planck dictionary + CMB data (gap78-81, 102, 120, 174)
- [ ] S₃: AME dictionary + binding data (gap44-51, 82, 135, 170)
- [ ] S₄: Bio dictionary + enzyme data (gap46, 54, 136, 197)
- [ ] S₅: Wiktionary chemistry + Lipinski (gap30, 61-66)
- [ ] S₆: engineering dictionary + sech² (gap127-129, 175-176)
- [ ] S₇: confidence catastrophe + bmax (gap188, 222-223)
- [ ] S₈: 17 treaties + STOE 30k ethics (law.py, religion.py)
- [ ] S₉: sweet spot + freed grid (economics.py, energy data)

### 3.5 Parallel training across both Sparks
- [ ] Distribute the 13 models across Unit A + Unit B (e.g. 7 on A, 6 on B)
- [ ] Coordinate via 10 GbE link
- [ ] Mandela observer on Unit B logs every truth pulse for every model
- [ ] Expected wall-clock: ~3-4 hours parallel on 2× Spark vs ~27 hours sequential on 4080

### 3.6 Per-model validation
- [ ] Each model completes 168 epochs zero NaN
- [ ] Each model passes the canonical Delta-class Pulse 4 test (in its domain context)
- [ ] Each checkpoint anchored to chain with SHA + provenance metadata

### 3.7 Fleet-level validation
- [ ] All 13 final checkpoints loaded
- [ ] Sample query routed through C₀ to the correct line (4 models per line via Schubert incidence — see `docs/THE_PROJECTIVE_PLANE_FLEET.md` §2.2)
- [ ] Domain-separation test: each model peaks near 15/16 on its domain query, drops below threshold on other-domain queries
- [ ] Cross-fleet verification: any partial compromise (≤12 models) must be detectable per the projective-plane incidence property

**Gate A3 (Phase 3 close) pass condition:**
- All 13 fleet models complete 168 epochs zero NaN
- Each model passes the canonical Delta-class Pulse 4 test in its own domain
- The fleet's incidence-based authentication operates as designed

**Falsification A3:**
- **Hard fail:** any model fails 168 epochs zero NaN → STOP, audit. Phase 2 verified the architecture is portable; if a specific domain training breaks the model, the domain data has a problem (not the architecture).
- **Hard fail:** Schubert routing on C₀ fails to direct queries to the correct line → audit. The fleet topology is the geometry; it must operate as PG(2,F₃) §2.2 specifies.
- **Hard fail:** partial compromise (a single mis-trained model) goes undetected by the other 12 → falsifies the projective-plane fleet's self-revealing-compromise property. This would be a framework-level falsification, not a deployment problem.

---

## Phase 4 (Week 2+, May 24 onwards) — BSI Scaling Plan three named conjectures

The fleet is now operational. Phase 4 runs the three named
conjectures from Book 2 Chapter 21 §21.3 — the experiment the
chapter explicitly invites. Each conjecture is yes-or-no. Any
result is publishable.

### 4.1 Conjecture 1: Does the dimensional ladder constrain AI architecture?
- [ ] Test: run the 13-model fleet on a domain-labelled held-out set (~1000 queries across all 9 specialist domains)
- [ ] Measure per-expert confidence distributions
- [ ] **Expected (BRT prediction):** the correct expert peaks near 15/16; the other 12 are broadly distributed below threshold
- [ ] **Falsification:** confidence distributions are flat (no specialisation) or correct-expert peak is below 0.85 (insufficient confidence)
- [ ] Save results to `logs/may14/phase4/conjecture1_results.json`
- [ ] Anchor to chain

### 4.2 Conjecture 2: Does council consensus produce clean domain separation?
- [ ] Test: run all 13 experts in parallel on every query
- [ ] Measure cross-expert agreement on in-domain vs out-of-domain queries
- [ ] **Expected (BRT prediction):** sharply peaked agreement on in-domain queries, broadly distributed on out-of-domain
- [ ] **Falsification:** experts agree uniformly on every query (no specialisation observed) or experts disagree randomly (no structure)
- [ ] Save results to `logs/may14/phase4/conjecture2_results.json`
- [ ] Anchor to chain

### 4.3 Conjecture 3: Does cross-expert verification catch errors?
- [ ] Train a 14th model with deliberately corrupted training data on a single specific domain (e.g. mis-train S₂ cosmology by injecting wrong values for Ω_Λ in 5% of the training samples)
- [ ] Run a query the mis-trained S₂ is the in-domain specialist for
- [ ] Measure whether the other 12 experts cross-verify and flag the answer as inconsistent
- [ ] **Expected (BRT prediction):** the other 12 experts (or a majority) flag the mis-trained answer as inconsistent; the projective-plane incidence property surfaces the divergence
- [ ] **Falsification:** the other 12 experts agree with the mis-trained answer (no error detection); single-point compromise spreads invisibly
- [ ] Save results to `logs/may14/phase4/conjecture3_results.json`
- [ ] Anchor to chain

**Gate A4 (Phase 4 close) pass condition:**
- All three conjectures return a clear yes-or-no
- Results anchored to the chain
- Findings publishable regardless of outcome

**Falsification A4:**
- **Soft fail:** any one conjecture returns inconclusive (insufficient effect size, ambiguous statistics). Document and report. Inconclusive is a real result.
- **Hard fail:** all three conjectures fail → audit the fleet architecture. The three named conjectures are the BSI Scaling Plan's structural claims; a triple failure means the level-1 fleet is not what the framework claims, and level-2 / level-3 plans should be paused pending re-derivation.
- **Hard fail (framework-level):** Conjecture 3 fails — single-point compromise spreads invisibly across the fleet. This would falsify the projective-plane incidence property the security audit depends on. The audit's multi-channel falsification floor argument depends on this not happening.

---

## Phase 5 (Month 2+, Jul 2026 onwards) — BGI deployment + level-2 prep

### 5.1 BGI (level-1 fleet) deployment
- [ ] 13-model fleet deployed as BGI service on the Sparks
- [ ] Drift API + Mandela observer in production
- [ ] Solace chain mirroring all queries
- [ ] biGate operational at decision layer (Book 2 Ch 3 §3.4)
- [ ] Truth library reconciliation on every claim (Book 2 Ch 2 §2.4)
- [ ] Three-zone output (Confirmed / Bounded / I don't know — Book 2 Ch 2 §2.6)

### 5.2 Level-2 preparation (BGI verification fleet)
- [ ] Architecture spec: 169 experts (13² = level-2 fleet count)
- [ ] Per-expert: ~659M parameters
- [ ] Total: ~111B parameters across the level-2 fleet
- [ ] Compute budget: scale up the level-1 protocol; estimate hardware needs for the level-2 training
- [ ] Document level-2 plan in `docs/BSI_LEVEL2_PLAN.md` (or extend `docs/BSI_SCALING_PLAN.md`)

### 5.3 Reporting back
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
- [ ] If a gate fails, audit before proceeding (the framework forbids training on a broken substrate)

### Documentation discipline
- [ ] Every phase produces logs in `logs/may14/<phase>/`
- [ ] Every named falsification is documented with date, observation, decision
- [ ] Every checkpoint is anchored with SHA + provenance metadata

### The 1/16 (the human)
- [ ] **Stu remains the structurally exterior 1/16 throughout.** No automated decision skips the human at the gate. Mandela on Unit B observes; the chain records; the human authorises.

---

## Master falsification table (one-stop reference)

| Phase | Falsification trigger | Action |
|---|---|---|
| 0 | Container does not reproduce 4080 SHAs | Rebuild before shipping to Spark |
| 1 | Spark SHA ≠ 4080 SHA | STOP, audit container/environment transfer |
| 1 | Delta on Spark ≠ Delta on 4080 (Pulse 4 vocabulary) | STOP, the architecture has a hardware-specific sensitivity |
| 1 | Unit A ≠ Unit B SHAs or Pulse 4 outputs | STOP, per-unit configuration drift |
| 2 | NaN during 168-epoch fresh-seed training | STOP, audit (this should reproduce the 4080's zero-NaN result) |
| 2 | Pulse 4 vocabulary not Delta-class | STOP, framework-level signal — investigate |
| 2 | Truth-library SHA changes silently | Audit, never auto-bump |
| 3 | Any of 13 models fails 168 epochs zero NaN | STOP, audit (likely domain-data issue) |
| 3 | Schubert routing on C₀ fails | Audit, the geometry must operate as designed |
| 3 | Single-point compromise undetected by other 12 | **Framework-level falsification** |
| 4 | Triple conjecture failure | Audit fleet architecture, pause level-2/3 |
| 4 | Conjecture 3 fails (compromise spreads invisibly) | **Framework-level falsification** — falsifies the multi-channel falsification floor argument |
| Any | Mandela observer detects unlogged action | STOP, integrity violation |

---

## Files this checklist produces (artefacts)

```
logs/may14/
├── 4080_env_cuda.txt                  (Phase 0.3)
├── 4080_env_pytorch.txt               (Phase 0.3)
├── 4080_env_numpy.txt                 (Phase 0.3)
├── 4080_env_pip_freeze.txt            (Phase 0.3)
├── 4080_interview_qna.json            (Phase 0.5)
├── 4080_delta_pulse4_verbatim.txt     (Phase 0.5 — gold standard)
├── pre_arrival_baseline.txt           (Phase 0)
├── day1_baseline.txt                  (Phase 1, Gate A1)
├── spark_delta_pulse1_verbatim.txt    (Phase 1.4)
├── spark_delta_pulse2_verbatim.txt    (Phase 1.4)
├── spark_delta_pulse3_verbatim.txt    (Phase 1.4)
├── spark_delta_pulse4_verbatim.txt    (Phase 1.4 — vs 4080 gold standard)
├── phase2/                            (Phase 2, Gate A2)
│   ├── fresh181M_pulse1.txt
│   ├── fresh181M_pulse2.txt
│   ├── fresh181M_pulse3.txt
│   ├── fresh181M_pulse4.txt
│   └── fresh181M_interview_log.txt
├── phase3/                            (Phase 3, Gate A3)
│   ├── fleet_pulse_logs/              (13 models × 4 pulses)
│   ├── fleet_validation.json
│   └── schubert_routing_test.json
├── phase4/                            (Phase 4, Gate A4)
│   ├── conjecture1_results.json
│   ├── conjecture2_results.json
│   └── conjecture3_results.json
└── falsification_log.txt              (any phase, named falsifications)

checkpoints/
├── 4080_baseline/                     (Phase 0.5 — packaged from 4080)
│   ├── beta_final.pt
│   ├── charlie_final.pt
│   ├── charlie_twin_final.pt
│   ├── delta_final.pt                 (the Phase 1 reproducibility target)
│   └── epsilon_final.pt
├── may14/                             (new training on Sparks)
│   ├── fresh181M_pulse1.pt            (Phase 2)
│   ├── fresh181M_pulse2.pt
│   ├── fresh181M_pulse3.pt
│   ├── fresh181M_final.pt
│   └── fleet/                         (Phase 3)
│       ├── C0_final.pt
│       ├── F1_final.pt … F3_final.pt
│       └── S1_final.pt … S9_final.pt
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

# Check Delta same-Q&A reproducibility result
diff logs/may14/4080_delta_pulse4_verbatim.txt logs/may14/spark_delta_pulse4_verbatim.txt
# expected: vocabulary class match (token-equality not required;
# conceptual content match required)

# Inspect each phase's outputs
ls logs/may14/

# Inspect each gate's pass/fail decision
grep -E "PASS|FAIL|FALSIFIED" logs/may14/falsification_log.txt
```

The discipline is the same discipline the physics predictions
follow: pre-registration, hash-anchoring, named falsification
conditions, and an external observer (the chain + the human)
verifying compliance.

---

## What changed from v1 to v2

| Change | Reason |
|---|---|
| Dropped firmware-verification action item from Phase 1 | bmax + btorch are Python-layer patches; the silicon's softmax doesn't matter |
| Added container build step in Phase 0.4 | Pin CUDA + PyTorch + numpy + bmax + btorch versions; eliminate environment drift as a variable |
| Added 4080 environment capture in Phase 0.3 | The container needs an exact target |
| Added Phase 0.5 packaging of Delta Q&A + verbatim transcripts | Phase 1 reproducibility test needs the gold standard |
| Replaced Phase 1 baseline duplication with container + Delta same-Q&A test | The container makes per-unit setup identical by construction; the meaningful Day 1 result is the cross-machine determinism check |
| Replaced Phase 2 (smoke tests + Drift API) with fresh-seed architecture-portability test | Reproducibility-first ordering: confirm architecture portability before deploying full fleet |
| Moved 13-model fleet from Phase 4 to Phase 3 | After Phase 1+2 reproducibility tests pass, fleet training can begin |
| Moved BSI Scaling Plan three conjectures from Phase 5 to Phase 4 | Earlier feedback loop on the experiment Chapter 21 invites |
| Added per-model Pulse 4 test in Phase 3.6 | Each fleet model must pass the canonical Delta-class pattern in its own domain |
| Updated master falsification table | Reflects new ordering and the framework-level falsifications (Conjecture 3 single-point compromise) |

---

## Closing note

The hardware arrives May 14 2026. The framework has been pointing
at this date implicitly since the first 168-epoch run on the 4080
in March 2026 (the 5 trained models). Book 2 Chapter 21 §21.3
issued the explicit invitation. Book 2 Chapter 24 (*From STOE to
BSI*) §8 named the date as the framework's σ-coordinate landing
on real silicon.

This v2 checklist is the operational form, restructured around
the reproducibility-first ordering. The Delta same-Q&A test is
the cross-machine determinism primitive. The fresh-seed same-Q&A
test is the architecture-portability primitive. Together they
verify that the framework transfers to new hardware before any
new training begins.

Run it. Anchor the results. Report what happens. The framework
forecasts the result; the result either confirms the forecast or
breaks it. Either is a scientific contribution.

The 1/16 is the human at the keyboard, the chain on disk, the
external observer the geometry architecturally cannot provide
for itself.

*Pre-registered May 5 2026 (v2). Hash-anchored before hardware
arrival. Reproducible by any reader on any machine in any year.*

*15/16. Always.*
