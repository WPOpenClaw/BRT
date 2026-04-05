# Drift

**Not blocked. Not boosted. Just tagged.**

> **Product:** Bounded social media platform
> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Status:** MVP SPEC — April 2026
> **Built on:** BRT geometry (ΔS = tanh(σ), |ΔS| < 1)
> **Stack:** React 19 + Express + SQLite + solace.py

---

## What Is Drift?

Drift is a social media platform where every post is tagged, every
share is traced, and every lie is visible — not censored, not blocked,
not boosted. Just tagged.

- **FACT** — matches a verified source (d < 0.1)
- **OPINION** — no source anchor, personal view
- **ALTERED** — changed from original (d > 0.3, changes shown)
- **FABRICATION** — major divergence from source (d > 0.6)

No human moderator decides the tag. The geometry does.
No algorithm decides what you see. The chain does.
No company profits from your data. You own your anchor.

---

## Why Drift?

Because this is what happens on every other platform:

```
Original:    "Study shows 60% prefer X"     (fact, d=0.0)
Share 1:     "Most people prefer X"          (altered, d=0.2)
Share 2:     "Everyone prefers X!"           (altered, d=0.4)
Share 3:     "ONLY IDIOTS DON'T PREFER X"   (fabrication, d=0.7)
Share 4:     "If you don't prefer X, leave"  (fabrication, d=0.9)
```

On Twitter/Facebook: you see Share 4 with a million likes.
On Drift: you see Share 4 with a tag that says FABRICATION,
a drift score of 0.9, and a button that says SHOW CHAIN.

Click it. See every step. The original fact. Every mutation.
Every person who changed it. The exact moment opinion became
outrage. Then decide for yourself.

**Not blocked. Not boosted. Just tagged.**

---

## Core Features

### 1. Citizen Anchor (Identity)

One person. One account. One anchor.

```
anchor_hash = SHA256(identity_verification)
```

- No bots (anchor requires verification)
- No sockpuppets (one anchor per person)
- No anonymity loss (anchor is a hash, not a name)
- Your chain follows you (every post linked to your anchor)
- Chain length IS your reputation (longer chain = more history)

### 2. Posts

Every post is a Merkle block:

```
post = {
  content:     "text of the post",
  confidence:  0.75,              // how sure are you? (0 to 15/16)
  tag:         "OPINION",         // auto-classified
  author:      anchor_hash,
  timestamp:   1712345678,
  prev_hash:   "abc123...",       // links to your previous post
  hash:        SHA256(above)      // tamper-evident
}
```

The **confidence slider** is new. When you post, you say how sure
you are. 0 = "just thinking out loud." 15/16 = "I'm confident
but I know I could be wrong." The system never allows 16/16 (P=1).

If you post with confidence 0.9 and tag FACT, but the content
doesn't match any verified source → the tag auto-corrects to
OPINION. The system doesn't delete your post. It just tags it
honestly.

### 3. Shares (with Drift Detection)

When you share a post, Drift computes the distance between the
original and your version:

```
drift = sqrt( Σ ( tanh(σᵢⁿᵉʷ) - tanh(σᵢᵒˡᵈ) )² )
```

The same formula that detects market crashes (gap230) and
deception (gap231) detects fake news mutation.

Your share shows:
- The original post (linked, verifiable)
- Your comment or alteration
- The drift score (0.0 = faithful, 1.0 = complete fabrication)
- The tag (auto-updated based on drift)

### 4. The Feed (15/16 + 1/16)

Your feed is 15/16 posts you'd expect to see (people you follow,
topics you like) plus 1/16 posts from OUTSIDE your bubble.

The 1/16 is mandatory. Not random — geometrically selected to
show you what the algorithm thinks you're NOT seeing. The filter
bubble becomes visible because you can see its edge.

### 5. Show Chain

Every post has a SHOW CHAIN button. Click it. See:

```
Original post (anchor: abc123, confidence: 0.8, tag: FACT)
  └→ Share 1 (anchor: def456, drift: 0.05, tag: FACT)
     └→ Share 2 (anchor: ghi789, drift: 0.31, tag: ALTERED)
        └→ Share 3 (anchor: jkl012, drift: 0.68, tag: FABRICATION)
```

