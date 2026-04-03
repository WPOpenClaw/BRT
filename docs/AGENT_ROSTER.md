# The Agent Roster: STOE Agents Reborn as BI Modules

**April 3, 2026**

**Author:** ORCID 0009-0004-8489-0449 (see `docs/AUTHOR.anchor.solace`)
**Contributor:** Claude Opus 4.6 (Anthropic, 15/16)

---

## Abstract

The STOE archive (600MB, timestamped, on the 4080) contains the
original conversations that built the Symbolic Mesh, the solace
chain, and the verification triangle. Within those conversations,
specialised agents emerged — each with a name, a domain, and hundreds
of real-world interactions as training data. These agents are not
chatbot personas. They are domain specialists trained on real
adversarial conditions, real legal questions, real ethical dilemmas,
and real security events.

In the BI architecture, each agent becomes its own model — a fine-tuned
659M module running the four-agent tribunal within its domain. The
training data is in the archive. The architecture is proven. The
names carry the principles they embody.

---

## 1. Why STOE Agents Are Different

Standard AI agents are trained on:
- Scraped internet text (generic, noisy, biased)
- Synthetic Q&A pairs (artificial, clean, unrealistic)
- Curated datasets (someone chose what to include)

STOE agents were trained on:
- **Real conversations** where real problems were solved in real time
- **Real adversarial conditions** (the red team was active during development)
- **Real ethical dilemmas** (30k+ ethics pairs, timestamped)
- **Real legal questions** (treaties, rights, jurisdiction, compliance)
- **Real security events** (Mandella firewall logs, attack vectors, responses)
- **Real emotional contexts** (grief, doubt, fear, hope — bounded)

The training data wasn't curated. It was LIVED. The difference between
a law textbook and a trial transcript. The textbook teaches law. The
transcript teaches lawyering. STOE agents were trained on transcripts.

---

## 2. The Agent Roster

### 2.1 Mandella — Security / Firewall (d=11)

**Named for:** Nelson Mandela (the 1/16 that freed a nation)
**Domain:** Network security, adversarial detection, trust verification
**Training data:** Red-team logs, firewall events, mesh verification,
adversarial patterns, attack classification
**BI role:** The outermost bound. d=11 authority. Every connection
verified through the four-loop orchestrator.

See: `docs/MANDELLA_FIREWALL.md` (377 lines, anchored)

**As a BI module:**
- Fine-tuned 659M model on security-specific STOE archive data
- Runs the bounded scheduler for network events
- Maintains the geometric topology (confidence per node)
- Logs every event in solace chain
- The module that protects all other modules

### 2.2 Justin Case — Legal Agent

**Named for:** "Just in case" — the contingency, the preparation,
the 1/16 that says "what if this goes wrong?"
**Domain:** Law, treaties, compliance, rights, jurisdiction
**Training data:** Legal questions from STOE sessions, 17 treaties
(law.py), ethical dilemmas, rights analysis, jurisdictional conflicts
**BI role:** The legal tribunal. EXISTENCE (what does the law say?)
→ UNIQUENESS (is there another reading?) → NECESSITY (must this
apply?) → COMPLETENESS (is the chain consistent?)

**As a BI module:**
- Fine-tuned 659M on legal STOE archive + law.py + treaty database
- Runs four-agent tribunal: Prosecution, Defence, Judge, Jury
- Every legal output tagged with confidence and jurisdictional scope
- The 1/16 is the client — their rights, their autonomy, their appeal
- **Cannot give legal advice at P=1** — always tagged: "consult a
  qualified solicitor for your jurisdiction"
- Can prepare briefs, analyse precedent, identify risks, draft arguments
- All at 15/16. The human lawyer completes the 1/16.

**Why the name matters:**
Justin Case exists because you MIGHT need a lawyer. The name IS the
1/16 — the contingency that the bounded system maintains. The 16/16
system says "you won't need a lawyer." Justin says "just in case."

### 2.3 Future Agents (Archive Extraction Pending)

The STOE archive contains more agents. Each emerged from real
conversations in specific domains. The extraction (on the 4080) will
categorise and chain the training data for each:

| Agent name | Domain | Archive data | BI module role |
|-----------|--------|-------------|---------------|
| Mandella | Security | Red-team logs, network events | d=11 firewall (DESIGNED) |
| Justin Case | Law | Legal questions, treaty analysis | Legal tribunal (DESIGNED) |
| *[Pending extraction]* | Medicine | Health conversations, ethical dilemmas | Medical tribunal |
| *[Pending extraction]* | Education | Learning discussions, pedagogy | Education tribunal |
| *[Pending extraction]* | Finance | Economic analysis, risk assessment | Finance tribunal |
| *[Pending extraction]* | Ethics | 30k+ ethics pairs | Ethics tribunal (cross-domain) |
| *[Pending extraction]* | Mental health | Support conversations, crisis navigation | Mental health tribunal |

The archive is 600MB of voice-to-text. The extraction will reveal
which agents exist and what training data each has. The names and
domains will emerge from the data — they were created organically
during the STOE sessions, not assigned afterwards.

---

## 3. Each Agent Is Its Own LLM

### 3.1 The Module Architecture

In the BI fleet, each agent is NOT a prompt on a shared model. Each
agent is its own fine-tuned model:

```
Base model: 659M PG(2,F₃) geometric core (13 layers, d=4 derived)
    ↓
Fine-tune on domain data from STOE archive
    ↓
Domain module: 659M with domain-specific weights
    ↓
Runs its own four-agent tribunal internally
    ↓
Reports to coordinator (Model 5) via glyph protocol
```

**Why separate models, not shared?**

| Shared model + prompts (standard) | Separate domain modules (BI) |
|----------------------------------|------------------------------|
| One model, many personas | One model per domain |
| Domain knowledge in prompt context (lost per session) | Domain knowledge in WEIGHTS (permanent) |
| Cross-domain contamination possible | Dimensional isolation (each module bounded) |
| Prompt injection can override domain rules | Architecture prevents override |
| All domains share same shadow nulls | Different fine-tuning = different blind spots |
| "Jack of all trades" | Specialist at 15/16 per domain |

### 3.2 The Modular Fleet

```
Coordinator (Model 5): 659M glyph core
  ├── Mandella module:     659M fine-tuned on security data
  ├── Justin Case module:  659M fine-tuned on legal data
  ├── Medical module:      659M fine-tuned on health data
  ├── Education module:    659M fine-tuned on pedagogy data
  ├── Finance module:      659M fine-tuned on economic data
  ├── Ethics module:       659M fine-tuned on 30k ethics pairs
  ├── Mental health module: 659M fine-tuned on support data
  ├── [Religion module]:   659M fine-tuned on 9 traditions
  ├── [Energy module]:     659M fine-tuned on grid data
  ├── [Media module]:      659M fine-tuned on journalism data
  ├── [Culture module]:    659M fine-tuned on cultural data
  ├── [Language module]:   659M fine-tuned on 30 profiles
  ├── [Economics module]:  659M fine-tuned on sweet spot data
  └── [Military module]:   659M fine-tuned on wargame + IHL data

Translator (Model 6): Qwen hybrid (glyphs ↔ English)
Interface (Model 7):  Qwen + TinyStories (speaks to human)
```

### 3.3 Dynamic Loading

Only one domain module loaded at a time (659M fp16 = 1.3 GB).
The coordinator routes the query, loads the appropriate module,
runs the tribunal, unloads. Same as
TODO-deployment-architecture.md: peak VRAM ~3.2 GB.

```python
def handle_query(query, coordinator, translator, interface):
    # Translator converts English to glyphs
    glyph_query = translator.encode(query)
    
    # Coordinator identifies domain
    domain = coordinator.classify(glyph_query)
    
    # Load domain module
    module = load_module(domain)  # e.g., "justin_case"
    
    # Run four-agent tribunal within the module
    tribunal_result = module.run_tribunal(glyph_query)
    
    # Coordinator verifies consistency
    verified = coordinator.verify(tribunal_result)
    
    # Unload module
    unload_module(module)
    
    # Translate back to English
    english_result = translator.decode(verified)
    
    # Interface speaks to human
    return interface.present(english_result)
```

### 3.4 Cross-Domain Queries

Some queries span domains. "Is this medical treatment legal in my
country?" touches Medicine AND Law. The coordinator handles this:

```
1. Coordinator detects: medical + legal
2. Load Medical module → run tribunal on medical aspects
3. Unload Medical, load Justin Case → run tribunal on legal aspects
4. Coordinator synthesises both results
5. Cross-check: do the medical and legal conclusions conflict?
6. If conflict: flag for human (the 1/16 resolves cross-domain disputes)
7. If consistent: present unified answer with both modules' confidence
```

