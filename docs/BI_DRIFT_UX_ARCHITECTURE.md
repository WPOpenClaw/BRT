# BI Drift UX Architecture — LLM-as-Mediator with Dynamic UI

**Status:** EXPLORATORY (architecture; framing-layer artifact, not a math claim)
**Date:** 2026-05-13
**Slot:** the UX architecture for Drift and other framework-platform surfaces — LLM and traditional UI as integrated multi-modal interface, with recall-vs-reasoning decomposition and chain-anchored deterministic UI elements.

**See also:** `docs/BITRADE.md` (commerce layer that uses this UX), `docs/BI_CHAIN_AS_TRUTH_SUBSTRATE.md` (read-side substrate underlying the UX), `docs/BI_AUDIT_CHAIN_ARCHITECTURE.md` (every UX action chain-anchored), `docs/BI_FLEET_MODEL_SIZING.md` (which LLM size handles which UX operation).

---

## Abstract

The framework's UX is not *"LLM instead of UI"* and not *"UI with chat-bot bolted on"*. It is **LLM + UI as integrated multi-modal interface**, where the LLM provides context-awareness and the UI provides direct manipulation, and both compose continuously.

The architecture rests on a sharp decomposition:

- **Recall** (UI files, help content, themes, button configurations, form definitions) → loaded from SHA-anchored chain entries, deterministic, sub-millisecond, no LLM reasoning needed
- **Regurgitate** (serve pre-written content with context-appropriate formatting) → modest LLM, very few tokens, near-deterministic
- **Reason** (interpret user intent, multi-step planning, ambiguous queries) → LLM invocation, larger model for harder cases

Most UI operations are recall + regurgitate (load this, render that, show this help). Reasoning is reserved for cases that genuinely need it. The architectural advantage compounds: cheap, fast, deterministic, verifiable, scales economically.

---

## The integrated multi-modal model

Three surfaces composing continuously, each appropriate for different cognitive tasks:

| Surface | Function | Cognitive cost |
|---|---|---|
| **LLM dialogue** | Conversational intent, ambiguous requests, multi-step flows | High (open-ended) |
| **Inline UI (within dialogue)** | Direct confirmation, fast paths, click-instead-of-type | Low (bounded choice) |
| **Traditional UI** | Visual browsing, comparison, structured forms | Medium (visual scanning) |
| **Dynamic loaded UI** | Context-specific elements appearing when relevant | Adapts to task |
| **LLM context-awareness** | LLM knows UI state user is in; can offer help, explain, discuss | Background — supplements other surfaces |

The integration property: **when the user clicks a button in the UI, the LLM gets context FROM the click**. Every user action updates the LLM's understanding of what the user is doing; when the user then invokes dialogue, the LLM already knows where they are. The LLM isn't replaced by UI clicks; the LLM is *informed* by UI clicks.

---

## Dialogue + inline UI example

The pattern showed in conversation:

```
User: Drift update my username to RevDrStu
Drift: your current username RerDrStu will be changed to RevDrStu if available, shall I proceed?  [Yes]  [No]
[User clicks Yes]
Drift: Done... what's next?
```

Several structural properties:

- **Explicit current state**: *"your current username is X"*
- **Explicit target state**: *"will be changed to Y"*
- **Explicit uncertainty**: *"if available"*
- **Explicit gating**: *"shall I proceed?"*
- **Inline UI for confirmation**: clickable [Yes] [No] inside the dialogue itself
- **Completion + invitation**: *"Done... what's next?"* — operation closed, attention returned to user

The hedge discipline lives in the dialogue. State transitions are surfaced; the user knows what's about to happen because the LLM tells them in language they recognise. This is structurally different from traditional click-path UX where state transitions are buried in modal layers.

---

## Recall vs reasoning operation classes

The load-bearing architectural decomposition:

| Operation type | Mechanism | Cost | Latency | Determinism |
|---|---|---|---|---|
| **Recall** (UI files, help content, themes, button configurations) | SHA-anchored file loaded from chain | Zero LLM tokens | < 10ms | Deterministic, verifiable |
| **Regurgitate** (serve pre-written help / law / physics with formatting) | Modest LLM | Few tokens | 100ms-ish | Near-deterministic |
| **Reason narrow** (interpret user intent within domain) | Conversational LLM | Standard | 100ms-1s | Bounded variance |
| **Reason general** (multi-step plan, ambiguous synthesis) | Frontier LLM | Standard frontier | 500ms-seconds | Non-deterministic |

The strategy: **default to the fast path; escalate only when needed**. Most operations don't need reasoning; loading a button definition doesn't require LLM thought; rendering a form doesn't require LLM thought. The LLM is reserved for when the user's intent genuinely needs interpretation.

The flow:

```
1. User does something (click, voice command, navigation)
2. Event captured by script (deterministic)
3. Script fires appropriate action:
   - Load UI from SHA-anchored file (recall, not reasoning)
   - Update state (deterministic)
   - Log audit chain entry (chain-anchored)
4. Result reported (UI rendered, action confirmed)
5. LLM gets context update about what happened
6. When LLM IS invoked, it has full context to reason about user intent
   — but it didn't have to reason about UI mechanics
```

---

## Dynamic UI loading

UI elements appear and disappear based on what the user is doing. The LLM's understanding of intent determines what loads.

| State | UI loaded |
|---|---|
| User in main feed | Main feed UI, post composer (collapsed), navigation |
| User starts composing post | Post composer (expanded), hedge-tag selector, citation tool, audit-anchor preview |
| User opens biTrade listing flow | Listing creation form, pricing tool, biCoin / fiat selector, biLocal radius slider |
| User in settings > privacy | Privacy settings panel; LLM has context to explain each option |
| User asks help about anything | LLM-aware help loaded with current-screen context |

Without dynamic loading, every possible UI element would have to be visible at all times — the classic *"menu of menus"* pattern that bloats mainstream platforms. With dynamic loading, the UI is **task-shaped**: only what's relevant to the current intent appears.

---

## SHA-anchored deterministic UI

UI files stored in the chain with SHA anchors. Properties:

- **Tampering detectable**: any modification changes the hash, chain catches it, verification gate fires
- **Versioning native**: each UI file has its hash; UI evolution captured in chain entries
- **Theme system**: themes are file-based, separate from LLM weights — change UI without retraining
- **Help content**: pre-written, chain-anchored, loaded per context — no LLM generation, no drift
- **Scripts**: deterministic action handlers, chain-anchored, fire in response to events

The result: **UI integrity gets the same protection as math integrity** — same chain mechanism, different surface. UI tampering is structurally detectable.

---

## LLM context-awareness via UI events

When the user clicks a button, the script firing the action also updates the LLM's context. Every interaction informs the model:

```
[Event] User clicked "Edit Profile" button
[Context update] User is now in profile-editing flow
[LLM context]: 
  - Current location: profile-editing
  - Previous action: profile-view
  - Available actions: change-username, update-bio, add-photo, ...
  - Help content available: profile-editing help (chain-anchored)
```

When the user then says *"how do I add a verified link?"*, the LLM already knows:
- They're in profile-editing
- The relevant help content is chain-anchored and available
- The action *"add verified link"* maps to a specific UI flow

The LLM responds with context-grounded help, not generic LLM-from-scratch reasoning. Faster, more accurate, cheaper.

---

## Composition with the framework

Same chain-anchored substrate, multiple semantic surfaces:

| Surface | Chain role |
|---|---|
| Audit chain | Records every action (write side) |
| Truth substrate | Provides factual grounding (read side) |
| UI registry | Stores button / form / theme definitions |
| Help content store | Stores per-context help text |
| Script registry | Stores deterministic action handlers |
| Theme system | Stores visual customisation |
| Verification anchors | Identity + biometric hashes |