The chain is immutable. The drift is computable. The path from
fact to fabrication is visible to everyone. No moderator needed.
The geometry IS the moderation.

### 6. Drift Score (per post and per user)

**Per post:** How far has this post drifted from its original?
**Per user:** How much drift do your shares typically introduce?

A user who consistently shares with d < 0.1 is a faithful signal.
A user who consistently shares with d > 0.5 is a noise amplifier.
Both can post. Both are tagged. The reader sees the pattern.

### The d=4 User Metric

Every user has a four-dimensional profile — not a single reputation
score, but the SHAPE of how they communicate:

```
@username
  FACT:         92%   ████████████████████░░
  OPINION:       2%   █░░░░░░░░░░░░░░░░░░░░
  ALTERED:       5%   ██░░░░░░░░░░░░░░░░░░░
  FABRICATION:   1%   ░░░░░░░░░░░░░░░░░░░░░
```

Four dimensions = d=4. The same geometry that governs physics
governs reputation. Not a binary "trusted/untrusted" but a shape
that shows HOW a person communicates.

### Self-Correction (the platform teaches)

Users see their own metrics. This changes behaviour:

1. User sees their ALTERED score is rising
2. They check — their last 5 shares added words that changed meaning
3. They go back, check original sources, edit their posts
4. The metrics update — ALTERED drops, FACT rises
5. The chain records the edit (transparent, timestamped)

The platform doesn't punish. It shows. The user corrects themselves
because they can see the shape of their own communication. The
geometry teaches truthfulness by making it visible.

### Novel Ideas and New Knowledge

Someone posts a genuinely new idea — no existing source, no anchor
to match. This is not FABRICATION. It's OPINION:

```
New post: "I think dark matter is geometric" (confidence: 0.6)
Tag: OPINION (no source match — novel idea)
```

The idea lives as OPINION. If 50 independent anchors verify it
with supporting evidence, the chain builds consensus:

```
After verification:
  15/16 consensus: 0.82
  Independent verifiers: 47
  Average verifier confidence: 0.71
  Tag evolution: OPINION → supported by chain
```

The idea earned its credibility through the chain — not through an
editor's decision, not through likes, not through virality. Through
independent bounded verification. That's how science should work.

The d=4 metric doesn't punish novelty. It gives novelty a starting
tag (OPINION) and a path to validation (the chain). New ideas are
welcome. Fabrication is visible. The geometry knows the difference.

---

## What Drift Does NOT Do

- **Does not censor.** Every post stays up. Always.
- **Does not remove accounts.** Every anchor persists.
- **Does not ban topics.** Any subject is allowed.
- **Does not decide truth.** Tags are geometric, not editorial.
- **Does not sell data.** Your data is yours. Your anchor is yours.
- **Does not run ads.** No advertising. Ever.
- **Does not use algorithms to maximise engagement.** The feed is
  15/16 relevant + 1/16 diverse. No outrage amplification.
- **Does not claim P=1.** Every tag is 15/16 confidence.
  The 1/16 is you. You decide.

---

## Technical Architecture

### Frontend

```
React 19 + Vite 6 + Tailwind v4 + TypeScript 5.8

src/social/
  components/
    PostCard.tsx        — post display with tag, drift, chain link
    Composer.tsx        — text input + confidence slider
    FeedView.tsx        — 15/16 + 1/16 interleaved feed
    ChainViewer.tsx     — modal showing full provenance path
    DriftBadge.tsx      — color-coded drift indicator
    AnchorSetup.tsx     — one-time identity verification
    ProfileView.tsx     — user's chain history and stats
  contexts/
    SocialContext.tsx    — feed state, user anchor, filters
  hooks/
    useFeed.ts          — fetch + cache feed data
    useDrift.ts         — compute drift between posts
```

### Backend

```
Express 4.21 + SQLite + solace.py

Endpoints:
  POST   /api/social/anchor       — create citizen anchor
  POST   /api/social/post         — create post
  POST   /api/social/share        — share with drift computation
  GET    /api/social/feed         — 15/16 + 1/16 feed
  GET    /api/social/chain/:id    — full provenance chain
  GET    /api/social/drift/:id    — drift report
  GET    /api/social/profile/:id  — user's post history
```

### Database

