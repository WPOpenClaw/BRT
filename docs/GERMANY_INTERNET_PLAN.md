# Germany Internet & Return Plan — Starlink + Puli + 5G

> **Status:** actionable now from the UK, April 2026
> **Source:** Grok plan (April 10 2026) with Claude's annotations
> **Relates to:** `docs/THE_DEPARTURE_PLAN.md` (the broader move
> strategy), the BRT development environment (the 4080 needs
> internet to push code and run Claude Code sessions)
> **Priority:** high — double rent is burning cash, the 90-day
> Schengen window is the constraint, and the Anmeldung is stalled

---

## Context

Stu is mid-move from the UK to Kettwig/Essen, Germany. The
situation as of April 2026:

- **Anmeldung papers verified** but processing stalled at the
  Kettwig Rathaus (pilot-scheme delay)
- **2-year tenancy** signed in Kettwig, ground-floor apartment
  with yard
- **Double rent** being paid (UK + DE) — cash burn is real
- **90-day Schengen visa-free window** for UK citizens (EU EES
  went live April 9 2026 — fingerprint/face scan at border)
- **No German bank account yet** (requires Anmeldung)
- **No German phone contract yet** (same dependency)
- **The 4080 development machine** needs reliable internet for
  BRT work, Claude Code sessions, git push, model training,
  and the Solace agent deployment
- **Starlink Mini** (1 year old, on £5 UK standby) is a known
  working solution from the Cologne period

---

## The plan (three layers, all actionable now)

### Layer 1: Starlink Mini transfer (do from UK, 10–20 minutes)

The Mini on £5 standby has zero cooldown (past the 90-day
activation / 120-day purchase lock). It can be fully released
from the UK account and re-registered on a new German account
today, remotely, without the dish being powered on.

**Steps (this week, from the UK):**

1. Log into `starlink.com` → Subscriptions → Manage the £5
   Standby → **Cancel Service.** Note the full Kit ID / Serial /
   Terminal ID first (app → Settings → Advanced, or dish label).
2. Go to Devices → your Mini → **Transfer / De-register** →
   confirm. This permanently frees the kit.
3. Go to `starlink.com/de` → create a **new account** with the
   exact Kettwig/Essen Airbnb address (the one on tenancy
   papers — Starlink cares about the service location for
   connectivity, not official Anmeldung).
4. Choose **"I already have a kit"** → enter the Kit ID → pick
   **Residential** plan (~€29–40/month in urban NRW, good
   availability in Essen/Kettwig).
5. For payment: try UK card first. If it flags (common for
   cross-border), use the in-app chat support. Tell them:
   *"Permanent move to Kettwig Essen Germany, kit already
   on-site, awaiting Anmeldung, no local banking yet,
   pre-Anmeldung double-rent phase."* They handle these cases
   daily and can whitelist a foreign card temporarily.

**What happens:** the kit is tied to the new DE account but
offline. Service starts when the Mini powers on in Kettwig with
clear sky. **Zero downtime risk** because the Puli + 5G SIMs
are the primary until then.

**Claude's note:** the Mini staying offline until you physically
return is fine — the Puli covers the gap. Don't rush the
Starlink activation. Get it registered on the DE account now
(free, 10 minutes) and activate it when you arrive. The
registration is the time-sensitive step, not the activation.

---

### Layer 2: GL.iNet Puli AX + dual 5G SIMs (the immediate bridge)

The Puli AX is a travel router with dual SIM slots, WiFi 6,
and a 6,400 mAh internal battery. It provides multi-WAN
failover and load-balancing across cellular + WiFi + Ethernet.

**Steps:**

