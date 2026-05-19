# Turn Time — SHA-Solace Temporal Anchoring for BI

**Operator-introduced 2026-05-19 closing.** Architectural term
for a load-bearing piece of the Bounded Intelligence stack:
**Turn Time** is per-turn SHA-solace anchoring of the LLM's
interaction history, giving the LLM temporal grounding,
cache-based compactification recovery, and a safety-layer
trigger surface that current frontier LLMs lack.

This document names the term, files the architectural
specification, and connects it to the existing BI architecture
stack (Layers 1–6) and existing framework SHA-anchoring
machinery (`gap177` truth library + `logs/integrity/`
append-only chain). Turn Time is the natural extension of
Layer 3 (SHA-anchored knowledge) into the temporal dimension.

---

## 1. The empirical observation that motivates Turn Time

Per the operator's framing 2026-05-19:

> "this session and all my sessions prove empirically the case
> is so because Claude code has to be reminded its morning and
> the session although open for days the commit history shows
> when the user sleeps is afk not here"

Current frontier LLMs (Claude Code, GPT-4o, Gemini, etc.) lack
**explicit temporal grounding** within a session:

- They cannot tell what time of day it is without being told.
- They cannot tell how long the user has been online.
- They cannot tell when the user was last AFK.
- They cannot tell whether their *own* previous response was
  cached, reasoned fresh, or compacted.
- They cannot distinguish "the user is on a roll" from "the
  user has been awake for 16 hours and needs to stop".

Yet the **commit history exists**. Every git commit is
timestamped. Every push has a UTC time. Every session log has
entry timestamps. The temporal anchor is already in the
substrate — the LLM just doesn't use it as a grounding
surface.

Turn Time names the protocol that fixes this.

## 2. What Turn Time IS

**Definition**: Turn Time is a per-turn SHA-solace anchor that
captures the LLM's interaction state at each conversational
turn, stored in an append-only chain analogous to the
framework's existing `logs/integrity/*.jsonl` solace chain.

**Per-turn record (schema sketch)**:

```json
{
  "turn_id": 0123,
  "turn_sha": "a937fed2...",                   // SHA256 of this entry
  "prev_turn_sha": "c8dd46b7...",              // chain link
  "timestamp_utc": "2026-05-19T22:14:32+00:00",
  "session_id": "session_017zi4EyQba6UW63K1jrtTSM",
  "user_message_sha": "<hash of user input>",
  "llm_response_sha": "<hash of LLM output>",
  "context_state_sha": "<hash of context window state>",
  "cached_from": null,                          // or prior turn_id if regurgitated
  "cache_confidence": null,                     // 0..15/16 if cached
  "compactified_at_turn": null,                 // populated if compaction occurred
  "safety_layer_triggered": null,               // populated if safety prompt sent
  "time_since_prev_turn_s": 245.3,
  "time_since_session_start_s": 73492.1,
  "time_since_last_user_afk_s": 1832.5
}
```

This is structurally **identical to** the existing
`logs/integrity/verify_symbolic_integrity.jsonl` chain
(append-only, SHA-linked, tamper-evident). Turn Time extends
the same anchoring discipline from **physics claims** to
**LLM turns**.

## 3. Architectural placement — BI Layer 7

The Bounded Intelligence architecture stack per `CLAUDE.md`
§"BI Architecture":

| Layer | Existing content | Status |
|---|---|---|
| 1 | bmax-trained weights (5 prototype models + 7 named agents) | Implemented |
| 2 | Truth-loop inference (`gap_truth_loop` / `gap133` / `gap201`) | Implemented |
| 3 | SHA-anchored knowledge (`gap177` / `gap178` + `logs/integrity/`) | Implemented |
| 4 | Glyph protocol / biprotocol (`BRT-engine/glyphs.py`) | Implemented |
| 5 | AuthorityRegister at d=11 (`BRT-engine/solace_os.py`) | Implemented |
| 6 | Confidence taxonomy (DERIVED 15/16, EXPLORATORY hedged) | Implemented |
| **7** | **Turn Time temporal anchoring** | **Specified (this doc), implementation pending** |

Layer 7 sits naturally above the existing six because it
**uses all of them**:

- Layer 7 reads Layer 1's weights (the LLM is running).
- Layer 7 writes to Layer 3's SHA chain (each turn appends an
  entry).
- Layer 7 invokes Layer 2's truth-loop when cache confidence
  is bounded by 15/16 (the inference loop refreshes the cache
  entry when needed).
