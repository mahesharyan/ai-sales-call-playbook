#!/usr/bin/env bash
#
# transcribe.sh — bulk-transcribe a folder of call recordings using Whisper
#
# Usage:
#   ./transcribe.sh <folder_of_audio_files>
#
# Example:
#   ./transcribe.sh ~/sales-recordings/2026-05-28
#
# Behavior:
#   - Finds all .mp3, .m4a, .wav, .ogg files in the folder
#   - Skips any file that already has a matching .txt next to it (idempotent)
#   - Uses Whisper medium model, Hindi language hint, transcribe mode (keeps original language)
#   - Outputs <basename>.txt next to each audio file
#
# Requires:
#   - openai-whisper installed: pip3 install openai-whisper
#   - ffmpeg: brew install ffmpeg

set -euo pipefail

# ─── Config ──────────────────────────────────────────────────────────
MODEL="${WHISPER_MODEL:-medium}"
LANGUAGE="${WHISPER_LANGUAGE:-Hindi}"
TASK="${WHISPER_TASK:-transcribe}"
PYTHON_BIN="${PYTHON_BIN:-/usr/bin/python3}"

# ─── Args ────────────────────────────────────────────────────────────
if [ $# -lt 1 ]; then
  echo "Usage: $0 <folder>"
  exit 1
fi

FOLDER="$1"

if [ ! -d "$FOLDER" ]; then
  echo "Error: folder not found: $FOLDER"
  exit 1
fi

# ─── Sanity check ────────────────────────────────────────────────────
if ! "$PYTHON_BIN" -m whisper --help >/dev/null 2>&1; then
  echo "Error: Whisper not installed for $PYTHON_BIN."
  echo "Install with: $PYTHON_BIN -m pip install openai-whisper"
  exit 1
fi

# ─── Find audio files ────────────────────────────────────────────────
shopt -s nullglob nocaseglob
audio_files=("$FOLDER"/*.{mp3,m4a,wav,ogg,opus,flac})
shopt -u nullglob nocaseglob

if [ ${#audio_files[@]} -eq 0 ]; then
  echo "No audio files found in $FOLDER"
  exit 0
fi

total=${#audio_files[@]}
done_count=0
skip_count=0
fail_count=0

echo "Found $total audio files in $FOLDER"
echo "Using Whisper model: $MODEL, language: $LANGUAGE, task: $TASK"
echo ""

# ─── Transcribe each ─────────────────────────────────────────────────
for audio in "${audio_files[@]}"; do
  base="${audio%.*}"
  txt="${base}.txt"

  if [ -f "$txt" ]; then
    skip_count=$((skip_count + 1))
    continue
  fi

  echo "[$(($done_count + $skip_count + $fail_count + 1))/$total] $(basename "$audio")"

  # Whisper writes <basename>.txt automatically with --output_format txt
  if "$PYTHON_BIN" -m whisper "$audio" \
        --model "$MODEL" \
        --language "$LANGUAGE" \
        --task "$TASK" \
        --output_format txt \
        --output_dir "$FOLDER" \
        --verbose False >/dev/null 2>&1; then
    done_count=$((done_count + 1))
  else
    fail_count=$((fail_count + 1))
    echo "  ✗ failed"
  fi
done

echo ""
echo "─────────────────────────────────────────"
echo "Transcribed:  $done_count"
echo "Skipped (already done):  $skip_count"
echo "Failed:       $fail_count"
echo "Total:        $total"
echo "─────────────────────────────────────────"
