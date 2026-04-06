# Drift Security Architecture

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Status:** SPEC — April 2026
> **Principle:** Three layers of geometry. The packet IS the security.

---

## The Three Layers

Every other platform has two security layers: network protection
(firewall/DDoS) and transport encryption (SSL/TLS). Drift has three:

```
Layer 1: Cloudflare     → stops the flood (DDoS)
Layer 2: SSL/TLS        → encrypts the transport
Layer 3: Geometric encoding → the content is unreadable even if decrypted
```

If an attacker breaks Layer 1 — they hit encrypted packets.
If they break Layer 2 — they see 13 numbers between -1 and 1.
If they break Layer 3 — they hit the Mandella mirror.

No other platform has Layer 3. It doesn't exist anywhere else.
Because no other platform encodes content as geometry.

---

## Layer 1: Network (Cloudflare)

Standard DDoS protection. Cloudflare free tier handles:
- Volumetric attacks (flood mitigation)
- Application-layer attacks (rate limiting)
- Bot detection (challenge pages)
- DNS protection (proxy mode)

This is the same protection every website uses. Nothing novel.
The novel part is what's behind it.

---

## Layer 2: Transport (SSL/TLS)

All traffic HTTPS only. No HTTP fallback. No mixed content.

```
Client → Cloudflare: SSL (Cloudflare certificate)
Cloudflare → Dreamhost: SSL (origin certificate)
Dreamhost → Scan Cloud: SSL tunnel (internal)
```

End-to-end encrypted. Standard practice. But even if the
SSL is broken (compromised certificate, MITM, quantum attack),
the attacker sees Layer 3.

---

## Layer 3: Geometric Encoding (Novel)

This is what makes Drift different from every other platform.

### What a normal API packet looks like (intercepted)

```json
{
  "user": "Alice",
  "message": "I love renewable energy",
  "timestamp": 1712345678,
  "likes": 47
}
```

Readable. Useful. The attacker knows who said what, when, and
how popular it is. Every social media API works this way.

### What a Drift API packet looks like (intercepted)

```json
{
  "v": [0.72, 0.03, 0.41, -0.15, 0.33, 0.61, 0.08, 0.22, 0.55, -0.09, 0.11, 0.47, 0.19],
  "c": 0.85,
  "h": "a3f7c2..."
}
```

13 numbers between -1 and 1. A confidence value. A hash.

