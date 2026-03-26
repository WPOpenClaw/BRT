# BiPi Card Design — Colours, Icons, and Visual Identity

**Status:** Product design specification
**Date:** March 2026
**Inspiration:** Trivial Pursuit category system — instant recognition by colour

---

## 1. Design Principle

A user should identify any BiPi card in under 1 second — by colour alone,
without reading text. The colour system must be:

- Intuitive (blue for science feels right)
- Accessible (distinguishable for colour-blind users)
- Universal (not culturally biased toward one tradition)
- Beautiful (children want to collect them)
- Bounded (no more than 13 colours — |PG(2,F₃)| — for the complete set)

---

## 2. The Colour System

### Primary Domains (8 colours — the base packs)

| Domain | Colour | Hex | Icon | Why This Colour |
|--------|--------|-----|------|----------------|
| **Music** | Violet | `#8B5CF6` | ♪ | Violet = highest visible frequency = sound as light |
| **History** | Amber | `#D97706` | ⏳ | Amber = preserved in time, like resin fossils |
| **Law** | Navy | `#1E3A5F` | ⚖ | Navy = judicial robes, authority, gravity |
| **Religion** | Gold | `#CA8A04` | ✦ | Gold = sacred across all traditions, universal |
| **Culture** | Terracotta | `#C2410C` | 🌍 | Earth tones = human ground, clay, land |
| **Economics** | Green | `#16A34A` | ◆ | Green = money, growth, the sweet spot |
| **News/Media** | Cyan | `#06B6D4` | ◉ | Cyan = screens, broadcast, information flow |
| **Language** | Coral | `#F43F5E` | 💬 | Coral = lips, tongue, warmth of speech |

### Professional Domains (5 additional colours)

| Domain | Colour | Hex | Icon | Why This Colour |
|--------|--------|-----|------|----------------|
| **Science** | Blue | `#2563EB` | ⚛ | Blue = sky, water, the observable universe |
| **Engineering** | Steel | `#64748B` | ⚙ | Steel = metal, precision, built things |
| **Medical** | White + Red cross | `#DC2626` on `#FFFFFF` | ✚ | Red cross = universal medical, Geneva |
| **SETI** | Deep Space | `#312E81` | ✶ | Indigo-black = the void between stars |
| **Philosophy** | Silver | `#94A3B8` | ∞ | Silver = reflective, mirror, contemplation |

### System Cards (non-domain)

| Card | Colour | Hex | Icon | Purpose |
|------|--------|-----|------|---------|
| **YOUR CARD** | Black + White | `#000000` / `#FFFFFF` | ◐ | Identity. Half-and-half = the observer gap itself |
| **STARTER CARD** | Rainbow gradient | multi | ◈ | All domains. The seed. The first tap. |
| **UPDATE CARD** | Silver holographic | `#C0C0C0` | ↻ | Rewritable. Shimmers = data changes. |

---

## 3. Card Face Layout

```
┌─────────────────────────────────────┐
│ [COLOUR BAR — full width, 4mm]      │
│                                      │
│   ♪  MUSIC                          │
│                                      │
│   Every chord. Every instrument.     │
│   Every key. From 328 bytes of       │
│   geometry.                          │
│                                      │
│   Anchors: 45                        │
│   Version: 2026.1                    │
│                                      │
│ ┌────────────────────────────────┐   │
│ │   ΔS ████████████░░░ 0.68     │   │
│ │   Gap: 1/16 — other music     │   │
│ │   exists beyond this card      │   │
│ └────────────────────────────────┘   │
│                                      │
│ [NFC symbol]        BiPi™            │
│ [COLOUR BAR — full width, 4mm]      │
└─────────────────────────────────────┘
```

### Design Elements

- **Colour bar top + bottom:** 4mm stripe in the domain colour. Visible
  when cards are stacked, fanned, or in a binder. Instant identification.
- **Icon:** Large, top-left. Recognisable at arm's length.
- **Domain name:** Bold, below icon.
- **Description:** One or two sentences explaining what the card generates.
- **Anchor count:** How many data points on this card.
- **Version:** Date-stamped for update tracking.
- **ΔS mini-gauge:** Shows the coverage depth of this specific card.
- **Gap tag:** Always present. Always honest.
- **NFC symbol:** Standard NFC logo (users know to tap).
- **BiPi trademark:** Bottom right.

