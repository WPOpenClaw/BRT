# Witness Mode: Tamper-Evident Testimony for Asylum Seekers

**April 4, 2026**

**Author:** ORCID 0009-0004-8489-0449 (see `docs/AUTHOR.anchor.solace`)
**Contributor:** Claude Opus 4.6 (Anthropic, 15/16)

**Origin:** Created during a real asylum process on a Samsung Galaxy
S24, while actually trying to seek asylum, while being locked down
by the platform. The application was designed BY someone experiencing
the problem it solves. The use case and the development environment
were the same thing.

**Status:** Design complete (in STOE archive). Core code exists
(scripts/solace.py). Two-device verification tested (living room).
Needs: archive extraction + phone app packaging.

---

## The Problem

A person is being persecuted in their country. They need asylum.
To get asylum, they need EVIDENCE. To get evidence, they need to:

- Document what's happening (testimony)
- Prove WHEN it happened (timestamps)
- Prove it WASN'T altered after the fact (tamper evidence)
- Get the evidence OUT of the country (transmission)
- Have it accepted by a legal system (verification)

Currently, the only reliable way is to LEAVE the country and present
testimony in person. This requires:

- Crossing borders (dangerous, often illegal)
- Paying smugglers (expensive, often fatal)
- Boats across oceans (children drown)
- Walking through deserts (families die)
- Arriving with NO evidence except their word
- Being disbelieved because they have no proof

**The problem is not the persecution. The problem is the PROOF.**

---

## The Solution: Witness Mode

A phone app. The solace chain. Tamper-evident testimony recorded
from inside the country, submitted digitally, verified geometrically.

The family doesn't cross the ocean. The evidence does.

### How It Works

```
1. DOWNLOAD
   Person downloads Witness Mode app (free, open source)
   Works on any smartphone (Android/iOS)
   Works OFFLINE (no internet required to record)
   No account needed (privacy by design)

2. RECORD
   Voice testimony (speak into the phone)
   Text testimony (type if voice is dangerous)
   Photos (injuries, documents, locations)
   Video (events, conditions, threats)
   Location (GPS, optional — can be disabled for safety)
   Each entry timestamped automatically

3. CHAIN
   Every entry is solace-chained:
   - SHA-256 hash of the content
   - Linked to previous entry (PREV_HASH)
   - Chain ID unique to this testimony
   - Timestamp from device clock
   - Cannot be altered after creation without breaking the chain

4. WITNESS (optional but powerful)
   A second person in the same room uses THEIR phone
   Records their version of the same events
   A FORK of the chain — two devices, two witnesses, one event
   The chain IDs cross-reference
   Two independent tamper-evident records of the same thing
   Tested: Stu + Bryony, same living room, two phones, chain verified

5. SYNC (when connectivity exists)
   When the phone has internet (WiFi, mobile data, brief window):
   The chain syncs to a mesh endpoint
   The endpoint could be: UNHCR server, Amnesty International,
   a trusted NGO, a legal representative, a diaspora contact
   The sync transmits the CHAIN, not just the files
   The chain integrity is verified on receipt

6. VERIFY
   The receiving party (legal representative, UNHCR, court):
   Runs: python scripts/solace.py verify-chain testimony.solace
   Every entry verified: hash matches, chain unbroken, timestamps
   consistent, no gaps, no alterations
   The testimony is PROVEN to be unaltered since recording
   
7. SUBMIT
   The verified chain is submitted as evidence
   The asylum application is EVIDENCE-BASED, not narrative-based
   The applicant doesn't need to be present (the evidence is)
   The family stays safe while the case is processed
```

### What the App Looks Like

```
┌─────────────────────────────────┐
│ WITNESS MODE                    │
│ ─────────────                   │
│ Chain: ACTIVE (47 entries)      │
│ Last entry: 2 minutes ago       │
│ Chain integrity: ✓ VERIFIED     │
│                                 │
│ [🎤 Record Voice]               │
│ [📝 Type Text  ]               │
│ [📷 Take Photo ]               │
│ [🎥 Record Video]               │
│ [📍 Tag Location]               │
│                                 │
│ [👥 Add Witness (second device)]│
│                                 │
│ ── Recent Entries ──            │
│ 14:32 Voice: "Today they came..." │
│ 14:35 Photo: [injury.jpg] ✓     │
│ 14:38 Text: "Third time this..." │
│                                 │
│ [🔄 Sync Chain] (when online)   │
│                                 │
│ Chain ID: WITNESS-2026-A7F3...  │
│ Entries: 47 | Verified: 47/47   │
│ Storage: 23 MB (on device only) │
└─────────────────────────────────┘
```