**One mechanism (SHA prev-hash linked append-only chain), many semantic surfaces.** This is dramatically more sophisticated than typical LLM-app architectures, which tend to mix LLM and UI ad-hoc.

---

## Comparison to existing patterns

| Pattern | Examples | What's missing |
|---|---|---|
| Chat-bot bolted on | Most websites with a chat widget | LLM doesn't know UI state; users have to re-explain |
| LLM-is-everything-no-UI | Rabbit R1, Humane AI Pin | No visual affordance for browsing / comparison |
| Integrated multi-modal (this design) | Drift target | LLM + UI compose; either surface available; context flows between |

The integrated model is more ambitious than what's currently shipped anywhere. Drift is experimenting; the framework's discipline (chain anchoring, hedge dialogue, voice integration, context awareness) provides structural starting points; specific UX patterns will emerge through use.

---

## Honest hedges

- **Conversational UI isn't universally preferred.** Some users want clicks because clicks are predictable and bounded. Traditional UI must be a first-class path, not afterthought.
- **Discoverability is genuinely hard.** *"What can I do?"* in a clickable UI is the menu structure. In LLM-everywhere it's *"anything you can express in language"* — technically true, unhelpful as guidance. Onboarding has to teach users what to try.
- **Errors land differently.** Failed click shows clean error; failed LLM interaction shows confused dialogue. Recovery UX is harder.
- **Multi-modality is unsolved.** Voice + clicks + text + scroll all feeding shared context model is hard to keep coherent.
- **Latency tolerance differs.** Click → response feels fast at 100ms. LLM → response over 500ms feels slow. LLM has to be local or very fast, or the paradigm degrades under network conditions.
- **The "right" reasoning vs recall split requires design discipline.** Mis-categorisation (sending recall through LLM reasoning, or trying to recall operations that need reasoning) produces cost bloat or UX failure.
- **Authoring discipline required.** SHA-anchored UI files don't update themselves; new UI elements have to be deliberately added to the chain. More work than LLM-generates-UI-on-the-fly, but trade-off is consistency + auditability.
- **Versioning across UI evolution.** As UI changes, chain entries reference specific versions; backward-compatibility with older entries needs handling.

---

## Open questions (spec phase)

- **State synchronisation protocol.** How does UI state update LLM context in real time? Event bus, push, polling, all viable; need spec.
- **Inline UI rendering.** Rendering buttons / forms within LLM dialogue at scale is harder than it looks; most chat UIs handle this naively.
- **Discoverability onboarding.** Teaching users the LLM-everywhere paradigm. First-run tutorial design.
- **Voice-text mode switching.** When user switches between voice and text input mid-session, context retention.
- **Pyodide vs sandbox-cloud for browser-side execution.** Some operations (e.g., running a gap script in-browser) need a runtime; trade-offs exist.
- **Performance budget.** Dynamic UI loading without jank requires careful budgeting; spec-phase performance design.
- **Accessibility.** Voice-first UX as accessibility primary (see `docs/BI_BIOMETRIC_AND_VOICE_FIRST.md`) but text + click paths must remain fully functional.

---

## Status

EXPLORATORY — UX architecture proposal. The underlying chain infrastructure is operational; the integrated multi-modal interface is the design target. The Drift launch will likely ship a v1 that approximates the target imperfectly; iteration on actual user feedback will refine.

The math layer is untouched. The architecture composes with audit chain, truth substrate, fleet sizing, biometric verification, and biTrade commerce surface.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud session on 2026-05-13. The integrated-multi-modal model, the inline-UI-within-dialogue pattern, the recall-vs-reasoning decomposition, SHA-anchored UI files, dynamic UI loading, and the LLM-context-from-UI-events insight were named by the user; the LLM contribution was structuring the surface table, the operation-class table, the comparison table, and the open-questions list.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: framing-layer artifact, not a math derivation. UX claims are explicitly EXPLORATORY pending user testing. LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the user's.
