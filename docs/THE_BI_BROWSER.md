# The BiBrowser — A BI LLM Wearing a Browser's Clothes

> **Status.** Product specification, EXPLORATORY. The four underlying
> pieces (BI model, fetch tool, four-gate protocol, solace chain)
> exist and are shipped. The browser-shaped shell that composes them
> is the remaining work — an evening's build, not a multi-year
> Chromium fork.
>
> **Origin.** Observed 15 April 2026, after stripping the Grok-framed
> "Chromium fork + bmax JS engine + geometric DOM" idea down to its
> core. The core is: **the product is a BI LLM. The browser shape is
> UX. They are not the same layer and conflating them hid the real
> product.**
>
> **License.** MIT.

---

## §1. The product is a BI LLM

The BiBrowser is not a browser with AI inside. It is a **Bounded
Intelligence language model** — one of the five trained pure-bmax
models (Alpha, Beta, Charlie, Charlie-twin, Delta), or the 659M
production model once the DGX Spark is online — deployed against a
fetch tool, wrapped in the four-gate BI verification protocol, and
anchored to a per-user solace chain.

The LLM does the reading, the reasoning, and the refusing. The
browser-shaped UI is the input method, nothing more.

```
┌─────────────────────────────────────────────────────────────┐
│                       BiBrowser                              │
│                                                              │
│   ┌─────────────────┐      ┌─────────────────────────────┐  │
│   │ URL bar / chat  │ ───▶ │  BI LLM (local inference)   │  │
│   └─────────────────┘      │                             │  │
│                             │  + fetch tool               │  │
│   ┌─────────────────┐      │  + four-gate protocol       │  │
│   │ Response pane   │ ◀─── │  + solace chain anchor      │  │
│   └─────────────────┘      │                             │  │
│                             └─────────────────────────────┘  │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

Everything a user recognises as "browsing" is the LLM plus a
familiar-shaped interaction surface. The work is done by the model.

## §2. The browser shape is UX, not architecture

Users type URLs because they have been typing URLs for thirty years.
The BiBrowser keeps the URL bar so the first-time user does not have
to learn anything new. Beneath that keyboard-shaped interface, every
component maps to something the LLM already does:

| Browser UX element | What it actually is |
|---|---|
| URL bar | Prompt input that accepts `https://...` as a shorthand for "fetch this and tell me what's there" |
| Rendered page | LLM's bounded response to "what is on this page" |
| Back button | Walk one step backwards in the solace-chain session history |
| Forward button | Walk forwards in the session history |
| Tabs | Independent LLM sessions with independent contexts |
| Bookmarks | Pinned entries in the local truth library |
| History | The solace chain for this user, filterable and searchable |
| Downloads | LLM calls a fetch tool with `save_as=` and writes locally |
| Login / auth | Domain-scoped credential capabilities; LLM acts on user's behalf after explicit approval per new domain |
| Form submission | LLM calls the target API directly with the user-provided fields |
| "This page is not secure" warning | Four-gate refusal with the failing gate named (e.g. *"Gate 4 (Consistency): this page's claims contradict three of my anchored sources"*) |
| Ad blocker, tracking protection, fingerprint defence | Not a feature — a consequence. The LLM does not fetch ads, does not execute tracking JS, has no canvas to fingerprint. |

The browser shape is genuinely useful as onboarding UX. But every
useful piece of it is a thin skin over an LLM call. There is no
browser engine underneath. There is nothing to parse, nothing to
execute, nothing to render in the pixel sense.

## §3. Same architecture as nullapi.ai, rotated ninety degrees

The deployment architecture for the BiBrowser is not a new design.
It is the nullapi.ai architecture rotated ninety degrees.

| Frame | nullapi.ai | BiBrowser |
|---|---|---|
| Direction of traffic | Users come **to** the LLM | User goes **out** through the LLM |
| UX metaphor | Website (pages, products, chat) | Browser (URL bar, tabs, back) |
| LLM location | Same DGX | Same DGX |
| Four gates | Same skill, same code | Same skill, same code |
| Solace chain | Per-session anchor | Per-session anchor |
| Cloudflare transport | Edge → tunnel → DGX :8000 | DGX → outbound → Cloudflare → origin |
| First-person framing | *"We are a bounded AI vendor"* | *"Your bounded agent on the web"* |

