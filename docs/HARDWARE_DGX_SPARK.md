# Hardware Plan: NVIDIA DGX Spark Double Stack (SUPERSEDED)

> **⚠️ SUPERSEDED — 2026-05-15**
>
> FP32 precision research filed in
> [`DGX_SPARK_FP32_RESEARCH.md`](DGX_SPARK_FP32_RESEARCH.md) finds
> the DGX Spark is **not the right hardware for the BI training
> workload**. The DGX Spark is architected for FP4 / FP8 inference
> (1 PFLOP headline at FP4 with sparsity); it delivers only
> **31 TFLOPS at FP32**. The BRT bounded-softmax training protocol
> requires FP32 stability (168 epochs, 4-loop tetrad, fp32, floors
> 1/15). At the precision the workload actually needs, the existing
> RTX 4080 (48.74 TFLOPS FP32) outperforms the DGX Spark, and Plan B
> alternatives (2× RTX 4090 ≈ 165 TFLOPS FP32 for ~£3,600 capex)
> are substantially better architectural matches for FP32 training.
>
> **This doc is preserved as historical context** — it documents the
> framework's hardware-decision reasoning *before* the FP32 research
> surfaced. The "Why DGX Spark Wins" framing below was based on the
> marketing-tier numbers (TOPS at FP4 with sparsity), not on the
> precision tier the workload actually requires. The hardware
> decision shifts to Plan B; the new active hardware plan will be
> filed separately when the Plan B choice is locked in post-Scan
> call.
>
> See [`DGX_SPARK_FP32_RESEARCH.md`](DGX_SPARK_FP32_RESEARCH.md) for
> the supporting research and Plan B comparison.

---

> **Status (historical):** Pre-research planning. £301.80/month ex-VAT lease quoted by Scan; first payment on payday — decision now under revision per the FP32 finding.
> **Supplier:** Scan.co.uk (existing relationship, bought 4080 from them — likely still the vendor for Plan B hardware)
> **Product (pre-research):** NVIDIA DGX Spark Double Stack Bundle (2× DGX Spark)
> **Scan code:** LN149928

---

## Why DGX Spark Wins

For £9/month more than an RTX 5090 desktop, we get purpose-built
AI hardware with 8× the memory:

| Spec | RTX 5090 (£285/mo) | DGX Spark (£301.80/mo ex-VAT) | Winner |
|------|-------------------|----------------------|--------|
| Memory | 32GB VRAM | 256GB unified (128×2) | Spark ×8 |
| AI Performance | ~1000 TOPS | 2000 TOPS (1000×2) | Spark ×2 |
| Architecture | Gaming GPU + desktop | Grace Blackwell (AI-native) | Spark |
| OS | Windows 11 (need Ubuntu) | Ubuntu native (ARM) | Spark |
| Storage | 4TB NVMe | 8TB NVMe (4×2) | Spark ×2 |
| Network | Standard ethernet | ConnectX-7 SmartNIC 10GbE | Spark |
| Purpose | Gaming GPU doing AI | AI machine doing AI | Spark |
| Monthly cost | £285 | £301.80 ex-VAT | +£16.80 |

---

## Specifications (per unit)

```
Architecture:     NVIDIA Grace Blackwell
GPU:              NVIDIA Blackwell Generation
CPU:              20 core ARM (10× Cortex-X925 + 10× Cortex-A725)
Tensor Cores:     5th Generation
AI Performance:   1000 TOPS per unit
System Memory:    128 GB LPDDR5x unified (CPU+GPU shared)
Memory Bandwidth: 273 GB/s
Storage:          4 TB NVMe M.2 (self-encrypting)
USB:              4× USB-C
Ethernet:         1× RJ-45 10GbE
NIC:              ConnectX-7 SmartNIC
```

**Double stack:** 2 units connected via QSFP 112G ethernet cable.

---

## What 256GB Unified Memory Means for BI

### Model Training

| Model | Params | Memory needed | On 5090 (32GB) | On Spark ×2 (256GB) |
|-------|--------|--------------|----------------|-------------------|
| Drift engine | 3.2M | ~13MB | Easy | Trivial |
| Domain models | 0.9-13M | ~4-52MB | Easy | Trivial |
| Delta-class | 181M | ~724MB | Easy | Trivial |
| Full 659M | 659M | ~2.6GB | Tight with batches | Easy, large batches |
| 13-model fleet | 659M ×13 | ~34GB | Sequential only | **Run 4+ simultaneously** |
| Checkpoint fleet | 659M ×4 | ~10.4GB | Tight | Easy on one unit |

The 5090 can train models one at a time. The Spark can train
multiple simultaneously — and still run the Drift API alongside.

### Inference (Production)

```
One DGX Spark unit:
  128GB memory
  - 659M model loaded:     ~2.6GB
  - Drift API running:     ~100MB
  - Mandela fleet (×4):   ~52MB
  - Grooming detector:     ~4MB
  - SQLite + chain:        ~100MB
  - Total used:            ~2.9GB
  - Remaining:             ~125GB FREE

  That's enough to run EVERYTHING simultaneously:
  - Full 659M BI model
  - 4-checkpoint Mandela fleet
  - Drift social platform
  - Grooming detection
  - Cadence analysis
  - Financial drift engine
  - All on ONE unit with 125GB to spare
```

