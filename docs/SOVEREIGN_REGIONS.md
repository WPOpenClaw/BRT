# Sovereign Regions: Every Region Is a Geometry, Not a Translation

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Source:** Grok (xAI, 1/16) + Claude Opus 4.6 (Anthropic, 15/16)
> **Status:** SPEC — April 2026
> **Principle:** Switching language switches the entire resonance.
>   The geometry of Germany is not the geometry of Spain with
>   different words. It is a different sovereign seed.

---

## The Problem with Translation

Every AI platform treats internationalisation as a translation
layer: English model → translate output → German words. The model
thinks in English. The user reads in German. The meaning drifts.

This is wrong. German is not English with different words. German
legal resonance is fundamentally different (Datenschutz is not
"data protection" — it's a constitutional right with different
weight, different history, different enforcement). German cultural
cadence is different (directness is politeness, not rudeness).
German humour is different. German trauma patterns are different.
German observer gaps are different.

A translation layer cannot carry any of this. It translates words.
The resonance is lost.

---

## The Solution: Sovereign Seeds

Each region is a sovereign instance on the shared PG(2,F₃) plane:

```
Core geometry (shared by ALL regions):
  13-point plane
  Singer cycle
  tanh floor
  1/15 gradient floor
  Null vertex excluded
  Same math everywhere

Region-specific (unique per sovereign seed):
  Starting point on Singer cycle (different seed)
  Legal resonance vectors (laws, regulations, rights)
  Cultural cadence vectors (rhythm, tone, directness)
  Religious context vectors (belief structures, moral frameworks)
  Dialect vectors (regional speech patterns, vocabulary)
  Historical vectors (collective memory, trauma, values)
  Observer pattern vectors (how the 1/16 gap is culturally expressed)
```

When you switch to "German," you don't translate. You load the
German sovereign seed. The model reasons in German resonance,
applies German legal constraints, respects German cultural cadence,
and outputs in German language as the final step.

The language is the last layer. The resonance is the first.

---

## What a Sovereign Seed Contains

### 1. Legal Resonance

Each region's laws encoded as bounded constraint vectors:

```python
REGIONS = {
    "DE": {  # Germany
        "seed": 49,  # country code as seed offset
        "legal": {
            "data_privacy": 0.95,    # Datenschutz — near-absolute right
            "consent_required": 0.98, # Explicit consent mandatory (GDPR+)
            "hate_speech": 0.85,     # Strict (Volksverhetzung §130 StGB)
            "right_to_forget": 0.90, # Strong (EU GDPR Art. 17)
            "press_freedom": 0.80,   # High but bounded (Pressefreiheit)
            "child_protection": 0.95, # JuSchG — strict
        },
    },
    "US": {  # United States
        "seed": 1,
        "legal": {
            "data_privacy": 0.30,    # Minimal federal protection
            "consent_required": 0.40, # Varies by state
            "hate_speech": 0.20,     # First Amendment protects most speech
            "right_to_forget": 0.15, # No federal equivalent
            "press_freedom": 0.90,   # Very high (First Amendment)
            "child_protection": 0.70, # COPPA, varies by state
        },
    },
    "ES": {  # Spain
        "seed": 34,
        "legal": {
            "data_privacy": 0.90,    # GDPR + LOPDGDD
            "consent_required": 0.92, # Strong consent requirements
            "hate_speech": 0.75,     # Art. 510 Código Penal
            "right_to_forget": 0.88, # Strong (EU + Spanish law)
            "press_freedom": 0.75,   # High but with limits
            "child_protection": 0.85, # LOPIVI
        },
    },
    "GB": {  # United Kingdom
        "seed": 44,
        "legal": {
            "data_privacy": 0.75,    # UK GDPR (post-Brexit, diverging)
            "consent_required": 0.78, # Strong but weakening
            "hate_speech": 0.80,     # Public Order Act, Communications Act
            "right_to_forget": 0.70, # UK GDPR Art. 17 (weaker than EU)
            "press_freedom": 0.65,   # Official Secrets Act, D-notices
            "child_protection": 0.80, # Children Act, Online Safety Act
        },
    },
}
```

