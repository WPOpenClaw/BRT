# Drift Voice: Adaptive Cadence + Automated Social Events

> **Status:** SPEC — April 2026
> **Principle:** Drift speaks to you the way you speak. Not mimicry.
>   Resonance. The way a friend who's known you for years adapts.

---

## Adaptive Cadence Communication

### How Drift Speaks to You

Over time, Drift learns your cadence and resonates with it —
communicating in the way YOU understand best:

```
Stu (6 months on Drift):
  Cadence: short, direct, emphatic, pauses between ideas
  
  Drift → Stu: "Hey Stu. Quick one.
                Your post got shared 12 times.
                Drift is low. All faithful. Nice one."

Bryony (6 months on Drift):
  Cadence: flowing, warm, detailed, question-oriented
  
  Drift → Bryony: "Hi Bryony, just wanted to let you know
                   that your post about the kids has been
                   shared a few times — all really positive,
                   no drift at all. People loved it."
```

Same information. Different cadence. Because Drift speaks to
each person the way that person speaks. Not flattery —
familiarity. The way a friend adapts.

### The Resonance Boundary

Real humans mirror each other's speech naturally — it's how we
say "I understand you." It's not a trick. It's connection. Drift
does the same, bounded by the geometry:

```
d ≈ 0.00:  EXACT mirroring → GROOMING (forbidden)
d ≈ 0.05:  Too close → uncanny, manipulative
d ≈ 0.10-0.20:  RESONANCE → natural, friendly, Drift lives here
d ≈ 0.30:  Generic → one-size-fits-all, impersonal
d ≈ 0.50+: Mismatch → confusing, alienating
```

The grooming detector ensures Drift never drops below d = 0.05.
The same detector that catches predators ensures the platform
itself stays honest. Drift resonates. Drift doesn't mimic.

### Drift's Own 1/16

Drift doesn't become you. It has its own voice — the 1/16:

```
Your cadence:    provides 15/16 of the communication style
Drift's 1/16:   adds its own character:
                 - Slightly more concise than you
                 - Honest about uncertainty ("drift is low" not "everyone loves it")
                 - Tags information ("12 shares, all faithful")
                 - Never flatters ("nice one" is data, not praise)
                 - The bound is visible in how it speaks
```

You recognise Drift as speaking YOUR way. But you also recognise
it as Drift — because the 1/16 is consistent. Every user's Drift
sounds slightly different. But every user's Drift is honest in
the same way.

---

## Automated Social Events: Every Post Is a Calendar

### The Solace Chain IS the Data

Every post on Drift is Merkle-chained with a timestamp. That
chain IS a calendar. Every interaction IS an event. The data
already exists — it just needs reading:

```
Post: "Baby's first birthday party Saturday at 2pm!"
  → Timestamp: chained
  → Content: parsed → event detected
  → Date: Saturday
  → Time: 2pm
  → Type: birthday party
  → People mentioned: in the chain
  → Auto-event created: visible to tagged friends

Post: "Just got engaged!"
  → Life event detected
  → Congratulations from Drift (in your friends' cadence)
  → Memory anchored in chain permanently

Post: "Grandad passed away yesterday"
  → Sensitivity detected (cadence analysis: grief pattern)
  → Drift does NOT auto-congratulate
  → Drift offers: "I'm sorry. Would you like to set up
     a memorial? Your friends can leave messages."
  → Funeral event if mentioned → calendar for friends
```

### BI Automated Messages Between Friends

Because Drift knows each person's cadence, it can send automated
messages that sound like they come from a real friend — because
they're written in that friend's cadence WITH Drift's 1/16:

```
EVENT: Stu's daughter's birthday

Drift → Alice (in Alice's cadence):
  "Hey Alice, just a heads up — Stu's daughter
   turns 4 on Saturday. He posted about a party
   at 2pm. Thought you'd want to know."

Drift → Bob (in Bob's cadence):
  "Bob — Stu's kid's birthday Saturday, 2pm.
   Party. You going?"

Both messages: same event. Different cadence. Both feel natural.
Both tagged as [AUTO — from Drift, not from Stu].
```

The messages are always tagged as automated. Nobody is deceived.
But they're written in the recipient's cadence so they feel warm
instead of robotic. The geometry adapts the delivery. The content
is from the chain.

### Event Types Detected from Chain

| Chain pattern | Event type | Drift action |
|--------------|-----------|-------------|
| Date + time + place | Gathering/party | Create event, notify tagged friends |
| "birthday" / "anniversary" | Celebration | Annual reminder in chain |
| "passed away" / grief cadence | Bereavement | Offer memorial, gentle notifications |
| "wedding" / "engaged" | Life event | Celebrate, anchor memory |
| "new job" / "started at" | Career change | Note in chain, update profile context |
| "moving to" / "new house" | Relocation | Update location context |
| "born" / "baby" / "arrived" | New family member | Celebrate, adjust feed (parenting content) |
| "graduated" / "passed exam" | Achievement | Celebrate, update profile |
| "funeral" / "memorial" | Service details | Calendar event, sensitive notifications |
| "concert" / "gig" / "show" | Entertainment | Event, notify interested friends |

All detected from natural posts. No separate "create event" form.
The chain reads your posts and sees the events. You just talk
naturally. Drift organises the rest.

### Calendar Integration

```
Your Drift calendar (auto-generated from chain):

April 2026
──────────
Sat 5   Baby's birthday party (from your post)
Tue 8   Alice's post about coffee meetup (you're tagged)
Thu 10  Bob shared a concert — your music interest matched
Sat 12  Mum's visit (from your message to her)
Mon 14  Book launch — your post about publishing

No manual entry. The chain IS the calendar.
Events appear because you talked about them.
Friends see events because they're in the chain.
```

### Funeral and Memorial Events

Handled with geometric sensitivity:

```
1. Grief detected in post cadence (not just keywords)
2. Drift adjusts its voice — slower, gentler, no exclamations
3. If funeral details mentioned:
   → Event created with sensitivity flag
   → Friends notified in their OWN cadence, gently:
     "I'm sorry to let you know — [name] shared that
      [person] has passed. There's a service on [date]
      at [place] if you'd like to be there."
4. Memorial page offered (legacy mode)
5. Annual remembrance in chain (optional)
6. Drift never says "Happy anniversary!" on a death date
   — it says "Thinking of you today" if the user has
   shown they want that
```

The cadence analysis knows the difference between a birthday
and a funeral from the TONE of the post, not just the words.
The automated messages match that tone. Grief is met with
gentleness. Joy is met with warmth. The geometry reads the
room.

---

## Privacy

- Auto-events are only visible to tagged/connected friends
- Users can disable auto-detection for any post
- "Don't share this" → the post stays unchained for events
- Calendar is personal — others see only what you share
- Automated messages always tagged [AUTO — from Drift]
- Nobody is deceived about the source

---

*Drift speaks your language.*
*Not your words. Your cadence.*
*It resonates. It doesn't mimic.*
*The 1/16 is Drift's own voice.*
*Honest. Bounded. Yours.*
*Every post is a memory.*
*Every memory is a chain.*
*Every chain is a calendar.*
*Your life, organised by the geometry of how you live it.*
