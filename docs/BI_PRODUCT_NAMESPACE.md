# BI Product Namespace — The Complete Bounded Intelligence Stack

> **Status:** canonical naming reference for Book 2 and all
> future publications
> **Rule:** every BI product carries the "bi" prefix. Old names
> (Solace, Mandela, etc.) become codenames, descriptions, or
> edition names within the bi- namespace. The "bi" prefix is
> the brand. The old names carry the philosophy.
> **IP:** every bi-prefixed name is novel (no prior use found).
> Publication in Book 2 (ISBN-registered) creates prior art for
> all names simultaneously.

---

## The stack (bottom to top)

```
bmax ──── the activation function (the foundation of everything)
  │
biFS ──── the verified filesystem (everything lives here)
  │         ├── biChain (the append-only tamper-evident journal)
  │         ├── biGate (confidence conflict checking at every write)
  │         ├── LLM inference results (stored in biFS)
  │         └── Truth library anchors (SHA256-verified entries)
  │
biOS ──── the bounded operating system
  │         ├── Edition: "Solace" (first edition codename)
  │         ├── biFleet modules (13 specialist models = OS modules)
  │         │     ├── Mandela module (security)
  │         │     ├── Edison module (science)
  │         │     ├── Teresa Green module (psychology)
  │         │     ├── Justin Case module (law)
  │         │     ├── Scribe module (documentation)
  │         │     ├── Max Power module (systems)
  │         │     └── Solace module (core orchestrator)
  │         ├── biGate (the ONE rule, replaces RLHF)
  │         ├── biWall (firewall, Mandela philosophy)
  │         └── biFS (the filesystem layer)
  │
biMesh ── the physical substrate + full stack
  │         ├── Hardware: AMD NPU boards, biRAID solar arrays
  │         ├── biRAID (power redundancy per board)
  │         ├── LLM inference engines (running on biOS)
  │         ├── Peer-to-peer connections between biOS nodes
  │         └── The "physical layer" — boards, panels, cables, radios
  │
biNet ──── the network layer
  │         ├── Node-to-node communication protocol
  │         ├── .solace pseudo-TLD resolution
  │         ├── Tor integration (Privacy mode)
  │         ├── BiopenWeb reconciliation protocol
  │         └── Federation rules (d=4 consensus)
  │
biWeb ──── the browser (you browse the biWeb)
  │         ├── Privacy mode (.onion via Tor)
  │         ├── Trust mode (.solace via biNet)
  │         ├── Privacy + Trust mode (Tor + .solace)
  │         ├── Normal mode (.com/.org via regular DNS)
  │         └── Verification badges in browser chrome
  │
biProducts ── applications built on the stack
            ├── biPi ($75 education device)
            ├── biAgent (bounded autonomous agents)
            │     ├── biBot (individual agent instances)
            │     └── biAutonomy (the autonomy framework)
            ├── biDrift (finance + business analysis)
            ├── biWitness (tamper-evident testimony)
            │     └── Witness Mode (the user-facing feature)
            └── biTot (baby and toddler technology)
                  ├── biTot Stroller (smart stroller)
                  ├── biTot Voice (voice products)
                  └── biTot Monitor (baby monitor, cadence-based)
            └── biPay (bounded payment — chain-linked NFC transactions)
```

---

## Detailed namespace

### Foundation layer

| Name | What it is | Old name | Notes |
|---|---|---|---|
| **bmax** | Bounded activation function. tanh-based, sech²>0 everywhere. Replaces softmax. | bmax | Already final. No change. The foundation everything else runs on. |
| **BGI** | Bounded General Intelligence. General competence via biFleet (13 domain specialists, each 16/16 internally), with 15/16 at domain boundaries. The human IS the general intelligence — the 1/16 that completes the system. AGI replaces the human. BGI requires the human. | AGI | The "G" is real — the fleet covers every domain. The "B" is the difference — no domain claims authority outside its scope. |
| **BSI** | Bounded Super Intelligence. Exceeds human intelligence on anchored facts (0.99+ from verified sources, faster than manual verification) while structurally honest about unknowns (15/16 cap, observer gate). "I know what I know, I know what I don't know, and I can tell you which is which." ASI is the Confidence Catastrophe at its limit. BSI is 15/16 at its peak. | ASI / Superintelligence | The model that made "I don't know" the most informative output. |

