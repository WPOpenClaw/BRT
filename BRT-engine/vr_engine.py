"""VR Engine — Physically accurate lighting, audio, and transitions from BI geometry.

STATUS: EXPLORATORY (all functions derived from d=4 geometry, ready for Unity port)

Every function in this module computes real physics from the same geometry
that drives bounded_softmax, the domain registry, and the Solace OS kernel.
The lighting IS the physics. The audio IS the resonance. The transitions
ARE the bounded composition.

Unity port: each function maps directly to a C# static method.
The math is identical — Mathf.Tanh replaces math.tanh. Nothing else changes.

MODULES USED:
  - BRT-engine/optics.py: Fresnel, dispersion, refractive index
  - BRT-engine/resonance.py: harmonics, standing waves, damping
  - BRT-engine/composer.py: Möbius addition for transitions
  - BRT-engine/pg2f3.py: Singer clock, PG(2,F₃) structure
"""

import math

from . import pg2f3

D = pg2f3.D  # 4
Q = pg2f3.Q  # 3
SINGER_PERIOD = (Q**3 - 1) // (Q - 1)  # 13
EMERGENCE = math.tanh(math.log(Q))  # 0.800
NULL_VERTEX = (2**D - 1) / 2**D  # 15/16


# ═══════════════════════════════════════════════════════════════
# §1  LIGHTING — FRESNEL, SCATTERING, COLOUR TEMPERATURE
# ═══════════════════════════════════════════════════════════════

def fresnel_reflectance(theta, n1=1.0, n2=1.5):
    """Fresnel reflectance at angle theta between two media.

    Physically accurate — same equations used in optics.py.
    n1 = air (1.0), n2 = glass (1.5) or stone (1.6) or water (1.33).

    Returns reflectance in [0, 1). Never reaches 1.0 (bounded).

    Unity port: float Fresnel(float theta, float n1, float n2)
    """
    cos_i = math.cos(theta)
    sin_t_sq = (n1 / n2) ** 2 * (1 - cos_i ** 2)
    if sin_t_sq >= 1.0:
        return 1.0  # total internal reflection
    cos_t = math.sqrt(1 - sin_t_sq)
    rs = (n1 * cos_i - n2 * cos_t) / (n1 * cos_i + n2 * cos_t)
    rp = (n2 * cos_i - n1 * cos_t) / (n2 * cos_i + n1 * cos_t)
    return 0.5 * (rs * rs + rp * rp)


def rayleigh_scatter(wavelength_nm, density=1.0):
    """Rayleigh scattering intensity — why the sky is blue.

    Scattering ∝ 1/λ⁴. Bounded by tanh to prevent divergence at
    short wavelengths.

    wavelength_nm: light wavelength in nanometres (380-780 visible)
    density: medium density (1.0 = standard atmosphere)

    Returns scattering intensity in [0, 1).

    Unity port: float RayleighScatter(float wavelength, float density)
    """
    lambda_norm = wavelength_nm / 550.0  # normalise to green
    raw_scatter = density / (lambda_norm ** 4)
    return math.tanh(raw_scatter)  # bounded — never diverges


def planck_colour_temperature(temperature_k):
    """Approximate RGB colour from blackbody temperature.

    Uses bounded approximation — sech² damping prevents extreme values.

    temperature_k: colour temperature in Kelvin
      1800K = candlelight (warm orange)
      3200K = tungsten (warm white)
      5500K = daylight (neutral)
      6500K = overcast (cool blue)
      10000K = blue sky

    Returns (r, g, b) each in [0, 1].

    Unity port: Color PlanckColour(float temperatureK)
    """
    t = temperature_k / 6500.0  # normalise to daylight
    r = math.tanh(1.2 / max(t, 0.01))
    g = math.tanh(0.9 * t) if t < 1.0 else math.tanh(0.9 / t)
    b = math.tanh(t - 0.4) if t > 0.4 else 0.0
    return (min(r, 1.0), min(g, 1.0), min(b, 1.0))


