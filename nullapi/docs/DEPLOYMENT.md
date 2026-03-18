# BRT Local Deployment Guide

Run the full BRT analysis pipeline on your own hardware.

---

## Hardware Requirements

### Tested Configuration

| Component | Spec |
|-----------|------|
| GPU | NVIDIA RTX 4080 Super (16 GB GDDR6X VRAM) |
| CPU | AMD Ryzen 7 7700X (8 cores / 16 threads) |
| RAM | 32 GB DDR5 |
| OS | Ubuntu 25.04 (Plucky Puffin) — server; Ubuntu 24.04 LTS — VMs |

### Minimum Requirements

- **CPU:** 4+ cores (emcee uses parallel walkers)
- **RAM:** 16 GB
- **Disk:** 500 MB for repository + results
- **GPU:** Optional. Any NVIDIA GPU with >= 8 GB VRAM for JAX-accelerated gap5. All scripts fall back to CPU-only execution.

---

## 1. System Setup (Ubuntu)

### 1.1 System packages

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install curl git build-essential python3-pip python3-venv -y
```

### 1.2 NVIDIA driver (if using GPU acceleration)

```bash
sudo apt install nvidia-driver-550 -y
```

### 1.3 CUDA 12.6 (optional, for JAX GPU — Ada Lovelace architecture)

```bash
# Ubuntu 25.04 (Plucky Puffin) — the BRT server
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2504/x86_64/cuda-keyring_1.1-1_all.deb
# Ubuntu 24.04 LTS (Noble Numbat) — for VMs/thin clients with GPU
# wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2404/x86_64/cuda-keyring_1.1-1_all.deb
sudo dpkg -i cuda-keyring_1.1-1_all.deb
sudo apt update
sudo apt install cuda-toolkit-12-6 -y
echo 'export PATH=/usr/local/cuda-12.6/bin:$PATH' >> ~/.bashrc
echo 'export LD_LIBRARY_PATH=/usr/local/cuda-12.6/lib64:$LD_LIBRARY_PATH' >> ~/.bashrc
source ~/.bashrc
```

---

## 2. Python Environment

### 2.1 Create virtual environment

```bash
python3 -m venv ~/brt_env
source ~/brt_env/bin/activate
pip install --upgrade pip
```

### 2.2 Install core dependencies

```bash
pip install -r requirements.txt
```

### 2.3 Install MCMC sampler (required for gap6, gap7)

```bash
pip install emcee>=3.1
```

Without emcee, gap6 falls back to a slower Metropolis-Hastings sampler. gap7 requires emcee and will not run without it.

### 2.4 Install JAX with CUDA (optional, for GPU-accelerated gap5)

```bash
pip install "jax[cuda12_pip]" -f https://storage.googleapis.com/jax-releases/jax_cuda_releases.html
```

JAX accelerates the Mukhanov-Sasaki bounce solver (gap5) from ~45 min to ~12 min. Without JAX, gap5 uses scipy on CPU.

---

## 3. Web App Setup

### 3.1 Install and run

```bash
npm ci
npm run dev
```

The app runs at `http://localhost:3000`.

### 3.2 Full build pipeline

```bash
make all    # install → export JSON → lint → test → build
```

---

## 4. Verify Data Integrity

Before running heavy computations, verify the Pantheon+ data files:

```bash
python scripts/verify_data.py
```

This checks:
- `Pantheon+SH0ES.dat` — 1701 SNe Ia, column structure, MD5 checksum
- `Pantheon+SH0ES_STAT+SYS.cov.gz` — gzip integrity (10 MB compressed, 32 MB uncompressed)
- JSON export files in `web/data/python-results/`

---

## 5. Running the Analysis Pipeline

### 5.1 Tier overview

| Tier | Scripts | Est. time | Dependencies |
|------|---------|-----------|--------------|
| Light | gap1, gap3, gap4, gap9, gap10, gap12 | ~8 min | numpy, scipy |
| Moderate | gap6, gap8 | ~15 min | emcee (optional for gap6) |
| Heavy | gap5, gap7 | ~40–60 min | emcee (required for gap7), JAX (optional for gap5) |

