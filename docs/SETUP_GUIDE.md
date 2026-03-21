# BRT Setup Guide

Complete setup and installation guide. See [README](../README.md) for overview.

## Getting Started

### Fresh Ubuntu Install (Full Automated Setup)

If you are starting from a **clean Ubuntu system** (22.04, 24.04, or 25.04) with nothing pre-installed, use the one-command installer. It handles everything: system packages, DNS, git, Python 3.10+, Node.js 20, Julia 1.11.5, JupyterLab, sl2cfoam-next, and all project dependencies.

```bash
# Download and run the installer (requires sudo)
curl -fsSL https://raw.githubusercontent.com/WPOpenClaw/BRT/main/installer.sh -o installer.sh
chmod +x installer.sh
./installer.sh
```

The installer will:
1. Install all system packages (git, curl, build tools, math libraries)
2. Fix DNS resolution if broken
3. Clone the BRT repository into `~/BRT`
4. Install Python 3.10+ (system or via deadsnakes PPA) and create a virtual environment
5. Install Node.js 20 (via nvm)
6. Install Julia 1.11.5
7. Install all Python and JS dependencies (including JupyterLab)
8. Build sl2cfoam-next (for gap16 quantum gravity calculations)
9. Configure environment variables and shell integration

**Installer options:**

| Flag | Behaviour |
|------|-----------|
| `--fast` | Only build components that are missing (default) |
| `--full` | Wipe builds and rebuild everything from scratch |
| `--auto` | Non-interactive mode — skip all confirmation prompts (for CI) |
| `--gpu` | Force CUDA.jl installation for NVIDIA GPU (e.g. RTX 4080) |
| `--uninstall` | Remove all installed components (Julia, sl2cfoam, venv, CUDA artifacts) |

After installation, open a new terminal (or `source ~/BRT/env.sh`) and run the tiers in order:

```bash
cd ~/BRT
source .venv/bin/activate

# Step 1: Verify integrity (<1s sanity check)
python scripts/verify_symbolic_integrity.py

# Step 2: Light tier — validates the full derivation chain (1156+ tests)
python scripts/run_pipeline.py --tier light       # 119 scripts, ~40 min, no GPU

# Step 3: All tier — adds GPU-accelerated MCMC (gap7 gets 3-5x on NVIDIA)
pip install "jax[cuda12]"                          # unlocks GPU for gap7
python scripts/run_pipeline.py --tier all --cuda   # 128 scripts, ~90 min with GPU

# Step 4: sl2cfoam — Julia + C library vertex amplitudes (separate stack)
bash run_sl2cfoam_setup.sh                         # ~30 min install + 15-45 min compute

# Step 5: Export results and launch
python scripts/export_results.py
npm run dev                                        # Web app at localhost:3000
```

Or use the convenience script:

```bash
bash run_brt.sh             # Run the full science pipeline in priority order
bash push_results.sh --force-main   # Push results to GitHub
npm run dev                 # Start the web app
```

**`run_brt.sh` options:**

| Flag | What it runs | Estimated time |
|------|-------------|----------------|
| `--light` | Light tier + export | ~12 min |
| *(default)* | Light + moderate + export | ~55 min |
| `--heavy` | All tiers including heavy | ~150 min |
| `--verify` | Add verification pass | +15 min |
| `--all` | Heavy + verify (full run) | ~165 min |

Scripts run in priority order: core derived results first, then observational constraints, discovery engine (Fe/C/Si scanner), remaining light, moderate, heavy. Results export to `public/results/` and `src/data/python-results/`.

**`push_results.sh` options:**

| Flag | Behaviour |
|------|-----------|
| *(default)* | Push to a `results/<timestamp>` branch |
| `--force-main` | Commit and push directly to main |
| `--to-main` | Push branch then merge into main |

Full log is written to `~/BRT_install.log` for troubleshooting.

### Quick Start (existing dev environment)