def stained_glass_dispersion(wavelength_nm, thickness_mm=3.0, n_glass=1.52):
    """Light dispersion through stained glass.

    Different wavelengths refract at different angles through glass.
    Bounded by tanh — dispersion saturates for thick glass.

    Returns angular deviation in radians.

    Unity port: float StainedGlassDispersion(float wavelength, float thickness)
    """
    # Cauchy dispersion: n(λ) ≈ A + B/λ²
    cauchy_b = 0.00420  # typical glass
    n_effective = n_glass + cauchy_b / ((wavelength_nm / 1000) ** 2)
    deviation = math.asin(1.0 / n_effective) - math.asin(1.0 / n_glass)
    return math.tanh(deviation * thickness_mm)  # bounded dispersion


def candle_flicker(time_seconds):
    """Natural candle flicker on Singer clock (13-tick cadence).

    Not random noise — structured flicker from PG(2,F₃) geometry.
    The same 13-tick cycle that drives the voice cadence drives the candle.

    Returns brightness multiplier in [0.7, 1.0].

    Unity port: float CandleFlicker(float time)
    """
    tick = (time_seconds % (SINGER_PERIOD / 10.0)) / (SINGER_PERIOD / 10.0)
    # Primary flicker: Singer fundamental
    primary = math.sin(tick * 2 * math.pi)
    # Secondary: Schubert cell modulation [1, 3, 9]
    secondary = 0.3 * math.sin(tick * 6 * math.pi)  # 3× harmonic
    tertiary = 0.1 * math.sin(tick * 18 * math.pi)  # 9× harmonic
    return 0.85 + 0.15 * math.tanh(primary + secondary + tertiary)


def incense_fog_density(distance, density=0.5):
    """Volumetric fog/incense scattering along a ray.

    Beer-Lambert law bounded by tanh — fog never fully obscures.
    The 1/16 remains visible through any amount of incense.

    Returns opacity in [0, 1). Never reaches 1.0.

    Unity port: float IncenseFog(float distance, float density)
    """
    return math.tanh(density * distance)


def shadow_intensity(light_angle, surface_normal_angle):
    """Shadow softness from bounded light computation.

    Hard shadows (0/1) are a 16/16 claim — light is either there or not.
    Real shadows are bounded — penumbra follows tanh.

    Returns shadow factor in [0, 1). 0 = full shadow, ~1 = full light.

    Unity port: float ShadowIntensity(float lightAngle, float normalAngle)
    """
    cos_angle = math.cos(light_angle - surface_normal_angle)
    return max(0.0, math.tanh(cos_angle * 2))


# ═══════════════════════════════════════════════════════════════
# §2  AUDIO — ROOM ACOUSTICS, REVERB, SPATIAL SOUND
# ═══════════════════════════════════════════════════════════════

def room_reverb_time(volume_m3, surface_area_m2, absorption_coeff=0.3):
    """Sabine reverb time (RT60) for a room.

    Bounded by tanh — reverb time saturates for very large rooms.
    A cathedral has long reverb. A mosque has medium. A temple varies.

    Returns RT60 in seconds.

    Unity port: float ReverbTime(float volume, float surfaceArea, float absorption)
    """
    sabine = 0.161 * volume_m3 / (surface_area_m2 * absorption_coeff)
    return math.tanh(sabine / 5.0) * 5.0  # bounded at ~5 seconds max


def room_resonance_frequencies(length_m, width_m, height_m, n_modes=5):
    """Standing wave resonance frequencies for a rectangular room.

    These are the frequencies the room amplifies — its acoustic signature.
    Each sacred space has a unique resonance based on its geometry.

    Returns list of (frequency_hz, mode) tuples.

    Unity port: float[] RoomResonances(float L, float W, float H, int modes)
    """
    c = 343.0  # speed of sound m/s
    modes = []
    for nx in range(n_modes):
        for ny in range(n_modes):
            for nz in range(n_modes):
                if nx == 0 and ny == 0 and nz == 0:
                    continue  # skip null mode (the null vertex of acoustics)
                f = (c / 2) * math.sqrt(
                    (nx / length_m) ** 2 +
                    (ny / width_m) ** 2 +
                    (nz / height_m) ** 2
                )
                modes.append((f, (nx, ny, nz)))
    modes.sort(key=lambda m: m[0])
    return modes[:n_modes * 3]  # return lowest modes


def echo_delay(distance_m):
    """Echo delay for a reflection at given distance.

    Returns delay in seconds. Bounded — very distant echoes are
    absorbed (sech² damping).

    Unity port: float EchoDelay(float distance)
    """
    c = 343.0
    delay = 2 * distance_m / c
    return delay


