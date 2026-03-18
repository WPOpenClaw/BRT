# Release Integrity: Dev vs Deploy Chain Architecture

> **Status:** Architecture specification
> **Date:** 2026-03-08
> **Depends on:** `SOLACE_FORMAT.md` (format spec), `SOLACE_INJECTION_DEFENCE.md` (attack model)
> **Target:** WpOpenClaw deployed instances, Ollama wrapper, any LLM-serving release

---

## 1. The Two Environments

BRT operates in two fundamentally different integrity regimes.
Each has its own verification model, and they do not overlap.

```
┌──────────────────────────────────┐  ┌──────────────────────────────────┐
│         DEVELOPMENT              │  │          DEPLOYMENT              │
│                                  │  │                                  │
│  Git handles integrity:          │  │  .solace chain handles integrity:│
│  - commit hashes                 │  │  - every file in the build       │
│  - diffs / blame                 │  │  - SHA256 per file               │
│  - PR reviews                    │  │  - PREV_HASH chain linkage       │
│  - branch protection             │  │  - Merkle root in manifest       │
│  - CI checks                     │  │                                  │
│                                  │  │  Edit one line of source →       │
│  .solace used selectively:       │  │  chain breaks →                  │
│  - SOURCE_OF_TRUTH anchor        │  │  LLM refuses unverified context  │
│  - master results chain          │  │                                  │
│  - key derivation scripts        │  │  Git is not present.             │
│  NOT every file.                 │  │  The chain IS the integrity.     │
│                                  │  │                                  │
└──────────────────────────────────┘  └──────────────────────────────────┘
```

### Why the distinction matters

In dev, chaining every file would be pure friction. Git already tracks
every byte. The selective .solace anchoring in dev serves a different
purpose: it anchors *physics constants* and *derivation chains* so the
LLM's representation space has fixed reference points. It's about
geometric anchoring, not filesystem integrity.

In deploy, git doesn't exist. The installed release is a flat directory
of files. Without the chain, anyone (or any process) could modify source
files, inject payloads into prompt templates, or swap result JSON — and
the serving LLM would never know. The chain makes the release infallible:
every file is hashed, every hash is linked, and the LLM verifies the
chain before loading context.

---

## 2. Build-Time Chain Generation

When a release is built (e.g., for deployment to a system running
Ollama, LM Studio, or any local LLM), the build script generates a
full-coverage .solace chain.

### Build pipeline

```
Source (git repo)
    │
    ▼
npm run build              ← standard Vite production build
python scripts/run_pipeline.py --tier light --verify
python scripts/export_results.py
    │
    ▼
python scripts/build_release_chain.py   ← NEW: chains every file
    │
    ├── Walks the dist/ directory (frontend build output)
    ├── Walks public/results/ (pipeline JSON outputs)
    ├── Walks server/ (API server source)
    ├── Walks scripts/ (Python pipeline)
    ├── Hashes each file (SHA256)
    ├── Links blocks sequentially (PREV_HASH)
    ├── Computes Merkle root over all file hashes
    ├── Writes release.solace (full chain)
    └── Writes release.manifest.json (Merkle root + file list)
    │
    ▼
Release artifact:
    dist/                    ← frontend
    public/results/          ← pipeline outputs
    server/                  ← API
    scripts/                 ← pipeline
    release.solace           ← full chain (every file)
    release.manifest.json    ← Merkle root + metadata
```

### Pseudocode: build_release_chain.py