**Requires:** Node.js 20+ and npm 10+ (`nvm use` will pick up the `.nvmrc` if you use nvm).

```bash
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
npm install
npm run dev
```

The app runs at `http://localhost:3000`. This starts the **frontend only** — all 31 tabs work with bundled fallback data.

### Run with the API server (recommended)

For live external data (SPARC, NIST, JWST, NICER) and real-time pipeline updates:

```bash
npm run dev:full
```

This starts both the Vite dev server (port 3000) and the Express API server (port 3001).

### Build for production

```bash
npm run build
npm run preview
```

### Compile the LaTeX paper

```bash
cd paper
make            # builds all 4 papers
# or individually:
pdflatex bounded_resonance_theory.tex
pdflatex bounded_resonance_theory.tex
```

(Run twice for cross-references and table of contents.)

## Remote Desktop Setup (Running BRT from Another Machine)

If your BRT server is connected to a shared display (e.g. a TV) and you want to run the science pipeline remotely from a laptop or VM on the same network, here's how to set up remote desktop access using **Remmina** (RDP).

### Recommended Architecture

| Role | OS | Why |
|------|----|-----|
| **Server** (BRT runs here) | Ubuntu 25.04 (Plucky Puffin) | Newer kernel, better GPU/driver support |
| **Client** (you remote in) | Ubuntu 24.04.2 LTS | Stable, lightweight — just runs Remmina |

> **Why not LTS on the server?** Conventional wisdom says LTS for servers, but that assumes web servers and databases. For a GPU-accelerated physics pipeline, 25.04 gives you a newer kernel, newer Mesa/NVIDIA drivers, and better GPU compositing out of the box.

### Option A: GNOME Remote Desktop (recommended)

Ubuntu 25.04 ships GNOME 48 with the most mature built-in RDP support yet. It works natively with Wayland (no GPU compositing sacrifice) and supports **persistent sessions** — if you disconnect, your terminal session survives.

**On the server (Ubuntu 25.04):**

```bash
# 1. Get the server's local IP (note this before leaving the machine)
hostname -I

# 2. Enable Remote Desktop via GUI:
#    Settings > System > Remote Desktop
#    - Toggle "Remote Desktop" ON
#    - Toggle "Remote Control" ON  (without this, it's view-only)
#    - Set a username and password

# 3. Verify it's listening
ss -tlnp | grep 3389
```

**On the client (Ubuntu 24.04 LTS):**

```bash
# Remmina is usually pre-installed on Ubuntu Desktop, but if not:
sudo apt install -y remmina remmina-plugin-rdp
```

Then in Remmina:
1. Click **+** to create a new connection
2. Protocol: **RDP**
3. Server: the IP from `hostname -I` (e.g. `192.168.1.42`)
4. Username/password: what you set in Remote Desktop settings
5. Color depth: **RemoteFX (32 bpp)** — full quality on LAN
6. Network type: **LAN**
7. **Save and Connect**

### Option B: xrdp (fallback)

If GNOME Remote Desktop is unreliable (black screens, connection drops), xrdp is the battle-tested alternative. **Downside:** xrdp requires Xorg, so you lose Wayland GPU compositing.

**On the server (Ubuntu 25.04):**

```bash
# 1. Install xrdp
sudo apt update
sudo apt install -y xrdp

# 2. Add xrdp to ssl-cert group
sudo adduser xrdp ssl-cert

# 3. Switch from Wayland to Xorg (xrdp doesn't support Wayland)
sudo sed -i 's/#WaylandEnable=false/WaylandEnable=false/' /etc/gdm3/custom.conf

# 4. Reboot for Xorg to take effect
sudo reboot

# 5. Enable and start xrdp
sudo systemctl enable xrdp
sudo systemctl start xrdp

# 6. Allow RDP through firewall (LAN only)
sudo ufw allow from 192.168.0.0/16 to any port 3389
```

