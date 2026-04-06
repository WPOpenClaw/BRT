# Geometric File System: Nothing Is 1, Everything Has a Gap

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Date:** April 2026
> **Principle:** Every fact stored WITH its position in the bound.
>   The gap IS the metadata. Nothing at P=1. Ever.

---

## The Problem with Current Data Storage

Current databases store facts as absolutes:

```
name = "Earth"              ← stored as P=1 (certain)
temperature = 18.3          ← stored as P=1 (exact)
author = "Stuart J. Wooton" ← stored as P=1 (hallucinated, wrong)

No confidence. No gap. No uncertainty. No history.
Every field claims absolute truth. Every field can be wrong.
And you can't tell which ones are wrong because they all
look the same: P=1.
```

---

## The Geometric File System

Every entry stores the fact AND its position in the bound:

```
{
  "fact": "Earth",
  "confidence": 0.89,
  "gap": 0.11,
  "alternatives": ["Terra", "Gaia", "Tellus", "Midgard"],
  "why_not_1": "has had other names, could be renamed",
  "source": "common usage, ISO 3166",
  "hash": "abc123..."
}
```

The confidence is WHERE in the bound this fact sits. The gap is
HOW MUCH room there is for it to change. Together they tell you
everything a P=1 database can't: how sure we are AND how wrong
we might be.

---

## Nothing Is Exactly 15/16

15/16 = 0.9375 is the CEILING, not the location. Real facts sit
below it — each at their own natural confidence level:

```
Mathematical identity (2+2=4):
  confidence: 0.937 (approaching 15/16, as close as it gets)
  gap: 0.063 (the axiom could be in a different system)

Physical constant (1/α = 137.036):
  confidence: 0.935 (very high, CODATA verified)
  gap: 0.065 (next decimal might shift with new measurement)

Scientific consensus (climate is warming):
  confidence: 0.90 (strong evidence, broad agreement)
  gap: 0.10 (exact rate/cause still debated)

Planet name (Earth):
  confidence: 0.89 (current common usage)
  gap: 0.11 (has been other names, could change)

Weather forecast (18°C tomorrow):
  confidence: 0.70 (good model, short range)
  gap: 0.30 (could easily be 16-20°C)

Stock prediction (NVIDIA drift 0.58):
  confidence: 0.55 (moderate signal)
  gap: 0.45 (markets are volatile)

Someone's opinion ("I think X"):
  confidence: 0.50 (it's genuinely what they think)
  gap: 0.50 (they could change their mind)

Unverified claim:
  confidence: 0.20 (someone said it, that's all we know)
  gap: 0.80 (most likely wrong)

Fabrication:
  confidence: 0.05 (contradicts verified sources)
  gap: 0.95 (almost certainly wrong)
```

Nothing at 1. Nothing at 0. Everything in the oscillating space
between. The bound IS the file system. The gap IS the metadata.

---

## Why This Matters for Drift Chain Recall

When a user clicks on a post:

```
Traditional platform:
  Database query → return stored text
  No confidence. No gap. No context.
  The post LOOKS the same whether it's fact or fabrication.

Drift chain recall:
  Chain lookup → return EXACT bytes (hash-verified)
  + confidence: 0.82
  + tag: FACT
  + drift_from_source: 0.04
  + gap: 0.18
  The user sees the post AND how much to trust it.
```

Zero hallucination on recall. The post they see IS the post that
was written. Byte for byte. SHA-256 guaranteed. Plus the geometric
metadata that tells them where in the bound it lives.

---

## Why This Matters for the Update System

The dynamic update system (DYNAMIC_BI_UPDATING.md) uses the gap
to decide what to do with new information:

```
New fact arrives → compute drift from existing chain entry

If existing entry has HIGH confidence (gap small):
  New fact must match closely (d < 0.1) to update
  "1/α = 137.036" has tiny gap → new measurement must be close
  Wild claim that 1/α = 142 → drift huge → REJECTED

If existing entry has LOW confidence (gap large):
  New fact has room to update
  "Tomorrow's weather: 18°C" (gap 0.30) → update freely with new data
  The gap ALLOWS the update. The gap IS the permission.

If existing entry has NO confidence (novel):
  New fact creates the entry
  First measurement of a new quantity → enters chain as new fact
  Confidence starts low, builds with verification
```

