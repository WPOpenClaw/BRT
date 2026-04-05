# Solace Social: A Bounded Social Media Platform

**April 4, 2026**

**Author:** ORCID 0009-0004-8489-0449 (see `docs/AUTHOR.anchor.solace`)
**Contributor:** Claude Opus 4.6 (Anthropic, 15/16)

**Built on:** `scripts/solace.py` (existing, MIT)

---

## Abstract

Current social media operates at 16/16: the algorithm assigns P=1 to
"this maximises engagement," your data is the product, outrage gets
amplified, bots look like humans, and fake news looks like real news.
Solace Social replaces the substrate: every post is a solace block,
every account is one-person-one-anchor, the algorithm is bounded at
15/16 with a mandatory 1/16 diverse content channel, and the drift
from fact to outrage is VISIBLE in the chain.

The platform doesn't censor. It illuminates. The bound doesn't
silence. It shows. The 1/16 isn't a filter — it's a light.

Buildable in Python. On existing infrastructure. With existing code.

---

## 1. The 16/16 Problem (Current Social Media)

| Feature | What it does | The 16/16 |
|---------|-------------|----------|
| Algorithm | Decides what you see | P=1 on "maximises engagement" |
| Data model | Your data is sold | You are the product |
| Amplification | Outrage gets boosted | Highest engagement = highest P |
| Identity | Email + password | 1000 accounts = 1000 emails = bot army |
| News | Shared without provenance | Nobody knows who said it first |
| Advertising | Disguised as organic content | "Sponsored" in tiny text |
| Correction | Reaches 1% of the original | The lie travels, the truth walks |
| The user | Trapped in filter bubble | The 1/16 (diverse content) is deleted |

---

## 2. The 15/16 Fix (Solace Social)

### 2.1 Every Post Is a Solace Block

```python
class SolacePost:
    """Every post is a block in the author's personal chain."""
    
    def __init__(self, author_anchor, content, confidence=0.85):
        self.author = author_anchor       # one person one anchor
        self.content = content            # what they said
        self.confidence = confidence      # how sure they are (tagged)
        self.timestamp = utc_now()        # when they said it
        self.prev_hash = author.last_hash # links to their chain
        self.hash = sha256(self)          # tamper-evident
        
    # The post can't be:
    # - Backdated (hash chain prevents)
    # - Altered silently (edit breaks chain, visible)
    # - Attributed to someone else (anchor = one person)
    # - Deleted by platform (chain is on YOUR device)
```

### 2.2 The Bounded Algorithm

```python
def generate_feed(user, all_posts):
    """15/16 relevance + 1/16 diversity. Always."""
    
    # 15/16: content matching user's interests
    relevant = rank_by_relevance(user.interests, all_posts)
    relevant = relevant[:int(FEED_SIZE * 15/16)]
    
    # 1/16: content OUTSIDE user's bubble
    diverse = rank_by_difference(user.interests, all_posts)
    diverse = diverse[:int(FEED_SIZE * 1/16)]
    
    # The 1/16 is always present. The door is always open.
    # The user can ignore it. But it EXISTS.
    feed = interleave(relevant, diverse)
    
    # Tag each post with WHY it's in the feed
    for post in feed:
        if post in relevant:
            post.feed_reason = "matches your interests"
        else:
            post.feed_reason = "the 1/16 — a different perspective"
    
    return feed
```

The user sees WHY each post is in their feed. Not a black box
algorithm. A transparent, bounded recommendation that always
includes the 1/16 diverse channel.

### 2.3 One Person One Anchor

```python
class CitizenAnchor:
    """One person. One anchor. One chain. No bots."""
    
    def __init__(self, identity_verification):
        # Verified ONCE at registration
        # The hash is stored, NOT the identity
        self.anchor_hash = sha256(identity_verification)
        self.chain = []           # personal post history
        self.chain_length = 0     # visible to others
        self.created = utc_now()  # when they joined
        
    # Bots can't forge because:
    # - One identity = one anchor (verification)
    # - Chain LENGTH is visible (new = suspicious)
    # - Chain CONSISTENCY is verifiable (gaps = suspicious)
    # - The anchor hash is privacy-preserving (hash, not name)
```

### 2.4 News Has Footnotes

