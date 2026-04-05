#!/usr/bin/env python3
"""
Drift Engine — Core social media logic
========================================

The bounded social media engine. Every post is Merkle-anchored,
every share is drift-detected, every tag is geometric.

Not blocked. Not boosted. Just tagged.
"""

import hashlib
import time
import re

import numpy as np

# ── Geometric Constants ───────────────────────────────────────────────────
D = 4
Q = 3
PG_POINTS = Q**2 + Q + 1       # 13
MAX_CONFIDENCE = 15 / 16        # 0.9375 — never P=1
EMERGENCE = float(np.tanh(np.log(Q)))  # 0.800

# Tag thresholds (drift-based)
DRIFT_FACT = 0.1
DRIFT_OPINION = 0.3
DRIFT_ALTERED = 0.6
# Above 0.6 = FABRICATION


# ── Hashing ───────────────────────────────────────────────────────────────

def sha256(data: str) -> str:
    """SHA-256 hash of a string."""
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


# ── Citizen Anchor ────────────────────────────────────────────────────────

class CitizenAnchor:
    """One person. One account. One anchor."""

    def __init__(self, display_name: str, identity_secret: str):
        self.display_name = display_name
        self.identity_hash = sha256(identity_secret)
        self.anchor_hash = sha256(f"citizen:{self.identity_hash}:{display_name}")
        self.created_at = int(time.time())
        self.chain_length = 0

    def to_dict(self) -> dict:
        return {
            "anchor_hash": self.anchor_hash,
            "display_name": self.display_name,
            "identity_hash": self.identity_hash,
            "created_at": self.created_at,
            "chain_length": self.chain_length,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "CitizenAnchor":
        anchor = cls.__new__(cls)
        anchor.display_name = data["display_name"]
        anchor.identity_hash = data["identity_hash"]
        anchor.anchor_hash = data["anchor_hash"]
        anchor.created_at = data["created_at"]
        anchor.chain_length = data.get("chain_length", 0)
        return anchor


# ── Drift Detector ────────────────────────────────────────────────────────

class DriftDetector:
    """Compute semantic drift between texts using 13-dim resonance vectors."""

    @staticmethod
    def extract_features(text: str) -> np.ndarray:
        """
        Extract 13 features from text content.
        Maps to the 13 points of PG(2,F₃).
        """
        words = text.split()
        sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
        word_count = len(words) if words else 1
        sent_count = len(sentences) if sentences else 1

        # Compute features (normalised, ready for tanh)
        caps_ratio = sum(1 for w in words if w.isupper()) / word_count
        exclaim_count = text.count("!")
        question_count = text.count("?")
        avg_word_len = np.mean([len(w) for w in words]) if words else 0
        avg_sent_len = word_count / sent_count
        unique_ratio = len(set(w.lower() for w in words)) / word_count
        number_count = sum(1 for w in words if any(c.isdigit() for c in w))
        quote_count = text.count('"') + text.count("'")
        hedge_words = sum(1 for w in words if w.lower() in
                         {"maybe", "perhaps", "might", "could", "possibly",
                          "allegedly", "reportedly", "suggests"})
        absolute_words = sum(1 for w in words if w.lower() in
                            {"always", "never", "all", "none", "every",
                             "definitely", "certainly", "absolutely",
                             "everyone", "nobody"})
        negative_words = sum(1 for w in words if w.lower() in
                            {"not", "no", "never", "don't", "doesn't",
                             "can't", "won't", "shouldn't", "hate",
                             "wrong", "false", "lie", "fake"})
        source_refs = sum(1 for w in words if w.lower() in
                         {"study", "research", "data", "evidence",
                          "according", "source", "report", "published",
                          "found", "shows", "demonstrates"})
        emotional_intensity = (caps_ratio * 3 + exclaim_count * 0.5 +
                               absolute_words / word_count * 5)

        raw = np.array([
            caps_ratio * 3,                     # σ₁  CAPS usage
            exclaim_count / max(sent_count, 1),  # σ₂  exclamation density
            question_count / max(sent_count, 1), # σ₃  question density
            avg_word_len / 10,                   # σ₄  word complexity
            avg_sent_len / 30,                   # σ₅  sentence length
            unique_ratio,                        # σ₆  vocabulary diversity
            number_count / word_count * 5,       # σ₇  numeric content
            quote_count / max(sent_count, 1),    # σ₈  quotation density
            hedge_words / word_count * 10,       # σ₉  hedging language
            absolute_words / word_count * 10,    # σ₁₀ absolute language
            negative_words / word_count * 5,     # σ₁₁ negativity
            source_refs / word_count * 10,       # σ₁₂ source references
            emotional_intensity,                  # σ₁₃ emotional intensity
        ], dtype=np.float64)

        return np.tanh(raw)  # bounded — always |ΔS| < 1

    @staticmethod
    def compute_drift(text_a: str, text_b: str) -> float:
        """Compute drift between two texts."""
        v_a = DriftDetector.extract_features(text_a)
        v_b = DriftDetector.extract_features(text_b)
        return float(np.sqrt(np.sum((v_b - v_a) ** 2)))

    @staticmethod
    def classify(drift: float) -> str:
        """Auto-tag based on drift score."""
        if drift < DRIFT_FACT:
            return "FACT"
        elif drift < DRIFT_OPINION:
            return "OPINION"
        elif drift < DRIFT_ALTERED:
            return "ALTERED"
        else:
            return "FABRICATION"

    @staticmethod
    def classify_standalone(text: str) -> str:
        """Tag a standalone post (no source to compare against)."""
        features = DriftDetector.extract_features(text)
        # High source references + low emotional intensity → FACT
        source_signal = float(features[11])   # σ₁₂
        emotion_signal = float(features[12])  # σ₁₃
        absolute_signal = float(features[9])  # σ₁₀

        if source_signal > 0.3 and emotion_signal < 0.3:
            return "FACT"
        elif absolute_signal > 0.5 or emotion_signal > 0.6:
            return "FABRICATION"
        else:
            return "OPINION"


# ── Post ──────────────────────────────────────────────────────────────────

class DriftPost:
    """A social media post — Merkle-anchored, confidence-tagged."""

    def __init__(self, author_anchor: str, content: str,
                 confidence: float, prev_hash: str = ""):
        self.author_anchor = author_anchor
        self.content = content
        self.confidence = min(confidence, MAX_CONFIDENCE)
        self.tag = DriftDetector.classify_standalone(content)
        self.timestamp = int(time.time())
        self.prev_hash = prev_hash
        self.post_hash = self._compute_hash()

    def _compute_hash(self) -> str:
        payload = (f"{self.author_anchor}:{self.content}:"
                   f"{self.confidence}:{self.tag}:"
                   f"{self.timestamp}:{self.prev_hash}")
        return sha256(payload)

    def to_dict(self) -> dict:
        return {
            "post_hash": self.post_hash,
            "author_anchor": self.author_anchor,
            "content": self.content,
            "confidence": self.confidence,
            "tag": self.tag,
            "timestamp": self.timestamp,
            "prev_hash": self.prev_hash,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "DriftPost":
        post = cls.__new__(cls)
        post.post_hash = data["post_hash"]
        post.author_anchor = data["author_anchor"]
        post.content = data["content"]
        post.confidence = data["confidence"]
        post.tag = data["tag"]
        post.timestamp = data["timestamp"]
        post.prev_hash = data["prev_hash"]
        return post


# ── Share ─────────────────────────────────────────────────────────────────

class DriftShare:
    """A share — preserves original, computes drift, updates tag."""

    def __init__(self, original: DriftPost, sharer_anchor: str,
                 comment: str = ""):
        self.original_hash = original.post_hash
        self.original_content = original.content
        self.sharer_anchor = sharer_anchor
        self.comment = comment
        self.timestamp = int(time.time())

        # Compute drift between original and comment
        if comment:
            self.drift_score = DriftDetector.compute_drift(
                original.content, comment)
            self.tag = DriftDetector.classify(self.drift_score)
        else:
            self.drift_score = 0.0
            self.tag = original.tag

        self.share_hash = self._compute_hash()

    def _compute_hash(self) -> str:
        payload = (f"{self.original_hash}:{self.sharer_anchor}:"
                   f"{self.comment}:{self.drift_score}:"
                   f"{self.timestamp}")
        return sha256(payload)

    def to_dict(self) -> dict:
        return {
            "share_hash": self.share_hash,
            "original_hash": self.original_hash,
            "sharer_anchor": self.sharer_anchor,
            "comment": self.comment,
            "drift_score": self.drift_score,
            "tag": self.tag,
            "timestamp": self.timestamp,
        }


# ── User Metrics (d=4) ───────────────────────────────────────────────────

class UserMetrics:
    """d=4 user profile: FACT / OPINION / ALTERED / FABRICATION ratios."""

    def __init__(self):
        self.counts = {"FACT": 0, "OPINION": 0, "ALTERED": 0, "FABRICATION": 0}
        self.total = 0

    def record(self, tag: str):
        if tag in self.counts:
            self.counts[tag] += 1
            self.total += 1

    def ratios(self) -> dict:
        if self.total == 0:
            return {k: 0.0 for k in self.counts}
        return {k: v / self.total for k, v in self.counts.items()}

    def display(self) -> str:
        r = self.ratios()
        lines = []
        for tag, ratio in r.items():
            bar_len = int(ratio * 20)
            bar = "█" * bar_len + "░" * (20 - bar_len)
            lines.append(f"  {tag:<13} {ratio:>5.1%}  {bar}")
        return "\n".join(lines)


# ── Chain ─────────────────────────────────────────────────────────────────

class DriftChain:
    """The provenance chain for a post — all shares traced."""

    def __init__(self, original: DriftPost):
        self.original = original
        self.shares: list[DriftShare] = []

    def add_share(self, share: DriftShare):
        self.shares.append(share)

    def display(self) -> str:
        lines = [
            f"Original: [{self.original.tag}] "
            f"(confidence: {self.original.confidence:.2f}) "
            f"\"{self.original.content[:60]}...\""
        ]
        for i, share in enumerate(self.shares):
            indent = "  " + "  " * i + "└→ "
            comment_preview = share.comment[:40] if share.comment else "(shared)"
            lines.append(
                f"{indent}Share {i+1}: [{share.tag}] "
                f"(drift: {share.drift_score:.2f}) "
                f"\"{comment_preview}...\""
            )
        return "\n".join(lines)


# ── Demo ──────────────────────────────────────────────────────────────────

def demo():
    """Run a demo of the Drift platform."""
    print("=" * 60)
    print("  DRIFT — Not blocked. Not boosted. Just tagged.")
    print("=" * 60)

    # Create citizens
    alice = CitizenAnchor("Alice", "alice-secret-2026")
    bob = CitizenAnchor("Bob", "bob-secret-2026")
    troll = CitizenAnchor("Troll99", "troll-secret-2026")

    print("\n── Citizens ──")
    print(f"  Alice: {alice.anchor_hash[:16]}...")
    print(f"  Bob:   {bob.anchor_hash[:16]}...")
    print(f"  Troll: {troll.anchor_hash[:16]}...")

    # Alice posts a fact
    post1 = DriftPost(
        alice.anchor_hash,
        "A new study published in Nature shows that 60% of respondents "
        "prefer renewable energy sources according to data from 2025.",
        confidence=0.85,
    )
    print("\n── Alice posts ──")
    print(f"  Content: \"{post1.content[:70]}...\"")
    print(f"  Confidence: {post1.confidence:.2f}")
    print(f"  Tag: {post1.tag}")
    print(f"  Hash: {post1.post_hash[:16]}...")

    # Bob shares faithfully
    share1 = DriftShare(
        post1, bob.anchor_hash,
        "Interesting study on renewable energy preferences — "
        "60% of people surveyed prefer renewables."
    )
    print("\n── Bob shares ──")
    print(f"  Comment: \"{share1.comment[:60]}...\"")
    print(f"  Drift: {share1.drift_score:.3f}")
    print(f"  Tag: {share1.tag}")

    # Troll alters it
    share2 = DriftShare(
        post1, troll.anchor_hash,
        "EVERYONE wants renewable energy! If you don't support it "
        "you're DESTROYING the planet! Wake up people!!!"
    )
    print("\n── Troll shares ──")
    print(f"  Comment: \"{share2.comment[:60]}...\"")
    print(f"  Drift: {share2.drift_score:.3f}")
    print(f"  Tag: {share2.tag}")

    # Show chain
    chain = DriftChain(post1)
    chain.add_share(share1)
    chain.add_share(share2)
    print("\n── SHOW CHAIN ──")
    print(chain.display())

    # User metrics
    alice_metrics = UserMetrics()
    alice_metrics.record(post1.tag)

    bob_metrics = UserMetrics()
    bob_metrics.record(share1.tag)

    troll_metrics = UserMetrics()
    troll_metrics.record(share2.tag)
    # Simulate more troll activity
    for _ in range(9):
        troll_metrics.record("FABRICATION")

    print("\n── USER METRICS (d=4) ──")
    print("\n  @Alice:")
    print(alice_metrics.display())
    print("\n  @Bob:")
    print(bob_metrics.display())
    print("\n  @Troll99:")
    print(troll_metrics.display())

    print("\n" + "=" * 60)
    print("  Not blocked. Not boosted. Just tagged.")
    print("=" * 60)


if __name__ == "__main__":
    demo()
