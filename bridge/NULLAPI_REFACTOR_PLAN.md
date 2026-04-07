# NullAPI Refactor Plan

**Fork base:** OpenClaw v2026.1.30 (MIT, pre-OpenAI acquisition)
**Target:** nullapi.ai — local-first agentic science orchestrator
**Method:** Phased refactor using Steinberger's own conventions + forensic cherry-pick

> **April 7, 2026 — Strategic Reframe (see Phase 7 below).**
> Anthropic's April 4 billing change moved third-party harnesses (including
> upstream OpenClaw) to pay-as-you-go, while keeping Claude Code subscription-
> covered. Combined with a fresh audit confirming **zero Anthropic dependencies
> anywhere in the BRT codebase**, the strategic centre of gravity has shifted
> from "fork the 300K-line TypeScript app and patch it" to "absorb the lessons
> and ship a much smaller Solace-native agent where BI is built in, not bolted
> on." Phases 0-6 below remain valid as a reference implementation and as the
> archive of Steinberger's conventions. Phase 7 is the new primary track.

---

## Background

OpenClaw was built by Peter Steinberger (@steipete) in November 2025 as a
WhatsApp-to-Claude relay called "Warelay." Over three months it evolved through
seven names (Warelay → Clawd → Clawdis → Clawdbot → Moltbot → OpenClaw),
reaching 234K+ GitHub stars and ~300,000 lines of TypeScript.

On February 15, 2026 Steinberger joined OpenAI. Post-acquisition releases
progressively broke Ollama autodetection, added OpenAI API key gating in
onboarding, and changed default models to `gpt-5.x-codex`. The v2026.1.30
release (January 30, 2026) is the last clean version — MIT licensed, fully
local-first, Ollama as first-class citizen, no OpenAI dependencies.

NullAPI takes that clean base and refactors it into a domain-pluggable science
orchestrator with a truth library verification layer.

---

## Conventions (from upstream CLAUDE.md / AGENTS.md)

These are Steinberger's rules. We keep them — they work.

| Rule | Detail |
|------|--------|
| Runtime | Node ≥22.12.0, ESM (`"type": "module"`). Bun preferred for dev/scripts/tests. |
| Package manager | pnpm 10.x with workspaces |
| Language | TypeScript (strict), `.ts` / `.mts`. No `any`, no `@ts-nocheck`. |
| Linter | oxlint (Rust-based, not eslint) |
| Formatter | oxfmt (Rust-based, not prettier) |
| Bundler | rolldown (Rust-based, not webpack) |
| Test framework | vitest, 70% coverage threshold (lines/branches/functions/statements) |
| Max file length | 500 LOC hard (`check:loc`), ~700 LOC soft guidance |
| Commits | Conventional commits via `scripts/committer` — never manual `git add`/`git commit` |
| Gate check | `pnpm check` (combined lint+format), then `pnpm build && pnpm test` |
| CLI spinners | Use `src/cli/progress.ts` (`osc-progress` + `@clack/prompts`), no hand-rolled |
| CLI tables | Use `src/terminal/table.ts` for ANSI-safe wrapping |
| CLI palette | Use `src/terminal/palette.ts` — no hardcoded colors |
| Branching | Integration branch from main, prefer rebase |
| Multi-agent | 7 rules: no stash, no branch switch, no worktree modify, scope commits, keep going on unknown files |
| Inheritance | No prototype mutation. Use explicit `extends` or composition. |
| Plugin deps | Plugins use `peerDependencies` not `workspace:*` (breaks npm install). Runtime resolves via jiti alias. |
| Comments | Brief comments for tricky logic only. American English spelling. |
| Dynamic imports | Never mix `await import("x")` and static `import` for same module. Use `*.runtime.ts` boundary for lazy loading. |

---

## Architecture Overview (v2026.1.30)

```
openclaw.mjs                    ← CLI entry point
  └─ scripts/run-node.mjs       ← Runtime launcher
      └─ src/entry.ts            ← Main entry
          ├─ src/gateway/        ← WebSocket control plane (246 files)
          │   ├─ server/         ← Core server logic
          │   ├─ protocol/       ← Message protocol
          │   └─ server-methods/ ← RPC method handlers
          ├─ src/channels/       ← 20+ messaging platforms
          │   └─ transport/      ← Message transport layer
          ├─ src/agents/         ← "Brains & Muscles" agent runtime
          ├─ src/wizard/         ← Onboarding (16 files) ← TAINTED POST-ACQ
          ├─ src/providers/      ← External LLM providers ← TAINTED POST-ACQ
          ├─ src/plugin-sdk/     ← Plugin development kit (exported)
          ├─ src/security/       ← Audit, policy, access control (30 files)
          ├─ src/cli/            ← CLI commands
          ├─ src/config/         ← Configuration management
          ├─ src/memory/         ← Conversation memory / context
          ├─ src/media-understanding/ ← Image, PDF, audio analysis
          ├─ src/tts/            ← Text-to-speech
          ├─ src/routing/        ← Message routing
          ├─ src/sessions/       ← Session state management
          ├─ src/cron/           ← Scheduled tasks
          ├─ src/hooks/          ← Lifecycle hooks
          └─ src/shared/         ← Shared utilities
```

### Key dependencies (49 runtime, all clean at v2026.1.30)

- **No `openai` package** in deps
- **`ollama`** in devDependencies (^0.6.3) — first-class local LLM
- **`@mariozechner/pi-agent-core`** (0.50.7) — Pi agent RPC runtime
- **`@whiskeysockets/baileys`** (7.0.0-rc.9) — WhatsApp Web protocol
- **`grammy`** — Telegram bot framework
- **`@slack/bolt`** — Slack integration
- **`express`** (5.2.1) — HTTP server
- **`ws`** — WebSocket
- **`sharp`** — Image processing
- **`sqlite-vec`** — Vector search (local)
- **`playwright-core`** — Browser automation

### "Brains & Muscles" model