### 5.2 Run via Makefile

```bash
make run-light      # Lightweight tier only
make run-moderate   # Moderate tier only
make run-heavy      # Heavy tier only
make run-all        # All tiers sequentially (~1 hour)
```

Each `make run-*` target verifies data integrity first.

### 5.3 Run specific scripts

```bash
python scripts/run_pipeline.py --gap gap1 gap7
python scripts/run_pipeline.py --tier heavy --skip-verify
```

### 5.4 Output

Results are saved to a timestamped directory:

```
logs/run_YYYY-MM-DD_HHMMSS_{tier}/
  gap1_integral.log
  gap6_emcee.log
  ...
  summary.json          # Per-script status, elapsed time, pass/fail
```

---

## 6. Script Reference

| Script | Gap | Description | Data points | Est. time |
|--------|-----|-------------|-------------|-----------|
| `gap1_integral.py` | 1 | Rapidity integral, Pade [1,1] approximation | — | 30s |
| `gap3_sensitivity.py` | 3 | Curvature-dependent bridging sensitivity | — | 20s |
| `gap4_desi_mcmc.py` | 4 | DESI DR2 BAO constraints | 37 | 1 min |
| `gap5_ms_bounce.py` | 5 | Mukhanov-Sasaki solver through LQC bounce | 280+ modes | 8–45 min |
| `gap6_emcee.py` | 6 | MCMC constraints (CC + DESI + Pantheon+ bins) | 57 | 3–10 min |
| `gap7_pantheon_full.py` | 7 | Full Pantheon+ covariance MCMC | 1617 | 15–25 min |
| `gap8_tov.py` | 8 | TOV neutron star mass-radius curves | 3 EoS × 3 α | 5 min |
| `gap9_sparc.py` | 9 | SPARC galaxy rotation curve fitting | 8 galaxies | 30s |
| `gap10_qcd_phase.py` | 10 | QCD phase transition (HotQCD 2014 lattice) | 16 T-points | 1 min |
| `gap12_atomic_nist.py` | 12 | Atomic ionisation energy model comparison | 118 elements | 1.5 min |

### Memory estimates

| Script | RAM | VRAM (if JAX) |
|--------|-----|---------------|
| gap5 (full, 1000+ modes) | 4 GB | 6–10 GB |
| gap7 (full covariance) | 2–4 GB | — |
| All others | < 1 GB | — |

---

## 7. Reproducing Published Results

```bash
# 1. Verify data
python scripts/verify_data.py

# 2. Run full pipeline (~1 hour)
make run-all

# 3. Regenerate JSON for the web app
make export

# 4. Build production app
make build
```

Results from the run can be committed to the repository:

```bash
# Easiest way — pushes both results and logs:
bash push_results.sh --force-main

# Or manually:
git add -f logs/run_<timestamp>_all/summary.json
git add -f logs/run_<timestamp>_all/*.log
git add public/results/
git commit -m "Add pipeline results from local hardware run"
```

---

## 8. Troubleshooting

**CUDA not found after install:**
```bash
nvidia-smi          # Should show your GPU
nvcc --version      # Should show CUDA 12.6
```
If `nvcc` is not found, check `~/.bashrc` for the PATH/LD_LIBRARY_PATH exports and run `source ~/.bashrc`.

**emcee not installed:**
```
WARNING: emcee not installed. Install with: pip install emcee
```
gap6 will fall back to Metropolis-Hastings (slower, fewer samples). gap7 will exit with an error.

**Covariance file issues:**
gap7 auto-decompresses `Pantheon+SH0ES_STAT+SYS.cov.gz` on first run. The uncompressed `.cov` file (~32 MB) is in `.gitignore` and will persist locally for subsequent runs.

**Matplotlib display errors on headless server:**
The pipeline runner sets `MPLBACKEND=Agg` automatically. If running scripts manually:
```bash
export MPLBACKEND=Agg
python gap5_ms_bounce.py
```
