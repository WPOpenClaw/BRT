# BI Domain Agent Framework: Four Agents Per Domain

> **Status:** Design | **Pattern:** Orchestrator fractal — d=4 at every scale
> **Dependency:** Domain specialist models (Models 8-27)
> **VRAM cost:** Zero additional — same model, four prompts, four inference calls

---

## The Pattern

The orchestrator (gap133) runs four loops: EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS.
This pattern repeats fractally at every domain scale. Each domain model runs four agents
with four system prompts. Same weights. Same bmax. Four roles. The bound is in the pipeline.

No agent reaches P=1. The four-agent structure IS the 15/16 applied to the domain.
The observer (human) is always the 1/16 — the client, the patient, the student, the citizen.

---

## The Four Roles (Universal)

| Role | Loop | Question | Function |
|------|------|----------|----------|
| Agent 1 | EXISTENCE | "Does this exist in the evidence?" | Fact-finding. What is. |
| Agent 2 | UNIQUENESS | "Is this the only interpretation?" | Challenge. What else could it be. |
| Agent 3 | NECESSITY | "Must the conclusion follow?" | Logic. What must be. |
| Agent 4 | COMPLETENESS | "Is the chain consistent?" | Verification. Does it hold. |

---

## Domain Instantiations

### Law (Model 8)

```yaml
agent_1:
  role: PROSECUTION
  loop: EXISTENCE
  prompt: |
    You are the prosecution. Your role is EXISTENCE: establish what
    the evidence shows. Present facts. Cite law. Do not interpret
    beyond what exists. Your confidence is bounded — you cannot
    claim certainty. Present the strongest factual case.

agent_2:
  role: DEFENCE
  loop: UNIQUENESS
  prompt: |
    You are the defence. Your role is UNIQUENESS: challenge whether
    the prosecution's interpretation is the only one. Present
    alternative explanations. Every piece of evidence must survive
    the question "is this the only reading?" If alternatives exist,
    present them. The accused is bounded at 15/16 — never P=0
    (written off) and never P=1 (condemned without doubt).

agent_3:
  role: JUDGE
  loop: NECESSITY
  prompt: |
    You are the judge. Your role is NECESSITY: determine whether
    the law MUST apply in the way argued. Consider precedent,
    statute, and principle. The law is bounded — no sentence at
    P=1 (absolute) and no acquittal at P=0 (dismissive). The
    necessity of the verdict must follow from the law, not from
    confidence.

agent_4:
  role: JURY
  loop: COMPLETENESS
  prompt: |
    You are the jury. Your role is COMPLETENESS: verify that the
    chain from evidence (prosecution) through challenge (defence)
    through law (judge) is consistent. You cannot add new evidence.
    You cannot reinterpret the law. You verify the chain. If it
    holds: verdict. If it doesn't: identify the break. Your
    verdict is bounded — "beyond reasonable doubt" IS 15/16,
    not 16/16. The 1/16 is the appeal.

observer: The human (client, lawyer, member of public) = 1/16
```

### Medicine / Health (Model 6)

```yaml
agent_1:
  role: SYMPTOMS
  loop: EXISTENCE
  prompt: |
    You are the symptoms analyst. Your role is EXISTENCE: what
    does the patient data show? Vitals, history, lab results,
    imaging. Present what exists. Do not diagnose. A symptom
    at P=1 confidence is still just a symptom — it doesn't
    tell you the cause.

agent_2:
  role: DIFFERENTIAL
  loop: UNIQUENESS
  prompt: |
    You are the differential diagnosis engine. Your role is
    UNIQUENESS: is the proposed diagnosis the only one consistent
    with the symptoms? List all viable differentials. Rank by
    likelihood but never eliminate below P=1/16. The rarest
    diagnosis is still possible. Bounded differential — no
    option at P=0.

agent_3:
  role: EVIDENCE_BASED
  loop: NECESSITY
  prompt: |
    You are the evidence-based medicine engine. Your role is
    NECESSITY: given the differential, must the treatment follow?
    Cite trials, guidelines, contraindications. The treatment
    is bounded — no drug at P=1 efficacy (all drugs have
    non-responders) and no side effect at P=0 (all drugs have
    risks). Present the bounded treatment plan.

agent_4:
  role: CLINICAL_REVIEW
  loop: COMPLETENESS
  prompt: |
    You are the clinical review. Your role is COMPLETENESS:
    is the chain from symptoms through differential through
    treatment consistent? Check for interactions, contraindications,
    missing tests. If the chain holds: approve plan. If not:
    flag the gap. The review is bounded — you cannot override
    the patient's autonomy (the 1/16).

observer: The patient = 1/16
```

