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

## Troubleshooting

| Symptom | Fix |
|---------|-----|
| `nvidia-smi` not found | Install driver: `sudo apt install nvidia-driver-550` |
| JAX shows `CpuDevice` only | CUDA toolkit missing or version mismatch |
| `CUDA_ERROR_OUT_OF_MEMORY` | Reduce batch size or use `XLA_PYTHON_CLIENT_MEM_FRACTION=0.8` |
| `jax not found` | `pip install "jax[cuda12]"` inside the venv |
| Scripts still slow with JAX | Check `JAX_PLATFORM_NAME` isn't set to `cpu` |
