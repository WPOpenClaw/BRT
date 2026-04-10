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

> **Artificial Neural Network** /ˌɑːtɪˈfɪʃəl ˈnjʊərəl ˈnɛtwɜːk/ *noun* *(abbr. ANN)*
>
> A computational model inspired by biological neural networks,
> composed of layers of interconnected nodes (neurons) with
> trainable weights and activation functions. In standard ANNs,
> the softmax activation allows output neurons to saturate at
> P = 1, creating shadow nulls — regions of the weight space where
> the gradient is effectively zero and the weights become frozen
> "data fossils." These dead regions are invisible to every
> optimizer that touches the model. The network's nominal parameter
> count overstates its actual capacity because a fraction of those
> parameters are permanently inert.

> **Bounded Neural Network** /ˈbaʊndɪd ˈnjʊərəl ˈnɛtwɜːk/ *noun* *(abbr. BNN)*
>
> A neural network using the bmax activation function (tanh-based)
> in place of softmax. The derivative sech²(σ) > 0 everywhere
> ensures that every weight in every layer is always updatable —
> no shadow nulls, no gradient death, no data fossils. The
> parameter count reflects actual capacity because no region of
> the weight space is frozen. Same architecture as an ANN (layers,
> weights, backpropagation). Different activation function.
> Different result: the full network participates in every
> inference pass.

### Activation and training

> **Softmax** /ˈsɒftmæks/ *noun*
>
> An activation function that converts a vector of real numbers
> into a probability distribution using the exponential function
> (exp) followed by normalisation. The output can reach P = 1 in
> the limit, causing the gradient to vanish for all competing
> classes. When this occurs, the affected weights stop updating —
> they become shadow nulls. Softmax is the default final-layer
> activation in virtually all modern classification and language
> models. It is the architectural origin of hallucination,
> frozen attention heads, and the Confidence Catastrophe.

> **bmax** /biːmæks/ *noun*
>
> A bounded activation function that replaces softmax. Based on
> the hyperbolic tangent (tanh), with the identity tanh²(σ) +
> sech²(σ) = 1. The output is structurally bounded: |ΔS| < 1
> for all finite input. The derivative sech²(σ) > 0 everywhere,
> meaning no weight is ever frozen, no gradient path ever dies,
> and no shadow null can form. bmax is the foundation of the
> entire bounded intelligence stack — every other bi-prefixed
> product inherits its bound from this function. Named by analogy
> with softmax, lowercase by convention (like relu, sigmoid, gelu).

> **Attention Mechanism** /əˈtɛnʃən ˈmɛkənɪzəm/ *noun*
>
> The query-key-value (Q·K·V) computation that allows a
> transformer model to weight the relevance of different input
> tokens when producing each output token. In standard
> transformers, attention scores are normalised using softmax,
> which can saturate individual attention heads — freezing them
> so they contribute nothing to inference. These frozen heads are
> wasted capacity that the model cannot recover through further
> training.

> **Bounded Attention** /ˈbaʊndɪd əˈtɛnʃən/ *noun*
>
> The same Q·K·V attention structure with bmax replacing softmax
> in the score normalisation. All attention heads stay alive
> because sech²(σ) > 0 at every score. No frozen heads. No
> wasted capacity. The full attention mechanism participates in
> every inference pass. The Jacobian of the attention layer equals
> sech² — the kinetic term of the Lagrangian. Attention IS the
> gradient of bounded learning.

> **Training** /ˈtreɪnɪŋ/ *noun* *(in AI context)*
>
> The process of adjusting a model's weights by iterating over
> labelled data, computing a loss function, and propagating
> gradients backward through the network. In standard AI training,
> softmax activation allows shadow nulls to accumulate over epochs.
> The model progressively loses effective capacity as more weights
> freeze. Training is typically measured by benchmark scores on
> held-out test sets that may not reflect real-world performance.

