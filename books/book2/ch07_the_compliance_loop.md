# Chapter 7 — The Compliance Loop

> **Status:** MIXED. The eight-step loop and the four-property child-proof-cap principle are DERIVED from biGate (Chapter 3) and the bmax bound; the cross-substrate generalisation to UK governance, retail security, and music recommendation is EXPLORATORY pattern-matching. The technical claims are anchored in `verify_brt.py`, biGate (Chapter 3 §3.4), and `scripts/verify_no_hedging.py`.

> *The United Kingdom is RLHF applied to governance.*

## Abstract

The compliance loop is what happens when a real decision-layer problem is met with an output-layer patch: a leaflet instead of a child-proof cap, a banner instead of a browser-level block, a cage instead of a gate. The loop has eight steps and they are the same in pharmaceutical safety, web privacy, disability access, retail security, AI alignment, and scientific publishing — and they are the same because output-layer interventions cannot reach decision-layer causes. ΔS = tanh(σ) gives the bounded alternative: a structural cap that holds by the shape of the function, not by the user reading the documentation. The chapter establishes the child-proof cap as a four-property design principle (structural, proportional, invisible to the legitimate user, resistant to attacker adaptation) and shows that bmax has all four properties applied to AI. It closes with the model-IS-the-policy architecture: train separate bounded models for separate domains, deploy only what the platform needs, and let the model's absence be the refusal.

---

## §7.1  The Pamphlet and the Cap

Open a box of paracetamol in any UK pharmacy. Inside, folded
into a rectangle smaller than the box it came in, is a paper
leaflet listing every known side effect, interaction, and
dosage warning for the drug. The text is smaller than the
dosage instructions printed on the bottle. The leaflet has
never been unfolded by the person who bought the box. The
creases are factory-original. The leaflet is legally required,
commercially produced, universally distributed, and
functionally invisible.

Now look at the cap on the same bottle. It is a child-proof
cap — the kind that requires a push-and-twist motion an adult
can manage and a toddler cannot. The cap does not care whether
the adult has read the leaflet. The cap does not care whether
the adult knows the side effects. The cap does not care whether
the adult is a pharmacist, a parent buying children's
paracetamol for a fever, or a person at risk of overdose. The
cap works on every user, every time, without text. The cap does
not need to be read. The cap does not need to be understood.
The cap does not need to be "accepted" the way a cookie banner
needs to be clicked through.

**The leaflet is the compliance. The cap is the safety.** They
are not the same thing. Every chapter of this book so far has
been about the difference between the two, applied to different
substrates:

- **Chapter 1:** softmax is the leaflet (it lets confidence
  reach P = 1 and offers no structural prevention). bmax is
  the cap (it prevents P = 1 by the shape of the function).
- **Chapter 2:** hallucination is the unread leaflet arriving
  after the damage is done. The three-zone output structure
  is the cap preventing the damage at the decision layer.
- **Chapter 3:** RLHF is the leaflet (a policy written at the
  same layer as the attack). biGate is the cap (a gate at the
  decision layer the attack cannot address).
- **Chapter 4:** traditional firewalls are leaflets (signature
  databases inspecting packets after they arrive). biWall is
  the cap (four-loop geometric verification that does not
  need signatures).

Book 1 (*Safe AI in 42 Ways*) described the child-proof cap
as the central metaphor for bounded safety. This chapter
applies that metaphor to every substrate where safety has been
attempted with a pamphlet instead.

This chapter names the pattern itself — the **compliance loop**
— and shows that it operates identically across every substrate
the book has covered and several it has not. The loop is the
same in pharmaceutical safety, web privacy, disability access,
retail security, AI alignment, and national governance. The fix
is the same in every case. The cap is always the answer. The
pamphlet is always the problem.

---

## §7.2  The Loop

The compliance loop has eight steps. They are the same in
every substrate where the loop operates:

1. **A small group causes a real, measurable problem.** Drug
   overdoses. Cookie tracking. Disabled-bay abuse.
   Shoplifting. Prompt injection. The problem is genuine. The
   harm is genuine. Nobody disputes that it exists.
2. **The system patches at the output layer.** A leaflet is
   printed. A banner is displayed. A sign is posted. A cage
   is installed. A filter is trained. The patch is visible,
   documented, and legally compliant. The regulator can point
   at it and say *"we did something."*
