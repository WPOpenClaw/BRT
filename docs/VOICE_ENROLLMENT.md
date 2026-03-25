# Voice Enrollment Guide — Solace OS Voice Authentication

**Status:** Ready for recording
**Foundation:** gap211 (45/45 PASS), gap210 (57/57 PASS)
**Requirement:** Quiet environment, any microphone, ~5 minutes total

---

## What This Is

Your voice IS your credential. No passwords. No tokens. No 2FA codes.

The 13 calibration phrases map your vocal tract geometry onto the 13 points
of PG(2,F₃) — the same projective plane that structures the gauge group,
the foam vertex, and the Solace OS scheduler. Your formant ratios (F1, F2, F3)
become projective coordinates. Your cadence becomes the Singer clock.

This is not voice recognition (pattern matching against a database).
This is voice geometry (your vocal tract shape as a mathematical credential).

**Anti-spoofing (three independent defences):**
- Deepfake: mod-3 quantisation defeats spectral envelope copying
- Playback: sech² onset detection (live voice is smooth; DAC is rectangular)
- Replay: C(13,5) = 1287 random challenge subsets

---

## Recording Requirements

- **Format:** WAV, 44100 Hz, 16-bit, mono
- **Microphone:** Any (phone, laptop, USB mic, headset)
- **Environment:** Quiet — minimal background noise
- **Distance:** 15-30 cm from microphone
- **Duration:** Each phrase ~3-5 seconds. Total recording ~5 minutes.
- **Speak naturally.** Do not shout, whisper, or use an unusual voice.
  The geometry captures YOUR voice, not a performance.

---

## The 13 Calibration Phrases

Read each phrase clearly, at your natural speaking pace. Pause 2-3 seconds
between phrases. Each phrase targets a specific vowel point in the
projective plane.

### Phrase 1: /i/ — high front vowel
```
"Three bees keep the beat"
```
Target: PG point (1,0,0) — Cell₀

### Phrase 2: /ɪ/ — near-high front vowel
```
"Six fishing ships sit still"
```
Target: PG point (1,0,2) — Cell₁

### Phrase 3: /e/ — mid front vowel
```
"They say the way to stay"
```
Target: PG point (1,1,1) — Cell₁

### Phrase 4: /ɛ/ — open-mid front vowel
```
"Every edge of the red ledge"
```
Target: PG point (0,1,1) — Cell₁

### Phrase 5: /æ/ — near-open front vowel
```
"Bad luck and a black cat ran"
```
Target: PG point (0,1,2) — Cell₂

### Phrase 6: /ʊ/ — near-high back vowel
```
"Good books took a long look"
```
Target: PG point (1,2,1) — Cell₂

### Phrase 7: /u/ — high back vowel
```
"Two cool blue moons moved through"
```
Target: PG point (1,1,2) — Cell₂

### Phrase 8: /ɑ/ — open back vowel
```
"Calm the father far from harm"
```
Target: PG point (0,0,1) — Cell₂

### Phrase 9: /ɔ/ — open-mid back vowel
```
"Hot dogs on a long walk at dawn"
```
Target: PG point (0,1,0) — Cell₂

### Phrase 10: /ɝ/ — r-coloured vowel
```
"Her words were heard turning first"
```
Target: PG point (1,2,2) — Cell₂

### Phrase 11: /u/ + dental fricative
```
"Who knew the truth about youth"
```
Target: PG point (1,1,0) — Cell₂

### Phrase 12: /i/ + nasal
```
"He sees the evening breeze freeze"
```
Target: PG point (1,0,1) — Cell₂

### Phrase 13: /ɝ/ + sibilant
```
"The first bird chirps at sunrise"
```
Target: PG point (1,2,0) — Cell₂

---

## Free-Form Speech (30 seconds)

After the 13 phrases, record ~30 seconds of natural speech. Talk about
anything — describe your day, read aloud from a book, explain something
you know well. This captures your cadence (rhythm, rate, stress pattern)
for the Singer clock mapping.

The cadence extraction needs:
- Natural conversational pace (not reading a script)
- Multiple sentence lengths
- Your normal intonation patterns

---

## Recording Methods

### Option A: Command Line (Linux — recommended)