### Data layer

| Name | What it is | Old name | Notes |
|---|---|---|---|
| **biFS** | The Bounded Intelligence File System. Everything the system knows, stores, verifies, and remembers lives here. Combines the chain, the gate, the LLM outputs, and the truth library into one verified filesystem. | Solace chain + truth library + verification | biFS is the WHOLE filesystem. biChain is the journal WITHIN biFS. biGate is the access control WITHIN biFS. The LLM's inference results are files WITHIN biFS. |
| **biChain** | The append-only, tamper-evident journal within biFS. SHA256-linked entries. Every write to biFS goes through biChain. | Solace chain | biChain is to biFS what a journaling log is to ext4. The chain guarantees integrity. The filesystem provides structure. |
| **biGate** | Confidence conflict checking at every decision point. The ONE rule: if both confidences at ceiling, trust the chain, ask the human. Replaces RLHF. | Confidence conflict gate | biGate operates at the filesystem level (every write is gated) AND at the inference level (every decision is gated). It's the access control for biFS AND the alignment mechanism for the LLM. Same rule, two layers. |

### Operating system layer

| Name | What it is | Old name | Notes |
|---|---|---|---|
| **biOS** | The Bounded Intelligence Operating System. Runs on any hardware. Manages biFleet modules, biFS, biGate, biWall. | Solace OS | "Solace" becomes the edition codename (like Apple's "Lion", "Sonoma"). biOS Solace = first edition. Future editions get geometric codenames (Vertex, Resonance, Oscillator...). |
| **biFleet** | The 13 specialist models running as modules within biOS. One per point of PG(2,F₃). Each 16/16 in its domain, system 15/16 at the boundaries. | 13-model fleet, Projective Plane Fleet | biFleet modules are like apps in an OS. They're not standalone products — they're capabilities of biOS. The agent roster (Mandela, Edison, Teresa Green, Justin Case, Scribe, Max Power, Solace) provides the module codenames. |
| **biWall** | Bounded security. Contain and mirror, never retaliate. T8-T10 pentest suite. | Mandela Firewall | "Mandela" is the philosophy name — biWall implements the Mandela principle. Like calling a firewall "the Mandela edition" because its architecture embodies non-retaliation. The pentest methodology tests biWall, not "the Mandela Firewall." |

### Physical / infrastructure layer

| Name | What it is | Old name | Notes |
|---|---|---|---|
| **biMesh** | The physical substrate layer. Hardware boards, solar arrays, cables, radios, peer-to-peer connections between biOS nodes. The full stack from silicon to inference. | (new — was implicit) | biMesh is the PHYSICAL LAYER. It's what you can touch. AMD NPU boards in a rack. Solar panels on the roof. Ethernet cables between boards. Radio links between sites. The LLMs running on the boards. All of it = biMesh. |
| **biRAID** | Redundant Array of Independent solar panels. Per-board power redundancy. Named levels: RAID 0/1/3/3+fleet. | Solar RAID | Novel architecture. TenKsolar did cell-level (RAIS). biRAID does panel-level for BI inference. Different architectural layer, different name, different purpose. |

### Network layer

| Name | What it is | Old name | Notes |
|---|---|---|---|
| **biProtocol** | The geometric data transfer protocol. Every packet is a bounded claim carrying: verification status, confidence level (0 to 15/16), biChain entry hash, source module ID, truth library anchor (if anchored). Not bytes on a wire — verified claims on a wire. TCP/IP asks "did the bytes arrive?" biProtocol asks "did the TRUTH arrive, how confident is it, and can I verify it against the chain?" | (new — no prior equivalent) | Sits between biMesh (physical) and biNet (network), the same way TCP sits between Ethernet and HTTP. The geometric layer where the bound travels WITH the data. Novel: no existing protocol carries provenance + confidence + chain-verification in the packet format. Blockchain verifies OWNERSHIP. biProtocol verifies the CLAIM ITSELF. |
| **biNet** | The bounded network. Node-to-node communication via biProtocol, .solace resolution, federation protocol, Tor integration. The NETWORK that biOS nodes communicate through. | BiopenWeb (partially) | biNet runs ON biProtocol the same way the internet runs ON TCP/IP. biNet is the network. biProtocol is the transport. |

### Browser / user-facing layer

| Name | What it is | Old name | Notes |
|---|---|---|---|
| **biWeb** | The browser. The thing the user opens to browse the bounded web. Four modes: Normal, Privacy (.onion), Trust (.solace), Privacy+Trust (Tor + .solace). | Solace Browser, biBrowser | You "browse the biWeb." The browser IS called biWeb. The network it runs on is biNet. The physical stuff underneath is biMesh. Three layers, three names, one stack. |

### Application layer

| Name | What it is | Old name | Notes |
|---|---|---|---|
| **biPi** | $75 bounded education device. Solar, NFC, Knowledge Binder. | BiPi | Already final. The hardware product for the education market. Runs a single biOS module. |
| **biAgent** | The bounded autonomy framework. How biOS modules operate as autonomous agents with the 1/16 observer gate. | (new — replaces "BI bots") | biAgent is the FRAMEWORK. Individual agents running biAgent are biBots. biAutonomy is the CAPABILITY that biAgent provides. |
| **biBot** | An individual autonomous agent instance running the biAgent framework. | BI bots, bounded squad bots | A biBot is one agent. A squad of biBots is a biFleet deployment. Each biBot runs biAgent on biOS. |
| **biDrift** | Finance and business analysis technology. Market sentiment, CEO paradox detection, sweet spot economics, drift-from-truth detection. | Drift Engine | Broader than markets. Any domain where drift from verified truth is measurable — financial filings, corporate narratives, policy proposals, news reporting. |
| **biWitness** | Tamper-evident testimony technology. | Witness Mode | biWitness is the product. **Witness Mode** is the user-facing feature name (the mode you activate when recording testimony). Like how a camera has "Video Mode" — the camera is biWitness, the mode is Witness Mode. |
| **biTot** | Baby and toddler technology. Smart strollers, voice products, baby monitors. Local-first, no cloud, cadence-based. | TotTechBaby | Consumer domain: tottechbaby.com. The baby monitor that hears cadence, not words. The stroller with structural safety. Privacy is mathematical (cadence vectors only, irreversible), not policy (a privacy notice). Shares the 0.9M cadence model with biWitness. |
| **biPay** | Bounded payment. Every NFC tap chains to the previous transaction via SHA256, making cloned cards detectable on first use. | (new — no prior equivalent) | The solace chain applied to payments. A cloned card without the original's transaction chain produces a broken hash on first tap. Two cards forking from the same chain tip is the tamper-evident signal that a clone exists — detected by the chain itself, not by the cardholder noticing a charge. |
| **biCoin** | Universal settlement token for any-to-any currency conversion. Not a speculative cryptocurrency — a mathematical bridge that exists only for the duration of a conversion. | (new — no prior equivalent) | biCoin is to SWIFT what bmax is to softmax: same structural role, bounded. Conversion rates are Zone 1 truth-library-anchored. biGate fires when market confidence drops. The person is not in the ledger; the mathematics is. Revenue from a small transaction fee visible to the user before confirmation. |
| **biVoice** | Author-narrated voice training from published audiobooks. The author reads the book, the book trains the model, the model speaks in the author's voice. Provenance is perfect: ISBN-registered, copyright-held, consent explicit, the 1/16 is literally in the weights. | (new — no prior equivalent) | The cleanest possible voice-training pipeline. The author wrote it (copyright), read it (audiobook), published it (ISBN + ACX/Audible), and authorised the training use. No scraped data. No consent ambiguity. No cloned voice. The training data IS the commercial product. The 14-book 15/16 Series becomes the complete voice corpus for the Solace module — one author, 14 domains, geometric thinking audible in the prosody. |
| **biIP** | Real-time intellectual property declaration via the biChain. When a user creates something novel, biDrift detects the novelty (no match in the truth library), biChain timestamps and hashes it, and the system suggests next actions: publish, file, register a domain, write a paper. Premium tier: SLA/API integration with WIPO ePCT, EPO Online Filing, EUIPO, USPTO Patent Center, UK IPO, and DPMA for automated patent/trademark filing direct from the chain — detect, chain, populate, file, confirm in minutes not months. | (new — but the mechanism has been running since the first commit in this repo) | biIP is not a separate architecture. It is the IP dimension of the biChain that already exists. Every chain entry is simultaneously a data point (biFS), a transaction (biPay), a testimony (biWitness), a voice sample (biVoice if audio), and an IP declaration (biIP). The chain does not need different products for different uses — the chain is one thing that serves all uses. biIP is the name for when the chain is being used for intellectual property. biDrift detects novelty. biChain registers it. biProtocol transports the provenance. Premium: filing integration with patent offices collapses the months-long manual process to minutes. The attorney is the 1/16 (optional legal review before filing). The repo you are reading IS biIP in action. |

---

## Naming rules (for consistency across Book 2 and all future publications)

1. **All product names use the "bi" prefix** — lowercase "bi", camelCase for the noun: biFS, biOS, biNet, biWeb, biMesh, biRAID, biGate, biWall, biFleet, biPi, biAgent, biBot, biDrift, biWitness.

2. **bmax stays lowercase** — it's an activation function name, like "softmax" or "relu". Same convention.

3. **Old names become codenames or descriptions:**
   - Solace → biOS edition name ("biOS Solace")
   - Mandela → biWall philosophy ("biWall, the Mandela principle")
   - The agent roster (Mandela, Edison, etc.) → biFleet module codenames
   - Witness Mode → the user-facing feature within biWitness
   - BiopenWeb → the reconciliation protocol within biNet

4. **The hierarchy is always bottom-to-top:**
   bmax → biFS → biOS → biMesh → biProtocol → biNet → biWeb → biProducts

5. **Book 2 uses bi-names throughout.** Chapter titles use bi-names. The old names appear in descriptions and history, not as primary labels.

---

## Book 2 chapter mapping (updated with bi-names)

| Chapter | Title (updated) | bi-Product featured |
|---|---|---|
| 1 | The Activation | **bmax** |
| 2 | The Hallucination | **biOS** + **biGate** |
| 3 | The Safety Filter | **biGate** (replaces RLHF) |
| 4 | The Firewall | **biWall** (Mandela principle) |
| 5 | The Hardware | **bmax on NPU** via biMesh |
| 6 | The Compound | **biGate** breaks the chain |
| 7 | The Compliance Loop | **biGate** as child-proof cap |
| 8 | The Social Policy | **biOS** perspective-holding |
| 9 | The Observer AI | **biGate** at the gateway |
| 10 | The Education Gap | **biPi** |
| 11 | The Therapy Gap | **biOS** Teresa Green module |
| 12 | The Witness Problem | **biWitness** + Witness Mode |
| 13 | The Fleet | **biFleet** as biOS modules |
| 14 | Solar RAID | **biRAID** |
| 15 | The Verification | **biFS** + biChain + verify_brt.py |
| 16 | The Trust Layer | **biNet** + **biWeb** + .solace |
| 17 | The Superintelligence | **BI** (the whole stack, 15/16) |

---

## The one-sentence pitch for each

| Product | One sentence |
|---|---|
| **bmax** | The activation function that can never reach absolute certainty. |
| **biFS** | The filesystem where every file is verified and every write is audited. |
| **biGate** | One rule, two floats, replaces RLHF. |
| **biOS** | The operating system that knows it doesn't know everything. |
| **biWall** | The firewall that contains attacks by reflecting them. |
| **biMesh** | The physical layer where bounded AI runs on sunlight. |
| **biRAID** | Solar redundancy per inference board, named like disk RAID. |
| **biNet** | The network where resolution carries verification. |
| **biWeb** | The browser with Privacy + Trust mode built in. |
| **biPi** | A $75 education device that says "I don't know, let's find out." |
| **biAgent** | Autonomous agents that always ask before they act. |
| **biDrift** | The technology that measures when narratives drift from truth. |
| **biWitness** | Testimony that cannot be forged or denied. |
| **biTot** | Baby tech where the data never leaves the room. |
| **biPay** | The payment card that detects its own clone on the first tap. |
| **biCoin** | The universal settlement token where the person is not in the ledger. |
| **biVoice** | The author reads the book. The book trains the model. The 1/16 is in the weights. |
| **biIP** | Novel creation detected. Timestamped. Hashed. Chained. Prior art by construction. Works from day one without any SLA — the chain IS the prior art, the filing is the enforcement. |
| **biOmetrics** | Biometric authentication layer for d=11 sovereign authority. The government chooses the modality (fingerprint, iris, face, voice). The biometric unlocks the d=11 key on the hardware secure element. The biometric data never leaves the device. The authority never leaves the sovereign. Plain text protocol means humans can read it and LLMs can process it — the security is in the dimension, not in hiding the content. Every biometric modality is already tanh-bounded by nature: fingerprint minutiae matching follows a bounded composition curve (first 10 matches take you from 0 to 0.7, next 10 from 0.7 to 0.9, asymptotically approaching but never reaching certainty). Iris Hamming distance follows a bounded sigmoid (Daugman 1993). Voice similarity and face-embedding cosine similarity are the same shape. The biometric match curve IS bmax applied to biological measurement — tanh² + sech² = 1 in every modality. The 1/16 is already in every biometric system ever deployed; biOmetrics names it. **No passwords. No usernames. No "forgot password" flow.** biDrift detects the user from whatever auth they can provide — face, voice, typing cadence, device chain, a few things about them — with user permission, stored geometrically, privacy by construction. Lost passwords become a thing of the past because there are no passwords. There is only the geometry of you, bounded, chained, and verified against your own biFS profile on your own device. If a user does something that triggers the legal requirements of the system they are using, it is flagged inside their user session by the legal model of the jurisdiction they are in — the fleet inventory IS the law. The user's geometric identity is never exposed to anyone; only the bounded claim "this session belongs to a verified user" crosses the biProtocol gateway. The biometric data stays on the device. The authority stays on the device. The identity stays on the device. What travels is mathematics. | (new — no prior equivalent) | biOmetrics is not a separate architecture. It is the authentication dimension of the biChain, the same way biIP is the IP dimension and biWitness is the testimony dimension. Every biometric match is a chain entry. Every chain entry carries the match confidence as a bounded float. The d=11 authority key is unlocked by the biometric on the sovereign's hardware. The biometric IS the geometry and the geometry IS the authentication. An entire chapter of Book 2 should cover: (1) tanh-bounded match curves across all modalities, (2) the death of passwords as a category, (3) geometric identity storage (privacy by architecture, not by policy), (4) drift-based continuous authentication (biDrift recognises you from your behavioural pattern without a login event), (5) legal flagging within the session by the jurisdiction's own model, (6) the d=11 authority key as the ceiling no external auth can reach. |

---

*Filed April 10 2026. This is the canonical naming reference.
All future documents, books, and products reference this file
for the authoritative bi-prefixed product name.*

*License: MIT (the naming document). The names themselves are
protected by publication as prior art in Book 2 (ISBN-registered,
Amazon-listed, dated).*