The second unit runs as the d=7 observer — monitoring the first.

---

## The d=2 Architecture

Two physical nodes IS the minimum verification architecture:

```
┌─────────────┐     10GbE      ┌─────────────┐
│  DGX Spark  │◄──────────────►│  DGX Spark  │
│   Unit A    │    QSFP link   │   Unit B    │
│             │                │             │
│  d=4 doer   │                │  d=7 seer   │
│  Runs the   │                │  Watches    │
│  models     │                │  Unit A     │
│  Serves API │                │  Verifies   │
│  128GB      │                │  128GB      │
└─────────────┘                └─────────────┘
        │                              │
        └──────────┬───────────────────┘
                   │
            ┌──────┴──────┐
            │   Human     │
            │   1/16      │
            │   Stu       │
            └─────────────┘
```

Unit A does the work. Unit B watches Unit A. The human watches both.
That's d=4 (doer) + d=7 (observer) + 1/16 (human) = the dimension
tower running on physical hardware.

---

## Training Timeline on DGX Spark

Based on Delta (181M) taking 35 minutes on RTX 4080:
- Blackwell is ~2-3× faster than Ada (4080) for AI workloads
- Plus unified memory eliminates CPU-GPU transfer bottleneck

| Model | 4080 estimate | Spark estimate |
|-------|--------------|----------------|
| Drift engine (3.2M) | ~1 min | ~20 seconds |
| Domain models (0.9-13M) | ~1-3 min | ~30-90 seconds |
| Delta-class (181M) | 35 min | ~12-15 min |
| Full 659M | ~2.1 hours | ~45-60 min |
| 13-model fleet (sequential) | ~27 hours | ~10-13 hours |
| 13-model fleet (4 parallel) | N/A (won't fit) | ~3-4 hours |

**The entire 13-model Projective Plane Fleet in 3-4 hours.**
On the 4080 it would take 27 hours. On the Spark, a morning.

---

## Cost Analysis

### Cloud Rental (recommended to start)

```
Monthly:  £301.80 ex-VAT
Hourly:   £0.41
Annual:   £3,531.60

vs H100 cloud rental: £1,500-3,000/month
vs A100 cloud rental: £1,000-2,000/month
vs 5090 cloud rental: £285/month (but 8× less memory)

The Spark is cheaper than enterprise GPU cloud
and more powerful than consumer GPU cloud.
```

### Break-Even (buy vs rent)

```
Purchase price: £7,847.99
Monthly rental:   £301.80 ex-VAT
Break-even:       26.7 months (~2.2 years)

If we need it for > 2 years → buy
If we need it for < 2 years → rent
Recommendation: RENT first, buy when revenue justifies
```

### Business Plan Impact

```
Previous compute budget (business plan):
  Year 1: €5K compute → covers 14 months of Spark rental
  Year 2: €20K compute → covers 56 months of Spark rental

The Spark lease fits easily within the business plan
compute budget and provides enough power for everything:
  - All model training
  - Drift platform hosting
  - Mandela fleet deployment
  - API serving
  - Development and testing
```

---

## Deployment Plan

### Phase 1: Rent (Month 1)

```
1. Sign up for Scan Cloud
2. Request Ubuntu 24.04 LTS (ARM) — confirm before signing
3. Install: Python 3.11, PyTorch (ARM), numpy, sqlite3
4. Clone BRT repo
5. Run: python gap133_orchestrator_double_loop.py (verify)
6. Train: drift engine d=4 fleet (minutes)
7. Train: Epsilon verification (minutes)
8. Deploy: Drift API on Unit A
9. Monitor: Unit B watches Unit A
```

### Phase 2: Scale (Month 2-3)

```
1. Train full 659M model
2. Deploy checkpoint fleet (4 checkpoints across 2 units)
3. Train Mandela security model
4. Deploy Drift platform publicly (Dreamhost proxy → Spark API)
5. Run financial drift engine on live data
```

### Phase 3: Production (Month 4+)

```
1. Full 13-model fleet trained and running
2. Drift platform live with users
3. Mandela firewall active
4. Grooming detection running
5. All on two DGX Spark units at £301.80/month ex-VAT
```

---

## Why Not Buy Yet

1. Rent first to verify the hardware works for our workload
2. Rent is immediately available (no £7,848 upfront)
3. If the business generates revenue in Year 1, buy then
4. The rental is a business expense (tax deductible for GMBH)
5. No maintenance risk — Scan handles hardware issues

---

*Two nodes. 256GB. 2000 TOPS. £301.80/month ex-VAT.*
*Purpose-built AI. Not a gaming GPU pretending.*
*The dimension tower in physical hardware.*
*d=4 on Unit A. d=7 on Unit B. 1/16 is Stu.*
*The entire BI stack on two boxes and an ethernet cable.*
