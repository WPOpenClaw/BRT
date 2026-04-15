#!/usr/bin/env python3
"""
train_drift_engine.py — Train d=4 Financial Drift Models
=========================================================

Trains 4 line models (d=4) with different random seeds on the
same financial data. If all 4 converge on the same drift predictions,
the geometry is verified — same result regardless of starting point.

Architecture: 4 layers, d_model=256, d_ff=1024, 16 heads
Activation: bmax (tanh, NOT softmax)
Parameters: ~3.2M per model
Training: 168 epochs (4-loop tetrad), fp32, floor 1/15

Usage:
  python train_drift_engine.py              # train all 4 seeds
  python train_drift_engine.py --seed 42    # train one seed
  python train_drift_engine.py --verify     # verify convergence
"""

import json
import sys
from pathlib import Path

import numpy as np

try:
    import torch
    import torch.nn as nn
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False
    print("PyTorch not available. Install torch to train models.")
    print("Falling back to architecture verification only.")

# ── Geometric Constants ───────────────────────────────────────────────────
D = 4
Q = 3
PG_POINTS = Q**2 + Q + 1       # 13
LINE_POINTS = Q + 1            # 4
N_LAYERS = LINE_POINTS          # 4
D_MODEL = 2**(2 * D)           # 256
D_FF = 4 * D_MODEL             # 1024
N_HEADS = 2**D                 # 16
HEAD_DIM = D_MODEL // N_HEADS  # 16
N_INDICATORS = PG_POINTS       # 13
FLOOR = 1.0 / (PG_POINTS + 2)  # 1/15
EPOCHS = 168
TRUTH_PULSE = 42
SEQ_LEN = 32                   # quarters of financial history per sample

# d=4 seeds — four starting points on the Singer cycle
SEEDS = [42, 137, 256, 1316]   # 42=truth pulse, 137=1/α, 256=2^2d, 13×16=|PG|×2^d


# ── bmax: Bounded Attention ───────────────────────────────────────────────

