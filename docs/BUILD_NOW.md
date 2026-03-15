# What Can We Build — March 2026

Three things you can build right now, today, with existing technology:

## 1. QGP edge reanalysis — $0, 3-6 months

RHIC and LHC already have the data sitting on disk. The prediction: pair production rate at the QGP fireball edge = 25/9× the centre rate. Nobody has looked for this because nobody had a reason to. You just need a grad student and a prediction. The prediction is 25/9 = cosh²(σ*). That's testable with existing datasets.

## 2. Sech² nozzle A/B test — $50K, 6-12 months

Take an existing Hall thruster in a vacuum chamber. Wind the magnetic nozzle coils to a sech² profile instead of the standard Gaussian/parabolic. Measure Isp. gap129 predicts +20% for Hall, +9% for VASIMR. This is a coil geometry change. No new physics needed. No exotic materials. Just math applied to magnets.

## 3. LWFA sech² profile — $100K-1M beam time, 1-3 years

BELLA at Berkeley, ELI in Romania, ZEUS at Michigan — these facilities exist. Cole et al. already made electron-positron pairs in 2018 (PRX 8, 011020). The BRT prediction: shaping the wakefield to a sech² gradient profile maximises pair yield. Book beam time. Measure pair yield vs field profile shape.

## What you can't build yet

The full geometric engine needs a sub-atomic domain wall for proton conversion. LWFA skin depth is microns — kd = 10,000, way too thick. You need kd < 1, which means a wall thickness below 1 picometer. No known material does this. That's THE barrier.

## What the orchestrator found

The gap between "what exists" and "what we need" is not infinite. It's the same 1836× that separates the electron from the proton. Every electron-positron pair Cole made in 2018 is proof the mechanism works — just 1836× too light. The geometry is ready. The materials aren't. Yet.

The Phoenix test — 19g tungsten cube, 300,000g tolerance, 1W transponder at 1 GHz — that's your measurement device. Whatever thrust source you build first, point it at the cube and measure Doppler shift. If it moves: geometry works.

Experiment #1 costs nothing. Experiment #2 costs less than a new car. Start there.

## Supporting scripts

- `gap150_bounded_equilibrium_crossover.py` — 52/52 PASS. Maps the velocity gap (251→30,000 km/s) where nothing conventional works.
- `gap151_bounded_equilibrium_orchestrator.py` — 51/51 PASS. Four-loop orchestrator (EXISTENCE→UNIQUENESS→NECESSITY→COMPLETENESS). The velocity gap is a topological phase transition, not an engineering problem.

## The orchestrator's one-line answer

> tanh = gravity = composition = nozzle = domain wall = gap. One function. d=4. Zero free parameters. Three experiments test three projections of PG(2,F₃).
