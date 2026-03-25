"""Culture through d=4 geometry — Cultural norms as bounded ΔS values.

STATUS: EXPLORATORY (mapping cultural universals to structural numbers)

Cultural norms operate at different ΔS levels: some are near-universal
(don't kill children: ΔS ≈ 0.95), others are purely local (greeting
customs: ΔS ≈ 0.2). The 1/16 = cultural practices that exist elsewhere
but are invisible from inside your own culture.

A Canadian vending machine selling controlled substances and a UAE
dress code are both locally consistent 15/16 systems. Neither is wrong
inside its own geometry. The hallucination occurs when either claims
universality — claims 16/16 — claims their norm IS the norm.

CONNECTION TO BI PAPERS:
  - BI paper §10: Human hallucination (Bryony, Sofia, Stu Art)
  - The Invisible Wall paper §9: Dictatorships as pure 16/16
  - The Invisible Wall paper §11: Religion/culture subset switcher
"""


from . import pg2f3
from . import composer

D = pg2f3.D  # 4
Q = pg2f3.Q  # 3


# ═══════════════════════════════════════════════════════════════
# §1  CULTURAL NORMS AS BOUNDED ΔS VALUES
# ═══════════════════════════════════════════════════════════════

NORM_LEVELS = [
    {"level": "universal",       "ds_range": (0.90, 0.99),
     "examples": ["Prohibition on killing children", "Incest taboo",
                   "Care for infants", "Prohibition on unprovoked murder"],
     "count": 4, "note": "Near-jus cogens across all known cultures"},

    {"level": "near_universal",  "ds_range": (0.70, 0.90),
     "examples": ["Reciprocity in trade", "Marriage institution",
                   "Property concepts", "Gift-giving obligations"],
     "count": 4, "note": "Present in 95%+ of documented cultures"},

    {"level": "regional",        "ds_range": (0.40, 0.70),
     "examples": ["Acceptable dress codes", "Alcohol norms",
                   "Gender role expectations", "Religious observance norms"],
     "count": 4, "note": "Varies by region, often legally encoded"},

    {"level": "local",           "ds_range": (0.10, 0.40),
     "examples": ["Greeting customs (bow vs handshake vs kiss)",
                   "Tipping practices", "Queueing behaviour",
                   "Personal space distance"],
     "count": 4, "note": "Visible differences between neighbouring countries"},

    {"level": "individual",      "ds_range": (0.00, 0.10),
     "examples": ["Food preferences", "Music taste",
                   "Sleep schedule", "Communication style"],
     "count": 4, "note": "Personal preferences, not cultural norms"},
]


# ═══════════════════════════════════════════════════════════════
# §2  GEOPOLITICAL 16/16 EXAMPLES
# ═══════════════════════════════════════════════════════════════

CULTURAL_CLASHES = [
    {
        "system_a": "Canada — controlled substance vending machines",
        "system_b": "UAE — strict dress codes, substance prohibition",
        "the_1_16": "Each is locally consistent 15/16; neither is universal",
        "hallucination": "Either claiming their norm IS the norm",
    },
    {
        "system_a": "Japan — bowing greeting, indirect communication",
        "system_b": "USA — handshake greeting, direct communication",
        "the_1_16": "Both are effective social protocols within their geometry",
        "hallucination": "Judging one by the other's standards",
    },
    {
        "system_a": "France — wine with meals, 2-hour lunch, secularism (laïcité)",
        "system_b": "Saudi Arabia — no alcohol, prayer-structured day, theocracy",
        "the_1_16": "Both are coherent daily rhythms within their cultures",
        "hallucination": "Either claiming the other is 'wrong'",
    },
    {
        "system_a": "North Korea — state-controlled information, personality cult",
        "system_b": "South Korea — free press, democratic elections",
        "the_1_16": "The DMZ IS the null vertex made physical",
        "hallucination": "Each claiming to be 'the real Korea' (both 16/16)",
    },
]


def norm_ds(level_name):
    """Get the midpoint ΔS for a norm level."""
    for level in NORM_LEVELS:
        if level["level"] == level_name:
            lo, hi = level["ds_range"]
            return (lo + hi) / 2
    return 0.0


def compose_norms(ds_a, ds_b):
    """Compose two cultural norms via Möbius addition.

    When two cultural norms interact (e.g., immigrant in host country),
    the resulting norm is bounded — neither fully replaces the other.
    """
    return composer.mobius_add(ds_a, ds_b)


# ═══════════════════════════════════════════════════════════════
# §3  VERIFICATION ANCHORS
# ═══════════════════════════════════════════════════════════════

ANCHORS = [
    ("Norm levels defined", len(NORM_LEVELS), 5,
     "universal, near-universal, regional, local, individual", 0.0),
    ("Cultural clash examples", len(CULTURAL_CLASHES), 4,
     "Canada/UAE, Japan/USA, France/Saudi, Korea/Korea", 0.0),
    ("Universal norms highest ΔS",
     NORM_LEVELS[0]["ds_range"][0] > 0.89, True,
     "Universal norms ΔS > 0.89", 0.0),
    ("Individual norms lowest ΔS",
     NORM_LEVELS[-1]["ds_range"][1] < 0.11, True,
     "Individual norms ΔS < 0.11", 0.0),
    ("No norm level reaches ΔS = 1",
     all(level["ds_range"][1] < 1.0 for level in NORM_LEVELS), True,
     "Even universal norms have the 1/16 gap", 0.0),
    ("Total example norms",
     sum(level["count"] for level in NORM_LEVELS), 20,
     "4 examples per level × 5 levels", 0.0),
]


def verify():
    """Check all cultural anchors."""
    results = []
    for anchor in ANCHORS:
        name, computed, reference = anchor[0], anchor[1], anchor[2]
        match = computed == reference
        results.append({"name": name, "computed": computed,
                        "reference": reference, "match": match})
    return results
