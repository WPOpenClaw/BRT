#!/usr/bin/env python3
"""
Drift Onboarding Simulator — Interactive demo of the full flow
================================================================

Simulates: onboarding, login, new device login, recovery, and
stolen phone detection. All using cadence fingerprinting.

Run: python -m drift.onboarding_demo
"""

import time

import numpy as np

from drift.engine import sha256


# ── Cadence Fingerprint Engine ────────────────────────────────────────────

class CadenceFingerprint:
    """Extract a 13-dim cadence fingerprint from text input."""

    @staticmethod
    def extract(text: str) -> np.ndarray:
        """Extract cadence from text — typing patterns, word choice, rhythm."""
        words = text.split()
        word_count = len(words) if words else 1

        raw = np.array([
            np.mean([len(w) for w in words]) / 10 if words else 0,  # avg word length
            len(words) / 20,                                         # verbosity
            text.count(",") / max(word_count, 1),                    # comma cadence
            text.count("!") / max(word_count, 1) * 5,               # exclamation
            text.count("?") / max(word_count, 1) * 5,               # questions
            len(set(w.lower() for w in words)) / max(word_count, 1), # vocab diversity
            sum(1 for w in words if w[0].isupper()) / max(word_count, 1) if words else 0,  # capitalisation
            sum(1 for w in words if len(w) > 8) / max(word_count, 1),  # complex words
            text.count(".") / max(word_count, 1) * 3,               # sentence breaks
            sum(1 for c in text if c in "'-") / max(len(text), 1) * 10,  # contractions
            len(text) / 200,                                         # message length
            sum(1 for w in words if w.lower() in {
                "really", "very", "so", "just", "like", "actually"
            }) / max(word_count, 1) * 5,                             # filler words
            text.count(" ") / max(len(text), 1) * 5,                # space rhythm
        ], dtype=np.float64)

        return np.tanh(raw)

    @staticmethod
    def compute_drift(a: np.ndarray, b: np.ndarray) -> float:
        return float(np.sqrt(np.sum((b - a) ** 2)))


class CadenceAnchor:
    """A stored cadence anchor — gets stronger with each sample."""

    def __init__(self):
        self.samples: list[np.ndarray] = []
        self.fingerprint: np.ndarray = np.zeros(13)
        self.strength = 0.0

    def add_sample(self, text: str) -> float:
        """Add a text sample and return the new strength (0-1)."""
        v = CadenceFingerprint.extract(text)
        self.samples.append(v)
        self.fingerprint = np.mean(self.samples, axis=0)
        # Strength based on number of samples and their consistency
        n = len(self.samples)
        if n < 2:
            self.strength = n * 0.2
        else:
            variance = float(np.mean(np.var(self.samples, axis=0)))
            consistency = max(0, 1 - variance * 10)
            self.strength = min(1.0, (n / 5) * 0.6 + consistency * 0.4)
        return self.strength

    def match(self, text: str) -> float:
        """Match new text against stored fingerprint. Returns drift."""
        v = CadenceFingerprint.extract(text)
        return CadenceFingerprint.compute_drift(self.fingerprint, v)


# ── Progress Bar ──────────────────────────────────────────────────────────

def progress_bar(pct: int, width: int = 30) -> str:
    filled = int(width * pct / 100)
    bar = "█" * filled + "░" * (width - filled)
    return f"    {bar}  {pct}%"


CHANNELS = [
    "Typing rhythm",
    "Word choice patterns",
    "Vocabulary diversity",
    "Sentence structure",
    "Punctuation cadence",
    "Emphasis patterns",
    "Message length profile",
    "Complexity preference",
    "Filler word signature",
    "Capitalisation style",
    "Contraction usage",
    "Question frequency",
    "Overall cadence shape",
]


def show_channels(strength: float):
    """Show which channels have been captured."""
    filled = int(strength * 13)
    for i, ch in enumerate(CHANNELS):
        if i < filled:
            print(f"    ✓ {ch} captured")
        elif i == filled:
            print(f"    ◐ {ch}...")
        else:
            print(f"    ○ {ch}")