```python
#!/usr/bin/env python3
"""Build a full-coverage .solace chain for a release artifact."""
import hashlib
import os
import sys
sys.path.insert(0, '.')
from scripts.solace import SolaceChain

RELEASE_DIRS = ['dist', 'public/results', 'server', 'scripts']
RELEASE_FILES = ['package.json', 'vitest.config.ts']  # explicit root files

def hash_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def collect_files() -> list[tuple[str, str]]:
    """Collect all files to chain, sorted for deterministic ordering."""
    files = []
    for d in RELEASE_DIRS:
        if not os.path.isdir(d):
            continue
        for root, _, filenames in os.walk(d):
            for fname in filenames:
                path = os.path.join(root, fname)
                files.append((path, hash_file(path)))
    for f in RELEASE_FILES:
        if os.path.isfile(f):
            files.append((f, hash_file(f)))
    files.sort(key=lambda x: x[0])
    return files

def build_merkle_root(hashes: list[str]) -> str:
    """Compute SHA256 Merkle root over file hashes."""
    if not hashes:
        return hashlib.sha256(b'').hexdigest()
    layer = [bytes.fromhex(h) for h in hashes]
    while len(layer) > 1:
        next_layer = []
        for i in range(0, len(layer), 2):
            left = layer[i]
            right = layer[i + 1] if i + 1 < len(layer) else left
            next_layer.append(hashlib.sha256(left + right).digest())
        layer = next_layer
    return layer[0].hex()

def main():
    files = collect_files()
    chain = SolaceChain(chain_prefix='BRT-RELEASE')

    for path, content_hash in files:
        chain.add(f'{path}.anchor', {
            'EVENT': 'RELEASE_FILE_ANCHOR',
            'FILE': path,
            'CONTENT_HASH': content_hash,
            'STATUS': 'CHAINED',
        })

    merkle_root = build_merkle_root([h for _, h in files])

    # Final block: the manifest
    chain.add('release.manifest.anchor', {
        'EVENT': 'RELEASE_MANIFEST',
        'FILE_COUNT': str(len(files)),
        'MERKLE_ROOT': merkle_root,
        'STATUS': 'SEALED',
    })

    chain.save('release.solace')

    # Also write machine-readable manifest
    import json
    manifest = {
        'merkle_root': merkle_root,
        'file_count': len(files),
        'files': [{'path': p, 'sha256': h} for p, h in files],
    }
    with open('release.manifest.json', 'w') as f:
        json.dump(manifest, f, indent=2)

    print(f'Release chain: {len(files)} files, Merkle root: {merkle_root[:16]}...')

if __name__ == '__main__':
    main()
```

---

## 3. Runtime Verification (Deployed Instance)

When the release is installed on a target system (e.g., your 4080
running Ollama + WpOpenClaw), the LLM wrapper verifies the chain
before serving any request.

### Verification flow

```
LLM wrapper starts (Ollama, LM Studio, WpOpenClaw agent)
    │
    ▼
Load release.solace
    │
    ├── Verify chain integrity (every PREV_HASH links correctly)
    ├── Verify each file hash (recompute SHA256, compare to chain)
    ├── Verify Merkle root (recompute from file hashes, compare to manifest)
    │
    ├── ALL PASS → serve normally, inject verified context
    │
    └── ANY FAIL → refuse to load context from modified files
                    log which file(s) failed
                    serve with WARNING: "unverified release"
```

### What this prevents

| Attack | Without chain | With chain |
|--------|--------------|------------|
| Edit a Python script | Undetected | File hash mismatch → chain break |
| Swap a result JSON | Undetected | File hash mismatch → chain break |
| Inject a new file | Undetected | File not in chain → not loaded as verified |
| Remove a file | Undetected | File missing → chain references nonexistent file |
| Modify prompt template | Undetected | Template hash mismatch → chain break |
| Replace release.solace | New chain has wrong Merkle root vs manifest |

### The key property

**You cannot edit the source code of a deployed release without
breaking the chain.** This is not a security feature that can be
bypassed with privilege escalation or configuration changes. The
chain is structural: the hashes are computed from file content.
Change the content, the hash changes, the chain breaks. There is
no key to rotate, no permission to grant, no flag to set.

---

## 4. Technology Stack by Environment

### Development Environment

| Layer | Technology | Integrity mechanism |
|-------|-----------|-------------------|
| **Version control** | Git | Commit hashes, diffs, blame |
| **CI** | `verify_symbolic_integrity.py` | Core identity, M* bracket, status consistency |
| **Selective anchoring** | `.solace` (master chain, SOT anchor) | Physics constants, derivation chains |
| **Tests** | Vitest (153 tests) | Calculation engine, component smoke tests |
| **Type safety** | TypeScript 5.8 (`tsc --noEmit`) | Compile-time type verification |

### Build / Pipeline

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend build** | Vite 6 | Production bundle (dist/) |
| **Pipeline** | Python 3.10+ (numpy, scipy, emcee) | Gap analysis scripts |
| **Export** | `scripts/export_results.py` | Python results → JSON |
| **Chain generation** | `scripts/build_release_chain.py` | Full-coverage .solace chain |
| **Merkle root** | SHA256 binary tree | O(log n) proof of any single file |