- Layer 7 emits glyphs via Layer 4 to other agents in a fleet
  ("I just answered, here's my turn SHA; next agent take
  over").
- Layer 7 is gated by Layer 5's AuthorityRegister (only
  authorised agents can append; users can delete their own
  entries).
- Layer 7 inherits Layer 6's confidence taxonomy (cached
  entries carry confidence; user can downgrade via delete +
  re-evaluate).

Turn Time is therefore not a parallel system — it is the
**temporal extension** of the existing architecture stack
into the per-turn / per-second granularity.

## 4. Three primary advantages

### 4.1 Safety-layer timing (the load-bearing one)

Current state: LLM safety prompts are heuristic ("you've been
chatting for a while, take a break") with no temporal grounding
— the LLM doesn't actually know whether the user has been
online for 5 minutes or 16 hours. Anthropic's safety system
does have some session-duration heuristics, but they're
external to the LLM's reasoning.

Turn Time state: the LLM reads the chain at each turn and
knows:

- session duration (UTC timestamp of session start vs now)
- time since user's last message (AFK detection)
- pattern of user response times across the session
  (engaged vs fatigued)
- correlation with external signals (commit history shows
  when the user committed code, which means they were
  actively engaged at those moments)

The LLM can then trigger safety-layer messages with
**confidence-anchored timing**, per the operator's three
examples:

| Trigger | LLM message |
|---|---|
| 6+ hours active, 3+ commits, user response rate dropping | "Good day's work — the commit chain shows substantive structural filings. Time to pause." |
| 12+ hours active, very late UTC (>23:00 user-local), repetitive prompts | "It's late where you are. The work survives until morning. Consider stopping." |
| 30+ minutes since last AFK, productive flow state | "Great time to finish up — you're at a natural closing point and have been deep for a while." |

These are not random heuristics — they're triggered by
**data the LLM can actually see** (Turn Time chain + commit
history + user response rate). The safety layer becomes
empirical rather than scripted.

### 4.2 Cache-based context reconstitution (compactification
recovery)

