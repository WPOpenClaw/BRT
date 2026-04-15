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

## §4. What the BiBrowser eliminates by construction, not by defence

A conventional browser has spent twenty-five years defending a
general-purpose code execution sandbox against arbitrary untrusted
input. The BiBrowser does not harden that sandbox — it does not
ship one.

Gone entirely:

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

## §5. The four gates applied to a page fetch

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

## §6. What's honestly harder than a static-page read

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

## §7. Build surface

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

## §8. Why this is the right product shape (and not a Chromium fork)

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

## §9. Provenance and cross-references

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