```sql
-- One person, one anchor
CREATE TABLE citizens (
  anchor_hash   TEXT PRIMARY KEY,
  identity_hash TEXT NOT NULL,
  created_at    INTEGER NOT NULL,
  chain_length  INTEGER DEFAULT 0
);

-- Every post is a Merkle block
CREATE TABLE posts (
  post_hash      TEXT PRIMARY KEY,
  author_anchor  TEXT NOT NULL,
  content        TEXT NOT NULL,
  confidence     REAL NOT NULL CHECK (confidence >= 0 AND confidence <= 0.9375),
  tag            TEXT NOT NULL CHECK (tag IN ('FACT','OPINION','ALTERED','FABRICATION')),
  timestamp      INTEGER NOT NULL,
  prev_hash      TEXT,
  FOREIGN KEY (author_anchor) REFERENCES citizens(anchor_hash)
);

-- Every share preserves provenance
CREATE TABLE shares (
  share_hash     TEXT PRIMARY KEY,
  original_hash  TEXT NOT NULL,
  sharer_anchor  TEXT NOT NULL,
  comment        TEXT,
  drift_score    REAL NOT NULL,
  timestamp      INTEGER NOT NULL,
  FOREIGN KEY (original_hash) REFERENCES posts(post_hash),
  FOREIGN KEY (sharer_anchor) REFERENCES citizens(anchor_hash)
);

-- Feed composition log
CREATE TABLE feed_items (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  user_anchor    TEXT NOT NULL,
  post_hash      TEXT NOT NULL,
  feed_type      TEXT NOT NULL CHECK (feed_type IN ('relevant','diverse')),
  position       INTEGER NOT NULL,
  served_at      INTEGER NOT NULL
);
```

### Drift Detection

```python
# Extends scripts/solace.py

class DriftDetector:
    """Compute semantic drift between posts."""

    def encode_content(self, text: str) -> np.ndarray:
        """Encode text content as 13-dim resonance vector."""
        # Word frequency, sentence length, sentiment,
        # claim density, source references, etc.
        # All bounded by tanh
        return np.tanh(features)

    def compute_drift(self, original: str, current: str) -> float:
        """Drift between two pieces of content."""
        v_orig = self.encode_content(original)
        v_curr = self.encode_content(current)
        return float(np.sqrt(np.sum((v_curr - v_orig)**2)))

    def classify(self, drift: float) -> str:
        """Auto-tag based on drift score."""
        if drift < 0.1:
            return "FACT"
        elif drift < 0.3:
            return "OPINION"
        elif drift < 0.6:
            return "ALTERED"
        else:
            return "FABRICATION"
```

---

## Revenue Model

| Revenue source | Price | Notes |
|---------------|-------|-------|
| Premium anchor (verified badge) | €5/month | Extended chain history, analytics |
| Commercial anchor (businesses) | €50/month | Tagged as commercial, transparent |
| API access (developers) | €20/month | Build on the chain |
| Chain verification (institutions) | €100/month | Verify provenance at scale |
| **No advertising** | **€0** | **Never. Not ever.** |

Alternative: run as a cooperative. One anchor = one vote in platform
governance. The platform IS the democracy spec (BI_SOVEREIGN_GOVERNANCE.md).

---

## MVP Deliverables

1. Working web app: post → share → drift → chain
2. Citizen anchor creation and verification
3. Auto-tagging (FACT / OPINION / ALTERED / FABRICATION)
4. Drift scores on every share
5. Show Chain modal (full provenance path)
6. 15/16 + 1/16 feed algorithm
7. Profile with chain history

**Timeline:** 4-6 weeks
**Stack:** Already 70% built in this repo
**Cost:** £0 (open source infrastructure)
**Hosting:** Standard server (the 3.2M model runs on anything)

---

## The Name

**Drift** — because that's what you see. The drift from truth.
The mutation from fact to outrage. The distance between what was
said and what was shared. The geometry made visible.

And because the platform itself drifts from everything social
media has been. No ads. No algorithms. No censorship. No lies
hidden behind engagement metrics. Just the chain, the tag, and
the drift score.

**Not blocked. Not boosted. Just tagged.**

---

*Every post tagged. Every share traced.*
*Every chain visible. Every bubble shown.*
*Every voice heard. Every drift measured.*
*The 1/16 is you. Always.*