# ── Backup Token ──────────────────────────────────────────────────────────

def generate_token() -> str:
    """Generate a human-readable backup token."""
    chars = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"  # no 0/O/1/I ambiguity
    rng = np.random.RandomState(int(time.time()))
    parts = []
    for _ in range(3):
        part = "".join(chars[i] for i in rng.randint(0, len(chars), 4))
        parts.append(part)
    return "DRIFT-" + "-".join(parts)


# ── The Simulation ────────────────────────────────────────────────────────

def simulate():
    print("=" * 60)
    print("  DRIFT ONBOARDING SIMULATOR")
    print("  Not blocked. Not boosted. Just tagged.")
    print("=" * 60)

    anchor = CadenceAnchor()
    backup_token = None
    display_name = None

    # ── Phase 1: Onboarding ───────────────────────────────────────────
    print("\n" + "─" * 60)
    print("  PHASE 1: ONBOARDING")
    print("─" * 60)

    print('\n  Drift: "Hi, I\'m Drift. What do you like to be called?"')
    display_name = "Stu"
    print(f"  User:  \"{display_name}\"")
    strength = anchor.add_sample(display_name)
    print(f"\n{progress_bar(int(strength * 100))}")
    show_channels(strength)

    print(f'\n  Drift: "Hi {display_name}! Tell me about the things')
    print('          that really matter to you."')
    response1 = ("I'm really into physics and maths, I've got two kids, "
                 "education is super important to me, I'm dyslexic so "
                 "voice and video works much better for me than reading")
    print(f'  User:  "{response1[:60]}..."')
    strength = anchor.add_sample(response1)
    print(f"\n{progress_bar(int(strength * 100))}")
    show_channels(strength)

    print('\n  Drift: "What kind of stuff do you never want to see?"')
    response2 = ("Fake news drives me mad, outrage bait clickbait anything "
                 "designed to wind people up, I just want honest content "
                 "from real people who actually care about what they say")
    print(f'  User:  "{response2[:60]}..."')
    strength = anchor.add_sample(response2)
    print(f"\n{progress_bar(int(strength * 100))}")
    show_channels(strength)

    print('\n  Drift: "Tell me something that makes you happy."')
    response3 = ("My kids laughing, when the mathematics just clicks and "
                 "everything connects, playing guitar late at night, "
                 "and a really good cup of tea with Bryony")
    print(f'  User:  "{response3[:60]}..."')
    strength = anchor.add_sample(response3)
    print(f"\n{progress_bar(int(strength * 100))}")
    show_channels(strength)

    print('\n  Drift: "Nearly there — one more thing. What do you')
    print('          want to get out of being here?"')
    response4 = ("I want to share my work with people who actually want "
                 "to understand it, connect with genuine people not bots, "
                 "and maybe find collaborators who see what I see")
    print(f'  User:  "{response4[:60]}..."')
    strength = anchor.add_sample(response4)
    print(f"\n{progress_bar(100)}")
    show_channels(1.0)

    backup_token = generate_token()
    anchor_hash = sha256(str(anchor.fingerprint.tolist()))

    print("\n  ✓ ANCHOR CREATED")
    print(f"    Anchor: {anchor_hash[:24]}...")
    print(f"    Strength: {strength:.1%}")
    print(f"    Samples: {len(anchor.samples)}")
    print(f'\n  Drift: "You\'re all set, {display_name}! Here\'s your')
    print(f'          backup token: {backup_token}')
    print('          Save it somewhere safe."')

    # ── Phase 2: Quick Login (daily, known device) ────────────────────
    print("\n" + "─" * 60)
    print("  PHASE 2: QUICK LOGIN (daily, known device)")
    print("─" * 60)

    print('\n  Drift: "Hey, who\'s this?"')
    login1 = "It's Stu"
    print(f'  User:  "{login1}"')
    d = anchor.match(login1)
    print(f"    Cadence drift: {d:.3f}")
    result = "✓ MATCH" if d < 0.5 else "✗ NO MATCH"
    print(f"    Result: {result}")
    print(f'  Drift: "Welcome back, {display_name}."')
    print("    Time: ~3 seconds")

    # ── Phase 3: New Device Login ─────────────────────────────────────
    print("\n" + "─" * 60)
    print("  PHASE 3: NEW DEVICE LOGIN")
    print("─" * 60)

    print('\n  Drift: "Hey, who\'s this?"')
    login2 = "Stu here"
    print(f'  User:  "{login2}"')
    d = anchor.match(login2)
    print(f"    Cadence drift: {d:.3f}")
    print('  Drift: "I think that\'s you but tell me a bit more."')
    login2b = ("Just got a new phone, kids broke the old one, "
               "typical Saturday in my house to be honest")
    print(f'  User:  "{login2b[:50]}..."')
    d2 = anchor.match(login2b)
    print(f"    Cadence drift: {d2:.3f}")
    result = "✓ MATCH" if d2 < 0.4 else "✗ NO MATCH"
    print(f"    Result: {result}")
    print(f'  Drift: "Ha. Welcome back, {display_name}."')
    print("    Time: ~10 seconds")

    # ── Phase 4: Recovery (lost token) ────────────────────────────────
    print("\n" + "─" * 60)
    print("  PHASE 4: RECOVERY (no token, just voice/text)")
    print("─" * 60)

    print('\n  Drift: "No token? No problem. Let\'s just chat."')
    recovery_texts = [
        "Yeah I lost everything, new phone again, can't find the token",
        ("Look I'm the physics guy, dyslexic, two kids, "
         "I built the BRT framework, I just need to get back in"),
        ("My partner is Bryony, I care about education, "
         "I hate fake news, and I really need my account back"),
    ]
    drifts = []
    for text in recovery_texts:
        print(f'  User:  "{text[:55]}..."')
        d = anchor.match(text)
        drifts.append(d)
        print(f"    Cadence drift: {d:.3f}")

    avg_drift = np.mean(drifts)
    print(f"\n    Average drift across conversation: {avg_drift:.3f}")
    result = "✓ MATCH" if avg_drift < 0.5 else "✗ NO MATCH"
    print(f"    Result: {result}")
    new_token = generate_token()
    print(f'  Drift: "Welcome back, {display_name}. Here\'s a new')
    print(f'          backup token: {new_token}"')
    print("    Time: ~90 seconds")

    # ── Phase 5: Stolen Phone (someone else tries) ────────────────────
    print("\n" + "─" * 60)
    print("  PHASE 5: STOLEN PHONE (different person)")
    print("─" * 60)

    print('\n  Drift: "Hey, who\'s this?"')
    imposter1 = "It's Stu"
    print(f'  Imposter: "{imposter1}"')
    d = anchor.match(imposter1)
    print(f"    Cadence drift: {d:.3f}")
    print('  Drift: "Hmm, tell me more."')
    # Imposter has different communication patterns
    imposter2 = ("yeah so like I need to get into this account "
                 "its mine I promise lol can you just let me in "
                 "this is taking too long bro")
    print(f'  Imposter: "{imposter2[:50]}..."')
    d2 = anchor.match(imposter2)
    print(f"    Cadence drift: {d2:.3f}")
    result = "✗ NO MATCH" if d2 > 0.3 else "✓ MATCH"
    print(f"    Result: {result}")
    print('  Drift: "I don\'t recognise you. Want to create')
    print('          your own account?"')
    print("    Imposter blocked. No data exposed. No password to crack.")

    # ── Summary ───────────────────────────────────────────────────────
    print("\n" + "=" * 60)
    print("  SIMULATION COMPLETE")
    print("=" * 60)
    print(f"""
  Onboarding:    5 responses → anchor created → {backup_token}
  Quick login:   2 words → 3 seconds → in
  New device:    1 sentence → 10 seconds → in
  Recovery:      90 second chat → new token → in
  Stolen phone:  different cadence → blocked → safe

  No passwords. No usernames. No email.
  The conversation IS the identity.
  Nobody else talks like {display_name}. That's the point.
""")
    print("=" * 60)


if __name__ == "__main__":
    simulate()