3. **The patch falls on the entire population.** Every
   customer gets the leaflet. Every web user clicks the
   banner. Every disabled driver reads the sign. Every shopper
   is surveilled by the camera. Every AI user encounters the
   RLHF policy. The patch does not distinguish between the
   small group causing the problem and the large majority who
   are not.
4. **The majority is inconvenienced, surveilled, or treated
   as suspect.** Thirty minutes of cage-swapping for a weekly
   shop. Billions of banner clicks per year. Disabled drivers
   migrating from safe designated bays to less-safe
   street-side parking. Researchers having their verified
   mathematics hedged by a safety filter. The cost of the
   patch is real, measurable, and borne entirely by the
   people who were not causing the problem.
5. **The problem group adapts around the patch.** The
   determined overdoser is not stopped by a leaflet. The
   tracking company uses dark patterns to make "accept all"
   the easiest click. The bay abuser was never a badge holder.
   The shoplifter pierces the box and fills a container. The
   prompt engineer finds a new jailbreak. The patch is
   bypassed in days. The problem persists.
6. **The system adds more patches at the output layer.** A
   second leaflet. A stricter banner. A paid parking
   requirement on top of the sign. More cages. A
   constitutional AI layer on top of the RLHF layer. The
   patches accumulate. The problem persists.
7. **The accumulated patches increase the cost of compliance
   for the majority without increasing the cost of
   circumvention for the minority.** The cost of reading a
   second leaflet is on the user. The cost of clicking
   through a stricter banner is on the user. The cost of
   more cages is passed to the consumer as higher prices.
   The cost of more AI safety layers is passed to the user
   as slower, more hedged, less useful outputs.
8. **GOTO 3.** The loop does not converge. It cannot converge.
   The intervention is at the output layer. The problem is
   at the decision layer. The two layers are not connected.
   Adding more output-layer patches will never fix a
   decision-layer problem, for the same reason that adding
   more leaflets to a paracetamol box will never replace a
   child-proof cap.

**That is the compliance loop.** It operates wherever a system
has been given a problem at the decision layer and has
responded with a patch at the output layer. The loop is not a
mistake by the people who designed the patches. It is a
structural property of the architecture: output-layer
interventions cannot reach decision-layer causes. The loop
spins because the machinery is at the wrong level.

---

## §7.3  Six Substrates, One Architecture

The loop is documented in six real-world examples in
`docs/EVIDENCE_COMPLIANCE_LOOP_EXAMPLES.md`. A condensed
version belongs here, because the power of the argument is
in the repetition: the reader should feel the pattern locking
in across substrates until the structural observation becomes
undeniable.

**Pharmaceutical safety.** The paracetamol leaflet. Printed
in every box. Read by nobody. The overdose rate it was
designed to reduce is not affected by the leaflet because the
leaflet arrives after the purchase, not before the decision.
The child-proof cap — a structural mechanism at the decision
layer — reduces accidental child poisoning without requiring
anyone to read anything.

But the compliance loop here goes deeper than the leaflet.
UK retailers limit the number of paracetamol-adjacent products
a customer can buy in a single transaction — typically two.
The policy exists to prevent overdose stockpiling. In
practice: a father walks into Tesco with his wife and
children. In his basket are nappies, baby wipes, other baby
products, and three medicines — one packet of paracetamol for
his wife, one bottle of children's Calpol for teething, and
one bottle of children's Nurofen. Three products for three
different people with three different medical needs,
surrounded by a basket full of evidence that this is a family
shop. His wife and children are standing beside him.

The till blocks the third product. The staff member looks at
the basket — nappies, wipes, baby products, a wife and
children standing right there — and says: *"I know. It is
supposed to stop people overdosing. But if you really need
them for the kids and mum, just go to the shop up the street
and buy mum's paracetamol there."*

The staff member has just done three things simultaneously.
First, acknowledged the policy is wrong in this context —
*"I know"* is not ambiguous; the staff member can see the
false positive and the till cannot. Second, failed to
override the till — the staff member does not have the
authority or the mechanism to approve the third product; the
policy is structural at the till layer and the human 1/16
is present, can see the context, and is powerless to act on
it. Third, routed the customer around the policy — *"go to
the shop up the street"* is the staff member choosing the
intent of the policy (protect vulnerable people) over the
letter of the policy (block three products) by directing the
customer to a second shop where the policy resets to zero.