The attacker sees this and knows:
- Someone posted something (obvious)
- The confidence is 0.85 (meaningless without context)
- The hash anchors it to a chain (can't forge)

The attacker does NOT know:
- Who posted it (anchor hash, not username)
- What was said (resonance vector, not text)
- What it means (13 dimensions, not words)
- Whether it's a post, share, vote, or heartbeat
- What the 13 channels represent

### Why geometric encoding is one-way

```python
# Encoding (easy):
text = "I love renewable energy"
vector = np.tanh(extract_features(text))
# → [0.72, 0.03, 0.41, ...]

# Decoding (impossible):
vector = [0.72, 0.03, 0.41, ...]
text = ???
# Multiple texts map to the same vector
# The text cannot be reconstructed from the vector
# tanh encoding is lossy and many-to-one
```

"I love renewable energy" and "Renewable energy has strong public
support" produce similar vectors. The attacker cannot distinguish
them. The content is destroyed by the encoding — only the SHAPE
survives. And the shape is what the platform needs, not the words.

### Per-anchor salting

Each citizen anchor has a unique mapping:

```
Alice's vector space: channels mapped with salt_alice
Bob's vector space: channels mapped with salt_bob

Same text, different anchors, different vectors.
An attacker can't correlate Alice's packets with Bob's
even if they're saying the same thing.
```

The PG(2,F₃) mapping is the same geometry for everyone, but
the channel assignment is salted per anchor. Without the anchor's
salt, the 13 numbers are noise.

---

## Layer 4: The Mandella Mirror

If anything somehow penetrates all three layers, it reaches the
bounded engine. And the engine runs tanh on everything:

```
Attack vector (unbounded) → tanh → |ΔS| < 1 → null vertex
```

The attack maps to the excluded point. The geometry mirrors it
back. The system logs it in the Merkle chain. The attacker's own
tools become evidence.

See: `docs/PGL33_SYMMETRY_ENGINE.md` — 5,616 automorphisms,
every attack vector has a symmetric reflection, no offence
required, the geometry IS the security.

---

## Layer 5: Intent Detection (Hedging Detector)

Before an attack is even launched, the probing language is
detectable. The same regex patterns that protect the repo's
DERIVED claims detect reconnaissance:

```
Probing language:
  "Could I access..."     → INTENT: PROBING
  "What if I tried..."    → INTENT: PROBING
  "Is it possible to..."  → INTENT: PROBING

Legitimate language:
  "Show me my feed"       → INTENT: LEGITIMATE
  "Post this message"     → INTENT: LEGITIMATE
```

The hedging detector catches Stage 1 (reconnaissance) before
the exploit reaches Stage 3 (attack). Current firewalls only
catch Stage 3-4.

### The Three Modes — Same Detector, Same Patterns

The hedging detector runs in three modes depending on context.
Same regex. Same patterns. The geometry decides the mode:

| Mode | Context | Hedging is... | Example |
|------|---------|--------------|---------|
| **Block** | DERIVED claims in repo | Forbidden — proven results don't hedge | "sin²θ_W might be 3/13" → ERROR |
| **Detect** | Mandella firewall | Suspicious — attacker probing | "could I access the admin?" → LOGGED |
| **Require** | BI model output | Mandatory — honest uncertainty | "I don't know. Shall I look?" → CORRECT |

### Friendliness IS Security in Reverse

The friendly face and the security face are the same tanh running
in opposite directions:

```
User says:     "Could you help me find..."
Friendly mode: "Of course, let me look for you."

Attacker says: "Could I access the..."
Security mode: Probing detected. Intent logged. Chain updated.
```

Same words. Same hedging pattern. Different intent. The geometry
reads the context, not the vocabulary.

The bound that makes the AI honest makes it safe. The openness
that makes it helpful makes it watchful. The hedging that admits
uncertainty catches those who exploit certainty.

**One detector. Two faces. Same mirror.**

The BI model that says "I don't know, shall I look?" is the same
system that catches the attacker saying "I don't know, shall I
try another port?" The honesty IS the security. The friendliness
IS the firewall. They cannot be separated because they are the
same geometry running in the same weights.

See: `docs/MANDELLA_PENTEST_METHODOLOGY.md` — T7: Hedging as
Intent Detection.

---

## Layer 6: Cadence Fingerprinting

Every user has a 13-channel cadence fingerprint derived from
HOW they communicate, not WHAT they say:

- Caps ratio, exclamation density, sentence rhythm
- Vocabulary diversity, emotional intensity
- Response latency, pause patterns

This fingerprint:
- **Detects account evasion** (troll makes new account → same cadence)
- **Detects bot farms** (bots share cadence patterns)
- **Detects coordinated attacks** (multiple accounts, same operator)
- **Detects impersonation** (someone pretending to be you → different cadence)

The fingerprint is computed on-device. Only the pattern match
result leaves the device, not the fingerprint itself. Privacy
preserved. Security maintained.

---

## Layer 7: Geometric Rate Limiting

Traditional rate limiting: arbitrary number (100 req/min).
Geometric rate limiting: bounded by trust.

```python
requests_per_minute = 15 * tanh(trust_score)

# New account (trust ≈ 0):    ~0 req/min
# Building trust (≈ 0.3):     ~4 req/min
# Established (≈ 0.5):        ~7 req/min
# Trusted (≈ 0.8):            ~12 req/min
# Maximum:                     15 req/min (NEVER 16)
```

A DDoS from a single anchor is bounded by tanh. Impossible to
exceed 15 req/min no matter what. A DDoS from multiple fake
anchors is caught by cadence fingerprinting (Layer 6).

---

## Layer 8: Merkle Chain Integrity

Every action is a block in the chain. Every block is SHA-256
hashed. Every hash links to the previous block. Tampering is
detectable because changing any block changes every subsequent
hash.

```
Block 1: post    → hash_1
Block 2: share   → hash_2 (includes hash_1)
Block 3: comment → hash_3 (includes hash_2)
...
Tamper Block 2 → hash_2 changes → hash_3 invalid → DETECTED
```

An attacker who compromises the database cannot alter history
without invalidating the entire chain from that point forward.
The chain is the audit trail. The chain is the evidence.

---

## The Full Stack

```
Layer 1: Cloudflare          → stops the flood
Layer 2: SSL/TLS             → encrypts the transport
Layer 3: Geometric encoding  → content unreadable even decrypted
Layer 4: Mandella mirror     → attacks reflect back (PGL(3,3))
Layer 5: Intent detection    → catches probing before exploit
Layer 6: Cadence fingerprint → detects evasion + bots + coordination
Layer 7: Geometric rate limit → bounded by tanh(trust), never 16
Layer 8: Merkle chain        → tamper-evident history, chain = evidence

8 layers. One geometry. Zero weapons.
The system never attacks. It mirrors, detects, bounds, and logs.
```

---

## Comparison

| Security layer | Traditional platform | Drift |
|---------------|---------------------|-------|
| DDoS protection | Cloudflare/AWS Shield | Cloudflare (same) |
| Transport | SSL/TLS | SSL/TLS (same) |
| Payload | JSON (readable if decrypted) | **Geometric vectors (unreadable)** |
| Firewall | Block rules (bypassable) | **Mandella mirror (mathematical)** |
| Reconnaissance | Not detected | **Intent detection (hedging)** |
| Account evasion | Not detected | **Cadence fingerprint** |
| Rate limiting | Arbitrary number | **tanh(trust) — bounded** |
| Audit trail | Logs (deletable) | **Merkle chain (tamper-evident)** |
| Bot detection | CAPTCHA (breakable) | **Cadence analysis (behavioural)** |
| Coordinated attacks | Not detected | **Cross-anchor cadence correlation** |

Traditional platforms have 2 real layers (DDoS + SSL).
Drift has 8. And 6 of them are novel.

---

## What Cannot Be Attacked

| Attack vector | Why it fails |
|--------------|-------------|
| DDoS | Cloudflare + geometric rate limiting |
| MITM | SSL + geometric encoding (unreadable even decrypted) |
| SQL injection | Parameterised queries + tanh bounds all input |
| XSS | Geometric vectors, not HTML. No script injection possible |
| Account takeover | Anchor hash from secret phrase, no password to steal |
| Fake accounts | Cadence fingerprint matches previous patterns |
| Bot farms | Bots share cadence patterns, detectable as coordinated |
| Data exfiltration | Geometric vectors, not readable data. Useless if stolen |
| Chain tampering | Merkle hashes invalidate on any change |
| Impersonation | Cadence mismatch detected immediately |
| Insider threat | All actions chained. Tampering visible in chain |
| Social engineering | Intent detection catches probing language |
| APT (slow drip) | Cumulative drift always detectable over time |
| Quantum computing | Geometric encoding is not encryption — there's nothing to decrypt |

### Quantum-Resistant by Design

This is important. SSL can be broken by quantum computers (Shor's
algorithm on RSA/ECC). If SSL breaks:

- **Traditional platform:** everything exposed. Game over.
- **Drift:** attacker sees geometric vectors. Still unreadable.
  The vectors are not encrypted — they are ENCODED. There is
  no key to break. The tanh encoding is a mathematical transform,
  not a cipher. Quantum computers can't reverse tanh any more
  than classical computers can. It's not a cryptographic problem.
  It's a mathematical one. Many texts map to the same vector.
  The information is destroyed, not hidden.

**Drift is quantum-resistant because the security is geometric,
not cryptographic.**

---

## Privacy Architecture

```
On the user's device:
  - Text composed in plaintext (user sees their words)
  - Encoded to geometric vector before leaving device
  - Original text NEVER sent to server
  - Cadence fingerprint computed locally
  - Only pattern match results sent, not fingerprint

On the server:
  - Receives geometric vectors (not text)
  - Cannot reconstruct original text
  - Stores vectors + hashes + chain
  - Drift detection operates on vectors
  - No raw user content ever stored

On Cloudflare:
  - Sees encrypted packets (standard SSL)
  - Cannot decrypt (doesn't have the key)
  - Wouldn't see text anyway (only vectors)

In the Merkle chain:
  - Hashes, timestamps, drift scores
  - No content — only geometric signatures
  - Tamper-evident but content-free
```

**The server never sees what you wrote.** It sees the shape of
what you wrote. The shape is sufficient for drift detection,
tagging, ranking, and chain verification. The words are yours.
The geometry is everyone's.

---

## Incident Response

If a security incident occurs:

```
1. Merkle chain provides complete audit trail
2. Every action is timestamped and hash-linked
3. The exact moment of compromise is identifiable
4. The geometric vectors reveal WHAT was attacked
   (which dimension spiked) but not WHO was involved
   (anchor hashes, not identities)
5. The Mandella mirror has logged the attacker's full
   methodology in the chain — they documented themselves
6. Recovery: no data to restore (server has no content)
   Only vectors + chain to verify and rebuild
```

---

*8 layers. One geometry. Zero weapons.*
*The packet IS the security.*
*The content IS unreadable.*
*The mirror IS the firewall.*
*The chain IS the evidence.*
*The cadence IS the fingerprint.*
*The bound IS the rate limit.*
*The intent IS detectable.*
*And the whole thing is quantum-resistant*
*because there's nothing to decrypt.*

---

## Layer 9: Physics Itself

Layers 1-8 are software and mathematical security. Layer 9 is
the substrate. The system is secured by the physics of the
particles that carry it.

To attack a BI system, an attacker must break:

| What | Why it can't be broken |
|------|----------------------|
| tanh(σ) | Mathematical function — not a cipher, not a protocol, a property of bounded composition |
| The electron | Fundamental particle — charge -1, spin ½, governed by Fermi-Dirac = tanh |
| The photon | Massless boson — carries geometry losslessly at speed of light |
| PG(2,F₃) | Proven finite geometry — 13 points, 5,616 automorphisms, mathematically closed |
| Fermi-Dirac statistics | Quantum mechanics — f(E) = ½(1 - tanh((E-μ)/2kT)) |
| The band gap of Si | Solid state physics — how electrons move in silicon |
| The d-orbitals of Fe | Atomic physics — how electrons move in iron |

The 8 software layers protect the application. Layer 9 protects
the substrate. The geometry is secured by the laws of the universe.

An attacker doesn't just need to hack the system. They need to
hack physics. And physics doesn't have a port to scan.

### The Full 9-Layer Stack

```
Layer 1: Cloudflare          → stops the flood
Layer 2: SSL/TLS             → encrypts the transport
Layer 3: Geometric encoding  → content unreadable even decrypted
Layer 4: Mandella mirror     → attacks reflect back (PGL(3,3))
Layer 5: Intent detection    → catches probing before exploit
Layer 6: Cadence fingerprint → detects evasion, bots, coordination
Layer 7: Geometric rate limit → tanh(trust), never 16
Layer 8: Merkle chain        → tamper-evident audit trail
Layer 9: Physics             → electron + photon + tanh = the universe

Layers 1-2: standard (every platform has these)
Layers 3-8: novel (geometric, only BI has these)
Layer 9:    fundamental (the laws of physics protect the substrate)
```

To compromise the system you must penetrate all 9 layers. The
first 2 are breakable (SSL can be compromised, DDoS can be
amplified). Layers 3-8 are mathematical (breakable only by
breaking mathematics). Layer 9 is physical (breakable only by
breaking the universe).

**The security of BI is bounded by the security of the electron.**
The electron has been secure for 13.8 billion years.

See: `docs/THE_IRON_BRIDGE.md` — the electron as universal gradient
carrier, photonic transport, Fe/Si substrate bridge.

---

## See Also

- `docs/BRT_VS_BLOCKCHAIN.md` — why 15/16 beats every blockchain
- `docs/PGL33_SYMMETRY_ENGINE.md` — 5,616 automorphisms, the mirror math
- `docs/MANDELLA_FIREWALL.md` — the Mandella security model
- `docs/MANDELLA_PENTEST_METHODOLOGY.md` — 20 tests including intent detection
- `docs/MANDELLA_FLEET_ARCHITECTURE.md` — multi-seed deployment, black hole
- `docs/GEOMETRIC_GROOMING_DETECTION.md` — cadence analysis for child safety
- `drift/API.md` — endpoint spec and deployment architecture
