# BRT Three-System Bridge Architecture

Three independent systems on one machine, connected by config — not by coupling.

```
┌─────────────────────────────────────────────────────┐
│                   4080 Machine                       │
│                                                      │
│  ┌──────────┐    ┌──────────────┐    ┌───────────┐  │
│  │ OpenClaw │◄──►│     BRT      │◄──►│WPOpenClaw │  │
│  │ Gateway  │    │  Express API │    │ WordPress │  │
│  │ :18789   │    │   :3001      │    │  :8080    │  │
│  │          │    │  React :3000 │    │           │  │
│  │ Skills:  │    │              │    │ Plugins:  │  │
│  │ - brt    │    │ 79 gap.py    │    │ - emerge  │  │
│  │          │    │ solace chain │    │ - math    │  │
│  │          │    │ SSE stream   │    │ - jupyter │  │
│  └────┬─────┘    └──────────────┘    └─────┬─────┘  │
│       │                                     │        │
│       └──────────┐              ┌───────────┘        │
│                  ▼              ▼                     │
│              ┌──────────────────────┐                │
│              │       Ollama         │                │
│              │    (GPU: 4080)       │                │
│              │ Llama/Mistral/Gemma  │                │
│              │  = substrate #10     │                │
│              └──────────────────────┘                │
└─────────────────────────────────────────────────────┘
```

## Systems

### BRT — Computation Engine
- **Express API** on `:3001` — verification, results, external data proxies
- **React 19 frontend** on `:3000` — 25 interactive tabs
- **79 Python scripts** — self-contained gap analysis pipeline
- **Solace chains** — tamper-evident result anchoring (SHA256 + chain linkage)

### OpenClaw — AI Orchestrator
- **Gateway** on `ws://127.0.0.1:18789` — single control plane
- **Multi-provider** — Claude, Ollama, OpenAI, Gemini, Grok, Mistral
- **Plugin system** — BRT registers tools via `openclaw-plugin/`
- **File-based memory** — MEMORY.md, daily logs, vector search

### WPOpenClaw — Research Dashboard
- **WordPress** on `:8080` — research-oriented dark UI
- **Ollama** on `:11434` — local GPU inference
- **JupyterLab** — notebook execution (can run BRT gap scripts)
- **Math agents** — can call BRT API for verification

## Port Assignments

| Port  | System         | Protocol |
|-------|---------------|----------|
| 3000  | BRT Frontend   | HTTP     |
| 3001  | BRT API        | HTTP     |
| 8080  | WPOpenClaw     | HTTP     |
| 11434 | Ollama         | HTTP     |
| 18789 | OpenClaw       | WebSocket|

## API Endpoints (BRT)

### Health & Verification
- `GET /api/health` — status check
- `POST /api/verify` — solace block/chain verification
- `GET /api/verify/anchor/:file` — file anchor check
- `GET /api/verify/author` — author identity verification

### Pipeline Results
- `GET /api/results` — list all results
- `GET /api/results/:name` — fetch specific result
- `GET /api/results/stream` — SSE live updates

### Ollama Bridge
- `GET /api/ollama/status` — Ollama connectivity + model list
- `POST /api/ollama/generate` — proxy to Ollama generate API

### External Data (24h cached)
- `GET /api/sparc/galaxy/:name` — SPARC rotation curves
- `GET /api/nist/levels/:element` — NIST atomic spectra
- `GET /api/hepdata/:inspireId` — HEPData measurements
- `GET /api/planck/params` — Planck 2018 parameters
- `GET /api/arxiv?id=...` or `?search=...` — arXiv metadata

## Setup

### Quick Start
```bash
# On the 4080 machine:
cd ~/BRT
bash bridge/install-bridge.sh    # Detects systems, writes config, registers plugin
bash bridge/bridge-status.sh     # Verify all systems
```

### Manual Setup
```bash
# 1. Each system's own installer
cd ~/BRT && ./installer.sh --auto
curl -fsSL https://openclaw.ai/install.sh | bash
curl -fsSL https://raw.githubusercontent.com/WPOpenClaw/WPOpenClaw/main/install.sh | bash

# 2. Bridge config
bash bridge/install-bridge.sh

# 3. Start BRT
cd ~/BRT && npm run dev:full     # API + frontend

# 4. Register OpenClaw plugin
openclaw plugins install -l ~/BRT/openclaw-plugin

# 5. Pull Ollama model for substrate #10
ollama pull llama3.1
```

### Ollama Substrate Testing
```bash
# Single model
python scripts/ollama_substrate.py --model llama3.1

# Multiple models with solace chaining
python scripts/ollama_absorb.py --model llama3.1 --model mistral

# All available models
python scripts/ollama_absorb.py --all
```

## Security

- **API key auth**: Set `BRT_API_KEY` in `bridge/.env.bridge` to require bearer tokens
- **Network isolation**: All traffic is localhost — no external exposure by default
- **CORS**: BRT API allows `*` for local dev; restrict `Access-Control-Allow-Origin` for production
- **Solace verification**: Stateless tamper detection — any system with SHA256 can verify

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `bridge-status.sh` shows BRT DOWN | Start API: `cd ~/BRT && npm run server` |
| OpenClaw can't find BRT tools | Re-register: `openclaw plugins install -l ~/BRT/openclaw-plugin` |
| Ollama substrate fails | Check: `curl http://localhost:11434/api/tags` |
| WPOpenClaw can't reach BRT | Add proxy config: copy `bridge/wpopenclaw-proxy.conf` to gateway |
| Pipeline results stale | Re-export: `python scripts/export_results.py` |