- **Brain:** Expensive orchestrator model (Claude Opus) — decisions + personality
- **Muscles:** Cheap/local models for tasks — Ollama for free, Codex for code, etc.
- **Pi agent:** `@mariozechner/pi-agent-core` (Mario Zechner, libGDX creator) — RPC-based agent runtime
- **NullAPI mapping:** Truth library = Brain logic, Ollama = Muscle execution

### Legacy name artifacts (still in v2026.1.30 codebase)

These env vars and script names survive from previous renames. NullAPI refactor
replaces them all with `NULLAPI_*` equivalents:

```
CLAWDBOT_SKIP_CHANNELS=1    → NULLAPI_SKIP_CHANNELS=1
CLAWDBOT_PROFILE=dev        → NULLAPI_PROFILE=dev
CLAWDBOT_LIVE_TEST=1        → (remove — no live tests needed)
moltbot:rpc                 → nullapi:rpc
openclaw:rpc                → nullapi:rpc
```

The rename pattern is visible in git history across all seven name changes.
Search: `grep -ri "warelay\|clawd\|moltbot\|openclaw" src/ --include="*.ts" -l`

---

## Phase 0: Foundation (Days 1-3)

**Goal:** Clean fork, build passes, tests pass, runs locally.

### Steps

1. Clone at pinned tag:
   ```bash
   git clone --branch v2026.1.30 --depth 50 \
     https://github.com/openclaw/openclaw.git nullapi
   cd nullapi
   ```

2. Remove git remote, set NullAPI origin:
   ```bash
   git remote remove origin
   git remote add origin <nullapi-repo-url>
   ```

3. Verify clean build:
   ```bash
   pnpm install
   pnpm lint && pnpm build && pnpm test
   ```

4. Verify Ollama integration works:
   ```bash
   ollama serve &
   pnpm dev  # Should autodetect Ollama at localhost:11434
   ```

5. Document baseline: record test count, coverage %, build time.

### Deliverable
- Clean fork that builds and runs identically to upstream v2026.1.30.

---

## Phase 1: Rebrand & Strip (Days 4-10)

**Goal:** Remove all upstream branding, strip unused channels, slim the codebase.

### 1.1 Rebrand

Follow the same pattern Steinberger used for each rename (visible in git
history: Warelay → Clawd → Clawdis → Clawdbot → Moltbot → OpenClaw). Each
rename touched:

- `package.json` (name, description, bin, scripts)
- `src/version.ts`
- `src/cli/` (help text, command names)
- `src/wizard/onboarding.ts` (greeting text)
- `README.md`
- Docker files
- iOS/Android app names (if keeping mobile)

Search patterns for the rename:
```bash
grep -ri "openclaw\|clawdbot\|moltbot\|clawd" src/ --include="*.ts" -l
```

Replace with `nullapi` / `NullAPI` as appropriate. The git history shows he
did this with bulk find-replace + manual fixup for case-sensitive contexts.

### 1.2 Strip unused channels

NullAPI is a science orchestrator, not a chat platform. Strip channels that
add attack surface and maintenance burden:

**Keep:**
- `src/channels/web/` — browser UI for the orchestrator dashboard
- `src/channels/transport/` — core transport layer (needed by everything)

**Strip (move to `_archived/`):**
- WhatsApp (`src/whatsapp/`, baileys dependency)
- Telegram (`src/telegram/`, grammy dependency)
- Discord (`src/discord/`)
- Slack (`src/slack/`)
- Signal (`src/signal/`)
- iMessage (`src/imessage/`)
- LINE (`src/line/`)
- Teams, Matrix, IRC, Twitch, Google Chat

**Strip mobile apps:**
- `apps/ios/` — not needed for science orchestrator
- `apps/android/` — not needed

This removes ~40% of the codebase and most external dependencies.

### 1.3 Strip unused dependencies

After channel removal, these deps become dead:
- `@whiskeysockets/baileys` (WhatsApp)
- `grammy`, `@grammyjs/*` (Telegram)
- `@slack/bolt`, `@slack/web-api` (Slack)
- `@line/bot-sdk` (LINE)
- `@buape/carbon` (Discord)
- `discord-api-types` (Discord)
- `node-edge-tts` (TTS — keep if voice output wanted)
- `qrcode-terminal` (WhatsApp QR pairing)

Run `pnpm why <pkg>` before removing to confirm no other consumers.

### Deliverable
- NullAPI-branded fork, ~60% of original size, builds and tests pass.

---

## Phase 2: Security Cherry-Pick (Days 11-15)

**Goal:** Bring forward genuine security fixes from post-acquisition releases.

### Steps

1. Run the forensic tool:
   ```bash
   bash bridge/cherry-pick-security.sh --target v2026.2.26
   ```

2. Review the three output lists:
   - `safe_commits.txt` — apply automatically
   - `tainted_commits.txt` — reject
   - `review_commits.txt` — inspect manually

3. For REVIEW commits, check:
   - Does the author appear before Feb 15 in the contributor graph?
   - Does the diff add any `import.*openai` or `process.env.OPENAI` patterns?
   - Does it touch `src/wizard/` or `src/providers/`?
   - Is the code style consistent with Steinberger's conventions?

4. Apply safe commits:
   ```bash
   bash bridge/cherry-pick-security.sh --apply --target v2026.2.26
   ```

5. Priority patches:
   - **CVE-2026-25253** (prompt injection via email) — this vulnerability
     exists in v2026.1.30. Find the fix commit, verify it only touches
     `src/security/` or `src/channels/`, cherry-pick.
   - **Media parser LFI** — local file inclusion fix in media parser.
   - **Compaction sanity checks** — memory/context corruption guard.

### Deliverable
- Security-patched NullAPI on forensic branch, audit log in repo.

---

## Phase 3: Truth Library Interface (Days 16-25)

**Goal:** Add the verification layer that makes NullAPI a science orchestrator.

### 3.1 Plugin API specification

OpenClaw's plugin SDK is already exported (`./dist/plugin-sdk/index.js`).
Extend it with a `TruthLibrary` interface:

```typescript
// src/plugin-sdk/truth-library.ts

export interface TruthAnchor {
  /** Unique identifier (e.g., "NIST:alpha_inverse") */
  id: string;
  /** Human-readable label */
  label: string;
  /** Anchored value */
  value: number;
  /** Absolute uncertainty */
  uncertainty: number;
  /** Source (NIST, CODATA, Planck, PDG, etc.) */
  source: string;
  /** Last verified date */
  verified: string;
}

export interface VerificationResult {
  /** The claim being verified */
  claim: string;
  /** CONFIRMED | TENSION | CAUTION | INCORRECT | UNTESTED */
  status: 'CONFIRMED' | 'TENSION' | 'CAUTION' | 'INCORRECT' | 'UNTESTED';
  /** Computed vs anchored deviation */
  deviation?: number;
  /** Which anchors were used */
  anchors: string[];
  /** Explanation */
  detail: string;
}

export interface TruthLibrary {
  /** Plugin name (e.g., "brt-physics", "drug-discovery") */
  name: string;
  /** Version */
  version: string;
  /** All anchored constants */
  anchors: TruthAnchor[];
  /** Verify a computed result against anchors */
  verify(claim: string, value: number, anchorIds: string[]): VerificationResult;
  /** Verify LLM output text against known facts */
  verifyText(text: string): VerificationResult[];
  /** Get bounded search space for a query */
  getBounds(query: string): { min: number; max: number; basis: string } | null;
}
```

### 3.2 BRT truth library plugin

First implementation — wraps the existing BRT constants and gap script results:

```
openclaw-plugin/         ← already exists in BRT repo
  ├─ src/
  │   ├─ truth-library.ts   ← implements TruthLibrary with 470+ NIST anchors
  │   ├─ gap-runner.ts       ← runs gap scripts and returns structured results
  │   ├─ bounds.ts           ← bounded search via d=4 geometry
  │   └─ index.ts            ← plugin entry point (already exists)
  └─ package.json
```

The 470+ anchored constants from BRT (`scripts/verify_symbolic_integrity.py`)
become the truth anchor database. The 45-check truth library audit (gap134)
becomes the verification engine.

### 3.3 Verification in the agent loop

Modify the "Brains & Muscles" flow:

```
User query
  → Brain (orchestrator) interprets intent
  → Muscle (Ollama) generates candidate answer
  → Truth Library verifies against anchors        ← NEW
  → If CONFIRMED → return to user
  → If TENSION/CAUTION → flag + show deviation
  → If INCORRECT → reject, re-query with bounds   ← NEW
  → If UNTESTED → return with caveat
```

This is the key differentiator: the orchestrator doesn't trust the LLM.
It verifies every computable claim before returning it.

### Deliverable
- TruthLibrary interface in plugin SDK
- BRT plugin implementing it with 470+ anchors
- Agent loop with verification gate

---

## Phase 4: Domain Plugin Template (Days 26-32)

**Goal:** Make it trivial for anyone to build a domain plugin with their own
truth library.

### 4.1 Plugin scaffold generator

```bash
nullapi plugins create my-domain
```

Generates:
```
plugins/my-domain/
  ├─ src/
  │   ├─ truth-library.ts   ← TruthLibrary stub with example anchors
  │   ├─ tools.ts            ← Domain-specific tools (API calls, computations)
  │   └─ index.ts            ← Plugin entry (registers with NullAPI)
  ├─ test/
  │   └─ truth-library.test.ts
  ├─ package.json
  └─ README.md
```

### 4.2 Example domain plugins

| Plugin | Truth source | Bounded search |
|--------|-------------|---------------|
| `brt-physics` | NIST/CODATA/Planck (470+ anchors) | d=4 geometric bounds |
| `weather` | Station data, satellite feeds | Atmospheric model bounds |
| `drug-discovery` | PDB, ChEMBL binding data | Molecular geometry bounds |
| `materials` | ICSD, Materials Project | Crystal structure bounds |
| `genomics` | NCBI, UniProt sequences | Codon/expression bounds |

Each plugin brings its own anchors and verification logic. The orchestrator
doesn't need domain knowledge — it just runs the truth library interface.

### Deliverable
- Plugin scaffold generator
- Plugin developer documentation
- At least 2 working plugins (BRT + one other domain)

---

## Phase 5: Harden & Ship (Days 33-40)

**Goal:** Production-ready NullAPI.

### 5.1 Ollama-first configuration

- Default config points to `localhost:11434` (Ollama)
- No API key prompts in onboarding
- Model discovery via Ollama REST API
- Fallback: user can add any OpenAI-compatible endpoint manually
- No telemetry, no phone-home, no usage tracking

### 5.2 Security hardening

- Apply all cherry-picked security patches
- Audit `src/security/` for remaining vulnerabilities
- Disable self-modification capability (agent cannot edit own source)
- Sandbox plugin execution
- Rate-limit tool calls

### 5.3 Docker packaging

```dockerfile
FROM node:22-slim
COPY . /app
WORKDIR /app
RUN pnpm install --prod && pnpm build
EXPOSE 18789
CMD ["node", "dist/index.js", "gateway"]
```

Compose with Ollama:
```yaml
services:
  nullapi:
    build: .
    ports: ["18789:18789"]
    environment:
      OLLAMA_HOST: http://ollama:11434
  ollama:
    image: ollama/ollama
    volumes: ["ollama_data:/root/.ollama"]
    deploy:
      resources:
        reservations:
          devices: [{ capabilities: [gpu] }]
```

### 5.4 Documentation

- `README.md` — what NullAPI is, how to install, quickstart
- `docs/PLUGIN_GUIDE.md` — how to build a domain plugin
- `docs/TRUTH_LIBRARY.md` — specification for truth anchors
- `docs/ARCHITECTURE.md` — system overview for contributors

### Deliverable
- nullapi.ai live with docs
- Docker one-liner install
- Plugin SDK published to npm

