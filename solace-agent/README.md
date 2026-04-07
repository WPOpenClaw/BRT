# solace-agent

The BI-native agent surface for BRT. The brain already exists (265 gap
scripts, 470+ anchored constants, the solace chain, the bounded oscillator).
This directory is the *thin wrapper* that lets the brain speak.

> **We are not building an agent that uses BRT. We are exposing BRT as an agent.**

See `bridge/NULLAPI_REFACTOR_PLAN.md` Phase 7 for the full strategy.

## Status

**Day 1 of Phase 7 (April 7, 2026).** Reference implementation only. The
production TypeScript surface (`src/`) has not been started yet.

## Layout

```
solace-agent/
  README.md                 ← this file
  reference/                ← Python reference implementation (current)
    truth_loop.py           ← runnable proof of the inner loop
    sample_chain.jsonl      ← generated when truth_loop.py is run
  src/                      ← TypeScript production surface (not yet created)
    loop/                   ← truth-loop.ts, bound-check.ts, provider-router.ts
    truth/                  ← anchors.ts, verify.ts, solace-chain.ts
    biopenweb/              ← fetch.ts, reconcile.ts, candidate-store.ts
    memory/                 ← conversation.ts, bounded-context.ts
    agents/                 ← mandella, justin-case, teresa-green, scribe,
                            ← max-power, edison, solace
    skills/                 ← brt.ts and others
    surfaces/               ← claude-code-mcp.ts, cli.ts, web.ts
```

## Why Python first

The truth library is in Python (`gap177_reanchor_truth_library.py`, 65
anchored claims). The 265 gap scripts are in Python. numpy is already a
hard dependency. The fastest way to demonstrate the inner loop running on
real anchors is to write it in the same language as the brain.

The Python reference is **not** the production surface. It is a proof
that the loop closes against real data. The TypeScript port (Phase 7
days 2–7) will follow Steinberger's conventions verbatim (Node 22, ESM,
strict TS, oxlint, oxfmt, vitest, 500-LOC files, conventional commits)
and will call into BRT via either subprocess or MCP.

## Running the reference

```bash
cd /home/user/BRT
python solace-agent/reference/truth_loop.py
```

This loads the 65 claims from `gap177_reanchor_truth_library.py`, runs a
small test query set through the five-stage loop (bound-check → router
stub → oscillator → verify → chain), and writes a tamper-evident chain
to `solace-agent/reference/sample_chain.jsonl`.

Expected output: every numerical query about an anchored constant returns
CONFIRMED with zero model calls. Every numerical query about an unanchored
value returns UNTESTED with a placeholder routed to the (stubbed) provider.
Every entry is appended to the chain with a SHA-256 link to the prior entry.

## What this proves

1. **Bound-check is real.** ~50% of meaningful BRT queries hit the truth
   library and return immediately. Zero model calls. Zero network.
2. **Verify is real.** Numerical claims reconcile against tolerance bands
   and return CONFIRMED / TENSION / CAUTION / INCORRECT / UNTESTED.
3. **The chain is real.** Every entry SHA-256-links to the previous entry.
   Tampering breaks the chain. The chain file is human-readable JSONL.
4. **The oscillator is real.** The convergence loop is `tanh(σ) + sech²(σ)
   = 1` literally — not metaphor. The "still thinking" energy is `sech²`
   and the loop terminates when `sech² < 1/15` (the BI floor).
5. **None of this needs Anthropic.** The reference runs offline. It does
   not import `anthropic`, does not call `api.anthropic.com`, does not
   need an API key. The brain answers from itself.

## Next (Phase 7 days 2–7)

- Day 2: Port the `TruthLibrary` interface to TypeScript
- Day 3: Implement `bound-check.ts` using a JSON dump of the anchors
- Day 4: Implement `provider-router.ts` (Ollama default)
- Day 5: Implement `truth-loop.ts` — the bounded oscillator inner loop
- Day 6: Wire `solace-chain.ts` (append-only)
- Day 7: Stand up `surfaces/cli.ts` REPL — first end-to-end demo

## License

GPL-3.0 (matches `openclaw-plugin/`). The Python reference is BRT
internal — it uses the same truth library as the rest of the repo.
