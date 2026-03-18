# HARDWARE.md — BRT System Requirements & GPU Acceleration

## Tested Configuration

| Component | Spec |
|-----------|------|
| GPU | NVIDIA RTX 4080 Super (16 GB GDDR6X VRAM) |
| CPU | AMD Ryzen 7 7700X (8 cores / 16 threads) |
| RAM | 32 GB DDR5 |
| OS | Ubuntu 25.04 (Plucky Puffin) — server; Ubuntu 24.04 LTS — VMs |

## Minimum Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| CPU | 4 cores | 8+ cores / 16 threads |
| RAM | 16 GB | 32 GB |
| Disk | 500 MB | 2 GB (results accumulate) |
| GPU | None (CPU fallback) | NVIDIA with 8+ GB VRAM |
| OS | Ubuntu 20.04+ | Ubuntu 25.04 (server) / 24.04 LTS (VMs) |

## Estimated Pipeline Run Times

### CPU only (no GPU)

| Script | Tier | VM (4-core) | Desktop (8-core) |
|--------|------|-------------|-------------------|
| gap1_integral.py | light | ~1s | ~0.5s |
| gap3_sensitivity.py | light | ~0.5s | ~0.1s |
| gap4_desi_mcmc.py | light | ~1s | ~0.3s |
| gap9_sparc.py | light | ~1s | ~0.3s |
| gap10_qcd_phase.py | light | ~2s | ~1s |
| gap12_atomic_nist.py | light | ~3s | ~1.5s |
| gap13_zgrav_predictions.py | light | ~1s | ~0.3s |
| gap6_emcee.py | moderate | ~10 min | ~5 min |
| gap8_tov.py | moderate | ~15 min | ~8 min |
| gap14_eprl_booster.py | moderate | ~10 min | ~5 min |
| gap15_gft_kernel.py | moderate | ~15 min | ~8 min |
| gap16_full_vertex.py | moderate | ~10 min | ~5 min |
| gap5_ms_bounce.py | heavy | ~90 min | ~45 min |
| gap7_pantheon_full.py | heavy | ~50 min | ~25 min |

### With JAX + NVIDIA GPU

| Script | CPU time | GPU time | Speedup | What's accelerated |
|--------|----------|----------|---------|--------------------|
| gap5_ms_bounce.py | ~45 min | ~8-12 min | ~4x | ODE batch (vmap solve), pump term eval |
| gap7_pantheon_full.py | ~25 min | ~5-8 min | ~3-5x | Distance integrals, chi2 vectorised |
| gap6_emcee.py | ~5 min | ~1-2 min | ~3x | Likelihood vectorised |

Other scripts are too fast to benefit from GPU overhead.

## GPU Setup (NVIDIA + JAX)

### 1. Check your GPU

```bash
nvidia-smi
# Look for: Driver Version, CUDA Version, GPU memory
```

### 2. Install CUDA toolkit (if not present)

```bash
# Ubuntu 25.04 (Plucky Puffin) — the BRT server
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2504/x86_64/cuda-keyring_1.1-1_all.deb
# Ubuntu 24.04 LTS (Noble Numbat) — for VMs/thin clients with GPU
# wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2404/x86_64/cuda-keyring_1.1-1_all.deb
sudo dpkg -i cuda-keyring_1.1-1_all.deb
sudo apt update
sudo apt install cuda-toolkit-12-6 -y

# Add to PATH
echo 'export PATH=/usr/local/cuda/bin:$PATH' >> ~/BRT/env.sh
echo 'export LD_LIBRARY_PATH=/usr/local/cuda/lib64:${LD_LIBRARY_PATH:-}' >> ~/BRT/env.sh
source ~/BRT/env.sh

# Verify
nvcc --version
```

### 3. Install JAX with CUDA support

```bash
source ~/BRT/.venv/bin/activate
pip install "jax[cuda12]"

# Verify GPU detection
python -c "import jax; print(jax.devices())"
# Should show: [CudaDevice(id=0)]
```

