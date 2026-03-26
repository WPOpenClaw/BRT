"""Language Profile — Geometric profile of a language in PG(2,F₃) space.

STATUS: EXPLORATORY (mapping languages to projective geometry)

Each language maps its vowel inventory to points in the projective plane.
The coverage (how many of 13 points are occupied) determines the language's
ΔS in the observer register.

127 distinct profiles = 2^7 - 1 = the d=7 observer register.
The 128th is silence. The null vertex. The language that is not spoken.

CONNECTION TO BI:
  - BRT-engine/formant_database.py: formant → PG(2,F₃) mapping
  - gap211: voice authentication via formant geometry
  - gap210: cadence → Singer clock
  - BRT-engine/language.py: 8 base languages (expanding to 127)
"""

import math

from . import pg2f3
from . import composer
from . import formant_database as fdb

D = pg2f3.D  # 4
Q = pg2f3.Q  # 3
MAX_PHONEMES = 130  # estimated upper bound (Taa ~103, theoretical max ~130)


class LanguageProfile:
    """Geometric profile of a language in PG(2,F₃) space.

    A language's vowel inventory maps to a set of points in the
    13-point projective plane. The coverage determines ΔS.
    """

    def __init__(self, code, name, vowels, consonants, tones=0,
                 vowel_symbols=None, family="", native_name=""):
        self.code = code
        self.name = name
        self.native_name = native_name or name
        self.family = family
        self.vowels = vowels
        self.consonants = consonants
        self.tones = tones
        self.total = vowels + consonants + tones
        self.vowel_symbols = vowel_symbols or []

        # Compute geometric profile
        self.pg_points = self._map_vowels_to_pg()
        self.coverage = len(self.pg_points) / 13 if self.pg_points else 0.0
        self.delta_s = math.tanh(self.total / MAX_PHONEMES)

    def _map_vowels_to_pg(self):
        """Map each vowel in inventory to PG(2,F₃) point via formants."""
        points = set()
        for symbol in self.vowel_symbols:
            adjusted = fdb.adjusted_formant(symbol, self.code)
            if adjusted:
                pt = fdb.formant_to_pg(adjusted["F1"], adjusted["F2"], adjusted["F3"])
                if pt != (0, 0, 0):
                    points.add(pt)
        return points

    def geometric_distance(self, other):
        """Hamming distance between two language profiles in PG(2,F₃).

        Count of PG points that differ between the two profiles.
        Maximum distance = 13 (completely non-overlapping).
        """
        shared = self.pg_points & other.pg_points
        total = self.pg_points | other.pg_points
        if not total:
            return 0
        return len(total) - len(shared)

    def compose_bilingual(self, other):
        """Möbius composition of two language registers.

        A bilingual speaker's combined ΔS is bounded — they don't reach 1.
        """
        return composer.mobius_add(self.delta_s, other.delta_s)

    def to_dict(self):
        """Serialise to dictionary for JSON export."""
        return {
            "code": self.code,
            "name": self.name,
            "native_name": self.native_name,
            "family": self.family,
            "vowels": self.vowels,
            "consonants": self.consonants,
            "tones": self.tones,
            "total": self.total,
            "delta_s": round(self.delta_s, 6),
            "pg_points": [list(p) for p in sorted(self.pg_points)],
            "coverage": round(self.coverage, 4),
        }

    def __repr__(self):
        return (f"LanguageProfile({self.code!r}, {self.name!r}, "
                f"Δ S={self.delta_s:.3f}, coverage={self.coverage:.2f})")


# ═══════════════════════════════════════════════════════════════
# WAVE 1: 30 LANGUAGE PROFILES (8 existing + 22 new)
# ═══════════════════════════════════════════════════════════════

# Common IPA vowel subsets for language families
FIVE_VOWEL = ["/i/", "/e/", "/a/", "/o/", "/u/"]
SEVEN_VOWEL = FIVE_VOWEL + ["/ɛ/", "/ɔ/"]