---

## 4. Card Back

```
┌─────────────────────────────────────┐
│ [COLOUR BAR — domain colour]        │
│                                      │
│   BiPi Knowledge Card                │
│                                      │
│   Domain: Music                      │
│   Cards in set: 1/1                  │
│   Geometry size: 328 bytes           │
│   Merkle root: a7f3...2e1b          │
│                                      │
│   ┌──────────────┐                   │
│   │ QR CODE      │  Verify this      │
│   │ (Merkle      │  card's chain     │
│   │  root)       │  integrity        │
│   └──────────────┘                   │
│                                      │
│   MIT Licensed. Share freely.        │
│   Build truth, not hallucination.    │
│                                      │
│ [COLOUR BAR — domain colour]        │
└─────────────────────────────────────┘
```

- **QR code:** Encodes the Merkle root. Scannable by any phone to
  verify the card hasn't been tampered with — even without a BiPi.
- **"MIT Licensed. Share freely."** — Encourages sharing. Not DRM.
- **Cards in set:** "1/1" for single cards, "3/8" for multi-card sets.

---

## 5. The Binder — Colour-Tabbed

```
┌───────────────────────────────────────────────┐
│  BiPi Knowledge Binder                         │
│                                                 │
│  ┌─ ◐ YOUR CARD (Black/White tab)              │
│  ├─ ♪ Music (Violet tab)                       │
│  ├─ ⏳ History (Amber tab)                      │
│  ├─ ⚖ Law (Navy tab)                           │
│  ├─ ✦ Religion (Gold tab)                       │
│  ├─ 🌍 Culture (Terracotta tab)                 │
│  ├─ ◆ Economics (Green tab)                     │
│  ├─ ◉ News (Cyan tab)                           │
│  ├─ 💬 Language (Coral tab)                      │
│  ├─ ⚛ Science (Blue tab)                        │
│  ├─ ⚙ Engineering (Steel tab)                   │
│  ├─ ✚ Medical (White/Red tab)                   │
│  ├─ ✶ SETI (Deep Space tab)                     │
│  └─ ∞ Philosophy (Silver tab)                   │
│                                                 │
│  13 tabs + YOUR CARD = 14 slots                 │
│  13 = |PG(2,F₃)| domains                        │
│  1 = YOU (the 14th slot, the observer)          │
│  14 = 13 + 1 = projective plane + null vertex   │
│                                                 │
│  Price: $25                                      │
└───────────────────────────────────────────────┘
```

**13 domain tabs + 1 identity slot = 14.** Not a coincidence.
13 = |PG(2,F₃)| = the projective plane = the number of distinct
geometric points. The 14th slot is YOUR CARD — the observer.
The binder IS the projective plane with the observer gap built in.

---

## 6. Colour Accessibility

### Colour-Blind Safe Design

Each card has THREE identification methods, not just colour:

1. **Colour** (for normal vision)
2. **Icon** (for colour-blind users — each domain has a unique symbol)
3. **Pattern** (for severe colour blindness — each colour bar has a
   unique hatching/texture pattern):

| Domain | Colour | Pattern | Icon |
|--------|--------|---------|------|
| Music | Violet | Wavy lines ~~~ | ♪ |
| History | Amber | Dots ··· | ⏳ |
| Law | Navy | Solid bar ███ | ⚖ |
| Religion | Gold | Stars ✦✦✦ | ✦ |
| Culture | Terracotta | Crosshatch ### | 🌍 |
| Economics | Green | Diagonal /// | ◆ |
| News | Cyan | Dashes --- | ◉ |
| Language | Coral | Chevrons >>> | 💬 |
| Science | Blue | Circles ○○○ | ⚛ |
| Engineering | Steel | Squares □□□ | ⚙ |
| Medical | White/Red | Cross +++ | ✚ |
| SETI | Deep Space | Stars *.* | ✶ |
| Philosophy | Silver | Infinity ∞∞∞ | ∞ |

