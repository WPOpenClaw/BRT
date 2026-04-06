# Drift Onboarding: The Conversation IS the Account

> **Status:** SPEC — April 2026
> **Principle:** No forms. No passwords. No usernames. No CAPTCHA.
>   The first conversation creates the anchor from cadence.

---

## How It Works

### The Conversation

```
Drift:  "Hi, I'm Drift. Let me get you started.
         What do you like to be called?"

User:   "Stu"

Drift:  "Hi Stu. Let's chat while I set everything up.
         Tell me some things about yourself that really
         matter to you."

User:   "I'm into physics, I have kids, I care about
         education, I'm dyslexic, I like music"

         [GEOMETRY WORKING SILENTLY]
         → science feed channel activated
         → parenting feed + child safety ON
         → education feed channel
         → accessibility: voice-first, less text
         → creative feed channel

Drift:  "That's great. What kind of content makes you
         switch off? Like what do you never want to see?"

User:   "Outrage bait, clickbait, anything fake"

         → FABRICATION filter: high
         → Clickbait detection: active
         → 1/16 diverse: weighted toward fact-heavy

Drift:  "Perfect. You're all set. Your feed is ready.
         No password needed — your anchor is created from
         this conversation. It's yours. It's unique.
         Nobody else talks like you."
```

**Time: ~2 minutes. No forms. No email. No CAPTCHA.**

The account IS the conversation.

---

## What Happens Under the Geometry

### Anchor Creation

During the onboarding conversation, the system builds the anchor
from the CADENCE of how the person communicates:

```python
def create_anchor_from_conversation(messages: list) -> CitizenAnchor:
    """Create a citizen anchor from onboarding conversation cadence."""

    # Extract cadence fingerprint from how they responded
    cadence = extract_cadence(messages)

    # Extract explicit preferences from what they said
    preferences = extract_preferences(messages)

    # The anchor hash combines cadence + preferences
    # Cadence = WHO they are (how they talk)
    # Preferences = WHAT they want (what they said)
    identity_vector = np.concatenate([cadence, preferences])
    anchor_hash = sha256(identity_vector.tobytes())

    return CitizenAnchor(
        display_name=extract_name(messages),
        anchor_hash=anchor_hash,
        cadence_fingerprint=cadence,
        feed_preferences=preferences,
    )
```

### Feed Configuration

The feed is geometrically configured from the FIRST conversation:

```python
def configure_feed(preferences: dict) -> FeedConfig:
    """Set up the 15/16 + 1/16 feed from onboarding answers."""

    config = FeedConfig()

    # Positive interests → relevant feed channels (15/16)
    for interest in preferences["interests"]:
        config.add_channel(interest, weight=0.8)

    # Negative preferences → filter settings
    for dislike in preferences["dislikes"]:
        config.add_filter(dislike, strength=0.9)

    # 1/16 diverse → outside their stated interests
    config.diverse_weight = 1/16
    config.diverse_source = "outside_stated_channels"

    # Accessibility
    if preferences.get("dyslexic") or preferences.get("voice_preferred"):
        config.display_mode = "voice_first"
        config.text_density = "low"
        config.video_priority = True

    return config
```

### Why Bots Can't Onboard

A bot can't have this conversation because:

1. **No scripted answers work** — the questions are open-ended
2. **Cadence is measured** — a bot types at machine speed with
   zero variation, immediately detectable
3. **"Things that matter to you"** — a bot doesn't have things
   that matter. Its answer will be generic or random.
4. **The combination is unique** — physics + kids + dyslexic +
   music is a specific human. No bot generates this naturally.
5. **The anchor is cadence-based** — the pattern of HOW they
   answered, not WHAT they answered, creates the identity

---

## Account Recovery: The Geometric Token

### The Problem with Passwords

```
Traditional:  "What's your password?"     → forgot it
              "What's your cat's name?"   → can't spell it
              "Check your email"          → locked out of that too
              "Call support"              → 45 minutes on hold
```

### The Drift Solution: Backup Token + Re-Onboarding

