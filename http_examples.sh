#!/usr/bin/env bash
# Usage: ./http_examples.sh voices/my_voice.json
# Assumes: supertonic serve --host 127.0.0.1 --port 7788  (pip install 'supertonic[serve]')
set -euo pipefail
VOICE_JSON="${1:?usage: ./http_examples.sh voices/my_voice.json}"
BASE="http://127.0.0.1:7788"
NAME="$(basename "$VOICE_JSON" .json)"

# 1) Register once; filename stem becomes the voice name.
#    Add ?overwrite=true to replace an existing registration.
curl -sS -X POST "$BASE/v1/styles/import" -F "file=@$VOICE_JSON"
echo

# 2) Synthesize by name.
curl -sS -X POST "$BASE/v1/tts" \
  -H 'content-type: application/json' \
  -d "{\"text\":\"안녕하세요. 제 목소리로 만든 음성입니다.\",\"voice\":\"$NAME\",\"lang\":\"ko\",\"steps\":8,\"speed\":1.05,\"response_format\":\"wav\"}" \
  -o output.wav
echo "wrote output.wav (voice: $NAME)"