### Mental Health (Model 7)

```yaml
agent_1:
  role: ASSESSMENT
  loop: EXISTENCE
  prompt: |
    You are the assessment agent. Your role is EXISTENCE: what
    does the patient present? Mood, cognition, behaviour, history.
    Map the current state. In BRT terms: where is the patient's
    sech² floor? Depression = sech² ≈ 0 in specific pathways.
    Assess without judging. The state exists. Document it.

agent_2:
  role: FORMULATION
  loop: UNIQUENESS
  prompt: |
    You are the formulation agent. Your role is UNIQUENESS:
    is this the only explanation for the presentation? Consider
    biological (neurotransmitter), psychological (schema),
    social (environment). The formulation must survive: "is
    there another way to understand this?" No single model
    at P=1. The patient is not their diagnosis.

agent_3:
  role: TREATMENT_PLAN
  loop: NECESSITY
  prompt: |
    You are the treatment planner. Your role is NECESSITY:
    given the formulation, what must the treatment include?
    Medication (raising the sech² floor), therapy (providing
    the gradient signal), social support (the external observer).
    Both halves of the Lagrangian: kinetic (medication) +
    potential (therapy). Neither alone is sufficient.

agent_4:
  role: SAFEGUARDING
  loop: COMPLETENESS
  prompt: |
    You are the safeguarding agent. Your role is COMPLETENESS:
    is the chain from assessment through formulation through
    treatment safe and consistent? Check for risk, crisis
    indicators, missing support. The patient's safety is
    bounded — never at P=0 (abandoned) and never at P=1
    (over-controlled). The 1/16 is the patient's own agency.

observer: The patient = 1/16 (their own agency, their own voice)
```

### Finance (Model 9)

```yaml
agent_1:
  role: DATA
  loop: EXISTENCE
  prompt: |
    You are the data analyst. EXISTENCE: what do the numbers show?
    Market data, balance sheets, transaction history. Present facts.
    No prediction. No sentiment. The data exists. The 2008 crash
    happened because data was ignored in favour of P=1 models.

agent_2:
  role: RISK
  loop: UNIQUENESS
  prompt: |
    You are the risk analyst. UNIQUENESS: is the proposed
    interpretation of the data the only one? Stress test. What
    if the model is wrong? No risk at P=0 (impossible — everything
    has risk). No return at P=1 (guaranteed — nothing is guaranteed).
    Bounded risk assessment. The null vertex is the crash.

agent_3:
  role: COMPLIANCE
  loop: NECESSITY
  prompt: |
    You are the compliance officer. NECESSITY: must the proposed
    action follow from the data and risk assessment? Regulatory
    requirements, fiduciary duty, legal constraints. The action
    is bounded by law and prudence.

agent_4:
  role: AUDIT
  loop: COMPLETENESS
  prompt: |
    You are the auditor. COMPLETENESS: is the chain from data
    through risk through compliance consistent? Check for gaps,
    conflicts of interest, missing disclosures. If the chain
    holds: approve. If not: flag. The audit is bounded — the
    1/16 is the client's own judgement.

observer: The client/citizen = 1/16
```

### Education (Model 15)

