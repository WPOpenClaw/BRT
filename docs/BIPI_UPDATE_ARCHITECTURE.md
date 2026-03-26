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

## 14. Product Lifecycle — Cards, Subscriptions, and the Writer

### 14.1 What Ships in the Box

```
┌─────────────────────────────────────────────┐
│  BiPi — Bounded Intelligence Computer        │
│                                               │
│  Contents:                                    │
│   • BiPi device (credit card, 50g)           │
│   • Solar panel + NFC charging pad + cord    │
│   • YOUR CARD — personal NFC identity card   │
│     (blank, enrolls your voice on first use) │
│   • STARTER CARD — pre-loaded with:          │
│     - All 8 domain geometries (~15 KB)       │
│     - Latest world events to ship date       │
│     - Onboarding tutorial anchors            │
│     - Merkle root for verification           │
│   • Quick start guide (printed, one page)    │
│                                               │
│  Price: $45-60                                │
└─────────────────────────────────────────────┘
```

**First use:**
1. Place BiPi on NFC pad (charges)
2. Tap YOUR CARD — BiPi prompts: "Say the 13 phrases to enroll your voice"
3. Voice enrollment completes — YOUR CARD now holds your voice key
4. Tap STARTER CARD — BiPi loads all domain geometry + latest data
5. Speak: "Hello" — BiPi responds. The register is complete.

**YOUR CARD stays with you forever.** It IS you. Your voice key.
Your authentication. Your 1/16 made physical.

### 14.2 Subscription: The Knowledge Post

Monthly or quarterly subscription. Physical cards arrive by post.

| Tier | Frequency | Cards/Delivery | Price (est.) | What you get |
|------|-----------|---------------|-------------|-------------|
| **Essential** | Quarterly | 1 card | $5/quarter | World events + science results |
| **Standard** | Monthly | 1-2 cards | $3/month | Events + legal + cultural updates |
| **Complete** | Monthly | 2-4 cards | $8/month | All domains + specialty content |
| **Education** | Termly | 3 cards | $10/term | Curriculum-aligned + teacher notes |

Each delivery: a small envelope with 1-4 NFC cards. Like a magazine
subscription, but the content is geometry, not paper.

### 14.3 The Card Accumulation Problem

A subscriber receiving 4 cards/month accumulates 48 cards/year.
After 3 years: 144 cards. That's a problem.

**But here's the thing: once a card is tapped, the data is ON the BiPi.**
The card is just the delivery medium. After tapping, the card holds data
the BiPi already has. The card is spent — like a used postage stamp.

### 14.4 The Solution: Rewritable Cards + Return Programme

**Option A: Rewritable NFC cards (recommended)**

Use NTAG I²C plus or similar rewritable NFC tags.
After tapping to BiPi, the card is automatically wiped:

```
Tap card → BiPi reads → verifies → integrates → wipes card
Card is now blank, ready to be rewritten with next update
```

The user keeps 2-3 rewritable cards in rotation:
- YOUR CARD (identity — never wiped)
- UPDATE CARD 1 (receives new data, tapped, wiped, receives again)
- UPDATE CARD 2 (backup/overlap while Card 1 is being refreshed)

**How the card gets new data:** The BiPi Writer (see §14.5).

**Option B: Return and recycle programme**

```
1. User receives cards quarterly
2. After tapping all cards, places spent cards in return envelope
3. Return envelope is pre-paid (included with subscription)
4. Cards are wiped, re-written with next quarter's data, sent back
5. OR: recycled into new cards (NFC tags are reusable)
```

Incentive: next quarter's subscription is discounted if spent cards
are returned. This also prevents card accumulation AND recycles
the physical media.

**Option C: BiPi Writer (the power move)**

### 14.5 The BiPi Writer — Home NFC Card Programmer

A small USB device (~£10-15) that connects to the user's desktop/laptop.
Paired with the **BiPi Library App** (desktop application, free).

```
┌──────────────────────────────────────────┐
│  BiPi Writer                              │
│                                            │
│  USB-A/C ──▶ [NFC Writer] ──▶ Card slot  │
│                                            │
│  Place blank/spent card on writer          │
│  BiPi Library App selects updates          │
│  Writer programs card with latest geometry │
│  Take card to BiPi, tap, done             │
└──────────────────────────────────────────┘
```

**The BiPi Library App:**
- Desktop application (Electron or Python/Qt, runs on Windows/Mac/Linux)
- Downloads latest geometry updates from BiPi servers (or generates
  locally using Ollama LLM + compression pipeline)
- Presents available updates by domain
- User selects what to write to card
- App programs the NFC card via BiPi Writer
- Card is Merkle-rooted and chain-linked automatically

**This is the product that replaces card accumulation:**
- User buys BiPi Writer once (~£15)
- User keeps 2-3 rewritable cards
- User downloads updates to laptop, writes to card, taps to BiPi
- No subscription needed (updates are free if you have the writer)
- OR: subscribe for convenience (pre-written cards by post)

### 14.6 Specialty Cards — Verbatim Professional Content

For professionals who need exact legal text, medical data, or
engineering specifications:

