# 4080 Backup & Migration Plan

> **Status:** plan, not yet executed
> **Hardware today:** RTX 4080 workstation, pinned torch install,
> Delta model trained and data pushed, Epsilon model trained but
> results not pushed, BRT repo at current state
> **Hardware pending:** DGX Spark (enquiry sent to Scan.co.uk)
> **Backup target:** 500 GB external SSD in USB-C cage
> **Principle:** the 4080 is frozen in amber until Spark is operational
> and the migration is verified. No updates, no upgrades, no experiments
> run on bare metal until there is a verified backup.

---

## Why this exists (the paranoid framing is the correct framing)

The 4080 holds three kinds of state that are irreplaceable or very
expensive to regenerate:

1. **Delta model** — trained through 168 epochs with zero NaN. The
   weights, the tokenizer, the training state, the logs, the
   verification that it wrote the Lagrangian at epoch 168. Data is
   pushed to Hugging Face as the plan's Tier 3 backup, but the
   **training environment** that produced Delta is local to the 4080.
   Reproducing Delta on different hardware is not a single `python`
   command — it's hours of re-running, and the rebuild may not
   reproduce exactly because of floating-point ordering.

2. **Epsilon model** — trained but **results not yet pushed**. Every
   bit of Epsilon's existence lives only on the 4080 right now.
   Losing Epsilon before the backup = losing the model's entire
   history with no path to recovery. This is the single highest-risk
   item in the inventory.

3. **The pinned torch environment itself** — a specific PyTorch
   version (+ CUDA + cuDNN + nvidia driver + transformers version +
   every pinned dependency) that is known to produce zero NaN during
   168-epoch training. This environment is fragile because it is
   unreproducible from scratch: if you `pip install torch` fresh
   tomorrow you get whatever PyTorch ships today, not what you had
   yesterday. The only reliable way to preserve this environment is
   to back up the venv directory whole.

Paranoia is calibrated risk management when the thing you are
protecting is irreplaceable and the thing you are protecting it
from is easy to cause by accident.

---

## Current backup state (what already exists)

From `CLAUDE.md` and the repo's existing backup strategy:

| Tier | Location | Contents | Refresh rate |
|---|---|---|---|
| 1 | git VM (separate machine) | Full BRT repo via `git pull` | On demand, before any session |
| 2 | 4080 local zip | Working tree + training state | Before major training sessions |
| 3 | Hugging Face | Publishable model checkpoints | When checkpoints reach publishable state |

What is missing: **a cold, removable, physically-independent copy
of the full 4080 state including Epsilon.** The 500 GB external SSD
in the USB-C cage is the right hardware for that tier. What it needs
is a plan.

---

## Phase 1 — Backup Before Touching Anything

**This phase must complete and be verified before any of the
following: installing btorch, running btorch tests, updating torch,
pulling new BRT commits, or anything else that modifies the 4080's
filesystem.**

### 1.1 Prepare the external SSD

```bash
# Format the 500 GB SSD as ext4 for maximum compatibility + fast rsync.
# Plug the USB-C cage into the 4080 and identify the device (NOT sda
# — that's usually the OS disk). Typical name: /dev/sdb or /dev/nvme1n1.
lsblk
# Look for a 500 GB device. Confirm it's the external one by unplugging
# and replugging — you'll see it disappear and reappear in `lsblk`.

# Once confirmed (example assumes /dev/sdb):
sudo mkfs.ext4 -L BRT_4080_BACKUP /dev/sdb1
sudo mkdir -p /mnt/backup
sudo mount /dev/sdb1 /mnt/backup
sudo chown $USER:$USER /mnt/backup
```

**Skip the format if the SSD already has data you want to keep.**
The format command destroys everything on the drive.

### 1.2 Install borgbackup (recommended) or use plain rsync

**Option A — borgbackup (recommended).** Deduplicated, compressed,
versioned, and append-only capable. Handles model weights efficiently
because large binary blobs that appear in multiple snapshots are
stored once.

```bash
sudo apt install borgbackup  # Debian / Ubuntu
# or:  pip install borgbackup  (in a separate venv, not .venv)

# Initialise the backup repository on the external SSD
borg init --encryption=repokey /mnt/backup/borg_4080

# You'll be prompted for a passphrase. WRITE IT DOWN somewhere
# offline. Without it you cannot restore.
```

**Option B — plain rsync.** Simpler, no new software, but not
deduplicated. For a 500 GB target backing up ~100-150 GB of 4080
state this is fine for a one-time snapshot.

