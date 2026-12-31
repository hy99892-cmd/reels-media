#!/bin/bash
# LOKI narrator, v2 (user 2026-12-31: speaker ~15% softer): run inside loki_NN after mk.py.  bash ../voice.sh
mkdir -p voice; python3 /home/claude/tools/tts.py lines.json voice am_onyx
for f in voice/*.wav; do ffmpeg -y -v error -i $f -af "asetrate=24000*0.86,aresample=24000,atempo=1.1,bass=g=4:f=110,treble=g=-4:f=3200,deesser=i=0.3,acompressor=threshold=-20dB:ratio=2.2:makeup=2" /tmp/x_$$.wav && mv /tmp/x_$$.wav $f; done
