# Qubara — 3D block-city series (3rd daily reel, after the user approves)

Recurring city "Qubara" (قُبارة): centuries-old curses, strange rules, a hero (Adam, a kid in a red cap) who breaks them in odd ways.
Style: colorful Roblox-like blocky 3D (ref: zaylento, animates_stickman). English narration (Kokoro `af_bella`), Fusha Arabic subtitles, one big English keyword per line.

## Run
```bash
cd city
mkdir -p node_modules && ln -sf "$(npm root -g)/playwright" node_modules/playwright
# TTS (needs kokoro-onnx + /home/claude/tools/kokoro-v1.0.onnx + voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx releases model-files-v1.0)
#   writes out/qubara_NN/voice/lXX.wav from stories/qubara_NN_script.json  [en, speed, arabic, KEY, who]
python3 stories/make_qubara_NN.py                                    # -> stories/qubara_NN.json (times from wav durations)
node engine/render.js stories/qubara_NN.json frames 3,9,20,40         # contact sheet frames/qubara_NN_sheet.jpg
node engine/render.js stories/qubara_NN.json video                    # -> out/qubara_NN.mp4 (~15 min for 57 s)
```

## Engine (engine/scene.html)
- Actors: every actor is a blocky person. Options: shirt, pants, skin, hair, hairStyle ('long'|'none'), cap (color), tophat, mustache, tie, medal, kid, blush, size.
- Actions: idle walk run wave point cheer dance jump shiver knock lookup lookdown nod shake_head arms_crossed hands_up step_back float. Faces: smile happy shock scared sad angry think sneaky sleep neutral. Mouth moves while the actor's line plays (`whoFrom` = seconds into the line before the mouth starts).
- Set: one city. Street along x (z≈-1.5..2.7, sidewalks z=-2.6 and 3.8). Front row houses at z=-7: h1 -21, h2 -14, h3 -7, adam 0, h4 7, h5 14, h6 21 (doors at z≈-4.5). Back: h7, h8, h9; mayor (x10 z-21, 7x12x7, rebuilds bottom-up, floating door); 'hill' dark house on the hill at (-30,-45).
- Houses: scene `houses: {"*":0.3, "mayor":1, "adam":0}` = fraction of blocks missing, or 'keepN' / 'missN' (exact counts). Effect `{type:'blocks', house, to, dur}` animates blocks flying off/back. Other effects: flash, shake, title, spot, doorglow, rain (falling blocks), fadeout, fadein.
- Lights per scene: day / dusk / night (night lights the windows and lamps).
- Music per scene: mystery suspense wonder epic (+ kids themes). SFX: block knock wind boom whoosh chime magic sting heartbeat pop …
