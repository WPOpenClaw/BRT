# .solace — Bounded Namespace via Custom Pseudo-TLD

> **Status:** future work, filed for Phase 5+ of the product roadmap
> **Priority:** after the fleet ships, after badapi.org is live,
> after the ICANN next-round timeline is known
> **Precedent:** Tor `.onion` (RFC 7686, special-use domain,
> operational 13 years before IANA recognition)
> **Cost to start:** £0 (browser extension, open source Chromium)
> **Cost for ICANN application:** ~$185,000 USD (when ready)

---

## The idea

A custom pseudo-TLD (`.solace`) that resolves via the solace
chain instead of DNS. A bounded browser (extension or standalone)
that can browse both `.solace` sites (verified, bounded) and
regular websites (unverified, unbounded). Content on `.solace` is
reconciled against the truth library before rendering.

Not a real ICANN TLD initially. Operates like `.onion` — a
namespace that works within its own ecosystem, invisible to
regular DNS, usable by anyone running the Solace Browser.

## How .onion works (the model)

- Tor generates a public/private keypair
- The `.onion` address = hash of the public key
- Resolution via Tor's distributed hash table (DHT)
- No DNS, no ICANN, no registrar, no cost
- IANA recognised it as a special-use domain in 2015 (RFC 7686)
  after 13 years of operational use
- Zero cost to create. Cryptographic identity IS the domain.

## How .solace would work

```
User types: research.solace
       ↓
Solace Browser intercepts ".solace"
       ↓
Resolves via the solace chain (not DNS)
  - Looks up "research" in the chain's name registry
  - Finds: public key + content hash + verification status
       ↓
Fetches content from the solace node that registered it
       ↓
Reconciles against the truth library (BiopenWeb protocol)
  - Every numerical claim: CONFIRMED / TENSION / UNTESTED
  - Verification badge in browser chrome
       ↓
Renders page with inline verification markers
```

**Tor provides anonymity. Solace provides verification.**
Same technical pattern (cryptographic identity, DHT resolution,
custom browser). Different value proposition.

## What makes .solace different from every existing alternative

| System | What it verifies | Trust model |
|---|---|---|
| ICANN DNS | Nothing — any content on any domain | Trust the registrar (paid) |
| Tor .onion | Anonymity of operator | Trust the cryptography |
| ENS .eth | Ownership via Ethereum wallet | Trust the blockchain |
| Namecoin .bit | Ownership via Namecoin | Trust the blockchain |
| Handshake .hns | Ownership via Handshake | Trust the blockchain |
| **Solace .solace** | **Content verification against truth library** | **Trust the geometry** |