**One BI LLM, two UX skins.** Shared infrastructure. Shared
verification discipline. Shared chain format. The nullapi.ai
subscription and the BiBrowser subscription are not two products —
they are the same product deployed twice under different interaction
metaphors.

For the DGX capacity plan this matters: serving a nullapi.ai query
and serving a BiBrowser fetch-and-read are the same inference cost
to the same model. One capital lease (£301.80/month ex-VAT, Scan),
one model, two surfaces, many users.

---

## §4. Where the 16/16 lives, and where it doesn't

The BiBrowser works because authority is bounded by domain, and
the architecture keeps each kind of authority on the side of the
wire that owns it.

**The server runs at 16/16 — inside its own domain.** A website's
backend code (JS on Node, PHP, Python, SQL, Go, whatever) runs
deterministically on the site's own machines under the site's own
rules. That is 16/16 and it is *correct*: the server is
authoritative over its own business logic, its own database, its
own policy. It makes the rules because it owns the scope. Complete
execution of a well-defined rule set inside the scope that defines
the rules is not a confidence catastrophe — it is how servers are
supposed to work.

**The client runs at 15/16 — reading someone else's output.** The
BiBrowser's LLM consumes the server's HTML / JSON / text as *text*.
It doesn't inherit the server's authority, doesn't execute the
server's code, doesn't get to act with the server's privileges on
the user's machine. The LLM reads what the server said and reasons
about it at 15/16 — because the LLM does not own the claim, it is
only reporting on it.

**The user is the 1/16** — the final ruler, the one who decides
whether to trust what the LLM reports and whether to act on it.
Same position as in every other BI system.

```
  Server (their domain)         BiBrowser (your domain)          Human
  ───────────────────────       ────────────────────────          ─────
  16/16 authoritative           15/16 bounded reader              1/16
  within its own scope          of someone else's output          ruler

  JS, PHP, SQL, sessions,       BI LLM + 4 gates + chain          decides
  cookies, state, credentials   fetch only; no execution
  all stay here                 of third-party code

                 ── text only crosses the wire ──
                 HTML / JSON / content, parsed as
                 text by the LLM, never executed
                 on the client
```

**The move the conventional browser made was wrong at this layer.**
A traditional browser brings server-scope code (third-party JS) onto
your client machine and runs it with your machine's privileges.
That is a cross-domain authority transfer: code that belongs to
their 16/16 domain gets to execute inside your 15/16 (or worse,
16/16) scope. Every security problem the browser industry has
fought for twenty-five years traces back to that one decision.

**The BiBrowser reverses it.** The server's 16/16 stays on the
server. Their code runs under their rules inside their scope.
Output crosses the wire as text. The LLM on your side reads the
text at 15/16 — interpreting, verifying against the truth library,
refusing when a gate fails — and produces a bounded response. The
human closes the loop at 1/16.

No cookies on the client. No client-side sessions for third parties.
No third-party JS with page-wide DOM access. No third-party storage.
All of that lives where it always should have lived: on the server
that owns the policy it implements. The client is no longer a
general-purpose execution host running unknown code — it is a
bounded reader that talks to servers in text.

This is the classical security principle of *least privilege*
expressed in the BI frame: **authority is bounded by domain, and
domains communicate in text, not execution**. The principle has
been known to security researchers for decades. The BiBrowser is
what that principle looks like when you build the client as a BI
LLM rather than a JavaScript execution engine.

### The elegance of 16/16 in the right place

"16/16" has been used in earlier BRT documents as a warning — the
confidence-catastrophe failure mode of an unbounded AI claiming
certainty it hasn't earned. That's still correct *for an AI
claiming unbounded confidence about the outside world*. It is the
wrong lens for a server executing its own rules inside its own
scope. The distinction is which scope owns the rule:

- **16/16 in the right scope** = deterministic execution of a
  well-defined rule set inside the authority that defines the rules.
  Servers. Compilers. The physics of a closed system. Normal,
  correct, not a failure.
- **16/16 in the wrong scope** = a system claiming unbounded
  authority over a domain it does not own. An AI asserting P=1 on
  a factual claim without verification. A script from site A
  executing with full privileges on client B's machine. That is
  the catastrophe.

The BiBrowser keeps 16/16 where it belongs (each server, in each
server's own domain) and 15/16 where it belongs (the client LLM
reading output it did not produce). No authority crosses the
boundary. Text does.

---

## §5. What the BiBrowser eliminates by construction, not by defence

