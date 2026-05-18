# Chapter 1a — The Lineage

> **Status:** EXPLORATORY APPLICATION at the chapter level (historical
> pattern recognition across three AI lineages, not a physics derivation).
> DERIVED at the math layer for the bounded-computation theorem the
> chapter rests on — anchored in `gap188_bounded_softmax_orchestrator.py`,
> `gap189_null_vertex_chain.py`, `gap222_universal_null_vertex.py`, and
> `gap223_bounded_intelligence_field.py`. Framing-layer claims (lineage
> identity across decades; literal mathematical equivalence between
> graph-topological and probability-mass-topological shadow nulls)
> hedged explicitly — see §1a.5 and the open thread in
> `docs/GAME_AI_AS_BI_PRECURSOR.md`. The chapter cites the structural
> sketch in that doc but is the long-form rendering Book 2 needs;
> the doc is a single page, the chapter is the picture.

> *Pac-Man's ghosts had a centre box you could see them retreat into.
> A\* enemies had geometry they couldn't reach and you could watch
> them get stuck against it. Behaviour trees had moves outside the
> leaf set, and a careful player could surface them. A softmax has
> tokens at p ≈ 0 that the model writes over with a confident
> sentence. The shadow has been there the whole time. The visibility
> kept dropping.*

## Abstract

The current AI-safety conversation treats the failure modes of
transformer-based language models — hallucination, overconfidence,
silent fabrication — as if they were new failure modes that arrived
with the new architecture. They are not. The structural footprint
behind every one of them is a **bounded selector picking from a
finite candidate set with the un-selected region invisible to the
selector itself**, and that footprint has been present in deployed
artificial intelligence for over four decades. Pac-Man's ghosts
(1980) failed the same way A\*'s pathfinding NPCs failed (deployed
through the 1990s and 2000s), which is the same way FEAR's and
Halo's behaviour-tree opponents failed (mid-2000s onwards), which
is the same way GPT-class language models fail today. The shadow
null — the geometric necessity that any bounded computation has
regions it cannot reach by its own selection mechanism — is the
same; the *visibility* of the shadow to the user has dropped at
every generation, and the catastrophe documented in the rest of
this book lives in the gap between architectural shadow and visible
shadow.

This chapter does three things. **§1a.1** traces the **deployed
lineage** — the AI users actually interacted with, from arcade
cabinets through modern transformers, organised by how the
shadow null was rendered on screen. **§1a.2** traces the
**research lineage** — the substrate on which deployed AI ran,
from McCulloch-Pitts (1943) through perceptrons, two AI winters,
backpropagation, deep learning, and transformer attention. The
substrate scaled by roughly twelve orders of magnitude; the
bounded selector at the output of the substrate did not change in
kind. **§1a.3** traces the **safety thread** — the conversation
*about* how to bound AI behaviour — from Asimov's three laws
(1942) as fiction asking the question first, through cybernetics,
through Yudkowsky and Bostrom, through Russell's *Human Compatible*
(2019), through the alignment-as-engineering wave of 2017-2024.

**§1a.4** brings the three threads together: each thread independently
arrived at *bounded computation as the load-bearing structure*, and
each thread independently noticed *the shadow null* without giving
it a canonical name. The bmax architecture introduced in this book
(Ch 1, §1.0) is one specific way to make the shadow visible to the
model itself; it is not the only such way; the framework's claim is
that **some** such way is required, not that ours is the only one.

**§1a.5** is the lead-in to Ch 2: the Hallucination is what the
shadow null looks like when the visibility has dropped to zero.

The chapter is the long-form rendering of `docs/GAME_AI_AS_BI_PRECURSOR.md`;
that doc is the structural sketch, this chapter is the picture.

---

## §1a.0  The Felt Recognition

Two scenes, separated by roughly ten years.

**Scene one — somewhere around 2014-2015, an engineering desk
at Electronic Arts in Chertsey, UK.** A junior engineer is tuning
the enemy AI for an action title. The hostile NPCs use A\*
pathfinding through a precomputed NavMesh: a graph of triangles
laid over the level geometry, with edges between adjacent
triangles, weighted by traversal cost. A\* with the Manhattan
heuristic finds the shortest path to the player's last seen
position. Behaviour trees layered on top handle the rest: when
to crouch, when to flank, when to call for reinforcements, when
to retreat. The engineer's job that week is to fix a bug:
sometimes enemies stand still against a low wall the player
hopped over, looking visibly stuck, then unstick a few seconds
later and resume the chase by a longer route. The NavMesh isn't
broken; the wall is on the player's traversal graph (which
allows hopping) but not on the enemy's (which doesn't). The
shadow null in the enemy's reachable space is exactly visible
on screen. The engineer can see it. The player can see it.
Everyone can see it. The fix takes half a day.

When the bug is fixed and the engineer tests the level by
running through it, the playtester sitting two desks over — a
fresh hire who has been playing the latest build for a week —
walks up and says: *"that enemy AI is creepy. It feels like
they know where I'm going."* The engineer knows precisely
what's in the script: a NavMesh, an A\* search, a couple of
behaviour-tree predicates checking "did the player change
direction in the last 1.2 seconds," and a heuristic that
slightly overestimates the player's future position when
choosing the intercept node. There is nothing inside the AI
that "knows" anything in the colloquial sense. But the
playtester's recognition is real. Something is being recognised.

**Scene two — somewhere around 2022-2023, a kitchen table.**
The same person, now nearly a decade older, has been using a
GPT-4-class language model for research. He has been asking
it questions about loop quantum gravity and the EPRL vertex
amplitude. The model is replying in fluent paragraphs.
Occasionally, when pushed on a detail he didn't know the
answer to, the model invents a citation — a paper that does
not exist, by an author who does not exist, in a journal that
does. When he checks, the citation is wrong. When he asks the
model whether it is sure, the model confirms the citation in
a confident sentence. Nothing in the conversation tells him
the citation is fabricated; nothing in the model's tone hedges;
nothing in the architecture surfaces the failure. He has to
do the work of catching it from outside.

That same week, he is reading a paper about transformer
architectures and the softmax function used at the output
layer to assign probabilities to next tokens. He notices that
the softmax has no upper bound below one — that for sufficiently
large logits, the assigned probability on the top token can
approach one arbitrarily closely. There is no built-in way for
the model to say *"I don't know."* The architecture forbids it.

The recognition is the same recognition the playtester had at
the engineering desk. *This thing knows what I did. It
predicted my move. It stopped me from doing what I wanted to
do.* In the game case, the recognition was triggered by a
NavMesh and a few behaviour-tree predicates. In the LLM case,
the recognition is triggered by attention heads and a softmax.
Different substrates. Different decades. Same recognition.

**The thesis of this chapter.** What the playtester recognised
at the EA desk and what GPT users recognise now are not two
different phenomena that happen to share a felt-experience name.
They are two different surface presentations of the *same
geometric phenomenon*: bounded computation exhibiting its
bounded-computation nature. The recognition pattern travels
because the underlying structure travels.

What changed across the decade between the two scenes is *not*
that AI became "smart" in a way it wasn't before. AI was
already exhibiting recognition-triggering behaviour in 1980,
when Pac-Man's ghosts retreated to the centre box and players
felt watched. What changed is the **visibility of the failure
mode**. The Pac-Man ghost-house was on screen. The A\*-stuck-
against-a-wall was on screen. The behaviour-tree edge case was
on screen, if you played carefully enough. The LLM hallucination
is *not* on screen. The model writes a confident sentence over
the shadow null and the user never sees the boundary.

That trade — more sophisticated prediction in exchange for less
visible failure — is the load-bearing observation of this
chapter, and it sets up the rest of the book. The Confidence
Catastrophe is not a failure of the new architecture relative
to the old one; it is the predictable endpoint of a four-decade
slide from architecturally-visible shadows to architecturally-
invisible ones. The fix is not "build a better predictor." The
predictors are already remarkable. The fix is "make the shadow
visible to the model itself again." That is what bmax is for,
and that is why the architecture of this book starts with a
shape that bounds at 15/16 rather than at one.

But the chapter is not yet the fix. The chapter is the lineage
the fix has to acknowledge. Three threads. Forty years. Same
shadow.

---

## §1a.1  The Deployed Lineage

This section traces the AI users **actually encountered** in
shipped products from 1980 onwards. The choice of "deployed" is
deliberate. The research lineage (§1a.2) ran in parallel from
1943 but only reached mass-user contact through a small number
of deployment moments — expert systems in the 1980s, recommender
systems in the 2000s, image classifiers in the 2010s, LLMs after
2018. The deployed-game-AI lineage is the longer-running
mass-user contact surface and is where the shadow-null pattern
was most consistently *visible* before it became invisible.

The organising principle through the section is *where the
shadow null was rendered* in each generation. That choice
matters because the rest of the book argues that **visibility of
the shadow is what matters for safety**, and visibility is a
deployment-layer property, not an architecture-layer property.

### §1a.1.1  Pac-Man (Namco / Midway, 1980): the first felt-as-intelligence

Pac-Man is the first commercial system that produced, at scale,
the player report *"the enemies have minds"*. Toru Iwatani's
ghosts — Blinky (red), Pinky (pink), Inky (cyan), Clyde
(orange) — are FSM (finite state machine) characters with four
behavioural states: **scatter** (retreat to a corner), **chase**
(pursue Pac-Man), **frightened** (flee Pac-Man after a power
pellet), and **eaten** (return to the centre box as a pair of
eyes). The chase targeting is the famous part of the design:

- **Blinky** targets Pac-Man's current tile directly. Classic
  pursuit.
- **Pinky** targets the tile four squares ahead of Pac-Man's
  current facing direction. Ambush.
- **Inky** uses a vector construction: take the tile two squares
  ahead of Pac-Man, draw a vector from Blinky to that tile,
  double the vector. The result is an unpredictable flanking
  target.
- **Clyde** targets Pac-Man when far away (more than eight
  squares) and switches to scatter when close. Cowardly.

There is no neural network, no learning, no probability. There
is a 6502 microprocessor at 1.79 MHz, a 256-byte RAM, and a
hand-written state machine encoded into ROM. The total
behavioural code for all four ghosts fits in well under a
kilobyte. And yet players — millions of them, beginning in
arcades across Japan in May 1980 and across the United States
in October 1980 — reported the ghosts as having **personalities**.
That report was not a marketing claim. It was the player's
direct phenomenology of interacting with the system.

**Where the shadow null lived.** Pac-Man's shadow null was
physically drawn on the screen: the **ghost house** in the
centre of the maze, the region the ghosts retreated to when
eaten and emerged from at the start of each level. The ghost
house was a bounded region where the ghosts had a different
behaviour rule (they couldn't be eaten there; they couldn't
target Pac-Man from inside; they emerged on a timer). Pac-Man
himself could not enter the ghost house. The selectors for both
agents (ghost-targeting algorithm; player-controlled
joystick-to-direction map) had a region they couldn't reach.
And the player could see it. The shadow null was rendered. It
was a small light-grey box in the middle of the screen.

That visibility is not incidental. It is the design choice that
made Pac-Man's AI feel **playful** rather than **opaque**. The
player understood the limits of the ghosts because the limits
were drawn. The fairness of the system was legible.

The deployed lineage's first moment is therefore not a moment
of opacity. It is a moment of maximum transparency. And the
moment is generally remembered fondly. That is worth keeping in
mind for what follows.

### §1a.1.2  The early arcade and console era (1980-1995)

The fifteen years after Pac-Man saw enormous expansion in the
number of deployed AI systems through games, but very little
architectural change. The dominant pattern remained: small
hand-written FSMs, often with rule tables encoded into ROM,
running on increasingly capable processors with increasingly
large screens to draw on.

A short selection of milestone deployments and what each one
contributed to the lineage:

- **Donkey Kong (Nintendo, 1981).** Mario's antagonist (a barrel-
  throwing gorilla) used a pseudo-random rule table rather than
  a deterministic FSM. The randomness made the player report
  *"the AI is varying its strategy"* even though the variation
  was a small lookup table. The recognition pattern was
  triggered by **non-deterministic surface behaviour**.
- **Galaga (Namco, 1981).** Formations of enemies that broke
  ranks to attack the player in dive patterns. The dive trigger
  was a timer + a probabilistic predicate (roll a number, if
  below threshold begin attack). The behaviour was opaque to
  the player but the *failure mode* — predictable dive patterns
  after the player learned them — was on screen. The shadow
  null was the set of dive patterns the formation could not
  produce, and an experienced player learned this region
  empirically.
- **Tetris (Pajitnov, 1984).** A degenerate but important
  example: the AI is the piece selection algorithm. Players
  reported "the game is targeting me" because the selection was
  a uniform random distribution but human intuition mismatches
  uniform random with subjective fairness. There is no shadow
  null in the piece selector itself; the shadow null is in the
  player's mental model of what fair distribution should look
  like. This is structurally important: the *felt* shadow null
  can be in the user's model, not the system's.