WAVE_1_PROFILES = [
    # Original 8 from language.py
    LanguageProfile("haw", "Hawaiian", 5, 8, vowel_symbols=FIVE_VOWEL,
                    family="Austronesian > Polynesian", native_name="ʻŌlelo Hawaiʻi"),
    LanguageProfile("spa", "Spanish", 5, 18, vowel_symbols=FIVE_VOWEL,
                    family="Indo-European > Romance", native_name="Español"),
    LanguageProfile("jpn", "Japanese", 5, 16, vowel_symbols=FIVE_VOWEL,
                    family="Japonic", native_name="日本語"),
    LanguageProfile("cmn", "Mandarin", 6, 21, tones=4,
                    vowel_symbols=FIVE_VOWEL + ["/ɛ/"],
                    family="Sino-Tibetan > Sinitic", native_name="普通话"),
    LanguageProfile("ara", "Arabic", 6, 28,
                    vowel_symbols=["/i/", "/a/", "/u/", "/iː/", "/aː/", "/uː/"],
                    family="Afroasiatic > Semitic", native_name="العربية"),
    LanguageProfile("eng", "English", 12, 24,
                    vowel_symbols=["/i/", "/ɪ/", "/e/", "/ɛ/", "/æ/", "/ʌ/",
                                   "/ə/", "/ɝ/", "/ɑ/", "/ɔ/", "/ʊ/", "/u/"],
                    family="Indo-European > Germanic", native_name="English"),
    LanguageProfile("deu", "German", 15, 22,
                    vowel_symbols=["/i/", "/ɪ/", "/e/", "/ɛ/", "/a/", "/o/",
                                   "/ɔ/", "/u/", "/ʊ/", "/ə/"],
                    family="Indo-European > Germanic", native_name="Deutsch"),
    LanguageProfile("nmn", "Taa", 20, 83,
                    vowel_symbols=["/i/", "/e/", "/ɛ/", "/a/", "/ɔ/", "/o/", "/u/"],
                    family="Tuu (Khoisan)", native_name="!Xóõ"),

    # Wave 1 additions (22 new)
    LanguageProfile("fra", "French", 12, 20,
                    vowel_symbols=["/i/", "/e/", "/ɛ/", "/a/", "/ɔ/", "/o/", "/u/", "/ə/"],
                    family="Indo-European > Romance", native_name="Français"),
    LanguageProfile("hin", "Hindi", 11, 33,
                    vowel_symbols=SEVEN_VOWEL + ["/ə/", "/æ/"],
                    family="Indo-European > Indo-Aryan", native_name="हिन्दी"),
    LanguageProfile("rus", "Russian", 6, 34,
                    vowel_symbols=FIVE_VOWEL + ["/ɛ/"],
                    family="Indo-European > Slavic", native_name="Русский"),
    LanguageProfile("por", "Portuguese", 9, 19,
                    vowel_symbols=SEVEN_VOWEL + ["/ə/", "/ɐ/"],
                    family="Indo-European > Romance", native_name="Português"),
    LanguageProfile("ell", "Greek", 5, 20, vowel_symbols=FIVE_VOWEL,
                    family="Indo-European > Hellenic", native_name="Ελληνικά"),
    LanguageProfile("lat", "Latin", 10, 18,
                    vowel_symbols=FIVE_VOWEL,  # 5 short + 5 long
                    family="Indo-European > Italic (classical)", native_name="Latina"),
    LanguageProfile("yue", "Cantonese", 11, 19, tones=6,
                    vowel_symbols=SEVEN_VOWEL + ["/ʊ/", "/ɪ/"],
                    family="Sino-Tibetan > Sinitic", native_name="粵語"),
    LanguageProfile("bod", "Tibetan", 6, 30,
                    vowel_symbols=FIVE_VOWEL + ["/ɛ/"],
                    family="Sino-Tibetan > Tibetic", native_name="བོད་སྐད"),
    LanguageProfile("yor", "Yoruba", 7, 18, tones=3,
                    vowel_symbols=SEVEN_VOWEL,
                    family="Niger-Congo > Volta-Niger", native_name="Yorùbá"),
    LanguageProfile("swa", "Swahili", 5, 24, vowel_symbols=FIVE_VOWEL,
                    family="Niger-Congo > Bantu", native_name="Kiswahili"),
    LanguageProfile("ibo", "Igbo", 8, 28, tones=2,
                    vowel_symbols=SEVEN_VOWEL + ["/ɪ/"],
                    family="Niger-Congo > Volta-Niger", native_name="Igbo"),
    LanguageProfile("heb", "Hebrew", 5, 23, vowel_symbols=FIVE_VOWEL,
                    family="Afroasiatic > Semitic", native_name="עברית"),
    LanguageProfile("amh", "Amharic", 7, 27,
                    vowel_symbols=SEVEN_VOWEL,
                    family="Afroasiatic > Ethiopic Semitic", native_name="አማርኛ"),
    LanguageProfile("tgl", "Tagalog", 5, 16, vowel_symbols=FIVE_VOWEL,
                    family="Austronesian > Philippine", native_name="Tagalog"),
    LanguageProfile("mri", "Maori", 5, 10, vowel_symbols=FIVE_VOWEL,
                    family="Austronesian > Polynesian", native_name="Te Reo Māori"),
    LanguageProfile("ind", "Indonesian", 6, 18,
                    vowel_symbols=FIVE_VOWEL + ["/ə/"],
                    family="Austronesian > Malay", native_name="Bahasa Indonesia"),
    LanguageProfile("tam", "Tamil", 10, 18,
                    vowel_symbols=FIVE_VOWEL,  # 5 short + 5 long
                    family="Dravidian > South Dravidian", native_name="தமிழ்"),
    LanguageProfile("tel", "Telugu", 10, 36,
                    vowel_symbols=FIVE_VOWEL,
                    family="Dravidian > South-Central", native_name="తెలుగు"),
    LanguageProfile("tur", "Turkish", 8, 21,
                    vowel_symbols=["/i/", "/e/", "/a/", "/o/", "/u/", "/ɪ/", "/ɛ/", "/ʊ/"],
                    family="Turkic > Oghuz", native_name="Türkçe"),
    LanguageProfile("kor", "Korean", 10, 19,
                    vowel_symbols=["/i/", "/e/", "/ɛ/", "/a/", "/o/", "/u/", "/ʌ/", "/ɪ/"],
                    family="Koreanic", native_name="한국어"),
    LanguageProfile("xho", "Xhosa", 5, 44, vowel_symbols=FIVE_VOWEL,
                    family="Niger-Congo > Bantu (Nguni)", native_name="isiXhosa"),
    LanguageProfile("san", "Sanskrit", 13, 33,
                    vowel_symbols=["/i/", "/e/", "/a/", "/o/", "/u/",
                                   "/ɪ/", "/ɛ/", "/ɔ/", "/ʊ/", "/ə/"],
                    family="Indo-European > Indo-Aryan (classical)", native_name="संस्कृतम्"),
]