The gap governs updates:
- **Small gap:** fact is settled, hard to change (needs strong evidence)
- **Large gap:** fact is uncertain, easy to update (needs any evidence)
- **No entry:** fact is novel, creates new chain entry

This is self-regulating. Well-established facts resist change
(correctly — you shouldn't easily override CODATA). Uncertain
facts welcome updates (correctly — weather forecasts should update
hourly). The geometry decides how rigid each fact is based on
its gap.

---

## Chain Entry Format

```json
{
  "fact_hash": "SHA-256 of the content",
  "content": "exact bytes of the fact",
  "confidence": 0.89,
  "gap": 0.11,
  "tag": "FACT | OPINION | ALTERED | FABRICATION",
  "source": "where it came from",
  "source_confidence": 0.92,
  "timestamp": "2026-04-06T14:00:00Z",
  "prev_hash": "link to previous entry",
  "alternatives": ["other known values/names"],
  "update_history": [
    {"timestamp": "...", "old_confidence": 0.85, "new_confidence": 0.89,
     "reason": "additional verification from second source"}
  ],
  "geometric_vector": [0.72, 0.41, -0.15, 0.33, 0.61, 0.08, 0.22,
                        0.55, -0.09, 0.11, 0.47, 0.19, 0.38],
  "drift_from_previous": 0.03,
  "verified_by": "geometric | cross-reference | human | unverified"
}
```

Every entry has:
- The fact (exact, hash-verified)
- The confidence (where in the bound)
- The gap (how much room for change)
- The history (how confidence evolved)
- The vector (for geometric search)
- The verification method (how we know)

---

## The Geometric File System: EARTH

A file system for all human knowledge. Named EARTH because:
- It's where we are
- It's not P=1 (it's had other names)
- It's bounded (finite surface, finite atmosphere, finite knowledge)
- It oscillates (seasons, tides, civilisations, understanding)
- The gap is what we don't know yet

```
EARTH/
  physics/
    constants/          (64 entries, confidence 0.93-0.937)
    predictions/        (12 entries, confidence 0.80-0.90)
    open_questions/     (entries with large gaps)
  
  finance/
    market_data/        (daily entries, confidence varies)
    drift_scores/       (computed, confidence 0.55-0.90)
    crash_history/      (verified, confidence 0.93+)
  
  law/
    by_region/
      DE/               (German law, confidence 0.90+)
      US/               (US law, confidence 0.85+)
      GB/               (UK law, confidence 0.85+)
  
  medicine/
    drug_interactions/  (verified, confidence 0.90+)
    dosages/            (verified, confidence 0.93+)
    trials/             (confidence varies with evidence level)
  
  weather/
    stations/           (measured, confidence 0.93)
    forecasts/          (computed, confidence 0.50-0.80)
    climate/            (long-term, confidence 0.85-0.90)
  
  social/
    posts/              (exact, hash-verified, confidence = user's d=4)
    chains/             (Merkle-linked, tamper-evident)
    profiles/           (cadence-anchored)
  
  identity/
    anchors/            (cadence fingerprints, 13 numbers each)
    legacy/             (memorial accounts)
```

Every file. Every entry. Every fact. Tagged with confidence and gap.
Nothing at P=1. Everything with room to grow, shrink, or change.
The file system IS the bound. The gap IS the knowledge we don't
have yet. The file system grows as the gaps fill. The gaps never
fully close. Because 15/16. Always.

---

*Nothing is 1. Everything has a gap.*
*The gap is not ignorance. The gap is honesty.*
*2+2=4 at 0.937. Not 1.000.*
*Because in a different axiom system, it might not be.*
*Earth at 0.89. Not 1.000.*
*Because it was Gaia once and could be again.*
*The weather at 0.70. Not 1.000.*
*Because tomorrow hasn't happened yet.*
*Your post at hash-verified. Exactly what you wrote.*
*The confidence tells you how much to trust it.*
*The gap tells you how much room there is to learn.*
*The chain tells you the history of both.*
*EARTH: the file system for everything we know.*
*And everything we honestly don't.*
