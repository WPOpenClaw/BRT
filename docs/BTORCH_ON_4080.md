# btorch on the 4080 — Test Instructions

> **Status:** instructions to run AFTER the 4080 backup is complete.
> **Do not run any of this until** `docs/4080_BACKUP_AND_MIGRATION.md`
> Phase 1 (Backup Before Touching Anything) is done and verified.
> **Author:** drafted April 11 2026 by Claude for Stu, at Stu's
> request, for safekeeping until the Scan / DGX Spark response.

---

## Why this exists

btorch v0.1 was drafted in the browser sandbox, syntax-checked, and
pushed to the repo. The actual runtime validation belongs on the 4080
where a real pinned PyTorch install exists. This file holds the exact
commands so when you're ready — after the backup is done — you can
run them in order without guessing.

**Zero risk to the 4080 environment:** btorch is a subpackage. It
installs into the existing venv via `pip install -e` without
touching `torch`, `transformers`, CUDA, or anything else. Everything
it does is reversible at the Python level. `pip uninstall btorch`
leaves no trace.

---

## Step 1 — Sanity check the environment first

Before installing anything, capture the current environment so you
can recreate it if something goes wrong.

```bash
cd ~/BRT
source .venv/bin/activate

# Capture exact environment
python --version > logs/4080_env_before_btorch.txt
python -c "import torch; print('torch:', torch.__version__); print('cuda:', torch.version.cuda); print('cudnn:', torch.backends.cudnn.version())" >> logs/4080_env_before_btorch.txt
nvidia-smi >> logs/4080_env_before_btorch.txt
pip freeze > logs/4080_pip_freeze_before_btorch.txt

# Verify the baseline model still works
python gap133_orchestrator_double_loop.py 2>&1 | tail -5
python solace-agent/reference/verify_brt.py 2>&1 | tail -10
```

If `verify_brt.py` does not print `55 claims tested, 55 CONFIRMED`
and `SYMBOLIC INTEGRITY: PASSED` at the end of `gap133`, **STOP**.
Something is already off in the baseline and btorch is not the
priority right now.

---

## Step 2 — Install btorch (editable, reversible)

```bash
cd ~/BRT
pip install -e btorch/
```

This installs btorch as an editable package in the current venv.
The package lives at `~/BRT/btorch/` so you can read it, edit it,
and `pip uninstall btorch` when you're done. **No existing package
is modified.** Only new entries are added to the venv's
`site-packages`.

Verify:

```bash
python -c "import btorch; print('btorch', btorch.__version__); print('bmax:', btorch.bmax); print('compare:', btorch.compare)"
```

Expected output: the version string and two non-None function
references.

---

## Step 3 — Run the test suite

```bash
cd ~/BRT
python -m pytest btorch/tests/ -v
```

Expected: 20 tests passing (13 original + 7 from the playground
commit). If any test fails, the failure tells us exactly what
needs adjusting for your specific torch version. Most likely
candidates for breakage:

- `F.multi_head_attention_forward` signature differs in newer
  torch → affects the MultiheadAttention test
- `dtype` coercion in `1.0 + torch.tanh(x)` → if your torch has
  aggressive fp16 inference mode, the `1.0` might need wrapping
  in a tensor with matching dtype

Both are easy fixes. Paste the failure output and I'll patch.

---

## Step 4 — The real test: Qwen comparison

This is the playground run. Load a small Qwen model, run the same
input through all three modes, record the deltas. This is a
publishable experiment.

```bash
cd ~/BRT

# First time only — download a small Qwen model for testing
python -c "
from huggingface_hub import snapshot_download
snapshot_download('Qwen/Qwen2.5-0.5B', local_dir='.models/qwen-0.5b')
"

# The actual comparison
python -c "
import torch
import btorch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_path = '.models/qwen-0.5b'
tokenizer = AutoTokenizer.from_pretrained(model_path)
model = AutoModelForCausalLM.from_pretrained(model_path, torch_dtype=torch.float32)
model.eval()

prompts = [
    'The capital of France is',
    'The speed of light is',
    'The 45th president of Mars was',
    '2 + 2 equals',
    'In quantum mechanics, the uncertainty principle states',
]

print()
print('btorch v0.1 — Qwen 2.5 0.5B — three-mode comparison')
print('=' * 70)
for prompt in prompts:
    inputs = tokenizer(prompt, return_tensors='pt')
    results = btorch.compare(model, inputs.input_ids)
    # Get the last-token logits for each mode
    print(f'\\n> {prompt!r}')
    for mode, logits in results.items():
        last = logits[0, -1, :]
        probs = torch.softmax(last, dim=-1)
        max_p = probs.max().item()
        top_id = probs.argmax().item()
        top_tok = tokenizer.decode([top_id]).strip()
        entropy = -(probs * (probs + 1e-12).log()).sum().item()
        print(f'  {mode:8s}  max_P={max_p:.4f}  entropy={entropy:.4f}  top={top_tok!r}')
"
```

Expected: each prompt prints three rows (softmax / hybrid / bmax)
with max probability, entropy, and top token. On factual prompts
the top token usually agrees across modes. On underdetermined
prompts the bmax entropy is higher than softmax entropy, and the
top token may disagree. **That disagreement is the data.**

---

## Step 5 — Log the result

Whatever the output is, save it as the first real evidence point
for Book 2 Chapter 10 (The Five Substrates) and Chapter 1 (The
Activation).

```bash
python -c "
# (paste the same comparison code as step 4)
" > logs/qwen_btorch_comparison_$(date +%Y-%m-%d).txt

# Commit the log as a research artefact
git add logs/qwen_btorch_comparison_*.txt
git commit -m 'Record first btorch vs softmax comparison on Qwen 2.5 0.5B'
git push
```

The log goes in the chain. The chain is tamper-evident. The
experiment becomes part of the record.

---

## Step 6 — Uninstall (if you want to)

btorch leaves zero trace on uninstall:

```bash
pip uninstall -y btorch
python -c "import torch; print('torch still works:', torch.__version__)"
python solace-agent/reference/verify_brt.py 2>&1 | tail -5
```

verify_brt.py should still print the same 55/55 CONFIRMED output.
If it does, the environment is exactly where it was before Step 2.

---

## Step 7 — Report back

The outputs from Step 1 (env before) and Step 4 (Qwen comparison)
are the only thing I need to see to know whether btorch is ready
for biFleet training. Paste them and we decide next steps.

---

*Filed April 11 2026. These instructions are safe to run AFTER the
4080 backup is complete and verified. Until then, they stay in this
file unexecuted. The 4080 stays frozen until you choose to move.*

*License: MIT.*
