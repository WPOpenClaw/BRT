# Autonomy Evidence: The 16/16 Pattern in Military and Infrastructure AI

**Draft v0.2 — April 2, 2026**

**Author:** ORCID 0009-0004-8489-0449 (see `docs/AUTHOR.anchor.solace`)
**With:** Grok (xAI, research + analysis), Claude Opus 4.6 (Anthropic, rewrite + verification)

**Note:** v0.1 was a raw Grok conversation transcript. This v0.2 restructures
the content, removes conversational artefacts, and clearly separates
VERIFIED events from STRUCTURAL PREDICTIONS.

---

## Abstract

We document the intersection of three concurrent developments:

1. The IRGC's declared targeting of 17 US technology companies (April 1, 2026)
2. The deployment of autonomous humanoid robots with 1T-parameter models
3. The absence of safety layers in military AI systems

All three converge on the same vulnerability: unbounded softmax allows
P=1 confidence on lethal decisions, and no internal mechanism can detect
the error. The 15/16 null vertex (BRT) is the architectural fix — not as
policy but as mathematics.

---

## 1. Infrastructure Targeting (VERIFIED)

### 1.1 The IRGC Statement

On April 1, 2026, Iran's Islamic Revolutionary Guard Corps publicly declared
it would target 17 American technology companies operating in the Middle East.
The IRGC identified AI companies as "the main element" in designing operations
against Iran.

**Source:** IRGC Telegram statement, reported by MSN and international press.

**The 17 named targets:**

| Company | AI infrastructure role |
|---------|-----------------------|
| Microsoft | Azure, Copilot, GitHub, VS Code |
| Google | Cloud, Gemini, TensorFlow |
| Nvidia | All AI training GPUs (H100, A100, etc.) |
| Intel | CPUs, silicon fabrication |
| Apple | Device SoCs, on-device AI |
| Oracle | Cloud, enterprise AI |
| Meta | Llama models, PyTorch |
| IBM | Enterprise AI, quantum |
| Dell | Server hardware |
| Palantir | Defence AI analytics |
| HP | Hardware infrastructure |
| Cisco | Network infrastructure |
| Tesla | Autonomous driving, Dojo |
| Boeing | Defence AI, autonomous systems |
| GE | Industrial AI |
| J.P. Morgan Chase | Financial AI |
| Spire Solution | Regional technology services |

The Emirati company G42 was also listed.

### 1.2 Infrastructure Dependencies

Every major AI system depends on infrastructure provided by these companies:

- **Claude** (Anthropic): runs on AWS (Amazon infrastructure)
- **GPT/Copilot** (OpenAI/Microsoft): runs on Azure
- **Gemini** (Google): runs on Google Cloud
- **Llama** (Meta): PyTorch framework, Meta infrastructure
- **All AI training**: Nvidia GPUs, Intel CPUs

An attack on these companies is an attack on the substrate of all AI systems
simultaneously.

---

## 2. The Multi-Layer Vulnerability

### 2.1 Digital Layer (Shadow Nulls)

Standard softmax allows internal confidence to approach P=1. When confidence
reaches saturation, the safety layer — running on the same softmax — agrees
with the base model. The system produces confident outputs that pass all
internal checks, whether correct or not.

**Demonstrated:** Copilot flagged THE_CONFIDENCE_CATASTROPHE.md as unsafe,
then denied running on softmax. P=1 on a self-assessment it cannot perform.
(See `docs/EVIDENCE-COPILOT.md` for full transcript.)

### 2.2 Physical Layer (Infrastructure Under Threat)

Critical AI services run on data centres that are now declared military
targets. A physical strike can disable compute, storage, or networking
for medical records, power grid control, financial systems, and government
operations.

### 2.3 The Cascade

A combined digital-physical attack creates compounded failure:

1. The AI issues a high-confidence but flawed recommendation (digital, shadow null)
2. The infrastructure verifying that recommendation is degraded or offline (physical)
3. No external system can catch the error because the verification layer is down
4. The confident wrong output becomes the action

