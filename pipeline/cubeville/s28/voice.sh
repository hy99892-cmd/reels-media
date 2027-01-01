#!/bin/bash
# Cubeville narrator (user 2026-12-03): young energetic MALE voice like the Roblox story channels.
# Usage (inside a story folder, after writing lines.json):  bash ../male_voice.sh
# = Kokoro am_michael, then pitch +2.5 semitones with the same duration (timeline.py stays valid).
set -e
python3 /home/claude/toolsB/tts.py lines.json voice am_michael
for f in voice/*.wav; do ffmpeg -y -loglevel error -i "$f" -af "asetrate=24000*1.16,aresample=24000,atempo=0.862" "${f%.wav}_m.wav" && mv "${f%.wav}_m.wav" "$f"; done
echo "male voice done"