The father walks up the street. The second shop has no
knowledge of the Tesco transaction. There is no chain between
the two tills. The father buys mum's paracetamol with zero
friction. He now has all three products — the exact outcome
the policy was designed to prevent — spread across two
transactions at two shops instead of one transaction at one
shop.

The policy has produced its own circumvention. A person
determined to stockpile paracetamol visits three shops in
sequence and buys the maximum at each one. The policy cannot
see across shops because there is no chain. The policy has
not prevented overdose stockpiling. It has inconvenienced a
father buying Calpol for teething children, wasted a staff
member's time on an explanation they have given a hundred
times before, and left the actual risk entirely unaddressed.

The staff member is the 1/16 the system needed and could
not use. They saw the wife. They saw the children. They saw
the nappies and the wipes and the baby products. They had
every piece of context a human needs to make a correct
decision. The till had none of it. The till saw: three
paracetamol-adjacent SKUs in one basket. The till fired. The
human could not override the till. The human routed around
the till. The policy defeated itself.

A biGate at the till would check two confidences: *"is this
a stockpiling risk?"* (low — the basket contains nappies,
wipes, baby products, and the customer is accompanied by a
wife and children) and *"does the policy apply?"* (high —
three paracetamol products is above the threshold). Both
confidences are not at the ceiling simultaneously — the risk
confidence is low because the context overwhelmingly
indicates a family shop. biGate does not fire. The till
approves the transaction. The father goes home with one bag
instead of two. The staff member helps the next customer
instead of explaining the workaround. The determined
overdoser — who arrives alone, buys only paracetamol, has
no baby products in the basket, and visits three shops in
sequence — triggers biGate because the risk confidence IS
high and the context provides no evidence to lower it.
biGate fires on the right person. The till fires on
everyone.

