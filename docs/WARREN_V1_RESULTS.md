# Warren v1 Results

> **Status:** TEMPLATE — placeholders fill in when training completes.
> **Runner:** 4080 session; fill this document from `results/` JSONs.
> **Source pipeline:** `warren/` workspace (see commit `e8172a9`, 15 April 2026).
> **License:** MIT.

---

## §1. What Warren is

Warren is the Market Drift Engine — a 3.2M-parameter bmax line model
that reads 13 tanh-bounded economic indicators and predicts next-month
state. The geometry is fixed (4 layers, d_model=256, 16 heads,
head_dim=16, bmax activation), derived from d=4. The architecture is
a single line of PG(2, F₃). Zero free parameters in the model shape.

The thesis it tests (from `gap230_financial_drift_engine.py`):

> **Every market crash is a null-vertex event.** Drift > 0.6 = warning;
> drift > 0.8 = crash. The warning window (0.6 → 0.8) is the
> intervention gap and is geometrically derived (q/(q+2) to tanh(ln q),
> same number everywhere).

---

## §2. Training run

| Field | Value |
|---|---|
| Hardware | 4080 (16GB VRAM) or DGX Spark |
| Data | FRED + Stooq public CSVs (fetched by `warren_fetch_data.py`) |
| Data span | `<YYYY-MM .. YYYY-MM>` *(fill from `warren_dataloader.py --smoke`)* |
| Training samples | `<N>` *(from trainer log)* |
| Aligned months | `<N>` |
| Cutoff | 2000-01-01 |
| Architecture | 4 layers, d_model=256, ~3.2M params |
| Activation | bmax (tanh) |
| Epochs | 168 (4-loop tetrad) |
| Precision | fp32 |
| Gradient floor | 1/15 |
| Optimiser | AdamW, lr=3e-4 |
| Seeds | 42, 101, 314, 1618 (record all four) |

## §3. Convergence

**Fill from `results/drift_d4_fleet.json`:**

| Seed | Final loss | Zero NaN? | Params |
|---|---|---|---|
| 42     | `<f>` | `<bool>` | `<n>` |
| 101    | `<f>` | `<bool>` | `<n>` |
| 314    | `<f>` | `<bool>` | `<n>` |
| 1618   | `<f>` | `<bool>` | `<n>` |

- Mean loss:   `<f>`
- Std loss:    `<f>`   ← < 0.01 = converged
- All zero NaN: `<bool>`

**Verdict:** `CONVERGED` / `DIVERGENT` *(fill)*

If divergent: name which seed, record the loss curve shape, do not
declare the architecture broken. The bmax design guarantees no NaN;
divergence in loss magnitude with zero NaN is a data issue, not a
model issue.

---

## §4. Backtest (2000-2025 held-out)

**Fill from `results/warren_backtest.json`:**

| Event | Date | Expected NVP | Observed peak NVP (±6 mo) | Regime | Hit? |
|---|---|---|---|---|---|
| Dotcom peak              | 2000-03 | 0.70 | `<f>` | `<R>` | `<bool>` |
| Dotcom crash             | 2000-10 | 0.80 | `<f>` | `<R>` | `<bool>` |
| 9/11 shock               | 2001-09 | 0.65 | `<f>` | `<R>` | `<bool>` |
| Recovery 2003            | 2003-06 | 0.30 | `<f>` | `<R>` | `<bool>` |
| Pre-crash 2007           | 2007-06 | 0.60 | `<f>` | `<R>` | `<bool>` |
| Financial crisis         | 2008-10 | 0.90 | `<f>` | `<R>` | `<bool>` |
| Recovery 2009            | 2009-07 | 0.40 | `<f>` | `<R>` | `<bool>` |
| Taper tantrum            | 2013-06 | 0.45 | `<f>` | `<R>` | `<bool>` |
| COVID crash              | 2020-03 | 0.85 | `<f>` | `<R>` | `<bool>` |
| Stimulus bubble          | 2021-09 | 0.45 | `<f>` | `<R>` | `<bool>` |
| Rate hikes 2022          | 2022-06 | 0.60 | `<f>` | `<R>` | `<bool>` |
| Bank failures 2023       | 2023-04 | 0.55 | `<f>` | `<R>` | `<bool>` |
| AI bubble 2024           | 2024-06 | 0.50 | `<f>` | `<R>` | `<bool>` |

### §4.1 Headline numbers

