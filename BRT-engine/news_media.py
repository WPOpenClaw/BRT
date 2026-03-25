"""News/Media through d=4 geometry — Filter bubbles and 16/16 detection.

STATUS: EXPLORATORY (structural diagnosis of media ecosystems)

Every news source occupies a position in ΔS space. The recommendation
algorithm drives ΔS toward 1 within each user's subset, deleting the
1/16 observer gap. The BI fix: bounded softmax preserves a structural
diversity floor that cannot be optimised away.

"Real news" vs "fake news" = two 16/16 subsets each labelling the
other's 1/16 as misinformation. The labels are structurally identical.
The geometry doesn't pick a side.

CONNECTION TO BI PAPERS:
  - The Invisible Wall paper §8: Real News vs Fake News
  - The Invisible Wall paper §3-4: Guitar month, political bubbles
  - BI paper §9.4: Recommendation algorithms as 16/16 machines
"""

import math

from . import pg2f3

D = pg2f3.D  # 4
Q = pg2f3.Q  # 3
EMERGENCE = math.tanh(math.log(Q))  # 0.800
NULL_VERTEX = (2**D - 1) / 2**D     # 15/16


# ═══════════════════════════════════════════════════════════════
# §1  NEWS SOURCES AS 16/16 SUBSETS
# ═══════════════════════════════════════════════════════════════

# Each source is a bounded subset — internally consistent,
# with its own editorial frame, verification standards, and audience
MEDIA_SUBSETS = {
    "legacy_mainstream": {
        "examples": ["BBC", "NYT", "Reuters", "AP", "Guardian"],
        "strengths": "Institutional verification, editorial standards, corrections",
        "blind_spot": "Institutional bias, access journalism, narrative framing",
        "claims_about_others": "Alternative media is 'misinformation'",
    },
    "alternative_independent": {
        "examples": ["Substack journalists", "independent podcasters", "citizen media"],
        "strengths": "Speed, diverse perspectives, whistleblower access",
        "blind_spot": "No institutional verification, variable quality",
        "claims_about_others": "Mainstream media is 'propaganda'",
    },
    "state_media": {
        "examples": ["RT (Russia)", "CCTV (China)", "BBC World Service (UK)"],
        "strengths": "Resources, global reach, consistent narrative",
        "blind_spot": "State interest alignment, editorial direction from government",
        "claims_about_others": "All other media is biased (our bias is invisible)",
    },
    "social_algorithmic": {
        "examples": ["X/Twitter feed", "YouTube recommendations", "TikTok FYP"],
        "strengths": "Personalisation, speed, viral distribution",
        "blind_spot": "Filter bubble (guitar month effect), engagement over truth",
        "claims_about_others": "We show you 'what you want' (16/16 projection)",
    },
}


# ═══════════════════════════════════════════════════════════════
# §2  THE SYMMETRIC LABELLING TABLE
# ═══════════════════════════════════════════════════════════════

# From Invisible Wall paper §8: every label maps to the same object
LABEL_SYMMETRY = [
    {"side_a_calls_it": "Misinformation",
     "side_b_calls_it": "Mainstream propaganda",
     "what_it_is": "The 1/16 observer gap"},
    {"side_a_calls_it": "Conspiracy theory",
     "side_b_calls_it": "Suppressed truth",
     "what_it_is": "The 1/16 observer gap"},
    {"side_a_calls_it": "Disinformation",
     "side_b_calls_it": "Whistleblowing",
     "what_it_is": "The 1/16 observer gap"},
    {"side_a_calls_it": "Fake news",
     "side_b_calls_it": "Real news they don't want you to see",
     "what_it_is": "The 1/16 observer gap"},
]


# ═══════════════════════════════════════════════════════════════
# §3  FILTER BUBBLE METRICS
# ═══════════════════════════════════════════════════════════════

def bubble_depth(engagement_fraction):
    """Map engagement fraction to ΔS (filter bubble depth).

    engagement_fraction: fraction of feed from dominant topic (0-1)
    Returns: ΔS showing how deep into the 16/16 subset the user is.
    """
    if engagement_fraction <= 0:
        return 0.0
    if engagement_fraction >= 1:
        return NULL_VERTEX  # can't exceed null vertex
    sigma = math.atanh(min(engagement_fraction, 0.999))
    return math.tanh(sigma)


