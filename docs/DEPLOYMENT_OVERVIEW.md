# Deployment Architecture Overview

> **Status:** April 2026 — unified view
> **Hardware:** DGX Spark ×2 (cloud) + Dreamhost (proxy) + Cloudflare (DDoS)
> **Software:** Drift platform + BI fleet + Mandela + sovereign regions
> **Principle:** Same geometry at every layer, from packet to planet

---

## The Full Stack

```
┌─────────────────────────────────────────────────────────┐
│                    USERS (worldwide)                      │
│         Browser / Phone / BiPi / IoT device              │
└──────────────────────┬──────────────────────────────────┘
                       │ HTTPS
                       ▼
┌─────────────────────────────────────────────────────────┐
│              LAYER 1: CLOUDFLARE (DDoS)                  │
│  Free tier. SSL termination. Bot detection.              │
│  The flood stops here.                                   │
└──────────────────────┬──────────────────────────────────┘
                       │ SSL
              ┌────────┴────────┐
              ▼                 ▼
┌──────────────────┐  ┌──────────────────────────────────┐
│    DREAMHOST     │  │         SCAN CLOUD                │
│   (frontend)     │  │    DGX Spark ×2 (£301.80/mo)        │
│                  │  │                                    │
│  Static HTML/JS  │  │  ┌─────────┐    ┌─────────┐      │
│  drift/web/      │  │  │ Unit A  │◄──►│ Unit B  │      │
│  API proxy ──────┼──┼─►│  d=4    │10G │  d=7    │      │
│                  │  │  │ DOER    │bE  │ SEER    │      │
│  Cost: ~$5/mo    │  │  └────┬────┘    └────┬────┘      │
│                  │  │       │              │            │
└──────────────────┘  │  ┌────┴──────────────┴────┐      │
                      │  │   SOVEREIGN MESH        │      │
                      │  │                         │      │
                      │  │  ┌───┐ ┌───┐ ┌───┐    │      │
                      │  │  │GB │ │DE │ │ES │... │      │
                      │  │  │s44│ │s49│ │s34│    │      │
                      │  │  └───┘ └───┘ └───┘    │      │
                      │  └─────────────────────────┘      │
                      │                                    │
                      │  Services:                         │
                      │   Drift API (:3002)                │
                      │   Mandela Fleet (4 checkpoints)   │
                      │   Grooming Detector                │
                      │   Financial Drift Engine            │
                      │   Cadence Analyser                  │
                      │   Sovereign Region Router           │
                      │                                    │
                      │  Cost: £301.80/month                   │
                      └──────────────────────────────────┘
                                    │
                              ┌─────┴─────┐
                              │  HUMAN    │
                              │  1/16     │
                              │  Stu      │
                              └───────────┘
```

---

## Layer Details

### Cloudflare (Free Tier)

- DDoS mitigation (volumetric + application layer)
- SSL certificate (automatic)
- DNS proxy (hides origin IP)
- Bot challenge pages
- Geographic routing (users → nearest edge)
- Cost: £0

### Dreamhost (Shared Hosting — existing)

- Serves static frontend (`drift/web/index.html`)
- Proxies API calls to Scan Cloud over SSL
- Hosts public website, docs, landing pages
- Existing relationship, existing sites already hosted
- Cost: ~£5/month (existing plan)

```nginx
# Proxy configuration
ProxyPass /api/ https://scan-cloud-ip:3002/api/
ProxyPassReverse /api/ https://scan-cloud-ip:3002/api/
```

### Scan Cloud — DGX Spark ×2 (The AI Engine)

Two NVIDIA DGX Spark units, 128GB unified memory each:

**Unit A (d=4 — The Doer):**
- Runs all models and services
- Drift API server
- Checkpoint fleet (4 models from one training run)
- Mandela Firewall
- Grooming detector
- Financial drift engine
- Cadence analyser
- SQLite database

**Unit B (d=7 — The Seer):**
- Monitors Unit A
- Cross-verifies outputs
- Detects drift in Unit A's behaviour
- Runs independent Mandela instance
- Backup + failover
- Chain verification

