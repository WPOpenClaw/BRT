# Chapter 15 — Solar RAID

> **Status:** MIXED. DERIVED for the power-budget arithmetic (board-level draws measured against AMD's published spec, NREL insolation data per latitude) and the d=4 / d=11 dimensional-isolation argument that makes the cloud a lower-dimensional observer. EXPLORATORY for the deployment-cost projections and the equatorial market sizing — those are engineering forecasts, not derived constants. The technical claims are anchored in `docs/SOLAR_POWERED_BOUNDED_AI.md`, `docs/THE_FREED_GRID_PAPER.md`, and the Chapter 4 dimensional authority structure.

> *The brain runs on sunlight.
> The cloud is the filing cabinet.*

## Abstract

A datacenter draws hundreds of watts per GPU, runs on a grid that is itself under strain, and locates a country's cognitive infrastructure inside a jurisdiction it does not control. The bounded fix is to invert the default: sunlight primary, grid backup, cloud cold storage only. Solar RAID is the power-layer redundancy architecture for a 13-board AMD XDNA fleet — four named levels (0 / 1 / 3 / 3+fleet), per-compute-board A-bank + B-bank panel failover, and a cloud that is the filing cabinet rather than the engine. The architecture is fully viable today between 0–30°N where the 2.7 billion underserved learners live, and it inherits the same d=11 dimensional isolation that prevents SQL injection in biWall: the cloud sees only what the fleet explicitly chooses to send. This chapter walks through the actual power numbers, the four RAID levels, the cost ladder from £300 (BiPi classroom) to £13,000 (government node), and the prior-art distinction against existing panel-level redundancy patents.

---

## §15.1  The Datacenter Problem

A modern AI inference workload runs in a datacenter. A
datacenter draws 300 to 700 watts per GPU, cooled by
industrial HVAC, backed up by diesel generators, connected
to a power grid that is itself under strain. The typical AI
inference bill for a small-business GPU instance is £500 to
£2,000 per month. The typical end-user who benefits from the
inference pays for it indirectly, through the subscription
layer, the advertising layer, the grant layer, or the
state-tax layer.

This works in wealthy countries with reliable grids. It does
not work in the places where 2.7 billion of the world's
underserved learners live (Chapter 11). It does not work on
a mountain after a landslide. It does not work during a
blackout. It does not work in a refugee camp. It does not
work on a fishing boat in the Pacific. It does not work in
the places where bounded AI would have the largest impact
per dollar spent.

It also does not work as a sovereignty model. A country that
runs its AI on someone else's cloud has outsourced a
significant fraction of its cognitive infrastructure to a
jurisdiction it does not control. A hospital that runs its
clinical AI on a third-party API has outsourced clinical
decision support to a vendor. A school district that runs
its tutoring platform on a subscription has given a for-
profit company access to children's learning records.

Chapter 4 described the bounded firewall. Chapter 14
described the bounded fleet. This chapter closes the loop:
**the bounded infrastructure.** The entire 13-model fleet,
with satellite uplink, router, truth library, and solace
chain — running on sunlight, on hardware you can touch, in a
building you own, with no ongoing electricity bill.

---

## §15.2  The Power Budget — Actual Numbers

Honesty first. A 100W solar panel does not produce 100W for
24 hours a day. A 300W inference board does not run at 300W
all the time. A Starlink Mini's dish heater in December
draws more than its radio in June. This chapter uses the
measured numbers, not the nameplate numbers.

The full inference stack, measured at the board level:

| Component | Summer draw | Winter draw | Count | Summer total | Winter total |
|---|---|---|---|---|---|
| AMD XDNA NPU board | ~20W | ~25W | 13 | ~260W | ~325W |
| Multi-WAN travel router | ~5W | ~5W | 1 | ~5W | ~5W |
| Starlink Mini | ~40W | ~65W | 1 | ~40W | ~65W |
| **Total inference stack** | | | **15** | **~305W** | **~395W** |

The Starlink Mini has been field-tested on 296Wh battery and
100W panel in Cologne in 2025. Eight to twelve hours runtime
on the battery, fully recharged in three to four hours of
direct sun. That part is not speculative.

The full 13-board fleet is the scale-up. The scale-up is
engineering, not research. The board-level power is
confirmed by AMD's published spec. The panel-level output is
confirmed by the National Renewable Energy Laboratory
insolation data for every latitude on Earth.

### Solar output is latitude-dependent — critical honesty

A 100W portable panel at 51°N (Cologne, Manchester, Calgary)
produces dramatically different energy by season:

| Month | Wh/day per 100W panel |
|---|---|
| June (best) | 290–320 |
| April/September | 210–250 |
| December (worst) | 40–65 |

At 51°N, three panels do not sustain the full fleet
year-round. In winter, three panels produce roughly 150
Wh/day — enough for about 30 minutes of full-fleet runtime.
This is an honest limit of the architecture at high
latitudes in winter. The fix is more panels (30× 100W
rooftop ≈ 3kW nameplate) plus 5–10 kWh of battery storage.
That is a small rooftop installation, not a portable setup.

### Where solar-only works year-round

| Latitude | Example locations | Winter PSH | 3 panels winter Wh/day | Fleet hours/day |
|---|---|---|---|---|
| 0–15°N (equatorial) | Nairobi, Lagos, Mumbai, Jakarta | 4.5–5.5 | 900–1,100 | ~3 hours |
| 15–30°N (subtropical) | Dubai, Delhi, Miami, Dakar | 3.5–4.5 | 700–900 | ~2.5 hours |
| 30–45°N (mid-latitude) | Lisbon, Athens, LA, Tokyo | 2.0–3.0 | 400–600 | ~1.5 hours |
| 45–55°N (temperate) | Germany, UK, Seattle, Moscow | 0.7–1.5 | 120–300 | ~0.5–1 hour |

**For equatorial deployment — the BiPi market from Chapter
11 — three 100W panels provide about three hours of full
fleet daily even in the worst month. Six panels (~£400)
provide about six hours. This is where solar-only bounded
AI is immediately viable.** The 2.7 billion underserved
learners live disproportionately in exactly these latitudes.
The geography of need matches the geography of sunlight.

At higher latitudes the architecture still works — it just
needs more panels, more battery, and grid backup for winter
peak days. A German hospital running Solar RAID in December
uses the grid as the redundant layer, not the primary. The
architecture inverts the datacenter default: sunlight
primary, grid backup, cloud cold storage only.

---

## §15.3  Solar RAID — Redundant Array of Independent Solar Panels

Solar RAID is the **biMesh** specialisation for off-grid
deployment — biMesh is the BI hardware-mesh primitive
introduced in Chapter 5, where compute, storage, and power
are arranged as a mesh of bounded nodes rather than a star
topology around a central server. Solar RAID is what biMesh
looks like when the power layer is solar panels and the
compute layer is AMD NPU boards. Same primitive, specific
deployment surface.

Solar RAID applies the principle of redundant arrays to the
power-delivery layer of a bounded AI fleet. The analogy to
disk RAID is exact at the conceptual level and novel at the
architectural level.

- Disk RAID protects data against disk failure by
  distributing data across multiple disks. The redundancy is
  structural — it works by design, not by luck.
- Solar RAID protects inference against panel failure by
  giving each inference board a dedicated primary solar bank
  and a dedicated redundant solar bank. The redundancy is
  structural — it works by design, not by luck.

Each inference board has a primary bank of three solar
panels (the A-bank) and a redundant bank of three solar
panels (the B-bank). Six panels per board. If a panel in
the A-bank is obstructed by a bird, a leaf, or an afternoon
shadow, the other two panels in the A-bank still deliver
more than the 15–25W the board needs. If the entire A-bank
fails, the B-bank takes over without downtime. A failed
panel can be replaced with the system still running.

Why three per bank instead of one larger panel: three
smaller panels have better partial-failure resilience than
one panel of equivalent nameplate output. Partial
obstruction (half a shadow at 3pm) degrades one panel in a
three-panel bank but leaves the other two unaffected. A
single-panel system has zero tolerance for partial
obstruction.

### Prior art distinction

Panel-level redundancy exists in the solar industry.
TenKsolar's RAIS architecture (US patent 8,314,325) operates
at the cell level — wiring within a single panel module.
Multi-panel redundant arrays (US 9,130,404 B2 "Multiple
Redundant Solar Power System") are also known.

What is novel in Solar RAID, with no prior art found for the
combination:

1. **Per-compute-board solar redundancy.** Each AI inference
   board has its own dedicated primary and redundant solar
   banks.
2. **Named RAID levels (0 / 1 / 3 / 3+fleet)** for solar
   power configurations, mapped to specific deployment
   scales.
3. **A-bank + B-bank (3 + 3) panel failover per compute node.**
4. **Cloud-as-cold-storage-only for the backed-up fleet.**
   The cloud is not in the inference path. The cloud is the
   filing cabinet.
5. **The named product "Solar RAID"** for the architecture.

TenKsolar's RAIS is cell-level. Solar RAID is panel-and-
bank-level, per compute board, with named levels and a cloud
backup pattern that is orthogonal to the power layer.
Different architectural layers. Different products. Full
disclosure here, under MIT licence for the badapi.org public
repo.

### The RAID levels

| Level | Configuration | Redundancy | Panels per board | Use case |
|---|---|---|---|---|
| **RAID 0** | 1 panel per board, no redundancy | Any panel failure takes a board offline | 1 | Development / personal |
| **RAID 1** | 2 panels per board (1 primary + 1 mirror) | Single panel failure tolerance | 2 | Small office / biPi classroom |
| **RAID 3** | 3 + 3 panels per board (A-bank + B-bank) | Full bank failure tolerance + partial obstruction tolerance | 6 | Sovereign node / enterprise |
| **RAID 3+fleet** | 3 + 3 panels + redundant board | Full bank + full board failure tolerance | 6 + board | Government / military / hospital |

### Cost at each level

| Level | Boards | Panels | Panel cost (~£70 each) | Board cost (~£300 each) | Total |
|---|---|---|---|---|---|
| **RAID 0** (13 fleet) | 13 | 13 | ~£900 | ~£3,900 | **~£4,800** |
| **RAID 1** (13 fleet) | 13 | 26 | ~£1,820 | ~£3,900 | **~£5,720** |
| **RAID 3** (13 fleet) | 13 | 78 | ~£5,460 | ~£3,900 | **~£9,360** |
| **RAID 3+fleet** (26 boards) | 26 | 78 | ~£5,460 | ~£7,800 | **~£13,260** |

The jump from RAID 0 to RAID 3+fleet is about £8,500 and
buys complete redundancy at every layer — board, panel,
bank, fleet. The system tolerates any combination of
single-point failures across all 26 boards and 78 panels
simultaneously.

A sovereign-grade bounded AI fleet for roughly £13,000 with
zero ongoing electricity cost. For comparison: a single AWS
g5.xlarge GPU instance costs roughly £750 per month. The
sovereign node pays for itself in sixteen months against the
cloud alternative. After that: zero ongoing cost. Sunlight
is free.

---

## §15.4  Cloud as Cold Storage — the Only Cloud Dependency

The Solar RAID fleet is fully self-sufficient for inference.
It does not need the cloud to think, to verify, to serve
requests, or to run the truth library. The fleet runs on
sunlight and local storage. The cloud is used for one thing
only: backup.

```
Solar RAID Fleet (local, off-grid, real-time)
  ├── Inference               local (13–26 AMD NPU boards)
  ├── Truth library           local (on each board's storage)
  ├── Solace chain            local (append-only, each board)
  ├── Model weights           local (fp16, ~1.3 GB per model)
  ├── BiopenWeb reconcile     local
  ├── .solace resolution      local (chain lookup)
  └── Results / logs          local
         │
         │ (periodic cold backup, not real-time)
         ↓
Cloud Cold Storage (conventional, encrypted, off-site)
  ├── Model weight snapshots (versioned)
  ├── Solace chain full backup (append-only mirror)
  ├── Truth library snapshots (versioned)
  └── Encrypted, at rest, standard cloud storage pricing
```

The cloud never sees a user query. The cloud never
processes data in real-time. The cloud is the safety net,
not the engine. If the entire Solar RAID fleet is destroyed
— fire, flood, theft, seizure — the cloud backup allows
rebuilding from cold storage onto a new fleet at a new
location. But the cloud is never in the inference path.
**The fleet is the brain. The cloud is the filing cabinet.**

### Cloud cost

Cold storage is the cheapest layer of the entire system.
At realistic volumes for the fleet:

| Data volume | Monthly cost | What it holds |
|---|---|---|
| ~50 GB | ~£0.20/month | 13 model weights + truth library + chain |
| ~500 GB | ~£2/month | Full training checkpoints + all versions |
| ~5 TB | ~£20/month | Complete archive including training data |

A complete 5 TB archive costs less than a coffee per month.
The cloud is cheaper than every other layer of the system
put together. It is cheap because it is doing almost
nothing — encrypted blobs at rest, mirrored off-site,
rarely read.

### Why this matters for sovereignty

A system that runs on sunlight and only touches the cloud
for backup is sovereign by architecture:

- **No cloud provider can cut off inference.** If AWS
  suspends your account, your fleet keeps running. You
  lose backup, not capability. Move the backup to another
  provider (Backblaze, Wasabi, a friend's NAS, a local disk)
  and you are restored.
- **No cloud outage affects real-time service.** If S3 goes
  down, the fleet does not notice. Backup is periodic, not
  real-time. A 24-hour cloud outage means one missed backup
  cycle, not one second of inference downtime.
- **No government can seize the cloud and stop the system.**
  The cloud has encrypted backups, not running
  infrastructure. The running infrastructure is 26 boards
  and 78 panels in a physical location under your control.
  Seizing the cloud gets encrypted blobs. Seizing the fleet
  requires physical access to the site.
- **Data sovereignty is structural.** User queries never
  leave the fleet. The truth library never leaves the fleet.
  The solace chain is local. The only thing that goes to the
  cloud is encrypted weight snapshots and chain backups — no
  user data, no query logs, no PII. **GDPR compliance by
  architecture, not by policy.**

This is the dimensional isolation from Chapter 4 applied to
the infrastructure layer. The cloud is a lower-dimensional
observer of the fleet — it sees only what the fleet
explicitly chooses to send, and it cannot reach back into
the fleet's d=11 authority. The same geometry that prevents
SQL injection in biWall prevents cloud-vendor control in
Solar RAID. The transport for the periodic encrypted
weight snapshots is **biProtocol** (Chapter 4): the cloud
receives bounded claims with biChain hashes, not personal
data and not unverified blobs. The cloud is therefore not
trusted — it is *audited* by the chain it stores.

The d=11→d=4 observer projection at work here is the same
projection Book 3 of this series (*Little Red Dots*),
Chapter 5 (*The Person With The Ruler*), develops at
cosmological scale: an observer at higher dimensional
authority sees only the projection a lower-dimensional layer
chooses to send. The Solar RAID fleet is the d=11 authority
in this picture; the cloud is the d=4 projected layer; the
geometry is the same theorem in both cases.

---

## §15.5  Deployment Scales

Solar RAID scales from a classroom to a government node,
using the same architecture at every scale. Only the panel
count, the board count, and the RAID level change.

| Scale | RAID level | Boards | Panels | Grid backup? | Total cost |
|---|---|---|---|---|---|
| **BiPi classroom** | RAID 0 | 1 + student devices | 1 | No | ~£300 + £75/student |
| **Small office** | RAID 1 | 13 + spares | 26 | No | ~£5–7K |
| **Sovereign node** | RAID 3 | 13 | 78 | Optional | ~£9K |
| **Government node** | RAID 3+fleet | 26 | 78 | Recommended | ~£13K |
| **Rural school district** | RAID 1 + BiPi | 13 fleet + 100 BiPi | 126 total | No | ~£30–40K |

The BiPi classroom is where this architecture lands first.
A single biPi board with one 100W panel and a shared
infrastructure (the teacher's phone or a small router) serves
a classroom of thirty students on the four-agent tribunal
from Chapter 11. Total hardware cost: around £300 for the
fleet infrastructure, plus £75 per student for their own
biPi. That is a bounded AI tutor for every child in the
classroom, running on sunlight, with no monthly subscription,
no internet dependency, and no data leaving the school.

The sovereign node is where this architecture replaces
current cloud inference. Thirteen boards, seventy-eight
panels, the full 13-model fleet, no grid dependency in
equatorial deployment, roughly £9,000 total hardware cost,
roughly zero ongoing cost. A hospital, a university, a
municipal government, a research lab — any institution that
currently spends £500–2,000 per month on cloud inference
recovers that cost in the first year and then operates at
zero ongoing cost for the life of the hardware.

The government node — RAID 3+fleet — is the full redundant
architecture. 26 boards, 78 panels, complete redundancy at
every layer, roughly £13,000. This is the configuration that
a ministry of health, a defence agency, or a national
university system would run. The redundancy is the difference
between "cheap hardware that usually works" and "sovereign
infrastructure that tolerates any single-point failure."

The cost ladder above is not a price list for SKUs. It is
the number of biMesh nodes (bounded compute + bounded power)
the dimensional-isolation theorem of Chapter 4 needs at each
scale. A classroom needs RAID 0 because there is one teacher
and the d=11 authority is the teacher; a government needs
RAID 3 because the authority is institutional and a single
panel failure cannot mean a single inference failure. The
dollar cost is what each scale of dimensional isolation
costs in 2026 silicon and 2026 photovoltaics — when both
get cheaper, the column moves; the column structure does
not.

---

## §15.6  Why AMD for Deployment

The Solar RAID architecture is in principle substrate-
agnostic — any NPU that can run bmax natively would work.
In practice, one vendor has the right properties today.

| Property | Intel NPU | AMD XDNA |
|---|---|---|
| bmax deployment | Requires workarounds (OpenVINO custom op + compiler verification) | Native AIE kernel — bmax runs directly |
| Programming tools | Under NDA | Public (Vitis AI, Riallto) |
| Activation control | Limited custom ops on NPU | Full custom ops on AIE tiles |
| Spectre heritage | 12 CVEs, 2018–2024 | Largely unaffected |
| Verdict | Works with effort | The right substrate for bounded inference |

The choice is not about brand preference. It is about
whether the hardware lets you run a non-softmax activation
function at the NPU level without fighting the toolchain.
AMD's XDNA lets you. Intel's NPU does not, yet.

This may change. The chapter's claim is not that AMD is the
right substrate forever. The chapter's claim is that today,
on hardware that ships, a Solar RAID fleet built on AMD XDNA
boards is the fastest path from the architecture described
in this book to a working deployment on a school roof in
rural Kenya.

---

## §15.7  What You Just Read

Three takeaways from Chapter 15:

1. **The brain runs on sunlight.** The entire 13-model
   bounded AI fleet — inference, truth library, solace
   chain, satellite uplink — runs on an off-grid solar
   array. Cloud inference is replaced by local inference
   on AMD XDNA boards that run bmax natively. Electricity
   bill: zero.
2. **Solar RAID is the power-layer redundancy architecture.**
   Four named levels (0 / 1 / 3 / 3+fleet) mapping to four
   deployment scales (personal / small office / sovereign
   node / government). Sovereign node ~£9K, full redundancy
   ~£13K. No prior art for the combination of per-compute-
   board A-bank + B-bank failover, named RAID levels, and
   cloud-as-cold-storage-only architecture.
3. **The cloud is the filing cabinet, not the engine.**
   User queries never leave the fleet. Truth library never
   leaves the fleet. Only encrypted weight snapshots and
   chain backups ever touch the cloud. GDPR compliance by
   architecture. Sovereignty by architecture. A country that
   runs Solar RAID has its cognitive infrastructure under
   its own physical and jurisdictional control.

**The chapter's claim in one sentence:** *a bounded AI fleet
that runs on sunlight and only touches the cloud for
encrypted off-site backup is the infrastructure layer that
matches every other layer of this book — bounded by design,
sovereign by construction, cheap to build, cheaper to run,
and deployable today in exactly the latitudes where the 2.7
billion underserved learners actually live.*

This continues Part V — The Future. Chapter 16 is the
verification layer: `verify_brt.py`, 55 claims, P ≈ 10⁻⁸⁰,
one script, one command, SHA256 for citation. The cathedral
behind the workshop.

---

### Related gap scripts

- `docs/SOLAR_POWERED_BOUNDED_AI.md` — full power budget,
  RAID levels, cost tables, cloud-as-cold-storage
  architecture
- `docs/THE_FREED_GRID_PAPER.md` — 46–94 TWh saved, £1B/year,
  same theorem at grid scale
- `docs/BI_ON_CHIP.md` — the 24-operation NPU specification
- `docs/HARDWARE_CONFIDENCE_CATASTROPHE.md` — Spectre and
  the hardware-firmware fix path
- Chapter 4 — dimensional isolation, d=11 authority
- Chapter 11 — biPi classroom and the equatorial market
- Chapter 14 — the 13-model fleet this chapter powers

### Chapter 15 figure

**Figure 15.1 — The Solar RAID 3 Configuration.** A
diagram with 13 AMD NPU boards arranged in a horizontal
row, each board with two stacked banks of three panels (the
A-bank in bright yellow, the B-bank in muted yellow). Above
the row, a single Starlink Mini and multi-WAN router
labelled "shared infrastructure, powered from fleet
surplus." An arrow from one A-bank panel shows a shadow
falling across it; a callout reads "obstruction detected —
B-bank failover, zero downtime." Below the figure: *"Same
sunlight. Same fleet. 26 boards. 78 panels. No grid."* No
caption text inside the figure.

---

*End of Chapter 15.*

*Next: Chapter 16 — The Verification. verify_brt.py, 55
claims, one script, one command, SHA256 for citation. The
cathedral the rest of the book rests on.*