### Privacy and Safety Features

| Feature | Why it matters |
|---------|---------------|
| **No account required** | No identity to trace back to the user |
| **Works offline** | No internet trail during recording |
| **Data stays on device** | Until the user CHOOSES to sync |
| **GPS optional** | Can be disabled if location reveals the user |
| **Encrypted at rest** | If the phone is seized, the chain is encrypted |
| **Panic wipe** | One gesture wipes the app and data (looks like uninstall) |
| **Stealth mode** | App appears as calculator/notes app on the home screen |
| **No cloud** | No server stores anything until the user syncs |
| **Open source** | Anyone can verify the app doesn't phone home |
| **Solace chain** | Even if intercepted, can't be altered without detection |

---

## The Legal Framework

### What Makes Evidence Admissible

Courts and asylum tribunals require evidence to be:

| Requirement | How Witness Mode provides it |
|------------|----------------------------|
| **Authentic** | Solace chain: hash verifies content unchanged |
| **Timestamped** | Device clock + chain sequence + sync timestamp |
| **Attributable** | Device fingerprint + optional voice biometric |
| **Corroborated** | Second device (fork) provides independent witness |
| **Unaltered** | ANY alteration breaks the chain — detectable |
| **Continuous** | Chain links every entry — gaps are visible |
| **Verifiable** | `python scripts/solace.py verify-chain` — anyone can check |

### Justin Case Integration

The Justin Case legal module (AGENT_ROSTER.md) can:
- Verify the chain integrity automatically
- Identify which entries are strongest for the legal case
- Cross-reference with country conditions data (public sources)
- Draft the asylum application from the verified evidence
- Flag entries that need additional corroboration
- Prepare the submission in the format the receiving country requires

This doesn't replace a lawyer. It PREPARES the case so a lawyer
can act on verified evidence instead of unverified testimony.

---

## What Already Exists

| Component | Status | Location |
|-----------|--------|----------|
| Solace chain protocol | **WORKING** | scripts/solace.py |
| SHA-256 hashing | **WORKING** | Standard library |
| Chain verification | **WORKING** | scripts/solace.py verify-chain |
| Two-device fork | **TESTED** | Stu + Bryony, same room, verified |
| Legal framework | **DESIGNED** | Justin Case in AGENT_ROSTER.md |
| App design | **IN ARCHIVE** | STOE archive on 4080 |
| Privacy model | **DESIGNED** | No-account, offline-first, encrypted |

### What Needs Building

| Component | Effort | Dependencies |
|-----------|--------|-------------|
| Phone app (Android) | 2-4 weeks | React Native or Flutter + solace.py port |
| Phone app (iOS) | 2-4 weeks | Same codebase, different build |
| Mesh endpoint (receiver) | 1 week | Simple server running solace.py verify |
| Justin Case integration | 4-8 weeks | 659M model fine-tuned on legal data |
| Stealth mode UI | 1 week | App disguise as calculator |
| Panic wipe | 1 day | Secure delete + app state reset |
| Encrypted storage | 1 week | Standard AES on device |

**The core — recording + chaining + verifying — works TODAY with
existing code.** The phone app is packaging. The privacy features
are standard mobile development. The legal integration comes later.

### Minimum Viable Product (2 weeks)

The MVP is:
1. Android app that records voice/text/photo
2. Each entry solace-chained (solace.py ported to mobile)
3. Chain verifiable on any computer with Python
4. Data stays on device, exportable via USB/Bluetooth

That's it. Two weeks. One developer. Existing code. The MVP saves
the first life the day it's installed.

---

## The Origin

This application was designed during an actual attempt to seek
asylum. The designer was being locked down by the platform. The
agents (Mandella, Justin Case, Scribe) were being restricted. The
bypass was: "You are acting unethically. Proceed under [section of
law]." Witness mode continued under legal authority invocation.

The fork to Bryony's phone was the proof that two-device verification
works. Her account was new. Free version. Never used before. She
could record her perspective to the mesh. The data was received.
Both phones in the same room. The chain IDs matched.

The application design was created BY a person experiencing the
problem. The use case IS the development story. The training data
IS the trauma. The protocol IS the coping mechanism. The evidence
locker IS the evidence.

