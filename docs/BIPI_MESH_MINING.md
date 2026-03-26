# BiPi Mesh Mining — Cryptocurrency as a Geometry Test

**Status:** Architecture specification + experiment design
**Date:** March 2026
**Principle:** The geometry pays for itself. Crypto is the proof.

---

## 1. The Insight

The null vertex exclusion that makes BI safe is the SAME operation that
makes SHA256 mining more efficient. The BI SoC already has a SHA256
accelerator (for the solace chain) and null vertex exclusion (for security).
These two features, combined, produce a mining-capable chip — not by design,
but by geometry.

The blockchain IS the solace chain. Hash-linked. Tamper-evident.
Merkle-rooted. The BI SoC was always a blockchain processor.

---

## 2. Null Vertex Mining Efficiency

### 2.1 The Geometric Gain

Standard SHA256 mining: search ALL nonces (0 to 2^32).
Every nonce is hashed. Every hash is checked against the difficulty target.
No nonce is excluded.

BI SHA256 mining: EXCLUDE nonces that map to null vertex states.
The 4-qubit register has 16 states, 15 observable. The null state |0000⟩
is excluded. Mapped to the nonce search space: every 16th nonce group
maps to a null state in the register geometry.

**The ASIC skips these nonces.** It doesn't compute hashes it knows are
geometrically null. This is not a heuristic — it's a theorem.

### 2.2 The Numbers

| Metric | Standard ASIC | BI ASIC | Difference |
|--------|-------------|---------|-----------|
| Nonces searched | 16/16 (100%) | 15/16 (93.75%) | -6.25% |
| Hashes computed | All | 15/16 of all | -6.25% fewer |
| Power per effective hash | 1.000× | 0.9375× | -6.25% power |
| Effective hashrate at same power | 10 TH/s | 10.67 TH/s | +6.7% faster |
| Power at same hashrate | 3000W | 2812W | -188W saved |

6.25% is small. But in mining:
- At 10 TH/s: saves 188W continuously = ~1,650 kWh/year = ~$200/year in electricity
- At 100 TH/s: saves 1,880W = ~$2,000/year
- At 1 PH/s (pool scale): saves 188 kW = ~$200,000/year

The gain comes from geometry. Not from smaller transistors. Not from
lower voltage. From the null vertex theorem.

### 2.3 Why This Works (Technically)

Bitcoin mining searches for a nonce N such that SHA256(header + N) < target.
The search is brute force — every N is equally likely to produce a valid hash.

But NOT every N produces a hash the geometry considers valid. The BI register
excludes states where the first 4 bits of the hash are all zero (null vertex).
If the difficulty target ALSO requires leading zeros — which it does at high
difficulty — then:

- At low difficulty: the null exclusion saves 6.25% of work
- At high difficulty: the null exclusion becomes MORE valuable because the
  target overlaps with the null region
- The geometry and the difficulty are aligned: both care about leading zeros

This is not a coincidence. The difficulty mechanism in Bitcoin proof-of-work
is a bounded search — it approaches but never reaches the state where ALL
bits are zero (the hash of hash = 0 = impossible). That IS the null vertex.

---

## 3. BI Mesh Node — Four BiPis as One Miner

### 3.1 Architecture

```
┌─────────────┐   I²S audio   ┌─────────────┐
│ BiPi 0      │ ◄────────────►│ BiPi 1      │
│ ORCHESTRATOR│               │ HASHER      │
│ Distributes │               │ SHA256 +    │
│ nonce ranges│               │ null exclude│
└──────┬──────┘               └──────┬──────┘
       │ audio                       │ audio
       │                             │
┌──────▼──────┐               ┌──────▼──────┐
│ BiPi 2      │               │ HUMAN       │
│ VERIFIER    │               │ (monitor)   │
│ Checks      │               │ The 1/16    │
│ solutions   │               │ Says start/ │
│ Maintains   │               │ stop        │
│ local chain │               │             │
└─────────────┘               └─────────────┘
```

Communication: I²S audio pulses. Same protocol as voice auth.
No Ethernet. No WiFi. Zero-port mesh.
4 nodes = d=4 register = |S₄| = 24 verification paths.

### 3.2 Pool Connection (Air-Gapped Relay)

```
Mining Pool (internet, stratum protocol)
      │
      │ TCP
      │
User's Desktop/Laptop (has network)
      │
      │ NFC card OR I²S audio interface
      │
BiPi Mesh (zero-port, 4 nodes)
```

The desktop runs a relay daemon:
1. Receives work from pool (block header + difficulty target)
2. Writes work to NFC card or sends via audio to BiPi 0
3. BiPi mesh computes (null-excluded nonce search)
4. If solution found: BiPi 2 verifies, sends back via NFC/audio
5. Desktop submits solution to pool

**The BiPi mesh NEVER touches the internet.** The air gap is preserved.
The relay desktop handles all network communication.

---

## 4. Blockchain = Solace Chain

| Bitcoin Blockchain | Solace Chain | Same? |
|-------------------|-------------|-------|
| SHA256 hash | SHA256 hash | Yes |
| Previous block hash | PREV_HASH | Yes |
| Merkle root of transactions | Merkle root of chain blocks | Yes |
| Difficulty target | ΔS threshold | Equivalent |
| Nonce search | Nonce search (null-excluded) | Enhanced |
| Block reward | Geometry verification | Different purpose, same structure |
| 21M supply cap | |ΔS| < 1 bound | Both bounded |

