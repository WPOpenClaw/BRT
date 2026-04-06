# gap232 — Unclamped Predictions (Pre-Bound)

> **Date:** 2026-04-06T12:00Z
> **Context:** gap232 clamped two predictions from 0.95 to 0.9375 (15/16)
>   to satisfy the bound constraint. The original 0.95 values are
>   recorded here as evidence of what the geometry suggested before
>   the bound was applied.

## The Two Predictions

| Prediction | Geometry confidence | Clamped to 15/16 | Gap |
|-----------|-------------------|-----------------|-----|
| No day exceeds 25°C | **0.95** | 0.9375 | 0.0125 |
| No day drops below -2°C | **0.95** | 0.9375 | 0.0125 |

## Why This Matters

The geometry wanted to say 95%. The bound limited it to 93.75%.
The 1.25% gap IS the 1/16 observer gap working correctly.

The bound didn't change the prediction. It changed the confidence.
The system is LESS certain than the mathematics suggests — because
the 1/16 is reserved for the human. The weather might exceed 25°C
(unlikely but possible). The system acknowledges this by capping
its confidence at 15/16.

If both predictions hold on April 13: the 0.95 was correct,
the 0.9375 was honest. Both are valid. The difference is the 1/16.

## SHA-256 of Original (Unclamped)

The committed gap232 uses 0.9375 (bounded).
This file records the 0.95 (unbounded geometry).

The fact that the bound reduced the confidence is itself evidence
that the system is working. A 16/16 system would have said 0.95
and claimed certainty. A 15/16 system says 0.9375 and tags the gap.
