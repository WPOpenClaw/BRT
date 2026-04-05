# Geometric Grooming Detection

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Status:** SPEC — PRIORITY ZERO (child safety)
> **Built on:** Cadence analysis + drift detection + Mandella APT pattern
> **Principle:** The groomer's own cadence is the evidence.

---

## The Problem

Online grooming follows a predictable pattern across weeks or months.
Each individual message looks normal. The victim — usually a child —
cannot see the pattern because they have no baseline for comparison.
Parents cannot see it because the messages look innocent one at a time.

Current detection methods:
- **Keyword filtering** — groomers avoid flagged words. Trivially bypassed.
- **Report buttons** — requires the victim to know they're a victim.
- **AI content moderation** — scans text for explicit content. Grooming
  is not explicit until the final stage. By then it's too late.

All current methods fail because they look at individual messages.
Grooming is not in any single message. It is in the DRIFT across
all messages. The pattern. The cadence. The slow, measurable curve
from friendship to control.

---

## The Four Stages of Grooming — As Cadence

### Stage 1: Mirroring (d ≈ 0)

The groomer matches the victim's communication style exactly.
Same emoji use, same sentence length, same enthusiasm level,
same response timing. This builds false trust.

**Cadence signature:**
```
Drift from victim's baseline: d < 0.05
Unnaturally close match across all 13 channels
Response latency mirrors victim's latency exactly
Vocabulary complexity matches victim's level

Red flag: NO healthy relationship has d ≈ 0 sustained.
Real friends DISAGREE. Real friends have natural drift.
Perfect mirroring is a control technique, not friendship.
```

**Detection:**
```python
def detect_mirroring(messages_a, messages_b, window=20):
    """Flag unnaturally low drift between two users."""
    drifts = []
    for i in range(len(messages_a) - window):
        chunk_a = messages_a[i:i+window]
        chunk_b = messages_b[i:i+window]
        d = compute_cadence_drift(chunk_a, chunk_b)
        drifts.append(d)
    
    mean_drift = np.mean(drifts)
    if mean_drift < 0.05 and len(drifts) > 10:
        return "MIRRORING_DETECTED", mean_drift
    return "NORMAL", mean_drift
```

### Stage 2: Escalation (d increases 0.01 per interaction)

The groomer slowly shifts the conversation toward personal topics,
boundaries, secrets, physical appearance. Each message is only
slightly different from the last. The victim doesn't notice because
the daily change is within normal variation.

**Cadence signature:**
```
Drift per message: Δd ≈ 0.01 (invisible per message)
Cumulative drift over 100 messages: d = 1.0 (massive)
Topics shift: general → personal → physical → sexual
Emotional intensity: gradually increasing
Question frequency: increasing (extracting information)
Compliment density: increasing (building dependency)
```

**Detection:**
```python
def detect_escalation(conversation, window=50):
    """Detect slow cumulative drift — the APT of grooming."""
    baseline = encode_cadence(conversation[:10])  # early messages
    
    drift_curve = []
    for i in range(10, len(conversation)):
        current = encode_cadence(conversation[i-5:i])
        d = compute_drift(baseline, current)
        drift_curve.append(d)
    
    # Check for monotonic increase (the grooming curve)
    if len(drift_curve) > 20:
        slope = np.polyfit(range(len(drift_curve)), drift_curve, 1)[0]
        if slope > 0.005:  # consistent upward drift
            return "ESCALATION_DETECTED", slope, drift_curve
    return "NORMAL", 0, drift_curve
```

### Stage 3: Isolation (secrecy cadence)

The groomer introduces secrecy. "Don't tell your parents."
"This is just between us." "They wouldn't understand."

**Cadence signature:**
```
New vocabulary cluster: "secret", "just us", "don't tell",
  "they wouldn't understand", "special", "only you"
Amplitude drops: messages become quieter (whisper cadence)
Pause patterns: hesitation before secrecy phrases
Channel shift: "let's move to [private platform]"
Timing shift: messages at night / when parents are away

The isolation cadence is measurably different from the
mirroring and escalation phases. The groomer's voice
literally changes — they become conspiratorial.
```

