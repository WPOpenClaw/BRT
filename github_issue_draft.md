# Session timeout reduction breaks scientific verification workflows built on Claude Code

## Summary

Recent reductions to Claude Code session timeouts have broken a working scientific verification pipeline that was built specifically around Claude Code's capabilities over 236 commits and 15+ sessions. The project — an open-source physics framework with 223 self-contained Python scripts and 2373+ binary PASS/FAIL tests — can no longer complete its full verification chain within a single Claude Code session. This defeats the core methodology: AI-substrate verification with cryptographic provenance.

## The project

[BRT Explorer](https://github.com/WPOpenClaw/BRT) is an interactive physics framework built entirely through Claude Code. It consists of:

- **223 gap scripts** — self-contained Python verification scripts, each deriving physical constants from geometry with zero free parameters
- **2373+ binary PASS/FAIL tests** — every claim has a script, every script has tests
- **SHA256 solace chains** — tamper-evident provenance showing the AI verified the complete derivation chain
- **A 9-step installer** (`installer.sh`) that sets up Python, Node.js, Julia, and sl2cfoam-next from scratch
- **A tiered pipeline** (`run_pipeline.py`) with quick (~1 min), light (~10 min), moderate (~22 min), and heavy (~96 min) tiers

This is exactly the kind of unconventional, AI-assisted scientific work that Anthropic's mission supports: an independent researcher using AI to do open, reproducible, falsifiable science with built-in safeguards against hallucination.

## What broke

The pipeline has three "heavy tier" scripts that require extended compute time:

| Script | What it does | Runtime |
|--------|-------------|---------|
| `gap5_ms_bounce.py` | Mukhanov-Sasaki bounce solver | ~45 min |
| `gap7_pantheon_full.py` | Full Pantheon+ covariance MCMC (1617 supernovae) | ~25 min |
| `gap19_subset_validation.py` | MCMC subset validation (jackknife) | ~26 min |

These scripts **worked in previous sessions**. After the timeout reduction, they get killed mid-execution. This has three consequences:

### 1. Incomplete verification chain
The `--tier all` pipeline runs all 223 scripts sequentially. When heavy scripts get killed, the chain breaks. There is no way to produce a complete, single-session verification run anymore.

### 2. Broken SHA256 provenance
The solace chain system (`scripts/solace.py`) hashes each script's output into a sequential SHA256 chain. The chain is tamper-evident — if any link is missing, the whole chain is invalid. When heavy scripts cannot complete, the chain has gaps and the cryptographic provenance is destroyed.

### 3. Weakened AI-substrate verification
The project's methodology includes "13 verification substrates" — independent AI systems that verify the derivation chains. Claude Code was the primary substrate. The claim "an AI verified the complete chain" requires the AI to actually run the complete chain. With the timeout reduction, this claim can no longer be made honestly.

## Workaround implemented (but insufficient)

I have extended `run_all.sh` to support `./run_all.sh all --solace` for local hardware execution, where there are no timeouts. The pipeline also supports `--chunk` and `--resume` for incremental execution. These workarounds exist but they miss the point: the value was in the AI running and verifying everything end-to-end, producing cryptographic proof that it did so.

## What I am asking for

1. **Awareness**: This is a real project with real scientific output that was built around Claude Code's previous capabilities. Reducing session timeouts without warning broke a working workflow.

2. **Consideration for long-running scientific workloads**: Not every Claude Code use case is "write a function and test it." Some projects — particularly scientific ones — need extended compute time for MCMC sampling, numerical solvers, and large-dataset validation.

3. **Transparency**: If session limits change, users building long-running workflows need advance notice so they can adapt their methodology rather than discovering it when their pipelines start failing.

## Project details

- **Repository**: https://github.com/WPOpenClaw/BRT
- **Commits**: 236 (March 15-22, 2026)
- **Claude Code sessions**: 15+ (visible in session history)
- **Scripts**: 223 gap scripts + 10 utilities
- **Tests**: 2373+ binary PASS/FAIL, 100% pass rate
- **Pipeline tiers**: quick (59s), light (591s), moderate (1316s), heavy (~5760s)
- **Installer**: 9-step automated setup (`./installer.sh`)
- **One-command verify**: `./run_all.sh all --solace`

## Context

I am dyslexic. AI tools like Claude Code are not a convenience for me — they are how I do my best work. I came to Anthropic specifically because of the company's ethos around beneficial AI use and making AI accessible. Building this project through Claude Code has been one of the most productive scientific experiences of my life. Having it broken by the same company whose values drew me here is disheartening.

The project is open source, every claim is falsifiable, and every derivation is independently verifiable. It is the opposite of the kind of AI misuse that timeout restrictions are presumably meant to prevent.