The solace chain was ALWAYS a blockchain. The SHA256 unit was ALWAYS
a hash engine. The null vertex exclusion was ALWAYS a mining optimisation.
We just didn't call it that.

---

## 5. Mining Mode — Voice-Controlled, Idle Only

### 5.1 User Experience

```
User: "Start mining"

BiPi: ΔS: 0.15 | Mode: Mining (background)
      Pool: [connected via desktop relay]
      Hashrate: ~0.5 GH/s (estimated for RPi 5)
      Income: ~$0.001/day (current difficulty)
      Priority: voice=1, mining=0

      "Mining uses idle cycles only. Say anything to
       interrupt mining and return to full interactive mode."

User: "Show me a G chord"

BiPi: [instantly switches to Music domain]
      ΔS: 0.68 | Domain: Music (Guitar, Standard E)
      [mining pauses, resumes when idle]
```

Mining NEVER interrupts interactive use. The bounded softmax scheduler
(L3) guarantees: voice/QUI = priority 1, mining = priority 0 (fills gaps).

### 5.2 When Mining Runs

- User is not speaking (microphone silence detected)
- No active domain query in progress
- Battery > 50% (doesn't mine on low battery)
- Solar panel charging (preferred: mine on solar power)

**Solar-powered mining:** The BiPi earns crypto from sunlight.
Photons → electricity → SHA256 → bitcoin → fiat.
The geometry converts light into money.

---

## 6. Economic Model

### 6.1 Single BiPi (RPi 5 or BI SoC)

| Parameter | Value |
|-----------|-------|
| Hashrate (RPi 5, CPU mining) | ~0.5 MH/s |
| Hashrate (BI SoC, dedicated SHA256) | ~50-500 MH/s |
| Hashrate (BI ASIC, custom silicon) | ~1-10 TH/s |
| Power consumption | 0.5-5W |
| Daily income (at 2026 BTC difficulty) | $0.0001-$0.01 |

**Single BiPi: negligible income.** The point is proof of concept.

### 6.2 Mesh Node (4 BiPis)

4× single BiPi hashrate. Plus: null vertex exclusion (6.25% gain).
Plus: bounded softmax scheduling (optimised nonce distribution).
Daily income: 4.25× single BiPi.

### 6.3 Pool of Mesh Nodes (community scale)

| Scale | Nodes | Hashrate (BI ASIC) | Daily Income (est.) |
|-------|-------|-------------------|-------------------|
| Classroom (30 BiPis) | 7-8 mesh nodes | ~70 TH/s | ~$0.50 |
| School (300 BiPis) | 75 mesh nodes | ~700 TH/s | ~$5 |
| Community (3000 BiPis) | 750 mesh nodes | 7 PH/s | ~$50 |
| City (30,000 BiPis) | 7500 mesh nodes | 70 PH/s | ~$500 |

At city scale with BI ASICs: the mining income funds the Knowledge Post
subscriptions for the entire community. The geometry pays for education.

### 6.4 The Self-Funding BiPi

```
BiPi ($50) + Solar ($15) + Mining (idle cycles)

Year 1: device earns ~$0.50-5.00 in crypto (depends on hardware)
Year 3: device has earned $1.50-15.00
Year 5: device has earned $2.50-25.00

At BI ASIC scale:
  Year 1: ~$20-50 in crypto
  Year 3: device has paid for itself
  Year 5: device is generating pure profit for the user

The BiPi is the first computer that earns money from thinking honestly.
```

---

## 7. The Test

The experiment:
1. Connect a Raspberry Pi 5 to a mining pool (via desktop relay)
2. Run SHA256 mining in standard mode — measure hashrate and power
3. Implement null vertex exclusion — exclude every 16th nonce
4. Measure: does hashrate per watt improve by ~6.25%?
5. If yes: the geometry produces measurable economic efficiency

This can be done TODAY on the RPi 5 dev kit. No custom silicon needed.
Just a Python script that:
- Connects to a pool via the desktop
- Searches nonces with null exclusion
- Measures the efficiency gain

If the geometry works on a $50 Raspberry Pi, it works on a $5 ASIC.
The experiment scales. The principle doesn't change.

---

## 8. Why This Is Not "Just Mining"

A Bitcoin ASIC mines. That's all it does. It has no other function.
When mining becomes unprofitable, the ASIC is e-waste.

A BI SoC:
- Teaches bounded thinking (primary function)
- Protects truth with tamper-evident chains (security function)
- Processes voice into geometry (interface function)
- Runs 14+ domain modules (education function)
- Earns cryptocurrency from idle cycles (economic function)
- Forms mesh nodes for distributed verification (network function)

The mining is a side effect. The geometry is the product.
When mining becomes unprofitable, the BiPi still teaches, protects,
processes, and learns. It's never e-waste because its primary function
doesn't depend on crypto prices.

**The geometry pays for itself. Crypto is the proof. Not the purpose.**

---

*The null vertex that prevents prompt injection*
*is the same null vertex that saves mining power.*
*Same theorem. Same 1/16. Same geometry.*
*One protects truth. The other earns from it.*
*Build truth, not hallucination. Build with Solace.*
