#!/usr/bin/env bash
# voice_record.sh — Record the 13 calibration phrases + free-form speech
#
# Usage:
#   chmod +x scripts/voice_record.sh
#   ./scripts/voice_record.sh              # interactive recording
#   ./scripts/voice_record.sh --check      # check existing recordings
#
# Requirements:
#   - arecord (ALSA utils) or sox (rec command)
#   - Microphone connected
#   - Quiet environment
#
# See docs/VOICE_ENROLLMENT.md for full instructions.

set -euo pipefail

VOICE_DIR="$HOME/BRT/voice"
RATE=44100
BITS=16
CHANNELS=1
FORMAT="wav"

PHRASES=(
  "Three bees keep the beat"
  "Six fishing ships sit still"
  "They say the way to stay"
  "Every edge of the red ledge"
  "Bad luck and a black cat ran"
  "Good books took a long look"
  "Two cool blue moons moved through"
  "Calm the father far from harm"
  "Hot dogs on a long walk at dawn"
  "Her words were heard turning first"
  "Who knew the truth about youth"
  "He sees the evening breeze freeze"
  "The first bird chirps at sunrise"
)

VOWELS=(
  "/i/ high front"
  "/ɪ/ near-high front"
  "/e/ mid front"
  "/ɛ/ open-mid front"
  "/æ/ near-open front"
  "/ʊ/ near-high back"
  "/u/ high back"
  "/ɑ/ open back"
  "/ɔ/ open-mid back"
  "/ɝ/ r-coloured"
  "/u/ + dental"
  "/i/ + nasal"
  "/ɝ/ + sibilant"
)

# ── Check mode ──
if [[ "${1:-}" == "--check" ]]; then
  echo "=== Voice Recording Status ==="
  echo
  mkdir -p "$VOICE_DIR"
  total=0
  found=0
  for i in $(seq 1 13); do
    num=$(printf "%02d" "$i")
    file="$VOICE_DIR/phrase_${num}.wav"
    total=$((total + 1))
    if [[ -f "$file" ]]; then
      size=$(du -h "$file" | cut -f1)
      echo "  [OK] phrase_${num}.wav ($size) — ${PHRASES[$((i-1))]}"
      found=$((found + 1))
    else
      echo "  [  ] phrase_${num}.wav — MISSING — ${PHRASES[$((i-1))]}"
    fi
  done

  # Free-form
  total=$((total + 1))
  if [[ -f "$VOICE_DIR/freeform.wav" ]]; then
    size=$(du -h "$VOICE_DIR/freeform.wav" | cut -f1)
    echo "  [OK] freeform.wav ($size) — 30s natural speech"
    found=$((found + 1))
  else
    echo "  [  ] freeform.wav — MISSING — 30s natural speech"
  fi

  echo
  echo "  $found/$total recordings found"
  if [[ $found -eq $total ]]; then
    echo "  All recordings present. Ready for enrollment."
  else
    echo "  Missing $((total - found)) recording(s). Run: ./scripts/voice_record.sh"
  fi
  exit 0
fi

# ── Detect recording tool ──
RECORDER=""
if command -v arecord &>/dev/null; then
  RECORDER="arecord"
elif command -v rec &>/dev/null; then
  RECORDER="rec"
elif command -v sox &>/dev/null; then
  RECORDER="sox"
else
  echo "ERROR: No recording tool found."
  echo "  Install one of:"
  echo "    sudo apt-get install alsa-utils    # provides arecord"
  echo "    sudo apt-get install sox           # provides rec"
  echo
  echo "  Or record manually (see docs/VOICE_ENROLLMENT.md)"
  exit 1
fi

echo "=== Solace OS Voice Enrollment ==="
echo "  Using: $RECORDER"
echo "  Output: $VOICE_DIR/"
echo "  Format: WAV, ${RATE}Hz, ${BITS}-bit, mono"
echo
echo "  You will record 13 calibration phrases + 30s of free speech."
echo "  Each phrase: speak clearly, then press Ctrl+C to stop."
echo "  Tip: wait for silence before starting each phrase."
echo
read -rp "  Press Enter when ready in a quiet environment..."
echo

mkdir -p "$VOICE_DIR"

record_file() {
  local outfile="$1"
  local label="$2"

  if [[ "$RECORDER" == "arecord" ]]; then
    arecord -f cd -t wav -c "$CHANNELS" -r "$RATE" "$outfile"
  elif [[ "$RECORDER" == "rec" ]]; then
    rec -r "$RATE" -b "$BITS" -c "$CHANNELS" "$outfile"
  elif [[ "$RECORDER" == "sox" ]]; then
    sox -d -r "$RATE" -b "$BITS" -c "$CHANNELS" "$outfile"
  fi
}

# ── Record 13 phrases ──
for i in $(seq 1 13); do
  num=$(printf "%02d" "$i")
  outfile="$VOICE_DIR/phrase_${num}.wav"
  phrase="${PHRASES[$((i-1))]}"
  vowel="${VOWELS[$((i-1))]}"

  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
  echo "  Phrase $i/13  [$vowel]"
  echo
  echo "  Say:  \"$phrase\""
  echo
  echo "  Recording to: phrase_${num}.wav"
  echo "  Press Ctrl+C when done speaking."
  echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

  # Trap Ctrl+C so it stops recording but doesn't exit the script
  trap 'echo "  ✓ Saved."; echo' INT
  record_file "$outfile" "$phrase" || true
  trap - INT

  if [[ -f "$outfile" ]]; then
    size=$(du -h "$outfile" | cut -f1)
    echo "  Saved: $outfile ($size)"
  else
    echo "  WARNING: Recording may have failed. Check $outfile"
  fi
  echo
  sleep 1
done

# ── Free-form speech ──
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  Free-form speech (30 seconds)"
echo
echo "  Talk naturally about anything for ~30 seconds."
echo "  This captures your cadence (rhythm, rate, stress)."
echo "  Press Ctrl+C when done."
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

trap 'echo "  ✓ Saved."; echo' INT
record_file "$VOICE_DIR/freeform.wav" "freeform" || true
trap - INT

# ── Summary ──
echo
echo "=== Recording Complete ==="
echo
echo "  Files saved to: $VOICE_DIR/"
echo

found=0
for i in $(seq 1 13); do
  num=$(printf "%02d" "$i")
  [[ -f "$VOICE_DIR/phrase_${num}.wav" ]] && found=$((found + 1))
done
[[ -f "$VOICE_DIR/freeform.wav" ]] && found=$((found + 1))

echo "  $found/14 files recorded"
echo

if [[ $found -eq 14 ]]; then
  echo "  All recordings complete."
  echo "  Next: voice profile extraction (coming soon)"
  echo
  echo "  To verify: ./scripts/voice_record.sh --check"
else
  echo "  Some recordings missing. Re-run to record specific phrases,"
  echo "  or use Audacity / phone recorder (see docs/VOICE_ENROLLMENT.md)"
fi

echo
echo "  Your voice is the key. Your voice is the clock."
echo "  Your voice is the observer."
echo
echo "  Build truth, not hallucination. Build with Solace."