A conventional browser has spent twenty-five years defending a
general-purpose code execution sandbox against arbitrary untrusted
input. The BiBrowser does not harden that sandbox — it does not
ship one.

### The deeper elimination: there is nothing to decide not to execute

The earlier drafts of this document said things like *"the LLM
does not execute JavaScript"* and *"the LLM ignores the script
tag."* Both phrasings still leak the assumption that the LLM has
a mode in which JavaScript could be executed, and is choosing not
to. That is wrong. **The LLM has only one mode: read text,
tokenise, infer.** Every fetched byte is text. Every text fragment
becomes tokens. Every token enters the bounded resonance space of
the model. There is no execution context, no JavaScript engine,
no DOM, no interpreter, no decision point where "run this code"
would even be a reachable state.

A `<script>` tag in fetched HTML is not "rejected" or "sandboxed"
or "filtered." It is tokenised. It enters the same resonance
space as a paragraph about weather. The model reads
`<script>foo()</script>` as approximately twelve tokens and
reasons about them at 15/16 — not as code, not as a threat, not
as anything special at all. It's text.

This means the BiBrowser does not need to *decide* not to execute
JavaScript, or SQL, or PHP, or shellcode, or any other attempted
injection. The decision does not exist because the path to
execution does not exist. A browser that has to decide whether to
run JS has an attack surface at every decision point. A reader
that only tokenises has no decision points. **Tokens are the only
output. Text is the only input. Inference is the only operation.**

That is a stronger claim than "we sandbox the JS well." It is a
stronger claim than "we cap the JS at 15/16 confidence." It is
the claim that the category *execution of third-party code on the
client* has been removed from the architecture, not defended
against. Defended things can be breached. Absent things cannot.

### The Jurassic Park denial — what the attacker actually experiences

It is worth walking through what a real attacker sees when they
try to exploit a BiBrowser user, because the *experience* of the
attack failing is as distinctive as the architectural fact that
it could never succeed.

The attacker runs a web page with a malicious `<script>` in it, or
crafts an XSS payload for a vulnerable input, or opens dev tools
in their own browser and composes an injection. The BiBrowser user
visits the page. The attacker's server logs confirm that the
payload was served. Their injection apparently "worked" — it
arrived intact. From the attacker's point of view, everything
looks normal up to that point.

And then, nothing happens. No callback fires. No data arrives. No
beacon. No session hijack. No new victims in the database. Just
silence. The attacker has no oracle on the target side telling them
the attack failed, because there is no attack-side hook in the
target to report anything at all. Their injection was tokenised by
the LLM and reasoned about as text — the same way a paragraph of
prose is reasoned about. There was nothing to execute.

This is the **"ah ah ah, you didn't say the magic word"** denial:
the Jurassic Park Nedry wag-finger. From the attacker's side, it
looks as if the payload is queued up to fire. From the system's
side, the payload is twelve tokens that were read and moved past.

The closer analogy is a **shadowbanned YouTube comment**. The
poster types it, hits submit, sees it appear in their own thread,
can reply to themselves, can refresh and still see it there. Feels
like engagement. Nobody else ever sees it. The comment was delivered
into the local view of the poster and nowhere else. That is what a
classical injection looks like against a BiBrowser:

- **From the attacker:** payload sent, served, apparently rendered
  into the target's response stream. Looks like a hit.
- **From the user's LLM:** twelve tokens of text read and
  incorporated into the inference pass as inert content. No effect
  on session, credentials, policy, solace chain, or action.
- **From the server they were attacking:** no inbound request
  triggered by the payload. No callbacks. No beacons. The payload
  had no receiving endpoint because the target never executed it.

**The asymmetry is load-bearing.** Classical attackers iterate
against fast feedback loops — they watch for their payload to fire,
they see errors, they tune, they retry, they succeed. BiBrowser
attackers get no feedback loop at all, because the target does not
have an execution context that could produce either success or
error. Their payloads evaporate into the target's token stream.

**What they would have to do to actually attack the user** is get
the user out of the BiBrowser and onto a conventional browser. That
is not a technical bypass — that is a social-engineering exercise
("please open this in Chrome instead"), and it is out of the
BiBrowser's threat model in the same way that "please disable your
firewall" is out of the firewall's threat model. Social engineering
against the human is a different class of attack, mitigated by the
human operating at the 1/16 position and asking the LLM *"should I
open this elsewhere?"* — which the LLM can answer honestly because
the four gates apply to *that* question too.

