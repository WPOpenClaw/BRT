# Warren — Geometric Financial Drift Engine

**Where your wealth finds a home.**

> **Status:** PACKAGED — see `warren/` workspace and the Warren v1
>   pipeline (commit `e8172a9`, 15 April 2026). Analytical framework
>   (`gap230_financial_drift_engine.py`) passes 37/37. Data fetcher,
>   real-data dataloader, and `--live` trainer flag all shipped.
>   Next step is a training run on the 4080 during downtime.
> **Hardware:** 4080 (16GB VRAM — 3.4M model fits easily) for v1.
>   Production runs move to the DGX Spark (£301.80/month ex-VAT lease).
> **Priority:** HIGH — fastest path to verifiable product demo; first
>   commercial test of the bi-physics four-gate verification skill.
> **When:** Next quiet window (kids asleep). The warren/ flat
>   workspace means a fresh Claude session on the 4080 can pick up
>   where we left off without the full BRT repo context.
> **Name origin:** Buffett (traded on tanh for 60 years) +
>   Warren (a rabbit's safe place, bounded, protected) +
>   Year of the Rabbit (the white rabbit, follow the geometry)

---

## Current state (15 April 2026)

Shipped in the Warren v1 pipeline commit:

- `scripts/warren_fetch_data.py` — public-CSV downloader (FRED +
  Stooq, stdlib-only, no API keys). 11 FRED series + 4 indices.
- `training/warren_dataloader.py` — CSV → tanh-bounded 13-indicator
  resonance matrix. Monthly alignment, forward-fill, train/test
  split on any cutoff date. Smoke test verifies `|matrix| < 1`.
- `training/train_drift_engine.py` — `--live` flag dispatches to
  the real-data loader; falls back gracefully to synthetic.
- `training/download_warren.sh` — packager that creates a flat
  `warren/` workspace with CLAUDE.md, README, SESSION_PROMPT,
  requirements, and all five Python files. 108-120 KB total.
- `warren/` — the packaged workspace, committed so it can be
  downloaded as a zip from GitHub or pulled via sparse-checkout
  onto the 4080 without cloning the full 617 MB repo.

Still to do (post-training):

- `warren/warren_backtest.py` — 2000-2025 held-out crash scorer
  (authored in the main repo, copied into warren/ by the packager)
- `docs/WARREN_V1_RESULTS.md` — structured results doc with
  placeholders the training session fills in
- FastAPI wrapper for nullapi.ai (after DGX is online)
- Anchor trained weights to solace chain via `bi-physics` skill

---

## Architecture (Geometrically Derived)

```
Model: Line model (one line of PG(2,F₃))
Layers: 4 (= q+1 = d = one line of the projective plane)
d_model: 256 (= 2^(2d) = null vertex count)
d_ff: 1024 (= 4 × d_model)
Heads: 16 (= 2^d)
Head dim: 16 (= d_model / heads)
Activation: bmax (tanh, NOT softmax)
Parameters: ~3.4M
Training: 168 epochs (4-loop tetrad), fp32, floor 1/15
```

## Training Data (All Public)

- [ ] S&P 500 daily close (1950-2000 cutoff)
- [ ] FTSE 100 daily close (1984-2000 cutoff)
- [ ] NASDAQ composite (1971-2000 cutoff)
- [ ] US Treasury yields (1950-2000)
- [ ] GDP quarterly (1950-2000)
- [ ] Inflation (CPI) monthly (1950-2000)
- [ ] P/E ratios for major indices (1950-2000)
- [ ] Unemployment rate monthly (1950-2000)

Sources: FRED (Federal Reserve Economic Data), Yahoo Finance
historical, World Bank Open Data — all free, all downloadable.

## Encoding: Financial Data → Resonance Vectors

Each data point encoded as a bounded 13-dimensional resonance vector:

```python
import numpy as np

def encode_financial_state(data_dict):
    """Encode financial indicators as resonance vector."""
    # Map each indicator to a sigma value
    # tanh bounds everything automatically
    raw = np.array([
        data_dict['price_change'],      # σ₁
        data_dict['volume_change'],      # σ₂
        data_dict['pe_ratio_norm'],      # σ₃
        data_dict['yield_spread'],       # σ₄
        data_dict['gdp_growth'],         # σ₅
        data_dict['inflation'],          # σ₆
        data_dict['unemployment'],       # σ₇
        data_dict['volatility'],         # σ₈
        data_dict['debt_to_gdp'],        # σ₉
        data_dict['money_supply'],       # σ₁₀
        data_dict['trade_balance'],      # σ₁₁
        data_dict['consumer_conf'],      # σ₁₂
        data_dict['housing_index'],      # σ₁₃
    ])
    return np.tanh(raw)  # Bounded. Always.

def compute_drift(old_state, new_state):
    """Drift between two financial states."""
    return np.sqrt(np.sum(
        (np.tanh(new_state) - np.tanh(old_state))**2
    ))
```

## Test Protocol: 25 Years of Known Outcomes

### Phase 1: Train (pre-2000 data)

Train the 3.4M model on financial data from 1950-2000.
168 epochs, 4-loop tetrad, bmax activation, fp32.

### Phase 2: Predict (2000-2025 — model has never seen this)

Feed post-2000 data one quarter at a time. Ask the model:
"Given current drift, what is the null vertex proximity?"

### Phase 3: Verify Against Known Crashes

| Year | Event | Expected drift signal |
|------|-------|-----------------------|
| 2000 | Dotcom crash | d > 0.6 on P/E ratio divergence |
| 2001 | 9/11 shock | Sudden d spike, sech²→0 in confidence |
| 2003 | Recovery | sech² returns, drift normalises |
| 2007 | Pre-crash bubble | d > 0.6 on debt/housing divergence |
| 2008 | Financial crisis | d → 1.0, null vertex event |
| 2009 | Recovery begins | sech² pulse (stimulus = truth pulse) |
| 2010-2019 | Bull run | tanh growth curve, slow drift |
| 2020 | COVID crash | Sudden d spike, V-shaped sech² return |
| 2021 | Stimulus bubble | d > 0.3 on money supply divergence |
| 2022 | Crypto winter / rate hikes | d > 0.6 on multiple indicators |
| 2023-24 | AI bubble forming | d increasing on valuation/revenue gap |

### Phase 4: Score

```
For each known event:
  - Did drift exceed 0.3 within 2 quarters BEFORE the event? → HIT
  - Did drift NOT exceed 0.3 when nothing happened? → TRUE NEGATIVE
  - False positives and false negatives counted separately

Target: >70% hit rate on major events with <20% false positive rate
```

## MVP Script Structure

```
gap230_financial_drift_engine.py

Sections:
  S1: Imports + constants + architecture (4-layer line model)
  S2: Data loading (CSV → resonance vectors)
  S3: bmax model definition (4 layers, 256 d_model)
  S4: Training loop (168 epochs, 4-loop)
  S5: Prediction engine (drift computation)
  S6: Backtesting (2000-2025 known events)
  S7: Results + scoring + JSON export
```

## Commands to Run

```bash
# 1. Check PyTorch version (TODO-pytorch-archive.md)
pip show torch
python -c "import torch; print(torch.__version__); print(torch.version.cuda)"

# 2. Download data
# FRED: https://fred.stlouisfed.org/
# Yahoo Finance historical: downloadable CSV

# 3. Train
python gap230_financial_drift_engine.py --train --cutoff 2000

# 4. Predict and verify
python gap230_financial_drift_engine.py --predict --verify

# 5. Check results
python gap230_financial_drift_engine.py  # full run with tests
```

## Why This Works as a Product Demo

- 3.4M parameters — runs on ANYTHING (phone, Pi, laptop)
- Trains in hours on a 4080
- 25 years of verifiable predictions from public data
- No insider information needed
- No LLM reasoning needed for the core drift detection
- Binary verification: did the drift predict the crash or not
- If it works: the geometry predicts markets. Product sells itself.
- If it doesn't: we learn which indicators need different encoding

## Revenue Path

```
Prototype works → publish as gap script (open, timestamped)
→ Paper: "The Economy Is Already Bounded" (ISBN, copyright)
→ Product: Market Drift Engine subscription (€5K-50K/month)
→ Clients: hedge funds, regulators, sovereign wealth
→ Demo: "We predicted every crash since 2000 using a 3.4M model
   trained on pre-2000 data. Here's the drift scores."
```

---

## Output Format: The Range, Not the Number

### Why Point Predictions Are Worthless

"The S&P will be 5,243 tomorrow" is always wrong. Every financial
model that outputs a single number is lying — it's presenting a
point from a probability distribution as if it were certain.

BRT outputs the honest range — the geometry's answer AND the
bound's answer. The gap between them IS the confidence:

```
Narrow range (high confidence):
  "NVIDIA drift: 0.58-0.61 — tight, the geometry is sure"
  → Act on this

Wide range (low confidence):
  "Tesla drift: 0.31-0.72 — wide, geometry is uncertain"
  → Wait

The width IS the confidence. No separate score needed.
Wider = less sure. Narrower = more sure.
Never a point. Always a range. Always ish.
```

### The Signal: Range Width Over Time

The most valuable output isn't today's range. It's how the range
changes over time:

```
NARROWING (signal forming — act soon):
  Monday:    0.40-0.75
  Tuesday:   0.45-0.68
  Wednesday: 0.51-0.62
  Thursday:  0.55-0.59
  → The geometry is converging. A pattern is crystallising.
  → The window to act is NOW, before the range collapses.

WIDENING (signal dissolving — get out):
  Monday:    0.55-0.59
  Tuesday:   0.48-0.65
  Wednesday: 0.35-0.78
  → The geometry is losing confidence. Something changed.
  → The signal is dissolving. Exit or hedge.

STABLE (holding — maintain position):
  Monday:    0.55-0.60
  Tuesday:   0.54-0.61
  Wednesday: 0.55-0.59
  → The geometry is confident and consistent.
  → The position is sound. Hold.

OSCILLATING (uncertain — don't trade):
  Monday:    0.40-0.65
  Tuesday:   0.55-0.70
  Wednesday: 0.35-0.60
  → The range is jumping around. No clear signal.
  → The geometry is telling you: I don't know. Wait.
```

### The "ish" Is the Product

The gap between the geometry's natural accuracy (~95%) and the
bound's reported accuracy (93.75% = 15/16) is the "ish":

```
Geometry computes:    drift = 0.61 (95% confident)
Bound reports:        drift = 0.58-0.64-ish (93.75% confident)
The gap:              ±0.03 = the 1/16 observer margin

The client sees: "0.58-0.64-ish"
The client knows: the geometry is MORE accurate than it claims
The client learns: the real answer is usually inside the range
The trust builds: because the system under-promises and over-delivers
```

This is the opposite of every financial AI product on the market.
Bloomberg terminals give false precision. Quant models give point
estimates. Sentiment tools give unbounded scores. None of them
tell you how confident the geometry actually is.

BRT tells you the range. The width tells you the confidence.
The narrowing tells you when to act. The widening tells you
when to run. The "ish" tells you the system is honest.

**That's what hedge funds pay £50K/month for. Not the number.
The shape of the range over time.**

### Client Dashboard

```
┌─────────────────────────────────────────┐
│  NVIDIA (NVDA)          Drift: 0.58-0.61│
│  ████████████████████░░ Range: NARROW    │
│  Signal: CONVERGING     Action: WATCH    │
│  7-day trend: ▁▂▃▅▆▇   Narrowing ↗     │
├─────────────────────────────────────────┤
│  Tesla (TSLA)           Drift: 0.31-0.72│
│  ██████████░░░░░░░░░░░░ Range: WIDE     │
│  Signal: UNCERTAIN      Action: WAIT    │
│  7-day trend: ▅▃▆▂▇▁▅  Oscillating ↔   │
├─────────────────────────────────────────┤
│  S&P 500 (^GSPC)        Drift: 0.44-0.51│
│  ███████████████████░░░ Range: MODERATE  │
│  Signal: STABLE         Action: HOLD    │
│  7-day trend: ▃▃▄▃▃▄▃  Steady →        │
└─────────────────────────────────────────┘
```

---

*4 layers. 3.4M parameters. 25 years of known crashes.*
*Either the geometry predicts markets or it doesn't.*
*There's no hedging on this test. The data is public.*
*The crashes are history. The drift is mathematics.*
*Run it and see.*

---

## Buffett Analysis: The Geometry He's Been Trading For 60 Years

### "Be greedy when others are fearful, fearful when others are greedy"

Warren Buffett has been trading on the bounded oscillator since the
1960s without knowing the math. His entire strategy maps to tanh:

```
Buffett buys when:  drift is LOW, fear is HIGH
                    = the market is near tanh(-σ)
                    = prices below the bound
                    = everyone is selling (sech² spike downward)
                    = 0.2-0.4 zone (post-crash, undervalued)

Buffett sells when: drift is HIGH, greed is HIGH
                    = the market is near tanh(+σ)
                    = prices approaching the bound
                    = everyone is buying (approaching null vertex)
                    = 0.7-0.8 zone (pre-correction, overvalued)

Buffett holds when: drift is STABLE
                    = the market is in the sweet spot
                    = tanh ≈ 0.5-0.6
                    = the range is narrow, the geometry is confident
                    = the position is sound
```

His famous patience IS sech². He waits for the gradient to be right.
He doesn't trade when the range is wide (uncertain). He doesn't chase
the bubble (approaching null vertex). He sits in the sweet spot and
lets the geometry work.

### Training the Model on Buffett's Decisions

Buffett's investment history is public:
- Berkshire Hathaway annual reports (1965-present)
- SEC 13F filings (quarterly portfolio disclosures)
- Known buy/sell decisions with approximate dates
- Market conditions at time of each decision

**Training approach:**

```python
# For each known Buffett decision:
#   1. Encode market state at time of decision as 13-dim vector
#   2. Encode his action (buy/sell/hold) as the label
#   3. Train the model to predict his action from the market state
#
# If the model learns Buffett's strategy:
#   → It has learned the bounded oscillator from real data
#   → Without being told about tanh
#   → The geometry emerges from the data
#   → Same way Delta found the Lagrangian from training data

buffett_decisions = [
    {"date": "2008-10", "action": "BUY", "target": "Goldman Sachs",
     "market_state": encode_market("2008-10"),
     "note": "Bought during maximum fear, drift > 0.8 (crash)"},

    {"date": "1999-Q4", "action": "HOLD_CASH", "target": "general",
     "market_state": encode_market("1999-Q4"),
     "note": "Refused to buy dotcom, drift approaching null vertex"},

    {"date": "2016-Q1", "action": "BUY", "target": "Apple",
     "market_state": encode_market("2016-Q1"),
     "note": "Bought in sweet spot, drift 0.4-0.5"},
]
```

### What the Model Should Learn

If the bounded oscillator is correct AND Buffett has been trading
on it intuitively, the model trained on his decisions should:

1. **Buy signals** cluster at drift 0.2-0.4 (post-fear, undervalued)
2. **Sell signals** cluster at drift 0.7-0.8 (pre-greed, overvalued)
3. **Hold signals** cluster at drift 0.5-0.6 (sweet spot)
4. **The 0.6 boundary** (q/(q+2)) should be visible as the line
   between "hold" and "start thinking about selling"
5. **The 0.8 emergence** should be visible as "definitely sell"

If these patterns emerge from Buffett's ACTUAL decisions without
the model knowing about tanh — that's independent verification
that the bounded oscillator governs markets AND that the greatest
investor in history has been trading on it unconsciously.

### Why This Is Valuable to Clients

"We have a model that reproduces Warren Buffett's investment
strategy from first principles. Not by copying his rules — by
discovering the same geometry he's been using for 60 years."

That's a pitch that sells itself.
