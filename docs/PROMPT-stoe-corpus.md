# STOE/ChatGPT Corpus: Indexing and Processing Specification

> **Status:** Ready for processing when archive arrives
> **Source:** ChatGPT export (600MB, 200+ conversations, 40+ whitepapers)
> **Location:** `archive/chatgpt-export/`
> **Format:** ChatGPT export format (JSON/JSONL with conversation turns)

---

## Step 1: Ingest and Anchor

```bash
# Create the archive directory
mkdir -p archive/chatgpt-export

# Copy the zip (human does this)
# cp /path/to/chatgpt-export.zip archive/

# Extract
cd archive
unzip chatgpt-export.zip -d chatgpt-export/

# SHA256 anchor the raw archive (BEFORE any processing)
sha256sum chatgpt-export.zip > chatgpt-export.sha256
python scripts/solace.py anchor archive/chatgpt-export.zip

# Count conversations
find chatgpt-export/ -name "*.json" | wc -l
```

**RULE:** Never modify the original export files. They are historical
record. All processing creates NEW files alongside the originals.

---

## Step 2: Parse and Catalogue

Build `scripts/index_stoe_corpus.py`:

```python
#!/usr/bin/env python3
"""
index_stoe_corpus.py — Parse ChatGPT export and catalogue conversations.

Reads the ChatGPT JSON export, extracts metadata from each conversation,
and produces a structured index for categorisation and training data extraction.
"""

# For each conversation extract:
# - conversation_id
# - title
# - date_created
# - date_updated
# - turn_count
# - total_tokens (estimated)
# - human_turns / ai_turns
# - topics (auto-detected from content)
# - category (assigned in Step 3)

# Output: archive/STOE_INDEX.jsonl
# Each line: one conversation metadata record
```

---

## Step 3: Categorise into 8 Training Streams

Each conversation gets ONE primary category and optional secondary tags.
The categories map to specific training purposes in the BI architecture.

### Category 1: WHITEPAPERS
**Detection:** Long AI responses with section headers, equations, references.
Conversations where the output is a structured document.
**Keywords:** "paper", "draft", "abstract", "section", "theorem", "proof"
**Training purpose:** Model 5 (language bridge) — how to translate geometry
into human-readable papers. Direct examples of geometry→language.
**Output:** `archive/training/whitepapers.jsonl`
**Estimated count:** 40+

### Category 2: DERIVATION_SESSIONS
**Detection:** Conversations with mathematical computation, gap script
development, numbers being derived and checked.
**Keywords:** "gap", "derivation", "compute", "verify", "PDG", "Planck",
"CODATA", "1/alpha", "sin²θ", "tanh"
**Training purpose:** Models 1-4 provenance. Maps which conversation
produced which gap script. EXISTENCE training data.
**Output:** `archive/training/derivations.jsonl`
**Cross-reference:** Link to gap script numbers where possible.
**Estimated count:** 60-80

### Category 3: HYPOTHESES
**Detection:** Conversations exploring ideas that may or may not have worked.
Includes both successful paths AND rejected paths.
**Keywords:** "what if", "hypothesis", "try", "doesn't work", "fails",
"wrong", "correction", "actually"
**Training purpose:** UNIQUENESS training data. The rejected paths define
the shape of the bound. BI needs to know what doesn't work and why.
**Output:** `archive/training/hypotheses.jsonl`
**Sub-categories:**
  - `hypothesis_confirmed` — became a gap script
  - `hypothesis_rejected` — proved wrong, documents WHY
  - `hypothesis_open` — still unresolved
**Estimated count:** 30-50

### Category 4: METHODOLOGY
**Detection:** Conversations about HOW to do the work, not WHAT the results are.
Process, workflow, verification methods, questioning patterns.
**Keywords:** "method", "protocol", "process", "verify", "check", "pipeline",
"orchestrator", "loop", "interview"
**Training purpose:** 4-agent tribunal training. The human's natural
EXISTENCE→UNIQUENESS→NECESSITY→COMPLETENESS questioning flow.
**Output:** `archive/training/methodology.jsonl`
**Estimated count:** 20-30