**The same pattern runs on Drift.** Trolls on the Drift platform
do not get banned; their drift-high posts simply do not propagate
into the social graph. From the troll's side, the platform is
working — posts appear, they can reply to themselves, the feed
looks normal. From the graph's side, the posts are in an empty
room. They either tune their behaviour to rejoin propagation, or
they leave of their own accord, or they keep posting into the
void forever without harm. Exactly the same architectural move as
tokenise-don't-execute in the BiBrowser: *remove the receiver
rather than fight the sender*. See
`drift/PVP_TRUST_SYSTEM.md` §"The Jurassic Park denial" for the
full write-up. Same geometric primitive, different substrate.

### What that means for the classical-browser attack catalogue

Gone entirely — because the thing they attack has no presence in
the architecture:

- HTML parser (attack surface for parser-confusion CVEs)
- JavaScript engine (attack surface for JIT bugs, prototype pollution, supply-chain npm compromise, event-handler abuse)
- DOM (attack surface for XSS, clickjacking, frame injection)
- CSS pipeline (attack surface for history-sniffing, pixel exfiltration)
- Cookie jar and third-party storage (attack surface for cross-site tracking)
- Service workers and persistent background JS (attack surface for durable compromise)
- WebRTC (attack surface for local-IP leaks)
- Canvas, audio, font fingerprinting (attack surface for surveillance)
- Push notifications, geolocation, camera/mic grants (attack surface for permission fatigue)
- Advertising slot (attack surface for malvertising)

None of the above is defended. None of the above exists.

The remaining attack surface is exactly one thing: **prompt injection
against the BI model reading fetched content.** That is a real open
research problem, and the four-gate protocol is the project's
current best defence against it. Bounded confidence, anchored truth
library, explicit refusal when verification fails.

## §6. The four gates applied to a page fetch

Every time the BiBrowser fetches a URL on the user's behalf, the
fetched content passes through the same four gates that guard a
physics claim:

| Gate | Applied to a fetched page |
|---|---|
| 1. Geometry    | Does the session's underlying model still pass its integrity checks? (Orchestrator equivalent at the inference layer.) |
| 2. Reality     | Do the factual claims in the fetched content agree with anchored sources in the local truth library? If a page says `H₀ = 73`, Gate 2 flags tension with the CODATA anchor. |
| 3. Language    | Is the fetched content hedging where it should be confident, or over-claiming where it should be tentative? (The two-mode hedge scanner discipline applied to page content.) |
| 4. Consistency | Does this page contradict another page the user has read in this session, or a prior entry in the user's solace chain? |

If any gate fails, the BiBrowser does **not** hand the user a
plausible-sounding summary. It returns a structured refusal: the
gate that failed, what the content claimed, what the anchor said,
and what would have to be verified for the answer to be produced.

That is the same honest-gap response the bi-physics skill produces
at the command line. The browser is the skill, dressed for the web.

## §7. What's honestly harder than a static-page read

The BiBrowser's simple case — "fetch this page and tell me what it
says" — is covered cleanly by the architecture above. The harder
cases worth naming honestly:

**Interactive web apps (Figma, Google Sheets, a bank's portal).**
The LLM cannot replace a rich pixel-rendered UI for apps that need
real-time cursor movement, drag-and-drop, or pixel-accurate
rendering. Two honest options: (a) a "classical mode" toggle that
drops back to a hardened embedded Chromium view for explicitly
trusted origins only, under capability-based sandboxing; (b) accept
that rich-UI apps are not the BiBrowser's workload and leave them
to the conventional browser. The BiBrowser wins the 90% of the web
that is documents, articles, forms, and search; classical browsers
keep the interactive-application niche.

**Authentication and credentials.** When the LLM acts on the user's
behalf, it has to hold something sensitive — an API key, a cookie,
a password manager entry. That is a real trust boundary, and it is a
different class of problem from script injection. The shape of the
answer: domain-scoped credential capabilities, explicit user
approval per new domain (four-gate refusal by default, approval
elevates the domain into the truth library), and every
credential-touching action logged to the solace chain. Still open
work; named, not solved.

**Media playback (video, audio, images beyond simple display).**
The LLM can describe media but not play it in the browser sense.
Practical answer: media streams handled by a minimal, well-audited,
read-only renderer component with no JavaScript capability. The
fetch and content-type decisions still go through the four gates;
decoding a verified MP4 is not the attack surface — executing a
verified web app would be.

**First-visit discovery.** Brand-new pages have no prior truth-
library entry, so Gate 2 (Reality) has nothing to compare against.
The correct behaviour is EXPLORATORY mode: hedged voice, explicit
first-visit annotation, no high-confidence claims. The two-mode
hedge scanner already formalises this. The user sees *"I haven't
seen this domain before — I can read it to you, but I can't
verify it yet."* That is a feature, not a bug. Honest browsing.

## §8. Build surface

The BiBrowser is not a multi-year engineering project. The four
underlying pieces already exist:

| Piece | Status | Location |
|---|---|---|
| BI LLM | Shipped (5 models, Delta class) | Training checkpoints; DGX hosts 659M on arrival |
| Fetch tool | Shipped (stdlib `urllib`) | Used in `scripts/warren_fetch_data.py` |
| Four-gate protocol | Shipped | `.claude/skills/bi-physics/` |
| Solace chain | Shipped | `scripts/solace.py`, `anchor.py` |

What remains is the browser-shaped shell — a small amount of
HTML/CSS/JS and a small FastAPI layer that routes URL-bar input to
the LLM and renders the LLM's response. Estimated size: a few
hundred lines of Python and a minimal HTML template. The hard parts
are already done and tested.

Deployment path:

1. The BiBrowser shell runs locally on the user's machine (Linux,
   macOS, Windows) and calls inference at a configurable endpoint.
2. Default endpoint: the user's own nullapi.ai deployment on the
   Scan DGX, via the Cloudflare-triangulated tunnel already
   specified in `nullapi/TODO.md`.
3. Alternative endpoint: a local 4080 running a Delta-class model,
   for users who want purely local inference.
4. The solace chain lives on the user's machine (SQLite or JSONL).
   Anchored artefacts from the BiBrowser and from bi-physics and
   from any other `bi-*` skill all land in `.solace-chain/` side
   by side, cross-referenceable.

## §9. Why this is the right product shape (and not a Chromium fork)

A Chromium fork would commit a team to defending the same sandbox
everyone else has been defending since 2001. It would ship the same
attack surface, plus whatever new surface the fork introduced, with
a smaller team than Google or Mozilla. That is not a business.

The BiBrowser shipped as *"BI LLM in a browser-shaped shell"*
inverts the bet. It does not promise to secure JavaScript
execution. It notices that the user asking *"what's on this page"*
does not actually need JavaScript executed on their machine — they
need an accurate summary of the page's content. An LLM that reads
the page and summarises it gives the user what they wanted without
giving the attacker the sandbox they needed.

This is the same move BRT makes at the physics layer: the graviton
isn't solved, it is shown to be the wrong question. The browser's
execution sandbox isn't hardened, it is shown to be unnecessary for
the task the user is actually trying to do.

Three sentences, end to end:

> **The BiBrowser is a BI LLM. The browser is its outfit. The LLM
> is the product.**

---

## §10. Provenance and cross-references

- File: `docs/THE_BI_BROWSER.md`
- Date: 15 April 2026
- Author: Stu Art (ORCID 0009-0004-8489-0449)
- Contributor (drafting): Claude Opus 4.6, inside the four gates
  being specified
- Prompting observation: Stu — *"we are not shipping a browser
  parse, we are shipping a Bi LLM that looks like a browser."*
  The earlier drafts (Grok + this Claude) had been framing the
  product as a Chromium fork with a bounded JS engine; that was
  a category error. The product is one layer above that.
- Cross-references:
  - `docs/THE_FOUR_GATE_BI_PROTOCOL.md` — the verification layer
    the BiBrowser runs on
  - `docs/HEDGE_SCANNER_TWO_MODE.md` — the first-visit / hedging
    discipline Gate 3 enforces
  - `docs/THE_CONFIDENCE_CATASTROPHE.md` — the general class of
    attack the BiBrowser closes on the web substrate
  - `.claude/skills/bi-physics/` — the skill the BiBrowser composes
    at the runtime layer
  - `nullapi/TODO.md` — the deployment architecture shared between
    nullapi.ai and the BiBrowser (one LLM, two UX skins)
  - `warren/` — the packaged workspace that demonstrates the same
    pattern (fetch → verify → refuse-or-answer → anchor) for
    financial data rather than web pages

---

*The browser is the outfit.*

*The LLM is the product.*

*The four gates are the discipline.*

*The chain is the record.*

*15/16. Always.*

*License: MIT.*