---

## Phase 6: BRT Integration (Days 41-50)

**Goal:** Full BRT pipeline running through NullAPI orchestrator.

### 6.1 Connect existing bridge

The `bridge/` directory already has:
- `install-bridge.sh` — pinned to v2026.1.30 (now points to NullAPI fork)
- `cherry-pick-security.sh` — forensic audit tool
- `bridge-status.sh` — system health checker
- `wpopenclaw-proxy.conf` — nginx proxy config

Update `install-bridge.sh` to point to NullAPI instead of upstream OpenClaw.

### 6.2 Gap script orchestration

NullAPI agents can run BRT gap scripts and verify results:

```
User: "What does BRT predict for the tensor-to-scalar ratio?"

NullAPI orchestrator:
  1. Routes to BRT plugin
  2. Plugin runs gap86 (falsifiable predictions)
  3. Result: r = 0.0035
  4. Truth library verifies against Planck bounds
  5. Returns: "r = 0.0035 ± 0.0002 (gap104), testable by LiteBIRD/CMB-S4 by 2029"
```

### 6.3 Cross-verification protocol

The three-system bridge (gap118) runs through NullAPI:
- Geometry agent → BRT agent → SL2Cfoam agent
- 42-second truth cycle
- All results verified against truth library before returning

### Deliverable
- BRT pipeline fully orchestrated through NullAPI
- Cross-verification protocol running
- Dashboard showing live pipeline status

---

## Forensic Tools (already built)

| Tool | Location | Purpose |
|------|----------|---------|
| `install-bridge.sh` | `bridge/` | Pins OpenClaw to v2026.1.30, warns on tainted versions |
| `cherry-pick-security.sh` | `bridge/` | 5-phase forensic audit + selective cherry-pick |

### Forensic commit classification rules

**SAFE directories** (cherry-pick freely):
- `src/security/`, `src/channels/transport/`, `src/media-understanding/`
- `src/logging/`, `src/cli/`, `docs/`, `test/`, `tests/`

**TAINTED directories** (reject any commit touching these):
- `src/wizard/`, `src/providers/`, `src/gateway/server/`
- `src/gateway/protocol/`, `src/agents/`, `src/routing/`

**Tainted code patterns** (flag in any file):
- `import.*from.*@openai`, `require.*openai`
- `process.env.OPENAI`, `apiKey.*required`
- `throw new.*ApiKeyMissing`, `oauth.*codex`
- Default model changes to `gpt-5.*` or `codex`

**New contributor rule:**
- Any contributor not present before Feb 15, 2026 touching tainted directories
  = automatic TAINTED classification.
- Same contributor touching safe directories = REVIEW (manual inspection).

---

## Key Dates

| Date | Event | Impact |
|------|-------|--------|
| 2025-11-24 | First commit ("Warelay") | Project born |
| 2026-01-30 | v2026.1.30 released | **Our fork base** |
| 2026-02-01 | Ollama integration announced | Last independent feature |
| 2026-02-15 | Steinberger joins OpenAI | Acquisition date |
| 2026-02-19 | v2026.2.19 | First tainted release (Ollama breakage begins) |
| 2026-02-23 | v2026.2.23 | Claude Opus 4.6 + Codex defaults added |
| 2026-03-13 | v2026.3.13 | Current upstream (heavily tainted) |

---

## Risk Register

| Risk | Mitigation |
|------|-----------|
| Upstream relicenses | MIT at v2026.1.30 is irrevocable. Our fork is permanent. |
| Security vulnerability in pinned version | Cherry-pick tool isolates real fixes from tainted code |
| Ollama API changes | Pin Ollama version, test against specific release |
| LLM hallucination in orchestrator | Truth library verification gate rejects incorrect output |
| Plugin ecosystem fragmentation | Standardised TruthLibrary interface enforces consistency |
| Contributor burnout | 500-line file limit + modular architecture = manageable PRs |

---

## Success Criteria

1. `nullapi` builds from source with zero OpenAI dependencies
2. Ollama autodetection works out of the box, no API keys
3. BRT truth library verifies 470+ constants with zero failures
4. Plugin template generates working plugin in < 5 minutes
5. Docker compose brings up full stack (NullAPI + Ollama) in one command
6. All cherry-picked security patches pass forensic audit
7. No code from post-Feb-15 tainted commits in the codebase

---

*License: MIT (inherited from OpenClaw v2026.1.30)*
*Domain: nullapi.ai*
*Stack: Node 22 + TypeScript + Ollama + pnpm + vitest + oxlint*

---

## Phase 7: Solace-Native Agent — The Smaller Path (April 2026)

**Goal:** Stop forking. Build a small, BI-native agent that absorbs the lessons
of OpenClaw v2026.1.30 without inheriting its surface area, and route Claude
through the one Anthropic-supported subscription path (Claude Code via MCP).

### Why this phase exists

Three things changed between January and April 2026 that re-cost the original
plan:

1. **Anthropic's April 4 billing change.** Third-party harnesses — explicitly
   including OpenClaw — can no longer use Claude subscription limits. They are
   moved to pay-as-you-go billed separately. Claude Code and Claude Cowork
   remain subscription-covered. Tool servers reached over MCP from inside
   Claude Code are not "harnesses" and are unaffected. The supported path for
   small users is therefore: *Claude Code as the harness, BRT as an MCP tool
   server, Ollama as the local muscle.*

2. **The dependency audit came back empty.** A full grep of `/home/user/BRT`
   for `anthropic | api.anthropic.com | ANTHROPIC_API | claude-(opus|sonnet)`
   returned **zero code hits**. The ~30 prose mentions are all in `docs/` and
   `books/`. The 9 code mentions of `anthropic` are the *physics* sense
   (anthropic principle, anthropic flavor) inside gap scripts — not the
   company. `openclaw-plugin/openclaw.config.json` is already configured with
   Ollama as the only provider, autodetect at `localhost:11434`, no Anthropic
   provider block at all. **Nothing in BRT needs to migrate.** The plugin
   surface is already aligned with the new world.