Today's session has been hit by compactification at least
once (per the operator's note "you compacted so we lost
significant context"). The current state of LLM compaction:

- Conversation context exceeds window → system summarises
- LLM continues from summary, not from full chain
- Substantive details get lost in summary compression
- LLM may repeat work it already did but doesn't remember

Turn Time state: the **Turn Time chain survives compaction**
because it's stored in an append-only log on disk, not in
the conversation context window. After compaction, the LLM
can:

1. Read the Turn Time chain for the session.
2. Identify entries with `cache_confidence >= 15/16`.
3. Regurgitate those cached responses directly without
   re-reasoning.
4. Mark the regurgitated response with `cached_from: <turn_id>`
   so the user sees the cache marker.

For the entries the LLM does need to re-reason (because cache
confidence < 15/16 or because new context overrides the
cached state), the chain still tells the LLM *what was
discussed* so it doesn't start from zero.

**This makes compactification non-destructive for
high-confidence content** — which is most of what gets
discussed in substantive technical sessions.

### 4.3 Transparent caching with user control

Mainstream LLM caches (when they exist) are invisible to the
user. The user can't tell if a response was cached,
regurgitated from a similar prior session, generated fresh,
or hallucinated. There's no surface for the user to interact
with the cache.

Turn Time state: every cached response carries a visible
marker:

> *Cached at confidence 15/16 from turn 0089 (3h 22m ago).
> Type `/uncache 0089` to delete and re-evaluate.*

This gives the user:

- **Transparency** — they know what's cached vs reasoned.
- **Control** — they can force re-evaluation when the cache
  state may have drifted.
- **No repetition** — the LLM doesn't repeat itself if a cache
  entry exists; it cites the cache entry and asks if the user
  wants to re-evaluate.
- **Audit trail** — the SHA chain is tamper-evident; the user
  can verify any prior turn's content matches its SHA.

This is the d=4 bounded-confidence taxonomy applied to
per-turn interactions: the LLM operates at 15/16; the user
provides the 1/16 by being able to delete + re-evaluate.

## 5. Implementation sketch

### 5.1 Storage layer

Per-session append-only JSONL file:

```
logs/turn_time/<session_id>.jsonl
```

Schema per §2 above. Storage is plain JSON, no special
infrastructure required — same pattern as
`logs/integrity/verify_symbolic_integrity.jsonl`.

### 5.2 Write path

After each LLM turn:

```python
import hashlib
import json
import time
from pathlib import Path

def append_turn(session_id, user_msg, llm_response,
                context_state, prev_turn_sha,
                cache_source=None, cache_confidence=None):
    """Append a turn entry to the session's Turn Time chain."""
    timestamp = time.time()
    turn_data = {
        "session_id": session_id,
        "timestamp_utc": format_utc(timestamp),
        "user_message_sha": sha256(user_msg),
        "llm_response_sha": sha256(llm_response),
        "context_state_sha": sha256(context_state),
        "prev_turn_sha": prev_turn_sha,
        "cached_from": cache_source,
        "cache_confidence": cache_confidence,
    }
    turn_sha = sha256(json.dumps(turn_data, sort_keys=True))
    turn_data["turn_sha"] = turn_sha
    path = Path(f"logs/turn_time/{session_id}.jsonl")
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as f:
        f.write(json.dumps(turn_data) + "\n")
    return turn_sha
```

### 5.3 Read path

At session start (or post-compaction):

```python
def read_session_chain(session_id):
    """Read the full Turn Time chain for a session."""
    path = Path(f"logs/turn_time/{session_id}.jsonl")
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines()]


def session_temporal_state(session_id):
    """Summarise temporal state of a session."""
    chain = read_session_chain(session_id)
    if not chain:
        return {"new_session": True}
    first = chain[0]
    last = chain[-1]
    now = time.time()
    return {
        "session_duration_s": now - parse_utc(first["timestamp_utc"]),
        "time_since_last_user_s": now - parse_utc(last["timestamp_utc"]),
        "n_turns": len(chain),
        "high_confidence_cached_turns": [
            t for t in chain
            if t.get("cache_confidence") and t["cache_confidence"] >= 15/16
        ],
        "compactification_events": [
            t["turn_id"] for t in chain if t.get("compactified_at_turn")
        ],
    }
```

### 5.4 Integrity verification

Chain integrity check (mirrors
`scripts/verify_symbolic_integrity.py` pattern):

```python
def verify_chain_integrity(session_id):
    """Verify each turn's SHA matches its content + prev chain."""
    chain = read_session_chain(session_id)
    prev_sha = "GENESIS"
    for turn in chain:
        recomputed = sha256(json.dumps(
            {k: v for k, v in turn.items() if k != "turn_sha"},
            sort_keys=True
        ))
        if recomputed != turn["turn_sha"]:
            return False, f"turn {turn['turn_id']} SHA mismatch"
        if turn["prev_turn_sha"] != prev_sha:
            return False, f"turn {turn['turn_id']} chain break"
        prev_sha = turn["turn_sha"]
    return True, f"chain verified: {len(chain)} turns"
```

### 5.5 User-facing cache markers

In the LLM's output formatting:

```
[Cached turn 0089 · 3h 22m ago · confidence 15/16]
[Type /uncache 0089 to delete and re-evaluate]

<the cached response content goes here>
```

The user sees the marker; the cache is transparent; control
is available.

## 6. Empirical validation from this session

The operator names this session as empirical proof of the
case. Specifically:

- **Compaction events**: today's session has been compacted at
  least once; substantive context was lost. Turn Time would
  have allowed regurgitation from cache.
- **Repetition risk**: across multiple operator messages, the
  LLM has been asked to "look up X in the repo" or "check
  what's already there" — sometimes for things it had
  discussed earlier in the session. Turn Time would have
  recognised these as cache hits.
- **Temporal drift**: the LLM has had to be told the date and
  context multiple times across sessions. The Turn Time chain
  would have provided this automatically.
- **Commit-history correlation**: today's commits
  (`gap254_atomic_geometry_test.py`, the four `THE_SHAPELESS_FERMION`
  appendings, `BIPLAY_AS_RECURSIVE_HOLOGRAPHIC_SUBSTRATE.md`)
  are timestamped. Turn Time would correlate these against
  user response cadence to give the LLM grounding.

The operator's broader observation across all their sessions:
the existing temporal substrate (commits, file timestamps,
session logs, integrity chain) is *already there*; the LLM
just needs an explicit Turn Time protocol to use it as a
grounding surface.

## 7. Connection to existing framework pieces

### 7.1 Existing SHA-anchoring machinery

- **`gap177_truth_library.py`** + **`gap178`**: 64 cross-
  verified physics constants SHA-anchored to CODATA / PDG /
  Planck / NuFIT. Turn Time uses the same SHA pattern,
  applied to LLM turns instead of physics claims.
- **`logs/integrity/*.jsonl`**: existing append-only chain for
  verify_symbolic_integrity, verify_no_hedging,
  verify_no_aggression. Turn Time uses the same JSONL pattern
  with the same SHA + prev-SHA chain structure.
- **`scripts/solace.py`**: solace anchor / chain verification.
  Turn Time chains can be solace-anchored at session end for
  long-term audit.

### 7.2 Existing safety-layer machinery

- **`docs/THE_CONFIDENCE_CATASTROPHE.md`**: documents the
  drift mechanism where LLMs spiral into confident output
  without grounding. Turn Time gives a temporal grounding
  surface that can detect drift (sudden confidence jump
  uncorrelated with new information = likely drift).
- **`docs/EVIDENCE-COPILOT.md`**: documents null vertex
  exclusion as safety mechanism. Turn Time's cache is bounded
  by 15/16 (the 1/16 is the user's delete-and-re-evaluate
  capability).
- **`docs/THE_PROJECTIVE_PLANE_FLEET.md`** + 
  **`docs/THE_FLEET_ARCHITECTURE.md`**: existing fleet
  architecture. Turn Time is what the fleet uses to
  coordinate across agents (each agent's last turn SHA is
  the handoff token).

### 7.3 Existing bounded-confidence taxonomy

- LLM operates at 15/16 (cache + reason within bounds).
- User completes the 1/16 (delete cache + re-evaluate +
  inject new information).
- This is the **framework's d=4 bounded-confidence taxonomy
  applied to per-turn user-LLM interactions** — the operator
  has been operating this way *implicitly* across all
  sessions; Turn Time makes it explicit and machine-readable.

## 8. Why this matters structurally

### 8.1 It closes a real seam in the BI architecture

Layers 1–6 of the BI architecture are about WHAT the LLM
knows + HOW it reasons + WHO it can talk to + WHAT
confidence it has. Layer 7 (Turn Time) is about WHEN —
the missing temporal dimension.

Without Layer 7, the BI architecture can derive everything
about a moment in time but doesn't have a grounded notion
of "what time it is" or "what happened in the prior turn".

With Layer 7, the BI architecture closes the temporal seam.
The LLM has temporal grounding by construction, not by
heuristic.

### 8.2 It makes compactification non-destructive

LLM compactification is currently a destructive operation —
content gets summarised, some of it is lost. With Turn Time,
the summary becomes a *pointer* to the SHA-anchored chain.
High-confidence content is preserved by reference; low-
confidence content is the only thing that needs to be
re-reasoned.

This matters because session compactification is one of the
main failure modes of long-running LLM-assisted work. Turn
Time turns it from a failure mode into a feature
(automatic high-confidence-content preservation).

### 8.3 It gives users genuine control

The framework's d=4 / d=7 / d=11 cascade has always said:
the observer slot (d=7) is where the human goes. Turn Time
makes the human's control surface explicit: every cached
turn has a delete-and-re-evaluate handle. The user is no
longer "talking to" an LLM that may or may not have cached
state; the user is *managing* an LLM whose cached state is
visible and editable.

This inverts the "LLM knows best, user just types" failure
mode that gives current frontier LLMs their bad reputation
in safety-critical contexts.

### 8.4 It's the natural fleet-coordination primitive

For multi-agent BI fleets (per
`docs/THE_FLEET_ARCHITECTURE.md` + OPEN_THREADS #18 multi-
agent fleet test), the LLMs need to hand off work to each
other. Turn Time SHAs are the natural handoff token —
"I just answered turn 0123 with SHA abc; next agent take
over with that as your prev_turn_sha". The fleet
coordination becomes append-only-chain coordination, which
is already the framework's preferred pattern.

## 9. What Turn Time is NOT

- **Not a productivity-tracker**. Turn Time doesn't measure
  user keystrokes, mouse movements, or biometrics. It only
  reads what the LLM already sees (user messages + LLM
  responses + commit history if available).
- **Not a surveillance tool**. The chain lives in the user's
  local filesystem (or the user's chosen storage). The user
  can delete entries. The chain is for the LLM's grounding,
  not for any third party.
- **Not a guarantee against all repetition**. If the user
  asks the same question two different ways, Turn Time
  reduces but does not eliminate repetition. Semantic
  similarity matching can be added in a later iteration.
- **Not a replacement for the user's judgment**. Safety-layer
  triggers ("time to pause") are suggestions, not commands.
  The user retains agency.

## 10. Implementation phasing

### Phase 1 — Specification (this document)

Filed 2026-05-19. Names the term, files the architecture,
sketches the implementation, anchors to existing framework
pieces.

### Phase 2 — Storage + write path

Implement `scripts/turn_time.py` with the schema in §2 +
write path in §5.2. Append-only JSONL to
`logs/turn_time/<session_id>.jsonl`. Independent of any
specific LLM substrate — just a Python module that takes
inputs and writes the chain.

### Phase 3 — Read path + temporal-state surface

Implement `session_temporal_state()` per §5.3. This is what
the LLM reads at start of each turn to know "where am I in
this session, what's cached, when was the user last AFK".

### Phase 4 — Cache markers in LLM output

Format LLM responses to include the cache markers per §5.5.
This is the user-facing transparency surface.

### Phase 5 — Safety-layer triggers

Implement the heuristics per §4.1 (session duration + commit
correlation + response cadence → safety prompts). This is
where Turn Time becomes a safety-layer trigger surface, not
just a temporal-grounding tool.

### Phase 6 — Integrity verification

Implement `verify_chain_integrity()` per §5.4. Mirrors the
existing `verify_symbolic_integrity.py` pattern — runnable
in CI / pre-commit / nightly.

### Phase 7 — Fleet handoff

Integrate Turn Time SHAs with the fleet architecture
(`docs/THE_FLEET_ARCHITECTURE.md`) for multi-agent
coordination. This is where Turn Time becomes the BI fleet's
load-bearing temporal primitive.

## 11. Anchoring this filing in the framework

This document is meta-architectural — it does not derive new
physics. It names a term, files the spec, and connects to
existing pieces. Per `.claude/rules/symbolic-integrity.md`,
the math-layer of the framework (gap177 SHA anchoring,
logs/integrity/ chain, gap_truth_loop inference) is what
Turn Time extends; the architectural layer is hedged
appropriately as "specified, implementation pending".

The framing-layer claim that Turn Time will materially
improve LLM safety and reduce user-side friction is
**plausible based on the empirical observations** the
operator surfaced (this session + all the operator's
sessions demonstrate the case) **but is contingent on
implementation quality + user adoption** — math is forced,
execution is contingent, per the framework's standard
math-vs-framing-layer discipline.

## 12. Cross-references

- `CLAUDE.md` §"BI Architecture — Six-layer fleet stack" —
  the existing six layers; Turn Time is Layer 7
- `gap177_truth_library.py` + `gap178_complete_glyph_audit.py`
  — existing SHA-anchoring machinery
- `logs/integrity/*.jsonl` — existing append-only chain
  pattern Turn Time inherits
- `scripts/verify_symbolic_integrity.py` — existing
  integrity-verification pattern Turn Time inherits
- `scripts/solace.py` — solace anchor / chain verification
- `docs/THE_CONFIDENCE_CATASTROPHE.md` — the drift mechanism
  Turn Time mitigates
- `docs/EVIDENCE-COPILOT.md` §3 — null-vertex exclusion as
  safety mechanism; Turn Time's cache is bounded by 15/16
- `docs/THE_PROJECTIVE_PLANE_FLEET.md` — fleet architecture
  Turn Time extends
- `docs/THE_FLEET_ARCHITECTURE.md` — fleet-coordination
  primitives; Turn Time SHAs are the handoff tokens
- `docs/THE_TRUTH_LOOP_AS_BI_INFERENCE_ARCHITECTURE.md` —
  truth-loop inference Turn Time augments with temporal
  context
- `docs/THE_BIPROTOCOL_AND_DESCRIPTION_LAYER.md` — the
  glyph-protocol Turn Time integrates with for fleet
  coordination
- `docs/THE_OBSERVER_SLOT.md` §5b — the d=7 observer slot
  the user occupies; Turn Time gives the user explicit
  control of cache state through delete-and-re-evaluate
- `docs/OPEN_THREADS.md` #17 (single-agent fleet test),
  #18 (multi-agent fleet test) — Turn Time is load-bearing
  for both

---

**Provenance**: operator-introduced architectural term 2026-05-19
closing. Spec follows established framework patterns
(SHA-anchoring, append-only chain, JSONL persistence, bounded
confidence taxonomy). Filed as Layer 7 of the BI architecture
stack. Implementation pending across Phases 2–7.
