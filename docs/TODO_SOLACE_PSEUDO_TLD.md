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