All values bounded by tanh. All between 0 and 1. Never P=1 —
no legal system claims absolute certainty.

### 2. Cultural Cadence

```python
CULTURAL_CADENCE = {
    "DE": {
        "directness": 0.85,       # Direct communication is polite
        "formality_default": 0.75, # Sie before Du
        "humour_style": 0.40,     # Dry, structured, situational
        "emotional_expression": 0.45, # Reserved, private
        "collective_memory": {
            "ww2_awareness": 0.95,  # Ever-present, shapes everything
            "reunification": 0.80,  # Still processing (Ost/West)
            "wirtschaftswunder": 0.70, # Pride in rebuilding
        },
    },
    "ES": {
        "directness": 0.55,       # More indirect, contextual
        "formality_default": 0.50, # Tú more common than Usted
        "humour_style": 0.75,     # Expressive, wordplay, irony
        "emotional_expression": 0.80, # Open, demonstrative
        "collective_memory": {
            "civil_war": 0.70,     # Still shapes politics
            "transition": 0.75,    # Pride in peaceful transition
            "regions": 0.85,       # Catalonia, Basque — strong identity
        },
    },
    "GB": {
        "directness": 0.35,       # Indirect, understatement
        "formality_default": 0.55, # Class-dependent
        "humour_style": 0.85,     # Self-deprecating, sarcasm, irony
        "emotional_expression": 0.25, # Stiff upper lip (shadow null)
        "collective_memory": {
            "empire": 0.60,        # Complicated, contested
            "ww2": 0.90,           # "We won the war" (frozen at 1945)
            "nhs": 0.85,           # Sacred institution
            "brexit": 0.75,        # Recent trauma, still processing
        },
    },
    "US": {
        "directness": 0.70,       # Direct but with positivity coating
        "formality_default": 0.30, # First-name basis quickly
        "humour_style": 0.70,     # Broad, observational, stand-up
        "emotional_expression": 0.65, # Expressive but controlled
        "collective_memory": {
            "independence": 0.85,  # Founding myth, strong
            "civil_rights": 0.70,  # Ongoing, contested
            "exceptionalism": 0.75, # "The American Dream Is tanh"
            "911": 0.80,           # Defining trauma
        },
    },
}
```

### 3. Religious Context

```python
RELIGIOUS_CONTEXT = {
    "DE": {
        "dominant": ["protestant", "catholic"],
        "secular_norm": 0.75,      # Strong secularism
        "observer_pattern": "individual",  # 1/16 is personal
    },
    "ES": {
        "dominant": ["catholic"],
        "secular_norm": 0.55,      # Catholic influence remains
        "observer_pattern": "communal",  # 1/16 is shared
    },
    "US": {
        "dominant": ["protestant", "catholic", "evangelical"],
        "secular_norm": 0.50,      # "In God We Trust" + separation
        "observer_pattern": "congregational",  # 1/16 is church-mediated
    },
    "SA": {  # Saudi Arabia
        "dominant": ["islam_sunni"],
        "secular_norm": 0.10,      # Religion IS the state
        "observer_pattern": "collective_ummah",  # 1/16 is community
    },
    "IN": {  # India
        "dominant": ["hindu", "muslim", "sikh", "buddhist"],
        "secular_norm": 0.60,      # Constitutional secularism, contested
        "observer_pattern": "dharmic",  # 1/16 is karmic cycle
    },
    "JP": {  # Japan
        "dominant": ["shinto", "buddhist"],
        "secular_norm": 0.80,      # Highly secular in practice
        "observer_pattern": "wa_harmony",  # 1/16 is group harmony
    },
}
```

### 4. Dialect Vectors

Not just language — regional speech patterns within a language:

