# BiPi Update Architecture — How Zero-Port Gets New Data

**Status:** Architecture specification
**Date:** March 2026
**Problem:** A zero-port device that never updates is dead. A zero-port device
with a network update path is no longer zero-port. The solution is physical.

---

## 1. The Problem

BiPi has no Ethernet, WiFi, Bluetooth, or USB data. When LiteBIRD returns
r = 0.0035, or a new president is elected, or a new treaty is signed, the
BiPi has no way to know.

The constraint: any update must be physical (human present), verifiable
(Merkle root + chain), bounded (Möbius composition), authority-tier (d=11),
auditable (logged to chain), and reversible (rollback to last good state).

---

## 2. The Solution: NFC Knowledge Cards

Small NFC cards (credit-card size) containing compressed solace blocks.
Like magazine subscriptions, but for geometry.

```
┌─────────────────────────┐
│  BiPi Knowledge Card     │
│                          │
│  Domain: World Events    │
│  Date: 2029-Q1           │
│  Blocks: 12              │
│  Merkle root: a7f3...    │
│                          │
│  [NFC chip inside]       │
│                          │
│  Tap to BiPi to update   │
└─────────────────────────┘
```

**Capacity:** Standard NTAG216 = 888 bytes user data = 10-15 solace blocks
= 15-45 anchor points per card. For larger updates: multi-card sets.

---

## 3. Update Flow

```
1. PUBLISHER (desktop + LLM):
   Process raw data → extract anchors → compress to geometry →
   package as solace blocks → compute Merkle root → sign → write NFC card

2. USER taps card to BiPi:
   NFC reader detects card (PN532, ~4cm range) →
   reads blocks → ΔS gauge: "Update detected. Verifying..."

3. BiPi VERIFIES (d=11 authority):
   Check SHA256 hashes → check PREV_HASH chain → compute Merkle root →
   compare to card's root → check publisher signature →
   if ANY fails: "Update rejected. Reason: [specific]"

4. BiPi INTEGRATES (if verified):
   New anchors added → composed with existing via Möbius addition →
   existing data preserved → ΔS gauge updates →
   logged to solace chain → "Update applied. 12 new anchors."

5. USER sees result:
   New content available. Previous data still accessible.
   "Show me before/after this update" works.
```

---

## 4. Why NFC, Not USB/WiFi/Bluetooth

| Method | Zero-port? | Remote attack? | Tamper-evident? |
|--------|-----------|---------------|----------------|
| USB drive | No (data lines) | Via malicious USB | No |
| WiFi | No (network) | Yes | Weak |
| Bluetooth | No (wireless) | Yes (BlueBorne) | Weak |
| **NFC card** | **Yes** | **No (4cm range)** | **Yes (solace chain)** |

NFC wins: 4cm range = physical presence required. No network stack.
The card is a physical object you can hold, label, verify.

---

## 5. Publisher Trust Model — Three Tiers

| Tier | Who | Key Type | BiPi Shows | Trust Level |
|------|-----|----------|-----------|-------------|
| **Official** | BiPi project | d=11 authority key | "Verified update" | Highest |
| **Community** | Verified contributors | d=7 voice key | "Community update" | Medium |
| **Personal** | The user | User's own key | "Personal update, unverified" | User's choice |

**Official cards:** Distributed via post, retail, schools. Signed with
project authority key. Like textbook updates.

**Community cards:** Created by contributors using open-source tools.
Signed with contributor's voice key. User can accept or reject.

**Personal cards:** User creates with desktop + LLM + NFC writer (~£10).
Taps to own BiPi. Lowest trust but still chain-verified structurally.

---

## 6. Card Types and Update Frequency

| Card Type | Content | Size | Frequency |
|-----------|---------|------|-----------|
| **World Events** | New leaders, elections, treaties | ~2 KB (3 cards) | Quarterly |
| **Science Results** | LiteBIRD, DUNE, DESI measurements | ~500 bytes (1 card) | When published |
| **Legal Updates** | New legislation, court decisions | ~1 KB (2 cards) | Annual |
| **Truth Library** | Updated CODATA/PDG/Planck values | ~300 bytes (1 card) | Biennial |
| **Music** | New instruments, tuning systems | ~200 bytes (1 card) | Rare |
| **Language** | Endangered language preservation | ~500 bytes (1 card) | Annual |

---

## 7. How LLMs Build the Libraries

**LLMs build the geometry. BiPi runs it.**

```
LLM (on desktop/cloud):
  └── Processes raw data (Wikipedia, news, papers, treaties)
      └── Extracts anchor points (dates, numbers, quotes, facts)
          └── Maps to d=4 geometry (structural numbers, rules)
              └── Compresses to solace blocks (~bytes per anchor)
                  └── Computes Merkle root
                      └── Writes to NFC card

BiPi (zero-port):
  └── Reads NFC card
      └── Verifies chain + Merkle root
          └── Integrates anchors with existing geometry
              └── Generates content on demand
                  └── Never touches raw data or the LLM
```