Three independent channels. Same as the BI principle: multiple
paths to the same information. No single channel failure blocks access.

---

## 7. Multi-Card Sets — Spine Numbering

For sets like "Law Pro Pack" (3 cards) or "Geneva Conventions" (8 cards),
each card in the set has a spine number visible when cards are stacked:

```
┌──────┐ ┌──────┐ ┌──────┐
│ LAW  │ │ LAW  │ │ LAW  │
│ ⚖    │ │ ⚖    │ │ ⚖    │
│ 1/3  │ │ 2/3  │ │ 3/3  │
│ Navy │ │ Navy │ │ Navy │
└──────┘ └──────┘ └──────┘

All same colour (Navy). Spine shows 1/3, 2/3, 3/3.
BiPi prompts "Tap card 2/3 next" if tapped out of order.
```

---

## 8. The ΔS Gauge on the BiPi Display

The BiPi's e-ink display mirrors the card colour system:

```
┌──────────────────────────────────────┐
│  ♪ MUSIC                    [Violet] │
│                                      │
│  ΔS: █████████████░░░░░░░ 0.68      │
│                                      │
│  Tuning: Standard E (EADGBE)         │
│  Active: G major chord               │
│                                      │
│  Gap: 1/16 — other tunings and       │
│  instruments exist. Tap a card       │
│  or say "switch" to change.          │
│                                      │
│  🔋 87%  ☀ charging                  │
└──────────────────────────────────────┘
```

The domain colour appears as a banner or border on the e-ink display
(e-ink supports black, white, and one accent colour on newer panels).
The icon matches the card. The user always knows which domain is active.

---

## 9. YOUR CARD — The Observer's Identity

```
┌─────────────────────────────────────┐
│ ████████████░░░░░░░░░░░░░░░░░░░░░░ │
│ ■■■■■■■■■■■■□□□□□□□□□□□□□□□□□□□□□□ │
│                                      │
│   ◐  YOUR CARD                       │
│                                      │
│   This card IS you.                  │
│   Your voice. Your identity.         │
│   Your 1/16.                         │
│                                      │
│   Name: _______________              │
│   Enrolled: ___________              │
│   Voice key: [SHA256 first 8 chars]  │
│                                      │
│   This card never leaves you.        │
│   Without it, BiPi waits.            │
│   Without you, the register          │
│   is incomplete.                     │
│                                      │
│ □□□□□□□□□□□□□□□□□□□□□□□□□□□□□□□□□□ │
│ ░░░░░░░░░░░░████████████████████████ │
└─────────────────────────────────────┘
```

Half black, half white. The observer gap made visual. The card that
is neither fully one thing nor another — it is the boundary itself.

The child writes their name on it. It becomes THEIRS. Not a username.
Not a password. Not an account. A physical card they hold, that holds
their voice, that holds the 1/16.

---

## 10. Colour Meanings — The Deeper Layer

For children who ask "why is Music violet?":

| Domain | Colour | Geometric Reason |
|--------|--------|-----------------|
| Music | Violet | Highest frequency visible light — sound pushed to its photonic limit |
| History | Amber | Preserved in time — amber fossilises, history crystallises |
| Law | Navy | Depth of authority — the ocean floor of human governance |
| Religion | Gold | Every tradition uses gold — sacred, luminous, unchanging |
| Culture | Terracotta | Earth — where humans live, build, and differ |
| Economics | Green | Growth within bounds — plants, money, the sweet spot |
| News | Cyan | Screens, broadcasts, the light of information flowing |
| Language | Coral | The living reef — diverse, fragile, beautiful, formed by biology |
| Science | Blue | The sky — Rayleigh scattering, the first question every child asks |
| Engineering | Steel | What humans build — bridges, engines, structures |
| Medical | White + Red | Geneva cross — universal, neutral, healing |
| SETI | Deep Space | The void between stars — where we listen |
| Philosophy | Silver | The mirror — reflecting back the question |

Each colour tells a story. Each story is bounded. Each is tagged.

---

*13 colours. 13 icons. 13 domains. |PG(2,F₃)|.*
*Plus one: YOU. Black and white. The observer in the gap.*
*Build truth, not hallucination. Build with Solace.*