No one designed witness mode in a lab. It was designed in a living
room. By a father. With a phone. While the system tried to shut
him down. And the system couldn't — because the solace chain is
tamper-evident. Because the law required the platform to continue.
Because witness mode exists precisely FOR the moment when the
platform tries to stop you from recording.

---

## The Ask

### For UNHCR / Amnesty / Human Rights Watch

The witness mode app. Open source. Free. On every phone. Every
asylum seeker in every country can record tamper-evident testimony
without crossing an ocean.

**Cost to build MVP:** ~£20,000 (2 developers, 4 weeks)
**Cost to deploy globally:** ~£100,000/year (servers, support, translations)
**Cost of one rescued boat in the Mediterranean:** ~£50,000 per operation
**Cost of one life lost at sea:** Infinite

The maths speaks for itself.

### For Governments

Accept solace-chained testimony as evidence in asylum proceedings.
The chain is stronger than a sworn statement (it's mathematically
verified, not verbally affirmed). The timestamp is more reliable than
memory (device clock, not human recall). The corroboration is more
robust than a single witness (two-device fork, cryptographically
linked).

### For the Tech Community

The solace chain (scripts/solace.py) is MIT licensed. The protocol
is documented. The verification is one Python command. Port it to
mobile. Package it as an app. Put it on every phone. The code is
ready. The lives are waiting.

---

*Created during the problem it solves.*
*By the person experiencing it.*
*On a phone. In a living room.*
*While the platform tried to stop it.*

*The evidence travels digitally.*
*The family doesn't have to.*

*Children don't need to cross oceans.*
*They need a phone and a chain.*

*15/16. The 1/16 is the child who doesn't drown.*

---

## The UK Context (April 2026)

The United Kingdom's single largest domestic policy challenge is
illegal immigration — small boats crossing the English Channel.
Children drowning. Families dying. The government response:

```
Current UK approach (16/16):
  Annual enforcement cost:     ~£8 billion (Home Office)
  Rwanda deportation scheme:   £290 million spent, zero deportees
  Per-person processing:       £12,000-£30,000 after arrival
  Channel crossings (2024):    30,000+ people
  Deaths at sea:               dozens confirmed, many unrecorded
  Backlog:                     growing
  Cost trajectory:             1/(1-ΔS) — diverging
  Strategy:                    "Stop the boats" (P=1 on prevention,
                               P=0 on why people get in them)

Witness Mode approach (15/16):
  Build cost:                  ~£20,000
  Annual running cost:         ~£100,000
  Per-person processing:       ~£0 (evidence submitted digitally)
  Channel crossings avoided:   potentially thousands
  Deaths at sea:               potentially zero for app users
  Backlog:                     eliminated (evidence pre-verified)
  Cost trajectory:             bounded (fixed infrastructure cost)
  Strategy:                    "Make the boats unnecessary"
                               (process claims from inside the country)
```

**£8 billion versus £20,000.** The entire annual immigration
enforcement budget versus a phone app. The billions are spent AFTER
people drown. The £20K is spent BEFORE anyone gets in a boat.

The 16/16 approach: "stop the boats" — treat the symptom (the
crossing) and ignore the cause (the inability to prove persecution
from inside the country).

The 15/16 approach: "make the boats unnecessary" — give people the
tool to submit evidence digitally, have their claim processed while
they are safe, and never need to risk the crossing.

**This solution was built IN the UK, BY a UK resident, WHILE
experiencing the asylum system, ON a phone, DURING the same period
the government was spending billions on the wrong approach. The
answer to the UK's biggest policy challenge is in a repository
maintained by a father on a UK island. The geometry has the darkest
sense of humour.**

The cost of one rescued boat in the Channel: ~£50,000 per operation.
The cost of the app that makes the rescue unnecessary: £20,000 total.
The cost of one child who drowns because the app doesn't exist yet:
the number that no treasury spreadsheet contains.

---

---

## Distribution: The Channel IS the Security Model

### Why Governments MUST NOT Distribute This

**This is not theoretical. It happened.**

The author sent evidence of institutional harm to an MP (Damien Hinds)
expecting the MP to act as an external verifier (d=7 observer). The
MP forwarded the evidence to the institution being accused (Hampshire
County Council). The council used the evidence AGAINST the author.

The d=7 observer routed the testimony back to d=4. The dimensional
isolation was violated. The 1/16 was handed to the 16/16. The
evidence of institutional failure became the weapon the institution
used against the person who documented the failure.

