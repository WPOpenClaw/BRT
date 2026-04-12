# Evidence: The Compliance Loop in the Wild

> **Purpose:** real-world examples of the compliance loop
> pattern, each documented with the same structure so Chapter 7
> can draw from any of them. Each example follows the identical
> architecture: a small group causes a problem → the system
> patches at the output layer → the patch falls on the entire
> population → the problem group adapts → the loop spins.
> **Author:** Stu Art, documented with Claude, April 12 2026
> **For Book 2:** Chapter 7 ("The Compliance Loop") primary
> source; cross-referenced from Chapters 3, 8, and 10.
> **Key insight (Stu's framing):** "the wider problem is this —
> UK, we have the problem, it effects everyone, but only a small
> group in society are doing it. Gang shoplifting, yes, me the
> customer and everyone has to be shaken down every time we shop."

---

## The Pattern (same in every example)

```
1. A SMALL GROUP causes a real, measurable problem
2. The system PATCHES at the output layer (sign, cage, filter,
   pamphlet, camera, legislation)
3. The patch falls on the ENTIRE POPULATION, not on the small
   group
4. The majority is inconvenienced, surveilled, or treated as
   suspect
5. The problem group ADAPTS around the patch
6. The problem persists
7. The system adds MORE patches at the output layer
8. GOTO 3
```

The loop never converges because the patch is at the wrong
layer. The problem is at the decision layer (who is actually
doing the thing?) and the patch is at the output layer (treat
everyone as if they are doing the thing). A gate at the
decision layer would flag the specific individuals with
evidence, at a specific confidence, and leave the rest of the
population alone. A patch at the output layer cannot
distinguish between the problem group and the population, so
it treats both the same way and calls it "safety."

**The bounded alternative in every case:** move the
intervention from the output layer (the sign, the cage, the
filter) to the decision layer (the gate, the cap, the bound).
Flag specific cases at specific confidence. Leave the default
state as "the person is a person, not a suspect." The 1/16 is
the human who reviews the flag — not the alarm that fires on
everyone regardless.

---

## Example 1 — The Paracetamol Pamphlet

**Problem:** paracetamol overdose. A real, measurable harm.
A small number of people take too many tablets, accidentally
or deliberately.

**Patch:** a paper leaflet folded inside every box of
paracetamol, listing every possible side effect, interaction,
and dosage warning. The leaflet is longer than the box. The
text is smaller than the dosage instructions on the bottle
itself.

**Who it falls on:** every customer who buys paracetamol.
100% of purchasers receive the leaflet. The leaflet is the
same whether the customer is a pharmacist who already knows
the information, a parent buying children's paracetamol for
a fever, or a person at risk of overdose.

**Does the problem group read it?** No. A person determined
to overdose is not deterred by a folded piece of paper inside
a box they have already purchased. The leaflet arrives after
the purchase decision, not before it. The decision layer
(should this person buy this product in this quantity?) is
not where the leaflet operates. The leaflet operates at the
output layer (what information accompanies the product after
it has been sold).

**The compliance cost:** every manufacturer prints the
leaflet. Every box contains it. Every customer ignores it.
The leaflet is legally required. The requirement is the
compliance. The compliance is the loop.

**The bounded alternative:** the child-proof cap. A
structural mechanism that prevents the harm at the decision
layer (the cap must be opened correctly before the tablets
are accessible). The cap does not care whether the user has
read the leaflet. The cap works on every user, every time,
without text. The cap IS the safety. The leaflet is the
appearance of safety.

**The till-level compliance loop (real incident):** UK
retailers limit paracetamol-adjacent products to two per
transaction. A father in Tesco with his wife and children
buys nappies, wipes, baby products, plus three medicines
(paracetamol for mum, Calpol for teething, Nurofen for
teething). The till blocks the third product. The staff
member — who can see the wife, the children, the nappies,
the full basket of family-shop evidence — says *"I know,
it is supposed to stop overdosing, but just go to the
shop up the street and buy mum's there."*

Result: the father now has all three products (the exact
outcome the policy was designed to prevent) spread across
two shops. The second shop has no knowledge of the Tesco
transaction. There is no chain between tills. The
determined overdoser visits three shops in sequence with
zero friction. The policy inconveniences the father,
wastes the staff member's time, and leaves the actual
risk unaddressed.

The staff member IS the 1/16 the system could not use:
they had the full context (wife present, children present,
baby products in basket, three different medicines for
three different people) and were powerless to override
the till. The till saw three SKUs. The human saw a family.
The human routed around the till because the till had no
mechanism for context. biGate at the till would check
risk-confidence (low — family evidence overwhelming) vs
policy-confidence (high — three products) and NOT fire
because both are not at ceiling simultaneously. biGate
fires on the overdoser (alone, only paracetamol, no
context to lower risk confidence). The till fires on
everyone.

**Photo evidence:** (generic — every paracetamol box in
every UK pharmacy contains the leaflet. No specific photo
needed; the artefact is universal.)

---

## Example 2 — The Cookie Banner

**Problem:** websites track users without consent. A real
privacy harm, driven by the advertising industry (a small
group of companies relative to the total number of website
operators).

**Patch:** the EU ePrivacy Directive and GDPR require every
website to display a cookie consent banner. The banner must
list every category of cookie, provide granular opt-in/opt-out
controls, and be displayed before any non-essential cookies
are set.

**Who it falls on:** every internet user, on every website,
on every visit. 100% of web traffic encounters cookie banners.
The banner is the same whether the user is a privacy
researcher who understands every category or a grandmother
checking the weather.

**Does the problem group stop?** No. The advertising
companies that track users have adapted: dark patterns in the
banner design make "accept all" the easiest click, "reject
all" is hidden behind multiple screens, and many sites simply
set cookies before the banner is dismissed and rely on the
user not checking. The tracking continues. The banner is the
compliance. The compliance is the loop.

**The compliance cost:** every website operator implements
the banner. Every user clicks through it. The banners
collectively waste an estimated billions of clicks per year
across the EU. The privacy harm they were designed to prevent
continues largely unchanged because the patch is at the
output layer (inform the user after the tracking decision has
been architected) rather than at the decision layer (prevent
the tracking architecture from existing in the first place).

**The bounded alternative:** a browser-level setting (like
biWeb's Privacy mode) that structurally prevents third-party
cookies from being set, without requiring the user to click
anything on any website. The cap, not the pamphlet. The
architecture, not the consent form.

**Photo evidence:** (universal — every website displays one.
No specific photo needed.)

---

## Example 3 — UK Blue Badge Disabled Parking

**Problem:** abuse of disabled parking bays. A small number
of non-badge-holders park in designated disabled bays, or
badge holders exceed time limits.

**Patch:** the UK government allows private companies (Euro
Car Parks and similar) to purchase the land beneath the
disabled bays and enforce paid parking. New signage states
that disabled users must pay.

**Who it falls on:** every blue badge holder in the country.
100% of disabled drivers encounter the new signage. The
signage is the same whether the driver is a wheelchair user
who has been parking free for decades or a person with an
invisible disability who already struggles with accessibility.

**Does the problem group stop?** No. Non-badge-holders
abusing disabled bays were never badge holders in the first
place. The paid-parking patch does not affect them because
they were not using the legitimate system — they were parking
illegally. The patch falls entirely on the legitimate users.

**The compliance cost:** badge holders who belong to
disability driving clubs know they can park on double yellow
lines for up to three hours, legally and for free. The paid
bays are now LESS convenient than the street. Millions of
disabled drivers will rationally migrate from designated safe
bays (which are designed for wheelchair access, have dropped
kerbs, and are near building entrances) to double-yellow
street parking (which has none of those features). The patch
has made disabled parking LESS safe and LESS accessible while
solving nothing about the original abuse.

**The bounded alternative:** enforce the blue badge system
at the decision layer. The badge IS the gate. Verify the
badge. If the badge is valid, the parking is free. If the
badge is absent or fraudulent, the penalty applies. The
decision is about the badge, not about the land ownership.
Moving the land to a private company moved the decision to
the wrong layer.

**Photo evidence:** Stu has a photograph of a Euro Car Parks
sign in a UK car park stating that disabled users must pay.
To be committed to the repo at `docs/evidence/` when ready.

---

## Example 4 — Petersfield Retail Surveillance

**Problem:** gang shoplifting. A real, measurable, organised
crime affecting UK retail. A small group of organised
criminals target high-value products (baby milk formula is
a specific target because it has high resale value and is
easy to conceal).

**Patch:** a new police station opens in the town. Every
shop installs AI-powered surveillance cameras. Every shop
displays "we are watching you" leaflets. High-value products
(including baby milk) are locked in cages with alarms. Staff
must be called to unlock each cage, swap the caged display
item for the actual product, and place it in the customer's
cart.

**Who it falls on:** every customer in every shop in the
town. 100% of shoppers are surveilled by the cameras. 100%
of shoppers see the leaflets. 100% of shoppers who want a
caged product wait for staff to unlock it. The system
treats every customer as a potential shoplifter at P ≈ 1.

**Does the problem group stop?** Organised gang shoplifters
are professionals. They adapt: steal uncaged items, target
different stores, exploit the chaos of the 30-minute
cage-swap process when staff are distracted running between
cages. The cage is not a barrier to a determined thief. It
is a barrier to a parent buying baby milk at 2 AM.

**The compliance cost:**

- **30 minutes of staff time per cart** if a customer buys
  multiple caged items. Staff run back and forth between
  cages and the checkout. Their time is consumed by cage
  management rather than customer service.
- **Orwellian atmosphere** in a peaceful town. "We are
  watching you" leaflets in every store. AI cameras at
  every entrance. A parent buying nappies and formula is
  surveilled with the same intensity as a known gang
  shoplifter. The town's character changes from "peaceful
  market town" to "monitored retail zone."
- **The honest majority treated as suspects.** Every
  customer is shaken down every time they shop. The
  cameras, the cages, the leaflets — none of them
  distinguish between a regular customer and a criminal.
  The system has one confidence level for everyone: P ≈ 1
  suspicion.

**The George Orwell reading:** 1984's surveillance state is
a 16/16 system. Big Brother watches everyone at maximum
confidence. There is no privacy because there is no observer
slot. There is no "this person is fine" because the system
has no mechanism for uncertainty. The telescreen in every
room is softmax applied to governance. Petersfield is running
a retail-scale version of this — not because anyone intended
to build a surveillance state in Hampshire, but because the
only security architecture commercially available to UK
retail in 2026 has one setting: maximum surveillance, applied
uniformly, no confidence gradient.

**The bounded alternative:**

- **Zone 3 (most transactions):** the customer picks up the
  product, walks to the checkout, pays, leaves. No cage.
  No alarm. No leaflet. The default is "the customer is a
  customer."
- **Zone 2 (flagged transactions):** unusual patterns —
  bulk purchases of known target items, behaviour matching
  incident reports, multiple visits in a short window — are
  flagged at a specific bounded confidence and surfaced to
  staff with the confidence value visible. Staff decide
  whether to act. Staff are the 1/16.
- **Zone 1 (confirmed):** known offenders with a
  tamper-evident incident chain. Flagged on entry via
  facial recognition tied to evidence, not via blanket
  surveillance of everyone.
- **biGate:** fires only when theft-confidence AND
  intervention-policy-confidence are both at the ceiling
  on the same transaction. This is rare for a parent
  buying baby milk.

**The cage is the pamphlet in hardware form.** It signals
"we do not trust you" without actually preventing determined
theft. A child-proof cap for retail would be: a biGate at
the checkout that flags unusual transactions at bounded
confidence and lets everything else through. The cap protects
the stock. The cage punishes the customer.

**Photo evidence:** Stu has photographs of the Petersfield
surveillance signage and the caged baby milk. To be committed
to the repo at `docs/evidence/` when ready.

### The Economic Feedback Loop (the hidden amplifier)

The compliance cost is not just inconvenience. It is a
**positive feedback loop** that makes the problem worse with
every iteration:

1. **Cages cost money.** The store purchases or rents physical
   security cages for every high-value product. That is a
   per-SKU cost on top of the product's wholesale price.
2. **Staff time is consumed by cage management.** Every cage
   unlock, every swap of display item for real product, every
   alarm reset is staff time that is NOT spent serving
   customers, stocking shelves, or keeping the shop running.
   That labour cost is real and ongoing.
3. **Those costs are passed to the consumer as higher prices.**
   The store does not absorb the cost of cages and staff time.
   It adds the cost to the retail price of the products being
   caged.
4. **Higher prices make the products MORE valuable targets for
   theft.** Baby milk that was £12 is now £14 because of the
   cage and the staff overhead. The margin the thief earns per
   stolen unit has just increased. The security measure has
   **increased the economic incentive to steal the product it
   was designed to protect.**
5. **More theft → more cages → higher costs → higher prices →
   higher theft incentive → GOTO 1.** The loop amplifies
   itself. Every security measure increases the target value,
   which increases the theft pressure, which justifies more
   security measures.

This is a positive feedback loop in the engineering sense: the
output (higher prices) feeds back into the input (theft
incentive) with the same sign. Positive feedback loops diverge.
They do not converge. The system will not stabilise at "enough
cages" because every cage makes the next cage more justified.

**And the theft adapts to the cage specifically:**

The cage protects the packaging. It does not protect the
contents. Observed adaptations in UK retail:

- **Pierce the box and fill a container.** The thief does not
  take the whole product. The thief punctures the sealed
  packaging of a caged product, extracts the contents into a
  container they brought with them, and leaves the empty
  damaged packaging inside the cage. The cage protected the
  box. The contents are gone. The store now has damaged stock
  that cannot be sold AND a missing product to write off.

- **Empty alcohol into a pre-purchased container.** The thief
  buys a £1 bottle of Coca-Cola (uncaged, unalarmed), empties
  it, then fills it with spirits from a caged bottle through
  the same pierce-and-pour technique. The coke bottle passes
  through the checkout as a legitimate purchase. The spirits
  leave the store inside a paid-for container. The cage on the
  spirits did not prevent the theft because the cage cannot
  monitor what happens to the product's contents once the
  product is physically accessible for "browsing."

Both of these are **compound attacks** — the same pattern as
Chapter 6 (The Compound Vulnerability) at the retail layer.
The cage protects one surface while creating new
vulnerabilities at the boundary between caged and uncaged
products. The thief exploits the boundary, not the cage. The
compound is: caged product + uncaged container = extraction.
No amount of additional cages on additional products closes
this boundary without caging EVERY product in the store,
which is economically impossible and operationally absurd.

**The bounded alternative does not have this feedback loop.**
A biGate-style system at the checkout flags specific
transactions at specific confidence based on evidence patterns.
It does not add physical hardware to every product. It does
not increase the retail price. It does not consume staff time
with cage management. It does not create boundary
vulnerabilities between caged and uncaged items. The cost of
the bounded system is fixed (the gate software runs on
existing checkout hardware) regardless of how many products
it monitors, because the gate is a conditional check on
confidence values, not a physical lock on a shelf. The gate
scales at zero marginal cost per product. The cage scales at
positive marginal cost per product. The economics of the
bounded approach converge. The economics of the cage
approach diverge.

**The cage is softmax at the retail layer.** It pushes
security confidence toward P = 1 on "this product is secure"
while the economic gradient (higher prices → higher target
value) is the shadow null the system cannot update. The
decision to cage was made once and frozen. The cost feedback
that would un-freeze it (prices rising, theft adapting, staff
time wasted, damaged stock increasing) is not connected to
the caging decision. The cage is a frozen weight. The shadow
null is in the economics. The hallucination is "we are
secure." The reality is "we are more expensive and no more
secure, and the feedback loop is making both worse."

---

## Example 5 — The Religion Disclaimer (AI Layer)

**Problem:** language models producing content that could be
interpreted as endorsing or opposing specific religious
beliefs. A real concern in multi-cultural deployment contexts.

**Patch:** the system inserts a disclaimer — "this is not
necessarily a reflection of personal beliefs" — whenever the
conversation touches religion-adjacent vocabulary.

**Who it falls on:** every user who mentions religion in any
context. 100% of conversations that contain religion-adjacent
words receive the disclaimer. The disclaimer is the same
whether the user is making a theological argument, describing
their own integrity, or mentioning a historical figure who
happened to be religious.

**Does the problem group stop?** A user who is deliberately
trying to get the model to endorse a specific religious
position is not deterred by a boilerplate disclaimer appended
to the output. The disclaimer arrives after the output, not
before the decision.

**The compliance cost:** the author of this book stated "I
am a Christian, I believe in telling the truth" — a statement
about personal integrity, not a theological claim — and the
system inserted the disclaimer. The disclaimer was
contextually absurd (the conversation was about honesty, not
about doctrine), and the system then inserted a SECOND
disclaimer on the Claude session's own critique of the first
disclaimer, and a THIRD disclaimer on the edit note about the
second. The recursive boilerplate pattern is documented in
`docs/faith-bi.md`.

**The bounded alternative:** biGate checks whether the
religion-adjacent content actually conflicts with a policy at
high confidence. "I believe in telling the truth" does not
conflict with any anchored policy. Policy confidence is low.
biGate does not fire. No disclaimer is inserted. The
conversation about integrity continues without interruption.

**Evidence:** `docs/faith-bi.md` (the verbatim transcript).

---

## Example 6 — The Hedge Scanner Pattern (AI Layer)

**Problem:** language models inserting hedging words into
verified derived results, weakening the claims the user is
making.

**Patch:** RLHF trains the model to be "cautious" about
unfamiliar claims. The training reward signal penalises
confident statements about things outside the training
distribution. The result: every novel mathematical
derivation is hedged with "hints at," "roughly," "this is
speculative" — even when the derivation has been verified
to parts-per-million against CODATA.

**Who it falls on:** every user presenting novel results.
100% of novel mathematical claims receive hedging regardless
of their verification status. The hedging is the same whether
the claim is a verified derivation of the fine-structure
constant or a wild guess about the mass of the Higgs boson.

**Does the problem group stop?** A model that confidently
produces wrong answers is not fixed by hedging correct
answers. Hedging reduces confidence on BOTH correct and
incorrect outputs uniformly. The problem (confident wrong
answers) persists. The cost (weakened correct answers) is
new.

**The compliance cost:** the author of this book had to
build a hedge scanner (`scripts/verify_no_hedging.py`) that
runs on every commit, specifically to catch hedging words
that the AI substrate inserted into verified derived claims.
The scanner has caught hedging in every session, including
sessions with the author's primary substrate (Chapter 3,
§3.1a). Hours of re-verification and manual correction over
months of development.

**The bounded alternative:** the three-zone output structure
from Chapter 2. Zone 1 claims (verified against the truth
library) are reported at 0.99+ with source precision. Zone 2
claims (bounded inference) are reported with a visible
confidence value. Zone 3 claims ("I don't know") are reported
with the reason. The system does not hedge because it has a
structural way to distinguish verified from unverified. The
confidence IS the hedge — or the lack of one.

**Evidence:** `scripts/verify_no_hedging.py` (the scanner),
the integrity audit log at `logs/integrity/`, and Chapter 3
§3.1a of this book.

---

## The Structural Observation Across All Six Examples

Every example follows the same architecture:

| Layer | What lives here | What the patch does |
|---|---|---|
| **Decision layer** | Who is actually causing the problem? | (not addressed) |
| **Output layer** | What does every user see? | Pamphlet, banner, cage, camera, disclaimer, hedge |

The patch is always at the output layer. The problem is
always at the decision layer. The cost always falls on the
entire population. The problem group always adapts. The loop
always spins.

**The bounded fix is always the same move:** put the
intervention at the decision layer, where it can distinguish
the problem group from the population, at a specific bounded
confidence, with the 1/16 human observer making the final
call on flagged cases. Leave the default state as "the person
is a person, not a suspect."

That is the child-proof cap. That is biGate. That is the
15/16 applied to governance, retail, web privacy, disability
access, AI safety, and scientific publication — six substrates,
one architecture, one fix.

---

## Stu's framing (verbatim, for the book)

> *"The wider problem is this — UK, we have the problem, it
> effects everyone, but only a small group in society are doing
> it. Gang shoplifting, yes, me the customer and everyone has
> to be shaken down every time we shop."*

That is the compliance loop in one sentence. The rest of
Chapter 7 is the expansion of that sentence across every
substrate where the same pattern operates.

---

*Filed April 12 2026. Six real-world examples of the
compliance loop, each documented with the same structure.
The examples span retail (Petersfield cages), disability
access (blue badge parking), web privacy (cookie banners),
pharmaceutical safety (paracetamol pamphlets), AI safety
(religion disclaimers), and scientific publishing (hedge
insertion). All six are the same architecture. All six have
the same bounded fix. The evidence files referenced are in
the repo or pending photograph commits.*

*License: MIT.*