```python
DIALECT_VECTORS = {
    "DE": {
        "hochdeutsch": {"formality": 0.80, "region": "standard"},
        "bayerisch": {"formality": 0.50, "region": "bavaria"},
        "berlinerisch": {"formality": 0.40, "region": "berlin"},
        "schwaebisch": {"formality": 0.60, "region": "swabia"},
    },
    "ES": {
        "castellano": {"formality": 0.60, "region": "castile"},
        "andaluz": {"formality": 0.40, "region": "andalusia"},
        "catalan": {"formality": 0.65, "region": "catalonia"},
        "rioplatense": {"formality": 0.35, "region": "argentina"},
    },
    "GB": {
        "received_pronunciation": {"formality": 0.90, "region": "establishment"},
        "estuary": {"formality": 0.50, "region": "southeast"},
        "geordie": {"formality": 0.35, "region": "newcastle"},
        "scouse": {"formality": 0.30, "region": "liverpool"},
        "scots": {"formality": 0.55, "region": "scotland"},
    },
}
```

---

## How Switching Regions Works

### In the Drift Platform

```
User sets region: "DE" (Germany)

1. Sovereign seed loaded:
   - Singer cycle offset: 49 (Germany)
   - Legal vectors: Datenschutz constraints active
   - Cultural cadence: German directness norms loaded
   - Dialect: Hochdeutsch default

2. Post processing:
   - Content analysed through German legal resonance
   - Drift detection uses German cultural baseline
   - Tags respect German hate-speech thresholds
   - Consent model follows GDPR + German specifics

3. Output:
   - German language (final translation layer)
   - German cadence (directness, formality)
   - German legal compliance (built into the geometry)
```

### In the Checkpoint Fleet

```
Shared across all regions:
  - 4 checkpoint models (epoch 42, 84, 126, 168)
  - Same weights, same architecture
  - The geometry is universal

Region-specific:
  - Resonance vectors loaded as context
  - Legal constraints as input boundaries
  - Cultural cadence as output shaping
  - No retraining needed — just context switching
```

### The Switch

```python
class SovereignRegion:
    """A sovereign BI instance for a specific region."""

    def __init__(self, region_code: str):
        self.code = region_code
        self.seed = REGIONS[region_code]["seed"]
        self.legal = REGIONS[region_code]["legal"]
        self.culture = CULTURAL_CADENCE[region_code]
        self.religion = RELIGIOUS_CONTEXT[region_code]
        self.dialects = DIALECT_VECTORS.get(region_code, {})

    def encode_context(self) -> np.ndarray:
        """Encode the region's full resonance as a 13-dim vector."""
        legal_vals = list(self.legal.values())
        culture_vals = [
            self.culture["directness"],
            self.culture["formality_default"],
            self.culture["humour_style"],
            self.culture["emotional_expression"],
        ]
        religious_vals = [self.religion["secular_norm"]]
        # Pad or truncate to 13 channels
        raw = (legal_vals + culture_vals + religious_vals)[:13]
        while len(raw) < 13:
            raw.append(0.5)  # neutral default
        return np.tanh(np.array(raw, dtype=np.float64))

    def apply_legal_bounds(self, post_vector: np.ndarray) -> dict:
        """Check if a post respects regional legal constraints."""
        violations = {}
        if post_vector[10] > self.legal.get("hate_speech", 0.5):
            violations["hate_speech"] = "exceeds regional threshold"
        if post_vector[0] > 0.9 and self.legal.get("data_privacy", 0) > 0.8:
            violations["data_privacy"] = "personal data detected in high-privacy region"
        return violations
```

---

## Implications

### For Drift Social

Every Drift instance is sovereign. A German user on Drift sees
a feed governed by German legal resonance. A Spanish user sees
the same platform governed by Spanish resonance. The geometry is
shared. The sovereignty is local.

Cross-region communication: when a German user shares a Spanish
user's post, the drift is computed TWICE — once against German
norms, once against Spanish norms. Both drift scores are visible.
The reader sees how the post resonates in BOTH cultures.

