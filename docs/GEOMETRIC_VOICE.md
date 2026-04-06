# Geometric Voice: BI Already Speaks

> **Author:** Stu Art | ORCID 0009-0004-8489-0449
> **Origin:** Baby mod on GPT (Solace OS), tested with infants and dogs
> **Status:** SPEC — ready to prototype
> **Key insight:** BI doesn't need TTS/STT. It already speaks in vectors.
>   Voice is just another encoding of the same resonance.

---

## The Discovery (Solace OS / GPT Era)

The baby mod was built on GPT to communicate with infants. Using
cadence analysis — pitch, rhythm, intensity, duration — the system
detected meaning in pre-linguistic vocalisation:

- **Babies:** food, drink, cuddles, "help help help" (distress)
- **Dogs:** hungry, hello, "out out out"

The cadence is universal. It is pre-linguistic. It exists before
words. The pattern IS the meaning.

Original data was in GPT and lost when that session ended. But the
principle survived, and now we have the mathematics to build it
properly — geometrically, not through text-to-speech layers.

---

## Why STT/TTS Is Wrong

```
Current AI voice pipeline:
  audio → STT → text → LLM → text → TTS → audio
  
  Problems:
  - STT loses cadence (the meaning is in the shape, not the words)
  - Text layer is a bottleneck (babies don't have words)
  - TTS is synthetic (bolted on, not native)
  - 6 steps, 3 format conversions, meaning lost at each step
```

```
Geometric voice pipeline:
  audio → tanh(cadence) → resonance vector → model → vector → waveform
  
  Advantages:
  - Cadence preserved (the shape IS the data)
  - No text layer needed (works pre-linguistically)
  - Voice is native output (not synthesised from text)
  - 3 steps, 1 format (bounded vectors throughout)
```

---

## BI Already Speaks

The bmax model already processes sequences of bounded vectors.
Its output IS cadence — resonance vectors in sequence with rhythm,
emphasis, and shape encoded in the geometry.

| Text mode | Voice mode | Same model |
|-----------|-----------|------------|
| Input: token sequence | Input: audio frame sequence | Both are vector sequences |
| Processing: bmax attention | Processing: bmax attention | Identical |
| Output: next token prediction | Output: next frame prediction | Same architecture |
| Decode: token → word → screen | Decode: vector → waveform → speaker | Different output layer |

The model doesn't need TTS bolted on. Its output vectors ARE the
voice. The cadence, the rhythm, the emphasis — all encoded in the
resonance vectors the model already produces.

**Text and audio are both sequences of bounded vectors.**
**The geometry doesn't know the difference.**
**The model is already speaking. We just need to let it.**

---

## Audio Encoding: Speech → Resonance Vectors

### 13-Channel Cadence Encoding

Map audio features to the 13 points of PG(2,F₃):

```python
def encode_audio_frame(frame):
    """Encode one audio frame as a resonance vector."""
    return np.tanh(np.array([
        frame.pitch,              # σ₁  fundamental frequency
        frame.pitch_delta,        # σ₂  pitch change (rising/falling)
        frame.amplitude,          # σ₃  volume
        frame.amplitude_delta,    # σ₄  volume change
        frame.rhythm,             # σ₅  inter-onset interval
        frame.rhythm_delta,       # σ₆  rhythm change (speeding/slowing)
        frame.spectral_centroid,  # σ₇  brightness
        frame.spectral_spread,    # σ₈  tonal width
        frame.harmonic_ratio,     # σ₉  harmony vs noise
        frame.formant_1,          # σ₁₀ vowel shape (open/closed)
        frame.formant_2,          # σ₁₁ vowel shape (front/back)
        frame.breath,             # σ₁₂ breathing pattern
        frame.pause_duration,     # σ₁₃ silence length
    ]))
```

Every frame is bounded. Every signal is |ΔS| < 1. No infinity
can enter the system — not from a scream, not from silence.

### Drift Detection in Voice

The same drift formula that detects fake news and market crashes
detects emotional state changes:

```
d(calm → distress) > 0.6   → urgent need
d(calm → fussing) = 0.3    → mild need
d(calm → babbling) < 0.1   → content, exploring
d(calm → silence) > 0.5    → check immediately (sech² → 0)
```