### 4. Run with GPU acceleration

Scripts auto-detect JAX. No flags needed:

```bash
python gap5_ms_bounce.py    # Will print "Using JAX GPU" if available
python gap7_pantheon_full.py
```

To force CPU even when JAX is available:

```bash
JAX_PLATFORM_NAME=cpu python gap5_ms_bounce.py
```

## Troubleshooting (GPU / JAX)

| Symptom | Fix |
|---------|-----|
| `nvidia-smi` not found | Install driver: `sudo apt install nvidia-driver-550` |
| JAX shows `CpuDevice` only | CUDA toolkit missing or version mismatch |
| `CUDA_ERROR_OUT_OF_MEMORY` | Reduce batch size or use `XLA_PYTHON_CLIENT_MEM_FRACTION=0.8` |
| `jax not found` | `pip install "jax[cuda12]"` inside the venv |
| Scripts still slow with JAX | Check `JAX_PLATFORM_NAME` isn't set to `cpu` |

---

## Local LLM Setup (Ollama)

Ollama runs local LLMs on the GPU. NullAPI (https://github.com/WPOpenClaw/nullapi)
and the BRT plugin auto-discover models via the Ollama REST API.

### 1. Install Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh

# Start the service
ollama serve &

# Or enable as systemd service (persists across reboots)
sudo systemctl enable ollama
sudo systemctl start ollama
```

### 2. Verify

```bash
ollama list                                    # Show installed models
curl -s http://localhost:11434/api/tags | python3 -m json.tool  # API check
```

### 3. Environment variables

```bash
# Add to ~/BRT/env.sh or ~/.bashrc
export OLLAMA_HOST=http://localhost:11434   # Default — change for remote Ollama
export OLLAMA_MODEL=llama3.1               # Default model for BRT substrate tests
```

These are read by `scripts/ollama_substrate.py`, `scripts/ollama_absorb.py`,
and the BRT Express API (`server/api.ts` Ollama proxy at `/api/ollama/*`).

---

## VRAM Budget — RTX 4080 Super (16 GB)

Ollama runtime overhead is ~1-2 GB. Practical max for a single model: ~14 GB usable.

| Model | Params | Quant | VRAM | Use Case |
|-------|--------|-------|------|----------|
| Llama 3.1 8B | 8B | Q4_K_M | ~5 GB | BRT substrate verification (default) |
| Llama 3.1 8B | 8B | Q8_0 | ~9 GB | Higher accuracy substrate tests |
| Mistral 7B | 7B | Q4_K_M | ~5 GB | Fast reasoning, code tasks |
| DeepSeek-R1 8B | 8B | Q4_K_M | ~5 GB | Reasoning-heavy agent tasks |
| Qwen 2.5 14B | 14B | Q4_K_M | ~9 GB | Best quality that fits in 16 GB |
| Phi-3 14B | 14B | Q4_K_M | ~9 GB | Strong at math/science |
| Gemma 2 27B | 27B | Q4_K_M | ~16 GB | Tight fit, minimal headroom |
| Llama 3.1 70B | 70B | Q4_K_M | ~40 GB | Does NOT fit — CPU offload only |

### Pull recommended models

```bash
ollama pull llama3.1          # 8B default — substrate verification
ollama pull qwen2.5:14b       # 14B — orchestrator brain (best quality for 16 GB)
ollama pull mistral           # 7B — fast alternative
ollama pull deepseek-r1:8b    # 8B — reasoning tasks

# Verify
ollama list
```

### Concurrent loading

- Two 8B models fit simultaneously (~10 GB total)
- One 14B model fills VRAM — other models unloaded automatically
- Ollama handles load/unload on demand — no manual VRAM management needed

---

## Recommended Model Stack for NullAPI

NullAPI uses OpenClaw's "Brains & Muscles" model:

| Role | Model | VRAM | Why |
|------|-------|------|-----|
| **Brain** (orchestrator) | Qwen 2.5 14B Q4_K_M | ~9 GB | Best reasoning quality that fits in 16 GB |
| **Muscle** (substrate verification) | Llama 3.1 8B Q4_K_M | ~5 GB | Fast, default `OLLAMA_MODEL`, proven on BRT |
| **Alternative brain** | Phi-3 14B Q4_K_M | ~9 GB | Strong math/science reasoning |
| **Alternative muscle** | Mistral 7B Q4_K_M | ~5 GB | Faster inference than Llama |

NullAPI auto-discovers all pulled models via `localhost:11434/api/tags` when
`autodetect: true` is set in `openclaw.config.json`. No manual model
registration needed.

BRT substrate verification uses temperature 0.1 and 2048 max tokens for
reproducibility (configured in `scripts/ollama_substrate.py`).

---

## LM Studio (Alternative Backend)

LM Studio provides a GUI for downloading and running GGUF models from
HuggingFace. It exposes an OpenAI-compatible API.

### Setup

1. Download LM Studio from https://lmstudio.ai
2. Load a GGUF model (same VRAM budget as above applies)
3. Start the local server (default: `localhost:1234`)

### Use with BRT

```bash
# Point BRT's Ollama integration at LM Studio's API
export OLLAMA_HOST=http://localhost:1234
```

LM Studio's OpenAI-compatible endpoint works for generation, but model
listing differs from Ollama's `/api/tags` format. NullAPI's `autodetect: true`
expects Ollama API format — when using LM Studio, set the model explicitly:

```bash
export OLLAMA_MODEL=your-model-name
```

### When to use LM Studio vs Ollama

| Feature | Ollama | LM Studio |
|---------|--------|-----------|
| CLI-first | Yes | No (GUI) |
| Headless server | Yes | Partial |
| NullAPI autodetect | Native | Requires manual config |
| Model discovery | `ollama pull` | HuggingFace browse + download |
| GGUF support | Yes (via Modelfile) | Yes (native) |
| Quantization choice | Via model tag (e.g. `:q4_K_M`) | Per-download selection |

For the NullAPI/BRT stack, **Ollama is recommended** — it runs headless,
integrates natively, and auto-discovers models.

---

## Shared VRAM: BRT Pipeline + LLM

JAX (BRT pipeline GPU acceleration) and Ollama (LLM inference) share the
RTX 4080 Super's 16 GB VRAM.

| BRT Script Tier | JAX VRAM | Safe to run with LLM? |
|-----------------|----------|-----------------------|
| Light (gap1-13) | <100 MB | Yes — any model |
| Moderate (gap6, 8, 14-16) | ~1-2 GB | Yes — 8B models safe, 14B may OOM |
| Heavy (gap5, gap7) | ~4-8 GB | No — unload LLM first |

### Avoid OOM

```bash
# Option 1: Unload the LLM before heavy BRT GPU runs
ollama stop llama3.1
python gap5_ms_bounce.py

# Option 2: Force BRT to CPU, keep LLM on GPU
JAX_PLATFORM_NAME=cpu python gap5_ms_bounce.py
```

---

## Troubleshooting (LLM / Ollama)

| Symptom | Fix |
|---------|-----|
| `ollama` command not found | Install: `curl -fsSL https://ollama.com/install.sh \| sh` |
| No models listed | `ollama pull llama3.1` |
| OOM during generation | Use smaller quant (Q4_K_M) or smaller model |
| BRT GPU + Ollama OOM | `ollama stop <model>` before heavy GPU scripts |
| LM Studio not detected | Set `OLLAMA_HOST=http://localhost:1234` and `OLLAMA_MODEL` explicitly |
| Slow generation | Check `nvidia-smi` — model may have fallen back to CPU |
| Model loads but no response | Increase timeout: generation can take 30-120s on first load |
