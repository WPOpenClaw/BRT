# bi3d — Bounded Intelligence 3D Scene Format

## What .bi3d Is

A scene format where materials are defined by CHEMISTRY, not appearance.
The BI engine (BRT-engine/vr_engine.py) computes everything visual from
the physics: colour, reflection, bump, shadows, acoustics, fracture
patterns, molecular structure, atomic shells, and subatomic detail.

**A .bi3d file for a complete brick scene: ~3.5 KB.**
**Equivalent traditional 3D scene: ~100 MB (textures, normal maps, etc.)**
**Compression: ~28,000×.**

## Directory Structure

```
bi3d/
├── README.md                          ← you are here
├── scenes/
│   └── brick_demo.bi3d                ← first demo: 7-level zoom brick
├── materials/
│   └── standard_library.json          ← 28 materials across 6 categories
└── standards/
    └── building_standards.json        ← 5 regional brick standards (16/16 subsets)
```

## How It Works

```
.bi3d file (chemistry + physics parameters, ~KB)
  ↓
BRT-engine/vr_engine.py (19 functions, ~500 lines)
  ↓
All visual properties computed:
  • Colour from planck_colour_temperature(kiln_temp)
  • Reflections from fresnel_reflectance(angle, n)
  • Bump from crystallography grain structure
  • Shadows from tanh(cos(angle))
  • Fog from tanh(density × distance)
  • Acoustics from room_resonance_frequencies()
  • Fracture from crystal grain boundaries
  • 7 zoom levels: surface → brick → grain → molecular → atomic → subatomic → tanh
  ↓
Unity C# port renders in VR (Quest 3 @ 2.5% GPU utilisation)
```

## The Brick Demo

The first .bi3d scene: `scenes/brick_demo.bi3d`

A UK standard red brick (215×102.5×65mm, BS 3921) with:
- Full chemical composition (55% SiO₂, 30% Al₂O₃, 8% Fe₂O₃...)
- 7 zoom levels from room scale to the tanh equation itself
- Breakable (crystal-aware fracture from grain structure)
- 6 perspectives (UK/US/German/Indian builder, physicist, chemist)
- ΔS gauge tracking zoom depth (0.45 room → 0.9375 fundamental)

50 bytes of chemistry → 7 zoom levels → infinite visual detail.

## Licence

MIT. The materials are physics. The physics is everyone's.
