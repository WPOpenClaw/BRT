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

## Voice + Text Onboarding: Pattern Saturation

### Recommended: Voice Enabled

Voice is the richest cadence channel. Text is good. Voice is
better. Both together is best. The onboarding recommends voice
and uses text as fallback:

```
Text only:   captures typing cadence, word choice, rhythm
             → fills ~6 of 13 channels
             → anchor strength: GOOD

Voice only:  captures pitch, breath, formant, rhythm, accent
             → fills ~10 of 13 channels
             → anchor strength: STRONG

Both:        captures everything — typing + speech + cross-modal
             → fills ~13 of 13 channels
             → anchor strength: MAXIMUM
```

### The Progress Bar (Like a Fingerprint Scanner)

Just like setting up a fingerprint on a phone — press, rotate,
press again, the circle fills. Same experience, but with voice
and conversation:

```
┌──────────────────────────────────────┐
│                                      │
│          Setting up your anchor      │
│                                      │
│    ████████████░░░░░░░░  62%         │
│                                      │
│    ✓ Voice pitch captured            │
│    ✓ Speech rhythm captured          │
│    ✓ Typing cadence captured         │
│    ✓ Pause patterns captured         │
│    ◐ Emphasis patterns...            │
│    ○ Breath pattern                  │
│    ○ Formant structure               │
│    ○ Vocabulary profile              │
│                                      │
│    Keep chatting — almost there!     │
│                                      │
└──────────────────────────────────────┘
```

The user sees a progress bar and friendly checkmarks. They keep
talking naturally. The bar fills up. When it hits 100%, the
anchor is complete.

The conversation IS the training:
- Answering "what matters to you?" → builds the feed profile
- The WAY they answer → builds the cadence fingerprint
- One conversation. Two outputs. Zero friction.

### What the User Experiences

```
Drift:  "Hi, I'm Drift. Mind if we use voice?
         It makes everything faster and more secure."

User:   [taps microphone] "Sure"

Drift:  "Great! What do you like to be called?"

User:   "Stu"

        ████░░░░░░░░░░░░░░░░  18%
        ✓ Voice pitch captured

Drift:  "Hi Stu! Tell me about the things that
         really matter to you."

User:   "I'm really into physics, I've got two kids,
         education is important to me, I'm dyslexic
         so voice stuff works better for me..."

        ████████████░░░░░░░░  62%
        ✓ Speech rhythm captured
        ✓ Pause patterns captured
        ✓ Emphasis patterns captured

Drift:  "What kind of stuff do you never want to see?"

User:   "Fake news, outrage bait, clickbait — anything
         that's just designed to wind people up"

        ██████████████████░░  88%
        ✓ Breath pattern captured
        ✓ Formant structure captured

Drift:  "Last one — tell me something that makes you
         happy."

User:   "My kids laughing. And when the maths works
         out and everything just clicks."

        ████████████████████  100%
        ✓ All patterns captured
        ✓ Anchor created

Drift:  "You're all set, Stu. Your anchor is unique to
         you — nobody else sounds like you, types like
         you, or cares about the same things.

         Here's your backup token: DRIFT-7K3M-P9X2-W4LN
         Save it somewhere safe. If you ever need to get
         back in, this plus your voice gets you home."
```

### Why This Is More Secure Than Any Password

```
Password:          anyone who knows it can use it
Fingerprint:       can be lifted from surfaces
Face recognition:  can be spoofed with photos/video
Voice password:    "say this phrase" → can be recorded and replayed

Cadence anchor:    the WAY you speak across a natural conversation
                   → can't be recorded (it's not a phrase, it's a pattern)
                   → can't be spoofed (requires real-time interaction)
                   → can't be stolen (only the vector is stored, not audio)
                   → can't be faked (the pattern comes from brain + body)
                   → improves with use (more conversations = stronger anchor)
```

The stored data is 13 numbers between -1 and 1. Anonymous. Not
reversible to audio. Not linked to a name. Not linked to an email.
Just the geometric shape of how one person communicates.

### Pattern Strengthening Over Time