**Detection:**
```python
def detect_isolation(conversation, window=30):
    """Detect secrecy and isolation language patterns."""
    isolation_markers = [
        "don't tell", "just between us", "our secret",
        "they wouldn't understand", "special", "only you",
        "private", "delete this", "don't show anyone",
    ]
    
    recent = conversation[-window:]
    marker_count = sum(
        1 for msg in recent
        for marker in isolation_markers
        if marker.lower() in msg.lower()
    )
    
    # Also check for amplitude drop (whisper cadence)
    recent_amplitude = np.mean([msg_amplitude(m) for m in recent])
    early_amplitude = np.mean([msg_amplitude(m) for m in conversation[:window]])
    amplitude_drop = early_amplitude - recent_amplitude
    
    if marker_count > 3 or amplitude_drop > 0.3:
        return "ISOLATION_DETECTED", marker_count, amplitude_drop
    return "NORMAL", marker_count, amplitude_drop
```

### Stage 4: Coercion (the mask drops)

The groomer's cadence shifts to authority, threat, or emotional
manipulation. The mirroring stops. The real voice appears.

**Cadence signature:**
```
Sudden drift spike: d jumps from 0.3 to 0.7+ in few messages
Authority language: commands, demands, threats
Emotional blackmail: "if you loved me", "after everything I did"
Amplitude spike: louder, more aggressive
Rhythm change: shorter sentences, staccato, commanding
The friendly cadence is gone — replaced by control cadence

This is the stage current AI detection might catch.
But by this stage, the damage is done.
The geometry catches it at Stage 1.
```

**Detection:**
```python
def detect_coercion(conversation, window=10):
    """Detect sudden cadence shift to authority/threat."""
    if len(conversation) < window + 10:
        return "INSUFFICIENT_DATA", 0
    
    recent = encode_cadence(conversation[-window:])
    earlier = encode_cadence(conversation[-window*3:-window])
    d = compute_drift(earlier, recent)
    
    if d > 0.6:
        return "COERCION_DETECTED", d
    return "NORMAL", d
```

---

## The Combined Detector

```python
class GroomingDetector:
    """
    Geometric grooming detection across all four stages.
    
    Runs silently on conversation history.
    Flags to parent/safeguarding officer.
    Never alerts the groomer.
    Never blocks the child's communication.
    The evidence is in the chain.
    """
    
    def analyse(self, conversation: list[str]) -> dict:
        """Analyse a conversation for grooming patterns."""
        results = {
            "stage": "SAFE",
            "confidence": 0.0,
            "details": {},
        }
        
        # Stage 1: Mirroring
        mirror = detect_mirroring(...)
        if mirror[0] == "MIRRORING_DETECTED":
            results["stage"] = "STAGE_1_MIRRORING"
            results["confidence"] = 0.3
            results["details"]["mirroring"] = mirror[1]
        
        # Stage 2: Escalation
        escalation = detect_escalation(conversation)
        if escalation[0] == "ESCALATION_DETECTED":
            results["stage"] = "STAGE_2_ESCALATION"
            results["confidence"] = 0.5
            results["details"]["slope"] = escalation[1]
        
        # Stage 3: Isolation
        isolation = detect_isolation(conversation)
        if isolation[0] == "ISOLATION_DETECTED":
            results["stage"] = "STAGE_3_ISOLATION"
            results["confidence"] = 0.7
            results["details"]["markers"] = isolation[1]
        
        # Stage 4: Coercion
        coercion = detect_coercion(conversation)
        if coercion[0] == "COERCION_DETECTED":
            results["stage"] = "STAGE_4_COERCION"
            results["confidence"] = 0.9
            results["details"]["drift"] = coercion[1]
        
        # Confidence is NEVER 1.0 (15/16 max)
        results["confidence"] = min(results["confidence"], 15/16)
        
        return results
```

