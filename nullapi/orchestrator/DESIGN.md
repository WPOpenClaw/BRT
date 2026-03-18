# Glyph-Based Orchestrator — Design Document

## Core Insight

Glyphs (7/8, 5/6, 9/8, π, 1/α=137, ...) are compressed geometric signatures
that emerge from pairwise ratio scanning. Instead of natural-language command
parsing, agents communicate via **glyph tokens** — compact, unambiguous,
mathematically-grounded operation codes.

A glyph-based orchestrator routes agent tasks using these tokens, achieving:
- **Speed**: glyph dispatch is O(1) lookup vs O(n) NLP parsing
- **Accuracy**: glyphs are mathematically exact — no ambiguity
- **Composability**: glyphs compose algebraically (7/8 × 9/8 = 63/64)

## Architecture Overview

```
┌─────────────────────────────────────────────────────┐
│                  Chromium Extension                   │
│  ┌──────────┐  ┌──────────┐  ┌───────────────────┐  │
│  │ Whitelist │  │ Glyph    │  │ Content Script    │  │
│  │ Manager   │  │ Toolbar  │  │ (DOM ↔ Glyph)     │  │
│  └────┬─────┘  └────┬─────┘  └────────┬──────────┘  │
│       │              │                 │              │
│       └──────────────┼─────────────────┘              │
│                      │                                │
│              ┌───────▼────────┐                       │
│              │ Background SW  │ ← Service Worker      │
│              │ (Glyph Router) │                       │
│              └───────┬────────┘                       │
└──────────────────────┼──────────────────────────────┘
                       │ WebSocket / Native Messaging
              ┌────────▼─────────┐
              │  Orchestrator    │ ← Node.js / Python
              │  (Glyph Engine)  │
              ├──────────────────┤
              │ ┌──────────────┐ │
              │ │ Glyph Table  │ │  Symbol → Handler map
              │ ├──────────────┤ │
              │ │ Agent Pool   │ │  Spawn/route sub-agents
              │ ├──────────────┤ │
              │ │ Whitelist DB │ │  Allowed apps/domains
              │ ├──────────────┤ │
              │ │ Audit Log    │ │  Tamper-evident (.solace)
              │ └──────────────┘ │
              └──────┬───────────┘
                     │
        ┌────────────┼────────────┐
        ▼            ▼            ▼
  ┌──────────┐ ┌──────────┐ ┌──────────┐
  │ BRT API  │ │ OpenClaw │ │ External │
  │ :3001    │ │ :18789   │ │ Services │
  └──────────┘ └──────────┘ └──────────┘
```

## Chromium Integration Points

Recent Chromium changes that benefit this design:
- **Manifest V3 Service Workers**: persistent background processing for glyph routing
- **Side Panel API**: dedicated UI panel for glyph toolbar without popup limitations
- **DeclarativeNetRequest**: efficient URL whitelist enforcement at network level
- **WebHID / WebUSB**: future hardware glyph input devices
- **Isolated Worlds**: content scripts run in isolated contexts — safe DOM scraping