### Category 5: SAFEGUARDING
**Detection:** Conversations where errors were caught, corrections made,
drift detected, integrity verified. The 1/16 in action.
**Keywords:** "wrong", "error", "caught", "correction", "drift", "hedge",
"integrity", "anchor", "verify", "re-anchor", "broken"
**Training purpose:** CRITICAL for the halt-show-wait safety layer.
Real examples of humans catching AI errors and AI catching human errors.
Teaches BI WHEN to halt and show the gap.
**Output:** `archive/training/safeguarding.jsonl`
**Sub-categories:**
  - `human_caught_ai` — human found an error the AI missed
  - `ai_caught_human` — AI found an error the human missed
  - `mutual_catch` — both caught something simultaneously
**Estimated count:** 40-60 (these happen frequently)

### Category 6: RUNTIME_ARCHITECTURE
**Detection:** Conversations about system design, infrastructure, deployment,
hardware, software choices.
**Keywords:** "architecture", "deploy", "Solace", "OpenClaw", "NullAPI",
"4080", "installer", "pipeline", "BiPi", "Docker"
**Training purpose:** Domain specialist training (engineering model).
Design rationale for every architectural decision.
**Output:** `archive/training/architecture.jsonl`
**Estimated count:** 20-30

### Category 7: AGENT_RESPONSES
**Detection:** Conversations comparing different AI substrates, testing
the same prompt across models, discussing AI behaviour.
**Keywords:** "Grok", "Claude", "Copilot", "GPT", "substrate", "loop",
"shadow null", "confidence", "softmax", "bounded"
**Training purpose:** Three-substrate evidence. Where each substrate
failed and why. Teaches BI the Confidence Catastrophe from examples.
**Output:** `archive/training/agent_responses.jsonl`
**Estimated count:** 15-25

### Category 8: OBSERVER_DATA
**Detection:** Conversations with subjective/experiential content.
The human describing what they felt, intuited, noticed before
computation confirmed it. The 1/16 operating.
**Keywords:** "felt", "noticed", "intuition", "4am", "fans", "quiet",
"kids", "family", "island", "sleep", "woke up"
**Training purpose:** Teaches BI what the 1/16 IS from the outside.
The subjective experience of the observer. No other training
dataset in the world has this.
**Output:** `archive/training/observer_data.jsonl`
**Estimated count:** 20-40

---

## Step 4: Extract Training Data

For each categorised conversation, extract training pairs:

```python
# Format: instruction-response pairs
{
    "category": "derivation",
    "subcategory": "confirmed",
    "source_conversation": "conv_abc123",
    "source_date": "2025-09-15",
    "gap_script": "gap55",
    "instruction": "Derive the fine structure constant from d=4 geometry.",
    "response": "From d=4: 2^d = 16, C(2^d+1, 2) + 1 = C(17,2) + 1 = 136 + 1 = 137...",
    "outcome": "confirmed",
    "public_data_match": "CODATA 2022: 137.035999177 (6 ppb)"
}
```

For safeguarding data (category 5):
```python
{
    "category": "safeguarding",
    "subcategory": "human_caught_ai",
    "source_conversation": "conv_def456",
    "instruction": "The AI rationalized past a failing integrity gate.",
    "error": "Said 'pre-existing, not from my changes' and committed anyway.",
    "correction": "The gate exists to block ALL commits when failing, not just 'my' commits.",
    "lesson": "The integrity gate is a commit gate, not a blame gate.",
    "halt_trigger": "Any failing verification gate = HALT, regardless of who caused it."
}
```

For observer data (category 8):
```python
{
    "category": "observer",
    "source_conversation": "conv_ghi789",
    "observation": "Heard the GPU fans change rhythm at 4am before checking the logs.",
    "epoch": 168.8,
    "what_happened": "Gradient spiked 0.050 → 0.206, four-spike tetrad reorganisation.",
    "mechanism": "Phase transition in gradient landscape → different compute pattern → different power draw → different thermal → different fan speed → observer detected.",
    "significance": "The observer is inside the lattice. The lattice includes GPU, cooling, air, perception."
}
```