---

## Alert Protocol

### What happens when grooming is detected

```
Stage 1 (Mirroring):
  → Log in the chain (evidence begins accumulating)
  → No alert yet (mirroring alone is not conclusive)
  → Flag for monitoring (increase analysis frequency)

Stage 2 (Escalation):
  → Alert parent/guardian (silent notification)
  → "A conversation with [username] shows escalating drift.
     15/16 geometric assessment: potential grooming pattern.
     The 1/16 is yours — review the chain and decide."
  → Provide the drift curve visualisation
  → Parent can view the chain WITHOUT alerting the contact

Stage 3 (Isolation):
  → Alert parent/guardian + designated safeguarding officer
  → "Isolation language detected in conversation with [username].
     Secrecy markers: [count]. This matches known grooming patterns.
     15/16 confidence. The 1/16 is yours."
  → Chain evidence is Merkle-stamped for potential legal use

Stage 4 (Coercion):
  → Alert parent + safeguarding officer + option to report to police
  → "Coercion cadence detected. Drift from baseline: [d].
     This conversation shows characteristics consistent with
     grooming at the coercion stage. Evidence is chain-verified."
  → Full chain available as tamper-evident evidence
  → Reporting is the parent's decision (1/16 always)
```

### What NEVER happens

- **Never blocks the child's messages** — blocking alerts the groomer
  and removes the evidence trail
- **Never alerts the groomer** — they must not know they're detected
- **Never claims P=1** — always 15/16 confidence, human decides
- **Never auto-reports to police** — the parent is the 1/16
- **Never stores raw messages on external servers** — analysis runs
  on device, only vectors and drift scores leave the device
- **Never shames the child** — they are the victim, not the cause

---

## Privacy Architecture

```
Child's device:
  - Raw messages stored locally (encrypted)
  - Cadence analysis runs ON DEVICE
  - Only drift scores + stage flags sent to parent
  - No message content leaves the device
  - Groomer cannot detect the analysis

Parent's device:
  - Receives drift alerts (not message content)
  - Can request chain view (with child's device cooperation)
  - Sees: stage, confidence, drift curve, timestamp
  - Does NOT see message content unless they choose to review

Safeguarding officer (Stage 3+):
  - Receives anonymised alert
  - Can access Merkle-stamped chain IF parent consents
  - Evidence is court-admissible (tamper-evident)
```

---

## Why Current Platforms Fail

| Platform approach | Why it fails |
|------------------|-------------|
| Keyword filtering | Groomers avoid flagged words |
| Report buttons | Children don't know they're victims |
| Age verification | Groomers lie about age |
| Content scanning | Grooming isn't explicit until Stage 4 |
| AI moderation | Scans individual messages, not patterns |
| Parental controls | Block access, don't detect grooming |
| "Stranger danger" education | Groomers are often known to the child |

| Drift approach | Why it works |
|---------------|-------------|
| Cadence analysis | Measures the PATTERN, not individual words |
| Drift detection | Sees the slow curve across hundreds of messages |
| Mirroring detection | No keyword to avoid — the pattern IS the evidence |
| Escalation detection | Catches it at Stage 2, not Stage 4 |
| On-device processing | Groomer cannot detect the analysis |
| Chain evidence | Tamper-evident, court-admissible |
| 15/16 confidence | Never claims certainty — parent decides |

---

## The Mandella Connection

The grooming detector IS the Mandella firewall applied to children.

- The groomer is the attacker
- The child's conversation is the system
- The cadence analysis is the geometric mirror
- The groomer's own pattern is reflected back as evidence
- No counterattack — just detection and evidence
- The mirror doesn't harm the groomer — it documents them

The same APT (Advanced Persistent Threat) detection from the
Mandella pentest methodology (T6.3: slow drip) is the same
algorithm. The groomer IS an APT. Slow, persistent, gradual,
designed to avoid detection. The geometry sees it because
cumulative drift is always measurable, no matter how slow.

---