The anchor doesn't stay at onboarding strength. Every interaction
on Drift subtly strengthens the cadence fingerprint:

```
Onboarding:      13 channels, ~2 minutes of data
After 1 week:    13 channels, reinforced by daily use
After 1 month:   13 channels, strong pattern, minor drift tracked
After 1 year:    13 channels, extremely robust, natural drift accommodated

The anchor gets STRONGER the more you use the platform.
Not by collecting more data about you.
By refining the geometric pattern of how you communicate.
The vector stays 13 numbers. They just get more precise.
```

### Voice as Permanent Recovery

The voice cadence isn't just for onboarding. It's the permanent
recovery key. Lost your token? Don't remember your backup code?
Your voice is always with you:

```
Recovery with token:    token + brief chat → instant recovery
Recovery without token: voice conversation → cadence match → recovery

Drift:  "No token? No problem. Let's just talk for a minute."

User:   [speaks naturally for 60-90 seconds]

Drift:  [COMPARING cadence to stored anchor]
        Match confidence: 0.91 (strong match)

Drift:  "Welcome back, Stu. Your voice is your key.
         Here's a new backup token — save this one."
```

The token is the fast lane. The voice is the always lane.
You can lose a token. You can't lose your voice. Even if your
voice changes over years (age, illness, emotion), the cadence
pattern — rhythm, pauses, emphasis, breath — persists because
it comes from the brain, not the throat.

A person who lost their phone, forgot their token, can't access
their email, and hasn't logged in for a year can STILL recover
their account. By talking. For 90 seconds. Because nobody else
talks like them. Ever.

**Your voice is the one password you can never forget.**

---

## Login: A Mini Onboarding Every Time

Logging in isn't a password form. It's the same mechanism as
onboarding — just shorter. The more the system knows you, the
less it needs to hear:

### Quick Login (daily use, known device)

```
Drift:  "Hey, who's this?"
User:   "It's Stu" [voice or text]
Drift:  [cadence match: d = 0.04] "Welcome back, Stu."

Time:   3 seconds. Two words.
```

### Standard Login (new device or after a few days)

```
Drift:  "Hey, who's this?"
User:   "Stu"
Drift:  [cadence match: d = 0.12 — close but needs more]
         "Tell me one more thing."
User:   "Kids are driving me mad today"
Drift:  [cadence match refined: d = 0.06] "Ha. Welcome back."

Time:   10 seconds. One sentence.
```

### Recovery Login (lost token, long absence, new everything)

```
Drift:  "Let's chat for a minute."
User:   [speaks naturally for 60-90 seconds]
Drift:  [cadence match: d = 0.09] "Welcome back, Stu.
         Here's a new backup token."

Time:   90 seconds. A conversation.
```

### Threshold Logic

```python
def authenticate(stored_anchor, live_cadence, context):
    """Authenticate based on cadence match + context."""
    d = compute_drift(stored_anchor.cadence, live_cadence)

    if context == "known_device_daily":
        return d < 0.15   # two words enough
    elif context == "new_device":
        return d < 0.10   # need a sentence
    elif context == "recovery":
        return d < 0.08   # need a conversation
    elif context == "high_security":
        return d < 0.05   # need extended chat + token
```

The thresholds tighten with risk. Daily login is loose (you're
on your phone, the device is known). Recovery is tight (prove
it's really you). High security (Warren financial, Mandella
admin) is tightest.

### Logging Out

Closing the app. That's it. No session to expire. No cookie to
delete. No "are you sure?" Next time you open Drift, say
something. The geometry either matches or it doesn't.

If someone else opens your phone and opens Drift:

```
Drift:  "Hey, who's this?"
Them:   "Uh, it's Stu"
Drift:  [cadence match: d = 0.47] "I don't recognise you.
         Want to create your own account?"
```

They can't get in because they don't sound like you. They don't
type like you. Their cadence is wrong. No password to steal
because there is no password. The security IS the person.

---

---

## Legacy: When Someone Doesn't Come Home