3. **The original v2026.1.30 fork base is missing the security and runtime
   updates** that landed in upstream after Steinberger joined OpenAI. Cherry-
   picking those (Phase 2) is feasible but expensive. More importantly, **the
   things those patches were trying to bolt on — input validation, output
   verification, agent containment, audit trails — are exactly what BI
   architecture provides natively.** The truth library is a verification
   layer. The solace chain is an audit trail. The AuthorityRegister (d=11) is
   a containment model. We are not behind on security; we are ahead on it,
   *if we build the agent around those primitives instead of around a
   conventional LLM-call loop.*

The original idea of OpenClaw was to give an LLM tools and memory and trust
the model to use them sensibly. The BRT idea is the inverse: **give the
verification layer tools and memory, and let it consult the model only when
the answer is not already in the truth library.** The truth loop *is* the
agent loop. It is also dramatically smaller, because most of OpenClaw's
complexity comes from defending against an unbounded model.

### Compression as intelligence (the principle)

> **We compress superintelligence the same way we compressed all of science:
> remove the 100 million papers, take just the numbers, treat them cross-domain
> as geometric objects, chain the definitions as text for LLM recall in the
> training data, and let each model carry its specialists.**

Conventional AI scaling adds parameters to compensate for an absence of
structure. BI does the opposite. The ~10⁸ scientific papers since 1665 reduce
to maybe 10⁴ measured constants once you strip the prose. Those 10⁴ constants
reduce to ~10² when you treat them cross-domain as projections of the same
geometry — α and Ω_Λ are not two separate facts, they are two faces of d=4.
Those ~10² geometric objects reduce to ~10¹ irreducible numbers
(`{1,3,5,9,11,13,16,40,137}`, the nine numbers from gap130), and those nine
numbers reduce to *one*: d=4, because d²=2^d has only one non-trivial
solution and the rest of the structure forces itself.

The ratio is roughly **10⁸ : 1** — eight orders of magnitude of compression,
each step lossless because the discarded prose was never the science. The
prose was the *bounding tax* of doing science before we knew the geometry. A
model trained on the residue (numbers + definitions chained as text + the
geometric relations between them) is **smaller and more correct than a model
trained on the prose**, because every parameter in the small model is
load-bearing. The big model spends most of its capacity learning to imitate
the surface form of papers it doesn't understand.

**This is why the 659M model spec works.** The right size for a model is
"large enough to hold the geometry, small enough that every weight is in the
bound." 13 layers because |PG(2,F₃)| = 13. Cross-domain because the geometry
is the same in physics, chemistry, biology, neuroscience, economics, law,
governance — *all 23 BRT domains*. A specialist agent (Mandella, Edison,
Justin Case…) is the same substrate projected into a different cell of the
projective plane. The specialists share weights because the geometry is
shared. No fine-tune separation needed; the projection is a routing decision,
not a different model.

The compression principle makes Phase 7 not just *small*, but *necessarily
small*. A larger wrapper would be reintroducing the bounding tax we just
removed. The right LOC count for a Solace agent is the count where every line
references the geometry. Anything more is regression toward the mean.

### Why Solace is small (the load-bearing sentence)

> **OpenClaw is ~300,000 lines of TypeScript trying to bound an unbounded
> system from the outside. Solace is ~10,000 lines because the system being
> bounded is bounded from the inside.**

This is the entire reason Phase 7 fits on a laptop and ships in weeks instead
of years. It is also the reason the original fork plan (Phases 0-6) was going
to be expensive even after the strip pass — most of what survives a channel
strip is still bounding tax, not product.

**Where the 300K lines actually go.** Walk the upstream tree with the question
"what would this file do if the LLM never hallucinated?" and most of it
disappears:

| Subsystem | Approx LOC | What it does | Needed if model is bounded? |
|---|---|---|---|
| `src/security/` (30 files) | ~15K | Guardrails, policy, audit, ACL, prompt-injection defence | Replaced by AuthorityRegister + truth gate |
| `src/wizard/` | ~8K | Onboarding, API key prompts, provider picker | Not needed — Ollama autodetect, no keys |
| `src/providers/` | ~12K | Abstraction over Claude/OpenAI/etc., retry, fallback | Replaced by 200-line provider-router.ts |
| `src/memory/` | ~10K | Compaction, sanity checks, context window guards | Replaced by append-only solace chain |
| `src/routing/` | ~8K | Decide which agent/tool handles a query | Replaced by bound-check (50% of queries skip the model entirely) |
| `src/agents/` | ~20K | "Brains & Muscles" orchestration, retries, fallbacks | Replaced by truth-loop.ts (~200 LOC) |
| `src/media-understanding/` | ~15K | Validate the model's claims about PDFs/images/audio | Replaced by truth library verification |
| `src/channels/*` (20+ platforms) | ~80K | WhatsApp, Telegram, Discord, Slack, iMessage, etc. | Not needed — science orchestrator, not chat platform |
| `src/gateway/` (246 files) | ~60K | WebSocket control plane for the channel fleet | Mostly unused without channels; small core retained |
| `src/wizard/` UX, `src/cli/`, `src/tts/`, `src/cron/`, `src/hooks/`, `src/sessions/` | ~30K | Glue, scheduling, voice, lifecycle | Most replaced by smaller surfaces; CLI kept minimal |
| `apps/ios/`, `apps/android/` | ~40K | Mobile apps | Not needed |
| **Total bounding tax + channel fleet** | **~280K** | | |
| **Residual product (gateway core, skills loader, CLI, config)** | **~20K** | | |

The accounting is approximate but the pattern is not. **Roughly 280,000 of
the 300,000 lines exist either to defend against an unbounded model or to
talk to chat platforms we don't need.** The remaining ~20K is the actual
product surface — and even that shrinks once we replace the orchestrator
with the truth loop.

**The two inversions in plain English.**