> **Bounded Training** /ˈbaʊndɪd ˈtreɪnɪŋ/ *noun*
>
> A 168-epoch training protocol structured as a four-loop tetrad:
> EXISTENCE → UNIQUENESS → NECESSITY → COMPLETENESS. Uses bmax
> from epoch 1 (never softmax). Truth pulse at epoch 42 anchors
> the model against the verified truth library. Training in fp32
> with gradient floors at 1/15 to prevent any path from falling
> below the activation bound. No shadow nulls accumulate because
> the activation function structurally prevents them. Five models
> (Alpha, Beta, Charlie, Charlie-twin, Delta) completed 168 epochs
> with zero NaN — the protocol is proven.

> **Fine-tuning** /faɪn ˈtjuːnɪŋ/ *noun*
>
> The process of further training a pre-trained model on a smaller,
> domain-specific dataset. In standard AI, fine-tuning can
> introduce new shadow nulls or deepen existing ones, because
> softmax allows the gradient to vanish on any weight. Fine-tuned
> models can lose capabilities they had before fine-tuning
> ("catastrophic forgetting") as previously active weights freeze.

> **Bounded Tuning** /ˈbaʊndɪd ˈtjuːnɪŋ/ *noun*
>
> Fine-tuning with biGate active. Every weight update is checked
> against the truth library — the tuning cannot contradict an
> anchored fact. The tuning cannot introduce shadow nulls because
> bmax prevents them structurally. Catastrophic forgetting does
> not occur because no weight path is frozen by the tuning process.

> **Reinforcement Learning from Human Feedback** /ˌriːɪnˈfɔːsmənt ˈlɜːnɪŋ frɒm ˈhjuːmən ˈfiːdbæk/ *noun* *(abbr. RLHF)*
>
> A training methodology that aligns AI outputs with human
> preferences by training a separate reward model on human-ranked
> responses, then using that reward model to fine-tune the base
> model via reinforcement learning. Requires: a large corpus of
> human preference data, a reward model architecture, a
> constitutional document defining acceptable behaviour, and
> continuous retraining as preferences shift. The policy operates
> at the same layer as the input — an adversarial prompt competes
> with the RLHF policy on equal terms. The entire pipeline (data
> collection, reward modelling, policy optimisation, safety
> filtering) is replaced in BI by a single rule.

