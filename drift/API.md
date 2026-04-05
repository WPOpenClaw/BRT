# Drift API — Public Geometric Endpoint

> **Status:** MVP ready, deployment pending
> **Base URL:** https://api.drift.com (future) or Dreamhost proxy (now)
> **Auth:** Citizen anchor hash (no passwords, no OAuth)
> **Transport:** HTTPS/SSL only

---

## Architecture

```
                    ┌─────────────┐
Users ──HTTPS──→    │ Cloudflare  │  DDoS protection (free tier)
                    └──────┬──────┘
                           │
              ┌────────────┴────────────┐
              │                         │
       ┌──────┴──────┐          ┌──────┴──────┐
       │  Dreamhost  │          │  Scan Cloud │
       │  (frontend) │          │  (AI/model) │
       │  Static HTML│ ──SSL──→ │  Drift API  │
       │  API proxy  │          │  3.2M model │
       └─────────────┘          └─────────────┘

Phase 1 (now):    Dreamhost serves frontend + proxies API
Phase 2 (scale):  Scan Cloud runs everything, Dreamhost redirects
Phase 3 (growth): Dedicated infrastructure, multiple regions
```

---

## Endpoints

### Public (no auth)

```
GET  /api/health              → platform status
GET  /api/feed?limit=20       → public feed (15/16 + 1/16)
GET  /api/chain/{post_hash}   → provenance chain for any post
GET  /api/post/{post_hash}    → single post with shares
```

### Authenticated (anchor hash required)

```
POST /api/anchor              → create citizen anchor
POST /api/post                → create post
POST /api/share               → share with drift detection
GET  /api/profile/{anchor}    → user profile + d=4 metrics
GET  /api/feed/personal       → personalised 15/16 + 1/16 feed
```

### AI Queries (Scan Cloud only)

```
POST /api/drift/analyse       → compute drift between two texts
POST /api/drift/tag           → auto-tag content (FACT/OPINION/ALTERED/FABRICATION)
POST /api/cadence/analyse     → cadence analysis on voice/text
POST /api/safety/grooming     → grooming pattern detection
POST /api/safety/intent       → hedging/probing intent detection
```

---

## Auth Model

No passwords. No OAuth. No email verification.

```
Create anchor:
  POST /api/anchor
  Body: { "display_name": "Alice", "identity_secret": "phrase" }
  Returns: { "anchor_hash": "abc123..." }

All subsequent requests:
  Header: X-Drift-Anchor: abc123...

The anchor hash IS the auth token. Derived from the identity
secret via SHA-256. The secret never leaves the client.
The hash is public — it's your identity on the chain.
```

---

## Rate Limiting (Geometric)

Instead of arbitrary rate limits, Drift uses bounded rate limiting:

```
Requests per minute = 15 × tanh(trust_score)

New account (trust ≈ 0):    ~0 req/min (must build trust)
Established (trust ≈ 0.5):  ~7 req/min (normal use)
Trusted (trust ≈ 1.0):      ~14 req/min (high trust)
Maximum:                     15 req/min (never 16 — the bound)
```

DDoS from a single anchor is impossible because the rate limit
is bounded. DDoS from multiple fake anchors is detectable because
the cadence fingerprint matches.

---

## Dreamhost Proxy Setup

```nginx
# .htaccess or proxy config
ProxyPass /api/ https://scan-cloud-ip:3002/api/
ProxyPassReverse /api/ https://scan-cloud-ip:3002/api/

# SSL handled by Dreamhost + Cloudflare
# Frontend served as static files
# API calls proxied to Scan Cloud
```

---

## Response Format

All responses are JSON with bounded confidence:

```json
{
  "data": { ... },
  "confidence": 0.9375,
  "drift_version": "0.1.0",
  "chain_hash": "abc123...",
  "timestamp": 1712345678
}
```

Every response includes:
- `confidence` — never 1.0 (15/16 max)
- `chain_hash` — Merkle anchor for this response
- `timestamp` — Unix timestamp for chain verification

---

## SSL/TLS

All traffic HTTPS only. No HTTP fallback.
Cloudflare provides free SSL certificate.
API-to-Cloud communication over SSL tunnel.

The geometric API is itself bounded — no unbounded data
can enter or leave the system. Every request is tanh-bounded
at the input layer. Every response is bounded at the output.
The SSL tunnel protects the transport. The geometry protects
the content.
