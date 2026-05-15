# NullAPI — Next Steps

## Current status (15 April 2026)

- **nullapi.ai** is owned (expires 2028-02) but **not yet connected
  to the BI backend**. The DreamHost shared hosting that will serve
  the static HTML shell is active.
- **DGX Spark** leased from Scan Computers at £301.80/month ex-VAT;
  use-access extended, first payment on payday (confirmed by Liam,
  Scan Computers). Until it arrives the backend is the 4080 at home.
- **bi-physics Claude skill** is shipped (216 KB, `.claude/skills/
  bi-physics/`) — the verification layer that will wrap every
  production answer nullapi.ai returns.
- **Warren v1 pipeline** is packaged in `warren/` (commit `d67427d`)
  and is the first commercial product that will sit behind the
  nullapi.ai API.
- **Book 1** published on Amazon (ISBN 9798255003174); Book 2
  drafted through Ch 23; five BI models trained zero-NaN.

Blockers for "nullapi.ai live":
1. DGX arrival (unblocks production inference)
2. FastAPI wrapper for the BI model (not yet written; deferred
   until DGX is in place so it's written against the real box)
3. Cloudflare Tunnel + DreamHost static shell (network setup,
   detailed below)

---

## Planned deployment architecture — Cloudflare-triangulated HTTPS

> **Posture:** lock everything but TLS; let Cloudflare absorb anything
> hostile before it reaches Scan or DreamHost. Standard infrastructure,
> no geometric transport layer in v1 — that comes second, once the
> standard stack is running and can be swapped under load.

### The three vertices

```
   Browser / CLI / API consumer
              │
              │  HTTPS 443 only
              ▼
       ┌────────────────┐
       │   Cloudflare   │   TLS termination, WAF, DDoS absorption,
       │    edge        │   rate-limit, bot-score, IP reputation
       └───┬────────┬───┘
           │        │
           │        │  tunnelled (outbound-only)
           │        ▼
           │    ┌────────────────────────┐
           │    │ Scan DGX (BI backend)  │   locked: only 443 out
           │    │ - FastAPI :8000 local  │   to Cloudflare. No inbound
           │    │ - BI model inference   │   ports. No public IP.
           │    │ - .solace-chain/       │   cloudflared daemon
           │    └────────────────────────┘   maintains the outbound
           │                                 tunnel.
           ▼
    ┌──────────────────────┐
    │ DreamHost (frontend) │   Standard HTTPS, Let's Encrypt cert
    │ - static HTML/CSS/JS │   managed by DreamHost. Locked to 80
    │ - product pages      │   (redirect) + 443. No SSH/FTP exposed.
    │ - contact, about     │
    └──────────────────────┘
```

- **nullapi.ai** = the DreamHost shell for the commercial / marketing
  face (clinical light theme, customer-facing register; live as of
  2026-05-15).
- **badapi.org** = the DreamHost shell for the open-source / research
  face (dark theme, developer-facing register; live as of 2026-05-15).
- **nullapi.tech** = the operational / API / hardware apex (machine-
  facing register; reserved for the Cloudflare-fronted Tunnel to the
  Scan DGX). Optional landing at `nullapi.tech` root can serve
  developer docs / status page later.
- **api.nullapi.tech** = Cloudflare-fronted Tunnel to the Scan DGX
  FastAPI. No direct route from the internet to the DGX box; all
  traffic enters via Cloudflare edge. **Mandela (the geometric
  firewall) sits at this ingress** — the only apex where machine-
  attack surface lands.

**Three-domain pattern** (commercial / open-source / operational):
each apex has its own audience, its own attack surface, its own
failure mode isolated from the others. A security incident on
`api.nullapi.tech` doesn't taint the `nullapi.ai` brand or take
down `badapi.org`'s open-source presence. Matches mature platform
precedent (AWS / Cloudflare / Stripe all separate marketing / UI /
API by domain).

### Security posture

| Layer | Rule | Why |
|---|---|---|
| Cloudflare edge        | Everything not 443 dropped at the edge              | Single ingress surface; standard TLS |
| DreamHost firewall     | Inbound: 80 (redirect→443), 443 only; no SSH public | SSH via DreamHost panel only |
| Scan DGX firewall      | **No inbound ports**. `cloudflared` daemon opens an outbound-only tunnel to Cloudflare | No port forwarding, no static IP, no DDoS surface at the DGX |
| Cloudflare WAF         | Managed ruleset + custom rules (block `.env`, `/admin`, bot-score < 30) | Cheap defence in depth |
| Cloudflare rate limit  | 60 req/min per IP to `/api/*`; 5 login/min             | Bounded intake, BI shape applied to traffic |
| API auth               | Bearer token for subscription endpoints; public endpoints rate-limited anonymously | Subscription model for Warren + bi-physics |
| CORS                   | Only `https://nullapi.ai` (+ `https://badapi.org`, `https://nullapi.tech` if surfacing API demos) and explicit paying-client origins | No third-party JS calling the API; explicit cross-apex allow-list |
| Audit                  | Every `/api/ask` → solace chain entry via `bi-physics/scripts/anchor.py` | Tamper-evident record per prediction |

### DDoS capacity (why this is enough for v1)

Cloudflare's free tier absorbs tens-of-Gbps of L3/L4 flood traffic at
the edge before it reaches origin. L7 (application-layer) floods are
rate-limited per IP and per path. For a v1 corporate face + Warren
subscription API, the Cloudflare free tier is more than enough.
Paid tier (WAF Pro, Advanced DDoS) available if a real customer
request or threat model warrants it later.

The DGX is *never* directly reachable. Even if Cloudflare is knocked
out, the attack has nowhere to land — the DGX has no inbound ports at
all. Worst case under Cloudflare outage: the service is unavailable.
Never: the DGX is compromised.

### Implementation checklist

- [x] Add `nullapi.ai` to the Cloudflare zone (done 2026-05-15)
- [x] Add `badapi.org` to the Cloudflare zone (done 2026-05-15)
- [ ] Add `nullapi.tech` and `api.nullapi.tech` to the Cloudflare zone
- [ ] Enable "Full (Strict)" TLS mode on each zone
- [ ] Install `cloudflared` on the Scan DGX, create a named tunnel
      (`cloudflared tunnel create nullapi-bi`), authenticate, run as
      systemd unit
- [ ] Route `api.nullapi.tech` → the tunnel → `localhost:8000` (FastAPI)
- [ ] Set Scan DGX firewall to DROP all inbound; allow outbound 443 only
- [ ] Lock DreamHost firewall: inbound 80 (redirect), 443 only
- [x] Deploy static HTML shell to DreamHost via FTP (nullapi.ai +
      badapi.org both live 2026-05-15)
- [ ] Configure Cloudflare WAF managed ruleset + custom bot rule
- [ ] Configure rate limit: 60 req/min per IP on `/api/*`
- [ ] Configure CORS: allow `https://nullapi.ai`, `https://badapi.org`,
      `https://nullapi.tech` (and explicit paying-client origins)
- [ ] Wire `bi-physics/scripts/anchor.py` into the FastAPI middleware
      so every request writes one chain entry
- [ ] Smoke test: `curl https://api.nullapi.tech/health` returns JSON,
      no inbound port open on DGX (verify with `ss -tln` on DGX)

### Future expansion (not v1)

| Phase | Addition |
|---|---|
| v1.1 | WireGuard between 4080 (home) and DGX for admin only (not customer traffic) |
| v1.2 | mTLS between Cloudflare edge and DGX tunnel (origin auth) |
| v1.3 | Load balance across multiple DGX units (once revenue supports a second) |
| v2   | **Geometric transport layer** — the research project. Standard stack stays as a fallback; geometric transport swapped in behind the same Cloudflare edge once it passes the four-gate protocol for real traffic |
| v2.1 | Sovereign deployment variant: same architecture, customer-hosted DGX, same Cloudflare pattern with customer-owned account |

The v2 geometric-transport work is deliberately scheduled AFTER the
standard stack is live. Same pattern as the four-gate protocol: ship
the bound (tried-tested TLS), innovate on the breath (new transport)
once the bound can be measured against.

---

## Phase -1: Remote Access (still useful — unblocks 4080 work)

Status: **superseded by the DGX plan** for production, but still
relevant for interim 4080 work during downtime.

- [ ] Set up remote desktop from laptop VM to 4080 machine (RDP/VNC/Parsec)
- [ ] Verify GPU passthrough works over remote session
- [ ] Test running a gap script remotely to confirm full pipeline access
- [ ] This removes the TV/7.1 bottleneck — work anytime, not just when screen is free

## Phase 0: Verify on 4080
- [ ] Clone repo to 4080 machine
- [ ] `npm install` in nullapi/
- [ ] `pip install -r requirements.txt`
- [ ] Run full gap pipeline: `python scripts/run_pipeline.py --tier light --gap-dir core`
- [ ] Verify 2200+ tests pass — science is intact after restructure
- [ ] Push verified results to branch

## Phase 1: Integration — Solace + Glyph Engine Native
- [ ] Build solace chain verification directly into agent-core (no shell-out to scripts/solace.py)
- [ ] Port glyph_engine.py orchestrator into TypeScript agent-core module
- [ ] Wire truth-library.ts to read live from core/ pipeline results (not static JSON)
- [ ] Agent loop: Brain → Muscles → TruthLibrary.verify() → return (verification gate native)
- [ ] Solace anchoring as a first-class agent tool (anchor, verify, diff chains)

## Phase 2: OpenClaw GUI Integration
- [ ] Clone openclaw-nullapi (v2026.1.30 fork) into agent-core/ or as sibling
- [ ] Map OpenClaw GUI components into web/ (chat interface, tool panels, skill viewer)
- [ ] Single entry point: one `npm run dev` starts explorer + agent chat + API
- [ ] Agent chat can invoke any BRT tool, see truth library results inline

## Phase 3: Agentic Research Tool
- [ ] Multi-agent orchestrator: 4-pass loop (EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS)
- [ ] Domain plugin scaffold: `nullapi plugins create <domain>` generates truth library stub
- [ ] Live pipeline: agent watches gap script edits, re-runs affected tests, re-anchors solace
- [ ] Cross-verification protocol native: Geometry → BRT → SL2Cfoam in one agent call
- [ ] Export: agent generates LaTeX paper sections from verified derivation chains

## Phase 4: Truth Library API (unlocks multi-agent)
- [ ] `GET /api/truth/{domain}/{symbol}` — single anchored value + provenance
- [ ] `POST /api/truth/verify` — verify claimed value against library
- [ ] Merkle root versioning for integrity layer
- [ ] Content-addressable hashing for tamper-evidence
- [ ] Canary constants monitoring (detect drift)

## Phase 5: Multi-Agent Research OS
- [ ] 7 discipline agents as skills: physics, chemistry, math, biology, cosmology, computation, SETI
- [ ] Orchestrator routing with conflict resolution
- [ ] Discovery detector (independent convergence, systematic 1% misses, cross-domain ubiquity)
- [ ] Tiered autonomy levels (auto → human-verify → human+2-agent)
- [ ] New gap script protocol: hypothesis → json → gap script → verify → commit

## Notes
- Original BRT at /home/user/BRT/ is canonical reference — always diff against it
- The 4080 run is the gate: if science passes, structure is valid, proceed to integration
- Key insight: solace + glyph engine IN the agent loop makes every AI output tamper-evident and truth-anchored — that's the product
- March 2026 orchestrator audit: theory COMPLETE (gap133 82/82, gap130 29/29). All remaining work is engineering stack.
- Dependency chain: Phase -1 → Phase 0 → Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5
- Phase 4 (Truth API) is prerequisite for Phase 5 (multi-agent)