# Build lookup by code
PROFILE_BY_CODE = {p.code: p for p in WAVE_1_PROFILES}


def get_profile(code):
    """Get a language profile by ISO 639-3 code."""
    return PROFILE_BY_CODE.get(code)


def list_profiles():
    """List all registered language profiles."""
    return [(p.code, p.name, p.delta_s, p.coverage) for p in WAVE_1_PROFILES]


def all_pg_coverage():
    """Count total distinct PG(2,F₃) points covered across all Wave 1 languages."""
    all_points = set()
    for p in WAVE_1_PROFILES:
        all_points |= p.pg_points
    return len(all_points)


# ═══════════════════════════════════════════════════════════════
# VERIFICATION ANCHORS
# ═══════════════════════════════════════════════════════════════

ANCHORS = [
    ("Wave 1 languages", len(WAVE_1_PROFILES), 30,
     "8 original + 22 new = 30 languages", 0.0),
    ("Hawaiian = 13 phonemes",
     PROFILE_BY_CODE["haw"].total, 13, "= |PG(2,F₃)|", 0.0),
    ("English = 12 vowels",
     PROFILE_BY_CODE["eng"].vowels, 12, "= |PG| - 1", 0.0),
    ("German = 15 vowels",
     PROFILE_BY_CODE["deu"].vowels, 15, "= 2^d - 1", 0.0),
    ("Mandarin = 4 tones",
     PROFILE_BY_CODE["cmn"].tones, 4, "= d", 0.0),
    ("No language reaches ΔS = 1",
     all(p.delta_s < 1.0 for p in WAVE_1_PROFILES), True,
     "Even Taa at 103 phonemes", 0.0),
    ("All profiles have code + name",
     all(p.code and p.name for p in WAVE_1_PROFILES), True,
     "Every profile is identifiable", 0.0),
    ("Distinct codes (no duplicates)",
     len(PROFILE_BY_CODE) == len(WAVE_1_PROFILES), True,
     "Every language has a unique code", 0.0),
]


def verify():
    """Check all language profile anchors."""
    results = []
    for anchor in ANCHORS:
        name, computed, reference = anchor[0], anchor[1], anchor[2]
        match = computed == reference
        results.append({"name": name, "computed": str(computed),
                        "reference": str(reference), "match": match})
    return results