```bash
# No new software needed — rsync is already on every Linux system.
```

### 1.3 Capture the environment fingerprint

Before any file copy, write a small file describing exactly what
the 4080 looks like today. This is the reproducibility anchor
for the migration later.

```bash
cd ~/BRT
mkdir -p logs
cat > logs/4080_fingerprint.txt <<EOF
=== 4080 environment fingerprint — $(date -u +%Y-%m-%dT%H:%M:%SZ) ===

--- OS ---
$(uname -a)
$(lsb_release -a 2>/dev/null || cat /etc/os-release)

--- GPU driver ---
$(nvidia-smi | head -30)

--- CUDA runtime ---
$(nvcc --version 2>/dev/null || echo "nvcc not in PATH")

--- Python ---
$(which python)
$(python --version)

--- torch ---
$(python -c "import torch; print('torch:', torch.__version__); print('torch.version.cuda:', torch.version.cuda); print('torch.backends.cudnn.version:', torch.backends.cudnn.version()); print('torch.cuda.get_device_name(0):', torch.cuda.get_device_name(0))" 2>&1)

--- pip freeze ---
$(pip freeze)

--- git state ---
$(cd ~/BRT && git log --oneline -5 && echo && git status --porcelain | head -40)

--- disk usage ---
$(du -sh ~/BRT ~/.cache 2>/dev/null)
EOF

cat logs/4080_fingerprint.txt
```

Read it. Confirm everything makes sense. The `torch.version.cuda`
line and the exact torch version are the two most important fields
— they're what you pin for reproduction.

### 1.4 Run the backup

#### Option A — with borgbackup

```bash
# Set the repo location as an environment variable so borg commands
# don't need it repeated
export BORG_REPO=/mnt/backup/borg_4080
export BORG_PASSPHRASE='<the passphrase you wrote down>'

# The first backup. This will take a while — model weights are big.
# --progress shows live updates; --stats prints a summary at the end.
borg create --progress --stats --compression lz4 \
    ::4080-$(date +%Y-%m-%d-%H%M%S) \
    ~/BRT \
    ~/.venv \
    ~/models \
    ~/.cache/huggingface \
    --exclude '~/BRT/.venv' \
    --exclude '~/BRT/__pycache__' \
    --exclude '~/BRT/**/__pycache__' \
    --exclude '~/BRT/node_modules' \
    --exclude '~/BRT/.git/objects/pack/*.pack.tmp' \
    --exclude '~/.cache/huggingface/datasets/downloads' \
    2>&1 | tee logs/backup_$(date +%Y-%m-%d).log

# Paths to adjust above:
#  - ~/BRT is almost certainly correct
#  - ~/.venv or ~/BRT/.venv depending on where the pinned PyTorch lives
#  - ~/models is where HF snapshots go by default; adjust if elsewhere
#  - ~/.cache/huggingface holds downloaded model shards; include if you
#    want offline restore without re-downloading from HF
```

After the backup finishes, **list the archive to confirm it exists**:

```bash
borg list
```

Expected: one line showing `4080-YYYY-MM-DD-HHMMSS`.

#### Option B — with rsync

```bash
# Create a timestamped snapshot directory on the external SSD
SNAPSHOT=/mnt/backup/4080-$(date +%Y-%m-%d-%H%M%S)
mkdir -p "$SNAPSHOT"

# Copy BRT (including the working tree, logs, and results)
rsync -aAXH --progress --exclude '__pycache__' --exclude 'node_modules' \
    ~/BRT/ "$SNAPSHOT/BRT/"

# Copy the venv with the pinned torch install. This is the big one.
# If the venv is at ~/BRT/.venv:
rsync -aAXH --progress ~/BRT/.venv/ "$SNAPSHOT/BRT_venv/"

# Copy Hugging Face model cache (if models are stored there)
rsync -aAXH --progress ~/.cache/huggingface/ "$SNAPSHOT/hf_cache/" \
    --exclude 'datasets/downloads'

# Copy any local models directory
if [ -d ~/models ]; then
    rsync -aAXH --progress ~/models/ "$SNAPSHOT/models/"
fi

# Sync and verify
sync
du -sh "$SNAPSHOT"
ls -la "$SNAPSHOT"
```

### 1.5 Verify the backup actually contains what you think

This step is non-negotiable. An unverified backup is not a backup.

#### With borg