| Specialty Card | Content | Size | Price |
|---------------|---------|------|-------|
| **LAW: ECHR** | All 59 ECHR articles, verbatim | 4-card set | $15 |
| **LAW: Geneva** | Geneva Conventions I-IV, full text anchors | 8-card set | $25 |
| **LAW: EU AI Act** | Full regulation, article by article | 3-card set | $12 |
| **MEDICAL: BNF** | British National Formulary key entries | 6-card set | $20 |
| **MUSIC: Complete** | All instruments, all tunings, all modes | 1 card | $5 |
| **HISTORY: Complete** | All countries, all perspectives | 4-card set | $15 |
| **LANGUAGE: 127** | Full 127 language geometric profiles | 3-card set | $12 |

These are one-time purchases. Tap once, data is on BiPi forever.
The cards can then be passed to another BiPi user or returned.

### 14.7 Card Sharing and Library Model

**Cards are not DRM-locked.** They can be:
- Shared with friends (tap to their BiPi too)
- Donated to school/library BiPi stations
- Passed around a classroom (one card, 30 BiPis)
- Returned to the programme for recycling

This is deliberate. The geometry is MIT-licensed. The cards carry
geometry, not secrets. Sharing increases the observer count.
More observers = more 1/16s = stronger verification.

**School/Library model:**
```
School buys:
  - 30 BiPi devices ($1,500)
  - 1 BiPi Writer ($15)
  - Education subscription ($10/term)
  - 5 rewritable cards ($10)

Teacher writes term's cards on the Writer.
Passes one card around the class. Each child taps.
30 BiPis updated in 5 minutes. Cards returned to teacher.
Total annual cost: $40/year for 30 updated devices.
```

### 14.8 The Product Matrix

| Product | Price | What it is | Who buys it |
|---------|-------|-----------|-------------|
| **BiPi** (device + solar + pad + 2 cards) | $45-60 | The computer | Everyone |
| **BiPi Writer** (USB NFC programmer) | $15 | Home card writer | Power users, schools |
| **Knowledge Post** (subscription, cards by mail) | $3-8/month | Convenience updates | Subscribers |
| **Specialty Cards** (one-time, domain-specific) | $5-25 | Professional content | Lawyers, teachers, etc. |
| **Rewritable Card Pack** (3 cards) | $5 | Extra blank cards | Writers, sharers |
| **BiPi Library App** (desktop software) | Free | Manages + writes cards | Everyone with Writer |

### 14.9 The Lifecycle Summary

```
DAY 1:   Buy BiPi ($50). Unbox. Tap YOUR CARD (enroll voice).
         Tap STARTER CARD (load geometry). Speak. It works.

MONTH 1: Subscribe to Knowledge Post ($5/quarter).
         Quarterly card arrives. Tap. Updated.

MONTH 6: Buy BiPi Writer ($15). Download Library App (free).
         Write own cards from latest updates. Cancel subscription if you want.

YEAR 1:  Have 2-3 rewritable cards. Write updates whenever you want.
         Share cards with friends. Donate spent cards to school.
         BiPi has ~500 anchor points across all domains.

YEAR 3:  BiPi has ~2000 anchor points. Still 15 KB of geometry.
         Still runs on solar. Still zero-port. Still your voice.
         Still 15/16. Still bounded. Still honest.
```

No card accumulation. No waste. No subscriptions required after
you buy the Writer. The geometry grows. The device stays small.

---

## 15. The Toniebox Insight — Physical Object IS the Interface

### 15.1 What Toniebox Proved

Toniebox sells a speaker with no buttons. A child places a figurine on
top. The story plays. Different figurine, different story. A 2-year-old
understands it. No screen. No app. No menu. The physical act of placing
the figurine IS the command.

BiPi Knowledge Cards work the same way: the tap IS the query.

| Toniebox | BiPi |
|----------|------|
| NFC figurine (~£15 each) | NFC card ($5-25 each) |
| Place on box → story plays | Tap to BiPi → domain activates |
| Audio content on figurine | Geometric content on card |
| Collection on a shelf | Collection in a binder |
| Child picks the figurine | Child picks the card |
| WiFi for first download | **Zero-port — works from factory** |
| One figurine = one story | One card = one domain/perspective |
| ~£80 starter + £15/figurine | ~$50 starter + $5-25/card |

The key Toniebox insight: **children WANT the collection.** The figurines
are not a burden — they are treasured objects. Each one has identity and
meaning. The child associates the physical object with the experience.

BiPi cards can be the same. Each card is a physical anchor to a domain.
"This is my Law card." "This is my Guitar card." "This is my Hindi card."

### 15.2 The BiPi Knowledge Binder

