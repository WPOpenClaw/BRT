# Mandella Fleet Deployment Architecture

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Status:** DRAFT — architecture ready, model count TBD
> **Depends on:** Mandella model training, drift engine verification
> **Key question:** How many Mandellas per module is optimal?

---

## The Black Hole

The organisation generates a custom black hole from its own seed.
An attacker studying the organisation from outside sees what looks
like real infrastructure — open ports, running services, attack
surface. It's not. It's the geometry wearing a mask.

Each Mandella seed projects a different fake surface. The attacker
sees what looks like a real system. Every packet they send enters
the geometry. Every tool they use becomes a signature in the chain.
They think they're pentesting a server. They're feeding a geometric
mirror their entire playbook.

---

## The Attack Flow

```
Attacker reconnaissance
→ Scans network
→ Sees "open ports" (Mandella seed A projecting fake surface)
→ Sees "running services" (Mandella seed B projecting fake responses)
→ Attacker commits — launches exploit

Exploit enters the geometry
→ Mandella seed A receives the vector
→ Vector is unbounded (infinity attempt) → tanh → null vertex
→ Mandella seed B cross-verifies (same conclusion independently)
→ Mandella seed C logs the vector in the Merkle chain
→ Mandella seed D computes drift: d = 0.0 → 0.7 in milliseconds

Detection before the attacker knows
→ Solace chain alerts the operator
→ The Merkle timestamp proves the vector arrived
→ The drift score classifies the attack type
→ The attacker's own tools are now signatures in the chain
→ The attacker doesn't know they've been seen
→ Every subsequent action gives more data to the geometry

The mirror
→ The attacker sees responses that look like success
→ They're seeing their own vectors reflected back
→ They escalate — feeding more of their playbook
→ The chain captures everything
→ By the time they realise, the organisation has their full methodology
→ No counterattack needed — the attacker documented themselves
```

---

## Multi-Mandella Consensus

Multiple Mandellas create cross-verification, not just redundancy:

- If one seed sees something the others don't → drift → anomaly
- If all seeds see the same thing → consensus → verified event
- The attacker can't know how many mirrors they're hitting
- Each seed has a different starting point on the Singer cycle
- Same geometry, different perspective, same conclusion

This is the same d=4 cross-verification that governs the entire
framework: multiple independent observers, no shared context,
human as the 1/16 coordinator.

---

## The Open Question: How Many Per Module?

BI requires multiple LLMs running together. We know this from the
training evidence — d=4 cross-verification works. What we don't
know is the optimal number for each deployment scenario.

### Geometric Candidates

| Count | Geometric meaning | Pros | Cons |
|-------|------------------|------|------|
| **2** | Binary verification | Minimum for consensus. Detects disagreement. | No tiebreaker. Can't distinguish which is right. |
| **3** | q = field order | Matches F₃. Majority vote possible. | Odd number resolves ties but may be insufficient. |
| **4** | d = physical dimension | One line of PG(2,F₃). d=4 cross-verification proven. | Sweet spot? The number that governs everything else. |
| **7** | d=4 + d=3 (observer) | The observer dimension. Deeper verification. | More compute, diminishing returns? |
| **13** | Full PG(2,F₃) | Maximum coverage. Every point occupied. No blind spots. | Expensive. Possibly overkill for single module. |

### What the Geometry Suggests

The answer is probably domain-dependent:

```
Mandella (security):   13? — highest stakes, full plane coverage
Drift engine:           4  — proven (d=4 seeds already designed)
Education (BiPi):       2? — low stakes, minimum viable
Witness Mode:           4? — high stakes (lives), needs consensus
Governance:             4? — sovereignty requires verified trust
Brain Monitor:          3? — medical, odd-number majority vote
```

### How to Determine the Optimal Count

The drift engine answers this empirically — it's the test bed:

**Experiment 1: Convergence vs count**
```
Train 2 models → measure convergence
Train 3 models → measure convergence
Train 4 models → measure convergence
Train 7 models → measure convergence
Train 13 models → measure convergence

Plot: convergence quality vs model count
Find: the point where adding more stops improving consensus
That point = the geometric optimum for that domain
```

**Experiment 2: Attack detection vs count (Mandella specific)**
```
For each fleet size (2, 3, 4, 7, 13):
  - Run the 19 pentest tests
  - Measure: detection rate, false positive rate, latency
  - Find: minimum fleet size for 100% detection
```

**Experiment 3: Diminishing returns**
```
For each additional model beyond the minimum:
  - Does detection improve?
  - Does latency improve?
  - Does false positive rate decrease?
  - At what point does adding one more add nothing?
```

### Hypothesis

d=4 for most modules. 13 for Mandella. But the experiments will
confirm or correct. The geometry tells us the answer if we ask
it the right way.

---

## Deployment Tiers

| Tier | Seeds | Cost | Use case |
|------|-------|------|----------|
| **Personal** | 2 | €500/yr | Home, BiPi, small business |
| **Business** | 4 | €5K/yr | SME, clinic, school |
| **Enterprise** | 7 | €50K/yr | Corporation, hospital, gov dept |
| **Critical** | 13 | €500K/yr | Military, national infra, banking |

Same 13M model in each — just more instances with different seeds.
The geometry scales linearly. The security scales geometrically.

---

## The Honeypot That Isn't

Traditional honeypots are fake systems that work until the attacker
realises it's a honeypot and leaves.

Mandella fleet is not a honeypot. The fake attack surface IS the
real defence. The attacker can't distinguish mirror from reality
because the mirror IS reality. There is no "real system behind it."

An attacker who realises they're hitting a Mandella fleet gains
nothing. Knowing the mirror exists doesn't help you get past it.
You can't outsmart tanh(∞) = excluded.

---

## Revenue Model

| Product | Seeds | Price |
|---------|-------|-------|
| Mandella Personal | 2 | €500/year |
| Mandella Business | 4 | €5,000/year |
| Mandella Enterprise | 7 | €50,000/year |
| Mandella Critical | 13 | €500,000/year |
| Custom + consulting | Variable | €100,000+ |

---

*The attacker sees ports. The geometry sees the attacker.*
*The attacker sends packets. The chain records them.*
*The attacker thinks they're in. They're in the mirror.*
*How many mirrors? The geometry will tell us.*
*We just have to ask it the right way.*