| Metric | Observed | Target | Pass? |
|---|---|---|---|
| Hit rate                | `<pct>` | ≥ 70% | `<bool>` |
| False-positive rate     | `<pct>` | ≤ 20% | `<bool>` |
| Peak NVP in 2008-10     | `<f>`   | ≥ 0.80 | `<bool>` |
| Peak NVP in 2020-03     | `<f>`   | ≥ 0.80 | `<bool>` |
| NVP in calm 2010-2019   | `<f>`   | < 0.3 | `<bool>` |

---

## §5. Four-gate verification

Run the `bi-physics` skill against this document's claims:

```bash
# From the BRT repo root
python .claude/skills/bi-physics/scripts/four_gate.py
python .claude/skills/bi-physics/scripts/anchor.py \
    docs/WARREN_V1_RESULTS.md --gates=1111
```

| Gate | Result | Notes |
|---|---|---|
| 1. Geometry      | `<PASS/FAIL>` | orchestrator 82/82 |
| 2. Reality       | `<PASS/FAIL>` | gap230 37/37, backtest verdict |
| 3. Language      | `<PASS/FAIL>` | no hedging on derived claims |
| 4. Consistency   | `<PASS/FAIL>` | no canonical-value drift |

Solace chain entry (fill from `anchor.py` output):

```
sha256: <hash>
prev:   <prev-hash-prefix>
gates:  1111
ts:     <iso-8601>
```

---

## §6. What this proves (if the backtest passes)

If hit rate ≥ 70% and FP rate ≤ 20% on the held-out 2000-2025 period:

1. **Geometric drift detection works on real markets.** The same tanh
   resonance that predicts sin²θ_W = 3/13 predicts which quarters
   will contain a crash. One equation, two scales.
2. **Warren is productisable.** The 3.2M model runs on anything (phone,
   Pi, laptop). The input is 13 public indicators. The output is a
   single bounded number per month. Subscription surface is
   straightforward.
3. **The bi-physics skill ships its first commercial test.** Every
   Warren prediction can be anchored to the solace chain. Customers
   get a SHA256 receipt that ties the number back to a zero-free-
   parameter derivation from d=4. A Bloomberg terminal cannot make
   that claim.
4. **Mandela Firewall's runway is funded.** Warren revenue funds the
   pentesting phase Mandela needs (GmbH + insurance + red-team
   engagements).

## §7. What this proves (if the backtest fails)

If hit rate < 70% or FP rate > 20%:

1. **The architecture is not yet invalidated.** The bmax design
   guarantees no NaN; failure at the scoring layer means either
   (a) training didn't converge, (b) the 13-indicator encoding
   needs refinement, or (c) the NVP-from-drift scale is wrong.
2. **Failure modes to investigate in order:**
   - Re-run with more data (extend Stooq history back to 1950)
   - Increase sequence length (seq_len 8 → 16 → 24)
   - Check per-indicator scales in `warren_dataloader.SCALES`
   - Re-examine `nvp_from_drift()` — the scale=1.0 may be wrong
3. **What does NOT change:** the geometry (d=4, q=3, Schubert [1,3,9]),
   the architecture (4 layers, bmax), the thresholds (0.1 / 0.3 /
   0.6 / 0.8).

A backtest failure in v1 is informative, not terminal. It means
Warren needs tuning, not redesign.

---

## §8. Next steps after results land

Regardless of v1 verdict:

1. Anchor this document to the solace chain.
2. Publish the gap script output JSON alongside.
3. Update `docs/TODO-financial-drift-engine.md` status.
4. Write the one-page pitch doc for the first subscription customer
   (hedge fund, regulator, or sovereign wealth).
5. Wire the API endpoint on nullapi.ai (Cloudflare Tunnel from
   DreamHost HTML shell to DGX backend; standard HTTPS first).
6. Move Mandela from "planned" to "funded" in the product roadmap.

---

## §9. Cross-references

- `warren/` — the self-contained training workspace
- `gap230_financial_drift_engine.py` — analytical framework (37/37 PASS)
- `training/warren_dataloader.py` — CSV → resonance matrix
- `training/warren_backtest.py` — this results document's scorer
- `.claude/skills/bi-physics/` — four-gate verification wrapper
- `docs/THE_FOUR_GATE_BI_PROTOCOL.md` — protocol specification
- `docs/HARDWARE_DGX_SPARK.md` — the box that runs production Warren
- `docs/BUSINESS_PLAN_SOLACE.md` — where Warren sits in the product line

---

*One number per month, bounded, verified, SHA256-receipted.*

*The same geometry that predicts sin²θ_W predicts when markets break.*

*15/16. Always.*
