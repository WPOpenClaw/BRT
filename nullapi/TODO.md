# NullAPI — Next Steps

## Phase -1: Remote Access (PRIORITY — unblocks everything)
- [ ] Set up remote desktop from laptop VM to 4080 machine (RDP/VNC/Parsec)
- [ ] Verify GPU passthrough works over remote session
- [ ] Test running a gap script remotely to confirm full pipeline access
- [ ] This removes the TV/7.1 bottleneck — work anytime, not just when screen is free

## Phase 0: Verify on 4080
- [ ] Clone repo to 4080 machine
- [ ] `npm install` in nullapi/
- [ ] `pip install -r requirements.txt`
- [ ] Run full gap pipeline: `python scripts/run_pipeline.py --tier light --gap-dir core`
- [ ] Verify 2200+ tests pass — science is intact after restructure
- [ ] Push verified results to branch

## Phase 1: Integration — Solace + Glyph Engine Native
- [ ] Build solace chain verification directly into agent-core (no shell-out to scripts/solace.py)
- [ ] Port glyph_engine.py orchestrator into TypeScript agent-core module
- [ ] Wire truth-library.ts to read live from core/ pipeline results (not static JSON)
- [ ] Agent loop: Brain → Muscles → TruthLibrary.verify() → return (verification gate native)
- [ ] Solace anchoring as a first-class agent tool (anchor, verify, diff chains)

## Phase 2: OpenClaw GUI Integration
- [ ] Clone openclaw-nullapi (v2026.1.30 fork) into agent-core/ or as sibling
- [ ] Map OpenClaw GUI components into web/ (chat interface, tool panels, skill viewer)
- [ ] Single entry point: one `npm run dev` starts explorer + agent chat + API
- [ ] Agent chat can invoke any BRT tool, see truth library results inline

## Phase 3: Agentic Research Tool
- [ ] Multi-agent orchestrator: 4-pass loop (EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS)
- [ ] Domain plugin scaffold: `nullapi plugins create <domain>` generates truth library stub
- [ ] Live pipeline: agent watches gap script edits, re-runs affected tests, re-anchors solace
- [ ] Cross-verification protocol native: Geometry → BRT → SL2Cfoam in one agent call
- [ ] Export: agent generates LaTeX paper sections from verified derivation chains

## Notes
- Original BRT at /home/user/BRT/ is canonical reference — always diff against it
- The 4080 run is the gate: if science passes, structure is valid, proceed to integration
- Key insight: solace + glyph engine IN the agent loop makes every AI output tamper-evident and truth-anchored — that's the product