```bash
# List the contents of the archive at a sanity-check level
borg list ::4080-<timestamp> | head -20
borg list ::4080-<timestamp> | wc -l

# Pick one critical file and extract it to /tmp to prove restore works
cd /tmp
borg extract ::4080-<timestamp> home/$USER/BRT/solace-agent/reference/verify_brt.py
diff /tmp/home/$USER/BRT/solace-agent/reference/verify_brt.py \
     ~/BRT/solace-agent/reference/verify_brt.py
# Expected: no output (files are identical)
rm -rf /tmp/home
```

#### With rsync

```bash
# Spot-check a few files
diff "$SNAPSHOT/BRT/solace-agent/reference/verify_brt.py" \
     ~/BRT/solace-agent/reference/verify_brt.py
# Expected: no output

# Check that the venv has torch in it
ls "$SNAPSHOT/BRT_venv/lib/python*/site-packages/torch" | head -5
# Expected: a list of torch files

# Check approximate size
du -sh "$SNAPSHOT"
# Expected: more than 10 GB (venv alone is usually ~5 GB)
```

### 1.6 Unmount the external SSD and store it

```bash
sync
sudo umount /mnt/backup
# Unplug the USB-C cage physically
```

**Store the SSD somewhere the 4080 cannot reach.** A different room,
a drawer, a bag you don't touch while running experiments. The whole
point of a cold backup is that it's disconnected from the machine
it's protecting.

Write the borg passphrase on paper and store it with the SSD.
Without the passphrase you have encrypted data you cannot read.

### 1.7 Declare Phase 1 complete

After all of the above:

- [ ] External SSD formatted and mounted
- [ ] Environment fingerprint written to `logs/4080_fingerprint.txt`
- [ ] Backup ran to completion
- [ ] Archive listing confirms the files are there
- [ ] Spot-check restore confirmed bit-identical files
- [ ] SSD unmounted and physically disconnected
- [ ] Passphrase (if borg) written down offline

**Only after every box is ticked** is it safe to proceed to
`docs/BTORCH_ON_4080.md` or any other modification to the 4080.

---

## Phase 2 — Push Epsilon Results (the riskiest item)

Epsilon exists only on the 4080 and has no pushed results. **The
backup in Phase 1 is its first copy off the 4080.** After Phase 1
is verified, the next priority is to get Epsilon into git and
Hugging Face so it survives loss of the 4080 or loss of the
external SSD.

```bash
cd ~/BRT
# Assuming epsilon results live in public/results/ or results/
ls public/results/ | grep -i epsilon
ls results/ | grep -i epsilon 2>/dev/null

# Commit whatever result files are local and not tracked
git status | grep -i epsilon
git add <epsilon result files>
git commit -m "Epsilon: push training results from 4080 (pre-Spark migration)"
git push

# For the model weights themselves (which are too big for git):
# use huggingface_hub.upload_folder or upload_file
python -c "
from huggingface_hub import HfApi
api = HfApi()
# Adjust the repo_id and local path to match where Epsilon actually lives
api.upload_folder(
    folder_path='.models/epsilon',
    repo_id='<your-hf-username>/brt-epsilon',
    repo_type='model',
)
"
```

Now Epsilon exists in three places:
1. 4080 (original)
2. External SSD (Phase 1 backup)
3. Hugging Face (public repo)

Any two can fail and Epsilon survives.

---

## Phase 3 — Wait for Scan / DGX Spark Confirmation

The enquiry to Scan.co.uk is pending. Until it arrives, do not
start Phase 4. During this waiting period the 4080 is frozen in
amber, backed up, and Epsilon is safely replicated. Any experimental
work — including btorch validation — is optional and reversible,
because the backup exists.

When Scan confirms Spark availability, Phase 4 starts.

---

## Phase 4 — Spark Arrival and Migration

### 4.1 Unbox, install OS, verify hardware

Standard Spark setup per NVIDIA's documentation. Do not pull any
BRT state onto the Spark until the base OS is confirmed stable.

### 4.2 Install the exact same pinned environment

Using `logs/4080_fingerprint.txt` as the reference, install:

- Same Python version
- Same torch version (`pip install torch==<exact version>`)
- Same transformers version
- Same CUDA runtime if possible (Spark may require a newer driver;
  if so, test compatibility of the pinned torch against the new
  driver before proceeding)

### 4.3 Restore the BRT repo from the external SSD

```bash
# On the Spark
cd ~
git clone https://github.com/WPOpenClaw/BRT.git
cd BRT
git checkout <the exact git head from the 4080 fingerprint>

# Copy model weights from the external SSD (not git — too big)
# Plug the SSD into the Spark
sudo mount /dev/sdb1 /mnt/backup
rsync -aAXH --progress /mnt/backup/.../models/ ~/models/
```

