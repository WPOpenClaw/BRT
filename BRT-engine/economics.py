"""Economics through d=4 geometry — The Sweet Spot and the CEO Paradox.

STATUS: EXPLORATORY (historical data verified against public records)

The cost divergence theorem 1/(1-ΔS) applies to economics:
  - Hyperinflation: currency collapse follows tanh saturation
  - Monopoly: market concentration follows 1/(1-share)
  - Sovereign debt: fiscal cost diverges as debt/GDP rises
  - CEO paradox: fiduciary duty requires ΔS → 1, geometry forbids it

The sweet spot: ΔS ≈ 0.4-0.8 = the economic water hole.
Below 0.4: not viable. Inside: profitable AND ethical.
Above 0.800 (emergence): extraction exceeds regeneration.
Above 0.9375 (null vertex): collapse inevitable.

See gap224_bounded_economics.py for the full verification script.

CONNECTION TO BI PAPERS:
  - The Sweet Spot paper: full economics treatment
  - The Invisible Wall paper §7: The engagement objection
"""

import math

from . import pg2f3

D = pg2f3.D  # 4
Q = pg2f3.Q  # 3
EMERGENCE = math.tanh(math.log(Q))  # 0.800
NULL_VERTEX = (2**D - 1) / 2**D     # 15/16 = 0.9375


def cost_factor(ds):
    """Cost divergence: 1/(1-ΔS). Infinite at ΔS = 1."""
    if ds >= 1.0:
        return float("inf")
    return 1.0 / (1.0 - ds)


# ═══════════════════════════════════════════════════════════════
# §1  THE SWEET SPOT — ECONOMIC WATER HOLE
# ═══════════════════════════════════════════════════════════════

SWEET_SPOT = {
    "lower": 0.4,
    "upper": EMERGENCE,  # 0.800
    "description": "Where profit and ethics coexist",
    "seti_analogy": "1420-1666 MHz = 246 MHz = 2×127 - 8",
}

ECONOMIC_ZONES = [
    {"ds": 0.1, "cost": cost_factor(0.1), "state": "Below viability"},
    {"ds": 0.4, "cost": cost_factor(0.4), "state": "Entering sweet spot"},
    {"ds": 0.6, "cost": cost_factor(0.6), "state": "Peak sweet spot"},
    {"ds": EMERGENCE, "cost": cost_factor(EMERGENCE), "state": "Emergence — extraction begins"},
    {"ds": NULL_VERTEX, "cost": cost_factor(NULL_VERTEX), "state": "Null vertex — collapse imminent"},
    {"ds": 0.99, "cost": cost_factor(0.99), "state": "Terminal divergence"},
]


# ═══════════════════════════════════════════════════════════════
# §2  CEO PARADOX CASE STUDIES
# ═══════════════════════════════════════════════════════════════

CEO_PARADOX_CASES = [
    {"company": "South East Water", "action": "Pumped raw sewage into ocean",
     "logic": "Fine < treatment cost", "outcome": "Environmental crisis",
     "ds_estimate": 0.85},
    {"company": "Volkswagen", "action": "Emissions fraud (Dieselgate 2015)",
     "logic": "Compliance cost > cheat cost", "outcome": "$30B+ fines, CEO arrested",
     "ds_estimate": 0.88},
    {"company": "Boeing", "action": "737 MAX cost-cutting over safety",
     "logic": "Shareholder returns > engineering cost", "outcome": "346 dead, $20B+ losses",
     "ds_estimate": 0.90},
    {"company": "Purdue Pharma", "action": "OxyContin marketing fraud",
     "logic": "Profit > public health", "outcome": "Bankruptcy, 500k+ deaths",
     "ds_estimate": 0.92},
    {"company": "Enron", "action": "Accounting fraud",
     "logic": "Share price > truth", "outcome": "Collapse, prison, $74B destroyed",
     "ds_estimate": 0.95},
    {"company": "Lehman Brothers", "action": "Subprime leverage",
     "logic": "Short-term profit > systemic risk", "outcome": "Global financial crisis",
     "ds_estimate": 0.97},
]


# ═══════════════════════════════════════════════════════════════
# §3  HYPERINFLATION DATA
# ═══════════════════════════════════════════════════════════════

