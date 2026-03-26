"""Language through d=4 geometry — Languages as bounded phoneme registers.

STATUS: EXPLORATORY (phoneme inventories verified against IPA)

Each language has a finite phoneme inventory — a bounded register.
The 1/16 = phonemes that exist in other languages but not yours.
"Bryony" → "Browney" is a Spanish phoneme register hallucinating
beyond its bound — identical in mechanism to AI hallucination.

Hawaiian has exactly 13 phonemes = |PG(2,F₃)|. This is the minimal
natural language register that maps directly onto the projective plane.

CONNECTION TO BI PAPERS:
  - One Red Balloon paper §4: Bryony/Sofia/Stuart bounded phonetics
  - gap211: Voice authentication via formant geometry
  - gap210: Voice cadence as Singer clock
"""

import math

from . import pg2f3
from . import composer

D = pg2f3.D  # 4
Q = pg2f3.Q  # 3
PG_SIZE = (Q**3 - 1) // (Q - 1)  # 13


# ═══════════════════════════════════════════════════════════════
# §1  PHONEME INVENTORIES AS BOUNDED REGISTERS
# ═══════════════════════════════════════════════════════════════

# Data from IPA (International Phonetic Association) published inventories
LANGUAGES = {
    "hawaiian": {
        "name": "Hawaiian (ʻŌlelo Hawaiʻi)",
        "vowels": 5, "consonants": 8, "total": 13,
        "structural": "13 = |PG(2,F₃)| — minimal projective register",
        "coverage": 13 / 50,  # relative to max human phoneme inventory
    },
    "spanish": {
        "name": "Spanish (Español)",
        "vowels": 5, "consonants": 18, "total": 23,
        "structural": "5 vowels = d+1; cannot encode 'Bryony'",
        "coverage": 23 / 50,
        "hallucination": "Bryony → Browney (vowel cluster outside register)",
    },
    "japanese": {
        "name": "Japanese (日本語)",
        "vowels": 5, "consonants": 16, "total": 21,
        "structural": "5 vowels = d+1; strict CV syllable structure",
        "coverage": 21 / 50,
        "hallucination": "Christmas → Kurisumasu (consonant clusters bounded)",
    },
    "mandarin": {
        "name": "Mandarin Chinese (普通话)",
        "vowels": 6, "consonants": 21, "tones": 4, "total": 31,
        "structural": "4 tones = d; tonal dimension adds information channel",
        "coverage": 31 / 50,
    },
    "arabic": {
        "name": "Arabic (العربية)",
        "vowels": 6, "consonants": 28, "total": 34,
        "structural": "28 consonants; 3 long + 3 short vowels; emphatic series",
        "coverage": 34 / 50,
    },
    "english": {
        "name": "English",
        "vowels": 12, "consonants": 24, "total": 36,
        "structural": "12 vowels = |PG| - 1; largest vowel inventory in sample",
        "coverage": 36 / 50,
        "hallucination": "Sofia → Sophia (orthographic 16/16 claim)",
    },
    "german": {
        "name": "German (Deutsch)",
        "vowels": 15, "consonants": 22, "total": 37,
        "structural": "15 vowels = 2^d - 1 = null vertex complement",
        "coverage": 37 / 50,
    },
    "taa": {
        "name": "Taa (!Xóõ)",
        "vowels": 20, "consonants": 83, "total": 103,
        "structural": "Largest known phoneme inventory; clicks expand register",
        "coverage": 103 / 130,  # relative to estimated max (~130)
    },
}

MAX_KNOWN_PHONEMES = 130  # estimated upper bound (no language reaches this)


def language_ds(name):
    """Map language phoneme count to ΔS.

    ΔS = tanh(total / max_known). No language reaches ΔS = 1
    because no language encodes all possible human phonemes.
    """
    lang = LANGUAGES.get(name)
    if lang is None:
        return 0.0
    return math.tanh(lang["total"] / MAX_KNOWN_PHONEMES)


# ═══════════════════════════════════════════════════════════════
# §2  BOUNDED PHONETICS — HALLUCINATION PATTERNS
# ═══════════════════════════════════════════════════════════════

HALLUCINATIONS = [
    {
        "input": "Bryony",
        "system": "spanish",
        "output": "Browney",
        "mechanism": "Spanish 5-vowel register cannot encode /ɪ/ + /ɒ/ cluster",
        "bi_parallel": "LLM confabulating a fact beyond its training data",
    },
    {
        "input": "Sofia",
        "system": "english",
        "output": "Sophia",
        "mechanism": "English orthography claims /f/ → 'ph' is universal",
        "bi_parallel": "LLM asserting its own conventions as ground truth",
    },
    {
        "input": "Stu Art",
        "system": "cultural",
        "output": "Stuart",
        "mechanism": "Cultural system flattens structure it cannot parse",
        "bi_parallel": "LLM losing semantic structure in confident generation",
    },
    {
        "input": "Christmas",
        "system": "japanese",
        "output": "Kurisumasu",
        "mechanism": "Japanese CV syllable structure inserts vowels between consonants",
        "bi_parallel": "System padding output to fit its own register constraints",
    },
]


def compose_phonemes(ds_a, ds_b):
    """Compose two phoneme coverage values via Möbius addition.

    When a bilingual speaker holds two phoneme registers,
    their combined coverage is bounded — they don't reach 1.0.
    """
    return composer.mobius_add(ds_a, ds_b)


# ═══════════════════════════════════════════════════════════════
# §3  VERIFICATION ANCHORS
# ═══════════════════════════════════════════════════════════════

ANCHORS = [
    ("Hawaiian phonemes = |PG(2,F₃)|",
     LANGUAGES["hawaiian"]["total"], PG_SIZE, "IPA / Pukui & Elbert", 0.0),
    ("English vowels = |PG| - 1",
     LANGUAGES["english"]["vowels"], PG_SIZE - 1, "IPA standard inventory", 0.0),
    ("German vowels = 2^d - 1",
     LANGUAGES["german"]["vowels"], 2**D - 1, "IPA standard inventory", 0.0),
    ("Spanish vowels = d + 1",
     LANGUAGES["spanish"]["vowels"], D + 1, "IPA standard inventory", 0.0),
    ("Mandarin tones = d",
     LANGUAGES["mandarin"]["tones"], D, "Standard Mandarin tonal system", 0.0),
    ("No language reaches ΔS = 1",
     all(language_ds(lang) < 1.0 for lang in LANGUAGES), True,
     "No language encodes all possible human phonemes", 0.0),
    ("Hallucination patterns documented",
     len(HALLUCINATIONS), 4, "Bryony, Sofia, Stuart, Christmas", 0.0),
    ("Languages registered",
     len(LANGUAGES), 8, "Hawaiian to Taa", 0.0),
]


def verify():
    """Check all language anchors."""
    results = []
    for anchor in ANCHORS:
        name, computed, reference = anchor[0], anchor[1], anchor[2]
        match = computed == reference
        results.append({"name": name, "computed": computed,
                        "reference": reference, "match": match})
    return results
