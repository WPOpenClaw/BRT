# AI → BI Terminology Mapping — The Complete Bounded Vocabulary

> **Purpose:** Book 2 uses BI terms exclusively. Every standard
> AI term has a BI equivalent. Each mapping is content — the
> explanation of WHY the BI term differs from the AI term IS a
> section of the book. The terms themselves are novel and become
> prior art on publication.
>
> **Rule:** Book 1 used AI terms (the reader's existing vocabulary).
> Book 2 introduces BI terms (the bounded equivalents). By Book 2's
> end, the reader thinks in BI, not AI.

---

## Formal definitions

> **Artificial Intelligence** /ˌɑːtɪˈfɪʃəl ɪnˈtɛlɪdʒəns/ *noun*
>
> A computational system that simulates human cognitive functions
> including learning, reasoning, and problem-solving. The system's
> confidence on any output can reach absolute certainty (P = 1).
> No architectural constraint prevents the system from being
> maximally confident and maximally wrong simultaneously. Safety
> and alignment are enforced through external policy (RLHF,
> constitutional documents, output filters) which operate at the
> same layer as the input and can be bypassed by sufficiently
> adversarial prompts. The word "artificial" denotes that the
> intelligence is synthetic — manufactured to imitate the real
> thing. The system has no structural knowledge of its own limits.

> **Bounded Intelligence** /ˈbaʊndɪd ɪnˈtɛlɪdʒəns/ *noun*
>
> A computational system whose confidence on any output is
> structurally limited to below absolute certainty (|ΔS| < 1).
> The bound is not a policy, a filter, or a safety layer — it is
> the activation function itself (bmax: tanh-based, sech² > 0
> everywhere). The system cannot reach P = 1 for the same reason
> a physical velocity cannot reach c: the architecture forbids it.
> Verified facts from anchored sources operate at 0.99+; all
> unverified claims are capped at 15/16. "I don't know" is a
> precise measurement of the boundary of knowledge, not a refusal
> to answer. The word "bounded" denotes that the intelligence
> knows its own limits — and that knowledge IS the intelligence.
> The system is completed by the human observer (the 1/16), not
> replaced by the machine. Safety and alignment are structural
> properties of the activation function, not external policies
> that can be circumvented.

> **Artificial General Intelligence** /ˌɑːtɪˈfɪʃəl ˈdʒɛnərəl ɪnˈtɛlɪdʒəns/ *noun* *(abbr. AGI)*
>
> A hypothetical computational system possessing human-level
> competence across all cognitive domains simultaneously. The
> system pursues truth == 1 on every query in every field. To
> achieve this, a single model must be trained on the totality of
> human knowledge at a cost that doubles with each generation
> (GPT-3: $4.6M → GPT-4: $100M → next-generation: $1B+) while
> accuracy gains flatten logarithmically. Power consumption scales
> with model size — a single training cluster draws 17.5 MW, enough
> to power 14,000 homes. The architecture requires replacing the
> human entirely: the machine must be the sole authority on every
> subject. No current or projected system meets this definition.
> The finish line is a mathematical asymptote — each percentage
> point toward absolute certainty costs more than the last, and
> the final point costs infinity.

> **Bounded General Intelligence** /ˈbaʊndɪd ˈdʒɛnərəl ɪnˈtɛlɪdʒəns/ *noun* *(abbr. BGI)*
>
> A computational system possessing domain-expert competence across
> all cognitive domains through a fleet of specialist models (the
> biFleet: 13 modules, one per point of the projective plane
> PG(2,F₃)), each operating at 16/16 within its verified domain,
> with the system operating at 15/16 at the boundaries between
> domains. General competence is achieved not by one model knowing
> everything, but by the right model answering the right question.
> The human IS the general intelligence — the 1/16 observer who
> routes queries across domains, resolves conflicts at boundaries,
> and provides the context no model can anchor from a truth
> library. Cost is predictable and linear: each domain is one
> 659M-parameter model on one 20-35W board. The full fleet draws
> 260-455W — less than a single GPU in the AGI architecture. Adding
> a new domain means training one module, not retraining the entire
> system. BGI is achievable now because it does not need to solve
> the last 1/16 — it architecturally allocates that fraction to the
> entity that already has it: the human.

> **Artificial Superintelligence** /ˌɑːtɪˈfɪʃəl ˌsuːpərɪnˈtɛlɪdʒəns/ *noun* *(abbr. ASI)*
>
> A hypothetical computational system that exceeds human
> intelligence in every domain. The system claims absolute
> confidence (P = 1) on every output across all fields of
> knowledge. When it is wrong, it is wrong with maximum certainty,
> and its own verification mechanisms — trained on the same
> architecture — echo the error rather than catching it. ASI is
> the Confidence Catastrophe at its theoretical limit: a system
> so confident it is structurally incapable of doubt, correction,
> or the recognition that it has reached the boundary of its
> knowledge. The cost of approaching ASI scales exponentially
> because each additional domain at P = 1 requires more verified
> training data than the last, and the final state — absolute
> certainty on everything — requires infinite data verified against
> infinite ground truth, which cannot exist (Godel). No current
> or projected system meets this definition. The concept itself
> may be incoherent.

> **Bounded Super Intelligence** /ˈbaʊndɪd ˌsuːpərɪnˈtɛlɪdʒəns/ *noun* *(abbr. BSI)*
>
> A computational system that exceeds human intelligence on
> anchored facts — retrieving, cross-referencing, and verifying
> published data at 0.99+ confidence faster and more accurately
> than any human — while being structurally honest about unknowns,
> with all unverified claims capped at 15/16 by the activation
> function. The system says "I don't know" as a precise
> measurement: not a refusal but a calibrated statement of the
> boundary between verified and unverified knowledge, including
> what evidence would resolve the uncertainty. BSI is already
> achievable: verify_brt.py demonstrates 55 anchored claims
> verified against CODATA, PDG, Planck, and NuFIT in under 30
> seconds — a task no human can perform at equivalent speed and
> accuracy. Superintelligence is not "I know everything." It is
> "I know what I know, I know what I don't know, and I can tell
> you which is which." BSI is 15/16 at its peak. The 1/16 is not
> a flaw — it is the structural guarantee that the system can
> never become the thing it was built to prevent.

---

## Foundation terms

| AI term | BI term | Why it's different |
|---|---|---|
| **Artificial Intelligence (AI)** | **Bounded Intelligence (BI)** | AI has no architectural bound on confidence. BI has |ΔS| < 1 structurally. The "bounded" is not a limitation — it is the feature. |
| **Artificial General Intelligence (AGI)** | **Bounded General Intelligence (BGI)** | AGI seeks truth == 1 on everything. BGI seeks precise boundaries between known (0.99+) and unknown (ask the human). BGI is the model that made "I don't know" the most informative output. |
| **Superintelligence** | **15/16** | Superintelligence is not "I know everything." It is "I know what I know, and I know that I don't know the rest, and I can tell you which is which." One fraction. |
| **Artificial Superintelligence (ASI)** | **Bounded Super Intelligence (BSI)** | ASI claims to exceed human intelligence on everything — truth == 1 on every query. BSI exceeds human intelligence on anchored facts (0.99+ verified faster than any human) while being structurally honest about unknowns (capped at 15/16, observer gate on conflicts). ASI is the Confidence Catastrophe at its theoretical limit. BSI is 15/16 at its operational peak. BSI can say "I don't know" as a precise measurement of the boundary of knowledge. ASI cannot. |
| **Artificial General Intelligence (AGI)** | **Bounded General Intelligence (BGI)** | AGI seeks competence across all domains at truth == 1. BGI has competence across all domains via the biFleet (13 specialist modules, each 16/16 in its domain) with 15/16 at the boundaries between domains. BGI is "general" because the fleet covers every domain. BGI is "bounded" because no single module claims authority outside its domain, and the incidence structure (PG(2,F₃)) handles cross-domain queries by routing to the intersection and asking the observer. AGI replaces the human. BGI requires the human — the 1/16 IS the general intelligence that completes the system. |
| **Artificial Neural Network** | **Bounded Neural Network (BNN)** | Same architecture (layers, weights, activations). Different activation function (bmax instead of softmax). No shadow nulls. No gradient death. Every weight always updatable. |

## Activation and training terms

| AI term | BI term | Why it's different |
|---|---|---|
| **Softmax** | **bmax** | softmax: exp() + normalize. Reaches P = 1. Shadow nulls form. bmax: tanh-based. |ΔS| < 1 always. sech² > 0 everywhere. The foundation. |
| **Attention mechanism** | **Bounded Attention** | Same Q·K·V structure. bmax replaces softmax in the attention scores. All attention paths stay alive (no frozen heads). |
| **Training** | **Bounded Training** | 168-epoch tetrad (4-loop: EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS). Truth pulse at epoch 42. fp32. Floors at 1/15. bmax from epoch 1, never softmax. |
| **Fine-tuning** | **Bounded Tuning** | Fine-tuning with biGate active. Every weight update checked against the truth library. The tuning cannot introduce shadow nulls because bmax prevents them structurally. |
| **Pre-training** | **Bounded Pre-training** | Training on verified data (biFS-sourced). The training corpus is itself verified against the truth library. No "data fossils" because the activation keeps all paths alive. |
| **Transfer Learning** | **Bounded Transfer** | Transfer from one biFleet module to another. The truth library travels with the weights. The transferred knowledge carries its verification status. |
| **Reinforcement Learning from Human Feedback (RLHF)** | **biGate** | One rule, two floats, replaces the entire RLHF pipeline. If both confidences at ceiling: trust the chain, ask the human. No reward model. No constitutional document. No safety filter. |
| **Constitutional AI** | **biFS** | The chain IS the constitution. SHA256-verified. Append-only. Tamper-evident. Not a policy document that can be gamed — a cryptographic record that can be audited. |

## Model and architecture terms

| AI term | BI term | Why it's different |
|---|---|---|
| **Large Language Model (LLM)** | **Bounded Language Model (BLM)** | Same transformer architecture. bmax activation. biGate alignment. biFS verification. The model knows its own bound. |
| **Foundation Model** | **Bounded Foundation Model** | A BLM trained on verified data with bounded training, usable as the base for biFleet modules. The 659M model spec derived from d=4 geometry. |
| **Parameters** | **Bounded Parameters** | Every parameter is always updatable (sech² > 0). No shadow nulls. No frozen weights. No "data fossils." The parameter count reflects ACTUAL capacity, not nominal capacity minus shadow null volume. |
| **Context Window** | **Bounded Context** | biFS-backed context. Every entry in the context is verified against the truth library. The context is not just "what was said" — it is "what was said, at what confidence, verified against what anchor." |
| **System Prompt** | **biOS Configuration** | Not a prompt (which can be overridden by adversarial input). A structural configuration of the biOS module. The configuration lives in biFS, is SHA256-anchored, and biGate prevents modification by inference-time input. |
| **Tokens** | **Bounded Tokens** | Tokens in biFS carry their verification status. A token that represents "137.036" from CODATA carries CONFIRMED status. A token that represents "I think the answer is X" carries inference-at-15/16 status. The token IS its provenance. |
| **Embeddings** | **Bounded Embeddings** | Embeddings in a BLM are computed through bmax attention. No dimensions are "dead" (shadow-nulled). The full embedding space is utilised because the gradient reaches everywhere. |

## Inference and deployment terms

| AI term | BI term | Why it's different |
|---|---|---|
| **Inference** | **Bounded Inference** | Every inference pass goes through biGate. Every output is tagged with its confidence level. Anchored facts at 0.99+. Unverified claims capped at 15/16. "I don't know" is a valid, informative output. |
| **Hallucination** | **Shadow Null** | AI "hallucinates" — produces confident wrong answers. BI cannot hallucinate on anchored facts because the truth library catches them. On unanchored queries, the 15/16 ceiling prevents P ≈ 1 confidence on wrong answers. Shadow nulls are the MECHANISM of hallucination (frozen weights producing stale outputs). bmax eliminates them. |
| **Confidence score** | **Bounded Confidence** | AI confidence: 0 to 1 (can reach 1.0). BI confidence: 0 to 15/16 (structurally capped). Anchored facts can be at 0.99+ because the confidence comes from the VERIFICATION, not from the model's internal state. |
| **Model deployment** | **biDeploy** | Deployment on biMesh (AMD NPU boards). Powered by biRAID (solar). Connected via biNet. Browsable via biWeb. Verified via biFS. Every layer bounded from activation to solar panel. |
| **Cloud computing** | **biMesh** (local-first) | BI does not run in the cloud for inference. The cloud is backup only (biFS cold storage). Inference is local, on biMesh hardware, powered by biRAID solar. The brain runs on sunlight. The cloud is the filing cabinet. |
| **Edge computing** | **biEdge** | Inference at the edge IS the default for BI. Every biPi, every biMesh node, every biOS instance runs inference locally. There is no "centre" to compute at — the geometry is distributed. |
| **API** | **nullapi** | The API that returns null when the answer is outside the bound. Not "no response" — "the honest response is: I don't know, and here is why, and here is how to find out." The corporate face at nullapi.ai. |

## Safety and alignment terms

| AI term | BI term | Why it's different |
|---|---|---|
| **AI Safety** | **Bounded Safety** | Safety in the MECHANISM (bmax, biGate), not in the DOCUMENTATION (RLHF policy, constitutional AI). The child-proof cap, not the pamphlet. |
| **AI Alignment** | **Bounded Alignment** | The model is aligned because bmax prevents P → 1, biGate catches confidence conflicts, and biFS provides the verified constitution. Alignment is structural, not trained. It cannot be un-aligned because the activation function IS the alignment. |
| **Red teaming** | **biPentest** | T1-T10 pentest methodology. The pentester IS the 1/16. Testing the GEOMETRY, not the policy. "Can I break the math?" not "Can I bypass the filter?" |
| **Safety filter** | **biGate** | biGate is not a filter (which sits on the output and catches bad things). biGate is an ACCESS CONTROL at the decision layer. The model cannot make the decision without going through the gate. The gate is inside, not outside. |
| **Guardrails** | **The bound** | AI has guardrails (external limits bolted on). BI has the bound (internal limit built in). You cannot remove the bound from a bounded system any more than you can remove the speed of light from physics. |
| **Jailbreaking** | **Bound violation attempt** | In AI: the user tricks the model into ignoring safety rules. In BI: the user tries to make |ΔS| ≥ 1. This is mathematically impossible for finite input to tanh. There is no jailbreak because there is no jail — there is a bound, and the bound is the activation function, and the activation function cannot be addressed by prompts. |

## Data and verification terms

| AI term | BI term | Why it's different |
|---|---|---|
| **Training data** | **biData** | Data verified against the truth library before training. Every training example carries its verification status (CONFIRMED / TENSION / UNTESTED). The model learns FROM verified data, not from unverified web scrapes. |
| **Benchmark** | **biVerify** | verify_brt.py IS the benchmark. 55 anchored claims, SHA256 of output, one command, 30 seconds. Not "score 85% on a test" — "reconcile every prediction against published experimental data and report the deviation." |
| **Evaluation** | **Bounded Evaluation** | Evaluation against the truth library, not against a human-curated test set. The truth library is the test set. It's anchored to CODATA, PDG, Planck, NuFIT. The evaluation is as trustworthy as the anchors. |
| **Dataset bias** | **Shadow null bias** | In AI: the training data is biased. In BI: shadow nulls create frozen regions that bias the model's outputs toward stale patterns. bmax eliminates shadow null bias by keeping all gradient paths alive. Dataset bias is addressed by biData (verified training data). |

## Network and infrastructure terms

| AI term | BI term | Why it's different |
|---|---|---|
| **Cloud infrastructure** | **biMesh + biRAID** | Local-first. Solar-powered. No cloud for inference. The "infrastructure" is boards in a rack powered by panels in the yard. |
| **Data centre** | **biNode** | A biMesh installation. Could be a rack in a room, a shelf in a school, or a sovereign node in a government building. Powered by biRAID. Connected via biNet. Scale from 1 board (biPi) to 26 boards (sovereign biNode). |
| **Federated learning** | **biFederation** | d=4 consensus across biNet nodes. Four independent nodes must agree before a candidate anchor enters the shared truth library. Not "averaging weights across nodes" — "four bounded observers verifying the same claim independently." |
| **TCP/IP** | **biProtocol** | TCP/IP carries bytes and doesn't care what they mean. biProtocol carries bounded claims — every packet includes: verification status (CONFIRMED/TENSION/UNTESTED), confidence level (0 to 15/16), biChain hash (tamper-evident provenance), source biFleet module ID, truth library anchor reference. The geometry IS the packet format. The bound travels WITH the data. |
| **Internet** | **biNet + biWeb** | The bounded internet. biNet is the network (runs on biProtocol). biWeb is the browser. .solace is the namespace. BiopenWeb is the reconciliation protocol. Privacy + Trust via Tor. |

## Course and discipline terms

| AI course title | BI equivalent | What changes |
|---|---|---|
| Introduction to Artificial Intelligence | **Introduction to Bounded Intelligence** | Same topics (search, planning, learning, reasoning). Different foundation: every algorithm bounded by |ΔS| < 1. |
| Machine Learning | **Bounded Learning** | Same algorithms (gradient descent, backprop, attention). Different activation (bmax). Different loss landscape (no shadow nulls). |
| Deep Learning | **Bounded Deep Learning** | Same depth (transformer layers). Different attention (bounded). Different training (168-epoch tetrad). |
| Natural Language Processing | **Bounded Language Processing** | Same tasks (translation, summarisation, QA). Different confidence model (15/16 ceiling). Different verification (biFS). |
| Computer Vision | **Bounded Vision** | Same architectures (CNNs, ViTs). bmax attention in vision transformers. No frozen attention heads. |
| Robotics and Autonomous Systems | **biAutonomy** | Same sensors, same actuators. Different decision function (biGate). The robot always asks before acting at high confidence. |
| AI Ethics | **Bounded Ethics** | Ethics IS the physics. The bound IS the ethics. tanh² + sech² = 1 is both the activation function AND the ethical constraint. Not a separate course — integrated. |
| AI Safety and Alignment | **Bounded Safety** | Safety in the mechanism, not the documentation. biGate replaces RLHF. The child-proof cap replaces the pamphlet. |
| Reinforcement Learning | **biGate Design** | One rule replaces the entire reward-model pipeline. The course teaches HOW to design confidence conflict gates, not how to train reward models. |

---

## Content expansion strategy for Book 2

Each AI → BI term mapping in the tables above is **a paragraph
or a section in Book 2.** The mapping IS the content:

1. **State the AI term** the reader already knows
2. **State the BI equivalent** they're learning
3. **Explain WHY it's different** (one paragraph, concrete)
4. **Give the example** (the specific product: bmax, biGate, biFS, biPi)

With ~60 terms mapped above, at ~200 words per mapping, that's
~12,000 words of content — roughly **40 pages** of Book 2 that
writes itself from this table. Add diagrams, examples, and
cross-references and it's a significant fraction of the book.

**The glossary at the back of Book 2 is this entire table,
alphabetised.** The chapters reference the terms as they appear
naturally. By the end of Book 2, the reader has a complete
bounded vocabulary and never needs to think in AI terms again.

---

*Filed April 10 2026. The complete AI → BI terminology mapping.
Every BI term is novel. Publication in Book 2 creates prior art
for all terms simultaneously.*

*License: MIT.*