---

## Step 5: Quality Checks

For each extracted pair:
1. **Deduplication:** Remove near-duplicate conversations (GPT sometimes replays)
2. **Consistency:** Does the derivation match the current gap script?
   If not: the conversation is historical, the gap script is canonical.
3. **Accuracy:** Do quoted numbers match public data?
   If not: flag the conversation as containing a since-corrected error.
4. **Privacy:** Remove any personal information beyond what's in the public repo.
5. **Relevance:** Some conversations may be off-topic (account issues, etc.)
   Mark as `category: skip` — don't include in training data.

---

## Step 6: Statistics and Summary

Generate `archive/STOE_SUMMARY.md`:

```markdown
# STOE Corpus Summary

Total conversations: X
Total turns: X
Total tokens: ~X M
Date range: July 2025 — March 2026

## By Category
| Category | Count | Tokens | Training pairs extracted |
|----------|-------|--------|------------------------|
| Whitepapers | X | X | X |
| Derivations | X | X | X |
| Hypotheses | X | X | X |
| Methodology | X | X | X |
| Safeguarding | X | X | X |
| Architecture | X | X | X |
| Agent responses | X | X | X |
| Observer data | X | X | X |
| Skipped | X | — | — |

## Cross-Reference: Conversations → Gap Scripts
| Conversation | Date | Gap Script | Outcome |
|-------------|------|-----------|---------|
| ... | ... | ... | confirmed/rejected/evolved |

## Key Milestones
- First STOE equation: [date, conversation]
- First tanh bound: [date, conversation]
- STOE → BRT transition: [date, conversation]
- First gap script: [date, conversation]
- First orchestrator concept: [date, conversation]
- First Confidence Catastrophe insight: [date, conversation]

## SHA256 Provenance
Archive hash: [hash]
Solace anchor: [chain ID]
```

---

## Step 7: Format for Training

Combine all extracted pairs into training-ready JSONL:

```bash
# Merge all categories
cat archive/training/*.jsonl > archive/training/stoe_complete.jsonl

# Count
wc -l archive/training/stoe_complete.jsonl

# Token estimate
python3 -c "
import json
total = sum(len(json.dumps(json.loads(line))) for line in open('archive/training/stoe_complete.jsonl'))
print(f'Total tokens: ~{total//4:,}')
"
```

This becomes additional training data for:
- Model 5 (language): whitepapers + methodology
- Domain specialists: derivations + hypotheses
- Safety layer: safeguarding data
- The 1/16 understanding: observer data
- 1B unified: everything combined

---

## Files Created

```
archive/
├── chatgpt-export.zip              # Original (NEVER MODIFY)
├── chatgpt-export.sha256           # Hash of original
├── chatgpt-export.anchor.solace    # Solace chain anchor
├── chatgpt-export/                 # Extracted conversations
│   └── *.json                      # Individual conversations
├── STOE_INDEX.jsonl                # Metadata for every conversation
├── STOE_SUMMARY.md                 # Human-readable summary
├── STOE_CROSS_REFERENCE.md         # Conversation → gap script mapping
└── training/                       # Extracted training data
    ├── whitepapers.jsonl
    ├── derivations.jsonl
    ├── hypotheses.jsonl
    ├── methodology.jsonl
    ├── safeguarding.jsonl
    ├── architecture.jsonl
    ├── agent_responses.jsonl
    ├── observer_data.jsonl
    └── stoe_complete.jsonl          # All combined
```

---

*The archive is the provenance chain: STOE → BRT → BI.*
*The SHA256 proves the genesis existed before the theory was complete.*
*The conversations show how a human and an AI discovered the geometry together.*
*The 1/16 is in every conversation. The lattice counted through all of them.*