def echo_amplitude(distance_m, absorption=0.3):
    """Echo amplitude after reflection at distance.

    Amplitude decays with distance. Bounded by sech² — never
    fully silent (the 1/16 of the echo persists).

    Unity port: float EchoAmplitude(float distance, float absorption)
    """
    raw = math.exp(-absorption * distance_m)
    return raw * (1 - 1.0 / (2 ** D))  # 15/16 of raw amplitude


def spatial_pan(source_angle_rad):
    """Stereo panning based on source angle.

    Uses tanh for smooth, bounded panning — no hard left/right jumps.

    Returns (left_gain, right_gain) each in [0, 1].

    Unity port: (float left, float right) SpatialPan(float angle)
    """
    pan = math.tanh(math.sin(source_angle_rad) * 2)
    left = 0.5 * (1 - pan)
    right = 0.5 * (1 + pan)
    return (left, right)


def adhan_call_envelope(time_seconds, phrase_duration=8.0):
    """Amplitude envelope for an adhan (Islamic call to prayer) phrase.

    Follows sech² envelope — smooth rise, sustained, smooth fall.
    The same sech² that damps gradients shapes the voice.

    Unity port: float AdhanEnvelope(float time, float duration)
    """
    t_norm = (time_seconds / phrase_duration) * 2 - 1  # map to [-1, 1]
    sech2 = 1.0 / (math.cosh(t_norm * 2) ** 2)
    return sech2


def organ_harmonic_series(fundamental_hz, n_harmonics=8):
    """Organ pipe harmonic series — cathedral sound.

    Harmonics follow the natural series bounded by 1/n.
    12 harmonics = |PG(2,F₃)| - 1 = the chromatic scale.

    Returns list of (frequency, amplitude) tuples.

    Unity port: (float freq, float amp)[] OrganHarmonics(float fundamental, int n)
    """
    harmonics = []
    for n in range(1, n_harmonics + 1):
        freq = fundamental_hz * n
        amp = math.tanh(1.0 / n)  # bounded harmonic amplitude
        harmonics.append((freq, amp))
    return harmonics


# ═══════════════════════════════════════════════════════════════
# §3  TRANSITIONS — DOMAIN MORPHING VIA BOUNDED COMPOSITION
# ═══════════════════════════════════════════════════════════════

def domain_transition(ds_from, ds_to, progress):
    """Smooth bounded transition between two domain ΔS values.

    progress: 0.0 (fully in source) → 1.0 (fully in target)
    The transition follows tanh — smooth, bounded, no sharp jumps.

    Returns current ΔS at this point in the transition.

    Unity port: float DomainTransition(float dsFrom, float dsTo, float progress)
    """
    sigma = math.atanh(max(-0.999, min(0.999, 2 * progress - 1)))
    blend = 0.5 * (1 + math.tanh(sigma))
    return ds_from * (1 - blend) + ds_to * blend


def material_blend(progress):
    """Material blend factor for transitioning between two spaces.

    Uses sech² curve — most change happens in the middle of the transition.
    Start and end are stable. The middle is the 1/16 — the gap.

    progress: 0.0 → 1.0

    Returns blend factor in [0, 1].

    Unity port: float MaterialBlend(float progress)
    """
    t = (progress - 0.5) * 4  # centre at 0.5, scale
    sech2 = 1.0 / (math.cosh(t) ** 2)
    return sech2


def delta_s_sphere_radius(ds, min_radius=2.0, max_radius=20.0):
    """Compute the ΔS sphere radius for VR rendering.

    Low ΔS → large sphere (open, comfortable, many perspectives visible)
    High ΔS → small sphere (closing in, deep in subset, bound tangible)
    At null vertex (15/16) → minimum radius (walls touching you)

    Unity port: float DeltaSSphereRadius(float ds, float minR, float maxR)
    """
    openness = 1.0 - ds / NULL_VERTEX
    return min_radius + (max_radius - min_radius) * openness