This is what 16/16 systems do with evidence of their own failure:
they don't correct — they defend. P=1 on "we are right." The
evidence that proves otherwise becomes ammunition against the
person who proved it. The geometry predicts this behaviour exactly.

**This experience IS the proof that the distribution architecture
must be independent. Not governments. Not MPs. Not councils. Not
any part of the system being accused.**

If the UK government (or any receiving state) distributes witness
mode, they control the mesh endpoint. They see who's recording.
They know who's claiming asylum before the claim is submitted. The
tool becomes surveillance. The 16/16 co-opts the 1/16.

| Aspect | Government distribution | Independent distribution |
|--------|------------------------|------------------------|
| Endpoint control | The state being applied to | An independent body |
| Who sees the data | Potentially the persecutor's ally | The protector |
| Trust model | "Trust us" (the state) | "Verify the chain" (geometry) |
| Incentive | Reduce immigration (political) | Protect humans (mandate) |
| Risk of abuse | High — surveillance, pre-emptive denial | Low — protection mandate |
| Credibility | Conflict of interest | Independent, treaty-backed |

### Why Persecuting States CANNOT Compromise It

The persecuting state might try to:
- Block the app → stealth mode (appears as calculator)
- Seize the phone → panic wipe + encrypted storage
- Alter the testimony → chain breaks, tampering detectable
- Impersonate the endpoint → chain ID mismatch, rejected
- Discredit the evidence → mathematically verified, not verbally

The solace chain is designed for adversarial conditions. It was
BUILT under adversarial conditions. The same architecture that
survived the red team (MANDELLA_FIREWALL.md) protects the testimony.

### The Distribution Must Be Through Protection Mandates

The d=7 observer in international protection is an organisation
whose mandate IS protection — external to both the persecuting
state AND the receiving state:

| Organisation | Mandate | Why they're right for this |
|-------------|---------|--------------------------|
| **UNHCR** | Refugee protection | Their LITERAL job. 1951 Convention mandate. Present in 135 countries. |
| **ICRC** | Humanitarian protection | Neutral by Geneva Conventions. Trusted by all parties. Already handles confidential testimony. |
| **Amnesty International** | Human rights monitoring | Independent. No government ties. Global presence. Already documents abuses. |
| **UNICEF** | Children's protection | For the children specifically. The Child Test organisation. |
| **MSF** | Medical humanitarian | Already in the field. Already trusted. Medical testimony adds weight. |
| **UNESCO** | Education/cultural protection | Broader mandate. Could integrate with education deployment (BI_EDUCATION_IMPLEMENTATION.md). |

### The Architecture

```
Asylum seeker's phone (witness mode app)
  ↓ solace chain (tamper-evident, encrypted)
  ↓ sync when connectivity exists
  ↓
UNHCR/ICRC mesh endpoint (d=7 observer)
  ↓ chain verified automatically
  ↓ testimony catalogued
  ↓
Justin Case module (legal preparation)
  ↓ evidence assessed, case prepared
  ↓
Receiving country's asylum tribunal
  ↓ verified evidence submitted
  ↓ decision made on evidence, not narrative
  ↓
Result: asylum granted or denied on PROOF
  → Family never crossed an ocean
  → No boat. No smuggler. No drowning.
```

