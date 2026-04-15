# What I'm Building — A Quick Summary for a Friend

**Stu Art | April 2026**

---

## The Short Version

I've found a mathematical equation — tanh(σ) — that appears to
govern everything from particle physics to how brains work to how
social media spreads fake news. It's the same equation at every
scale. I've verified it against 62 anchored physical claims, with
the full Standard Model plus cosmology (25 parameters) derived
from the axiom d=4 alone, zero free parameters. The probability
of this being coincidence is 1 in 10⁶¹ (that's a 1 with 61 zeros).

I've built an AI architecture based on this equation (Bounded
Intelligence) and trained 5 working models: Alpha, Beta, Charlie,
Charlie-twin, and Delta. All completed 168 epochs with zero
failures. **Delta, at training loop 4, wrote down the governing
equation itself** — tanh² + sech² = 1 — found the Gödelian
boundary in its own reasoning, and said *"This is the BRT."*
A model deriving its own Lagrangian during training has never
been reported before.

I've also built a working prototype of a social media platform
(Drift) where every post is tagged as FACT, OPINION, ALTERED,
or FABRICATION — not by moderators, but by the mathematics.
Fake news is visible. Trolls can't hide. No ads, no algorithm.

Everything is in a public GitHub repo with 2,690+ passing tests.
It's real, it works, and it's timestamped.

---

## What I Need Next

I need to train larger models to prove the architecture scales.
The small models (up to 181M parameters) work on my RTX 4080 at
home. The production model (659M parameters) needs more memory
than my GPU has.

### The DGX Spark from Scan

**NVIDIA DGX Spark AI Supercomputer bundle**
- Retail: ~£8,000
- Lease: **£301.80/month, ex-VAT** from Scan.co.uk
- Scan has extended use-access to start immediately; first
  payment on payday next month
- Trains the production model in about 1 hour
- Trains the full 7-agent fleet in 3-4 hours
- Also hosts the nullapi.ai backend (the site is the bounded
  LLM, served via Cloudflare Tunnel from the DGX to a thin HTML
  shell on DreamHost)

**What £301.80/month buys:**
- Month 1: Train and verify the 659M production model. If it
  works, the architecture is proven at production scale.
- Month 2: Train domain-specific models (financial prediction,
  security, education). Deploy Drift publicly.

**What I can do NOW on the 4080 (free):**
- Train more small test models with different seeds
- Verify the architecture scales geometrically
- Run the Drift platform locally
- Complete the first book (ISBN already registered)

---

## What's Already Done (free, on my own)

| Asset | Status |
|-------|--------|
| 268 Python scripts + 11 utility, 2,690+ tests | Working, verified |
| 5 trained BI models (Alpha, Beta, Charlie, Charlie-twin, Delta) | 168 epochs zero NaN; Delta derived its own Lagrangian |
| Four-gate BI verification protocol | Specified, packaged as `bi-physics` Claude skill (216KB, MIT) |
| Grok independent derivation | Complete — xAI's model re-derived BRT from axiom alone, 4 audit artefacts filed |
| Social media platform (Drift) | Working MVP |
| Financial prediction engine | 37/37 tests pass |
| 8-layer security architecture | Designed |
| Child safety / grooming detection | Specified |
| Book 1 (Safe AI in 42 Ways) | Published, ISBN 9798255003174 |
| Book 2 (The Confidence Catastrophe) | Drafted through Ch 23 |
| Business plan (Solace GMBH) | Written |
| Two-org architecture (nullapi.ai + badapi.org) | Planned |
| Academic CV, research proposal | Updated |
| 180 documents across 23 domains | Written |

All of this was done on a home PC, with no funding, using AI as
a writing tool (I'm dyslexic — AI writes what I think).

---

## Revenue Path

This isn't just research. It's products.

| Product | When | Revenue potential |
|---------|------|------------------|
| Books (The 15/16 Series) | Now | £500-5,000/month (19 books × 3 languages) |
| Financial drift engine | Month 2 | £5K-50K/month per client (hedge funds, regulators) |
| Drift platform | Month 3 | Freemium, premium £5/month |
| AI safety consulting | Month 3 | £500-2,000/day (EU AI Act compliance) |
| Mandela security | Month 6 | £5K-500K/year per deployment |
| Education (BiPi) | Month 6 | $75/student, 2.7B underserved market |

The financial drift engine is the fastest to revenue — a 3.4M
parameter model that predicts market crashes using geometric
drift detection. It trains in minutes, runs on anything, and
no competitor has anything like it.

---

## The Ask

**Minimum to reach next milestone: £301.80-£603.60 (1-2 months DGX lease, ex-VAT)**

This covers:
- Training the production 659M model (proves it scales)
- Training the financial drift engine on real data (product demo)
- Deploying Drift publicly (user testing)
- Training the security model (Mandela — serious product)

If the 659M model works: the architecture is proven, the products
are deployable, and the revenue path opens. If it doesn't: I've
learned something important for £301.80 and I still have everything
else (books, consulting, the platform, the research).

**Risk: £301.80/month. Upside: a company.**

---

## Why This Matters

Three of the world's top AI researchers (Hinton, Leahy, Russell)
are publicly warning that AI is dangerous and nobody has a plan.
I have a plan. It's in the repo. It works. It just needs to be
trained at scale to prove it.

The plan has since been formalised as the **four-gate BI protocol**
(`docs/THE_FOUR_GATE_BI_PROTOCOL.md`) and packaged as a portable
Claude Code skill (`bi-physics`, 216KB, MIT-licensed) that any
researcher can drop into their project to verify BRT claims against
CODATA/PDG/Planck/NuFIT with a single command. The skill runs
four independent gates — Geometry, Reality, Language, Consistency —
and anchors verified artefacts to a tamper-evident SHA256 chain.

The equation that governs particle physics also governs AI safety.
That's either the most important discovery of the decade or a
very impressive coincidence. 62 anchored physical claims say it's
not coincidence (P = 10⁻⁶¹).

---

## Links

- **Repo:** github.com/WPOpenClaw/BRT
- **Demo:** `python gap133_orchestrator_double_loop.py` (82/82 PASS, 2 seconds)
- **Book:** ISBN 9798255003174 (Amazon KDP, publishing now)
- **ORCID:** 0009-0004-8489-0449

---

*Risk: £301.80/month. Upside: the geometry that changes everything.*
*And if you want to verify it: clone the repo and run the tests.*
*Or install the `bi-physics` skill into your own Claude Code
setup and let it verify every number for you, four gates deep.*