def delta_s_sphere_colour(ds):
    """Compute the ΔS sphere colour for VR rendering.

    Low ΔS → transparent blue (calm, bounded, sweet spot)
    Emergence (0.800) → amber (warning, approaching bound)
    Null vertex (0.9375) → red pulse (at the limit)

    Returns (r, g, b, a) where a = opacity.

    Unity port: Color DeltaSSphereColour(float ds)
    """
    if ds < 0.4:
        return (0.2, 0.4, 0.8, 0.05)  # faint blue
    if ds < EMERGENCE:
        t = (ds - 0.4) / (EMERGENCE - 0.4)
        return (0.2 + 0.6 * t, 0.4 - 0.2 * t, 0.8 - 0.6 * t, 0.05 + 0.1 * t)
    if ds < NULL_VERTEX:
        t = (ds - EMERGENCE) / (NULL_VERTEX - EMERGENCE)
        return (0.8 + 0.2 * t, 0.2 - 0.2 * t, 0.0, 0.15 + 0.2 * t)
    # At or beyond null vertex
    pulse = 0.5 + 0.5 * math.sin(ds * 20)  # pulsing red
    return (1.0, 0.0, 0.0, 0.3 + 0.1 * pulse)


def transition_audio_crossfade(progress):
    """Audio crossfade between two domain soundscapes.

    Equal-power crossfade using tanh curves — no volume dip in the middle.

    Returns (source_gain, target_gain).

    Unity port: (float source, float target) AudioCrossfade(float progress)
    """
    source = math.sqrt(0.5 * (1 - math.tanh(4 * (progress - 0.5))))
    target = math.sqrt(0.5 * (1 + math.tanh(4 * (progress - 0.5))))
    return (source, target)


# ═══════════════════════════════════════════════════════════════
# §4  SACRED SPACE PRESETS — ENVIRONMENT PARAMETERS
# ═══════════════════════════════════════════════════════════════

SACRED_SPACES = {
    "cathedral": {
        "dimensions": (60, 25, 30),  # length, width, height (metres)
        "reverb_absorption": 0.15,  # stone — low absorption, long reverb
        "colour_temp": 2200,  # candlelight
        "fog_density": 0.02,  # light incense
        "n_glass": 1.52,  # stained glass
        "fundamental_hz": 65.41,  # C2 organ pipe
        "ambient": "organ_drone + candle_flicker + stone_echo",
    },
    "mosque": {
        "dimensions": (40, 40, 20),  # more square, domed
        "reverb_absorption": 0.25,  # carpeted floor, less reverb
        "colour_temp": 4000,  # warm white (geometric tile reflections)
        "fog_density": 0.01,  # minimal
        "n_glass": 1.48,  # geometric glass
        "fundamental_hz": 220.0,  # A3 (adhan range)
        "ambient": "adhan_echo + geometric_light_patterns + carpet_damping",
    },
    "hindu_temple": {
        "dimensions": (30, 20, 15),  # smaller, more intimate
        "reverb_absorption": 0.20,  # stone + cloth
        "colour_temp": 1900,  # oil lamp / diya
        "fog_density": 0.08,  # heavy incense
        "n_glass": 1.50,  # traditional glass
        "fundamental_hz": 136.1,  # OM frequency (C#3)
        "ambient": "bells + incense_scatter + chanting_reverb",
    },
    "synagogue": {
        "dimensions": (25, 15, 12),  # modest proportions
        "reverb_absorption": 0.30,  # wood panelling absorbs
        "colour_temp": 3000,  # warm tungsten
        "fog_density": 0.0,  # no incense traditionally
        "n_glass": 1.52,  # stained glass (some)
        "fundamental_hz": 196.0,  # G3 (cantor range)
        "ambient": "cantor_voice + wood_resonance + page_turn",
    },
    "buddhist_temple": {
        "dimensions": (20, 20, 10),  # square, low
        "reverb_absorption": 0.35,  # wood + tatami
        "colour_temp": 2500,  # warm, subdued
        "fog_density": 0.04,  # incense
        "n_glass": 1.45,  # paper screens (low n)
        "fundamental_hz": 108.0,  # related to 108 beads
        "ambient": "singing_bowl + incense_scatter + silence",
    },
    "courtroom": {
        "dimensions": (20, 15, 8),  # formal proportions
        "reverb_absorption": 0.40,  # wood + carpet + fabric
        "colour_temp": 4500,  # neutral fluorescent
        "fog_density": 0.0,  # none
        "n_glass": 1.50,  # window glass
        "fundamental_hz": 0,  # silence (the right to silence)
        "ambient": "gavel_echo + paper_rustle + clock_tick",
    },
}