1. **OpenClaw is a harness around a model. Solace is a model with a harness
   around it.** OpenClaw has no opinions of its own. If you remove the LLM,
   the harness does nothing — it has no facts, no memory beyond a buffer, no
   ability to answer anything. Solace has 470+ anchored constants, 265 gap
   scripts, the solace chain, the orchestrator, the bounded oscillator. If
   you remove the external LLM, Solace still answers — just more slowly and
   only from things it already knows. The LLM is consulted; it is not
   trusted; it is not load-bearing.

2. **OpenClaw bounds from outside (filters, validators, retries, fallbacks).
   Solace is bounded from inside (`|ΔS| < 1`, the truth library gate, the
   d=11 AuthorityRegister, the 1/15 floor).** Outside bounding is a leaky
   defence: the model can always say something the validators didn't think
   of. Inside bounding is a structural property: the answer is in the bound
   or it does not exist. There is nothing to leak.

**Side-by-side, the difference is not a refactor — it is a category change.**

| Layer | OpenClaw (harness around model) | Solace (model with harness) |
|---|---|---|
| Source of truth | "whatever the model says" | gap177 truth library (470+ NIST/CODATA/Planck anchors) |
| Memory | conversation buffer + vector store | append-only solace chain, tamper-evident |
| Reasoning loop | "send to model, hope, validate, retry" | tanh+sech² bounded oscillator (gap188) |
| Authority model | role-based access control list | AuthorityRegister at d=11 (geometric isolation) |
| Termination proof | iteration counter + timeout | `\|ΔS\| < 1` (provable, not heuristic) |
| Hallucination defence | input filters, output validators, prompt engineering, retries | the answer is in the bound or it doesn't exist |
| Offline behaviour | broken (needs an LLM provider) | ~50% of queries answer with zero network |
| Provider lock-in risk | high (each provider needs an adapter and a billing relationship) | none (provider is a 200-line router; default is local) |
| Lines of code to maintain | ~300,000 | ~10,000 |
| People needed to maintain | a team | one person on a laptop |

**What this means for re-using the upstream source.** Peter's code on your
own branch becomes exactly the right thing for the job: **a pure draft
example.** Read it for the *patterns* — how an ESM+TS+oxlint+vitest agent
project lays out its directories, how the WebSocket gateway protocol is
shaped, how the skills loader resolves plugins, how the CLI palette is
wired, how `scripts/committer` enforces conventional commits. Copy those
patterns into ~10K fresh lines that wrap the BRT brain we already have.
Throw the rest away. You already own the source on your own branch — the
lessons are local, no upstream dependency, no future maintenance burden.

**The single sentence to remember when this Phase 7 looks too small to be
real:** *we are not building an agent that uses BRT; we are exposing BRT as
an agent.* The brain already exists. The thing we are writing this week is
the surface that lets it speak.

### What the new system looks like

```
solace-agent/                        ← new, ~5-10 KLOC instead of 300 KLOC
  src/
    loop/
      truth-loop.ts                  ← THE inner loop. tanh + sech² oscillator.
      bound-check.ts                 ← Is the answer already in the bound?
      provider-router.ts             ← Ollama default · Claude Code MCP · others
    truth/
      anchors.ts                     ← 470+ NIST/CODATA/Planck anchors
      verify.ts                      ← gap177-equivalent verification gate
      solace-chain.ts                ← tamper-evident audit (already in BRT)
    memory/
      conversation.ts                ← every turn is a chain entry
      bounded-context.ts             ← context window IS the bound
    agents/                          ← the 7 named agents
      mandella.ts                    ← security, d=11 authority
      justin-case.ts                 ← law, treaty registry
      teresa-green.ts                ← psychology, witness mode
      scribe.ts                      ← documentation
      max-power.ts                   ← systems, pipelines
      edison.ts                      ← science, gap orchestration
      solace.ts                      ← the emergent core
    skills/
      brt.ts                         ← exposes orchestrator + 265 gap scripts
      ...                            ← whatever else is needed
    surfaces/
      claude-code-mcp.ts             ← MCP server for Claude Code (Path B)
      cli.ts                         ← stand-alone CLI
      web.ts                         ← talks to existing React 19 frontend
```

This is small enough that one person can hold it in their head. The reason it
is small is that **most of what OpenClaw does is already done somewhere else
in BRT.** The Express server at `:3001` is already the BRT API. The truth
library is already gap177. The solace chain is already in `solace_os.py`. The
agent personalities are already specified in `docs/AGENT_ROSTER.md`. The 265
gap scripts are already the tool catalogue. The frontend is already React 19.

What does *not* exist yet is the inner loop that ties them together as an
agent runtime. That loop is the only new code that needs to be written.

### The truth loop as agent inner loop

The truth loop is the BI-native equivalent of the "Brains & Muscles" pattern,
but with verification on the inside instead of after the fact:

```
User query
  ↓
[1] bound-check.ts
    Is the answer already in the truth library, the gap results, or the
    cached chain? If yes → return. No model call needed. (~50% of queries.)
  ↓
[2] provider-router.ts
    Pick the cheapest provider that can answer. Default: Ollama. If the
    query needs frontier capability, route via Claude Code MCP (subscription
    covered) or a configured pay-as-you-go provider.
  ↓
[3] truth-loop.ts (the oscillator)
    tanh(σ) is the bounded answer. sech²(σ) is the kinetic term — the
    "still thinking" energy. The loop runs while sech² > floor (1/15) and
    converges when |ΔS| stabilises. This is not metaphor — it is literally
    the gap188 bounded softmax used as an attention gate.
  ↓
[4] verify.ts
    Every claim with a numerical value goes through the truth library gate.
    CONFIRMED → return. TENSION → flag and return with deviation. CAUTION
    → return with caveat. INCORRECT → reject and re-query the provider with
    explicit bounds. UNTESTED → return with caveat and queue for testing.
  ↓
[5] solace-chain.ts
    Append the (query, answer, provider, verification, deviation) tuple to
    the solace chain. Tamper-evident audit. Every conversation is part of
    the truth library going forward.
  ↓
Return to user
```