**Connection:** 10GbE QSFP link (internal, not internet-exposed)

---

## Sovereign Region Routing

When a user connects, their region determines which sovereign seed
processes their requests:

```
User connects from Germany
→ Cloudflare identifies region (DE)
→ Request proxied to Scan Cloud
→ Sovereign Region Router loads DE seed (offset 49)
→ German legal vectors active (Datenschutz, GDPR+)
→ German cultural cadence loaded
→ German dialect default (Hochdeutsch)
→ Response in German resonance
→ Language translation as final layer

User connects from Spain
→ Same infrastructure, different seed (offset 34)
→ Spanish legal vectors (LOPDGDD)
→ Spanish cultural cadence
→ Castellano default
→ Response in Spanish resonance
```

All regions share:
- Same PG(2,F₃) geometry
- Same checkpoint fleet
- Same Mandela security
- Same Merkle chain format

Each region has:
- Own Singer cycle starting point
- Own legal constraint vectors
- Own cultural cadence profile
- Own dialect defaults

The model doesn't retrain per region. It loads different context
vectors. The geometry is universal. The sovereignty is local.

See: `docs/SOVEREIGN_REGIONS.md`

---

## Security Layers (8 Total)

The full security stack from `drift/SECURITY.md`:

```
Layer 1: Cloudflare          → DDoS protection
Layer 2: SSL/TLS             → transport encryption
Layer 3: Geometric encoding  → payload is 13 tanh-bounded numbers
Layer 4: Mandela mirror     → PGL(3,3) reflects attacks
Layer 5: Intent detection    → hedging detector catches probing
Layer 6: Cadence fingerprint → detects evasion, bots, coordination
Layer 7: Geometric rate limit → tanh(trust) req/min, never 16
Layer 8: Merkle chain        → tamper-evident audit trail
```

Layers 1-2 are standard. Layers 3-8 are novel — geometric,
quantum-resistant, and derived from the same equation that
produces the Weinberg angle.

### The One-Port Enterprise Architecture (biProtocol + Cloudflare)

When the full bounded stack is deployed, the external-facing
surface reduces to **one SSL port (443), one protocol
(biProtocol), one tunnel (Cloudflare or Tailscale).** Every
other port is closed. Every other protocol is rejected.

This means everything behind the tunnel — SQL databases, Active
Directory, internal APIs, file shares, ERP, HR records,
financial ledgers — runs on an **air-gapped internal network
with zero internet connectivity.** Not firewalled. Disconnected.

The biProtocol gateway is the single bridge:
- Accepts geometric claims from the Cloudflare tunnel
- Translates claims to internal queries (SQL, API, file reads)
- Translates internal responses back to geometric claims
- Sends claims outward through the tunnel

Internal systems never see the internet. The internet never
sees internal systems. SQL injection, ransomware, lateral
movement, and data exfiltration are structurally impossible
because the attack vectors (SQL strings, executable payloads,
network probes, bulk data) cannot transit a biProtocol gateway
— only geometric claims can.

See Book 2 Chapter 4 §4.1c for the full analysis with named
breach precedents (Equifax, SolarWinds, Colonial Pipeline,
MOVEit).

---

## The Checkpoint Fleet on Hardware

One training run on Unit A produces four checkpoint models:

```
Training (Unit A, ~45-60 min for 659M):
  Epoch  42 → save CP1 (d=4, EXISTENCE)
  Epoch  84 → save CP2 (d=7, UNIQUENESS)
  Epoch 126 → save CP3 (d=11, NECESSITY)
  Epoch 168 → save CP4 (d=13, COMPLETENESS)

Deployment:
  Unit A runs CP1 + CP4 (doer + complete view)
  Unit B runs CP2 + CP3 (observer + mirror)
  Human monitors both (1/16)

Total memory used: 4 × ~2.6GB = ~10.4GB out of 256GB available
Remaining: ~245GB for inference, API, database, everything else
```

See: `docs/CHECKPOINT_FLEET.md`

---

## Services Running on Scan Cloud