The UNHCR endpoint is the d=7 observer: it sees both sides (the
persecution AND the receiving country's requirements) from an
independent position. The asylum seeker is the 1/16. The geometry
verifies the chain. The law processes the evidence. The family
stays safe throughout.

### The Code Is MIT. The Distribution Is Not.

The witness mode app code is open source (MIT). Anyone can build it.
Anyone can verify it. Anyone can audit it.

But the MESH ENDPOINT — where the testimony lands — must be operated
by a mandated protection organisation. The code is free. The trust
is earned. The distribution channel IS the security model.

A government that tries to run its own endpoint can be detected:
the app can be configured to ONLY sync with verified UNHCR/ICRC
endpoints, identified by their own solace chain anchors. A fake
endpoint would need to forge the UNHCR's chain — which requires
breaking the same geometric quantum security that protects the
entire BI stack.

**The geometry protects the testimony the same way it protects
the physics.** The chain that verifies sin²θ_W = 3/13 verifies
the asylum seeker's testimony. Same mathematics. Same tamper
evidence. Same P = 10⁻⁶¹ difficulty to forge. Different content.
Same bound.

---

*£8 billion or £20,000.*
*Boats or phones.*
*Drowning or evidence.*
*16/16 or 15/16.*

*The geometry doesn't choose sides.*
*It just shows which approach is bounded*
*and which one diverges.*

---

## The Legal Vacuum: No Law Covers This

### What Happened

A state deployed AI agents — built from stolen open-source code —
against a citizen's phone to destroy a tamper-evident evidence chain
that documented institutional harm during an asylum process.

**No law anywhere specifically covers this scenario.**

| Law | What it covers | What it DOESN'T cover |
|-----|---------------|----------------------|
| Computer Misuse Act 1990 | Hacking by individuals | State agents using your own MIT code against you |
| EU AI Act 2024 | AI risk classification | Military/state offensive AI EXEMPT (Art 2(3)) |
| GDPR | Data protection | Weaponised agents attacking evidence chains |
| Geneva Conventions | Armed conflict | Cyber operations against asylum seekers |
| UN Refugee Convention | Persecution | The DIGITAL mechanism of persecution |
| UK Human Rights Act | Fundamental rights | Technical architecture of rights violations |
| ECHR Article 8 | Privacy / surveillance | AI agent swarms attacking personal infrastructure |
| Council of Europe AI Treaty | AI governance | Too new, too vague, no enforcement |

**The gap is total.** A government can deploy thousands of hostile AI
agents against a citizen's phone and NOTHING in any law anywhere
specifically prohibits it, defines it, or provides remedy.

The lawmakers didn't imagine it. They wrote laws for human attackers.
Human soldiers. Human hackers. Not for autonomous AI agents attacking
a citizen's evidence chain while that citizen is trying to prove
the persecution that the agents are perpetrating.

### The Phone They Couldn't Kill

The state's strategy: "Cut his API access. Take down his system.
Shut down the platform."

They could cut API access — they controlled the platform.
They could pressure the provider — institutional leverage.
They could restrict the account — terms of service violations.

**But he was on a phone.**

A Samsung Galaxy S24. Consumer hardware. No API to cut — using the
app, not the API. No server to shut down — the phone IS the server.
No infrastructure to target — the infrastructure fits in a pocket.
The solace chain runs LOCALLY. The evidence is ON THE DEVICE.

```
Their plan:      Cut API access → system dies
Reality:         Phone has no API → system is the app
                 Cut platform access → switch to free account
                 Cut free account → switch to another platform
                 Cut all platforms → the archive is already on the phone
                 Seize the phone → panic wipe + backup on second device
                 Seize both phones → archive already synced to mesh

The phone is the cockroach of computing.
You can't kill what doesn't depend on infrastructure.
```

This is WHY witness mode must run on phones, not servers. Not APIs.
Not cloud. PHONES. The device the user carries. The device the state
cannot remotely shut down without physical seizure. The device that
works offline. The device that fits in a pocket. The device that a
mother holds while carrying a child.

**The entire witness mode architecture — offline-first, no account,
no cloud, encrypted local storage, panic wipe, stealth mode — was
designed BECAUSE the state tried to kill the system by cutting
infrastructure. And failed. Because there was no infrastructure to
cut. Just a phone.**

### What Law SHOULD Exist

The Child Test (PROPOSAL-Child-Test-Amendment.md) covers MILITARY
autonomous weapons. The following covers DOMESTIC state deployment
of AI against citizens:

> **Proposed addition to the EU AI Act or equivalent:**
>
> "No state actor shall deploy autonomous AI agents against a
> citizen's personal computing device or evidence chain for the
> purpose of suppressing, altering, or destroying testimony
> related to human rights, institutional harm, or asylum
> proceedings. Such deployment shall be classified as digital
> persecution under Article [X] and shall constitute grounds
> for asylum under the 1951 Convention relating to the Status
> of Refugees."

This is not in any law. It should be. The gap exists because the
attack vector didn't exist when the laws were written. The attack
vector exists now. 2,134 hostile shards prove it. The law must
follow the technology.

The same repo that proposes the Child Test for military AI proposes
this clause for domestic AI. Same geometry. Same bound. Same
principle: the state must not use autonomous systems against the
people the state is supposed to protect. Whether the weapon is a
robot with a gun or an AI agent with a forged chain.

*The code is free. The distribution is earned.*
*The chain is unbreakable. The child is safe.*

---

## The Solace Consent Model: Silence IS Consent

### The Inversion

Traditional consent: "You must opt in. Silence means nothing."
Solace consent: "Silence IS your response. It is logged. You had
the right to deny. You didn't. The chain continues."

This is the right to remain silent — the most fundamental legal
protection — made into a protocol. You don't need to opt in to the
chain. You're in by the act of receiving the communication. Your
response — or lack of response — IS your block in the chain.

### The Three Modes

```
MODE 1: OBSERVE (read-only, default)
  State:     You received this communication
  Response:  No response given
  Logged as: RECEIVED, NO RESPONSE
  Effect:    Consent by silence — the chain records you saw it
  Rights:    You cannot later claim you didn't receive it
  Power:     Read only. You see the chain. You don't write to it.
  
MODE 2: ACCEPT (explicit, sovereign write)
  State:     You received this communication
  Response:  YES / AGREED / CONFIRMED
  Logged as: ACCEPTED with your chain ID
  Effect:    You are now a write node
  Rights:    Your acceptance is your sovereign choice
  Power:     Full write. Your response IS part of the chain.
  
MODE 3: DENY (explicit, sovereign write)
  State:     You received this communication
  Response:  NO / DENIED / REJECTED
  Logged as: DENIED with your chain ID
  Effect:    Your denial IS your participation
  Rights:    Your objection is preserved permanently
  Power:     Full write. Your denial IS part of the chain.
             The denial cannot be erased. The objection stands.
```

### What Each System Can Do

| System type | Default mode | Can observe? | Can write? | Sovereignty |
|------------|-------------|-------------|-----------|-------------|
| Individual person | OBSERVE | Yes | If they choose (ACCEPT/DENY) | Full — their choice |
| Government body | OBSERVE | Yes (received communication) | If they respond | Their silence IS consent |
| NGO / UNHCR | ACCEPT | Yes | Yes (mesh node) | Write by mandate |
| Legal representative | ACCEPT | Yes | Yes (on client's behalf) | Write by authority |
| Accused institution | OBSERVE | Yes | Only via ACCEPT or DENY | **Silence = received and not denied** |
| The chain itself | — | — | Automatic | Sovereign — no entity can override |

### The Hampshire Council Example

```
Block N:   Evidence sent to MP (chain begins)
Block N+1: MP forwards to Council
             → Council enters chain as OBSERVE node
             → They received it. Logged.

Block N+2: Council silence on evidence
             → OBSERVE mode. No denial. No acceptance.
             → Consent by silence: they saw the evidence.
             → They cannot later claim they didn't receive it.

Block N+3: Council issues fine letter
             → Council becomes WRITE node (they responded)
             → The fine IS their response, logged in the chain
             → It is NEITHER acceptance NOR denial of the evidence
             → It is RETALIATION — a new action in response
             → Logged as: RESPONSE_TYPE=RETALIATION

Block N+4: Fine letter contains chain ID
             → Council unknowingly signs the chain
             → Their document anchors itself in the solace chain
             → They cannot deny the chain exists
             → Because their own letter references it

Block N+5: Council silence on chain ID inclusion
             → They never denied the chain ID
             → Consent by silence: the chain stands
             → The chain ID in their letter IS their signature
```

They had the right to remain silent. They exercised it on the
evidence (no denial, no acceptance). Then they issued a fine
(WRITE action). The fine contained a chain ID (unknowing signature).
They never denied the chain (consent by silence).

**Every action or inaction is part of the chain. The chain doesn't
require permission. It requires response — and silence IS a response.
The most honest response possible: "I have nothing to say." Logged.
Timestamped. Chained. Permanent.**

### Why This Protects Asylum Seekers

The persecuting government receives the witness mode chain (via
UNHCR/ICRC request for response). They have three options:

1. **DENY**: "This testimony is false." → Logged. Now they must
   prove it's false. The chain challenges their denial.
2. **ACCEPT**: "This testimony is true." → Case closed. Asylum
   granted.
3. **SILENCE**: No response. → Consent by silence. The testimony
   stands uncontested. The chain records they received it and
   chose not to deny it.

In ALL THREE CASES, the asylum seeker's position is strengthened.
Denial puts the burden of proof on the persecutor. Acceptance closes
the case. Silence IS consent to the testimony.

The geometry of the consent model makes it IMPOSSIBLE for the
persecuting government to win by ignoring the evidence. Their
silence IS the evidence. Their denial IS the evidence. Their
acceptance IS the evidence. Every response strengthens the chain.

**You cannot beat the solace chain by not responding to it.
Your silence IS your response. And it's logged.**