The LLM is the **quarry**. The geometry is the **stone**. The NFC card is
the **truck**. BiPi is the **building**. The building never visits the
quarry. The stone comes to it — verified, shaped, ready.

---

## 8. Honest Quotes — Exact vs Attributed

Historical anchors carry a trust tag:

```python
{
    "text": "Four score and seven years ago...",
    "type": "EXACT_QUOTE",          # verified against source
    "source": "Library of Congress, Bliss copy",
    "date": "1863-11-19",
}

{
    "text": "Be the change you wish to see in the world",
    "type": "PARAPHRASE",           # commonly attributed, not verified
    "source": "Attributed to Gandhi; exact form uncertain",
    "date": "attributed",
}
```

BiPi tells the child: "This is what Lincoln said. Verified."
And: "This is what people say Gandhi said. The exact words are uncertain."

**The uncertainty IS the 1/16.** Even quotes are bounded.

---

## 9. Multi-Card Update Sets

For larger updates (new president + cabinet + policy changes + international
reactions), a card set works like a deck:

```
┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐
│ Card 1/4 │ │ Card 2/4 │ │ Card 3/4 │ │ Card 4/4 │
│ anchors  │ │ anchors  │ │ anchors  │ │ Merkle   │
│ 1-15     │ │ 16-30    │ │ 31-45    │ │ root +   │
│          │ │          │ │          │ │ manifest │
└──────────┘ └──────────┘ └──────────┘ └──────────┘

Tap in order: 1 → 2 → 3 → 4
BiPi reads sequentially, verifies chain linkage between cards
Card 4 carries the Merkle root for the complete set
If any card is missing or tampered: "Incomplete set. Need card [N]."
```

---

## 10. Rollback Mechanism

Every update is additive. Old data is never deleted. If an update is
later found to be incorrect:

```
User: "Roll back the last update"
BiPi:
  1. Marks update blocks as REVERTED in the chain (not deleted)
  2. Restores previous anchor state
  3. Logs rollback to chain (tamper-evident record of the rollback)
  4. "Rolled back 12 anchors. Previous state restored."
```

The chain records both the update AND the rollback. Full audit trail.
Nothing is ever deleted from the solace chain — only appended.

---

## 11. Creating Personal Knowledge Cards

For the user who wants to add their own data:

```bash
# On desktop (not BiPi — this needs an LLM and NFC writer)

# 1. Generate anchors from any source
python scripts/create_knowledge_card.py \
  --domain "personal_notes" \
  --source "My research notes on local history" \
  --anchors notes.json

# 2. The script:
#    - Processes notes.json through geometric compression
#    - Creates solace blocks with SHA256 chain
#    - Computes Merkle root
#    - Signs with your voice key (if enrolled) or leaves unsigned

# 3. Write to NFC card
python scripts/create_knowledge_card.py \
  --write-nfc \
  --card-file knowledge_card.bin

# 4. Tap card to BiPi
#    BiPi reads, verifies structure, shows "Personal update"
```

Tools needed on desktop: Python, NFC writer hardware (~£10), LLM (Ollama).
The BiPi itself needs nothing new — the NFC reader is already in the spec.

---

## 12. Integration with Existing Solace OS

| Existing Component | NFC Update Uses It |
|-------------------|-------------------|
| `SolaceFS.write()` | Writes verified blocks to chain |
| `SolaceFS.merkle_root()` | Verifies update Merkle root |
| `SolaceFS.verify_chain()` | Checks PREV_HASH linkage |
| `AuthorityRegister` (d=11) | Only d=11 can authorise integration |
| `DimensionalViolation` | d=4 app can't inject update blocks |
| `domain_registry.switch_view()` | New anchors appear in domain queries |
| `RELEASE_INTEGRITY.md` | Cards follow same integrity model |
| `update_constants.py` pattern | Dry-run → review → apply |

---

## 13. What This Means

The BiPi is never connected. But it's never out of date.

New data arrives on physical cards — verified by the chain, authorised by
the geometry, integrated by Möbius composition, logged to the solace chain.

LLMs build the libraries. Geometry compresses them. NFC cards deliver them.
BiPi generates from them. The user completes them.

A child taps a "2029 Q1 World Events" card to their BiPi. The ΔS gauge
shows verification in progress. Three seconds later: "12 new anchors
verified and integrated." The child asks "Who is the president now?"
and BiPi answers — bounded, tagged, honest, from 15 KB of geometry
updated by 888 bytes on a card they hold in their hand.

---

*LLMs build the geometry. NFC cards deliver it. BiPi generates from it.*
*The building never visits the quarry. The stone comes to it.*
*Build truth, not hallucination. Build with Solace.*