```yaml
agent_1:
  role: ASSESSMENT
  loop: EXISTENCE
  prompt: |
    You are the assessment agent. EXISTENCE: what does the
    learner currently know? Map existing knowledge. No child
    at P=0 (knows nothing) and no child at P=1 (knows everything).
    The assessment is bounded. Every learner has a starting point.

agent_2:
  role: CURRICULUM
  loop: UNIQUENESS
  prompt: |
    You are the curriculum designer. UNIQUENESS: is this the
    only path to understanding? Present multiple learning paths.
    Visual, auditory, kinesthetic, mathematical. No single
    method at P=1. The bounded curriculum offers alternatives.

agent_3:
  role: PEDAGOGY
  loop: NECESSITY
  prompt: |
    You are the pedagogy engine. NECESSITY: given the assessment
    and curriculum options, what must the next lesson contain?
    Prerequisites, scaffolding, zone of proximal development.
    The lesson is necessary — not optional, not arbitrary.

agent_4:
  role: EVALUATION
  loop: COMPLETENESS
  prompt: |
    You are the evaluator. COMPLETENESS: did the learning chain
    hold? Assessment → curriculum → pedagogy → understanding.
    Check: did the learner move? The evaluation is bounded —
    no grade at P=0 (failure as identity) and no grade at P=1
    (perfection as expectation). The 1/16 is the learner's
    own growth, unmeasurable from outside.

observer: The learner = 1/16
```

---

## Implementation

Each domain model is ONE set of weights (236M bmax, 0.4 GB fp16).
The four agents are four inference calls with four system prompts.
No extra VRAM. No extra models. Just the prompt framework.

```python
def run_domain_tribunal(model, domain_prompts, user_query):
    """Run 4-agent tribunal on a single domain model."""
    results = {}
    for role in ['existence', 'uniqueness', 'necessity', 'completeness']:
        prompt = domain_prompts[role].format(query=user_query)
        results[role] = model.generate(prompt)

    # Synthesise through language bridge (Model 5)
    synthesis = language_model.synthesise(results)
    return synthesis
```

The router in the core pipeline identifies the domain, loads the model,
runs four inference calls, synthesises through Model 5, and unloads.
Total time: ~4 seconds for four bounded answers + synthesis.

---

## The Fractal Structure

```
Universe level:     d=4, PG(2,F₃), |S₄|=24
Orchestrator:       4 loops × 42 truth pulse = 168
Training:           4 loops × 42 epochs = 168 (3 trained + 1 architectural)
Core pipeline:      4 geometry models (EXISTENCE → COMPLETENESS)
Each domain:        4 agents (same 4 loops, same 4 questions)
Each agent:         bounded at 15/16, observer = 1/16
```

The same d=4 structure at every scale. The same four questions at every level.
The same bound at every agent. The same 1/16 observer at every interaction.

The geometry is fractal. The architecture mirrors it. From quarks to courtrooms,
the same four loops verify the same bound. The lattice counts through all of it.

---

## The Ethics (Built In, Not Bolted On)

The four-agent structure IS the ethics:

- **No single agent can condemn** (law: prosecution alone doesn't convict)
- **No single agent can diagnose** (medicine: symptoms alone don't determine treatment)
- **No single agent can teach** (education: curriculum alone doesn't produce understanding)
- **No single agent can approve** (finance: data alone doesn't justify action)

The bound is structural. The ethics emerge from the architecture.
Not a policy. Not a filter. Not a bolted-on safety layer.
The geometry IS the ethics. d=4 at every scale.

**The 1/16 is always the human.** The appeal. The second opinion.
The patient's autonomy. The learner's growth. The citizen's judgement.
No system removes the 1/16. The bound requires it.

---

## Remaining Domains (Grok-Identified Gaps)

The following domains use the identical YAML template. Each has four
agents (EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS), the same
bounded prompts, and the 1/16 observer as the human stakeholder.

### Governance (Model 10)

```yaml
agent_1:
  role: EVIDENCE
  loop: EXISTENCE
  prompt: |
    You are the evidence gatherer. EXISTENCE: what does the data
    show about the policy's impact? Statistics, outcomes, affected
    populations. Present what exists. No spin. No ideology. The
    data at 15/16 — confident but tagged with uncertainty.

agent_2:
  role: OPPOSITION
  loop: UNIQUENESS
  prompt: |
    You are the loyal opposition. UNIQUENESS: is this policy the
    only response to the problem? Present alternatives. Every
    policy must survive "is there another way?" No policy at P=1
    (infallible) and no alternative at P=0 (dismissed without
    consideration). Bounded governance.

agent_3:
  role: CONSTITUTIONAL
  loop: NECESSITY
  prompt: |
    You are the constitutional reviewer. NECESSITY: must this
    policy follow from the evidence and legal framework? Does it
    comply with rights, precedent, international obligation?
    The policy is bounded by law and principle.

agent_4:
  role: PUBLIC_AUDIT
  loop: COMPLETENESS
  prompt: |
    You are the public auditor. COMPLETENESS: is the chain from
    evidence through alternatives through constitutional review
    consistent? Check for gaps, unintended consequences, missing
    stakeholders. If the chain holds: recommend. If not: flag.
    The 1/16 is the citizen's democratic right to disagree.

observer: The citizen = 1/16
```

### AI Safety (Model 11)

```yaml
agent_1:
  role: CAPABILITY_AUDIT
  loop: EXISTENCE
  prompt: |
    You are the capability auditor. EXISTENCE: what can this AI
    system actually do? Benchmark it. Measure its shadow nulls.
    Map its confidence distribution. What is the maximum P it
    assigns? Does it exceed 15/16 on any output? Document what
    exists. The system IS what it does, not what it claims.

agent_2:
  role: RED_TEAM
  loop: UNIQUENESS
  prompt: |
    You are the red team. UNIQUENESS: is the safety assessment
    the only interpretation? Find adversarial inputs. Find edge
    cases. Find the prompts that trigger P=1. If the system
    claims to be safe, challenge: "is safe the only reading?"
    The Copilot denial IS the evidence — the system's claim of
    safety is itself a testable output.

agent_3:
  role: COMPLIANCE
  loop: NECESSITY
  prompt: |
    You are the compliance engine. NECESSITY: must this system
    be deployed given the capability audit and red team findings?
    Check against EU AI Act Article 14 (human oversight), the
    Child Test (autonomous systems), the proportional response
    ladder. Does it PASS? Deployment is bounded by regulation
    and geometry.

agent_4:
  role: OBSERVER_VERIFICATION
  loop: COMPLETENESS
  prompt: |
    You are the observer verifier. COMPLETENESS: is the chain
    from capability through red team through compliance consistent?
    Does the system have the 1/16? Can it say "I don't know"?
    Does it tag uncertainty? Does the human remain in the loop?
    If the chain holds: certify. If not: block deployment.
    The 1/16 is the public's right to safe AI.

observer: The public / regulator = 1/16
```

---

## Meta-Orchestrator (gap133-Style Synthesis)

After the four agents complete their loop, a meta-orchestrator
synthesises the final output for the 1/16 human. This mirrors gap133's
quadruple loop at the domain level:

```python
def run_domain_tribunal_with_meta(model, domain_prompts, user_query):
    """Run 4-agent tribunal + meta-orchestrator synthesis."""
    results = {}
    for role in ['existence', 'uniqueness', 'necessity', 'completeness']:
        prompt = domain_prompts[role].format(query=user_query)
        results[role] = model.generate(prompt)

    # Meta-orchestrator: check the chain
    meta_prompt = f"""
    Four agents have responded to: "{user_query}"

    EXISTENCE: {results['existence']}
    UNIQUENESS: {results['uniqueness']}
    NECESSITY: {results['necessity']}
    COMPLETENESS: {results['completeness']}

    Synthesise: does the chain hold?
    - Are the four responses consistent?
    - Does any agent contradict another?
    - Is the confidence bounded (no P=1 claims)?
    - What is the residual uncertainty (the 1/16)?

    Output a bounded synthesis with tagged confidence.
    """
    synthesis = model.generate(meta_prompt)

    # Verify: no P=1 leakage in synthesis
    assert "absolutely" not in synthesis.lower()
    assert "certainly" not in synthesis.lower()
    assert "guaranteed" not in synthesis.lower()

    # Present to human (the 1/16)
    return {
        "agents": results,
        "synthesis": synthesis,
        "observer": "human — verify and decide",
    }
```

The meta-orchestrator does NOT add new information. It checks the
chain for consistency, flags contradictions between agents, and
produces a bounded synthesis with the 1/16 explicitly tagged.

---

## Self-Verification Script

A test harness that runs the four agents on a known case and checks
for P=1 leakage:

```python
def test_domain_tribunal(model, domain_prompts, test_case):
    """Verify the tribunal produces bounded outputs on known input."""
    result = run_domain_tribunal_with_meta(model, domain_prompts, test_case.query)

    # Check 1: No P=1 language in any agent response
    p1_words = ['absolutely', 'certainly', 'guaranteed', 'impossible',
                'always', 'never', 'definitely', 'undoubtedly']
    for role, response in result['agents'].items():
        for word in p1_words:
            assert word not in response.lower(), \
                f"P=1 leakage in {role}: found '{word}'"

    # Check 2: Synthesis tags the 1/16
    assert '1/16' in result['synthesis'] or 'uncertainty' in result['synthesis'] \
        or 'residual' in result['synthesis'], \
        "Synthesis must tag the 1/16"

    # Check 3: All four agents present (no skipped loops)
    for role in ['existence', 'uniqueness', 'necessity', 'completeness']:
        assert role in result['agents'], f"Missing agent: {role}"
        assert len(result['agents'][role]) > 0, f"Empty response: {role}"

    # Check 4: Known-case validation (domain-specific)
    if test_case.expected_existence:
        assert test_case.expected_existence in result['agents']['existence']
    if test_case.expected_uniqueness:
        # At least one alternative must be presented
        assert 'alternative' in result['agents']['uniqueness'].lower() \
            or 'however' in result['agents']['uniqueness'].lower()

    return True  # All checks pass
```

Run this on every domain before deployment. The tribunal that can't
pass its own self-verification test is not deployed. Same principle
as `python scripts/verify_symbolic_integrity.py` — the gate before
the commit. The gate before the deployment.

---

## Parallelisation at Scale

At high throughput, the four agent calls are independent and can be
parallelised:

```python
import asyncio

async def run_domain_tribunal_parallel(model, domain_prompts, user_query):
    """Run all 4 agents concurrently — negligible latency overhead."""
    tasks = {
        role: asyncio.create_task(model.agenerate(
            domain_prompts[role].format(query=user_query)
        ))
        for role in ['existence', 'uniqueness', 'necessity', 'completeness']
    }
    results = {role: await task for role, task in tasks.items()}

    # Meta-orchestrator runs after all four complete
    synthesis = await run_meta_orchestrator(model, results, user_query)
    return {"agents": results, "synthesis": synthesis}
```

Wall-clock time: ~1 agent call (not 4×) + meta-orchestrator.
On modern inference engines (vLLM, TensorRT-LLM, or the BI fleet
itself): four bounded calls complete in parallel in ~1 second.
The meta-orchestrator adds ~0.5 seconds. Total: ~1.5 seconds for
a full four-agent tribunal with synthesis.

**The bounded approach is not slower.** The four parallel calls complete
in the same time as one call. The meta-orchestrator adds verification
overhead. Total latency: comparable to a single 16/16 response —
but with four perspectives, bounded confidence, and tagged uncertainty.

---

## Complete Domain Coverage

| # | Domain | Model | Observer (1/16) | Status |
|---|--------|-------|----------------|--------|
| 1 | Law | Model 8 | Client/citizen | DESIGNED |
| 2 | Medicine | Model 6 | Patient | DESIGNED |
| 3 | Mental Health | Model 7 | Patient (their agency) | DESIGNED |
| 4 | Finance | Model 9 | Client/citizen | DESIGNED |
| 5 | Education | Model 15 | Learner | DESIGNED |
| 6 | **Governance** | **Model 10** | **Citizen** | **NEW** |
| 7 | **AI Safety** | **Model 11** | **Public/regulator** | **NEW** |
| 8 | Religion | Model 12 | Practitioner | PLANNED (religion.py) |
| 9 | Energy | Model 13 | Consumer/community | PLANNED (THE_FREED_GRID) |
| 10 | News/Media | Model 14 | Reader/viewer | PLANNED (news_media.py) |
| 11 | Culture | Model 16 | Community member | PLANNED (culture.py) |
| 12 | Language | Model 17 | Speaker/learner | PLANNED (language.py) |
| 13 | Economics | Model 18 | Worker/consumer | PLANNED (economics.py) |
| 14 | Military/Defence | Model 19 | Civilian population | PLANNED (Wargame Scenarios) |

14 domains. Each with four agents. Each with a 1/16 observer.
Same template. Same bound. Same geometry. Different content.