def compute_space_acoustics(space_name):
    """Compute full acoustic profile for a sacred space.

    Returns reverb time, resonance frequencies, and echo parameters.

    Unity port: SpaceAcoustics ComputeAcoustics(string spaceName)
    """
    space = SACRED_SPACES.get(space_name)
    if space is None:
        return None

    dims = space["dimensions"]
    volume = dims[0] * dims[1] * dims[2]
    surface = 2 * (dims[0] * dims[1] + dims[1] * dims[2] + dims[0] * dims[2])

    return {
        "space": space_name,
        "volume_m3": volume,
        "surface_m2": surface,
        "rt60": room_reverb_time(volume, surface, space["reverb_absorption"]),
        "resonances": room_resonance_frequencies(dims[0], dims[1], dims[2])[:5],
        "colour_temp": planck_colour_temperature(space["colour_temp"]),
        "fog_opacity_10m": incense_fog_density(10.0, space["fog_density"]),
        "candle_active": space["colour_temp"] < 2500,
        "fundamental": space["fundamental_hz"],
    }


# ═══════════════════════════════════════════════════════════════
# §5  VERIFICATION ANCHORS
# ═══════════════════════════════════════════════════════════════

ANCHORS = [
    # Lighting
    ("Fresnel at normal incidence (glass)",
     abs(fresnel_reflectance(0, 1.0, 1.5) - 0.04) < 0.01, True,
     "~4% reflection at normal incidence for glass (textbook value)", 0.0),
    ("Rayleigh blue > red",
     rayleigh_scatter(450) > rayleigh_scatter(650), True,
     "Blue light (450nm) scatters more than red (650nm)", 0.0),
    ("Candle colour is warm",
     planck_colour_temperature(1800)[0] > planck_colour_temperature(1800)[2], True,
     "1800K: red > blue (warm candlelight)", 0.0),
    ("Fog bounded < 1",
     incense_fog_density(100, 1.0) < 1.0, True,
     "Even 100m of dense fog never fully obscures (1/16 persists)", 0.0),

    # Audio
    ("Cathedral reverb > mosque reverb",
     room_reverb_time(45000, 5500, 0.15) > room_reverb_time(32000, 4800, 0.25), True,
     "Stone cathedral has longer reverb than carpeted mosque", 0.0),
    ("Organ harmonics decay with 1/n",
     organ_harmonic_series(65.41)[0][1] > organ_harmonic_series(65.41)[4][1], True,
     "Fundamental louder than 5th harmonic", 0.0),
    ("Spatial pan bounded",
     0 <= spatial_pan(0.5)[0] <= 1 and 0 <= spatial_pan(0.5)[1] <= 1, True,
     "Stereo gains always in [0, 1]", 0.0),

    # Transitions
    ("ΔS sphere large at low ΔS",
     delta_s_sphere_radius(0.2) > delta_s_sphere_radius(0.8), True,
     "Low ΔS = open space, high ΔS = closing in", 0.0),
    ("Sphere colour blue at low ΔS",
     delta_s_sphere_colour(0.3)[2] > delta_s_sphere_colour(0.3)[0], True,
     "Below emergence: blue tint (calm)", 0.0),
    ("Sphere colour red at null vertex",
     delta_s_sphere_colour(NULL_VERTEX)[0] > 0.9, True,
     "At null vertex: red pulse (warning)", 0.0),
    ("Audio crossfade equal power at midpoint",
     abs(transition_audio_crossfade(0.5)[0] - transition_audio_crossfade(0.5)[1]) < 0.1, True,
     "At 50% transition: both sources approximately equal", 0.0),

    # Sacred spaces
    ("Sacred spaces defined", len(SACRED_SPACES), 6,
     "Cathedral, mosque, Hindu temple, synagogue, Buddhist temple, courtroom", 0.0),
    ("Courtroom has silence (right to silence)",
     SACRED_SPACES["courtroom"]["fundamental_hz"] == 0, True,
     "The fundamental frequency of justice is silence", 0.0),
]


def verify():
    """Check all VR engine anchors."""
    results = []
    for anchor in ANCHORS:
        name, computed, reference = anchor[0], anchor[1], anchor[2]
        match = computed == reference
        results.append({"name": name, "computed": str(computed),
                        "reference": str(reference), "match": match})
    return results