Client setup is the same as Option A — Remmina, RDP protocol, server IP.

### Once Connected

From your remote session, run the BRT pipeline:

```bash
cd ~/BRT
source .venv/bin/activate
python scripts/run_pipeline.py --tier light   # ~5 min
npm run dev                                    # Web app at localhost:3000
```

### Tips

- **Static IP:** To avoid looking up the server IP each time, assign a static IP via your router's DHCP reservation settings, or configure one on the server in Settings > Network.
- **SSH as backup:** If the desktop session is unresponsive, you can always SSH in to run the pipeline headlessly: `ssh user@192.168.1.42`
- **Performance:** On LAN, RDP latency should be negligible. If it feels sluggish, try lowering the color depth to **High Color (16 bpp)** in Remmina.

## Troubleshooting (Ubuntu Setup)

### Julia `libopenlibm` executable stack error

```
ERROR: Unable to load dependent library .../libopenlibm.so
Message: cannot enable executable stack as shared object requires: Invalid argument
```

This affects **Julia 1.10.x and 1.11.0–1.11.3** on systems with **glibc 2.41+** (Ubuntu 25.04+, Arch, Fedora 43+). The bundled `libopenlibm.so` requests an executable stack, which glibc 2.41 rejects for security. See [Julia #57250](https://github.com/JuliaLang/julia/issues/57250).

> **Why does it work on Ubuntu 22.04/24.04 LTS but fail on 25.04?**
> LTS releases ship older glibc versions (2.35 for 22.04, 2.39 for 24.04) that *warn* about executable stacks but still allow them. Ubuntu 25.04 (interim release) ships glibc 2.41, which *hard-rejects* them. Same Julia binary, different glibc behaviour.

**Fix:** Upgrade to **Julia 1.11.4+** (the installer uses 1.11.5). Do **not** try to install `execstack` — the `prelink` package was removed from Ubuntu 22.04+ repos.

```bash
# Remove old Julia and re-run the installer
rm -rf ~/julia
./installer.sh --fast
```

The installer will detect the broken/old Julia install, remove it, and download 1.11.5 automatically.

### DNS resolution fails during install

The installer auto-detects and fixes broken DNS (common on fresh VMs). If it doesn't resolve, manually set DNS before running the installer:

```bash
sudo tee /etc/resolv.conf <<< $'nameserver 1.1.1.1\nnameserver 8.8.8.8'
```

### Python venv creation fails

On Ubuntu 22.04+, `python3-venv` may not be installed by default:

```bash
sudo apt install -y python3-venv python3-dev
```

On older Ubuntu (20.04/22.04), the system Python may be too old. The installer uses the deadsnakes PPA to install Python 3.10+ automatically. On Ubuntu 24.04, the system Python 3.12 works out of the box.

### sl2cfoam-next build fails (missing linker symbols)

The installer runs a two-pass build with automatic Makefile patching. If you're building manually and see undefined symbol errors:

```bash
# Rebuild with explicit linker flags (no MKL)
cd ~/sl2cfoam-next
make clean
make -j$(nproc) BLAS=system
```

If that still fails, ensure all math libraries are installed:

```bash
sudo apt install -y libopenblas-dev libgmp-dev libmpfr-dev libmpc-dev libgsl-dev libomp-dev
```

### Minimum system requirements

The full pipeline (including heavy-tier MCMC) runs comfortably on modest hardware:

| Resource | Minimum | Recommended |
|----------|---------|-------------|
| RAM | 4 GB | 8 GB+ |
| CPU | 2 cores | 4 cores+ |
| Disk | 5 GB | 10 GB |
| GPU | Not required | NVIDIA (optional, for JAX acceleration) |

Tested on: Ubuntu 24.04 LTS VM (4 GB RAM, dual-core, no GPU passthrough) and Ubuntu 25.04 desktop (glibc 2.41, Python 3.13, Node 22).