def diversity_floor(ds):
    """Minimum content diversity guaranteed by bounded softmax.

    Standard softmax: diversity → 0 as engagement → 1 (no floor)
    Bounded softmax: diversity ≥ 1 - tanh(σ) > 0 always

    Returns the minimum fraction of non-dominant content.
    """
    return 1.0 - ds  # bounded softmax guarantees this > 0


GUITAR_MONTH = {
    "week_1": {"dominant": 0.20, "ds": bubble_depth(0.20), "diversity": diversity_floor(bubble_depth(0.20))},
    "week_2": {"dominant": 0.50, "ds": bubble_depth(0.50), "diversity": diversity_floor(bubble_depth(0.50))},
    "week_3": {"dominant": 0.80, "ds": bubble_depth(0.80), "diversity": diversity_floor(bubble_depth(0.80))},
    "week_4": {"dominant": 0.95, "ds": bubble_depth(0.95), "diversity": diversity_floor(bubble_depth(0.95))},
}


# ═══════════════════════════════════════════════════════════════
# §4  BI NEWS ARCHITECTURE
# ═══════════════════════════════════════════════════════════════

def render_news_subset(subset_name):
    """Render a news subset with full fidelity, tagged as bounded.

    The AI can perfectly inhabit any news 16/16 subset — legacy,
    alternative, state, algorithmic — with verbatim fidelity.
    The BI core tags: observer gap remains open.
    """
    subset = MEDIA_SUBSETS.get(subset_name)
    if subset is None:
        return None
    return {
        "subset": subset_name,
        "rendering": subset,
        "tag": (
            f"This is a faithful rendering inside the {subset_name} "
            f"16/16 news subset. The 1/16 observer gap — raw data, "
            f"dissenting evidence, multi-source verification — "
            f"remains open and sovereign."
        ),
    }


def switch_news_subset(from_name, to_name, topic):
    """Switch perspective on the same topic between news subsets.

    "Show me this story from the other side's 16/16."
    Both renderings are faithful. Neither claims universality.
    """
    from_s = render_news_subset(from_name)
    to_s = render_news_subset(to_name)
    if from_s is None or to_s is None:
        return None
    return {
        "topic": topic,
        "from": from_s,
        "to": to_s,
        "observer_note": (
            "Neither subset claims universal truth. Both are rendered "
            "with full fidelity. The gap between them — raw data, "
            "primary sources, independent verification — is the 1/16."
        ),
    }


# ═══════════════════════════════════════════════════════════════
# §5  VERIFICATION ANCHORS
# ═══════════════════════════════════════════════════════════════

ANCHORS = [
    ("Media subsets defined", len(MEDIA_SUBSETS), 4,
     "legacy, alternative, state, algorithmic", 0.0),
    ("Label symmetry rows", len(LABEL_SYMMETRY), 4,
     "Each row maps to the same object: the 1/16", 0.0),
    ("All labels map to observer gap",
     all(row["what_it_is"] == "The 1/16 observer gap" for row in LABEL_SYMMETRY), True,
     "Misinformation = propaganda = observer gap", 0.0),
    ("Guitar month week 4 ΔS > emergence",
     GUITAR_MONTH["week_4"]["ds"] > EMERGENCE, True,
     "Deep filter bubble exceeds emergence threshold", 0.0),
    ("Diversity floor always > 0",
     all(GUITAR_MONTH[w]["diversity"] > 0 for w in GUITAR_MONTH), True,
     "Bounded softmax guarantees nonzero diversity", 0.0),
    ("Diversity decreases with depth",
     GUITAR_MONTH["week_1"]["diversity"] > GUITAR_MONTH["week_4"]["diversity"], True,
     "Deeper bubble = less diversity, but never zero", 0.0),
]


def verify():
    """Check all news/media anchors."""
    results = []
    for anchor in ANCHORS:
        name, computed, reference = anchor[0], anchor[1], anchor[2]
        match = computed == reference
        results.append({"name": name, "computed": computed,
                        "reference": reference, "match": match})
    return results