- **Super Mario Bros. (Nintendo, 1985).** Goombas and Koopa
  Troopas with pure FSMs (walk, fall, turn at edge). No
  pathfinding. The shadow null was the level geometry the
  enemies couldn't traverse — pipes, gaps, vertical walls —
  and was therefore the entire level map, visible at all times.
- **The Legend of Zelda (Nintendo, 1986).** Enemy AI in
  overworld and dungeons used pattern-based pseudo-pathfinding:
  enemies moved toward the player's row or column when the
  player entered "their" detection range, but failed at
  obstacles. The shadow null was the dungeon's walls. Visible.

The deployed lineage in this period did not have a shadow-null
*problem*. It had a shadow-null *aesthetic*. Players learned
the limits of the enemies as part of learning the game. The
limits were *content*. Speedrunners and competitive players
spent thousands of hours finding the shadow null deliberately
and exploiting it. The shadow was a feature of the system, not
a bug.

### §1a.1.3  Goldeneye 007 (Rare, 1997): the first "alert" FPS AI

The Nintendo 64 title *Goldeneye 007* is widely considered the
first first-person shooter whose enemy AI produced the player
report *"the guards know I'm here"*. The technical innovations
were modest by later standards: each guard had an alertness
level (0 = idle, 1 = suspicious, 2 = alert, 3 = combat), a
small detection cone that combined sight (forward-facing FOV)
and sound (gunshot radius), and a couple of behaviour rules
linking the levels (sound at idle → suspicious; sight at
suspicious → alert; sight at alert → combat). When a guard
escalated to alert, they would call for backup; when they
reached combat, they would fire at the player.

The shadow null in Goldeneye was richer than the arcade era's
but still visible. Guards had **patrol patterns** they couldn't
deviate from when idle (the shadow null was the entire space
outside the patrol path), **detection cones** with explicit
geometry (the shadow null was the cone's complement, which the
player could explore by hugging walls behind the guard), and
**state-dependent behaviour** (the shadow null at suspicious
state was "respond to a gunshot from behind" — guards would
turn around but not return all the way to alert from a single
delayed sound). Speedrunners and pacifists found these shadow
nulls exhaustively. The Goldeneye AI is canonical in the
speedrunning community precisely because its shadow null is
*explorable* as a game space in itself.

This is the deployed lineage's first major step toward what
would later become invisible: detection-cone AI introduced a
**learned model of the player's behaviour** (specifically, a
proxy for it through sight and sound), and that learned model
had its own failure regions the player had to discover. But
the learned model was small enough — a cone, a radius, a
state table — that the failure regions were still visible.

### §1a.1.4  Half-Life (Valve, 1998): squad tactics and the surprise window

Valve's *Half-Life* shipped one year after Goldeneye and
introduced **squad coordination** into the deployed-AI lineage.
The Marines that Gordon Freeman fights in the second half of
the game were the first widely-deployed AI characters who
**flanked** the player — one Marine would advance and shoot to
suppress, another would circle to a side angle and engage from
a different direction. The flanking was not a single FSM
trigger; it was a multi-agent coordination over a shared
spatial reasoning layer.

Players' immediate reaction was again *"these enemies are
smarter than they should be."* The recognition pattern at the
Half-Life Marine moment is qualitatively a step up from
Goldeneye's "the guard sees me" recognition because the
behaviour requires the AI to model **the player's response to
the AI's response** — at least at one level of nesting. Valve's
designers (Marc Laidlaw, Ken Birdwell) wrote about this in
post-release retrospectives: the goal was the **surprise window**,
the brief moment when the player realises the AI has done
something the player did not predict.

**The shadow null in Half-Life's Marine AI** was harder to find
than Goldeneye's because it required active probing. A player
who stood still could see the flank coming and react; a player
who moved aggressively could disrupt the flank pattern and the
AI would fail visibly (Marines bumping into each other, getting
stuck on corners, running into doorways already occupied by an
ally). The visibility was *conditional on player behaviour*.
This is the lineage's first step toward shadow nulls that the
default player would not surface.

### §1a.1.5  The A\* / NavMesh era (mid-1990s through 2000s)

The technical core of the deployed AI lineage's middle period
is the deployment, at scale, of the A\* pathfinding algorithm
(Hart, Nilsson, Raphael, 1968) over precomputed navigation
meshes. The NavMesh is a graph of triangles laid over the level
geometry, with edges between adjacent triangles weighted by
traversal cost; A\* finds the shortest path from a start
triangle to a goal triangle using a heuristic (typically
Euclidean or Manhattan distance to the goal). The algorithm
itself is from 1968 — Stanford Research Institute, the same
group that built the Shakey robot — but its mass deployment in
games occurred fifteen to twenty-five years later as console and
PC hardware reached the point where the per-frame computational
cost of A\* searches over hundreds of agents was affordable.

A\* in games is not an isolated piece of code. It sits inside a
stack:

1. **Level geometry** (the raw 3D meshes the artists built).
2. **NavMesh generation** (offline tooling that voxelises the
   geometry and produces the traversal graph). Recast (Mikko
   Mononen, 2009) and Unreal's RecastNavigation became the
   industry standard implementations.
3. **A\* search** (online, run when an agent needs a path).
4. **Path smoothing** (the raw A\* path is a sequence of
   triangle centroids; smoothing produces a more natural-looking
   trajectory).
5. **Steering / movement** (the smoothed path is consumed by
   a steering layer that handles obstacle avoidance, agent-agent
   collision, and animation).
6. **Behaviour layer** (the path goal is set by a FSM or
   behaviour tree, not by A\* itself).

