# NullAPI Refactor Plan

**Fork base:** OpenClaw v2026.1.30 (MIT, pre-OpenAI acquisition)
**Target:** nullapi.ai — local-first agentic science orchestrator
**Method:** Phased refactor using Steinberger's own conventions + forensic cherry-pick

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