### Deployed Instance

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **LLM runtime** | Ollama / LM Studio / WpOpenClaw | Serves the model |
| **Chain verification** | `release.solace` + `release.manifest.json` | Every file verified at startup |
| **Context injection** | `SolaceEnvironment` (PHP or Python) | Only verified context reaches LLM |
| **Audit trail** | Interaction chain (query/response hashes) | Post-deployment drift detection |
| **Zero-port** | No outbound network from verification layer | Air gap: local filesystem only |

### Frontend Tech Stack (all environments)

| Component | Technology |
|-----------|-----------|
| Build tool | Vite 6 |
| Language | TypeScript 5.8 |
| Framework | React 19 |
| Styling | Tailwind CSS v4 |
| UI components | Radix UI + shadcn/ui |
| Charts | Recharts |
| 3D graphics | Three.js + React Three Fiber + Drei |
| Math rendering | KaTeX + react-katex |
| Data processing | PapaParse, FFT.js |
| Animation | Motion |
| Icons | Lucide React |

### Backend Tech Stack (optional, for API server)

| Component | Technology |
|-----------|-----------|
| Server | Express.js |
| Database | SQLite (better-sqlite3) |
| Runtime | Node.js 20+ |

### Python Pipeline

| Component | Technology |
|-----------|-----------|
| Core | Python 3.10+, numpy 2.x, scipy 1.x |
| MCMC | emcee |
| Precision | mpmath (128-bit for bounce regime) |
| Acceleration | JAX + CUDA (optional, for gap5) |
| JIT | numba (optional) |

### Hardware (tested configuration)

| Component | Spec |
|-----------|------|
| GPU | NVIDIA RTX 4080 Super (16 GB GDDR6X) |
| CPU | AMD Ryzen 7 7700X (8c/16t) |
| RAM | 32 GB DDR5 |
| OS | Ubuntu 24.04 LTS |

---

## 5. Document Map

This document is the **authoritative reference** for integrity
architecture and technology stack. Other documents focus on their
specific concerns:

| Document | Focus | References this doc for |
|----------|-------|----------------------|
| `SOLACE_FORMAT.md` | .solace file format specification | — (format-level, not deployment-level) |
| `SOLACE_INJECTION_DEFENCE.md` | Prompt injection attack model + defence architecture | Deployment model (§3-4 here) |
| `WPOPENCLAW_BRT_PLUGIN.md` | WordPress plugin pseudocode | Tech stack, verification flow |
| `DEPLOYMENT.md` | Local development setup (hardware, packages) | Hardware section (§4 here) |
| `API_ARCHITECTURE.md` | Frontend architecture + data provenance | Frontend tech stack (§4 here) |
| `README.md` | Project overview | Tech stack summary (§4 here) |
| `SOURCE_OF_TRUTH.md` | Physics equations + parameters | Anchored in dev via .solace; chained in deploy |

---

## 6. Migration Path

### Phase 1: Build script (current priority)
- [ ] Implement `scripts/build_release_chain.py` (pseudocode in §2)
- [ ] Add `make release` target to Makefile
- [ ] Test on 4080: full pipeline → build → chain → verify round-trip

### Phase 2: Runtime verifier
- [ ] Python verifier: load `release.solace`, verify all files, report
- [ ] PHP verifier: port to WpOpenClaw plugin (`SolaceEnvironment::verify_release()`)
- [ ] Startup gate: LLM wrapper refuses unverified context

### Phase 3: Cross-reference cleanup
- [ ] Remove duplicated tech stack table from `README.md` (link here)
- [ ] Remove duplicated tech stack from `API_ARCHITECTURE.md` §7 (link here)
- [ ] Add "see RELEASE_INTEGRITY.md §3" to `SOLACE_INJECTION_DEFENCE.md` §6
- [ ] Add "see RELEASE_INTEGRITY.md §4" to `DEPLOYMENT.md` header

### Phase 4: Ollama integration
- [ ] Modelfile wrapper that runs chain verification before loading
- [ ] `.solace` context injection via system prompt
- [ ] Audit chain for all interactions