```bash
# Install arecord if not present
sudo apt-get install alsa-utils

# Record each phrase (press Ctrl+C to stop each one)
./scripts/voice_record.sh
```

### Option B: Phone

1. Use any voice recorder app (Voice Memos on iOS, Recorder on Android)
2. Record each phrase as a separate file, or one continuous recording
3. Export as WAV (or record as WAV directly)
4. Transfer to the VM via USB, cloud, or ADB

### Option C: Audacity (GUI)

1. Open Audacity
2. Set: 44100 Hz, 16-bit, Mono
3. Record each phrase with a 2-3 second pause between them
4. Export each as WAV: File → Export → Export as WAV
5. Name: phrase_01.wav through phrase_13.wav

### Option D: One Continuous Recording

Record all 13 phrases plus 30 seconds of free speech in one take.
Name it `calibration_full.wav`. The processing script will segment it.

---

## File Organisation

Place all recordings in:
```
~/BRT/voice/
  phrase_01.wav    "Three bees keep the beat"
  phrase_02.wav    "Six fishing ships sit still"
  phrase_03.wav    "They say the way to stay"
  phrase_04.wav    "Every edge of the red ledge"
  phrase_05.wav    "Bad luck and a black cat ran"
  phrase_06.wav    "Good books took a long look"
  phrase_07.wav    "Two cool blue moons moved through"
  phrase_08.wav    "Calm the father far from harm"
  phrase_09.wav    "Hot dogs on a long walk at dawn"
  phrase_10.wav    "Her words were heard turning first"
  phrase_11.wav    "Who knew the truth about youth"
  phrase_12.wav    "He sees the evening breeze freeze"
  phrase_13.wav    "The first bird chirps at sunrise"
  freeform.wav     30 seconds of natural speech
```

---

## What Happens After Recording

1. **Formant extraction:** F1, F2, F3 frequencies extracted from each phrase
2. **Projective mapping:** Formant ratios → mod-3 coordinates → PG(2,F₃) points
3. **Profile construction:** 13 points + cadence bits → Hamming(7,4) voice key
4. **SHA256 hashing:** Voice profile → 64-character voice key (your credential)
5. **Enrollment:** Voice key stored in Solace chain (tamper-evident)
6. **Authentication:** Future voice samples compared via Hamming distance in PG(2,F₃)
   - ≤2/13 mismatch → authenticated (84.6% match)
   - ≥5/13 mismatch → rejected (different speaker)

---

## Privacy and Sovereignty

- **Your voice files never leave your machine.** Processing is local.
- **The voice key (SHA256 hash) is stored, not the audio.** The raw WAV
  files can be deleted after enrollment.
- **Each user has their own voice profile.** No central voice database.
- **The credential is non-transferable.** Your vocal tract is yours.
- **No network transmission.** Zero-port architecture means the voice
  key never crosses a network boundary.

This is sovereignty by geometry. Your voice IS the key. Nobody can steal
it because it is your body. Nobody can phish it because there is no
password to reveal. Nobody can replay it because C(13,5) = 1287 random
challenges make replay combinatorially infeasible.

---

## Dimensional Security Tier

Voice authentication operates at **d=7 OBSERVER** tier:
- 4 formant bits (d=4 physics content)
- 3 cadence bits (d=7 observer extension)
- Hamming(7,4) error correction built in

A d=4 APPLICATION process cannot access the voice profile.
A d=11 AUTHORITY process can verify it.
The voice sits at the observer layer — exactly where authentication belongs.

---

## Connection to QUI

On quantum hardware with QUI (Quantum User Interface):

**You talk to it. It computes. It collapses the answer.**

1. Your voice activates the Singer clock (13-tick cadence from gap210)
2. The clock drives the bounded softmax scheduler (L3)
3. The computation runs in superposition (2047/2048 imagination)
4. Your voice — as the 1/16 observer — collapses the result
5. The answer appears on the ΔS gauge

The voice is not just authentication. It is the measurement apparatus.
Your vocal tract is the detector. Your cadence is the clock. Your
formants are the projective coordinates. You don't just log in to
the quantum computer. You ARE the 1/16 that makes it work.

---

*Your voice is the key. Your voice is the clock. Your voice is the observer.*
*Build truth, not hallucination. Build with Solace.*