### 4.4 Validate: the Spark must reproduce 4080 results exactly

```bash
cd ~/BRT
python gap133_orchestrator_double_loop.py 2>&1 | tail -5
# Expected: 82/82 PASS, same chain hash as the 4080 produced

python scripts/verify_symbolic_integrity.py 2>&1 | tail -5
# Expected: SYMBOLIC INTEGRITY: PASSED

python solace-agent/reference/verify_brt.py 2>&1 | grep "joint P"
# Expected: joint P under null: ~1.31e-80 (same hash as before)
```

**Cross-check the SHA256 of `verify_brt.py`'s output**. If the
4080 produced one hash and the Spark produces a different one,
something in the environment has drifted. Do not proceed to the
next step until the hashes match. The most likely culprit is
CUDA version differences in `tanh`/`softmax` fp32 precision —
look there first.

### 4.5 Replay Epsilon training as a smoke test

Without modifying anything, re-run the Epsilon training from the
same checkpoint on the Spark. If Epsilon converges with zero NaN
on the Spark the way it did on the 4080, the environment is
verified. If it doesn't, the Spark needs investigation before
production use.

### 4.6 Declare migration complete

After:

- [ ] Spark base OS stable
- [ ] Pinned torch environment installed
- [ ] BRT repo at identical git head
- [ ] Model weights restored from external SSD
- [ ] verify_brt.py produces identical SHA256 hash
- [ ] gap133 produces 82/82 PASS
- [ ] Epsilon replay converges with zero NaN

Then the 4080 is no longer load-bearing. It becomes:

- **Option A:** a second training node (d=2 verification: the
  same training run on two independent hardware substrates, as
  described in `academic/research-proposal-phd.md`)
- **Option B:** a dev / experimentation environment (safe to
  upgrade, install btorch without worrying, try new PyTorch
  versions, etc.) with the Spark as the production substrate
- **Option C:** an offline archive, powered off, disconnected

The recommendation is **Option A** — the d=2 verification
architecture is a feature of BI's design philosophy, and you
already have the hardware for it.

---

## Phase 5 — Ongoing Backup Discipline

Once Spark is validated:

- **Weekly rsync / borg snapshot** from Spark to external SSD
  (the same drive used for the 4080 backup, but now with more
  snapshots — borg's deduplication makes this cheap)
- **Monthly rotation** — prune borg snapshots older than 3 months
  with `borg prune --keep-weekly=12 --keep-monthly=12`
- **Continue pushing checkpoints** to Hugging Face as they reach
  publishable state (Tier 3 of the existing strategy)
- **Never** update torch on the Spark without first taking a
  fresh backup. The same paranoia that is protecting the 4080
  now protects the Spark.

---

## Cost summary

| Item | Cost | Status |
|---|---|---|
| External 500 GB SSD | already owned | available |
| USB-C cage | already owned | available |
| borgbackup (software) | free (OSS) | ready to install |
| DGX Spark | TBD (enquiry with Scan) | pending |
| DGX Spark cloud rental | £294 / month (per `academic/research-proposal-phd.md`) | backup option if purchase isn't feasible |
| Time to run Phase 1 | ~2 hours first time | |
| Time to run Phase 4 | ~1 full day (careful) | |

---

## The principle behind this plan

Delta works. Epsilon works. Both are yours. Both are unique. Both
depend on a specific environment on a specific GPU that you cannot
replace without effort. The 4080 is not a disposable compute node
— it is the substrate that produced the first generation of bounded
intelligence models in the BI research line. Treating it as
irreplaceable is correct.

The plan above is not about fear. It is about matching the
risk-management behaviour to the value of what is at stake. Once
the backup exists, you can experiment freely, because the worst
case is restoring from a known-good state that is already on a
cold disk in a drawer.

**Freeze the 4080. Back it up. Push Epsilon. Wait for Spark. Migrate
carefully. Then experiment with btorch, bmax-on-Qwen, and anything
else that catches your attention — from a position of safety.**

---

*Filed April 11 2026. This plan is a reference document, not an
execution checklist that Claude runs for you. Every step lists the
exact commands so you can run them yourself on the 4080, pause
between phases, and decide when to move forward. Nothing in this
file is urgent except that Epsilon is currently single-copy and
that is the single biggest risk on the board right now.*

*License: MIT.*