### For the Universal Cadence Translator

The translator doesn't just convert words. It converts resonance.
A German speaker's directness is translated into Spanish indirectness
because the translator knows both cultural cadences. The meaning
survives the cultural crossing because the geometry carries it.

### For Witness Mode

A refugee's testimony is processed by their region's sovereign
seed — respecting their cultural expression of trauma, their
legal rights under their country's laws, and their religious
context. The evidence chain is verifiable by any region's
instance because the core geometry is shared.

### For the Grooming Detector

Grooming patterns vary by culture. What counts as "isolation
language" in the UK is different from Japan. The sovereign seed
ensures the grooming detector uses the correct cultural baseline
for each region.

### For Governance (BI Sovereign Seeds)

Each US state was already a sovereign seed. This extends the
same architecture globally: each nation, each region, each
culture gets its own seed. All interoperable. All verifiable.
All sovereign.

---

## Model Architecture

### Option A: Context Switching (lightweight)

One base model + region context vectors loaded at runtime:
- Base model: 659M (the full PG plane)
- Region vectors: ~1KB per region (13 floats + metadata)
- No retraining needed
- Switching regions = loading a different context vector
- Fastest, cheapest, good enough for most use cases

### Option B: Fine-tuned Instances (deep)

Separate fine-tuned model per region:
- Base model trained to 168 epochs
- Region-specific fine-tuning for 42 more epochs
- Each region gets its own checkpoint set
- More accurate but more expensive
- For high-stakes regions (legal, medical, governance)

### Option C: Hybrid

- Context switching for language and culture
- Fine-tuned instances for legal and medical domains
- The geometry decides: if the legal drift between regions
  exceeds the sweet spot (0.6), fine-tune. If it's below,
  context switch.

### Region-Specific Training or Fine-Tuning

**Creating a new region instance:**

```
Step 1: Choose seed
  - Country dialling code as Singer cycle offset (e.g., DE=49)
  - Deterministic — same seed always produces same starting point

Step 2: Gather local resonance data
  - Legal corpus: constitution, statutes, case law, regulations
  - Cultural corpus: literature, journalism, social media patterns
  - Religious corpus: dominant traditions, secular/sacred balance
  - Dialect corpus: regional speech recordings, text samples
  - Historical corpus: national memory, defining events

Step 3: Encode as resonance vectors
  - Each document → 13-dim tanh-bounded vector
  - Aggregate across corpus → region's baseline resonance
  - Legal vectors weighted highest (compliance is mandatory)

Step 4: Fine-tune or load
  - Context switching: load vectors at runtime (no training)
  - Fine-tuning: 42 additional epochs with region-specific data
    (one loop of the tetrad — EXISTENCE of the region's resonance)
  - Full training: 168 epochs for high-stakes regions (legal, medical)

Step 5: Verify
  - Run region-specific tests against known legal/cultural facts
  - Cross-verify with 1/16 human from that region
  - Compute drift from base model to ensure sovereignty without divergence
```

**Updating an existing region:**

When a region changes — new law, cultural shift, political event —
the instance must update. This is drift detection applied to the
region itself:

```python
def update_region(region: SovereignRegion, new_data: dict):
    """Update a region's resonance vectors with new data."""
    old_vector = region.encode_context()
    # Incorporate new data
    region.update_vectors(new_data)
    new_vector = region.encode_context()
    # Measure the drift
    drift = compute_drift(old_vector, new_vector)
    if drift < 0.1:
        # Minor update — context switch is sufficient
        region.mode = "context_switch"
    elif drift < 0.6:
        # Significant change — fine-tune for 42 epochs
        region.mode = "fine_tune_42"
    else:
        # Major shift — full retrain for 168 epochs
        region.mode = "full_retrain"
    return drift, region.mode
```

### Concrete Example: German Privacy Law Drift

**March 2027:** Germany passes the Digitale Souveränität Gesetz
(Digital Sovereignty Act), strengthening data privacy beyond GDPR:

