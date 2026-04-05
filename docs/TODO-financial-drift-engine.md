# TODO: Geometric Drift Engine — Financial Prototype

> **Status:** READY TO PROTOTYPE
> **Hardware:** 4080 (16GB VRAM — 3.4M model fits easily)
> **Priority:** HIGH — fastest path to verifiable product demo
> **When:** Next quiet window (kids asleep)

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

*4 layers. 3.4M parameters. 25 years of known crashes.*
*Either the geometry predicts markets or it doesn't.*
*There's no hedging on this test. The data is public.*
*The crashes are history. The drift is mathematics.*
*Run it and see.*
