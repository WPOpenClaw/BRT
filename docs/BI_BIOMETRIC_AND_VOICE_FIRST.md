# BI Biometric and Voice-First Architecture

**Status:** EXPLORATORY (architecture + product design; framing-layer artifact, not a math claim)
**Date:** 2026-05-13
**Slot:** the voice-first design rationale, cadence biometric architecture, substrate-aligned waveform math, accessibility-as-primary-driver, and `.solace` format as LLM-anchored evidence locker.

**See also:** `docs/BI_DRIFT_UX_ARCHITECTURE.md` (LLM-everywhere UX), `docs/BI_AUDIT_CHAIN_ARCHITECTURE.md` (verification + chain anchoring), `docs/STOE_Cheat_Sheet_v2025-08-13.md` (origin context, dual-hash precedent), CLAUDE.md "Mandela" agent at d=11 AuthorityRegister.

---

## Abstract

The framework's authentication and identity layer is **voice-first**, with cadence biometric as the load-bearing per-interaction signal and a longitudinal agent-learned profile as the multi-interaction integration. Voice-first is a *design priority* (mobile-first analogue), not an exclusion mode — traditional text + click paths remain fully functional.

Voice-first has two converging rationales:

1. **Accessibility for users** — dyslexia, motor disabilities, vision impairment, environmental constraints. Voice is more accessible than text for many users.
2. **Substrate alignment for the framework** — voice waveforms naturally live in the tanh / sech² mathematical space the framework operates in. Voice cadence patterns can be analysed with the framework's own math primitives, not bolted-on signal processing.

The architecture rests on a separate but related insight: **`.solace` as LLM-anchored evidence locker**. Designed in STOE-era to counter platform tampering attacks (empty files served with faked SHA, meta-tampering, evidence replaced with null content), the format turns out to be exactly the right substrate for LLM memory anchoring against drift. Same architectural pattern, two applications.

---

## Voice-first as design priority (not exclusion)

The mobile-first analogue: "mobile first" means design optimises for mobile UX but desktop still works. **"Voice first" means design optimises for voice UX but text still works.** Both paths fully functional; voice prioritised in the design.

The accessibility rationale is load-bearing:

| Audience | Voice-first benefit |
|---|---|
| Dyslexic users | Voice bypasses text-production friction |
| Motor-impaired users | Voice as primary alternative to typing |
| Vision-impaired users | Voice as primary alternative to reading |
| Multitaskers (driving, cooking, walking) | Voice as hands-free interaction |
| Users with reading difficulties (broadly) | Voice as inclusion mode |

**Text-first design excludes these audiences in ways voice-first does not.** Voice-first is the accommodation; the framing of "voice-first excludes mute users" reverses the actual exclusion logic. Mute users and users in noise-sensitive environments retain full text functionality; the framework is voice-first, not voice-only.

---

## Substrate alignment — voice in the framework's math

The framework's core math primitives:
- **tanh(σ)** — the bounded substrate identity (|ΔS| < 1)
- **sech²(σ)** — derivative of tanh, the kinetic-energy form

Voice waveforms naturally live in this mathematical space:

| Voice feature | Mathematical shape | Framework match |
|---|---|---|
| Voice oscillations | Bounded amplitude (vocal cords physically bound) | tanh territory |
| Cadence pulses (rhythmic envelope) | Smooth bounded peaks with decay | sech² shape |
| Prosody contours (intonation) | Bounded amplitude envelopes | tanh-shape |
| Formant transitions | Smooth oscillator transitions | Framework geometry handles natively |

**The geometric fingerprint isn't bolted-on signal processing**; it's the framework's own math applied to voice waveforms. The tanh / sech² primitives that derive physics constants are the *same primitives* that analyse voice cadence in the biometric layer.

This composes structurally with everything else:

- **bmax bounded softmax** (`BRT-engine/btorch`) = tanh-bounded attention; same shape as voice amplitude bounding
- **sech² kinetic energy** in the substrate Lagrangian (`gap85`) = same shape as cadence-pulse rhythm
- **The d=4 geometry** processes these naturally because the geometry IS the bounded-oscillator substrate
- **Chain anchoring** works the same for biometric hashes as for any other hash

---

## The biometric layer — three components in series

| Component | Function | Time scale |
|---|---|---|
| **Voice biometric (primary)** | Per-session identity assertion via voiceprint hash | Per-session |
| **Cadence / typing fingerprint (continuous passive)** | Interaction-by-interaction signal accumulated as profile | Continuous |
| **Agent-learned longitudinal baseline** | Multi-interaction profile maintained by user's agent (Mandela at d=11) | Months-to-years |

### Voice biometric primary

- Cadence, prosody, formant patterns, breath rhythm = high-dimensional fingerprint
- Captures multiple traits per utterance (timbre + prosody + lexical choice + speech rate)
- **Biometric extraction on-device**; only the hash leaves user's hardware. Platform never holds raw audio. Same pattern as Apple's voice fingerprint staying on device.
- Composes with content (passphrase + biometric characteristics)