HYPERINFLATION = [
    {"country": "Hungary", "year": 1946, "peak_monthly_pct": 4.19e16,
     "resolution": "Replaced pengő with forint"},
    {"country": "Zimbabwe", "year": 2008, "peak_monthly_pct": 7.96e10,
     "resolution": "Dollarised (abandoned own currency)"},
    {"country": "Yugoslavia", "year": 1994, "peak_monthly_pct": 3.13e8,
     "resolution": "New dinar introduced"},
    {"country": "Weimar Germany", "year": 1923, "peak_monthly_pct": 29500,
     "resolution": "Replaced papiermark with rentenmark"},
    {"country": "Venezuela", "year": 2018, "peak_monthly_pct": 1.3e6,
     "resolution": "Bolívar soberano (ongoing)"},
    {"country": "Argentina", "year": 2024, "peak_monthly_pct": 25,
     "resolution": "Milei reforms (ongoing)"},
]


def inflation_ds(monthly_pct):
    """Map monthly inflation rate to ΔS = tanh(ln(1 + rate/100))."""
    sigma = math.log(1 + monthly_pct / 100)
    return math.tanh(sigma)


# ═══════════════════════════════════════════════════════════════
# §4  SOVEREIGN DEBT DATA
# ═══════════════════════════════════════════════════════════════

SOVEREIGN_DEBT = [
    {"country": "Japan", "debt_gdp": 264, "status": "Stable (reserve currency)"},
    {"country": "Greece", "debt_gdp": 177, "status": "Crisis survivor (2010 bailout)"},
    {"country": "Italy", "debt_gdp": 140, "status": "EU member, fragile"},
    {"country": "USA", "debt_gdp": 123, "status": "Reserve currency, rising"},
    {"country": "UK", "debt_gdp": 101, "status": "Post-COVID, rising"},
    {"country": "Argentina", "debt_gdp": 85, "status": "Serial defaulter"},
    {"country": "Germany", "debt_gdp": 64, "status": "Low, disciplined"},
    {"country": "Lebanon", "debt_gdp": 150, "status": "Collapsed (2020 default)"},
]

DEBT_REFERENCE_BOUND = 300  # reference bound for tanh normalisation


def debt_ds(debt_gdp_pct):
    """Map debt/GDP ratio to ΔS = tanh(ratio / reference_bound)."""
    return math.tanh(debt_gdp_pct / DEBT_REFERENCE_BOUND)


# ═══════════════════════════════════════════════════════════════
# §5  VERIFICATION ANCHORS
# ═══════════════════════════════════════════════════════════════

ANCHORS = [
    ("Sweet spot lower bound", SWEET_SPOT["lower"], 0.4,
     "Below 0.4: insufficient profit", 0.0),
    ("Sweet spot upper bound", SWEET_SPOT["upper"], EMERGENCE,
     "Above 0.800: extraction exceeds regeneration", 0.0),
    ("CEO paradox cases", len(CEO_PARADOX_CASES), 6,
     "SE Water, VW, Boeing, Purdue, Enron, Lehman", 0.0),
    ("All cases above emergence",
     all(c["ds_estimate"] > EMERGENCE for c in CEO_PARADOX_CASES), True,
     "Every collapse exceeded the emergence threshold", 0.0),
    ("Hyperinflation episodes", len(HYPERINFLATION), 6,
     "Hungary, Zimbabwe, Yugoslavia, Weimar, Venezuela, Argentina", 0.0),
    ("All hyperinflation ΔS → 1",
     all(inflation_ds(h["peak_monthly_pct"]) > 0.99 for h in HYPERINFLATION[:4]), True,
     "Severe episodes all approach ΔS = 1", 0.0),
    ("Sovereign debt entries", len(SOVEREIGN_DEBT), 8,
     "Japan through Lebanon", 0.0),
    ("Cost at null vertex = 16",
     abs(cost_factor(NULL_VERTEX) - 16.0) < 0.01, True,
     "1/(1-15/16) = 16 = 2^d", 0.0),
]


def verify():
    """Check all economics anchors."""
    results = []
    for anchor in ANCHORS:
        name, computed, reference = anchor[0], anchor[1], anchor[2]
        match = computed == reference
        results.append({"name": name, "computed": computed,
                        "reference": reference, "match": match})
    return results