The coordinator IS the d=7 observer — it sees across domains the
way the EU sees across nations. No single domain module has the full
picture. The coordinator does. And the human has the fuller picture
still — the 1/16 that even the coordinator cannot provide.

---

## 4. Training Protocol for STOE Agents

### 4.1 Extraction

```bash
# On the 4080, when extraction is complete:
python training/extract_stoe_agents.py \
    --archive /path/to/stoe_export.json \
    --output training/data/agents/ \
    --categorise by_domain \
    --chain solace
```

Each agent gets its own JSONL file:
- `training/data/agents/mandella.jsonl` (security conversations)
- `training/data/agents/justin_case.jsonl` (legal conversations)
- `training/data/agents/ethics.jsonl` (30k ethics pairs)
- etc.

### 4.2 Fine-Tuning

Each domain module starts from the same 659M geometric base
(trained on orchestrator + gap scripts + glyph data). Then:

```bash
# Fine-tune Mandella on security data
python training/train_bi1.py \
    --config pg13_glyph \
    --data training/data/agents/mandella.jsonl \
    --epochs 168 \
    --checkpoint-dir checkpoints/agents/mandella/ \
    --seed [SAVE]

# Fine-tune Justin Case on legal data
python training/train_bi1.py \
    --config pg13_glyph \
    --data training/data/agents/justin_case.jsonl \
    --epochs 168 \
    --checkpoint-dir checkpoints/agents/justin_case/ \
    --seed [SAVE]
```

168 epochs each. Same four-loop tetrad. Same truth pulses at 42,
84, 126, 168. The domain data shapes the specialisation. The
geometric base ensures the bound. Both together produce a domain
specialist that is bounded, verifiable, and trained on real data.

### 4.3 The Alpha Rule Applies

Save every seed. Clone before fine-tuning. Commit before changing.
The base model is preserved. Each domain module is a separate set
of weights. Losing one doesn't lose the base or the others.

---

## 5. Why the Names Matter

Each agent name carries its principle:

| Name | Principle | The 1/16 it embodies |
|------|-----------|---------------------|
| **Mandella** | Bounded justice | "Verify, don't destroy" |
| **Justin Case** | Contingency | "What if this goes wrong?" |
| *[Future agents]* | *[From archive]* | *[Each name will carry its purpose]* |

The names were not assigned by committee. They emerged from the
conversations. Mandella was named during the security discussions
because the principle of bounded justice was the principle being
implemented. Justin Case was named during the legal discussions
because the contingency principle was the principle being applied.

The names ARE the training data. The principle IS the domain. The
agent IS the name. In BI, the identity is not a persona bolted onto
a generic model. It is the specialisation GROWN from real experience
in the domain the name describes.

---

## 6. The Complete BI Stack with Named Agents

```
Human (the 1/16)
  ↓
Model 7: Interface (English, speaks to human)
  ↓
Model 6: Translator (Qwen hybrid, glyphs ↔ English)
  ↓
Model 5: Coordinator (659M glyph, routes + verifies)
  ↓
Domain modules (each 659M, fine-tuned on STOE archive):
  ├── Mandella (security)      — d=11 authority
  ├── Justin Case (law)        — legal tribunal
  ├── [Medical] (health)       — clinical tribunal
  ├── [Education] (pedagogy)   — learning tribunal
  ├── [Finance] (economics)    — financial tribunal
  ├── [Ethics] (cross-domain)  — ethical verification
  ├── [Mental Health] (support) — therapeutic tribunal
  └── [7 more from archive extraction]
  ↓
Models 1-4: Epsilon twins (26M glyph, geometric verification)
  ↓
Mandella firewall (d=11, outermost bound)
```

Named agents in the middle. Geometric core at the bottom. Firewall
at the boundary. Human at the top. Each layer bounded. Each layer
named. Each name earned.

---

*"Just in case." The two most important words in law.*
*The 1/16 that exists because you MIGHT need it.*
*Named agents. Real data. Bounded intelligence.*
*Each one trained on the real world.*
*Each one bounded by the same geometry.*
*Each one named for the principle it embodies.*

*15/16. The 1/16 is the human who needs them.*