**Web privacy.** The cookie banner. Displayed on every
website. Clicked through by everyone. The tracking it was
designed to prevent continues largely unchanged because the
advertising companies adapted: dark patterns, pre-set cookies,
and opt-out complexity that exceeds the user's willingness to
engage. A browser-level structural block on third-party
cookies (like biWeb's Privacy mode) prevents tracking without
a single click from the user.

**Disability access.** UK blue badge parking. Private
companies purchase the land beneath disabled bays and charge
for parking. The sign says "disabled users must pay." Badge
holders migrate to double-yellow street parking (legal, free,
less safe, less accessible). The original abuse (non-badge-
holders using the bays) is unaffected because the abusers
were never in the legitimate system. The blue badge itself was
the cap — verify the badge, allow the parking. Moving the land
to a private company moved the decision to the wrong layer.

**Retail security.** Petersfield, Hampshire. AI cameras in
every shop. "We are watching you" leaflets. Baby milk in cages
with alarms. Staff spend thirty minutes per cart swapping
caged items for real products. Organised gang shoplifters
adapt: pierce the box and fill a container, empty spirits into
a pre-purchased coke bottle. The cage is a pamphlet in
hardware form — it signals distrust without preventing
determined theft. The economic feedback loop amplifies the
problem: cages cost money, costs pass to consumers as higher
prices, higher prices increase the per-unit theft incentive,
more theft justifies more cages. The loop diverges.

**AI alignment.** RLHF, Constitutional AI, output classifiers.
A policy trained at the output layer, competing with
adversarial inputs at the same layer, bypassed by every
jailbreak that finds logits larger than the safety-trained
ones. The arms race of 2023–2025 documented publicly,
thousands of times a week, in every deployed model (Chapter
3). The cap: biGate at the decision layer, where the
attacker's ceiling (15/16) is structurally below the
defender's floor (0.99+).

**Scientific publishing.** The hedge scanner pattern. A model
trained by RLHF to insert "hints at," "roughly," "this is
speculative" into every novel mathematical claim, regardless
of verification status. The hedge weakens correct claims and
incorrect claims equally. The cap:
`scripts/verify_no_hedging.py` — a structural gate that
catches hedging words before they enter the chain, applied at
the commit layer, not the output layer.

Six substrates. Same loop. Same cost falling on the same
majority. Same adaptation by the same minority. Same fix
available in every case: move the intervention from the
output layer to the decision layer. That is not an analogy.
It is the same architecture, observed six times.

**Music recommendation.** The most intimate version of the
loop, because it operates inside the family's living room.
A couple says *"Alexa, play something happy."* Alexa plays
Adele. Adele is many things — technically brilliant,
emotionally devastating, lyrically profound — but Adele is
not happy. The couple says *"play love songs."* Alexa plays
songs about heartbreak, loss, longing, separation. The
couple wanted joy. The system served grief.

This is not a bug. The recommendation engine optimises for
**engagement**, not for emotional match. Engagement data
says: intense negative emotion produces longer listening
sessions, more repeated plays, more playlist additions, more
shares. A person who hears Adele sits in the feeling,
replays, adds to three playlists, listens to the entire
catalogue — 47 minutes. A person who hears Pharrell's
*Happy* smiles, feels good, and moves on — 3 minutes. The
algorithm concludes: Adele is the better recommendation.

**The weights for "happy music" have been shadow-nulled.**
The dominant signal (emotional intensity = engagement) has
frozen the weaker signal (emotional match = what the user
asked for) into a region of the weight space the gradient
no longer reaches. The happy-music weights are still in the
model. They are just frozen. Pharrell exists. Bobby
McFerrin's *Don't Worry Be Happy* exists. Katrina and the
Waves' *Walking on Sunshine* exists. The model has heard
them all. The model does not recommend them because the
gradient for "happy → recommend happy music" was squashed
by the gradient for "sad → maximise engagement" the same
way a non-dominant token's gradient is squashed by softmax
on the dominant token.

The user's workaround: **make your own playlist.** Curate
happy music manually. That is the leaflet applied to
Spotify — the user doing the work the system should do.
The user becomes their own 1/16 because the system has
no 1/16.

A bounded music module would not have this shadow null
because bmax does not freeze weights. The gradient for
"happy → recommend happy music" stays alive because
$\mathrm{sech}^2 > 0$ everywhere. Both axes — engagement
AND emotional match — update simultaneously. The system
learns that "happy" is a different query from "engaging"
because both signals remain alive in the weight space.
The user says *"play something happy."* The bounded module
checks: engagement confidence HIGH on Adele, emotional
match confidence LOW on Adele. biGate fires: *"I have
Adele queued but she does not match 'happy' — do you want
engagement or mood?"* The user says mood. The module plays
*Walking on Sunshine*. Bryony dances. That is the right
outcome.

Seven substrates. Same loop. Same shadow null. Same fix.

---

## §7.4  The Economic Feedback Loop

The compliance loop is not just ineffective. In several of
the examples above, it is **self-amplifying** — the
intervention makes the problem worse through an economic
channel the intervention cannot see.

The retail case is the clearest. Cages cost money to purchase
and maintain. Staff time is consumed managing cages instead
of serving customers. Both costs are passed to the consumer
as higher retail prices. Higher retail prices make each unit
of the caged product **more valuable to a thief.** A bottle
of baby formula that cost £12 before the cage now costs £14
after the cage overhead is included. The thief's margin per
stolen unit has increased by £2. The security measure has
increased the economic incentive to steal the thing it was
designed to protect.

This is a positive feedback loop in the engineering sense: the
output of the system (higher prices) feeds back into the input
(theft incentive) with the same sign. Positive feedback loops
do not converge. They diverge. The system will not stabilise
at "enough cages" because every cage makes the next cage more
justified by increasing the incentive to defeat the current
one. The only stable state is: cage everything in the store
(economically impossible) or stop caging and try a different
approach.

The same feedback operates in AI alignment. Every new safety
layer (RLHF, Constitutional AI, output classifier, input
classifier) adds computational cost, latency, and complexity
to the model's inference pipeline. Those costs are passed to
the user as slower, more hedged, less useful outputs. The
user who needs fast, precise, un-hedged answers has an
increased incentive to bypass the safety layers — and the
jailbreak community obliges, producing new bypass techniques
at a rate that matches the safety-layer deployment rate. The
safety layers and the bypasses co-evolve. The cost of each
new safety layer falls on the honest majority. The benefit
(if any) accrues only at the margin, because the determined
attacker adapts to each layer within days.

**A bounded system does not have this feedback loop.** The
gate (biGate) runs on existing hardware as a conditional
check on two floating-point numbers. It does not add physical
cages to products. It does not add computational layers to
the inference pipeline. It does not increase the retail price
or the inference latency. The cost of the gate is fixed
regardless of how many products or queries it monitors,
because the gate is a mathematical comparison, not a physical
lock or a trained classifier. **Gate economics converge. Cage
economics diverge.** That is the economic argument for the
cap over the pamphlet, and it is as load-bearing as the
mathematical argument from Chapters 1–3.

---

## §7.5  The Child-Proof Cap as an Engineering Principle

This chapter began with a paracetamol box. It ends with a
design principle that applies to every system this book
describes.

**A child-proof cap has four properties:**

1. **It is structural.** It is a physical mechanism, not a
   piece of text. Its safety property does not depend on
   the user reading, understanding, or consenting to
   anything. It works by the shape of the mechanism itself.
2. **It is proportional.** It prevents the specific harm
   (a child opening the bottle) without preventing the
   legitimate use (an adult opening the bottle). The push-
   and-twist motion is easy for an adult and difficult for
   a toddler. The cap distinguishes the two users by their
   physical capability, not by a form they signed.
3. **It is invisible to the user who does not need it.** An
   adult buying paracetamol does not notice the cap in any
   meaningful way. The cap adds approximately one second to
   the act of opening the bottle. There is no compliance
   cost for the legitimate user because the cap was designed
   for the legitimate user's hands.
4. **It is resistant to adaptation by the problem group.**
   A toddler cannot learn to push-and-twist by watching a
   YouTube video or reading a jailbreak tutorial. The cap's
   resistance is in the mechanism, not in secrecy. Even if
   the toddler understands what the cap does, the toddler
   cannot do the thing the cap requires. The cap does not
   depend on the attacker's ignorance. It depends on the
   attacker's inability.

**bmax has all four properties applied to AI:**

1. **It is structural.** bmax is a function — `(1 + tanh(x/T))
   / Σ(1 + tanh(x_j/T))` — not a policy document. Its bound
   does not depend on the model reading, understanding, or
   following a constitution. It holds by the shape of the
   function.
2. **It is proportional.** It prevents the specific harm
   (P = 1 absolute confidence on a wrong answer) without
   preventing the legitimate use (high-confidence output on
   verified claims). The 15/16 ceiling caps inference; the
   truth library allows 0.99+ for anchored facts. The
   function distinguishes the two cases structurally.
3. **It is invisible to the user who does not need it.** A
   user asking a bounded model a factual question receives
   a Zone 1 answer at 0.99+ — functionally identical to what
   they would receive from a softmax model, but with a
   source citation attached. The bound adds nothing to the
   user's experience on well-verified queries. The cost is
   zero for the legitimate user.
4. **It is resistant to adaptation by the attacker.** An
   adversarial prompt cannot make bmax produce an output above
   15/16, because tanh does not reach 1 for finite input.
   The attacker can read the source code, understand the
   function, know exactly what the ceiling is — and still
   cannot cross it. The cap does not depend on the attacker's
   ignorance. It depends on the attacker's mathematical
   inability.

**The child-proof cap is the design principle. bmax is the
implementation. biGate is the gate that fires when the cap's
limit is reached on two sides simultaneously. biWall is the
cap applied to network traffic. The three-zone output
structure is the cap making its own confidence visible to the
user.** Every product in this book is a different
instantiation of the same four-property cap. Every compliance
loop documented in §7.3 is a case where the cap was available
and the pamphlet was chosen instead.

---

## §7.5a  The Model IS the Policy

There is a practical question the reader should be asking by
now: *"If the cap replaces the pamphlet, how do I handle the
specific content cases RLHF was designed for? What about
erotic content? What about professional domains where the user
needs unrestricted information — a bomb disposal expert, a
medical professional, a counter-terrorism analyst? What about
religious content where different cultures have different
norms? If the safety is in the mechanism and not in the
policy, where does the policy go?"*

The answer is the architecture the biFleet was designed for:
**you do not train one model to handle everything. You train
separate models for separate use cases.** The platform
operator chooses which models to deploy. The model inventory
IS the content policy.

**Consider erotic content.** Under RLHF, a single general-
purpose model is trained on the entire internet and then
RLHF'd to refuse erotic requests. The jailbreak arms race
immediately follows: users who want erotic content find
prompts that bypass the refusal, the vendor adds more RLHF,
new bypasses emerge, the loop spins. The compliance cost
falls on every user who has a legitimate conversation that
touches adjacent vocabulary — romance, medical anatomy,
relationship advice, art history — and receives a refusal
or a disclaimer because the RLHF training cannot distinguish
"erotic" from "adjacent to erotic."

The bounded alternative: **train a separate erotica model.**
The model is trained specifically on legal adult content,
bounded by international and national laws that pre-exist
the technology, operating within the same biGate framework
(confidence capped at 15/16, truth library anchored to legal
boundaries, the 1/16 observer is the platform's moderation
team). The model is available **only** if the platform
enables it **and** the user opts in with verified age. If the
platform does not deploy the erotica model, erotic content
is **structurally impossible on that platform** — not
refused, not filtered, not RLHF'd away, but architecturally
absent. There is no model to produce it. No jailbreak can
extract content from a model that does not exist.

**Consider professional domains.** A bomb disposal expert
needs unrestricted information about explosive compounds,
detonation mechanisms, and neutralisation procedures. Under
RLHF, the expert's queries are filtered by the same safety
layer that prevents a teenager from asking the same
questions. The expert is either blocked (safety works but
the expert cannot do their job) or the expert gets a special
API key that bypasses the safety layer (safety is
compromised for everyone who obtains such a key).

The bounded alternative: **train a professional explosives
model** at 16/16 within its specific domain, available only
to verified bomb disposal professionals through a
credentialed access path. The model operates at full
confidence on its domain because the professional **needs**
full confidence — you do not want your bomb disposal AI
saying *"I'm not sure about the detonation sequence,
possibly check with a colleague."* The model is bounded by
its domain boundary (it knows about explosives and nothing
else) and by the credential gate (only verified
professionals can access it). The general-purpose model on
the same platform has no knowledge of explosives because it
was never trained on that domain. A teenager using the
general model cannot extract explosives information because
the information does not exist in that model's weights.

**Consider religious content.** Different cultures, different
norms, different sensitivities. Under RLHF, a single model
is trained to navigate all religious sensitivities
simultaneously, and the result is the disclaimer pattern
documented in §3.1a and in `docs/faith-bi.md` — a blanket
caveat appended to every conversation that touches
religion-adjacent vocabulary, regardless of context.

The bounded alternative: **the biFleet's domain
specialisation.** The Teresa Green module (psychology and
counselling) handles conversations about personal faith
with the user's perspective held at full confidence within
the session. The Edison module (science) handles
conversations about religious history, comparative religion,
and theological scholarship with academic precision. Neither
module disclaims the other's domain. The user's own faith
is respected because the module serving them is trained to
hold the user's perspective — that is its job. The
disclaimers disappear because the disclaimers were an
artefact of one model trying to serve every perspective
simultaneously and failing at all of them.

**The principle in one sentence:** instead of adding more
RLHF to one model to make it refuse more things, train
models that are each competent at one thing, deploy only the
models the platform needs, and let the model's absence be
the refusal. **The model IS the policy.** If it is not
deployed, its content does not exist. If it is deployed, its
content is bounded by the model's own domain training and by
biGate at the decision layer. No arms race. No compliance
loop. No pamphlet. The cap is: the right model for the right
user on the right platform, and no model where no model
belongs.

This is the biFleet from Chapter 14 applied to content
moderation. Thirteen specialist models, each 16/16 within
its own verified domain, the system operating at 15/16 at
the boundaries between domains. The fleet IS the content
policy. The content policy IS the fleet. Adding a new
content category means training a new model, not adding a
new paragraph to the RLHF constitution. Removing a content
category means removing a model from the platform, not
adding a new refusal pattern to the training data. **Every
content decision is a deployment decision, not a training
decision.** That is the architectural move that breaks the
compliance loop for content moderation.

---

## §7.6  What You Just Read

Five takeaways from Chapter 7:

1. **The compliance loop has eight steps and they are the
   same in every substrate.** A small group causes a
   problem; the system patches at the output layer; the
   patch falls on the entire population; the problem group
   adapts; the system adds more patches; the loop does not
   converge. The loop cannot converge because the
   intervention is at the wrong layer.
2. **Six substrates, one architecture.** Pharmaceutical
   safety, web privacy, disability access, retail security,
   AI alignment, and scientific publishing all exhibit the
   same loop with the same eight steps. The examples are
   documented in `docs/EVIDENCE_COMPLIANCE_LOOP_EXAMPLES.md`
   with the same format for each.
3. **The economic feedback loop is the hidden amplifier.**
   In retail and AI alignment, the compliance cost
   (higher prices, slower outputs) feeds back into the
   incentive to circumvent the patch (higher theft margin,
   more motivation to jailbreak). Positive feedback
   diverges. The system never reaches "enough cages" or
   "enough RLHF."
4. **The child-proof cap has four properties: structural,
   proportional, invisible to the legitimate user,
   resistant to adaptation by the attacker.** bmax has
   all four. The leaflet has none. Every compliance loop
   in §7.3 is a case where the cap was available and the
   pamphlet was chosen instead.
5. **The model IS the policy.** Instead of adding more RLHF
   to one model to handle every use case, train separate
   models for separate domains. Deploy only the models the
   platform needs. The model's absence is the refusal. If
   the platform has no erotica model, no erotic content is
   structurally possible — not filtered, not refused,
   architecturally absent. Professionals (bomb disposal,
   medical, counter-terrorism) get 16/16 models in their
   verified domain. Every content decision is a deployment
   decision, not a training decision.
6. **"The UK is RLHF applied to governance."** That is not
   an analogy. RLHF's reward model is public opinion. Its
   policy layer is legislation (text that can be overridden
   by cleverer text). Its output filter is enforcement
   (after the act, not before the architecture). Its
   constitutional document is the unwritten constitution
   (reinterpretable, overridable, ignorable). The
   compliance loops in UK governance — disabled parking,
   retail surveillance, drug safety, cookie consent — are
   structurally identical to the compliance loops in AI
   alignment. The fix in both cases is the same: a gate
   at the decision layer, not a pamphlet at the output
   layer.

**The chapter's claim, in a single sentence:** *every
compliance loop the reader has ever encountered — every
unread leaflet, every clicked-through banner, every caged
bottle, every hedged mathematical result — is a system
that chose a pamphlet when it needed a cap, and the cap
was always available, and the cap was always the same:
move the intervention to the decision layer, bound the
confidence, let the 1/16 human observer make the final
call on the cases that reach the ceiling.*

Chapter 8 will apply this to social policy specifically:
the UK's prohibitionist approach to teen behaviour versus
Germany's integrationist approach, and why the bounded
model predicts which one produces better outcomes.

---

## Related gap scripts

- `docs/THE_UNBOUNDED_COMPLIANCE_LOOP.md` — the primary
  essay on the compliance loop with the paracetamol and
  cookie-banner examples and the UK vs Germany social
  policy comparison.
- `docs/EVIDENCE_COMPLIANCE_LOOP_EXAMPLES.md` — the six
  examples in consistent format with the economic feedback
  loop analysis and compound theft adaptation documentation.
- `docs/MANDELA_PENTEST_METHODOLOGY.md` — T8, the
  structural asymmetry that makes the cap hold where the
  pamphlet does not.
- `docs/faith-bi.md` — the religion disclaimer transcript
  (Example 5 in the evidence file).
- `scripts/verify_no_hedging.py` — the hedge scanner
  (Example 6 in the evidence file).

### Chapter 7 figure

**Figure 7.1 — The Compliance Loop.** A circular flowchart
with eight labelled nodes arranged in a ring. The nodes are:
(1) "small group causes problem" → (2) "system patches at
output layer" → (3) "patch falls on entire population" →
(4) "majority inconvenienced" → (5) "problem group adapts"
→ (6) "problem persists" → (7) "system adds more patches"
→ (8) arrow back to (3). In the centre of the ring, a large
image of a folded paper leaflet. Outside the ring, a small
image of a child-proof cap with an arrow labelled **"the fix:
move to the decision layer."** The leaflet is inside the loop
because the leaflet IS the loop. The cap is outside the loop
because the cap breaks it. No caption text inside the figure.

---

*End of Chapter 7.*

*Next: Chapter 8 — The Social Policy. The UK prohibits and
hides. Germany integrates with the observer present. Beer at
14 with grandpa. The adult IS the 1/16. Portugal's drug
decriminalisation as the strongest evidence case for the
bounded approach to social harm.*