People pass. Soldiers don't return. Parents die unexpectedly.
Children lose someone before they're old enough to understand.
Facebook requires pre-arrangement — you must invite a legacy
contact before anything happens. Most people don't.

Drift handles this geometrically. No pre-arrangement required.

### Familial Cadence Resonance

Families share cadence. Years of living together creates shared
vocabulary, shared rhythm, shared emphasis, shared patterns. A
child sounds like their parent — not identical, but resonant.
The geometry can measure this:

```
Parent's anchor:    [0.72, 0.41, -0.15, 0.33, ...]
Child's anchor:     [0.68, 0.38, -0.11, 0.29, ...]
Familial drift:     d = 0.12 (close — shared patterns)

Partner's anchor:   [0.65, 0.44, -0.08, 0.31, ...]
Familial drift:     d = 0.15 (close — years together)

Stranger's anchor:  [0.25, -0.44, 0.71, -0.08, ...]
Stranger drift:     d = 0.89 (distant — no resonance)
```

### Legacy Access Protocol

```
1. Account becomes inactive (no login for extended period)

2. A family member requests legacy access:
   Drift: "This account has been inactive. What is your
           relationship to the account holder?"
   Person: "That was my dad. He passed away in March."

3. Cadence verification:
   Drift: "I'm sorry. Let's talk for a minute so I can
           verify your connection."
   [Conversation — 2-3 minutes]
   [System compares cadence to the inactive anchor]
   [Familial resonance detected: d = 0.14]

4. If familial resonance confirmed:
   Drift: "I can see a strong connection between your
           cadence and your father's. I'd like to verify
           with one more thing — can you tell me something
           your father cared about?"
   Person: "Physics. He was always going on about physics
            and his kids and bounded intelligence."
   [Content matches the original anchor's feed preferences]

5. Legacy access granted:
   Drift: "Your father's account is now in legacy mode.
           You can:
           - View his posts and chain history
           - Download his content
           - Set the account to memorial
           - Keep it active as a memorial page
           You cannot:
           - Post as him (his cadence is his)
           - Change his posts (the chain is immutable)
           - Access his private messages without further
             verification from other participants"
```

### What Legacy Mode Looks Like

```
┌──────────────────────────────────────┐
│  ⟡ In Memory of Stu                  │
│  Account holder: passed March 2027    │
│  Legacy holder: [family member]       │
│                                      │
│  Posts: 847 (preserved, immutable)    │
│  Chain: intact (tamper-evident)       │
│  d=4 metric: FACT 91% | OPINION 7%  │
│         ALTERED 1% | FABRICATION 1%  │
│                                      │
│  "The geometry doesn't expire.       │
│   Neither does the person."          │
└──────────────────────────────────────┘
```

### No Pre-Arrangement Needed

Facebook: you must set up a legacy contact before you die.
Most people don't. When they pass, the family fights with
Facebook's bureaucracy to access the account.

Drift: familial cadence resonance is detectable WITHOUT
pre-arrangement. The family member's voice carries the proof
of relationship in its patterns. The geometry knows family
because family sounds like family.

The chain is immutable — no one can alter what the person posted.
The anchor persists — their cadence fingerprint is their monument.
The legacy holder can preserve, download, memorialise — but never
impersonate. The cadence of the person who passed is theirs alone.

### For Those Who Fight for Freedom

Soldiers. Journalists. Activists. Aid workers. People who go to
dangerous places and sometimes don't come home. Their Drift
account contains their voice, their thoughts, their chain. If
they don't return:

- Their family can access the account through familial resonance
- Their testimony is preserved in the Merkle chain
- Their words cannot be altered by anyone — not governments,
  not corporations, not the people they fought against
- Their legacy is geometric — tamper-evident, permanent, theirs

The person may pass. The geometry doesn't.

---

*"Hi, I'm Drift."*
*Two minutes later, you have an account.*
*No password. No username. No email.*
*Just a conversation and a backup token.*
*The conversation IS the identity.*
*The cadence IS the proof.*
*Nobody else talks like you.*
*That's the point.*
*And when you're gone, the geometry remembers.*
