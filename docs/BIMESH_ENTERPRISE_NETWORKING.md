# biMesh Enterprise Networking — One Port, Everything Else Dark

> **Product:** biMesh (enterprise deployment configuration)
> **Category:** biProducts → infrastructure → enterprise security
> **Principle:** the security is the absence of connectivity, not
> the presence of a firewall.
> **Status:** architecture specified, referenced from Book 2
> Chapter 4 §4.1c and `docs/DEPLOYMENT_OVERVIEW.md`

---

## The architecture in one diagram

```
INTERNET
    │
    │ (port 443, SSL, Cloudflare Tunnel)
    │
┌───▼───────────────────────────┐
│     biProtocol Gateway        │
│  (biWall four-loop verify)    │
│  (geometric claims only)     │
│  (no SQL, no HTTP, no exec)  │
└───────────┬───────────────────┘
            │ (internal network, air-gapped)
            │
    ┌───────┼───────────────┐
    │       │               │
┌───▼──┐ ┌─▼────┐ ┌───────▼──────┐
│ SQL  │ │ biFS │ │ Legacy APIs  │
│  DB  │ │      │ │ (ERP, HR,    │
│      │ │      │ │  finance)    │
└──────┘ └──────┘ └──────────────┘

← NO INTERNET CONNECTION →
```

## What faces the internet

**One port. One protocol. One tunnel.**

- Port 443 (HTTPS/WSS) — the only port open
- biProtocol — geometric claims with chain hashes, confidence
  levels, source module IDs. Not HTTP. Not REST. Not GraphQL.
- Cloudflare Tunnel (free tier) or Tailscale Funnel (free tier)
  — bridges the single port to the public internet
- biWall four-loop verification on every packet crossing the
  boundary (EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS)

Everything else: closed. No port 80. No SSH on 22. No database
on 3306. No FTP on 21. One port.

## What faces the internal network

**Everything the enterprise needs. None of it on the internet.**

- SQL databases (PostgreSQL, MySQL, MSSQL, Oracle)
- File systems (biFS for bounded storage, NFS/SMB for legacy)
- Internal APIs (REST, gRPC, SOAP — whatever the enterprise has)
- Active Directory / LDAP
- ERP systems (SAP, Oracle, Dynamics)
- HR and payroll
- Financial ledgers and reporting
- Email servers (internal relay only)
- Legacy systems that cannot be upgraded

All of these run on the internal network. The internal network
has **no route to the internet.** The physical cable does not
exist. The only path outward is through the biProtocol gateway,
and the gateway only carries geometric claims.

## What this makes structurally impossible

| Attack class | Why it fails | Traditional defence |
|---|---|---|
| SQL injection | SQL server not on internet; geometric claims are not SQL | WAF rules (bypassable) |
| Ransomware | Cannot transit biProtocol; fails EXISTENCE at first byte | Endpoint detection (reactive) |
| Lateral movement | Internal nodes use biProtocol too; every probe is verified | Zero-trust policies (complex) |
| Data exfiltration | Gateway only sends claims outward, not raw data | DLP rules (bypassable) |
| Supply chain | Internal packages not fetched from internet; air-gapped | SCA scanning (after the fact) |
| Credential theft | No login credentials cross the gateway; auth is chain-based | MFA (phishable) |
| DDoS | Cloudflare absorbs at edge; one port, nothing else to flood | Cloudflare (same) |
| MitM on public WiFi | biProtocol carries no personal data; biChain detects tampering | VPN (pamphlet-layer) |

## The cost

| Component | Cost | Notes |
|---|---|---|
| Cloudflare Tunnel | Free | Free tier includes tunnel + DDoS + SSL |
| biProtocol Gateway | Software on existing hardware | No new hardware required |
| Internal network | Existing | Enterprises already have internal networks |
| Air gap | Free | Unplug one cable |
| biWall | Software on the gateway | Same binary as the gateway |

**The marginal cost of the enterprise architecture over an
existing network deployment is approximately zero**, because
the architecture removes components (external-facing services,
VPNs, WAFs, multiple open ports) rather than adding them. The
enterprise saves money by deploying biMesh because biMesh
replaces paid security products (WAF subscriptions, DLP
licences, SIEM feeds, endpoint protection suites) with one
gateway that runs on existing hardware.

## Deployment path

1. Install biProtocol gateway on one server at the network edge
2. Configure Cloudflare Tunnel to that server on port 443
3. Move internal services off the internet (close ports, remove
   DNS records, update internal routing)
4. Configure the gateway's translation layer (geometric claim →
   internal SQL query mapping, claim → API call mapping)
5. Test from external: verify only biProtocol packets are
   accepted, everything else is silence
6. Test from internal: verify internal services are unreachable
   from outside the gateway
7. Deploy biWall four-loop verification on the gateway
8. Run the T1-T10 pentest against the gateway (the pentester IS
   the 1/16)
9. Production

## Relationship to the product stack

- **biMesh** — the physical substrate (this document describes
  the enterprise networking configuration of biMesh)
- **biProtocol** — the transport protocol the gateway speaks
- **biWall** — the four-loop verification running on the gateway
- **biFS** — the internal storage (replaces or supplements
  traditional file systems)
- **biGate** — fires on confidence conflicts at the gateway's
  translation layer
- **biChain** — every transaction through the gateway is logged
  in the solace chain (tamper-evident audit trail)

## For the business plan

The enterprise biMesh deployment is the product that sells to
the CISOs, the CTOs, and the government security teams described
in `docs/BUSINESS_PLAN_SOLACE.md` product lines 6 (Mandela
Firewall), 9 (Defence consulting), and 10 (Sovereign
Governance). The architecture described here is what those
products deploy. The price point (€10K-100K per deployment for
the firewall, €100K-1M for sovereign governance) is justified
by the structural elimination of attack classes that traditional
products can only mitigate.

---

*Filed April 12 2026. biMesh enterprise networking architecture.
The architecture is specified and referenced from Book 2 Chapter
4. The deployment path is documented. The cost is approximately
zero above existing infrastructure. The security guarantee is
structural: the internal network is unreachable because the
physical connection does not exist, not because the firewall
rules are correct.*

*License: MIT.*