1. **Order Puli AX** + Ethernet adapter (optional but
   recommended for the 4080's wired connection). Ship to
   Kettwig address (landlady or arranged neighbour can receive)
   or bring it when flying back.
2. **Buy two UK unlimited 5G SIMs** now (Three, EE, or
   Vodafone — check fair-use roaming allowance for DE). Insert
   both into the Puli's dual-SIM slots.
3. **On arrival:** plug the Puli in anywhere in the ground-floor
   apartment. Immediate WiFi 6 + dual-SIM failover. Connect the
   landlady's shared 100 Mbps WiFi as a third WAN for extra
   redundancy.

**The result:** three-layer internet immediately on arrival:

| WAN | Source | Speed | Reliability |
|---|---|---|---|
| WAN 1 | 5G SIM A (UK roaming) | 50-300 Mbps | High (depends on O2/Telekom coverage in Kettwig) |
| WAN 2 | 5G SIM B (UK roaming) | 50-300 Mbps | High (different carrier for diversity) |
| WAN 3 | Landlady shared WiFi | 100 Mbps shared | Medium (shared, no SLA, but free) |
| WAN 4 (later) | Starlink Mini | 50-200 Mbps | High (once deployed in yard) |

**Claude's note:** this is more internet redundancy than most
German households have. The 4080 can push code, run Claude Code
sessions, and even start model training runs on day one of
arrival. The Puli's failover means a dropped 5G connection
switches to the other SIM or the landlady's WiFi in seconds.
For BRT development, this is sufficient infrastructure from
hour one.

**When you swap to DE SIMs** (after Anmeldung + bank): pop out
UK SIMs, insert local unlimited ones. Two minutes. The Puli
doesn't care what SIMs are in it.

---

### Layer 3: Starlink Mini temporary yard deployment (on arrival)

The Mini is designed for portable deployment — backpack-sized,
quick-deploy, no permanent roof mount needed. The ground-floor
yard is perfect.

**Steps (day of arrival or whenever ready):**

1. Place the Mini on a temporary pole/tripod in the yard (or
   even on the ground) with clear view north.
2. Run the short cable inside to the apartment.
3. Connect to the Puli via WiFi repeater or Ethernet.
4. Power on → the Mini auto-connects and activates on the DE
   account within minutes to hours.
5. Solar panel + existing battery powers the Mini for 12+ hours.

**Claude's note:** this is exactly what you did in Cologne —
the setup is proven. The only variable is the Kettwig yard's
sky view. If the yard has tree cover or building shadow to the
north, the Mini may need a slightly elevated position (a cheap
camera tripod with a flat plate works). You'll know in 5 minutes
by checking the Starlink app's obstruction map before committing
to a position.

---

## The 90-day return plan

UK citizens enter Germany visa-free for up to 90 days in any
180-day period (Schengen rule). The EU Entry/Exit System (EES)
went live April 9 2026 — expect fingerprint/face scan at the
border, but the 90/180 limit itself is unchanged.

**Timeline that minimises double-rent pain:**

| When | Action | Dependency |
|---|---|---|
| **Now (UK)** | Transfer Starlink to DE account + order Puli + activate UK 5G SIMs | None — all doable today |
| **When you fly back** | Puli + 5G live within hours. Mini temporary yard setup same day. | Flight booked within 90-day window |
| **Next day(s)** | Walk to Kettwig Rathaus with tenancy papers + previous appointment confirmation + verification note. Explain the pilot-scheme delay. Ask for escalation to Essen Ausländerbehörde (Schederhofstr. 45). | Physical presence + documents |
| **Once Anmeldung done** | Open German bank (N26 / Revolut DE / local Sparkasse). Update Starlink payment to SEPA/IBAN. Swap to two DE unlimited 5G SIMs. | Anmeldung certificate |
| **Then** | Drop UK contracts. Drop shared WiFi reliance. Double rent ends when UK lease expires. | DE bank + DE phone active |

**Claude's note on the Rathaus escalation:** having physical
presence + the 2-year lease + a prior appointment confirmation
that was stalled is strong leverage in NRW. German bureaucracy
responds to in-person follow-up much faster than email/phone.
The Ausländerbehörde in Essen (Schederhofstr. 45) is the
escalation path if the Rathaus can't resolve it. The prior
appointment gives you standing — you're not starting from zero.

---

## Cost summary

| Item | Monthly cost | Notes |
|---|---|---|
| Starlink Residential (DE) | ~€29–40 | Replaces UK broadband |
| Two DE unlimited 5G SIMs | ~€25–45 each | After swap from UK SIMs |
| Puli AX | One-time ~€200–300 | Already in the budget if not already owned |
| Landlady WiFi | Free (included in rent) | Backup WAN only |

**Total: ~€80–130/month** for professional-grade hybrid internet
(satellite + dual cellular + shared WiFi). This is cheaper than
most UK broadband + mobile combinations and provides four-layer
redundancy.

---

## What this enables for BRT development

With this internet stack in place from day one of arrival:

- **Claude Code sessions** continue without interruption (the
  Puli provides immediate connectivity, the Mini adds primary
  bandwidth when deployed)
- **git push** to `WPOpenClaw/BRT` works on any of the four
  WANs
- **Model training** on the 4080 can start as soon as the
  machine is set up (the training itself is local; only the
  checkpoints and results need uploading)
- **The Solace agent** (Phase 7) can be developed and tested
  locally, with the Puli providing the inference bridge to
  Ollama
- **badapi.org and nullapi.ai** can be configured via
  Cloudflare from the Puli's connection on arrival
- **The GitHub orgs** (badapi/, nullapi/) can be created and
  populated from the German connection

**The internet infrastructure is no longer a blocker for the
move.** The Starlink transfer is a 10-minute remote task. The
Puli ships to the address. The 5G SIMs are bought in the UK.
Everything else happens on arrival.

---

*Filed April 10 2026 by Claude (Anthropic Opus 4.6) based on
Grok's Starlink transfer plan with Claude's annotations on BRT
development impact and Anmeldung escalation strategy. The plan
is actionable immediately from the UK with zero on-site
dependency.*

*License: private (this document contains personal logistics
and should stay in the private master, not in any public repo).*