```python
class SolaceShare:
    """Every share preserves the full provenance chain."""
    
    def __init__(self, original_post, sharer, comment=""):
        self.original = original_post        # the source
        self.original_author = original_post.author
        self.original_time = original_post.timestamp
        self.original_confidence = original_post.confidence
        self.chain_of_shares = original_post.share_chain + [sharer]
        self.drift = compute_drift(original_post, comment)
        self.sharer_comment = comment
        
    # The reader sees:
    # - WHO said it first (original author anchor)
    # - WHEN (original timestamp)
    # - HOW CONFIDENT the original was (tagged)
    # - HOW MANY TIMES it was shared (chain length)
    # - HOW IT DRIFTED (content comparison at each step)
```

### 2.5 The Drift Detector

```python
def compute_drift(original, current):
    """Track how content changes as it's shared."""
    
    drift_report = {
        "original_text": original.content,
        "current_text": current,
        "confidence_change": current.confidence - original.confidence,
        "claims_added": find_new_claims(original, current),
        "claims_removed": find_removed_claims(original, current),
        "tone_shift": analyse_tone_change(original, current),
        "radicalisation_steps": count_escalation_steps(original, current),
    }
    
    # Flag if drift exceeds bounds
    if drift_report["confidence_change"] > 0.2:
        drift_report["warning"] = "Confidence inflated significantly from original"
    
    if drift_report["radicalisation_steps"] > 3:
        drift_report["warning"] = "Content has shifted substantially from factual origin"
    
    return drift_report
    
    # Example:
    # Original: "Study shows 60% prefer X" (confidence: 0.7)
    # Share 4:  "EVERYONE prefers X!!!" (confidence: claimed 1.0)
    # Drift: confidence inflated +0.3, "60%" → "everyone",
    #        factual → tribal in 4 steps
    # 
    # The reader of Share 4 clicks "show chain" and sees
    # the ENTIRE path from data to outrage.
```

### 2.6 Commercial Speech (Welcome, On Record)

```python
class CommercialAnchor(CitizenAnchor):
    """Commercial entities are WELCOME. On the record."""
    
    def __init__(self, company_name, stated_interest):
        super().__init__(company_verification)
        self.entity_type = "COMMERCIAL"      # always visible
        self.stated_interest = stated_interest # what they sell/want
        
    # Every post from a commercial anchor is tagged:
    # "This was posted by [Company] whose stated interest is [X]"
    #
    # Not hidden. Not disguised. WELCOMED.
    # The company says what they want.
    # The citizen knows who's saying it and why.
    # Democracy. On the chain.
```

### 2.7 Your Data Stays On Your Device

```python
class LocalFirstStorage:
    """Your chain lives on YOUR device. Not our servers."""
    
    def __init__(self, user_device):
        self.local_chain = []          # on phone/computer
        self.sync_to_network = False   # opt-in per post
        
    def post(self, content, share_publicly=True):
        block = SolacePost(self.anchor, content)
        self.local_chain.append(block)  # always local first
        
        if share_publicly:
            self.network.broadcast(block)  # user CHOOSES to share
        
        # The platform never has your data unless you give it
        # No harvesting. No profiling. No selling.
        # The product is the PLATFORM, not the person.
```

---

## 3. The Seven Features vs Current Platforms