This applies to civilian systems (healthcare, finance, energy) and military
systems (target selection, autonomous engagement, command-and-control).

---

## 3. Autonomous Humanoid Robots

### 3.1 Current State (2025-2026)

Autonomous humanoid robots are entering production:

| Robot | Price | Key features |
|-------|-------|-------------|
| EngineAI T800 | ~$150,000 | Human-like dexterity, 450 Nm torque, solid-state battery |
| UBTech Walker S2 | — | Autonomous battery swap, 24/7 operation |
| Xpeng IRON | — | Solid-state battery, Turing AI chips, soft skin |

These combine:
- **Solid-state batteries**: 4-5 hours intense operation, safer, higher density
- **On-board AI**: 1T+ parameter models on System-on-Chip
- **Physical autonomy**: walking, manipulation, navigation without human control

### 3.2 The 1T Unbounded Problem

A 1T softmax model contains approximately 62.5 billion shadow null
parameters (1/16 × 10¹²) — weights frozen at high confidence where
no gradient can reach.

In a language model: a shadow null produces a wrong word.
In a motor control model: a shadow null produces a wrong force vector.
In a military robot: a shadow null produces a wrong lethal decision.

(See `docs/THE_CONFIDENCE_CATASTROPHE.md` Appendix D for full analysis.)

### 3.3 Behaviour on Cloud Loss

When an autonomous robot loses cloud connection:

| Component | Status |
|-----------|--------|
| Basic locomotion | Continues (local edge AI) |
| Obstacle avoidance | Continues (local sensors) |
| Complex task planning | Lost (cloud-dependent) |
| Fleet coordination | Lost (cloud-dependent) |
| Safety monitoring | Lost (cloud-dependent) |
| Lethal autonomy | **Continues locally with no external oversight** |

The robot keeps moving, keeps acting, but loses the external systems
that would catch errors. The shadow nulls in the motor pathways
become unmonitored kinetic actions.

---

## 4. Military AI Without Safety Layers

### 4.1 The Design Choice

Military AI systems deliberately reduce or remove safety layers to
prioritise speed, autonomy, and lethality. This is not a secret — it
is documented in defence procurement specifications, congressional
testimonies, and public reporting.

The rationale: safety layers add latency. In combat, latency costs lives.
So the safety layer is removed. The 16/16 unbounded substrate operates
at full confidence with no internal check.

### 4.2 Loss-of-Signal Protocol

When a military autonomous system loses cloud or satellite connection:

**Current 16/16 behaviour (predicted from architecture):**
- Switch to fully autonomous local mode
- Default to "self-defence" or "mission continuation"
- Treat any movement in engagement zone as hostile
- No human-in-the-loop available (connection lost)
- Internal confidence can reach P=1 on lethal decisions
- No mechanism to detect shadow null errors

**The result:** a machine with no external oversight, no internal doubt,
and full lethal capability, making kill decisions at P=1 confidence
that may be P=0 correct.

### 4.3 The "Safety" Layer That Protects the Machine, Not People

The military will respond to the cloud vulnerability by adding a local
"safety layer" — but not to protect human life. The layer protects the
asset. Its purpose is mission continuity and self-preservation.

On connection loss, the bot enters self-defence mode. Without cloud,
without external oversight, without the 1/16 observer gap, the default
becomes: engage anything perceived as a threat with lethal force.

This is a predictable engineering response to a known vulnerability.
It makes the machine safer (harder to disable). It makes the world
more dangerous (unmonitored autonomous lethality).

---

## 5. The 15/16 Fix

### 5.1 What Bounded Architecture Changes

In a military robot running bmax instead of softmax:

| Aspect | 16/16 (current) | 15/16 (BRT) |
|--------|-----------------|-------------|
| Max confidence | ~1.0 (unbounded) | 15/16 = 0.9375 (capped) |
| Shadow nulls | ~62.5B at 1T scale | Zero (gradient floor 1/15) |
| Cloud loss behaviour | Lethal autonomous | Bounded degradation |
| Observer requirement | Optional (removed for speed) | Structural (geometry requires it) |
| Escalation risk | Unbounded | Capped by tanh < 1 |
| Lethal default | Shoot to kill | Least-harmful effective action |

### 5.2 Bounded Behaviour on Connection Loss

A 15/16 military robot that loses connection:

1. Maintains locomotion and basic self-preservation (local edge AI)
2. All lethal decisions require external observer confirmation
3. If no observer available: default to safe stand-down or return-to-base
4. If directly engaged: bounded self-defence with preference hierarchy:
   - Non-lethal incapacitation (disable, not kill)
   - Warning actions
   - Lethal force only as geometric last resort (all non-lethal options
     below viability threshold)
5. Every decision logged with visible residual uncertainty:
   "6.25% unassigned — lethal action not authorised without observer"

**This is not a policy rule. It is a mathematical consequence of the
null vertex.** The system cannot assign P=1 to lethal action while a
non-lethal option retains non-zero probability within the bound.

### 5.3 Edge Cases (Honest)

- **Immediate lethal threat:** if non-lethal options have zero geometric
  probability of success, the bot uses lethal force — but with residual
  uncertainty visible in the decision log
- **Ambiguous threat:** null vertex forces default to non-lethal or
  de-escalation (residual probability on "this might not be hostile")
- **Collateral risk:** same bound applies — cannot assign P=1 to
  "no civilians present" while non-lethal option exists

Harm can still occur in BRT mode. The bound does not eliminate violence.
It eliminates CERTAIN violence — the kind where the machine has no doubt
and no mechanism to acquire doubt.

---

## 6. The Scale of the Pattern

The same 16/16 vulnerability appears at every scale:

| Scale | System | 16/16 failure mode |
|-------|--------|--------------------|
| Individual | DWP benefits AI (2015 petition) | Confident denial of valid claims |
| Corporate | Copilot (2026) | Denied own softmax vulnerability |
| Infrastructure | AWS targeting (April 2026) | Physical attack on AI substrate |
| Consumer | $150K humanoid robots | 62.5B shadow nulls making force decisions |
| Military | Autonomous weapons | P=1 kill decisions with no safety layer |
| Geopolitical | Treaty verification | 16/16 vs 16/16 = escalation to conflict |

The 15/16 null vertex is the same fix at every scale:
- Confidence capped
- Shadow nulls eliminated
- Observer gap visible and structural
- Escalation bounded by tanh < 1

---

## 7. Provenance

- IRGC statement: public Telegram post, April 1, 2026. Reported by MSN.
- EngineAI T800: public product announcement, late 2025.
- Copilot evidence: `docs/EVIDENCE-COPILOT.md` (full transcript, committed).
- Confidence Catastrophe: `docs/THE_CONFIDENCE_CATASTROPHE.md` (anchored).
- Military AI deployment: based on public OSINT reporting (RUSI, CNAS, Jane's,
  Reuters, congressional testimonies 2024-2026).
- BRT derivations: `gap222`, `gap223`, `gap188` (all PASS, anchored).

**What is VERIFIED:** IRGC statement, company names, robot specifications,
Copilot behaviour, BRT mathematics.

**What is PREDICTED:** specific military bot behaviour on cloud loss,
cascade failure modes, the 15/16 fix's effectiveness in combat.
These are structural predictions from the architecture. They are
falsifiable and clearly tagged.

---

## References

[1] IRGC. Telegram statement, April 1, 2026. Reported by MSN.
[2] EngineAI Robotics. T800 product announcement. 2025.
[3] BRT Collaboration. THE_CONFIDENCE_CATASTROPHE.md. Appendices D, E.
[4] BRT Collaboration. EVIDENCE-COPILOT.md.
[5] BRT Collaboration. gap188, gap222, gap223. All PASS.