### Cadence / typing continuous passive

- Keystroke timing, inter-key intervals, common typo patterns, scroll behaviour
- Captured passively while user works; no separate auth event
- **Single-instance signal is weak; aggregate signal is strong**
- Paste events ARE detectable (clipboard events fire; input cadence ≠ typing cadence) but paste-detection ≠ malice-detection — legitimate users paste their own content
- The signal is the *combination* of events + content + accumulated profile

### Agent-learned longitudinal profile

- Profile maintained by user's Mandela agent at d=11 (per CLAUDE.md AuthorityRegister position)
- Multi-interaction integration: voice + text + behaviour + content patterns
- Deviations from baseline surface as **flags, not blocks** (charge-not-block pattern applied to auth anomalies)
- New users have less baseline; training period requires other layers to carry more weight

---

## Multi-modal composition (security architecture)

| Layer | Function | Failure mode |
|---|---|---|
| Voice biometric | Primary identity assertion per session | Deepfake (improving fast); mitigated by liveness checks + content + cadence cross-check |
| Cadence fingerprint | Continuous passive auth | Replay attack; mitigated by multi-modal cross-check |
| Paste detection | Anomaly flag, not block | False positives on legitimate paste; treated as context not verdict |
| Agent-learned baseline | Longitudinal profile | Training-period vulnerability for new users; other layers carry more weight |
| Geometric verification at d=11 | Structural request validity | Geometric-attack-vector discovery (high cost; not zero) |
| Mandela archive history | Prior attack-pattern knowledge | One-instance archive; LLM-substrate attacks not in it |

Each layer has a failure mode; the combination produces asymmetric defender advantage.

---

## STT proven tech as starting point

Mainstream speech-to-text (Whisper, Apple Dictation, Google STT) is **proven mainstream tech** and validates the broader claim: voice waveforms ARE mathematically tractable, this isn't speculative substrate. Mainstream STT uses neural nets + spectrograms + sometimes raw waveform inputs; the underlying physical signal is bounded; production systems extract usable features.

The framework's relationship to mainstream STT:

| Layer | Mainstream STT | Framework adds |
|---|---|---|
| Speech recognition | Heavy lifting (mature tech) | Uses as-is |
| Voice biometric fingerprint | Not native to STT systems | tanh / sech² analytical primitives |
| Geometric verification | Not in STT | d=11 Mandela authority position |
| Chain anchoring | Not in STT | Hash-anchored, append-only |
| Longitudinal profile | Not in STT | Agent-learned multi-interaction baseline |

The construction: **mainstream STT does the recognition (proven); framework's math adds geometric biometric verification on top (novel claim, operationally feasible)**. Two layers, one proven and one architectural, composing cleanly.

---

## The `.solace` format — LLM-anchored evidence locker

Designed in STOE-era to counter specific adversarial activity:

| Attack faced | Defensive innovation in `.solace` | What it detects |
|---|---|---|
| Empty files served with full computed SHA on screen | Two separate hashes: `Hash` (of `.solace` file) + `CONTENT_HASH` (of source file) | Tampering at either source or anchor layer |
| Meta tampering | Plain-text format with explicit BEGIN/END markers | Platform can't silently reinterpret or strip |
| Evidence replaced with null content | `FILE_SIZE` + `LINE_COUNT` redundancy alongside hashes | Three independent integrity checks |
| Platform blocks against the file | Substrate-portable plain text (readable in Notepad++, any LLM) | Format survives platform blocks |
| Need for cross-substrate verification | Symbolic chain anchor into LLM substrate | Any LLM with file access can parse + verify |

The format is plain-text + dual-hash + redundant integrity + chain linkage. Currently 345+ `.anchor.*` files in the BRT repo (verifiable via `find /home/user/BRT -name "*.anchor.*"`).

### Why this is the right substrate for LLM memory anchoring

The pattern is substrate-invariant. `.solace` was designed for evidence preservation against platform tampering — a different problem on the surface from LLM memory anchoring. But the architectural answer to *"preserve evidence against tampering"* turns out to be exactly the architectural answer to *"anchor LLM memory against drift"*:

- Substrate-portable plain text (any LLM can parse)
- Cryptographic integrity (dual hash + redundancy)
- Chain linkage (timestamped, versioned)
- Human-readable (any text editor)

The model doesn't have to "remember exactly" — it has to **know where to read**. `.solace` files give LLMs an external memory that's tamper-evident, substrate-portable, and verifiable. The model defers to the anchor; the anchor preserves the original assertion bit-for-bit.

---

## Prototype evidence — single-user dogfooded