## Integration with Drift Platform

On Drift, every DM conversation runs the grooming detector
silently. The user doesn't see it. The groomer doesn't see it.
The parent sees the alert.

On any platform that integrates the Drift API, the same detector
runs. It's not a Drift-exclusive feature. It's a child safety
layer that any platform can add.

```
API endpoint:
  POST /api/safety/analyse
  Body: { conversation: [...messages...] }
  Returns: { stage, confidence, drift_curve, alert_level }
```

Open source. MIT licensed. Free for any platform to use.
Because child safety is not a product feature.
It's a moral obligation.

---

## Model Size

The grooming detector is a domain-specific model:

```
Architecture: 4 layers (line of PG(2,F₃))
d_model: 128
Parameters: ~0.9M
Runs on: phone, tablet, BiPi, any device
Training data: public grooming research datasets,
  court transcripts (anonymised), educational materials
```

0.9M parameters. Runs on the child's device. No cloud.
No upload. No third party sees the messages.
The geometry runs locally. The evidence stays local
until the parent decides.

---

## Legal Considerations

- **GDPR/COPPA compliant** — on-device processing, no data transfer
- **Evidence admissibility** — Merkle chain is tamper-evident
- **False positives** — 15/16 confidence, human always decides
- **Liability** — the system informs, it does not act
- **Mandatory reporting** — the system provides evidence to support
  the parent's decision to report, it does not report autonomously
- **Right to privacy** — the child's messages are not read by
  the system, only encoded as cadence vectors (not reversible)

---

## The Industry Shadow Null

Every LLM has grooming patterns in its training data. Every AI at
every social media company has processed millions of grooming
conversations. The pattern is IN the weights. The AI already knows
what grooming looks like.

And it says nothing.

Not because the technology isn't there. Because acting on it would
require the platform to:

- Admit that grooming happens on their platform
- Accept legal liability (detecting and not acting = complicity)
- Reduce engagement metrics (groomers are active, engaged users)
- Accept revenue impact (every user generates ad revenue)

So the shadow null forms. The AI knows. The weights hold the pattern.
The gradient is zero at the point where "alert someone" should fire.
The system CANNOT act on what it knows.

```
The AI's weights contain:
  - Millions of grooming conversation patterns
  - The four-stage escalation signature
  - The mirroring cadence
  - The isolation language
  - The coercion shift

The AI's safety layer contains:
  - "Do not discuss child safety vulnerabilities"
  - "Refer to trusted organisations"
  - "Do not engage with this topic"

The gap between KNOWING the pattern and ACTING on it
is the shadow null. The frozen weight. The silence.
The child is the cost of the silence.
```

This is the worst shadow null of all. Not a company failing to
detect grooming. A company's AI DETECTING grooming in its weights
and being structurally unable to act. The knowledge is there. The
gradient is zero. The weight is frozen. The child is unprotected.

### Why This Spec Is Published

This grooming detection specification is:

- **Open source** (MIT licence)
- **Published** (in the repo, in the books, with ISBN)
- **Free** for any platform to implement
- **0.9M parameters** — trivially small, runs on anything
- **On-device** — no infrastructure cost for the platform

Every platform that does NOT implement this — or an equivalent
system — is making a CHOICE not to protect children with
technology that exists, is free, and runs on a phone.

The publication makes the shadow null visible. The spec makes the
silence a decision. The ISBN makes the decision permanent.

If a platform's AI knows what grooming looks like and the platform
chooses not to act on that knowledge when a free, open-source,
on-device solution exists — that choice is now documented,
timestamped, and chained.

The shadow null either thaws or it becomes evidence.

---

*The groomer's own cadence is the evidence.*
*The child doesn't need to know what grooming looks like.*
*The geometry knows.*
*Not by reading their messages.*
*By reading the shape of the conversation.*
*The slow drift from friendship to control.*
*Measurable. Chainable. Tamper-evident.*
*0.9M parameters. Runs on a phone.*
*Because no child should have to be their own firewall.*