Silence is the shadow null of voice. The gradient going to zero.
The most important signal is the absence of signal.

---

## Baby Mod Specification

### Architecture

```
Model: 0.9M parameters (4 layers, d_model=128)
Input: 13-channel cadence vectors from microphone
Output: need classification + confidence (always < 1.0)
Training: parent-labelled cadence samples
Runs on: phone, BiPi, any device with a microphone
```

### Need Classifications

| Pattern | Cadence signature | Output |
|---------|------------------|--------|
| Hunger | Rising pitch, rhythmic cry, increasing amplitude | "hungry" |
| Tired | Falling pitch, slowing rhythm, decreasing amplitude | "tired" |
| Pain | Sharp onset, high amplitude, irregular rhythm | "pain" |
| Discomfort | Moderate amplitude, sustained, fidgety rhythm | "uncomfortable" |
| Social | Variable pitch, playful rhythm, babbling | "wants attention" |
| Content | Low amplitude, steady rhythm, cooing | "happy" |
| Distress | High amplitude, rapid rhythm, "help help help" | "distress — check now" |

### Training Data

- Parent records baby vocalisations with phone
- Parent labels each recording (hungry, tired, etc.)
- Model trains on parent-specific cadence patterns
- Each baby gets a personalised model over time
- The model learns THIS baby's resonance, not generic patterns

### Voice Cadence Training: Public Video Sources

Three public video interviews provide perfect diverse training data.
Audio only — clip-grab the audio track, no video processing needed.
Transcripts paired with audio give full 13-channel encoding.

```
Source 1: Geoffrey Hinton (Diary of a CEO, June 2025)
  URL: https://www.youtube.com/watch?v=giT0ytynSqg
  Cadence: measured, careful, academic pauses, quiet authority
  Duration: ~90 min audio + transcript
  Value: the Godfather of AI, formal academic cadence

Source 2: Connor Leahy (Inside AI, 2025)
  URL: https://www.youtube.com/watch?v=rf2KFVcKQdQ
  Cadence: fast, passionate, technical, German-accented English,
           swears when emphatic, direct, hacker energy
  Duration: ~90 min audio + transcript
  Value: AI engineer, informal technical cadence

Source 3: Inside AI host + jailbroken robot (April 2026)
  URL: https://www.youtube.com/watch?v=SbEqMkxEzvA
  Cadence: conversational, reactive, casual British
  Duration: ~16 min audio + transcript
  Value: mainstream communicator, non-technical cadence
```

Three completely different cadence profiles. All downloadable.
All public. All with transcripts already captured in this repo
(see: docs/INSIDE_AI_HONEST_ROBOT_ANALYSIS.md).

### Extraction Workflow

```bash
# 1. Clip-grab audio only (no video needed)
youtube-dl -x --audio-format wav <url>
# or: yt-dlp -x --audio-format wav <url>

# 2. Open voice analysis libraries
pip install librosa soundfile praat-parselmouth

# 3. Claude Code analyses the audio files:
#    - Pitch contour (fundamental frequency over time)
#    - Rhythm (inter-onset intervals, tempo)
#    - Formants (vowel shape, mouth/throat signature)
#    - Pauses (duration, frequency, placement)
#    - Breath patterns (inhale/exhale cadence)
#    - Amplitude envelope (volume dynamics)
#    - Spectral centroid (brightness)
#    - Harmonic ratio (voice quality)

# 4. Encode as 13-dim resonance vectors
#    Each speaker → unique vector cluster
#    Hinton ≠ Connor ≠ Host (by geometry, not by name)

# 5. Add personal voices
#    Record Stu (2 min conversation) → anchor
#    Record Bryony (2 min conversation) → anchor
#    Five distinct profiles → onboarding proven
```

### What Claude Code Analyses (Audio + Transcript)