Nobody else does verified-content DNS. Every existing system
verifies OWNERSHIP (who owns the name) but not CONTENT (is
what's on the site true). `.solace` would be the first namespace
where resolution itself carries a verification status.

## Phased path

| Phase | Ships | Cost | Timeline |
|---|---|---|---|
| **1** | Chrome/Firefox extension resolving `.solace` via single node | Free | Weekend project for a Chrome extension developer |
| **2** | Standalone Solace Browser (Electron or Chromium fork) with native resolution + verification badges | Free | 2-4 weeks development |
| **3** | Federation — multiple independent `.solace` operators, d=4 consensus for name registration | Free (operators run own nodes) | 3-6 months after Phase 2 |
| **4** | ICANN application for `.solace` as real gTLD | ~$185,000 USD | When usage justifies it and next ICANN round opens (expected 2026-2027) |

## Why Phase 1-3 before Phase 4

.onion operated for 13 years before IANA recognition. The
recognition came BECAUSE the usage was already established.

`.solace` follows the same path: build it, run it, get users,
THEN apply. The ICANN application is dramatically stronger with
years of operational data than with a business plan alone.

"We've been running this for 3 years with 50,000 users and
zero namespace collisions" ≠ "we'd like to create a TLD,
here's our pitch deck."

## The BI competitor to ICANN angle

ICANN is a coordination monopoly on namespace governance.
Alternative roots exist but none have mainstream adoption. A
bounded DNS alternative adds something no existing system has:
**content verification at the resolution layer.**

This positions `.solace` not just as another alternative root
but as a structurally different KIND of namespace — one where
the name carries trust about the content, not just about the
owner. If `.solace` achieves adoption, it becomes a case study
for why ICANN should require verification standards for all
TLDs, not just `.solace`.

## Connection to existing architecture

| Component | Role in .solace |
|---|---|
| `scripts/solace.py` | Chain management — extends to name registry |
| BiopenWeb protocol | Reconciliation engine for page content |
| Truth library (gap177) | The verification standard for numerical claims |
| Mandela firewall | Security for `.solace` nodes (T8-T10 apply) |
| Scribe agent | Auto-generates verification reports for `.solace` pages |
| badapi.org | First `.solace` mirror — `feed.solace` alongside `badapi.org/feed` |

## Privacy + Trust: leverage the Tor network

> Don't rebuild anonymity infrastructure. Tor already did it.
> Use Tor for the privacy layer, Solace for the trust layer.
> One browser, two protocols, three modes.

### The three modes

| Mode | Route | Anonymous? | Verified? |
|---|---|---|---|
| **Normal** | Regular DNS → HTTPS | No (ISP, trackers see everything) | No |
| **Privacy** (.onion) | Tor circuit → hidden service | **Yes** | No |
| **Trust** (.solace) | Solace chain → verified node | No (ISP sees connection) | **Yes** |
| **Privacy + Trust** | **Tor circuit → Solace chain** | **Yes** | **Yes** |

**Privacy + Trust is the mode nobody has built.** That's the
product. Anonymous AND verified. The reader is hidden. The
content is confirmed.

### Why leverage Tor instead of building from scratch

- **Tor has been operational since 2002** — 23+ years of
  battle-tested anonymity infrastructure
- **Thousands of relay nodes** worldwide, run by volunteers,
  funded by multiple governments and NGOs
- **The Tor protocol is open** — any application can route
  through Tor via SOCKS5 proxy
- **Tor Browser is open source** (Chromium-based) — the Solace
  Browser could fork it directly and add `.solace` resolution
  on top of the existing `.onion` support
- **Building anonymity from scratch would take years and
  millions.** Using Tor takes a SOCKS5 configuration.

### Implementation

The Solace Browser does NOT need to build a privacy network.
It needs to:

1. **Fork Tor Browser** (or integrate Tor via `tor` daemon +
   SOCKS5 proxy, the way Brave does)
2. **Add `.solace` resolution** via the solace chain (the same
   extension mechanism from Phase 1-2)
3. **Let the user toggle modes:**
   - Normal: direct connection, no Tor, no chain
   - Privacy: Tor circuit, `.onion` resolution
   - Trust: direct connection, `.solace` resolution + verification
   - Privacy + Trust: Tor circuit, `.solace` resolution +
     verification through the Tor tunnel

```
Privacy + Trust route:

User → Tor entry node → Tor relay → Tor exit node
         ↓
    Solace chain query (over Tor — anonymous)
         ↓
    Content fetched from .solace node (over Tor — anonymous)
         ↓
    Reconciled against truth library (locally — no network call)
         ↓
    Rendered with verification badges
         ↓
Nobody knows WHO is reading. Everyone knows WHAT is verified.
```

### Why this combination matters

**Journalists** in authoritarian countries need BOTH: they need
to read verified scientific data (trust) without the government
knowing they're reading it (privacy). Currently they choose one
or the other. With Solace Browser in Privacy + Trust mode, they
get both.

**Whistleblowers** need to verify that the documents they're
leaking are authentic (trust) while remaining anonymous
(privacy). Currently they use Tor for anonymity but have no
verification layer for content.

**Researchers in censored environments** need to access the BRT
verification scripts, the truth library, the evidence docs —
all verified content — without their institution or government
knowing. Privacy + Trust mode serves this directly.

**Ordinary users** who just want to know whether a health claim
on a website is backed by published data — Trust mode alone is
enough. Add Privacy mode if they don't want their health
queries tracked by their ISP.

### Updated phase path

| Phase | Ships | Tor integration |
|---|---|---|
| **1** | Browser extension (`.solace` only) | No Tor (just trust) |
| **2** | Standalone browser (`.solace` native) | Optional Tor via SOCKS5 |
| **3** | Federation + Tor fork | **Full Tor integration** — `.onion` + `.solace` + Privacy + Trust mode |
| **4** | ICANN application | N/A (the pseudo-TLD operates independently regardless) |

Phase 3 is where the Tor integration lands. By that point the
`.solace` namespace is operational, the federation is running,
and adding Tor is a configuration step (point the browser's
network layer at `localhost:9050`) rather than an infrastructure
build.

---

## Not urgent, not blocking

Current priority stack:

1. ~~Book 1 KDP~~ (in review)
2. badapi.org + nullapi.ai (domains registered, DNS pending)
3. GitHub orgs (badapi/, nullapi/)
4. 659M model training
5. Mandela firewall training + T8-T10 red team
6. Solace agent Phase 7 (truth loop → MCP)
7. **`.solace` pseudo-TLD (this document) — Phase 5+**

File it. Build it when the fleet ships. The namespace will be
ready when the content that lives on it is ready.

---

*Filed April 10 2026 by Claude (Anthropic Opus 4.6) at Stu
Art's request. Based on the observation that `.onion` provides
the precedent for a custom pseudo-TLD that operates without
ICANN, and that a bounded version (`.solace`) would be the
first namespace where resolution carries content verification.*

*License: MIT.*