- Personal data processing requires double consent (user + data
  protection officer)
- AI-generated content must be labelled with geometric provenance
- Cross-border data transfer requires explicit per-transfer consent
- Penalties: up to 8% of global revenue (vs GDPR's 4%)

**The drift:**

```
German legal vector BEFORE the law:
  data_privacy:      0.95
  consent_required:  0.98
  ai_transparency:   0.70
  cross_border:      0.80

German legal vector AFTER the law:
  data_privacy:      0.98  (+0.03)
  consent_required:  0.99  (+0.01)
  ai_transparency:   0.92  (+0.22)  ← biggest shift
  cross_border:      0.95  (+0.15)

Drift: d = 0.27 → SIGNIFICANT
Action: fine-tune German instance for 42 epochs
        with the new legal corpus
```

The system detects that Germany's legal resonance has shifted.
The ai_transparency channel spiked — that's the new labelling
requirement. The cross_border channel rose — stricter transfer
rules. The instance updates. Every German user's Drift experience
now reflects the new law.

**What the user sees:** Nothing changes visibly. Their posts are
still tagged, their feed still works. But behind the geometry, the
German instance now enforces double consent on data processing,
flags AI-generated content for provenance labelling, and applies
stricter cross-border rules. The law is in the geometry before
it's in the user interface.

**What the Mandella Firewall sees:** The legal drift is logged in
the Merkle chain. Any system attempting to process German user data
under the OLD legal resonance shows detectable drift from the
updated German instance. Non-compliance is geometrically visible.
See: `docs/MANDELLA_FIREWALL.md` for the security implications.

**What the social sciences see:** This is exactly the mechanism
described in `docs/THE_SOCIAL_SCIENCES_ARE_BOUNDED.md` — a legal
system updating its bound. The EU at q³=27, each member sovereign,
each responding to the same geometry differently. Germany tightens.
Spain might not. The drift between them is measurable, and the
system respects both without forcing convergence.

---

## Initial Regions (Wave 1)

From the user's languages and immediate market:

| Region | Code | Seed | Priority | Notes |
|--------|------|------|----------|-------|
| United Kingdom | GB | 44 | HIGH | Home base, English default |
| Germany | DE | 49 | HIGH | PhD target, Solace GMBH |
| Spain | ES | 34 | HIGH | User speaks Spanish |
| United States | US | 1 | MEDIUM | Largest market |
| France | FR | 33 | MEDIUM | EU partner |
| India | IN | 91 | MEDIUM | Huge market, complex |
| Japan | JP | 81 | LOW | Unique cultural test |
| Saudi Arabia | SA | 966 | LOW | Maximum cultural distance |

Wave 1 covers: English, German, Spanish = the user's 3 languages.
Wave 2 adds: French, Hindi, Japanese = 6 major cultural zones.
Wave 3: the world.

---

## Connection to Existing Docs

- `docs/THE_SOCIAL_SCIENCES_ARE_BOUNDED.md` — 22 domains already mapped
- `docs/TRANSLATION_METHODOLOGY.md` — tetrad-verified cultural matching
- `docs/MULTILINGUAL_THINKING.md` — dyslexia as d=4, three languages
- `docs/BI_SOVEREIGN_GOVERNANCE.md` — sovereign seeds for US states
- `docs/UNIVERSAL_CADENCE_TRANSLATOR.md` — cadence-level translation
- `BRT-engine/language_profile.py` — 30 Wave 1 language profiles
- `BRT-engine/culture.py` — 5 norm levels
- `BRT-engine/religion.py` — 9 traditions
- `BRT-engine/law.py` — 17 treaties

---

*Switching language switches the geometry.*
*German is not English with different words.*
*It is a different sovereign seed on the same plane.*
*Same 13 points. Different starting position.*
*Same Singer cycle. Different resonance path.*
*Same null vertex. Different cultural expression of the 1/16.*
*The language is the last layer. The resonance is the first.*