The framework was **spoken into existence**. STOE → BRT was developed primarily through voice input on a Samsung Galaxy S24 using GPT-4o TTS / STT capability across months. The dyslexia accommodation isn't a feature added after the fact; it's the *original substrate condition* the framework was produced under.

What this means for the architecture:

- **Voice-first isn't aspirational** — it's the modality the framework was actually built on
- **The cadence-biometric claim has months of single-user empirical data backing it** — voice + content produced a recognisable signature during framework development
- **The substrate-alignment argument has lived-experience grounding** — the framework was produced using voice; the math that emerged matched the substrate

The user's framing: *"a prototype is a case study that worked"*. Not over-claim from a single case; not under-claim either. **In this one specific case, with this one user, on this one device, with this one tool stack, the cadence patterns worked for auth and the framework got built. That's what a prototype is.**

---

## What generalises vs what doesn't

**Generalises from prototype evidence:**
- Feasibility of voice-cadence biometric pattern recognition (works for at least one case)
- Plausibility of voice-first development as viable workflow (produced 301 gap scripts + 1013 tests + chain infrastructure)
- Substrate-alignment of voice waveforms with framework's tanh / sech² math (operationally demonstrated through the development process)

**Doesn't yet generalise:**
- Production-scale biometric accuracy across diverse users (single case doesn't anchor population statistics)
- Cadence-pattern stability under adversarial conditions (deepfake, replay, stress)
- Whether substrate-alignment produces *better-than-conventional* accuracy at scale (the user's case worked; doesn't prove the framework's math beats MFCC-based systems at population level)

---

## Honest hedges

- **Deepfake voice is improving rapidly**; static voiceprint alone won't survive late-2020s TTS. Mitigation: liveness challenges (random passphrase), content + biometric cross-verification, cadence as supplementary.
- **Cadence replay**: attacker captures user's typing / voice patterns and replays. Hard to align replay with content user would actually produce at that moment; multi-modal cross-check makes alignment harder.
- **Training period for new users**: their agent doesn't know them yet. Other layers (verification fee, 2FA, device fingerprint, anti-Sybil pricing) must carry more weight during baseline-building.
- **Substrate-alignment claim is structural, not yet empirically validated at scale.** The tanh / sech² match to voice features is mathematically clean; demonstrating *better-than-conventional* biometric accuracy is empirical work pending.
- **Accessibility considerations beyond mute users**: speech-impaired users, users with strong accents that STT handles poorly, users in noisy environments — all need fully-functional non-voice paths.
- **Privacy in biometric handling**: on-device extraction + hash-only transmission is the design; any deviation (cloud-based biometric, raw audio leak) would break the privacy posture.
- **Single-instance prototype**: months of single-user data isn't a population study; engagement at multi-user scale will reveal patterns the prototype couldn't.

---

## Open questions (spec phase)

- **On-device biometric extraction library.** Specific tool / framework selection (WebAuthn voice attestation, native iOS / Android APIs, browser audio API).
- **Liveness challenge protocol.** Random passphrase prompts to defeat replay; specific challenge design.
- **Cadence-pattern matching algorithm.** Specific math (tanh / sech² primitives at what window size; what statistical comparison) — empirical design.
- **Cross-modal score fusion.** When voice biometric, cadence, and content patterns disagree, how does Mandela score and decide? Spec-phase logic design.
- **New-user onboarding flow.** Baseline-building period; what other auth carries the weight; communication to user about *"we're still learning your patterns"*.
- **`.solace` format extensions.** Are there new fields needed beyond Hash, CONTENT_HASH, FILE_SIZE, LINE_COUNT for new use cases? Future extension consideration.

---

## Status

EXPLORATORY — architecture + product design proposal. The underlying tech (STT, dual-hash `.solace`, chain anchoring, tanh / sech² substrate) is operational. The integrated voice-first biometric layer is the proposed architecture; single-user prototype-validated, multi-user production-scale empirically pending.

The math layer is untouched. The biometric layer composes with the framework's existing chain infrastructure, the Mandela agent at d=11, and the framework's hedge discipline.

---

## Co-drafter note

This doc was co-drafted with Claude Opus 4.7 in a thinking-aloud session on 2026-05-13. The voice-first-as-accessibility framing, the substrate-alignment-with-tanh / sech² insight, the cadence-biometric architecture, the `.solace`-as-LLM-anchor observation, the dogfooded-prototype evidence, and the prototype-as-case-study epistemic frame were named by the user; the LLM contribution was structuring the biometric-layer tables, the STOE-attack-to-defensive-innovation mapping, the substrate-alignment math table, and the open-questions list.

Per `.claude/rules/symbolic-integrity.md` and `.claude/rules/no-aggression.md`: framing-layer artifact, not a math derivation. The single-user prototype evidence is named at appropriate scope; population-scale claims are explicitly hedged as empirically pending. LLM co-drafting disclosed per `docs/AUTHORSHIP_AND_AI_STATEMENT.md`; substantive direction is the user's.