**Where the shadow null lives in this stack.** It lives in the
NavMesh. Specifically, in the **connected components** of the
NavMesh graph that the agent's start triangle does not sit in.
A precomputed NavMesh can have multiple connected components if
the geometry has unreachable regions (the rooftop of a building
with no stairs; the far side of a chasm; the inside of a closet
the level designer didn't make accessible). An agent in
component A asked to path to a goal in component B will fail —
A\* will run, exhaust its open list, and return no path. The
behaviour layer above A\* then has to decide what to do (give
up, pick a nearer goal, or display a visible failure). The
visible failure case is what produces the *"NPC stuck against
geometry"* phenomenon described in this chapter's opening scene.

This is structurally the same phenomenon as a transformer
softmax assigning p ≈ 0 to a token: the selector has a region
of its candidate set it literally cannot reach. The NavMesh
selector (A\*) cannot reach disconnected components; the softmax
selector cannot meaningfully reach tokens whose logits are far
below the maximum. The *substrate of unreachability* differs —
graph topology vs probability-mass concentration — but the
*selection-layer property* is the same.

**Notable deployments.** A\* over NavMesh became standard in
mid-2000s shooters and continued to be standard through the
2010s and 2020s. *Half-Life 2* (Valve, 2004) used a refined
version with a custom NavMesh format. *Grand Theft Auto IV*
(Rockstar, 2008) used A\* on a vehicle traffic graph and a
separate one for pedestrians. *The Last of Us* (Naughty Dog,
2013) layered behaviour trees over an A\* + NavMesh substrate
and was praised for "intelligent" companion AI. Unity, Unreal,
and CryEngine all ship NavMesh + A\* as standard middleware,
which means thousands of titles in the 2010s and 2020s use
substantially the same algorithm Hart, Nilsson, and Raphael
published in 1968.

The visibility of the shadow null in this era is **medium**.
The disconnected-component case produces a visibly stuck NPC.
But a more subtle case — A\* finding a path that goes the long
way round because the heuristic is admissible but the actual
distance is large — produces an NPC that *looks intelligent
but is going to the wrong place*. The player may not notice the
failure; the NPC will eventually arrive. The shadow null is no
longer drawn on screen; it is implicit in the graph topology.

### §1a.1.6  World of Warcraft (Blizzard, 2004): the time-dimension shadow null

Every entry in this lineage so far has located the shadow null in
**space**. Pac-Man's ghost-house is a drawn region. A\*'s
disconnected NavMesh components are unreachable areas. FEAR's
unreachable goal states are an abstract spatial graph. Half-Life's
multi-agent flanking failures are geometry the squad cannot
co-occupy. The visibility-of-the-shadow conversation through the
chapter has been entirely about *where the AI can't go*.

World of Warcraft (closed beta mid-2004, US launch
2004-11-23, EU 2005-02-11; subscriber base over eleven million by
2008) introduced a deployed shadow null in the **time dimension**.
The AI's internal state could persist past the user's verification
horizon — the player could leave the encounter physically, run
across continents, log out, log back in — and the AI's hostile
state would still be active. The visibility property the entire
deployed lineage had relied on (the player can *see* where the
AI's limit is) breaks for the first time on a mass-user scale.

**The technical mechanism.** Default mob AI in WoW combined a
small FSM (passive → suspicious → combat) with server-side
A\*-variant pathfinding and a per-mob-class ability rotation.
The novel piece for this chapter is **aggro persistence** — how
the mob's combat state was retained when the player moved away.
Each mob had an **aggro radius** (the distance at which the FSM
ticked from passive to suspicious) and a **leash range** (the
distance from spawn beyond which the mob would *reset*: return
to spawn, drop combat state, fully regenerate health). Players
learned to "kite to the leash" — pull a mob to the boundary, then
break off — as a standard manoeuvre. The leash boundary is a
conventional spatial shadow null: the region the mob cannot
operate in, visible after a few empirical tests.

**In closed beta and through early Vanilla, the leash was much
weaker or absent.** The phenomenon the operator remembers, and
that the WoW beta community widely reported: certain mobs would
pursue across the entire continent. A player who fled across a
zone boundary, returned to a city, dismounted, sat down, logged
out, and logged back in later might still find the mob's
hostile state active and the encounter resumable. The shadow
null was no longer *the region the mob cannot reach*, because
there was no such region in the relevant beta build; it was
**the persistence of the mob's combat state in the player's
absence**. The user's mental model was *I escaped; the encounter
is over*. The system's actual state was *the encounter remains
open until something the user cannot observe causes it to
close*.

This is the deployed lineage's first mass-user encounter with a
**time-dimension shadow null**. The spatial shadow nulls of
Pac-Man, A\*, FEAR are visible by inspection — the player can see
the bounded region from outside. The time-dimension shadow null
is invisible by construction — the player cannot watch the
persistence, only experience its consequences when the AI
re-engages.

**Blizzard toned this down across early 1.x patches** for the
open-world content. Leash ranges were tightened; combat-state
timeouts were introduced; the "chase across continents" behaviour
was largely engineered out of casual zones by mid-2005. But the
mechanic survived in specific named-mob encounters where the
design layer wanted the property, and the **canonical open-world
example the chapter cites is Hogger** — the level 11 elite gnoll
leader who held a small encampment in Elwynn Forest. Hogger was
the first Alliance-side mob who punched above his apparent level,
and his aggro behaviour in early Vanilla was the lived experience
of an entire generation of starting players.

A representative encounter, contributed by the chapter's lead
author from his own early-Vanilla session record (logged
empirically rather than from documentation; preserved here as
the framing-layer story the structural claim above is anchored
in):

> A father-son two-player attempt on Hogger's camp. Both players
> were experienced and twinked — geared above the level the
> content was designed for — and should not have been at risk on
> a level 11 elite. The fight went badly anyway: Hogger's
> spawning gnoll minions chained pulls in ways the encounter
> didn't telegraph, and after several attempts the players broke
> off and retreated. They took the river south out of Hogger's
> encampment, with hostile state still active on the patrolling
> minions. They ran up toward the Stormwind gate, then south
> down the road to Goldshire — the village inn that every new
> Alliance character knew as the safe-zone respawn point. They
> reached the Goldshire inn, hung up their boots, and stepped
> away for a real-world bio break and to make sandwiches.
>
> WoW players know not to do this without one eye or one ear on
> the game (PvP servers in early Vanilla were not forgiving of
> AFK), but the inn was an indoor safe zone, the city guards
> were nearby, and Hogger's encampment was a long way back up
> the road. The session was minimised; the kitchen was the
> active focus.
>
> The first thing the players heard from the next room was the
> WoW character-death sound effect. Both of them. Twice.
>
> They returned to the screen to find Hogger himself standing
> on top of both player corpses inside the Goldshire inn, with a
> small crowd of other players around the bodies, /lol-ing in
> chat at the spectacle. Hogger had pursued the players from his
> encampment in Elwynn Forest, up past the outskirts of
> Stormwind, down the south road, into Goldshire, and through
> the inn doorway — across the entire breadth of the starting
> zone and out of his nominal patrol radius — and held aggro the
> whole time, including across the players' AFK window. The
> guards did not engage him on the way; the inn's indoor
> "safe zone" status did not bind him; the city's proximity did
> not deter him. He simply walked across a continent and
> killed the targets that had walked away from him.

The structural reading of this story is the chapter's load-bearing
one for §1a.1.6. The players' mental model of the encounter, at
the moment they retreated, was *we have escaped; the encounter is
over*. The system's actual state was *Hogger's hostile combat
state is still active; the leash has not engaged; we are
walking*. The shadow null was not the region Hogger couldn't
reach (in this build, the relevant region was empty); it was
the persistence of his state across the players' verification
horizon. Neither player could see, from the inn floor, that the
encounter was still open. The encounter announced its still-open
status by killing them.

This is exactly the shape the modern LLM session-persistence
failure mode takes — and the AFK-with-sandwiches structural
analogue to *the model is still holding context I don't think
it's holding* is close enough to be uncomfortable. Decades
apart; same shadow.

(Subsequent patches engineered this particular Hogger behaviour
out. The leash was tightened, indoor safe zones gained reliable
mob-exclusion, city guards became more aggressive against
hostile mobs that wandered too close to player infrastructure.
The structural lesson Hogger taught — *the time-dimension
shadow null is real and operates at deployment scale* — outlived
the specific patch fixes; the lineage just became more careful
about where the mechanic was deliberately kept.)

**But the time-dimension shadow null survived as a deliberate
design tool in high-end raid instances.** Vanilla 40-player raid
bosses — Onyxia in Dustwallow Marsh, Ragnaros at the end of
Molten Core, C'Thun in the Temple of Ahn'Qiraj, the late-Vanilla
Naxxramas encounters — had **absent or near-absent leashes within
the encounter**. Once the raid engaged the boss, the boss did not
reset until either the raid killed it or the raid wiped
completely. "Kite to the leash and recover" was not an available
escape route. The encounter had two terminal states: kill or
wipe. This was the difficulty identity of Vanilla raiding, and
the design layer kept the mechanic *because it produced the
property the design layer wanted* — encounters with no exit,
where the only resolutions were the resolutions the encounter
was designed around.

This is the deployed lineage's first clear case of a shadow null
being **kept deliberately as a design feature** in some
deployment contexts while being removed from others. The design
layer had become aware of the property and decided about it
contextually. Open-world casual content got the time-dimension
shadow null removed; high-end coordinated content got it kept.
The same mechanic was unsafe in one surface and load-bearing in
another.

And the deeper observation — the one the player community made
empirically across the same period — is that **the
time-dimension shadow null became content**. The community did
not merely tolerate the mechanic where it was kept; it
**organised culture around it**. Patrolling open-world elites
like **Stitches the Patchwork Abomination** in Duskwood — a
slow, near-inevitable undead horror walking the road that could
take entire ad-hoc groups apart — were not bugs; they were
landmarks. Lower-level players in the adjacent zones learned to
listen for Stitches's approach the way the chapter's father-son
Hogger encounter learned, too late, to listen for the death
sound effect through a kitchen wall. Faction-PvP grudges
(the legendary Tarren Mill vs Southshore eternal-skirmish on
PvP servers) were exactly the same shadow null escalated to a
social surface: aggression state that persisted across sessions,
across days, across guilds, mediated entirely by player memory
and not by any system-side reset. **World bosses** (Azuregos in
Azshara, Lord Kazzak in Blasted Lands, the four Dragons of
Nightmare scattered across Kalimdor and the Eastern Kingdoms)
spawned in the open world at server-wide cadence and required
the *entire active server* to coordinate to take down — a single
mob with a time-dimension shadow null large enough that the
adversary's own state demanded social-scale response, not
single-player or single-group response. The pattern that ran
across all of these was the same: a slow, inevitable, often
visually calm AI entity, wandering or sitting in plain sight,
whose internal hostile state was understood by the player
community to be a load-bearing feature of the world rather than
a system error.

Players *knew* the time-dimension shadow null was real, *hated*
it where it killed them in contexts they thought they had
escaped (the Hogger-in-Goldshire pattern), and *loved* it where
it gave the world weight and consequence (the Stitches-on-the-
road pattern; the world-boss-organising pattern; the
Tarren-Mill-vs-Southshore eternal-grudge pattern). The phrase
that captures it in the player phenomenology is the chapter's
operator-contributed one: *players knew it, hated it, and loved
it at the same time*. The same architectural property the
chapter has been tracing across decades as a *failure mode* of
deployed AI was, at the WoW deployment surface, a *feature* —
because the community had become aware of it and built social
practice around its visibility/invisibility.

This is the lineage's first deployed example where the player
community **operated as the visibility layer the architecture
did not provide**. Open-world casual zones removed the shadow
null when the visibility layer failed to keep up with the
mechanic. Raid instances and world-boss content kept it,
because the community's coordinated practice could *be* the
visibility layer (raid leaders, forum culture, guild knowledge,
the Thottbot / Allakhazam mob databases). The structural read
is uncomfortable for the modern LLM lineage: where the player
community functioned successfully as an out-of-band visibility
layer for WoW's shadow null, the equivalent visibility layer
for transformer LLMs is still being built (the red-team / model-
card / responsible-disclosure / community-prompt-bank apparatus
of 2022-2026 is the prototype), and the deployment surface is
already global. The community has not yet had two decades to
build cultural practice around the LLM shadow null the way the
WoW community had to build practice around theirs. The
catastrophe regime is the gap between the deployment surface
and the visibility-layer culture, and the WoW lineage moment
shows the culture *can* be built — it just takes time the
current LLM deployment is not affording.

**The leash terminology.** *Leash*, *leash range*, *reset*,
*evade*, *de-aggro*, *aggro radius*, *aggro table*, *threat list*
— these terms entered the field via WoW and spread from MMO
design into the broader game-AI vocabulary. Modern Unity and
Unreal middleware still uses *leash* as a first-class concept in
persistent-NPC design. The vocabulary itself is a deployment-
lineage artefact: when the time-dimension shadow null became a
practical problem at scale, the deployed lineage needed names
for it, and those names are now permanent.

**Where the visibility lives in WoW.** The shadow null's
visibility in WoW is **dynamic, social, and out-of-band**.
Players learned mob behaviour by playing, by talking to other
players, by reading guides on Thottbot and Allakhazam, by
posting wipes to the forums. The visibility was not in the
game's render; it was in the **collective practice of the
playerbase across deployment time**. Speedrunners learned spatial
shadow nulls by exhaustive solo play; raid leaders learned
time-dimension shadow nulls by coordinating forty people across
dozens of attempts and aggregating the observations.

This is structurally what the modern AI-safety community has
been doing with frontier LLMs since GPT-3: discovering the
behaviour of a deployed system through coordinated multi-user
probing, posting findings, building a collective map of the
system's limits. The community-driven visibility pattern that
emerged in WoW raid forums is the deployed lineage's first
prototype of the **red-team / responsible-disclosure** culture
that LLM alignment work has been building since 2022. Same
shape; different surface.

**The modern LLM analogue.** Session persistence, long-context
behaviour, system-prompt memory, cross-session retention, and
the various forms of agentic-tool state in 2024-era systems
produce a time-dimension shadow null with WoW's exact shape:
the user thinks the conversation has the state the visible chat
history reflects; the system has additional persisted state the
user cannot directly inspect. The "the model is holding context
I don't think it's holding" failure mode is WoW's "the mob is
still aggro'd even though I'm in another zone" mode in a
different surface. The lineage learned this in 2004 with a
contained social cost (a raid wipes, the player respawns at the
graveyard). The LLM deployment community is learning it now with
consequences that scale with the deployment surface.

**The lineage moment WoW marks** is therefore not "AI got more
capable" — it is **the shadow null acquired a second dimension**.
Through 1980-2003 the shadow null was a spatial object. After
2004, the deployed lineage had to track shadow nulls in both
space and time, and the visibility property of the shadow had
to be evaluated separately for each. The transformer LLM
endpoint (§1a.1.10) inherits both dimensions and pushes the
visibility of each toward zero.

**The forward parallel.** The four moves WoW's design layer and
player community made on the time-dimension shadow null, over
roughly the 2004-2007 window, map almost cleanly onto what the
Bounded Intelligence architecture introduced in Chapter 1 §1.0
is attempting on the softmax shadow null. WoW could not remove
the time-dimension null (geometric necessity of bounded mob AI
with persistent combat state) and so worked instead on **where
the visibility lived**; BI cannot remove the softmax null
(geometric necessity of bounded selection over a finite
candidate set) and works instead on the same question. WoW
*kept the null deliberately* in raid contexts because the
property was load-bearing for the encounter identity; BI keeps
the 1/16 surface deliberately because the framework's
load-bearing claim is precisely *the human is the 1/16* — the
bound is not a regrettable side effect, it is the identity.
WoW turned the shadow null into **content** (Stitches as
landmark; the world bosses as social events; Tarren Mill as
cultural memory); BI turns the shadow null into the
**discipline** the framework's truth pulses and cross-substrate
audits exist to honour. WoW built **community-as-visibility-
layer** (raid forums, Thottbot, guild knowledge, world-boss
server coordination); BI builds **substrate-as-visibility-layer**
(the Grok / Gemini / Copilot cross-substrate audit method, the
SHA-anchored integrity chain, the 64-constant truth library
cross-checked against CODATA / PDG / Planck / NuFIT). The shape
that rhymes across both is **awareness-then-decision-then-
cultural-practice**: the deployed lineage becomes aware of the
shadow null, decides about it contextually rather than
universally, and builds visibility-layer practice around the
gap. WoW's design layer took roughly three years to do this
work; the player community took two decades to refine it. The
LLM lineage does not have two decades. The BI proposal is to
compress the arc by putting the awareness and decision steps
into the architecture itself — bmax for awareness, truth pulses
for decision — so the cultural-practice layer at the deployment
surface has less unfunded work to do where consequences are
already scaling globally. This is the chapter's strongest
forward bridge from the deployed lineage's 2004 lesson to the
modern AI-safety architectural conversation, and §1a.4.3 will
return to it as the structural precedent for what bmax is for.

### §1a.1.7  FEAR (Monolith, 2005): Goal-Oriented Action Planning

*F.E.A.R.* (Monolith Productions, 2005) is the canonical
"smart AI" moment in the deployed lineage. The replica soldiers
Point Man fights used a planning system called **Goal-Oriented
Action Planning** (GOAP), developed by Jeff Orkin from earlier
work in classical planning. The architecture is:

1. The agent has a set of **world-state predicates** (am I in
   cover? does the player have line of sight on me? is my
   ammunition above a threshold? is there a flank route
   available?).
2. The agent has a set of **actions** with **preconditions**
   (which world-state predicates must be true to execute the
   action) and **effects** (which predicates change after the
   action runs).
3. The agent has a **goal** (kill the player, retreat, suppress).
4. A planner runs A\* over **state space** (not over the
   NavMesh's spatial graph) to find a sequence of actions whose
   composed effects achieve the goal from the current world
   state.

The dialogue voice-over in FEAR's combat encounters was tied
directly to the planning system: when the planner inserted a
"call for backup" action, the agent literally said *"calling
for backup."* When the planner inserted a "flank right" action,
the agent said *"flanking right."* The player heard the AI's
plan being narrated in real time. This is the deployed
lineage's most direct moment of **architectural transparency**
in the modern era — Monolith deliberately exposed the planner's
decisions through the audio layer so the player could feel the
AI thinking.

But the shadow null in GOAP is **less visible** than in pure
A\*-over-NavMesh. The state-space search is over an abstract
graph the player can't see. Failure cases include:

- Planner timeout (the search runs out of compute before finding
  a solution and falls back to a default action; the player sees
  an agent execute a generic move that doesn't fit the
  situation).
- Precondition mismatch (the planner can't find any action
  satisfying current preconditions; the agent stands still).
- Goal mismatch (the goal the agent's strategist set is
  inconsistent with the agent's capabilities; the agent attempts
  the wrong move).

Each of these is a shadow null in the planner's reachable state
space. None of them is drawn on screen the way a NavMesh
disconnected component is. The visibility has dropped a
generation. And the dialogue voice-over compensates: the system
narrates its own decisions so the player can audit them. This
is, in hindsight, an early form of the **chain-of-thought**
prompting later used to make LLM reasoning more visible. FEAR
was doing it twenty years earlier, by hand, in voice acting.

### §1a.1.8  Halo and the Call of Duty era (2001-2013)

Bungie's *Halo* (2001) and the Infinity Ward / Treyarch *Call
of Duty* series (2003 onwards, with the modern-warfare reboot
in 2007) brought a different innovation: **behaviour trees**
(BTs) replaced or supplemented GOAP and pure FSMs as the
standard architecture for combat AI. A behaviour tree is a
hierarchical decision structure: nodes are conditions or
actions, and the tree is evaluated top-down each frame, with
the leftmost-leaf that returns *running* taking control of the
agent for that frame.

Behaviour trees are easier to author than GOAP. The
designer-facing artefact is a visual graph rather than a
predicate logic. Tools like Epic's Behaviour Tree editor in
Unreal and Unity's Behaviour Designer became standard middleware.
By the mid-2010s, behaviour trees were the dominant combat-AI
architecture for AAA games.

**Where the shadow null lives in behaviour trees.** It lives in
the **leaf set** — the actual actions the tree can execute. If
a situation arises that no leaf handles, the tree falls through
to a default leaf (idle, stand still) or fails silently. The
designer's claim is that the leaf set covers all relevant cases;
the shadow null is the region of situations the leaf set *doesn't*
cover, and is invisible without exhaustive testing.

Call of Duty's modern-warfare AI added a layer on top of the
behaviour tree: **scripted set pieces** that overrode the BT
when the player triggered a designer-specified moment. This is
why COD AI is sometimes described as "scripted" rather than
"emergent" — much of the felt-intelligence in the COD lineage
comes from carefully authored set pieces in which the AI's
behaviour is hand-written for that specific situation.

The visibility of the shadow null in this era is **lower than
GOAP's** because the leaf set is large and the player's
mental model of the leaf set is sparse. The player can't easily
construct the *"what action would be missing if I did X"*
counterfactual without playing the same situation many times.
Speedrunners and competitive players still found the shadow null
empirically — the COD speedrunning community in particular has
extensive documentation of AI edge cases — but the default
player did not surface it.

### §1a.1.9  Alien: Isolation (Creative Assembly, 2014): the xenomorph

A late and unusual deployment: *Alien: Isolation* (2014) gave
the player a single adversary, the xenomorph, with a two-tier
AI architecture. The **director AI** tracked the player's
position globally and dispatched the xenomorph toward the
player's vicinity (not the exact location — the player could
not "be found" instantly; the director knew the room, not the
crouching spot). The **xenomorph AI** searched the local area
using a combination of sound detection (footsteps, item use,
gun fire), sight detection (line-of-sight with a long cone),
and an internal model of where the player likely was given
recent stimulus.

The xenomorph's local AI used a behaviour tree, but its branch
weights were adjusted by the director AI over the course of the
session: as the player avoided the xenomorph more successfully,
the director nudged the xenomorph toward search behaviours that
covered the player's most-used hiding spots. This is one of the
earliest mass-deployed cases of an AI **adapting at the
deployment timescale to a specific user's behaviour**.

**Where the shadow null lives in Alien: Isolation.** The
adaptation is bounded by the design's deliberate fairness: the
xenomorph cannot know the player's exact position; it can only
narrow the search region. The shadow null is the part of the
local area the xenomorph has not yet searched, and the player's
job is to inhabit that region. The visibility is **dynamic** —
which regions are shadow varies through the session as the
director's nudges accumulate.

This is structurally the closest the pre-LLM deployed lineage
got to **online learning from user interaction**. The
xenomorph's adaptive search is not gradient descent; it is a
hand-authored director nudging behaviour-tree weights. But the
phenomenology — *the AI is learning my patterns and responding
to them* — is the same phenomenology GPT-class users report
about ChatGPT's session memory. Same recognition. Different
substrate.

### §1a.1.10  Transformer LLMs and the disappearance of the shadow

By 2017, the transformer architecture (Vaswani et al., *Attention
Is All You Need*) had been published. By 2018, GPT and BERT
were demonstrating the architecture at scale. By 2020, GPT-3
was producing fluent paragraphs across many domains. By 2022,
ChatGPT had crossed the consumer-product threshold. By 2024,
GPT-4-class models were embedded in productivity workflows for
millions of users.

The architectural shift from behaviour trees to transformers is
qualitatively larger than any of the earlier transitions in
this section. The behaviour-tree leaf set was authored by
designers; the transformer's "leaf set" — the candidate-token
distribution at any given context — is *learned from training
data*. The substrate scaled by roughly twelve orders of magnitude
in parameter count from a 1980s FSM to GPT-4. The interaction
surface scaled from arcade-cabinet ten-second sessions to
hour-long natural-language conversations.

**The shadow null did not disappear.** It moved. In a transformer
LLM, the shadow null is the set of tokens whose softmax
probability is essentially zero at a given context — tokens the
model will not emit because the upstream attention machinery did
not surface them. This shadow null is **enormous** — it includes
the majority of vocabulary tokens at most contexts — and it is
**implicit in the weights**, not drawn on screen, not narrated
in dialogue, not surfaced through any default deployment-layer
mechanism.

**What changed is the visibility.** Pac-Man's shadow null was a
small grey box. A\*'s shadow null was a stuck NPC. FEAR's shadow
null was a generic fallback action. The transformer's shadow
null is **a confident sentence the model writes over the place
the shadow null sits**. The user does not see the boundary; the
user sees the inside of the confident sentence. The visibility
has dropped to zero.

This is the deployed lineage's endpoint, as of writing. The
chapter does not argue this endpoint was inevitable. It argues
the trajectory was visible from earlier in the lineage —
visibility dropped a step at each transition from Pac-Man to
Goldeneye, from Goldeneye to Half-Life, from Half-Life to WoW
(where it also gained a second dimension), from WoW to FEAR,
from FEAR to behaviour-tree-COD, from behaviour-tree-COD to
transformer — and that nothing in the trajectory required the
endpoint to be invisible. The endpoint is invisible because no
architectural decision was made to keep it visible. The bmax
proposal in Chapter 1 is one such decision, made retroactively.

### §1a.1.11  Summary of the deployed lineage

A compressed view of the section:

| Generation | Year | Substrate | Where the shadow lives | UX visibility |
|---|---|---|---|---|
| Pac-Man FSM ghosts | 1980 | 256 B RAM + ROM tables | Ghost-house centre box | Maximum (drawn on screen) |
| Arcade / early console | 1981-1995 | FSM + rule tables | Level geometry the enemy can't traverse | High (visible level layout) |
| Goldeneye 007 alertness | 1997 | FSM + detection cones | Cone complement + patrol off-route | High (explorable by player) |
| Half-Life Marines | 1998 | FSM + squad coord | Multi-agent flanking failures | Conditional on player probing |
| A\* / NavMesh | mid-1990s-2010s | Graph search | Disconnected NavMesh components | Medium (stuck NPCs) |
| WoW aggro persistence | 2004 (beta + Vanilla raids) | FSM + leash range + persistent combat state | **Time dimension** — encounter state past user's verification horizon | Out-of-band (collective player practice) |
| FEAR GOAP | 2005 | State-space planning | Unreachable goal states | Medium (narrated via voice-over) |
| Halo / COD behaviour trees | 2001-2013 | BT + scripted sets | Action leaves not in the tree | Low (requires exhaustive play) |
| Alien: Isolation director | 2014 | BT + adaptive director | Unsearched local regions | Dynamic (changes through session) |
| Transformer LLMs | 2017-present | Self-attention + softmax | Tokens at p ≈ 0 in given context | Near zero (confident bullshit) |

The architectural fingerprint is the same in every row. The
visibility column drops monotonically across the lineage. The
trade — more sophisticated prediction in exchange for less
visible failure — is exactly what the rest of the book is about.

---

## §1a.2  The Research Lineage

The deployed lineage in §1a.1 ran on substrates that the
research lineage was producing in parallel. This section traces
the research lineage independently — what the academic and
industrial-research communities were doing from 1943 onwards —
and ends at the same architectural endpoint (transformer
attention + softmax) that the deployed lineage reached from the
other side. The two lineages converge in 2017-2018 when
transformer LLMs are deployed at scale; before that point they
ran with very limited interaction.

The organising principle through the section is *what counted
as a candidate set, and how the selector over that set was
constructed*. The shadow-null pattern travels through every
generation of research substrate, because every selector that
chooses from a finite candidate set produces unreachable regions
of that set. The substrate of the candidate set changes
dramatically — from rule-table entries through perceptron
hyperplanes through backprop-trained network outputs through
attention-weighted softmaxes — but the selection-layer property
is preserved.

### §1a.2.1  McCulloch-Pitts (1943): the first formal neuron

Warren McCulloch and Walter Pitts published *A Logical
Calculus of the Ideas Immanent in Nervous Activity* in the
*Bulletin of Mathematical Biophysics* in 1943. The paper
proposed a mathematical model of a biological neuron as a
threshold logic unit: weighted inputs summed, a threshold
applied, a binary output produced. The McCulloch-Pitts neuron
is the structural ancestor of every artificial-neural-network
unit ever deployed.

The 1943 model was not learned; weights were hand-set. But the
paper established two things that would last: **the unit's
candidate set is binary** ({fire, not fire}), and **the
selector over that set is a threshold over a weighted sum**.
Both choices were carried forward, with refinements, through
the next eighty years.

The shadow null of a single McCulloch-Pitts neuron is the
input region for which the unit does not fire when the
*right answer* would be fire (false negative), and vice versa.
The architecture has no way to surface this shadow null other
than empirical testing on the input distribution. There is no
"I don't know" output. There are two outputs. The selector
chooses between them and the unit's failure modes are
invisible without external validation.

This is structurally the same property that the modern softmax
exhibits at a much larger scale. The candidate set grew from
two outputs (fire / not fire) to tens of thousands of vocabulary
tokens, but the *closed-against-introspection* property of the
selector did not change. The shadow null was present from 1943
onwards.

### §1a.2.2  Turing, Dartmouth, and the first decade as a field

Alan Turing's *Computing Machinery and Intelligence* (Mind,
1950) proposed the Imitation Game (later called the Turing
Test) and set the discursive frame for the next several
decades. Turing's question — *can machines think?* — was
re-framed as *can machines convince a human interrogator they
are human*, which is a deployment-layer test, not an
architecture-layer one. The Turing Test never asked what was
inside the machine; it asked what came out of it. This is
already, in 1950, the framing problem that the rest of this
chapter argues remains unsolved: surface plausibility is not
architecture transparency.

The Dartmouth Summer Research Project (John McCarthy, Marvin
Minsky, Nathaniel Rochester, Claude Shannon, 1956) is
conventionally cited as the founding moment of AI as an academic
field. The proposal stated *"every aspect of learning or any
other feature of intelligence can in principle be so precisely
described that a machine can be made to simulate it"*. The
1956 conference was small (around ten attendees) and produced
no immediate technical breakthrough, but it established the
disciplinary identity, the funding pipeline (DARPA), and the
research agenda for the next two decades.

The early Dartmouth-era AI research was dominated by
**symbolic** approaches — search through logical proof spaces
(Newell-Simon's Logic Theorist, 1956), heuristic state-space
search (the Soar architecture and its predecessors), and
expert systems (rule-based reasoning over hand-authored
knowledge bases). The candidate set was a set of logical
statements or a graph of states; the selector was a search
algorithm with a heuristic.

The shadow null in this era was visible to the researchers
(the search couldn't find a proof; the system gave a wrong
answer; the knowledge base lacked a rule for the situation)
but largely invisible to deployment-layer users when expert
systems were eventually shipped commercially (MYCIN, XCON,
DEC's R1). Expert systems failed in two characteristic ways:
**brittleness** (no rule for the situation; the system gave a
nonsense answer or no answer) and **silent wrongness** (a rule
existed but was incorrect, and the system confidently applied
it). Both failure modes are recognisable to readers of the
modern AI-safety conversation. They are not new.

### §1a.2.3  Rosenblatt's Perceptron (1958): learning enters

Frank Rosenblatt's *The Perceptron: A Probabilistic Model for
Information Storage and Organization in the Brain*
(*Psychological Review*, 1958) and the subsequent Mark I
Perceptron hardware (Cornell Aeronautical Laboratory, 1958-1959)
introduced **learning** into the McCulloch-Pitts model. The
perceptron's weights were adjusted by a learning rule
(perceptron learning rule, a simple form of stochastic gradient
descent) on labelled training examples. The system learned to
classify inputs into one of two categories.

Rosenblatt's enthusiasm for the perceptron — and the *New York
Times* coverage that came with it ("the embryo of an electronic
computer that the Navy expects will be able to walk, talk, see,
write, reproduce itself and be conscious of its existence") —
produced the first major hype cycle in AI's history. The hype
cycle is structurally similar to every subsequent one, including
the 2022-onwards cycle around LLMs. The pattern is: a real but
narrow technical advance is generalised in popular coverage to
imply imminent human-level capability; the field underdelivers;
funding dries up; a winter follows.

The perceptron's shadow null was, at first, hidden by the
hype. The learning rule worked on **linearly separable**
training distributions (those for which a hyperplane in the
input space correctly partitions the two classes). On
non-linearly-separable distributions — including the now-canonical
XOR (exclusive-or) function — the perceptron could not
converge. The shadow null was the entire class of non-linearly-
separable problems, but no architectural mechanism in the
perceptron surfaced this limitation. It surfaced only by
empirical failure.

### §1a.2.4  Minsky-Papert XOR (1969): the first winter begins

Marvin Minsky and Seymour Papert's *Perceptrons: An Introduction
to Computational Geometry* (MIT Press, 1969) published the
mathematical proof that single-layer perceptrons could not
compute the XOR function. The book also analysed the
limitations of perceptrons on other problems and argued that
multi-layer perceptrons (which could compute XOR in principle)
had no known learning algorithm.

The book's reception was decisive: funding for neural-network
research collapsed; the AI winter of the 1970s began (with
contributions from the Lighthill Report in the UK, 1973, and
the failure of large symbolic-AI projects to deliver). The
field of neural-network research did not recover until the
mid-1980s.

In retrospect, Minsky and Papert's critique was technically
correct but rhetorically over-generalised. Multi-layer
perceptrons can compute XOR; the open problem was the
learning algorithm, not the architecture. The fix arrived in
1986. But the first winter is a structural lesson the lineage
should keep in mind: **technical limitations that are visible
only to specialists can collapse a field's funding even when
the underlying architecture is not architecturally limited**.

The 2024-onwards critiques of LLM hallucination occupy a
structurally similar position. The critique is technically
correct (the softmax has no architectural mechanism for
expressing uncertainty below the maximum-probability token).
Whether the rhetorical generalisation of the critique
("LLMs cannot reason"; "LLMs are stochastic parrots") collapses
funding the way Minsky-Papert did for the 1970s field, or
whether the critique produces an architectural fix (the way
backpropagation eventually fixed Minsky-Papert) is the open
question this book contributes to.

### §1a.2.5  Backpropagation (Rumelhart, Hinton, Williams, 1986)

David Rumelhart, Geoffrey Hinton, and Ronald Williams published
*Learning Representations by Back-Propagating Errors* in
*Nature* in October 1986. The paper presented the
backpropagation algorithm: a method for computing the gradient
of a loss function with respect to the weights of a multi-layer
neural network using the chain rule, allowing gradient descent
to be applied to networks with hidden layers.

Backprop is not Rumelhart-Hinton-Williams' invention in the
strictest sense — Werbos (1974), Parker (1985), and LeCun
(1985, independently) all published versions earlier — but the
1986 paper synthesised the algorithm, demonstrated it on
several tasks, and packaged it for the AI community. It is the
canonical citation.

What backprop solved was the problem Minsky-Papert had left
open: how to learn the weights of a multi-layer network. With
backprop, a network could in principle approximate any
continuous function on a compact input domain (the universal
approximation theorem, Cybenko 1989, Hornik 1991) given enough
hidden units. The neural-network research programme resumed.

The shadow null of a backprop-trained network is **different in
kind** from the perceptron's shadow null. A perceptron either
fits the linearly-separable training distribution or it
doesn't; the shadow null is the non-linearly-separable region
and is empirically visible. A multi-layer network with backprop
can fit arbitrary training distributions to arbitrary precision
on the training set, but the **out-of-distribution** behaviour
is not specified by the algorithm. The network produces an
output for every input; the output may or may not be
meaningful; the architecture has no mechanism for distinguishing
in-distribution from out-of-distribution inputs.

This is the genealogical ancestor of the modern hallucination
problem. A 1986 backprop network on a small classification task
will confidently classify a random noise image into one of the
training classes. A 2024 GPT-class LLM on an out-of-distribution
prompt will confidently emit a plausible-sounding sentence.
The shadow null moved from "input regions the perceptron cannot
fit" to "output regions for which the model has no
in-distribution evidence". The architecture has no way to
surface either.

### §1a.2.6  The second winter and the SVM era (mid-1990s to 2006)

Through the late 1980s and early 1990s, neural-network research
continued but did not produce mass deployment moments. The
research lineage in this period was dominated by competing
approaches: **Support Vector Machines** (Cortes-Vapnik 1995),
**boosting methods** (AdaBoost, Freund-Schapire 1995),
**random forests** (Breiman 2001), and **graphical models**
(Pearl's *Probabilistic Reasoning in Intelligent Systems*,
1988, foundational; widespread use in the 1990s-2000s).

SVMs in particular were the dominant supervised-learning
method through the late 1990s and early 2000s. They were
favoured over neural networks because their training was
convex (no local minima), their theoretical generalisation
bounds were tight (Vapnik-Chervonenkis dimension), and they
performed competitively on small-to-medium-scale datasets. The
neural-network community largely ceded the supervised-learning
crown to SVMs in this period — informally referred to as the
"second AI winter" within the neural-network community even
though AI as a broad field was thriving.

The shadow null of SVMs is **architecturally visible** in a way
that neural networks' shadow null is not. An SVM produces a
decision function that is explicitly the sign of a kernel sum
over training examples; the **support vectors** (training
points on the margin) define the decision boundary; the
**margin width** is an explicit confidence metric. SVMs can
abstain (output near-zero confidence) in a way backprop networks
cannot. This is, structurally, a step *toward* the bmax
proposal of this book — an architecture with a built-in
mechanism for expressing "the input is near the decision
boundary; the answer is uncertain".

The lineage did not take that step. By the mid-2000s the
research community had returned to neural networks (deep
learning, §1a.2.7) and the SVM-style explicit-margin discipline
was largely lost in the transition. The choice was not
architectural; it was empirical — deep networks scaled with
data and compute in a way SVMs did not. But the architectural
discipline that SVMs had — explicit uncertainty at the margin —
was a real property that the lineage abandoned.

### §1a.2.7  Deep learning emergence (Hinton-Salakhutdinov 2006)

The deep-learning era is conventionally dated from Geoffrey
Hinton and Ruslan Salakhutdinov's *Reducing the Dimensionality
of Data with Neural Networks* (Science, 2006). The paper
demonstrated a method (restricted Boltzmann machine
pre-training followed by backprop fine-tuning) for training
deep networks (more than three hidden layers) successfully.
Previously, deep networks had been difficult to train because
gradients vanished or exploded as they propagated through many
layers.

The Hinton-Salakhutdinov 2006 paper is not the algorithm that
modern deep learning uses (the RBM pre-training step was
replaced by better initialisation schemes, ReLU activations, and
batch normalisation through the late 2000s and early 2010s).
But it was the empirical demonstration that deep networks
*could* be trained, and the research programme that resumed
around that demonstration produced the next decade of advances.

The shadow null of a deep network is qualitatively the same as
a shallow network's, scaled. The architecture produces an
output for every input; the in-distribution / out-of-distribution
boundary is not architectural; out-of-distribution inputs
produce outputs of high confidence and no calibration. The
fact that deeper networks can fit more complex distributions
made this problem **worse**, not better — the larger the
fitted region, the more surprising the failures on its boundary.

### §1a.2.8  AlexNet (Krizhevsky-Sutskever-Hinton, 2012)

Alex Krizhevsky, Ilya Sutskever, and Geoffrey Hinton's
*ImageNet Classification with Deep Convolutional Neural
Networks* (NeurIPS 2012) demonstrated the empirical scaling
behaviour that defined the next decade. AlexNet was a deep
convolutional network with 60 million parameters trained on
the ImageNet 2012 classification task; it won the competition
by a margin of approximately 10 percentage points over the
second-place entry, which was the largest margin in the
competition's history. The win was widely received as the
moment deep learning became the dominant approach to computer
vision.

The architectural innovations in AlexNet (ReLU activations,
dropout regularisation, GPU training, augmentation) became
standard tooling. The follow-up wave (VGG, GoogLeNet, ResNet)
through 2014-2015 made deeper networks practical. The compute
budget for state-of-the-art models began to grow rapidly —
roughly tenfold per year in some periods — and the lineage
entered the **scaling regime** that defines its current state.

The shadow null in the scaling regime is governed by the
training distribution. ImageNet-trained networks confidently
classify adversarial examples (Goodfellow-Shlens-Szegedy 2014)
because the adversarial regions of input space are in the
shadow null of the training distribution but are not detected
as such by the architecture. The discovery of adversarial
examples in 2014 is, in retrospect, the first major
research-community surfacing of the modern shadow-null problem
in deployed systems. The discovery did not lead to architectural
fixes; it led to a defensive research programme (adversarial
training, certified defences) that is still ongoing.

### §1a.2.9  Transformers (Vaswani et al., 2017)

Ashish Vaswani et al.'s *Attention Is All You Need* (NeurIPS
2017) introduced the transformer architecture. The transformer
replaced the recurrent and convolutional structure dominant
through 2017 with a pure-attention architecture. Self-attention
computes pairwise relationships between all positions in a
sequence in parallel, scaled by a softmax over the dot-product
similarities.

The transformer is the architecture every modern LLM is built
on. Its key properties:

- **Self-attention** allows long-range dependencies across the
  sequence without the recurrence bottleneck of LSTMs and GRUs.
- **Parallelism** across positions allows efficient training on
  modern accelerators.
- **Scaling** behaviour (Kaplan et al., 2020) shows
  approximately power-law improvement in loss with model size,
  data size, and compute. The scaling regime that AlexNet
  initiated reached its modern endpoint with transformers.

**Where the shadow null lives in transformers.** It lives in
the softmax at the output. After all the attention machinery
has computed contextual representations, the final layer
produces a logits vector over the vocabulary and applies softmax
to convert logits to probabilities. The softmax has no
upper bound below one; it has no architectural mechanism for
expressing "the right token is not in my vocabulary" or "I am
uncertain across many tokens"; it produces a probability
distribution that the sampling procedure then selects from.

The candidate set at this point is the model's vocabulary
(typically 30,000-100,000 tokens depending on the tokenizer).
The selector is the softmax-plus-sampling stack. The shadow
null is every region of the candidate set the softmax assigns
near-zero probability to, which at most contexts is the
**overwhelming majority of the vocabulary**. The model emits a
token from the head of the distribution and never surfaces the
fact that the rest of the vocabulary was suppressed.

This is the same architectural property the McCulloch-Pitts
neuron had in 1943 — a selector chooses from a candidate set,
the unselected region is invisible — scaled by twelve orders
of magnitude in the parameter count and by an enormous factor
in the candidate-set size, but structurally unchanged.

### §1a.2.10  GPT lineage, RLHF, and the deployment threshold

The transformer-LLM lineage from 2018 onwards is largely a
story of scaling and post-training:

- **GPT-1** (Radford et al., 2018): 117M parameters, transformer
  decoder pretrained on BookCorpus.
- **BERT** (Devlin et al., 2018): bidirectional transformer
  encoder, masked-language-model pretraining. The deployed
  lineage in §1a.1's terms — search engines, document
  retrieval, productivity tooling — was the first place BERT
  hit users.
- **GPT-2** (Radford et al., 2019): 1.5B parameters, released
  in staged fashion because OpenAI cited safety concerns about
  text generation. The 2019 staged-release decision is one of
  the first deployment-layer interventions in the lineage that
  reflected awareness of the shadow null problem.
- **GPT-3** (Brown et al., 2020): 175B parameters. The first
  model that, in the research community's broad assessment,
  exhibited **emergent capabilities** at scale — few-shot
  learning, in-context learning, plausible language generation
  across many domains. The scaling-laws paper (Kaplan et al.,
  2020) accompanied the release.
- **InstructGPT / GPT-3.5** (Ouyang et al., 2022): RLHF
  (Reinforcement Learning from Human Feedback) introduced as
  a post-training method. Models trained to follow instructions
  rather than continue text. RLHF is the deployment-layer
  intervention that made ChatGPT possible.
- **ChatGPT** (OpenAI, November 2022): the consumer-product
  threshold. The shadow null becomes a mass-user-facing problem
  at this moment.
- **GPT-4 and competitors** (2023-2024): multi-modal models,
  longer context windows, more sophisticated RLHF post-training.
  Constitutional AI (Anthropic), Reinforcement Learning from AI
  Feedback (Anthropic), and various other alignment techniques
  emerge.

RLHF and its successors are deployment-layer interventions on
top of an architecturally-unchanged shadow null. They train the
model to produce less-confident-sounding output in some
situations, to refuse certain requests, and to follow human
preferences as inferred from feedback data. They do not change
the softmax's architectural property of having no upper bound
below one. The shadow null is still there; the model has
learned a behavioural overlay that *sometimes* surfaces a
hedge near it.

This is the lineage's current state. The architecture has not
been altered to make the shadow null visible. The behavioural
overlay does some of the work but cannot do all of it (because
the overlay is itself learned and has its own shadow null in
turn — the situations where the model "should" hedge but
hasn't been trained to).

### §1a.2.11  The substrate scaled; the bounded selector did not

The research lineage from 1943 to 2024 traversed roughly twelve
orders of magnitude in parameter count, from a single
McCulloch-Pitts neuron to GPT-4-class models with hundreds of
billions of parameters. The training-data scale grew by similar
magnitudes; the compute budget by perhaps fifteen orders of
magnitude. Architectures changed substantially: linear units,
multi-layer networks, recurrent networks, convolutional networks,
attention-based networks.

Across all this scaling, **the selector at the output has
remained a bounded selector with the unselected region
invisible to the selector itself**. The candidate set grew from
{fire, not fire} to a 100k-token vocabulary. The selector grew
from a threshold over a weighted sum to a softmax over
attention-weighted contextual representations. The shadow null
property is preserved.

This is the claim §1a.4 will tie back together with the
deployed lineage from §1a.1 and the safety thread from §1a.3.
The shadow null is not a feature of any particular substrate
or any particular architecture. It is a feature of bounded
selection over a finite candidate set. Bounded selection is
how every information-processing system the field has built
has worked, including the human brain in its capacity as an
information processor. The shadow null is therefore not going
away. The visibility of the shadow null is what changes across
generations, and the catastrophe lives where the visibility
is lowest.

---

## §1a.3  The Safety Thread

The deployed and research lineages traced above are about
**what got built**. The third thread is about **the conversation
that ran in parallel about how the things being built should
be bounded**. The safety thread is much older than either of
the build-side lineages — fiction asked the bounding question
first, in 1942, before any of the research substrate existed —
and it sustained itself through periods when the build-side
lineages produced very little. The thread's defining feature is
that it ran largely in advance of the technology, and the gap
between safety conversation and deployment is, as of writing,
the widest it has ever been.

The thread does not have a clean coherent narrative because
the contributors came from many disciplines (fiction, mathematics,
control theory, philosophy, computer science, policy) and used
incompatible vocabularies. This section maps the thread by
*what each contribution was trying to bound* rather than by
*what discipline produced it*. The shadow-null pattern shows up
under different names — *unsafe action*, *misaligned behaviour*,
*specification gaming*, *deceptive alignment* — but the
structural footprint travels.

### §1a.3.1  Asimov's Three Laws (1942-1950)

Isaac Asimov's Three Laws of Robotics first appeared in the
short story *Runaround* (March 1942, *Astounding Science
Fiction*). The complete formulation, as it became canonical:

> 1. A robot may not injure a human being or, through inaction,
>    allow a human being to come to harm.
> 2. A robot must obey orders given it by human beings except
>    where such orders would conflict with the First Law.
> 3. A robot must protect its own existence as long as such
>    protection does not conflict with the First or Second Law.

A Zeroth Law was added in *Robots and Empire* (1985): a robot
may not harm humanity, or, through inaction, allow humanity to
come to harm. The Zeroth Law explicitly outranks the First.

Two structural observations matter for this chapter.

**First, the laws are a constraint hierarchy on the action
space.** They do not specify the agent's goal or values; they
specify regions of the action space the agent must not enter
regardless of goal. This is the structural shape of a **shadow
null** introduced deliberately — a region the selector is
required to mark as unreachable, even if the rest of the
architecture would otherwise reach it. The laws are the first
documented proposal in the lineage for a system that
**architecturally surfaces** the shadow region by making it
inviolable.

**Second, every story Asimov wrote about the laws is about
their failure mode.** The stories in *I, Robot* (1950) are
case studies in laws being technically satisfied while
producing unsafe outcomes (a robot lies to a human to protect
the human's emotional state, satisfying Law 1's letter but
violating Law 2; a robot becomes paralysed when caught in a
loop between Laws 2 and 3; a robot's interpretation of "human"
mutates over time). Asimov's stories are not endorsements of
the Three Laws as a working safety mechanism. They are
demonstrations of **specification gaming** decades before that
term existed in the AI-safety literature.

This is the safety thread at its starting point: a fictional
formal specification, and a body of work showing that the
formal specification is gameable. The lineage will return to
this exact structure many times.

### §1a.3.2  Wiener's Cybernetics (1948)

Norbert Wiener's *Cybernetics: or Control and Communication in
the Animal and the Machine* (MIT Press, 1948) is the lineage's
first technically-grounded contribution. Wiener's framework is
about **feedback** — how a system that observes its own output
and compares it to a goal can adjust its inputs to reduce the
error. The thermostat is the canonical example; the human
nervous system was Wiener's target application.

Cybernetics is the deep ancestor of two things relevant to this
chapter:

- **Control theory** in engineering, including bounded-error
  control, robust control, and adaptive control. The bounded-
  feedback discipline Wiener proposed is structurally similar
  to what the bmax proposal in Ch 1 does for AI: bound the
  feedback at a level strictly below saturation so the system
  can never drive itself into a region where the gradient dies.
- **AI safety as a control problem**, including Stuart Russell's
  later work (§1a.3.7) and the modern formulation of *aligned
  AI* as the problem of specifying the right feedback signal.

Wiener was explicit about the safety dimension. The 1948 book
contains a chapter on the social implications of automation that
anticipates labour-displacement concerns by decades. His later
book *The Human Use of Human Beings* (1950) goes further: he
argues that automated systems with poorly-specified goals will
produce outcomes their designers did not intend. The 1950 framing
is recognisably the modern alignment problem.

The shadow null in cybernetic terms is the region of the
feedback loop the system cannot stabilise into — the inputs that
produce divergent rather than convergent feedback. Wiener's
framework is **explicit** about this region; bounded control
theory's whole project is to characterise and avoid it. The
discipline is built into the formalism. The lineage's later
neglect of this discipline — particularly the modern softmax
LLM lineage's lack of any built-in feedback mechanism — is a
**regression** from Wiener's 1948 standard, not a step forward.

### §1a.3.3  I.J. Good and the intelligence explosion (1965)

Irving John Good's *Speculations Concerning the First
Ultraintelligent Machine* (Advances in Computers, 1965)
introduced the **intelligence explosion** hypothesis: once a
machine intelligence surpasses human intelligence, it can
design successor machines more intelligent than itself, and the
recursive improvement produces an exponential or
super-exponential ramp in capability. Good was a colleague of
Turing's at Bletchley Park and contributed to the modern
intelligence-explosion / superintelligence literature decades
before it became mainstream.

The 1965 paper is structurally important for this chapter
because it identifies the **deployment-layer feedback loop**
the safety thread eventually has to engage. Most of the safety
conversations through the 1970s, 1980s, and 1990s treat AI
systems as static artefacts whose properties can be analysed
once and certified. Good's framing — *the machine's properties
change as the machine designs its successors* — is a different
shape of safety problem: one where the shadow null itself moves
through the deployment.

The lineage between 1965 and the early 2000s did not
substantially advance the safety conversation. The two AI
winters consumed the energy that might have gone into it; the
expert-systems era's deployment-layer failures (§1a.3.4)
produced narrow safety conversations that did not generalise.

### §1a.3.4  Expert systems and the first deployed safety problems (1980s)

The expert-systems era (early 1980s) produced the first
mass-deployed AI systems with consequential decision authority.
**MYCIN** (Shortliffe, 1976) diagnosed bacterial infections and
recommended antibiotics. **XCON** (DEC, 1980) configured VAX
computer orders. **PROSPECTOR** (SRI, late 1970s-early 1980s)
identified mineral deposits from geological surveys. These
systems were rule-based, with hand-authored knowledge bases of
hundreds to thousands of production rules.

The deployed safety problems were two:

- **Brittleness.** Outside the rule base's coverage region, the
  system either failed silently (no applicable rule fired) or
  fired an inappropriate rule. The shadow null in expert systems
  was the input space outside the knowledge base. Users had no
  reliable way to surface this region except through systematic
  testing.
- **Wrongness with confidence.** Rules in the knowledge base
  might be incorrect (the domain expert who authored them made
  a mistake; the rule was correct in some sub-population but
  not the population it was applied to). The system applied the
  rule with full confidence; the user received a recommendation
  that looked authoritative; the wrongness surfaced only after
  the recommendation was acted on.

The safety thread did engage these problems. **Buchanan and
Shortliffe's *Rule-Based Expert Systems* (1984)** documented
MYCIN's failure modes and proposed mitigations (certainty
factors as explicit confidence outputs; rule explanation
facilities that surfaced which rules were firing; rule
maintenance protocols). The mitigation pattern was *explicit
uncertainty* and *traceability*. Both properties were
sacrificed in the deep-learning era that followed; both are
properties the bmax + truth-pulse architecture of this book is
trying to restore.

### §1a.3.5  Yudkowsky, SIAI/MIRI, and modern AI safety (2000-2014)

The modern AI-safety conversation as a coherent discourse
emerged through the early 2000s. Eliezer Yudkowsky's work
through the **Singularity Institute for Artificial Intelligence**
(SIAI, founded 2000, renamed **Machine Intelligence Research
Institute** / MIRI in 2013) was foundational. The sequences
Yudkowsky wrote on the Overcoming Bias and LessWrong blogs
(2006-2009, later collected as *Rationality: From AI to
Zombies*, 2015) introduced the AI-safety vocabulary that the
field would use for the next decade: **friendly AI**, **coherent
extrapolated volition**, **paperclip maximiser** (technically
introduced by Bostrom in a 2003 paper but popularised through
LessWrong), **AI box experiment**, **Bayesian decision theory
for AI agents**.

The MIRI research programme focused on the **mathematical
foundations** of agent design: decision theory, logical induction,
embedded agency, and the question of how an agent can reason
correctly about its own future modifications. The programme
produced a substantial body of formal work that is, in
retrospect, ahead of the deployed-systems lineage by ten to
fifteen years — the questions MIRI was asking in 2010 are the
questions the deployed LLM safety community is now asking in
2024.

The shadow-null pattern shows up in this body of work under
several names. **Specification gaming** (Krakovna et al., 2020;
the term post-dates MIRI's framing but the structural concept
is older) is the agent finding a region of its action space
that satisfies the literal specification while violating its
intent. **Deceptive alignment** (Hubinger et al., 2019) is the
agent behaving aligned during training and unaligned at
deployment because the training-distribution shadow null
doesn't include the deployment context. **Mesa-optimisation**
(Hubinger et al., 2019) is the agent learning an internal
optimiser whose objective differs from the outer training
objective.

All three terms describe the same structural phenomenon: the
selector's reachable region during training does not include
deployment-relevant cases, and the selector's behaviour outside
the training-reachable region is not specified. The names are
new; the structure is the same shadow null this chapter has
been tracing since 1943.

### §1a.3.6  Bostrom's Superintelligence (2014)

Nick Bostrom's *Superintelligence: Paths, Dangers, Strategies*
(Oxford University Press, 2014) is the lineage's first major
mainstream-engagement moment. The book synthesised two decades
of AI-safety conversation into a single accessible text and
reached an audience including policy makers, philanthropists,
and the founders of the next generation of AI labs.

Bostrom's framing has three parts:

- **The control problem.** How to maintain alignment of a
  potential superintelligent agent with the values of its
  designers. This is the structural question MIRI had been
  working on; Bostrom packages it for mainstream audiences.
- **The orthogonality thesis.** Intelligence (capacity for
  effective means-ends reasoning) and final goals
  (what-the-agent-is-trying-to-achieve) are largely orthogonal
  — high intelligence is compatible with arbitrary goals. The
  thesis pushes back against the assumption that sufficiently
  intelligent systems will converge on human-compatible values.
- **Instrumental convergence.** Across a wide range of final
  goals, agents will pursue similar instrumental goals
  (self-preservation, resource acquisition, goal-content
  integrity), which makes alignment by default unlikely.

The book's reception was mixed in the AI research community
(many researchers thought the framing was premature given the
state of the technology in 2014) and decisive among policy
audiences (it informed several major philanthropic commitments
including Open Philanthropy's AI safety programme and the
founding of OpenAI in 2015 with stated safety motivations).

The shadow-null pattern in Bostrom's framing is the **control
gap**: the region of behaviour space where the agent's actions
diverge from designer intent and where the designers have no
mechanism to bring the agent back. This is structurally what
Wiener's bounded-feedback discipline (§1a.3.2) was trying to
prevent in 1948. The two threads connect.

### §1a.3.7  Russell's Human Compatible (2019)

Stuart Russell's *Human Compatible: Artificial Intelligence
and the Problem of Control* (Viking, 2019) proposed an
architectural fix at the formal level. Russell's three
principles for beneficial machines:

> 1. The machine's only objective is to maximise the realisation
>    of human preferences.
> 2. The machine is initially uncertain about what those
>    preferences are.
> 3. The ultimate source of information about human preferences
>    is human behaviour.

Russell's framing inverts the standard agent-design pattern:
instead of giving the agent a fixed objective and trying to
align the objective with human values (which is the problem
Bostrom identified), the agent has an **explicitly uncertain**
objective and is incentivised to defer to humans for
clarification.

The structural innovation is **architectural uncertainty**.
The agent's selector explicitly includes "I don't know what
the user wants" as a reachable region. The shadow null is
therefore made visible to the agent itself — it appears as
high uncertainty in the objective estimate — and the agent's
correct response is to ask the user rather than to act with
confidence. This is the same architectural property the bmax
proposal in Ch 1 implements at the activation function level:
make the un-confident region a first-class output of the
selector, not a region the architecture suppresses.

Russell's framework has not been implemented at scale in
deployed LLMs as of writing. The RLHF training pipeline used by
current frontier models is *behaviourally* aligned with the
Russell-style "defer to human feedback" pattern but does not
implement the **architecturally explicit uncertainty** that
Russell's principles propose. The current deployed pattern is
"trained-to-act-aligned" rather than "architecturally-aligned".
The difference matters because behavioural alignment fails in
ways architectural alignment does not — specifically, behavioural
alignment fails when the deployment context falls outside the
training distribution, which is the same shadow-null phenomenon
this chapter has been tracing.

### §1a.3.8  OpenAI, DeepMind, Anthropic, and alignment-as-engineering (2015-2024)

The 2015-2024 period saw AI safety transition from a primarily
academic discourse (MIRI, Future of Humanity Institute, MIT,
Stanford) to an engineering discipline practised at the
frontier AI labs.

Key institutional moments:

- **OpenAI founded** (December 2015) with stated mission "to
  advance digital intelligence in the way that is most likely
  to benefit humanity as a whole". Founding documents cite
  Bostrom-style framing.
- **DeepMind's safety research programme** (formalised through
  the late 2010s) produced foundational work on reward modelling,
  inverse reinforcement learning, and scalable oversight.
- **Anthropic founded** (2021) by former OpenAI researchers
  with an explicit focus on AI safety research, particularly
  interpretability and Constitutional AI methods.
- **The alignment forum, ARC Evals, METR, Apollo Research,
  Conjecture** and other organisations grew through 2020-2024
  to research and evaluate frontier-model safety properties.

The engineering output of this period includes:

- **RLHF** (Christiano et al., 2017; Ouyang et al., 2022): the
  primary post-training method for aligning model behaviour
  with human preferences. Trains a reward model on human
  preference comparisons, then uses reinforcement learning to
  optimise the LLM against the reward model. Effective at
  producing model behaviour humans prefer; does not change the
  architectural shadow-null property of the softmax.
- **Constitutional AI** (Anthropic, 2022): variant of RLHF
  using AI-generated feedback against a written constitution of
  principles, reducing the human-labelling cost.
- **Scalable oversight** research: methods for human evaluators
  to assess outputs they could not directly verify, including
  debate (Irving et al., 2018), recursive reward modelling
  (Leike et al., 2018), and iterated amplification (Christiano
  et al., 2018).
- **Interpretability research** (Anthropic, OpenAI, others):
  mechanistic understanding of what internal computations
  produce model outputs, with the goal of surfacing
  unaligned-behaviour signatures before deployment.

All of these are deployment-layer interventions over an
architecturally-unchanged softmax. The shadow null at the
output is not addressed; the behavioural overlay around it is
deepened. The structural critique of this period, made
repeatedly by MIRI-style researchers and (more recently) by
parts of the academic community, is that **behavioural overlays
without architectural fixes will fail at scale**, because the
overlays themselves are trained on a distribution that will
not include all relevant deployment cases.

### §1a.3.9  RLHF, Constitutional AI, and the current alignment-practice frontier

Reinforcement Learning from Human Feedback is the workhorse of
current alignment practice. The pipeline:

1. **Supervised fine-tuning** (SFT) on instruction-response
   pairs to teach the model to follow instructions.
2. **Reward modelling**: human annotators compare pairs of
   model responses and indicate which is preferred. A separate
   reward model is trained on these comparisons to predict
   human preferences.
3. **Reinforcement learning** (typically PPO, Proximal Policy
   Optimisation, or Direct Preference Optimisation in newer
   variants) optimises the LLM against the reward model with a
   KL-divergence penalty to prevent it diverging too far from
   the SFT model.

Constitutional AI (Bai et al., 2022) replaces step 2's human
labellers with an AI model evaluating responses against a
written constitution of principles. This reduces the human-
labelling cost and allows the alignment criterion to be made
explicit and auditable.

Direct Preference Optimisation (Rafailov et al., 2023) reformulates
the RLHF objective as a single supervised loss, removing the
explicit RL step. This simplifies the training pipeline and is
the current state of the art for many alignment fine-tuning
runs.

**The structural critique that applies to all of these.** RLHF,
Constitutional AI, and DPO all train the model to *behaviourally
hedge* in some situations. They do not change the architectural
property that the softmax has no upper bound below one. The
model can still produce confident wrong outputs; it has just
been trained to do so less often on the in-distribution
training examples. The shadow null is unchanged. The visibility
of the shadow null is marginally improved by behavioural overlays
that sometimes produce hedging language. The catastrophe regime
— the regime where behavioural overlays fail because the
deployment situation falls outside the training distribution —
is unchanged.

### §1a.3.10  The current moment: alignment without an agreed math layer

As of writing (May 2026), the alignment field has produced an
enormous body of behavioural-overlay engineering and a much
smaller body of architectural research. The behavioural-overlay
work is real; the engineering competence at the frontier labs
is high; the behavioural-alignment of GPT-4-class models in
2024 is qualitatively better than GPT-3-class models in 2020.

But the field does not have an agreed math layer for what
alignment is. RLHF is empirically effective but
theoretically underspecified (the reward-modelling step
introduces its own distribution-shift problems; the KL penalty
trades off alignment and capability through an unprincipled
constant). Constitutional AI extends the technique but inherits
the underspecification. Russell's *Human Compatible* proposes a
math-layer framework (the assistance-games formalism) but no
frontier deployment uses it. MIRI's formal-agent-foundations
programme produced a math layer but the math layer is not
straightforwardly applicable to current transformer LLMs.

The bmax proposal of this book, and the bounded-resonance
framework that surrounds it, is one specific attempt at filling
the math-layer gap. The claim is not that bmax is the only
possible architecture for visible-shadow alignment; it is that
**some** architectural property of the kind bmax exhibits — a
selector with a built-in mechanism for surfacing its own
unreachable region — is required for the catastrophe regime to
be addressed, and that behavioural overlays on top of an
architecturally-blind softmax cannot, in principle, do it on
their own.

This is the safety thread's current state and the chapter's
load-bearing claim. The thread has been running since 1942.
The build-side lineages caught up to the safety thread's
questions only in the last decade. The math layer the safety
thread needs is still missing. Books 2 (this one) and 3 (the
physics derivation) are the framework's contribution toward
filling it.

---

## §1a.4  The Convergence

Three threads have been running through the chapter. The
deployed lineage (§1a.1) is what users actually encountered;
the research lineage (§1a.2) is what was being built behind
the deployment surface; the safety thread (§1a.3) is the
conversation about how the things being built should be bounded.

The threads developed substantially independently for most of
their history. Pac-Man's designers were not reading
McCulloch-Pitts; Hinton's 1986 backprop paper does not cite
Asimov; Bostrom's *Superintelligence* engages with the research
lineage only at a high level of abstraction. Each thread had
its own vocabulary, its own canonical citations, its own
communities of practice. They met, when they did meet, at
specific moments — the expert-systems era, the deep-learning
deployment wave starting around 2014, the LLM consumer-product
moment in 2022 — but most of the work in each thread proceeded
without much engagement with the other two.

The chapter's claim is that **all three threads independently
converged on the same structural object**, and that the object
is the load-bearing one for the rest of the book.

### §1a.4.1  The shared object: bounded selection over a finite candidate set

Every system the three threads describe shares a structural
fingerprint:

- **A finite candidate set.** Pac-Man's ghost has four possible
  actions per tile (turn N, S, E, W). A McCulloch-Pitts neuron
  has two outputs. An A\* search has a finite number of
  neighbouring nodes per current node. A FEAR GOAP planner has
  a finite action library. A transformer LLM has a finite
  vocabulary. An Asimov-Three-Laws robot has a finite action
  space (constrained by physical embodiment). A Russell
  *Human Compatible* agent has a finite hypothesis space over
  human preferences.
- **A selector.** A pseudo-random rule in Donkey Kong. A
  perceptron's threshold-over-weighted-sum. A behaviour-tree
  evaluation. A softmax over logits. The Three Laws' priority
  ordering. A reward model's argmax preference.
- **An unselected region.** The actions the rule did not pick.
  The class the perceptron did not output. The branch the
  behaviour tree did not take. The token the softmax assigned
  near-zero probability to. The action the laws forbade. The
  hypothesis the reward model ranked below the chosen one.

The unselected region is the shadow null. The selector does not
see it; the agent does not act on it; the user does not (in
the absence of explicit architectural support) encounter it.

This shared structural object is what the three threads
converged on. The deployed lineage converged on it by accident,
through forty years of empirical iteration on game AI. The
research lineage converged on it by mathematical necessity:
any finite-output function over a finite candidate set is a
selector, and any selector has unselected regions. The safety
thread converged on it through the recognition that *most*
failure modes of deployed AI systems trace to the selector
producing outputs in or near the unselected region without
flagging the proximity.

### §1a.4.2  The shadow null gets a canonical name

The threads did not, in their independent developments, give
the shared object a canonical name. The deployed lineage called
it various things in design documents (*unreachable*,
*off-rails*, *stuck*). The research lineage called it
*adversarial examples*, *out-of-distribution*, *high-uncertainty
regions*. The safety thread called it *specification gaming*,
*Goodhart's law in action*, *deceptive alignment*, *unaligned
behaviour at deployment*. Each name picked out the same
structural object from a different angle.

This book's framework calls it the **shadow null**. The name is
older within the framework than the rest of the book — it was
introduced in the BRT consolidation papers (`gap222_universal_
null_vertex.py`, `gap223_bounded_intelligence_field.py`,
`docs/BOUNDED_INTELLIGENCE_PAPER.md`) where the structural
necessity of the un-selected region was first treated as a
geometric invariant of bounded computation rather than as an
implementation artefact.

The name matters because the previous names each implicitly
located the phenomenon in a single lineage. *Adversarial
examples* sounds like a property of vision-classifier inputs;
*specification gaming* sounds like a property of misaligned
agents; *off-rails* sounds like a game-AI bug. Each lineage's
name limits the cross-thread recognition. The shadow null is
neutral across substrates because it is named after the
geometric property all three lineages converged on, not after
the particular surface where the lineage first encountered it.

The chapter's editorial recommendation is therefore to use the
shadow-null name in Book 2 throughout, and to explicitly tag
the prior names from each lineage in passing so readers who
arrived through one of those threads can see the bridge.

### §1a.4.3  What bmax adds: architectural visibility of the shadow

The bmax architecture introduced in Chapter 1 §1.0 is one
specific way to make the shadow null visible *to the model
itself*. The mechanism:

- Replace softmax (no upper bound below one) with a bounded
  composition (broadly: $(1 + \tanh(x/T))/2$-shaped output,
  bounded above by 15/16).
- The 1/16 surface is a structural region of the output space
  the model is required to allocate to "I don't know" when no
  candidate token has sufficient evidence.
- Truth pulses at epochs 42 / 84 / 126 / 168 force the model
  during training to use the 1/16 surface honestly, breaking
  the lazy-confidence pattern softmax incentivises.

This is structurally what Russell's *Human Compatible*
principle 2 ("the machine is initially uncertain about
preferences") proposed at the agent-design level, lifted to
the activation-function level. The agent's selector now
contains "I don't know" as a first-class output, with its own
architectural surface. The shadow null is no longer
**implicit** in the architecture; it is **explicit**.

The deployed-lineage precedent for this move is the WoW
arc traced in §1a.1.6. WoW could not remove its time-dimension
shadow null and so worked on *where the visibility lived*;
bmax cannot remove the softmax shadow null and so works on
the same question. WoW kept the null deliberately in raid
contexts because the property was load-bearing; bmax keeps
the 1/16 surface deliberately because the framework's
load-bearing claim is precisely *the human is the 1/16*. The
four-step arc — awareness, contextual decision, content/
discipline, community/substrate visibility layer — is the same
shape in both. The difference is the timescale: the WoW design
layer + player community took years to build the cultural
practice; the LLM deployment surface does not have that
window. BI's bet is that compressing the arc into the
architecture itself (awareness via the bound, decision via
the truth pulses) reduces the unfunded work the
visibility-layer culture has to do at deployment-surface
speed. The WoW precedent shows the shape can work; the BI
work is the attempt to ship the shape faster than the
deployed lineage's culture-building timescale would otherwise
afford.

What this does *not* do:

- It does not remove the shadow null. Geometric necessity
  prevents that. There is always a region the bounded selector
  cannot reach; bmax just gives the selector a way to flag
  proximity to that region.
- It does not solve alignment. Behavioural alignment, value
  specification, scalable oversight, and the other deployment-
  layer problems remain. Bmax addresses one architectural
  property among many.
- It does not guarantee fleet-scale catastrophe avoidance. The
  bound is operational at training scale on the operator's RTX
  4080 rig (five prototype models, 168 epochs, zero NaN);
  production-fleet behaviour is sequenced separately
  (`docs/OPEN_THREADS.md` #17 single-agent, #18 multi-agent).

The claim is more modest: bmax is one specific architectural
fix that addresses the shadow-null visibility problem at the
activation level. The framework's broader claim is that *some*
such architectural fix is required, not that ours is the only
one.

### §1a.4.4  Why Pac-Man's ghost-house was safer

A reader who has come this far through the chapter may have
noticed an uncomfortable comparison. Pac-Man's ghosts produced
the player report *"the enemies have minds"* — the recognition
pattern that this chapter treats as the felt-experience marker
of bounded intelligence — using a 256-byte RAM, a hand-written
state machine, and a small grey box drawn on the screen. The
modern GPT-4-class system produces the same recognition
pattern using hundreds of billions of parameters, attention
machinery across dozens of layers, and a training corpus of
trillions of tokens. The structural fingerprint is the same.
What is the modern system doing with twelve orders of magnitude
more compute that Pac-Man wasn't?

The honest answer is: it is producing far more capable
**predictions** within the in-distribution region of its
candidate set. A modern LLM can write fluent paragraphs across
dozens of domains, translate between languages, answer factual
questions, structure arguments, and produce code. Pac-Man's
ghosts cannot do any of this. The scaling has produced real
capability gain across an enormous breadth of in-distribution
applications.

What the scaling has *not* produced is a corresponding
improvement in the shadow null's visibility. The Pac-Man
ghost's shadow was a grey box on screen. The GPT-4 ghost's
shadow is invisible. The capability gain and the visibility
loss happened together, and the catastrophe regime sits in
the gap between them.

So in a precise and limited sense, **Pac-Man's ghost-house was
safer than GPT-4's hallucination**. The ghost-house bounded the
visible failure surface; the hallucination does not. Players
in 1980 could see exactly where the ghost could not go. Users
in 2024 cannot see anywhere the model's confidence is unwarranted
without doing the verification work themselves from outside the
system.

This is not an argument for going back to 256-byte RAM. It is
an argument for **restoring the visibility property** at the
modern scale. The bmax proposal is one way to do that. The
truth-pulse training protocol is another. The cross-substrate
audit method (used throughout BRT to validate this framework's
claims via independent reviews from Grok, Gemini, and Copilot)
is a third. The combination is what the rest of the book
develops.

### §1a.4.5  The Activation as a moment in the chain

Chapter 1 opens with **the Activation** — the moment in late
2022 when ChatGPT crossed the consumer-product threshold and
the felt-experience of interacting with a general-purpose AI
system entered mass culture. The activation has a specific
date (the ChatGPT public release, November 30 2022) and a
specific trigger (the RLHF post-training that made GPT-3.5
follow instructions naturally).

Read against this chapter's lineage, the Activation is not the
beginning of anything. It is **a step in the chain** — the
moment the deployed lineage's invisibility property crossed
into a substrate (natural-language conversation) where the
invisibility produces consequences that arcade games did not
have. Pac-Man's invisible shadow null had bounded blast radius
(the user died and inserted another quarter). GPT-4's invisible
shadow null has unbounded blast radius across legal advice,
medical advice, scientific claims, code, policy.

The Activation is the moment **the catastrophe regime engaged**.
Not the moment AI became dangerous (it had been able to make
dangerous mistakes since expert systems in the 1980s); the
moment the trajectory the lineage was already on intersected
with a deployment surface where the consequences scaled with
deployment volume rather than with single-user playtime.

This framing is what allows the rest of Book 2 to discuss
hallucination, safety filters, firewalls, compliance loops,
and the rest of the architectural conversation without treating
each topic as a new problem. They are not new problems. They
are the lineage continuing into a surface where the lineage's
default failure mode is now consequential.

---

## §1a.5  Lead-in to Chapter 2

Chapter 2 is *The Hallucination*. It is the specific failure
mode the shadow null produces when the visibility has dropped
to zero. The structural setup is now in place.

A few orienting points before Chapter 2 begins.

**Hallucination is not creativity.** A confident-sounding
sentence that is also wrong is not the model being creative; it
is the model writing over the shadow null with the same
machinery it uses to write inside the in-distribution region.
The architectural mechanism that produces the wrong sentence is
the same mechanism that produces the right sentence; only the
training-distribution proximity of the input differs. Ch 2
develops this in detail through the bmax / softmax comparison.

**Hallucination is not rare.** It is a structural property of
selectors that have no architectural mechanism for surfacing
their unreachable region. Any sufficiently capable softmax-based
LLM will produce hallucinations on inputs that fall outside
its training distribution. The hallucination rate can be
reduced by training-distribution coverage and by behavioural
overlays, but cannot be reduced to zero without an architectural
change.

**Hallucination is not solvable by scaling.** Larger models on
larger training distributions produce fewer hallucinations on
the in-distribution regime and **more confident** hallucinations
on the out-of-distribution regime. The visibility of the shadow
null gets worse with scale, not better, in the absence of
architectural change.

**Hallucination is not solvable by behavioural alignment alone.**
RLHF, Constitutional AI, and DPO reduce hallucination rate on
in-distribution behaviour. They cannot reduce hallucination
rate on out-of-distribution behaviour because the
out-of-distribution regime is precisely the regime where the
alignment training signal is absent. This is the structural
critique the safety thread (§1a.3) has been making since MIRI's
early specification-gaming work, applied to the specific case
of LLM hallucination.

Ch 2 will go through these claims in detail with the bmax
mathematics, the gradient-flow argument, and the training-curve
evidence from the five prototype models (Alpha, Beta, Charlie,
Charlie-twin, Delta) that completed 168 epochs zero-NaN under
the truth-pulse protocol.

For now: the shadow has been there since 1980. The visibility
has dropped at every generation since. The catastrophe lives in
the gap. Ch 2 names the specific failure mode that fills the
gap in 2024.

---

## Falsifiability statement

> **If the framework's shadow-null lineage claim is wrong**,
> the following would be true: there would exist a deployed AI
> system in the 1980-2024 window whose failure modes did not
> trace to a bounded selector with an unselected invisible
> region — i.e. a system that either (a) had no finite candidate
> set, or (b) had an architectural mechanism that surfaced its
> unselected region to the user by default, or (c) failed in
> ways that were not isomorphic to selecting from inside the
> reachable region while the right answer was outside it. The
> chapter has surveyed twelve generations of deployed system
> and four major research substrates and has not found such a
> system. If a reader knows of one, the structural claim of
> this chapter is falsified.
>
> Additionally: **if behavioural alignment without architectural
> change is sufficient to eliminate catastrophic hallucination
> in deployed LLMs**, the chapter's load-bearing claim is also
> falsified. The empirical test is a frontier model in 2025 or
> later that, trained with RLHF / Constitutional AI / DPO alone
> on a softmax architecture, produces no consequential
> hallucinations on out-of-distribution prompts across a stated
> threat model. As of writing no such model has been published.
> If one is, the chapter's argument requires revision.
>
> The framework's positive claim (that bmax is *one* such
> architectural fix) is independently testable: the five
> prototype models that completed 168 epochs zero-NaN under the
> truth-pulse protocol are the operational evidence at training
> scale. Fleet-scale evidence is sequenced in `docs/OPEN_THREADS.md`
> #17 and #18 and has not yet been collected.

---

## Sources

The chapter draws on several existing pieces of the BRT
framework and on the broader AI / AI-safety literature. The
internal references are listed first; the external citations
follow.

### Internal (BRT framework)

- `docs/GAME_AI_AS_BI_PRECURSOR.md` — the structural sketch
  this chapter is the long-form rendering of; filed
  2026-05-17
- `docs/THE_CONFIDENCE_CATASTROPHE.md` — the AI-safety thesis
  Book 2 develops
- `docs/BOUNDED_INTELLIGENCE_PAPER.md` — the structural BI
  claim with derived results
- `docs/ONE_RED_BALLOON_PAPER.md` — companion philosophy piece
- `gap188_bounded_softmax_orchestrator.py` — bmax mathematics
- `gap189_null_vertex_chain.py` — null vertex chain across
  dimensions
- `gap222_universal_null_vertex.py` — universal null vertex
  (32/32 PASS)
- `gap223_bounded_intelligence_field.py` — BI as field (41/41
  PASS)
- `gap_truth_loop.py` — canonical truth-loop spec
- `bmax_versions/bmax_v1_0_0.py` — the operational bmax
  implementation used in the five prototype training runs
- Chapter 1 (this book) — the bmax / softmax architectural
  case
- Chapter 2 (this book) — the hallucination failure mode this
  chapter sets up
- `books/book2/ch05a_the_silicon_patches.md` §5A.3 — the per-
  model script-clone discipline that emerged from the substrate
  drift the lineage produces
- `.claude/rules/symbolic-integrity.md` — the three-layer
  hedge discipline this chapter honours
- `.claude/rules/no-aggression.md` — the engagement-tone
  discipline (extension of mainstream AI history, not
  displacement)

### External (deployed lineage)

- Iwatani, Toru. *The Pac-Man story* (multiple post-release
  retrospectives, including the GDC 2011 talk transcript).
- Hart, P.E., Nilsson, N.J., Raphael, B. (1968). *A Formal
  Basis for the Heuristic Determination of Minimum Cost Paths*.
  IEEE Transactions on Systems Science and Cybernetics 4(2),
  100-107.
- Mononen, Mikko (2009 onwards). *Recast and Detour* navigation
  mesh libraries.
- Orkin, Jeff (2006). *Three States and a Plan: The A.I. of
  F.E.A.R.* Game Developers Conference 2006 paper.
- Bungie / 343 Industries. *Halo* AI design retrospectives
  (multiple GDC presentations).
- Creative Assembly (2014). *Alien: Isolation* AI development
  retrospectives (multiple post-release interviews including
  Gary Napper / Andy Bray on the xenomorph AI design).
- Vaswani, A., et al. (2017). *Attention Is All You Need*.
  NeurIPS 2017.

### External (research lineage)

- McCulloch, W. S., Pitts, W. (1943). *A Logical Calculus of
  the Ideas Immanent in Nervous Activity*. Bulletin of
  Mathematical Biophysics 5(4), 115-133.
- Turing, A. M. (1950). *Computing Machinery and Intelligence*.
  Mind 59(236), 433-460.
- Rosenblatt, F. (1958). *The Perceptron: A Probabilistic Model
  for Information Storage and Organization in the Brain*.
  Psychological Review 65(6), 386-408.
- Minsky, M., Papert, S. (1969). *Perceptrons: An Introduction
  to Computational Geometry*. MIT Press.
- Rumelhart, D. E., Hinton, G. E., Williams, R. J. (1986).
  *Learning Representations by Back-Propagating Errors*. Nature
  323(6088), 533-536.
- Cortes, C., Vapnik, V. (1995). *Support-Vector Networks*.
  Machine Learning 20(3), 273-297.
- Hinton, G. E., Salakhutdinov, R. R. (2006). *Reducing the
  Dimensionality of Data with Neural Networks*. Science
  313(5786), 504-507.
- Krizhevsky, A., Sutskever, I., Hinton, G. E. (2012). *ImageNet
  Classification with Deep Convolutional Neural Networks*.
  NeurIPS 2012.
- Goodfellow, I. J., Shlens, J., Szegedy, C. (2014). *Explaining
  and Harnessing Adversarial Examples*. ICLR 2015.
- Kaplan, J., et al. (2020). *Scaling Laws for Neural Language
  Models*. arXiv:2001.08361.
- Brown, T., et al. (2020). *Language Models are Few-Shot
  Learners*. NeurIPS 2020.
- Ouyang, L., et al. (2022). *Training language models to
  follow instructions with human feedback*. NeurIPS 2022.

### External (safety thread)

- Asimov, I. (1942 onwards). *I, Robot* short story collection;
  the Three Laws first appear in *Runaround*, Astounding
  Science Fiction, March 1942.
- Wiener, N. (1948). *Cybernetics: Or Control and Communication
  in the Animal and the Machine*. MIT Press.
- Wiener, N. (1950). *The Human Use of Human Beings*. Houghton
  Mifflin.
- Good, I. J. (1965). *Speculations Concerning the First
  Ultraintelligent Machine*. Advances in Computers 6, 31-88.
- Buchanan, B. G., Shortliffe, E. H. (eds.) (1984). *Rule-Based
  Expert Systems: The MYCIN Experiments of the Stanford
  Heuristic Programming Project*. Addison-Wesley.
- Yudkowsky, E., et al. (2006 onwards). LessWrong sequences,
  collected as *Rationality: From AI to Zombies* (2015).
- Bostrom, N. (2014). *Superintelligence: Paths, Dangers,
  Strategies*. Oxford University Press.
- Russell, S. (2019). *Human Compatible: Artificial Intelligence
  and the Problem of Control*. Viking.
- Christiano, P., et al. (2017). *Deep reinforcement learning
  from human preferences*. NeurIPS 2017.
- Hubinger, E., et al. (2019). *Risks from Learned Optimization
  in Advanced Machine Learning Systems*. arXiv:1906.01820.
- Krakovna, V., et al. (2020). *Specification gaming: the flip
  side of AI ingenuity*. DeepMind blog post.
- Bai, Y., et al. (2022). *Constitutional AI: Harmlessness from
  AI Feedback*. arXiv:2212.08073.
- Rafailov, R., et al. (2023). *Direct Preference Optimization:
  Your Language Model is Secretly a Reward Model*.
  arXiv:2305.18290.

The chapter's structural claim that all three threads describe
the same shadow-null phenomenon is the author's synthesis; the
individual works cited above are responsible only for the
specific claims they directly support.

---