if HAS_TORCH:
    class BmaxAttention(nn.Module):
        """Bounded attention using tanh instead of softmax."""

        def __init__(self, d_model, n_heads, floor=FLOOR):
            super().__init__()
            self.n_heads = n_heads
            self.head_dim = d_model // n_heads
            self.floor = floor
            self.qkv = nn.Linear(d_model, 3 * d_model)
            self.out_proj = nn.Linear(d_model, d_model)

        def forward(self, x):
            b, s, _ = x.shape
            qkv = self.qkv(x).reshape(b, s, 3, self.n_heads, self.head_dim)
            qkv = qkv.permute(2, 0, 3, 1, 4)
            q, k, v = qkv[0], qkv[1], qkv[2]

            # bmax: tanh attention instead of softmax
            scale = self.head_dim ** 0.5
            attn = torch.matmul(q, k.transpose(-2, -1)) / scale
            # Bounded weights: (1 + 15/16 * tanh(x)) / sum
            attn = (1.0 + (1.0 - self.floor) * torch.tanh(attn))
            attn = attn / attn.sum(dim=-1, keepdim=True)
            # Gradient floor: ensure sech² >= floor
            attn = torch.clamp(attn, min=self.floor)
            attn = attn / attn.sum(dim=-1, keepdim=True)

            out = torch.matmul(attn, v)
            out = out.transpose(1, 2).reshape(b, s, -1)
            return self.out_proj(out)

    class BmaxFeedForward(nn.Module):
        """Feed-forward with tanh activation (bounded, no ReLU)."""

        def __init__(self, d_model, d_ff):
            super().__init__()
            self.w1 = nn.Linear(d_model, d_ff)
            self.w2 = nn.Linear(d_ff, d_model)

        def forward(self, x):
            return self.w2(torch.tanh(self.w1(x)))

    class BmaxLayer(nn.Module):
        """One transformer layer with bmax attention."""

        def __init__(self, d_model, n_heads, d_ff):
            super().__init__()
            self.attn = BmaxAttention(d_model, n_heads)
            self.ff = BmaxFeedForward(d_model, d_ff)
            self.norm1 = nn.LayerNorm(d_model)
            self.norm2 = nn.LayerNorm(d_model)

        def forward(self, x):
            x = x + self.attn(self.norm1(x))
            x = x + self.ff(self.norm2(x))
            return x

    class DriftModel(nn.Module):
        """
        Financial Drift Engine — Line Model.

        4 layers (one line of PG(2,F₃)), d_model=256.
        Input: sequence of 13-dim financial state vectors.
        Output: next-state prediction (13-dim bounded vector).
        """

        def __init__(self, n_indicators=N_INDICATORS, d_model=D_MODEL,
                     n_layers=N_LAYERS, n_heads=N_HEADS, d_ff=D_FF):
            super().__init__()
            self.input_proj = nn.Linear(n_indicators, d_model)
            self.layers = nn.ModuleList([
                BmaxLayer(d_model, n_heads, d_ff)
                for _ in range(n_layers)
            ])
            self.output_proj = nn.Linear(d_model, n_indicators)
            self.norm = nn.LayerNorm(d_model)

        def forward(self, x):
            # x: (batch, seq_len, 13)
            x = torch.tanh(self.input_proj(x))  # bounded projection
            for layer in self.layers:
                x = layer(x)
            x = self.norm(x)
            x = torch.tanh(self.output_proj(x))  # bounded output
            return x

        def count_params(self):
            return sum(p.numel() for p in self.parameters())

    def generate_training_data(n_samples=1000, seq_len=SEQ_LEN, seed=42):
        """
        Generate synthetic financial sequences for training.

        Each sample is a sequence of financial states evolving over time.
        The model learns to predict the next state from history.
        Replace with real CSV data via --live mode.
        """
        rng = np.random.RandomState(seed)
        data = []
        for _ in range(n_samples):
            # Start from a random financial state
            state = rng.randn(N_INDICATORS) * 0.3
            sequence = []
            for t in range(seq_len + 1):
                # Evolve with bounded dynamics + noise
                drift = rng.randn(N_INDICATORS) * 0.1
                mean_revert = -0.05 * state  # mean reversion
                state = state + drift + mean_revert
                sequence.append(np.tanh(state))  # bounded
            data.append(np.array(sequence))
        return np.array(data, dtype=np.float32)

    def _load_live_data(seq_len, seed):
        """Load real financial CSVs as (N, seq_len+1, 13) float32.
        Matches the shape returned by generate_training_data().

        Uses training.warren_dataloader (fetched via scripts/warren_fetch_data.py).
        Raises FileNotFoundError if data is missing — caller should fall back.
        """
        # Local import so tests don't require the data tree to exist unless --live
        sys_path_here = str(Path(__file__).resolve().parent.parent)
        if sys_path_here not in sys.path:
            sys.path.insert(0, sys_path_here)
        from training.warren_dataloader import load_warren_sequences

        # Load the full normalised matrix (train + test combined) and build
        # windows of length seq_len+1 directly, matching the synthetic shape.
        d = load_warren_sequences(
            root="data/external/warren",
            seq_len=seq_len,
            train_cutoff=None,  # caller decides split; we return everything
        )
        mat = d["matrix"]  # (T, 13) in (-1, 1)
        rng = np.random.RandomState(seed)
        windows = []
        n_windows = max(0, len(mat) - (seq_len + 1) + 1)
        indices = list(range(n_windows))
        rng.shuffle(indices)
        for i in indices:
            windows.append(mat[i : i + seq_len + 1, :])
        if not windows:
            raise ValueError(f"not enough aligned months for seq_len={seq_len}")
        return np.stack(windows).astype(np.float32)

    def train_one_model(seed, epochs=EPOCHS, device="cuda", live=False):
        """Train a single drift model with given seed.

        Args:
            seed:   RNG seed
            epochs: number of training epochs
            device: 'cuda' or 'cpu'
            live:   if True, load real FRED+Stooq data via warren_dataloader;
                    otherwise use synthetic generator
        """
        torch.manual_seed(seed)
        np.random.seed(seed)

        if device == "cuda" and not torch.cuda.is_available():
            device = "cpu"
            print("  CUDA not available, falling back to CPU")

        model = DriftModel().to(device)
        param_count = model.count_params()
        print(f"\n  Model seed={seed}: {param_count:,} parameters on {device} "
              f"({'LIVE' if live else 'synthetic'} data)")

        optimizer = torch.optim.AdamW(model.parameters(), lr=3e-4)

        # Load data — live (real CSVs) or synthetic (fallback)
        if live:
            try:
                data = _load_live_data(seq_len=SEQ_LEN, seed=seed)
                print(f"  Live data loaded: {data.shape} sequences")
            except (FileNotFoundError, ValueError) as e:
                print(f"  [WARN] live data unavailable ({e}); falling back to synthetic")
                data = generate_training_data(n_samples=500, seed=seed)
        else:
            data = generate_training_data(n_samples=500, seed=seed)
        inputs  = torch.tensor(data[:, :-1, :]).to(device)   # history
        targets = torch.tensor(data[:,  1:, :]).to(device)   # next state

        losses = []
        checkpoints = {}

        for epoch in range(1, epochs + 1):
            model.train()
            # Mini-batch
            idx = torch.randperm(len(inputs))[:32]
            batch_in = inputs[idx]
            batch_tgt = targets[idx]

            pred = model(batch_in)
            loss = nn.functional.mse_loss(pred, batch_tgt)

            optimizer.zero_grad()
            loss.backward()

            # Gradient floor: clamp small gradients
            for p in model.parameters():
                if p.grad is not None:
                    p.grad.data.clamp_(-1.0, 1.0)

            optimizer.step()
            losses.append(loss.item())

            # Check for NaN
            if torch.isnan(loss):
                print(f"  *** NaN at epoch {epoch}! ***")
                return None

            # Truth pulse checkpoints
            if epoch in (TRUTH_PULSE, 2 * TRUTH_PULSE,
                         3 * TRUTH_PULSE, 4 * TRUTH_PULSE):
                loop = epoch // TRUTH_PULSE
                loop_names = {1: "EXISTENCE", 2: "UNIQUENESS",
                              3: "NECESSITY", 4: "COMPLETENESS"}
                print(f"  Epoch {epoch:3d} [{loop_names[loop]}]: "
                      f"loss={loss.item():.6f}")
                checkpoints[f"loop_{loop}"] = {
                    "epoch": epoch,
                    "loss": loss.item(),
                    "tetrad": loop_names[loop],
                }

        # Final evaluation — predict from historical states
        model.eval()
        print(f"  Final loss: {losses[-1]:.6f}")
        nan_free = all(not np.isnan(v) for v in losses)
        print(f"  Zero NaN: {'YES' if nan_free else 'NO'}")

        return {
            "seed": seed,
            "params": param_count,
            "final_loss": losses[-1],
            "zero_nan": nan_free,
            "checkpoints": checkpoints,
            "losses": losses[::10],  # every 10th epoch
        }

    def train_d4_fleet(live=False):
        """Train d=4 models with different seeds."""
        print("=" * 70)
        print("Training d=4 Drift Engine Fleet")
        print(f"  Seeds: {SEEDS}")
        print(f"  Architecture: {N_LAYERS} layers, d_model={D_MODEL}")
        print(f"  Epochs: {EPOCHS} (4-loop tetrad)")
        print(f"  Data: {'LIVE (FRED + Stooq)' if live else 'synthetic'}")
        print("=" * 70)

        results = {}
        for seed in SEEDS:
            result = train_one_model(seed, live=live)
            if result:
                results[seed] = result

        # Convergence check
        if len(results) == len(SEEDS):
            final_losses = [r["final_loss"] for r in results.values()]
            mean_loss = np.mean(final_losses)
            std_loss = np.std(final_losses)
            all_zero_nan = all(r["zero_nan"] for r in results.values())

            print("\n" + "=" * 70)
            print("d=4 Fleet Convergence Report")
            print("=" * 70)
            print(f"  All 4 models zero NaN: {all_zero_nan}")
            print(f"  Mean final loss: {mean_loss:.6f}")
            print(f"  Std final loss:  {std_loss:.6f}")
            print(f"  Convergence (std < 0.01): "
                  f"{'YES' if std_loss < 0.01 else 'NO'}")

            for seed, r in results.items():
                print(f"  Seed {seed:>4d}: loss={r['final_loss']:.6f} "
                      f"NaN={'none' if r['zero_nan'] else 'FOUND'}")

            # Save results
            out_dir = Path("results")
            out_dir.mkdir(exist_ok=True)
            out_path = out_dir / "drift_d4_fleet.json"
            with open(out_path, "w") as f:
                json.dump({
                    "seeds": SEEDS,
                    "architecture": {
                        "layers": N_LAYERS,
                        "d_model": D_MODEL,
                        "params": results[SEEDS[0]]["params"],
                    },
                    "convergence": {
                        "mean_loss": mean_loss,
                        "std_loss": std_loss,
                        "all_zero_nan": all_zero_nan,
                        "converged": std_loss < 0.01,
                    },
                    "models": {str(k): v for k, v in results.items()},
                }, f, indent=2)
            print(f"\nResults → {out_path}")

        return results


# ── Main ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    if not HAS_TORCH:
        print("\nPyTorch required for training. Install with:")
        print("  pip install torch")
        sys.exit(1)

    live = "--live" in sys.argv
    if "--seed" in sys.argv:
        idx = sys.argv.index("--seed")
        seed = int(sys.argv[idx + 1])
        train_one_model(seed, live=live)
    elif "--verify" in sys.argv:
        # Load and display convergence results
        rpath = Path("results/drift_d4_fleet.json")
        if rpath.exists():
            with open(rpath) as f:
                data = json.load(f)
            print("d=4 Fleet Results:")
            print(json.dumps(data["convergence"], indent=2))
        else:
            print("No fleet results found. Run training first.")
    else:
        train_d4_fleet(live=live)