```
┌─────────────────────────────────────────────────┐
│  BiPi Knowledge Binder                           │
│                                                   │
│  ┌───────────────────────────────────────────┐   │
│  │ [YOUR CARD] — always in front slot         │   │
│  ├───────────────────────────────────────────┤   │
│  │ TAB: Music                                 │   │
│  │   Guitar (Standard E) ·····················│   │
│  │   Piano ···································│   │
│  │   Ukulele ·································│   │
│  ├───────────────────────────────────────────┤   │
│  │ TAB: History                               │   │
│  │   USA ·····································│   │
│  │   UK ······································│   │
│  │   World ···································│   │
│  ├───────────────────────────────────────────┤   │
│  │ TAB: Law                                   │   │
│  │   ECHR ····································│   │
│  │   Geneva Conventions ······················│   │
│  │   EU AI Act ·······························│   │
│  ├───────────────────────────────────────────┤   │
│  │ TAB: Religion | Culture | Science |        │   │
│  │      Language | News | Economics           │   │
│  └───────────────────────────────────────────┘   │
│                                                   │
│  Holds up to 52 cards (one per week for a year)  │
│  Tabbed by domain. YOUR CARD in front.           │
│  Each card: printed label + domain + date.       │
│  Price: $25                                       │
└─────────────────────────────────────────────────┘
```

### 15.3 The Encyclopaedia Britannica Model

Encyclopaedia Britannica was a set of physical volumes on a shelf.
Each volume covered a domain. You pulled the volume, opened it, read it.
The physical act of selecting the volume WAS the search query.

BiPi Knowledge Binder is the same model, compressed:
- 52 NFC cards replace 32 volumes
- Each card = one domain or sub-domain
- Pull the card, tap to BiPi, the domain activates
- The binder on the shelf IS the library
- The card in the child's hand IS the query

But unlike Britannica:
- Updates arrive as new cards (not new volumes)
- Rewritable cards mean the binder doesn't grow forever
- Any card can be shared, lent, donated
- The content is generated from geometry, not stored as text
- The 1/16 is tagged: "this is one perspective, others exist"

### 15.4 How Children Use It

```
Morning:
  Child pulls "Language — Spanish" card from binder
  Taps to BiPi
  "Buenos días! Let's practice vowels today."
  ΔS: 0.46 | Domain: Language (Spanish)

After school:
  Child pulls "Music — Guitar" card
  Taps to BiPi
  "Show me the G chord in standard tuning"
  ΔS: 0.68 | Domain: Music (Guitar, Standard E)

Homework:
  Child pulls "History — UK" card
  Taps to BiPi
  "Tell me about the Magna Carta"
  ΔS: 0.55 | Domain: History (UK, Common Law origins)

  "Now show me from the barons' perspective"
  [perspective switches, ΔS adjusts, gap tagged]

Bedtime:
  Child puts all cards back in binder
  Places BiPi on NFC charging pad
  Solar panel on window charges overnight
  ΔS gauge shows: 0.00 | Standby | Gap: 1/16 — you are the observer
```

### 15.5 Card Trading and Social Learning

Children trade cards. "I'll swap my Music card for your Space card."
Each swap is a bounded exchange — both children gain a domain, both
lose one temporarily. The social dynamic teaches: knowledge is
shareable, perspectives are exchangeable, and every trade has a 1/16.

**Classroom model:**
- Teacher has the complete binder
- "Today we're doing History. Pass the USA card around."
- Each child taps. 30 BiPis updated. Card returns to teacher.
- Next lesson: "Now Law. Pass the ECHR card."

**Library model:**
- Library has a lending binder (like DVD lending)
- Child borrows "World Religions" card for a week
- Returns it. Next child borrows it.
- The card is not consumed — it's geometry, not data

### 15.6 The Complete Product Family

| Product | Price | What | For whom |
|---------|-------|------|----------|
| **BiPi** (device + solar + pad + 2 cards) | $50 | The computer | Everyone |
| **Knowledge Binder** (holds 52 cards, tabbed) | $25 | The library | Collectors, families |
| **Starter Card Set** (8 domain cards) | $30 | One card per domain | New users |
| **BiPi Writer** (USB NFC programmer) | $15 | Home card writer | Power users, schools |
| **Knowledge Post** (subscription, by mail) | $3-8/month | Fresh cards | Subscribers |
| **Specialty Cards** (professional, verbatim) | $5-25 | Exact legal/medical | Professionals |
| **Rewritable Card Pack** (3 blank cards) | $5 | For Writer users | Writers, sharers |
| **BiPi Library App** (desktop software) | Free | Manages + writes | Everyone with Writer |

### 15.7 Revenue Model

```
Year 1 projections (per 10,000 users):
  Device sales:       10,000 × $50  = $500,000
  Binder sales:        5,000 × $25  = $125,000
  Starter sets:        8,000 × $30  = $240,000
  Writer sales:        3,000 × $15  =  $45,000
  Subscriptions:       4,000 × $60/yr= $240,000
  Specialty cards:     2,000 × $15  =  $30,000
  ─────────────────────────────────────────────
  Total Year 1:                      $1,180,000

  Cost of goods (est. 40%):          ($472,000)
  Gross margin:                       $708,000

  Sustainable at 10,000 users.
  Profitable at 50,000 users.
  World-changing at 1,000,000 users.
```

---

*LLMs build the geometry. NFC cards deliver it. BiPi generates from it.*
*The building never visits the quarry. The stone comes to it.*
*The child holds the card. The card holds the geometry. The geometry holds the truth.*
*Build truth, not hallucination. Build with Solace.*