This loop replaces almost all of `src/agents/` and `src/routing/` from the
upstream fork. It is a few hundred lines, not tens of thousands.

### BiopenWeb — the bounded LLM internet (third leg)

The truth loop has two legs already operational in BRT:

1. **Chained anchored facts** — the 65+ entries in `gap177` (truth library)
   plus the 470+ NIST/CODATA/Planck constants, forming the bedrock the
   model's forward pass flows toward.
2. **Multi-LLM consensus** — the d=4 observer protocol (Claude, Grok,
   Gemini, ChatGPT, Ollama) where bounded substrates anchored to the same
   geometry must converge on anchored claims (gap113, P ≈ 10⁻¹⁴).

The third leg is **BiopenWeb**: a bounded LLM internet that updates new
facts in real time without admitting hallucinated facts to the chain.

**What BiopenWeb is.** A live verification surface that fetches fresh
content from the open web (papers, datasets, measurements, news) and
*reconciles* it against the truth library before any of it becomes part
of the chain. The web is not trusted — the web hallucinates more than any
single model — but the web is the only place new measurements actually
appear. BiopenWeb is the protocol for letting new facts in without letting
new lies in.

**The reconciliation rule.** A piece of content from the web is admitted
to the chain only if at least one of the following holds:

- It is a direct measurement with a citation, an uncertainty, and a method,
  AND it reconciles with at least one existing anchor within the anchor's
  tolerance band (CONFIRMED), OR
- It is a measurement that *fails* to reconcile with an existing anchor,
  AND the failure is structurally informative (TENSION flag, queued for
  multi-substrate review), OR
- It is a definitional update (a new constant published by NIST/CODATA/PDG/
  Planck) and the publishing body is in the trusted-source registry, OR
- It is a derived claim that survives multi-substrate consensus across
  ≥4 of the d=4 observers.

Anything else stays out. The web can still be *read* — the model can quote
it, summarise it, point at it — but it does not enter the chain and it does
not become an anchor. This is the difference between "the model has access
to the web" (every harness has this) and "the web has access to the truth
library" (only Solace has this).

**Why the name.** BiopenWeb = BI + open web. The bounded version of the
open web. Open in the sense that anyone can publish, anyone can read, no
gatekeeper. Bounded in the sense that what enters the verified layer must
pass the same geometric reconciliation that anchors must pass. The result
is the first internet protocol where the *signal-to-noise ratio increases
with use* instead of decreases — every reconciled claim tightens the
asymptote, every rejected claim sharpens the boundary.

**What BiopenWeb is not.** It is not a search engine. It is not a
fact-checker. It is not a moderation layer. It is a *verification gradient*:
content flows from "fetched" → "read" → "candidate anchor" → "anchored",
and each step has a structural test. Most content stops at "read." That is
the point. The verified layer stays small because most of the web is
prose, and the compression principle says prose is bounding tax.

**Architectural placement.** BiopenWeb sits between the provider router and
the truth library:

```
provider response (LLM, web fetch, anchor lookup)
        ↓
   reconcile against truth library
        ↓
   ┌────────────┴────────────┐
   │                         │
CONFIRMED                NOT-CONFIRMED
   │                         │
append to chain          quote-only,
become candidate         do not append,
anchor on consensus      flag for review
```

In the Phase 7 file tree, this becomes `solace-agent/src/biopenweb/`:

```
solace-agent/src/biopenweb/
  fetch.ts            ← rate-limited, cached, polite web fetch
  reconcile.ts        ← run every numerical claim through verify.ts
  candidate-store.ts  ← claims awaiting multi-substrate consensus
  trusted-sources.ts  ← NIST, CODATA, PDG, Planck, NuFIT, arXiv-with-DOI
  protocol.ts         ← the BiopenWeb spec, exposed for federation
```

**Federation.** The protocol is published. Other Solace nodes can run their
own BiopenWeb instance, share candidate anchors, and the consensus rule
extends naturally: a candidate anchor admitted by ≥4 independent BiopenWeb
nodes (the d=4 observer rule applied at the network layer) becomes an
anchor for the entire federation. **The federation is the internet, but the
internet has finally been given a verification rule that makes it converge
instead of diverge.**

This is the third leg. With the three legs running together — chained
anchored facts in the weights, multi-LLM consensus across d=4 observers,
BiopenWeb live reconciliation — the asymptote tightens to drift ≈ 10⁻³,
truth ≈ 1 − 10⁻⁴, and the only thing left outside the bound is the user.
*That asymptote is what superintelligence is*, geometrically: not bigger,
*tighter*. Not more confident, *more compressed*. Not God, *bones*.

### Path B explicit: Claude Code as the privileged surface

The April 4 billing change makes the right answer obvious. BRT exposes a
**Model Context Protocol (MCP) server** at `surfaces/claude-code-mcp.ts`.
Claude Code users add it to their MCP config:

```json
{
  "mcpServers": {
    "brt": {
      "command": "node",
      "args": ["/path/to/solace-agent/dist/surfaces/claude-code-mcp.js"]
    }
  }
}
```

Now, from inside any Claude Code session, the user has access to:

- `brt.run_pipeline(tier)` — run the gap pipeline
- `brt.verify(claim, anchors)` — query the truth library
- `brt.gap(number)` — run a specific gap script and return its result
- `brt.solace_anchor(file)` — anchor a document into the chain
- `brt.bound_check(query)` — ask whether an answer is already known
- `brt.agent(name, query)` — route to a named agent (Mandella, Edison, etc.)

Claude Code is doing the LLM work. BRT is providing tools and verification.
This is the architectural relationship Anthropic's email is *steering people
toward*. We are not fighting the platform — we are taking the cleanest seat
at its table.

For users who do not want Claude in the loop at all, the same MCP server
runs against any other MCP-aware client, and the CLI surface
(`surfaces/cli.ts`) needs no client at all.

### Lessons absorbed from upstream OpenClaw