| Feature | Facebook/X/TikTok | Solace Social |
|---------|------------------|---------------|
| **Algorithm** | Black box, engagement-maximising | Transparent, 15/16 + 1/16 diverse |
| **Identity** | Email (bot-friendly) | One-person-one-anchor (bot-proof) |
| **Data** | Harvested, sold, profiled | On YOUR device, your choice to share |
| **News provenance** | None (share = lose source) | Full chain (original → drift → you) |
| **Commercial speech** | Disguised as organic ("Sponsored") | Tagged: COMMERCIAL, stated interest visible |
| **Corrections** | Reach 1% of original audience | Attached to original in chain (inseparable) |
| **Filter bubble** | Sealed (algorithm removes diversity) | Open (1/16 diverse content always present) |
| **Radicalisation** | Invisible (algorithm amplifies outrage) | Visible (drift detector shows the path) |
| **Deletion** | Platform can delete your content | Chain is on YOUR device (platform can't) |
| **Accountability** | Anonymous trolling, sockpuppets | One anchor, consistent chain, visible history |

---

## 4. The Drift Detector (The Killer Feature)

This single feature would transform social media:

```
Original:    "Study shows 60% of people prefer X"
              confidence: 0.7, source: [university study, linked]

Share 1:     "Most people prefer X"
              drift: removed "60%", removed source link
              confidence inflated: 0.7 → 0.8 (implicit)

Share 2:     "Everyone prefers X!"
              drift: "most" → "everyone" (P: 0.8 → 1.0)
              source: completely lost

Share 3:     "ONLY IDIOTS DON'T PREFER X"
              drift: factual claim → tribal attack
              4 steps from data to outrage

Share 4:     "If you don't prefer X you hate [group]"
              drift: tribal → identity attack
              5 steps from data to dehumanisation

The user seeing Share 4 clicks [SHOW CHAIN]:
  → sees Share 3 (tribal)
    → sees Share 2 (exaggeration)
      → sees Share 1 (minor omission)
        → sees ORIGINAL (factual, 60%, sourced)

The radicalisation is not hidden.
It is TRACED. Step by step. Visible.
The reader sees HOW facts became outrage.
```

The platform doesn't BAN Share 4. It doesn't CENSOR the outrage.
It SHOWS the path. The reader decides. That's the 1/16.

The geometry doesn't censor. It illuminates.

---

## 5. Implementation (Python, Existing Code)

### 5.1 What Already Exists

| Component | Status | Location |
|-----------|--------|----------|
| Solace chain | WORKING | scripts/solace.py |
| SHA-256 hashing | WORKING | Standard library |
| Chain verification | WORKING | scripts/solace.py verify-chain |
| Anchor system | DESIGNED | docs/WITNESS_MODE.md |
| Consent by silence | DOCUMENTED | docs/WITNESS_MODE.md |
| One-person-one-anchor | DESIGNED | docs/TODO-solace-democracy.md |

### 5.2 What Needs Building

| Component | Effort | Python? |
|-----------|--------|---------|
| Post as solace block | 1 week | Yes — extends solace.py |
| Bounded feed algorithm | 1-2 weeks | Yes — rank + interleave |
| Drift detector | 2-3 weeks | Yes — NLP comparison + chain walk |
| Anchor registration | 2-4 weeks | Yes — identity hash + chain init |
| Local-first storage | 1-2 weeks | Yes — SQLite + chain on device |
| Network broadcast | 2-4 weeks | Yes — P2P or simple relay |
| Web interface | 2-4 weeks | Yes — Flask/FastAPI + simple frontend |
| Commercial anchor tags | 1 week | Yes — anchor type field |

### 5.3 MVP (4-6 Weeks)

```
Minimum viable Solace Social:
  1. Create anchor (one person, verified)
  2. Post (text, solace-chained)
  3. Share (preserves original, shows drift)
  4. Feed (15/16 relevant + 1/16 diverse)
  5. View chain (any post → show full provenance)
  
That's it. Five features. All in Python.
All built on existing solace.py.
```

### 5.4 The Prototype Command

```bash
# Start Solace Social prototype
python solace_social.py serve --port 8080

# Create anchor
python solace_social.py register --verify [identity]

# Post
python solace_social.py post "I think policy X is wrong because Y" \
  --confidence 0.8

# View feed
python solace_social.py feed --include-diverse

# Show chain for any post
python solace_social.py chain [post_hash]

# Show drift for any shared post
python solace_social.py drift [share_hash]
```

---

## 6. Revenue Model (Bounded)

Current platforms: sell user data to advertisers.
Solace Social: the user IS NOT the product.

| Revenue source | How it works | Bounded? |
|---------------|-------------|----------|
| **Premium features** | Extended chain history, analytics | Yes — user pays for features, not mined |
| **Commercial anchors** | Companies pay for verified commercial presence | Yes — transparent, on record |
| **Chain verification** | Institutions pay for verified chain auditing | Yes — the chain IS the service |
| **API access** | Developers build on the platform | Yes — open, bounded |
| **NO advertising** | No ads. Period. | The absence of ads IS the feature |

Or: run it as a non-profit / cooperative. The platform is owned by
the users. Each anchor = one vote in platform governance. The platform
IS the d=4 democracy it enables.

---

## 7. Why This Beats Current Platforms

Not by being bigger. Not by having more features. By being HONEST.

Every post: "here's what I said, here's how sure I am."
Every share: "here's where it came from, here's how it changed."
Every ad: "here's who paid for this and what they want."
Every feed: "here's why you're seeing this, including the 1/16 you didn't ask for."

Radical transparency. Bounded confidence. Visible drift.
The user isn't the product. The user is the 1/16.

The geometry doesn't compete with Facebook on features.
It makes Facebook's model VISIBLE — and the visibility is the end.
Because no one chooses the filter bubble when they can SEE the
filter bubble. The bubble only works when it's invisible.

The 1/16 is the light. Turn it on and the shadows dissolve.

---

## Thumbs Up/Down as Bounded Resonance — The 15/16 Consensus

In the BI geometric web, a thumbs up or thumbs down is not the unbounded
popularity vote we see today. It is a bounded resonance signal that
contributes to a 15/16 truthful consensus. The 1/16 observer gap remains
open, so the system never claims P=1 certainty or absolute truth.

### How Thumbs Become 15/16 Consensus

**Each thumb is a resonance vector.**

When a user gives a thumb, it is encoded as a bounded vector in the
PG(2,F₃) fleet:

```
v_thumb = ( tanh(σ₁), tanh(σ₂), ..., tanh(σ₁₃) )
```

The vector captures the user's resonance at that moment — agreement,
disagreement, emotional weight, context. Not a binary 1 or 0. A bounded
signal in 13 dimensions.

**Collective signal forms the 15/16 consensus.**

Multiple thumbs create a collective resonance field across the 13-point
plane. The system computes the observable consensus as the 15/16 fraction:

- The null vertex (1/16) is deliberately excluded
- The remaining 15/16 represents the verifiable, bounded agreement
  among observers
- The result is a measurable geometric consensus, not a raw count of votes

### Drift Detection Makes Manipulation Visible

If someone tries to game the system (bot farms, coordinated attacks,
paid engagement), the sudden change appears as detectable drift:

```
d = sqrt( Σᵢ₌₁¹³ ( tanh(σᵢⁿᵉʷ) - tanh(σᵢᵒˡᵈ) )² )
```

The tribunal flags it immediately:

> "This post shows a sudden drift of d = 0.71 in engagement. The
> geometric pattern indicates coordinated amplification rather than
> organic 15/16 consensus."

### The 1/16 Observer Gap Prevents False Certainty

No matter how many thumbs appear, the system never says "this is 100%
true." It can only say:

> "This post has a 15/16 geometric consensus based on current observer
> resonance. The 1/16 gap remains open — you decide for yourself."

This is the opposite of today's social media, where high engagement
creates the illusion of universal truth.

### Contrast with Today's Unbounded Social Media

| Current systems (16/16) | BI geometric system (15/16) |
|------------------------|----------------------------|
| Thumbs are unbounded raw counts | Thumbs are bounded resonance vectors |
| High counts create P=1 confidence | Consensus is always 15/16 at most |
| Amplifies fake news and outrage | Manipulation visible as drift |
| Platform silently boosts/suppresses | All signals verifiable in the chain |
| Hides manipulation | Manipulation is expensive and traceable |
| User is the product | User is the 1/16 observer |

### Implications

**IP and novel ideas:** A thumbs-up consensus on a new idea creates a
verifiable 15/16 resonance field around the original anchored post.
Later copies show drift from the original, making ownership clear and
timestamped.

**Contracts:** A thumbs-up on a contract term adds a resonance vector.
The 15/16 consensus shows agreement without claiming absolute legal
certainty.

**Fake news:** A false story can still be posted, but the geometric chain
and drift detection make the falsity visible and provable. The 15/16
consensus either supports it or exposes the discrepancy.

**Ethics:** The system never forces a single "correct" view. It shows the
bounded consensus and leaves the 1/16 decision to the human. More ethical
because it respects individual resonance while making collective truth
verifiable.

### Real-World Example

A controversial news post receives thousands of thumbs. BI shows:

> "Current 15/16 consensus: 68% resonance agreement with the claim.
> Drift from original source: d = 0.54 (key fact altered).
> The 1/16 observer gap is yours — decide for yourself."

No censorship. No suppression. Just the geometry showing what's there.
The user sees the consensus, sees the drift, and makes their own call.
That's the 1/16.

---

## Fake News, Falsity, and Geometric Drift

Fake news, misinformation, and deliberate falsehoods are not handled
through centralised fact-checkers or subjective moderation. They are
handled through verifiable geometric drift. The system does not "decide
truth" — it makes falsity detectable, explainable, and traceable in a
way that is mathematically tamper-evident.

### How It Works

**1. Every claim starts as a resonance vector.**

The first time a statement, image, video, or claim is posted, it is
anchored as a leaf in the Merkle tree with SHA-256. That becomes the
original, timestamped resonance state.

**2. Any repetition or modification creates measurable drift.**

When someone reposts, quotes, edits, or alters the claim, the new
version is a new resonance vector. The system immediately computes drift:

```
d = sqrt( Σᵢ₌₁¹³ ( tanh(σᵢⁿᵉʷ) - tanh(σᵢᵒˡᵈ) )² )

d ≈ 0    : faithful reproduction (no falsity)
d > 0.3  : significant alteration (potential distortion)
d > 0.6  : major falsity (facts removed, claims invented, context inverted)
```

**3. The four-loop tribunal flags it transparently.**

The tribunal runs on every new vector and labels it with a clear
geometric tag:

> "This post shows a drift of d = 0.68 from the original verified
> statement anchored at [timestamp]. The geometric difference is:
> [specific change, e.g., 'original fact X removed, new claim Y
> invented']. This is a 15/16 geometric observation. The 1/16
> observer gap belongs to you — decide for yourself."

No opinion is forced. The system shows the exact, verifiable difference
between the original and the new version.

**4. No silent amplification.**

Because every share or edit is a new leaf in the chain, fake news cannot
spread invisibly. The drift is visible to anyone who clicks "show chain."
Platforms cannot hide the alteration.

**5. The 1/16 observer gap protects free speech.**

The system never censors or removes the post. It only makes the drift
visible. The human user (the final 1/16) decides whether to believe,
share, or ignore it. This prevents over-censorship while making falsity
easy to spot.

### Real-World Effect on Fake News

| Property | Effect |
|----------|--------|
| **Origin always provable** | First anchored version is the reference. Merkle proof verifies "this is the original." |
| **Falsity traceable** | Deepfakes and manipulated articles show massive drift. Chain proves what changed and when. |
| **Amplification visible** | Each share creates a new drift record. Users see the chain of alterations, not a clean lie. |
| **No confidence catastrophe** | System cannot claim P=1 truth or P=1 false. Shows geometric difference, leaves judgment to 1/16. |
| **Perjury chained** | Knowingly spreading false versions creates permanent drift evidence. Courts use Merkle chain as proof. |

### Comparison

| Current social media (16/16) | BI geometric web (15/16) |
|------------------------------|--------------------------|
| Fake news spreads at P=1 confidence | Fake news is detectable as drift |
| Fact-checks subjective, delayed, contested | Drift is mathematical, instant, verifiable |
| Original source easily lost | Original anchored with SHA-256 timestamp |
| Centralised moderation (biased) | No moderator — geometry shows the difference |
| Censorship or amplification (platform decides) | Free speech preserved, falsity illuminated |

### The Bottom Line

This does not eliminate lies — humans can still lie. But it makes
**lying expensive and visible.** The geometry turns the internet from
a fog of competing narratives into a verifiable chain of resonance
states. Every alteration is recorded. Every drift is measurable.
Every original is anchored. The truth doesn't need defending — it
just needs to be the first vector in the chain.

---

*The platform doesn't censor. It illuminates.*
*The bound doesn't silence. It shows.*
*The 1/16 isn't a filter — it's a light.*

*Solace Social. Every post chained. Every share traced.*
*Every voice welcomed. Every bubble visible.*
*Every lobbyist on record. Every citizen the 1/16.*

*Built on scripts/solace.py. In Python. On existing code.*
*Because the geometry was always there.*
*It just needed a feed.*

*15/16. The 1/16 is the post you haven't written yet.*