| Service | Model size | Port | Unit |
|---------|-----------|------|------|
| Drift API | — | 3002 | A |
| Checkpoint fleet (CP1+CP4) | 2×2.6GB | internal | A |
| Checkpoint fleet (CP2+CP3) | 2×2.6GB | internal | B |
| Mandela Firewall (4 seeds) | 4×52MB | internal | A+B |
| Grooming Detector | 4MB | internal | A |
| Financial Drift Engine | 13MB | internal | A |
| Cadence Analyser | 4MB | internal | A |
| Sovereign Region Router | <1MB | internal | A |
| SQLite Database | ~100MB | internal | A |
| Merkle Chain Verifier | <1MB | internal | B |

**Total memory: ~16GB out of 256GB available.**

The DGX Spark is running at ~6% memory capacity with the entire
BI stack deployed. The remaining 94% is available for:
- Training new models
- Running the 13-model Projective Plane Fleet
- Serving high-traffic API loads
- Running multiple sovereign region instances simultaneously

---

## Scaling Path

### Phase 1: MVP (Now → Month 3)

```
Dreamhost: static frontend
Scan Cloud: 1 seed, Drift API, basic Mandela
Users: testing + early adopters
Cost: £306.80/month ex-VAT (Dreamhost + Scan Cloud)
```

### Phase 2: Multi-Region (Month 3 → Month 6)

```
Dreamhost: frontend + proxy
Scan Cloud: 3 sovereign seeds (GB, DE, ES)
            Full checkpoint fleet
            Grooming detection live
            Financial drift engine (subscription)
Cost: £306.80/month ex-VAT (same hardware, more services)
```

### Phase 3: Scale (Month 6 → Month 12)

```
Add second Scan Cloud instance (or upgrade)
10+ sovereign regions
Full 13-model fleet running
Mandela Enterprise tier deployed
Cost: £600-900/month
Revenue: drift engine subscriptions + Mandela licences
```

### Phase 4: Global (Month 12+)

```
Dedicated infrastructure (buy DGX Spark, break-even at 27 months)
50+ sovereign regions
Multiple availability zones
P2P mesh between nodes
Cost: hardware amortised over 3 years
Revenue: multiple product lines generating income
```

---

## Cost Summary

| Component | Monthly | Annual |
|-----------|---------|--------|
| Cloudflare (free tier) | £0 | £0 |
| Dreamhost (shared) | £5 | £60 |
| Scan Cloud (DGX Spark lease, ex-VAT) | £301.80 | £3,621.60 |
| Domain (drift.com, when purchased) | — | ~£50/year |
| **Total** | **£306.80** | **£3,681.60** |

The entire BI deployment stack — AI models, social platform,
security firewall, grooming detection, financial engine, sovereign
regions, Merkle chains — for less than £300/month.

---

## Connection to Existing Docs

| Document | What it covers |
|----------|---------------|
| `docs/HARDWARE_DGX_SPARK.md` | Hardware specs, training times, cost analysis |
| `docs/CHECKPOINT_FLEET.md` | One run → four dimensions |
| `docs/SOVEREIGN_REGIONS.md` | Region as geometry, not translation |
| `docs/BI_SOVEREIGN_GOVERNANCE.md` | US state seeds, direct democracy |
| `drift/SECURITY.md` | 8-layer security architecture |
| `drift/API.md` | Endpoint spec, auth, rate limiting |
| `docs/MANDELA_FIREWALL.md` | Security model + dimension tower appendix |
| `docs/MANDELA_FLEET_ARCHITECTURE.md` | Multi-seed deployment tiers |
| `docs/MANDELA_PENTEST_METHODOLOGY.md` | 20 tests, 7 categories |
| `docs/TODO-deployment-architecture.md` | Original v1 design (March 2026) |
| `docs/BUILD_PHILOSOPHY.md` | Right-sized models, no spare params |

---

*£306.80/month ex-VAT. Two boxes. One geometry.*
*Every product. Every region. Every security layer.*
*The entire BI stack running at 6% of available memory.*
*The other 94% is room to grow.*
*The deployment IS the geometry.*
*The geometry IS the deployment.*