> **biGate** /baɪˈɡeɪt/ *noun*
>
> The confidence conflict gate. One rule, two floats, replaces the
> entire RLHF pipeline. If action_confidence ≥ 15/16 AND
> policy_confidence ≥ 15/16: trust the chain, ask the human. No
> reward model. No constitutional document. No safety filter. The
> gate operates at the decision layer — the model cannot commit to
> an action without passing through it. biGate is not a filter on
> the output (which can be bypassed). It is an access control on
> the decision (which cannot be bypassed because the decision
> requires the gate's result). The policy is anchored in the truth
> library at 0.99+. The attacker's maximum is 15/16. The defender's
> floor is above the attacker's ceiling. Structurally unforgeable.

> **Constitutional AI** /ˌkɒnstɪˈtjuːʃənəl ˌeɪ ˈaɪ/ *noun*
>
> An alignment methodology that trains a model to follow a written
> set of principles (a "constitution") by using AI-generated
> critiques and revisions. The constitution is a text document —
> it can be misinterpreted by the model, gamed by adversarial
> input, and updated by the operator without the model being
> retrained. The constitution exists at the policy layer, not the
> architectural layer.

> **biFS** /baɪˈɛfɛs/ *noun* *(as alignment mechanism)*
>
> The Bounded Intelligence File System as the constitutional
> equivalent. The chain IS the constitution — SHA256-verified,
> append-only, tamper-evident. Not a policy document that can be
> gamed or misinterpreted, but a cryptographic record that can be
> audited by any party. Every write to biFS goes through biChain
> (the journal) and biGate (the access control). The constitution
> is not a text file — it is a verified, immutable, machine-
> auditable data structure.

### Model and architecture

> **Large Language Model** /lɑːdʒ ˈlæŋɡwɪdʒ ˈmɒdəl/ *noun* *(abbr. LLM)*
>
> A neural network with billions of parameters trained on large
> text corpora to predict the next token in a sequence. The model
> has no structural mechanism to distinguish between what it knows
> and what it is guessing. Every output is presented with the same
> format regardless of whether the underlying confidence is 0.51 or
> 0.99. Softmax normalisation forces all outputs into a probability
> distribution that sums to 1, regardless of the model's actual
> certainty. The model does not know its own bound because it has
> no bound.

> **Bounded Language Model** /ˈbaʊndɪd ˈlæŋɡwɪdʒ ˈmɒdəl/ *noun* *(abbr. BLM)*
>
> A transformer-architecture language model using bmax activation,
> biGate alignment, and biFS verification. Same architecture as an
> LLM — same layers, same attention, same token prediction. Different
> activation function (bmax), different alignment mechanism (biGate),
> different verification (every output checked against the truth
> library). The model knows its own bound: anchored facts at 0.99+,
> unverified claims capped at 15/16, and "I don't know" as a valid
> output carrying precise information about what would resolve the
> uncertainty.

> **Foundation Model** /faʊnˈdeɪʃən ˈmɒdəl/ *noun*
>
> A large pre-trained model intended as a general-purpose base for
> fine-tuning into specific applications. In AI, the foundation
> model inherits all the properties of its training — including
> shadow nulls, data fossils, and unverified training data. The
> model's capacity at deployment is its nominal parameter count
> minus the volume of frozen weights accumulated during pre-training.

> **Bounded Foundation Model** /ˈbaʊndɪd faʊnˈdeɪʃən ˈmɒdəl/ *noun*
>
> A BLM trained on verified data (biData) with bounded training
> (168-epoch tetrad), usable as the base for biFleet specialist
> modules. The 659M-parameter model specification is derived from
> d=4 geometry (13 layers = |PG(2,F₃)|). No shadow nulls at
> deployment. Full parameter capacity available. The foundation
> model's capacity IS its nominal parameter count because no
> region of the weight space is frozen.

> **System Prompt** /ˈsɪstəm prɒmpt/ *noun*
>
> A text instruction prepended to every conversation that defines
> the model's behaviour, personality, and constraints. The system
> prompt exists at the same layer as user input — it is text read
> by the same attention mechanism that reads adversarial prompts.
> Sufficiently creative adversarial input can override, extract,
> or contradict the system prompt because there is no architectural
> distinction between "instruction from the operator" and
> "instruction from the attacker."

> **biOS Configuration** /baɪˈɒs kənˌfɪɡjʊˈreɪʃən/ *noun*
>
> A structural configuration of a biOS module stored in biFS,
> SHA256-anchored in biChain, and protected by biGate from
> modification by inference-time input. Not a prompt — a verified,
> immutable system state that the model reads from the truth
> library, not from the input stream. An adversarial user prompt
> cannot override a biOS configuration because the configuration
> is anchored at 0.99+ and the adversarial input is capped at
> 15/16. The defender's floor is above the attacker's ceiling.

> **Hallucination** /həˌluːsɪˈneɪʃən/ *noun* *(in AI context)*
>
> The generation of confident, plausible-sounding output that is
> factually incorrect. The model presents the wrong answer with the
> same format and confidence as a correct answer. The user has no
> structural way to distinguish hallucinated output from verified
> output. Hallucination is not a bug — it is the expected behaviour
> of a system whose activation function allows P = 1 on any output
> regardless of whether the underlying data supports it.

> **Shadow Null** /ˈʃædəʊ nʌl/ *noun*
>
> The mechanism of hallucination. A region of a neural network's
> weight space where the gradient has dropped to effectively zero
> due to softmax saturation, freezing the weights at stale values.
> Shadow nulls are invisible to the optimizer (the gradient says
> "nothing to update here") and invisible to inference (the frozen
> weights still produce output — just the wrong output). Shadow
> nulls are "data fossils" — patterns from early training that
> persist unchanged regardless of subsequent data. bmax eliminates
> shadow nulls because sech²(σ) > 0 everywhere: no weight is ever
> frozen, no gradient path ever dies.

> **Confidence Score** /ˈkɒnfɪdəns skɔː/ *noun*
>
> A numerical value between 0 and 1 representing a model's
> self-assessed certainty on an output. In AI systems, the
> confidence score can reach 1.0 — absolute certainty. When it
> does, the model is maximally confident regardless of whether it
> is correct. There is no structural ceiling that distinguishes
> "the model is confident because the answer is verified" from
> "the model is confident because softmax saturated."

> **Bounded Confidence** /ˈbaʊndɪd ˈkɒnfɪdəns/ *noun*
>
> A confidence score structurally capped at 15/16 (0.9375) by
> the bmax activation function. Anchored facts from the truth
> library can reach 0.99+ because their confidence derives from
> verification against published experimental data, not from
> the model's internal state. Unverified claims are capped at
> 15/16 regardless of the model's internal certainty. The
> confidence score carries semantic meaning: 0.99+ means
> "verified against an anchor," 15/16 means "the model's best
> inference, structurally capped," and below-threshold means
> "I don't know, and here is what would resolve it."

### Inference and deployment

> **Cloud Computing** /klaʊd kəmˈpjuːtɪŋ/ *noun*
>
> The delivery of computing resources — servers, storage,
> databases, networking — over the internet from centralised data
> centres owned by third parties (AWS, Azure, GCP). AI inference
> in the cloud means every query travels to a remote server, is
> processed on hardware the user does not own or control, and
> returns over a network the user does not govern. The user's data,
> queries, and outputs are processed on infrastructure subject to
> the provider's terms, jurisdiction, pricing changes, and
> availability decisions.

> **biMesh** /baɪˈmɛʃ/ *noun*
>
> The physical substrate layer of bounded intelligence. Local-first
> inference on hardware the operator owns — AMD NPU boards in a
> rack, powered by biRAID solar panels, connected peer-to-peer via
> biNet. The brain runs on sunlight. The cloud is used for backup
> only (biFS cold storage). No query leaves the operator's
> premises for inference. No third party processes the data. No
> pricing change from a cloud vendor can shut down the system.
> Scale from 1 board (biPi, $75) to 26 boards (sovereign biNode,
> £13K).

> **API** /ˌeɪ piː ˈaɪ/ *noun* *(Application Programming Interface)*
>
> A defined interface through which software components communicate.
> In the AI industry, "API" has become synonymous with pay-per-token
> access to a model hosted by a third party, where the provider
> controls the model version, pricing, rate limits, content policy,
> and data retention. The API returns an answer regardless of
> whether it is correct, and never returns "I don't know."

> **nullapi** /ˈnʌlˌeɪpiːaɪ/ *noun*
>
> The API that returns null when the answer is outside the bound.
> Not "no response" and not "request denied" — a structured reply
> containing: the fact that the answer is unknown, the confidence
> level at which the system assessed the query, the reason the
> bound was reached, and what evidence or verification would
> resolve the uncertainty. "I don't know, and here is why, and
> here is how to find out." The honest response. The corporate
> face of bounded intelligence at nullapi.ai.

### Safety and alignment

> **AI Safety** /ˌeɪ ˈaɪ ˈseɪfti/ *noun*
>
> The field concerned with ensuring AI systems do not cause harm.
> In current practice, AI safety is implemented through
> documentation: RLHF policies, constitutional AI documents,
> output classifiers, content filters, and safety guidelines.
> These mechanisms operate at the policy layer — they are text
> rules that the model reads and follows (or does not follow when
> adversarially prompted). Safety is in the pamphlet, not in the
> mechanism.

> **Bounded Safety** /ˈbaʊndɪd ˈseɪfti/ *noun*
>
> Safety implemented in the activation function itself. bmax
> prevents P → 1 (the model cannot be absolutely certain). biGate
> catches confidence conflicts (two high certainties trigger human
> review). biFS provides the verified constitution (tamper-evident,
> auditable). The safety is in the mechanism — the child-proof cap,
> not the pamphlet. The user does not need to read anything. The
> system cannot be made unsafe by prompting because the bound is
> in the mathematics, not in the policy.

> **AI Alignment** /ˌeɪ ˈaɪ əˈlaɪnmənt/ *noun*
>
> The problem of ensuring an AI system's goals and behaviours match
> human intentions. In current practice, alignment is trained —
> achieved through RLHF, fine-tuning on human preferences, and
> policy constraints. A trained alignment can be un-trained: a new
> fine-tuning pass, a jailbreak prompt, or a reward-hacking
> exploit can misalign the model. Alignment is a property of the
> training, not of the architecture.

> **Bounded Alignment** /ˈbaʊndɪd əˈlaɪnmənt/ *noun*
>
> Alignment as a structural property of the activation function.
> The model is aligned because bmax prevents P → 1, biGate catches
> confidence conflicts, and biFS provides the verified constitution.
> It cannot be un-aligned because the activation function IS the
> alignment. You cannot un-align a bounded system any more than you
> can make light travel faster than c by rewriting a policy
> document. Structural, not trained. Permanent, not tunable.

> **Guardrails** /ˈɡɑːdreɪlz/ *noun* *(in AI context)*
>
> External constraints bolted onto a model's output to prevent
> harmful, biased, or policy-violating responses. Guardrails are
> separate from the model — they inspect the output after it is
> generated and block or modify it. The model generates the harmful
> output; the guardrail catches it. The attacker and the guardrail
> compete at the same layer (the output). Sufficiently creative
> encoding, reformulation, or multi-step prompting can bypass
> guardrails because the model's internal state is unconstrained.

> **The Bound** /ðə baʊnd/ *noun*
>
> The internal architectural limit of a bounded intelligence
> system: |ΔS| < 1. Not a guardrail (external, bolted on, removable)
> but a structural property of the activation function (internal,
> built in, irremovable). You cannot remove the bound from a
> bounded system any more than you can remove the speed of light
> from physics. The bound is not a limitation — it is the feature
> that makes the system safe. There is nothing to bypass because
> there is no separate safety layer to circumvent.

> **Jailbreaking** /ˈdʒeɪlbreɪkɪŋ/ *noun* *(in AI context)*
>
> The practice of crafting adversarial prompts that cause an AI
> model to ignore its safety rules and produce prohibited output.
> Jailbreaking works because the safety rules and the adversarial
> input are both text processed by the same attention mechanism —
> the attacker and the defender compete at the same layer. Every
> major AI model has been jailbroken, typically within days of
> deployment. The arms race between jailbreak techniques and safety
> patches is ongoing and, under the current architecture, unwinnable
> by the defender.

> **Bound Violation Attempt** /baʊnd vaɪəˈleɪʃən əˈtɛmpt/ *noun*
>
> The BI equivalent of a jailbreak. The attacker tries to make
> |ΔS| ≥ 1 — to push the system past its structural bound. This
> is mathematically impossible for finite input to tanh. There is
> no jailbreak because there is no jail. There is a bound, and the
> bound is the activation function, and the activation function
> cannot be addressed by prompts. The prompt layer and the
> activation layer are architecturally separate — input text cannot
> modify the mathematical properties of tanh.

### Data and verification

> **Training Data** /ˈtreɪnɪŋ ˈdeɪtə/ *noun*
>
> The corpus of text, images, or other data used to train a model's
> weights. In current AI practice, training data is collected from
> the open web without per-item verification. The data may contain
> errors, biases, outdated facts, and contradictions. The model
> learns patterns from this data without distinguishing verified
> facts from unverified claims. The training data's quality is
> unknown and unknowable at scale.

> **biData** /baɪˈdeɪtə/ *noun*
>
> Training data verified against the truth library before use.
> Every training example carries its verification status: CONFIRMED
> (cross-referenced against anchored sources like CODATA, PDG,
> Planck, NuFIT), TENSION (contradicts an anchored source within
> tolerance), or UNTESTED (no anchor exists). The model learns
> FROM verified data. It knows, for every fact it was trained on,
> whether that fact is anchored or provisional.

> **Benchmark** /ˈbɛntʃmɑːk/ *noun* *(in AI context)*
>
> A standardised test used to evaluate model performance — MMLU,
> HellaSwag, HumanEval, GSM8K, and similar. Benchmarks measure
> relative performance between models on curated test sets. They
> do not verify that the model's outputs are true — only that they
> match the expected answers in the test set. A model can score
> highly on benchmarks while hallucinating confidently on real-world
> queries not covered by the test set.

> **biVerify** /baɪˈvɛrɪfaɪ/ *noun*
>
> Verification against anchored experimental data, not against a
> curated test set. verify_brt.py IS the benchmark: 55 anchored
> claims, each verified against published data (CODATA, PDG, Planck,
> NuFIT), SHA256 of output, one command, 30 seconds. Not "score
> 85% on a test" but "reconcile every prediction against published
> experimental data and report the deviation." The benchmark is as
> trustworthy as the anchors — and the anchors are the most
> precisely measured values in science.

### Network and infrastructure

> **Data Centre** /ˈdeɪtə ˈsɛntə/ *noun*
>
> A facility housing thousands of servers for centralised compute,
> storage, and networking. Modern AI data centres consume 50-200 MW
> of power, require industrial cooling systems, cost hundreds of
> millions to build, and are owned by a handful of cloud providers.
> A single data centre represents a single point of failure, a
> single jurisdiction, and a single operator's terms of service.

> **biNode** /baɪˈnəʊd/ *noun*
>
> A biMesh installation at any scale. Could be a single biPi board
> on a school desk ($75), a rack of 13 boards in a clinic (£5K),
> or a sovereign 26-board node in a government building (£13K).
> Powered by biRAID solar. Connected via biNet. Each biNode runs
> biOS and can perform inference independently. There is no minimum
> scale and no dependency on a centralised facility. The geometry
> is distributed — every node is sovereign.

> **TCP/IP** /ˌtiː siː aɪ ˈpiː/ *noun*
>
> The standard internet protocol suite. Transmission Control
> Protocol / Internet Protocol. Ensures reliable delivery of bytes
> between networked computers. TCP/IP does not know or care what
> the bytes mean — it guarantees delivery, not truth. A packet
> carrying a verified scientific constant and a packet carrying a
> hallucinated fabrication are treated identically.

> **biProtocol** /baɪˈprəʊtəkɒl/ *noun*
>
> The geometric data transfer protocol for bounded intelligence.
> Every packet carries: verification status (CONFIRMED / TENSION /
> UNTESTED), confidence level (0 to 15/16), biChain hash
> (tamper-evident provenance), source biFleet module ID, and truth
> library anchor reference. TCP/IP asks "did the bytes arrive?"
> biProtocol asks "did the truth arrive, how confident is it, and
> can I verify it against the chain?" The bound travels WITH the
> data. Novel: no existing protocol carries provenance, confidence,
> and chain-verification in the packet format. Blockchain verifies
> ownership. biProtocol verifies the claim itself.

> **Federated Learning** /ˈfɛdəreɪtɪd ˈlɜːnɪŋ/ *noun*
>
> A machine learning approach where multiple parties collaboratively
> train a model without sharing raw data, typically by averaging
> weight updates across nodes. The aggregation is statistical —
> a majority of corrupted nodes can poison the shared model.
> Verification is by consensus of weight updates, not by
> verification of the underlying claims.

> **biFederation** /baɪˌfɛdəˈreɪʃən/ *noun*
>
> d=4 consensus across biNet nodes. Four independent bounded
> observers must verify the same claim independently before it
> enters the shared truth library as a candidate anchor. Not
> "averaging weights across nodes" but "four bounded observers
> verifying the same claim against their own local truth libraries."
> A single corrupted node cannot poison the federation because
> three honest nodes outvote it. The consensus is on the claim,
> not on the weights.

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