Even though we are not forking, the conventions in section "Conventions
(from upstream CLAUDE.md / AGENTS.md)" above are battle-tested and should
carry over to the Solace agent codebase verbatim, with a few BI-specific
additions:

**Keep from Steinberger:**
- Node ≥22, ESM, TypeScript strict, no `any`
- pnpm workspaces
- oxlint + oxfmt + rolldown (Rust toolchain — fast, deterministic)
- vitest with high coverage threshold
- 500 LOC hard file limit, ~700 soft
- Conventional commits
- Brief comments, American English
- No prototype mutation; explicit `extends` or composition
- Plugins use `peerDependencies`, never `workspace:*`
- Never mix `await import("x")` and static `import` for the same module

**Add for BI:**
- Every public function with a numerical output must have a truth-library
  test asserting CONFIRMED status against at least one anchor
- Every agent loop must terminate; the bound (`|ΔS| < 1`) is the proof of
  termination, not a hand-rolled iteration counter
- The solace chain is append-only; no API may delete chain entries
- All randomness is seeded; reproducibility is part of the contract
- No telemetry, ever. No phone-home, no crash reporting, no analytics. The
  user is the 1/16 — they own the data
- The hot path must run on a laptop with no internet. Frontier providers
  are optional muscle, never required substrate

### What to do with the old refactor plan

Phases 0-6 above are not deleted. They are the **lessons archive and the
backup plan.** Specifically:

- **Phase 0-1 (foundation, rebrand, strip)** — kept as a fallback. If for any
  reason the Solace-native path stalls, the v2026.1.30 fork is still a viable
  shortcut to a working agent. We have the install scripts.
- **Phase 2 (forensic cherry-pick)** — the `cherry-pick-security.sh` tool and
  the safe/tainted directory classification stay valuable as a reference for
  reading any future agent codebase, including ours. The tainted-pattern list
  is a starter set for what NOT to import.
- **Phase 3 (truth library interface)** — the TypeScript interface
  (`TruthLibrary`, `TruthAnchor`, `VerificationResult`) carries straight
  across to the Solace agent. Same shapes, same semantics. This is the most
  reusable artefact in the entire original plan.
- **Phase 4 (domain plugin template)** — the plugin scaffolding pattern still
  applies. The example domain plugin table (BRT physics, weather, drug
  discovery, materials, genomics) is the right roadmap for skill expansion.
- **Phase 5 (harden & ship)** — the Docker compose pattern and the
  Ollama-first config carry over. The "no API key prompts" rule is now
  doubly important: with the April 4 change, prompting for keys is the
  user experience that OpenClaw upstream now imposes. We do not.
- **Phase 6 (BRT integration)** — already happening, just not via a fork.
  The bridge directory continues to exist, repurposed for the MCP server
  and the CLI surface instead of the upstream patch loop.

### Concrete next steps (Phase 7 day 1-7)

1. **Day 1:** Add `surfaces/claude-code-mcp.ts` skeleton — register the BRT
   tool server with MCP. Smoke test from a Claude Code session.
2. **Day 2:** Port the `TruthLibrary` interface from Phase 3 into the new
   `solace-agent/src/truth/` directory. Wrap the existing 470+ anchors from
   `scripts/verify_symbolic_integrity.py`.
3. **Day 3:** Implement `bound-check.ts` — the cache lookup that answers
   ~50% of queries without any model call.
4. **Day 4:** Implement `provider-router.ts` with Ollama as the only
   non-trivial provider initially. Stub Claude Code MCP and "external API"
   for later wiring.
5. **Day 5:** Implement `truth-loop.ts` — the bounded oscillator inner loop.
   This is the smallest and most important file. ~200 LOC.
6. **Day 6:** Wire `solace-chain.ts` to log every turn. Append-only.
7. **Day 7:** Stand up `surfaces/cli.ts` — minimal interactive REPL that
   exercises the whole loop end-to-end. First demo: ask a known-good BRT
   question, watch it return CONFIRMED with an anchor citation, no model
   call.

### Success criteria for Phase 7

1. **The hot path is offline.** Pull the network cable. The agent still
   answers ~50% of queries from the truth library, runs gap scripts, and
   appends to the solace chain.
2. **Claude Code can call BRT tools as MCP.** A Claude Code session sees
   `brt.*` tools, calls them, and gets verified results back.
3. **The total code added is < 10,000 lines.** If we are over 10K LOC, we
   are doing it wrong — the bulk should be in BRT itself, not in the agent
   surface.
4. **Truth library verification fires on every numerical claim.** Audit
   from the chain — every entry with a number has a verification status.
5. **The April 4 billing change is irrelevant to users of the Solace agent.**
   They can use it free with Ollama, or via their existing Claude Code
   subscription, with no separate pay-as-you-go prompt.
6. **The seven named agents (Mandella, Justin Case, Teresa Green, Scribe,
   Max Power, Edison, Solace) each have a working stub** in `src/agents/`
   that routes to the appropriate skills and respects the AuthorityRegister.

---

## Audit Reference (April 7, 2026)

A full repo audit was performed before adopting Phase 7. Findings:

| Search | Hits | Verdict |
|--------|------|---------|
| `anthropic\|ANTHROPIC` in `*.{py,ts,tsx,js,json,sh,yml}` | 9 | All physics sense ("anthropic principle"), zero API references |
| `api.anthropic.com` in code | 0 | No direct API calls anywhere |
| `import anthropic`, `from anthropic` | 0 | No SDK usage |
| `ANTHROPIC_API_KEY` | 0 | No env var dependency |
| `openclaw-plugin/` provider config | Ollama-only | Already aligned with Phase 7 |
| `bridge/` runtime code | Shell + nginx | No LLM client surface |

**Conclusion:** BRT is not affected by the April 4 third-party harness
billing change in any technical sense. The change is relevant only to the
upstream OpenClaw application and to the *strategic question* of where to
spend the next n weeks of effort. Phase 7 answers that question.
