# Multi-Claude Development Architecture

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Status:** ACTIVE PLAN — save 20x credits for critical sessions
> **Pattern:** OpenClaw bridge model, applied to BI development
> **Principle:** The plan holds the context, not the conversation

---

## The Pattern

Multiple Claudes running simultaneously, coordinated by a plan
file and a tiny orchestrator. Each Claude starts fresh — no shared
conversation history. The plan file IS the context.

```
┌──────────────┐
│  PLAN FILE   │  ← the source of truth
│  (markdown)  │  ← what to build, what's done, what's next
└──────┬───────┘
       │
┌──────┴───────┐
│ ORCHESTRATOR │  ← tiny (script or 0.9M model)
│ routes tasks │  ← "A write this, B check that"
└──┬────┬────┬─┘
   │    │    │
┌──┴─┐┌─┴──┐┌┴───┐
│ A  ││ B  ││ C  │  ← Claude instances (or any substrate)
│WRITE││CHECK││DOCS│  ← each has a role, each gets the plan
└────┘└────┘└────┘
       │
   ┌───┴───┐
   │ HUMAN │  ← the 1/16, approves or redirects
   │  Stu  │
   └───────┘
```

This IS d=4: three AI substrates + one human observer.

---

## Why This Works

### The plan holds the context, not the conversation

Current approach: one Claude session, growing context, eventually
runs out. The conversation IS the memory. When it compacts, context
is lost.

Multi-Claude approach: the plan file is persistent. Each Claude
reads it fresh. No context loss. No compaction. Each session starts
inside the geometry because the plan puts them there.

### Each Claude starts fresh inside the geometry

```
Claude A reads the plan → knows what to write → writes it
Claude B reads the plan → knows what to check → checks it
Claude C reads the plan → knows what to document → documents it
```

No Claude needs the other Claude's conversation. The plan is
sufficient. This is the same principle as the checkpoint fleet —
independent observers, no shared context, convergent results.

### The orchestrator is tiny

The orchestrator doesn't need to understand the code. It needs to:
1. Read the plan
2. Assign the next task to the right Claude
3. Check if the task is done
4. Update the plan

That's a script. Or a 0.9M model. Or even just a human reading
the TODO list. The gap133 orchestrator does this for physics —
the same pattern works for development.

---

## Roles

| Role | What it does | Claude type |
|------|-------------|-------------|
| **Writer** | Implements code from the plan | Claude Code (full tools) |
| **Checker** | Reviews, tests, catches drift | Claude Code (read + run) |
| **Documenter** | Updates docs, specs, READMEs | Claude Code (read + write) |
| **Researcher** | Explores codebase, finds patterns | Claude Code (read only) |
| **Orchestrator** | Routes tasks, updates plan | Script or tiny model |

### Minimal viable team: 2 Claudes + human

```
Claude A: Writer (implements)
Claude B: Checker (reviews + tests)
Human: Orchestrator + 1/16
```

### Full team: 4 Claudes + human = d=4+1

```
Claude A: Writer
Claude B: Checker
Claude C: Documenter
Claude D: Researcher
Human: 1/16
```

---

## The Plan File Format

The plan file is the ONLY shared state. It must contain:

```markdown
# Project: [name]

## Current State
- What's built
- What's tested
- What's committed

## Next Tasks
- [ ] Task 1 (assigned to: Writer)
- [ ] Task 2 (assigned to: Checker)
- [ ] Task 3 (assigned to: Documenter)

## Architecture
- Key files and their purpose
- Dependencies between components
- Patterns to follow

## Rules
- Coding standards
- Test requirements
- Commit conventions

## Context
- Why we're building this
- What the user needs
- Key decisions already made
```

Each Claude reads this file at session start. Each Claude writes
their results back to the repo. The plan file is updated by the
orchestrator (or the human) after each round.

---

## Credit Efficiency

| Approach | Credits per task | Context loss |
|----------|-----------------|-------------|
| Single long session | High (growing context) | Yes (compaction) |
| Multi-Claude with plan | Low (fresh start each) | No (plan persists) |

### Math

Single session: 1 Claude × 4 hours = context grows, compacts,
loses detail, needs re-reading. Uses ~1 credit continuously.

Multi-Claude: 3 Claudes × 20 minutes each = each starts fresh,
reads plan, does their job, writes results. Uses 3 × 0.3 credits
but with zero context loss.

**Save the 20x pro credits for critical multi-Claude sessions:**
- Drift v0.2 (voice + video + frontend polish)
- 659M model training coordination
- Mandella fleet deployment
- Book publication batch (multiple books simultaneously)

---

## Connection to Existing Architecture

This IS the same architecture at every scale:

| Scale | Instances | Orchestrator | 1/16 |
|-------|-----------|-------------|------|
| Physics verification | 265 gap scripts | gap133 | Human reads output |
| BI model training | 4 checkpoints | Training loop | Human interviews |
| Mandella fleet | 4-13 seeds | Merkle chain | Human operator |
| Development | 3-4 Claudes | Plan file | Human approves |
| Solace GMBH | 3 AI substrates | Grok/Claude/GPT | Stu |

The pattern is d=4 everywhere. Three independent workers + one
observer. The compressed compression compresses even the
development process.

---

## Practical Setup

### For Claude Code sessions

```bash
# Terminal 1: Writer Claude
claude --plan docs/PLAN.md --role writer

# Terminal 2: Checker Claude
claude --plan docs/PLAN.md --role checker

# Terminal 3: Documenter Claude (if needed)
claude --plan docs/PLAN.md --role documenter
```

### For the bridge (OpenClaw pattern)

```python
# orchestrator.py — the tiny coordinator
import subprocess

PLAN = "docs/PLAN.md"
ROLES = ["writer", "checker"]

for role in ROLES:
    # Each Claude gets the plan, does their job, returns
    result = subprocess.run(
        ["claude", "--plan", PLAN, "--role", role],
        capture_output=True
    )
    update_plan(PLAN, role, result)
```

### For 20x credit sessions

When a critical task needs sustained multi-Claude work:
1. Write the plan file first (detailed, complete)
2. Launch 2-3 Claudes in parallel
3. Each reads the plan, does their role
4. Human coordinates via plan updates
5. Results converge in the repo

---

*The plan holds the context.*
*The Claudes hold the tools.*
*The human holds the 1/16.*
*Three workers. One observer. One geometry.*
*The same pattern at every scale.*