When the account is created, Drift generates a **geometric backup
token** — a short code the user saves somewhere safe (written down,
screenshot, sent to their own email).

```
Drift:  "One last thing, Stu. Here's your backup token.
         Save it somewhere safe — screenshot it, write it
         down, whatever works for you. If you ever need to
         get back in, this token plus a quick chat will
         restore everything."

Token:  DRIFT-7K3M-P9X2-W4LN

         (short, readable, no ambiguous characters)
```

### Recovery Process

```
Drift:  "Welcome back. Got your backup token?"

User:   "DRIFT-7K3M-P9X2-W4LN"

Drift:  "Great. I just need to verify it's really you.
         Let's have a quick chat — same as when you
         first joined."

         [RE-ONBOARDING CONVERSATION]
         - Similar questions, different phrasing
         - The user answers naturally
         - The cadence is compared to the stored fingerprint

Drift:  [COMPARING]
         Cadence match: d = 0.08 (very close to original)
         Content match: same interests, same dislikes
         Token: valid

Drift:  "Welcome back, Stu. Everything's exactly as you
         left it."
```

### What the Token Does

The token alone isn't enough (someone could find it). The
conversation alone isn't enough (cadence can drift over time).
TOGETHER they verify:

```
Token:         proves you HAD the account (possession)
Conversation:  proves you ARE the person (cadence match)
Both:          geometric identity verification

Token without cadence match:  "Someone found your token.
                               They don't talk like you. Denied."

Cadence without token:        "You talk like Stu, but anyone
                               could study his public posts.
                               Need the token too."

Both:                         "Token valid + cadence matches.
                               Welcome back."
```

### Cadence Drift Over Time

People change. Their cadence drifts over months and years. The
system accounts for this:

```
Cadence match thresholds:
  d < 0.15:  strong match — welcome back
  d < 0.30:  acceptable match — a few extra verification questions
  d < 0.50:  weak match — extended re-onboarding needed
  d > 0.50:  too different — token alone not sufficient,
             contact support or use secondary verification
```

The system EXPECTS cadence to drift. It allows for it. A person
recovering their account after 2 years will sound different —
that's natural. The geometry knows the difference between
"person who changed over time" (gradual drift) and "different
person entirely" (sudden drift).

---

## No Passwords. No Usernames. No Email Required.

| Traditional | Drift |
|------------|-------|
| Username + password | Cadence fingerprint + backup token |
| Email verification | Conversation verification |
| "Forgot password?" | "Let's chat and match your cadence" |
| CAPTCHA | Bots can't have genuine conversations |
| Security questions | The onboarding conversation IS the security |
| 2FA (phone number) | Token + cadence = 2FA without a phone |
| Identity verification (ID upload) | Cadence IS identity |

---

## Accessibility

The onboarding conversation adapts to the user:

```
Voice user:    speaks instead of types — cadence from voice
Dyslexic user: short questions, no spelling required
Child:         simpler language, parent co-onboards
Non-English:   sovereign region detects language, switches
Nonverbal:     touch/gesture interface, cadence from interaction pattern
```

No one is excluded because they can't type a password.
No one is excluded because they can't spell their cat's name.
No one is excluded because they don't have an email address.

The conversation meets you where you are. The geometry does
the rest.

---

## Module Onboarding

When a user subscribes to Warren, Mandella, or Cadence, the same
pattern applies — a brief conversation configures the module:

```
Warren:   "What matters to you about your finances?"
          → risk tolerance, time horizon, sectors of interest
          → configured geometrically from the answers

Mandella: "What are you protecting?"
          → home network, business, family devices
          → tier and seed count configured from answers

Cadence:  "Who do you want to communicate with?"
          → baby, pet, nonverbal family member
          → cadence profiles configured from answers
```

One platform. One anchor. One conversation to join. Brief
conversations to add modules. No forms anywhere. Ever.

---

*"Hi, I'm Drift."*
*Two minutes later, you have an account.*
*No password. No username. No email.*
*Just a conversation and a backup token.*
*The conversation IS the identity.*
*The cadence IS the proof.*
*Nobody else talks like you.*
*That's the point.*