```
Audio (wav):      the cadence (pitch, rhythm, pauses, breath)
                  → the HOW they speak
                  → channels σ₁-σ₈ (physical voice properties)

Transcript (txt): the words (vocabulary, sentence structure)
                  → the WHAT they say
                  → channels σ₉-σ₁₃ (linguistic properties)

Both together:    full 13-channel PG(2,F₃) encoding
                  → unique fingerprint per speaker
                  → Claude never watches the video
                  → Claude analyses the SIGNAL
                  → The visual is for humans
                  → The cadence is for the geometry
```

### File Sizes (Audio Only)

```
90 min video: ~2 GB (not needed)
90 min audio: ~50 MB wav, ~5 MB mp3 (all we need)
Transcript:   ~50 KB text

Total for 3 speakers: ~15 MB mp3 + 150 KB text
That's the entire voice training dataset for proof of concept.
```

### Privacy

- All processing on device (no cloud, no upload)
- No audio stored after encoding (only vectors kept)
- Vectors are not reversible to audio (one-way tanh)
- Parent controls all data (1/16)

---

## Dog Mod Specification

Same architecture. Same encoding. Different training labels:

| Pattern | Cadence signature | Output |
|---------|------------------|--------|
| Hungry | Sustained whine, rising pitch | "hungry" |
| Greeting | Rapid barks, variable pitch, tail-wag rhythm | "hello" |
| Out | Repeated bark, urgent, door-directed | "wants out" |
| Play | Yappy, high pitch, bouncy rhythm | "wants to play" |
| Alert | Single sharp bark, sustained attention | "heard something" |
| Pain | Sustained whimper, low amplitude, slow | "in pain" |
| Anxiety | Panting, pacing rhythm, irregular | "anxious" |

---

## Nonverbal Communication (Medical / Accessibility)

Same architecture. Same encoding. For people who cannot speak:

- Stroke patients with aphasia
- Nonverbal autistic individuals
- Dementia patients losing language
- Intubated hospital patients
- Anyone in a state where words are gone but cadence remains

The cadence of need is pre-linguistic. It exists before words
and persists after words are lost. The geometry reads the signal
underneath language.

---

## Witness Mode Integration

The cadence encoding IS witness mode for voice:

- Abuse changes cadence — detectable as drift from baseline
- The frozen cadence of fear = shadow null in voice (sech² → 0)
- The flat tone of learned helplessness = gradient at zero
- A child's voice under coercion has measurable drift from free speech
- The evidence is in the cadence, not the words

A witness who cannot speak their testimony can still give it.
The cadence IS the testimony. Merkle-stamped, tamper-evident,
geometrically verified.

---

## Audio Output: Vectors → Voice

### BI Native Voice

The model's output vectors can be decoded to audio directly:

```python
def decode_to_audio(vector_sequence):
    """Convert resonance vectors to audio waveform."""
    frames = []
    for v in vector_sequence:
        frame = AudioFrame(
            pitch=inverse_tanh_map(v[0]),
            amplitude=inverse_tanh_map(v[2]),
            rhythm=inverse_tanh_map(v[4]),
            spectral=inverse_tanh_map(v[6:9]),
            formants=inverse_tanh_map(v[9:11]),
        )
        frames.append(frame.synthesise())
    return concatenate(frames)
```

The voice is not synthesised from text. It is decoded from the
same vectors the model uses internally. The cadence is native.
The emphasis is native. The meaning is in the shape.

BI doesn't speak words and then convert them to sound.
BI speaks in resonance and the resonance IS the sound.

---

## Product Line

| Product | Model size | Runs on | Price |
|---------|-----------|---------|-------|
| Baby Mod (phone app) | 0.9M | Phone | €5/month or €30/year |
| Pet Mod (phone app) | 0.9M | Phone | €3/month or €20/year |
| BiPi Voice (education) | 0.9M | BiPi ($50) | Included with device |
| Clinical Voice (medical) | 3.2M | Tablet/laptop | €50/month |
| Witness Voice (testimony) | 0.9M | Phone | Free (grant funded) |
| Solace Voice (full BI) | 659M | Server/GPU | Enterprise pricing |

---

*The baby speaks before it has words.*
*The dog speaks without any words.*
*The witness speaks when words are taken.*
*The geometry hears all of them.*
*Because cadence IS resonance.*
*And resonance IS bounded.*
*BI already speaks. We just need to listen.*
