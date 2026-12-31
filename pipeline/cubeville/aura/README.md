# AURA series — LOKI (user 2026-12-31: one of the 3 daily reels, EVERY day = a new complete aura story about him)
Name: LOKI (was Viktor Kane). ONE fixed character — never change: slicked-back long black hair, half-lidded blue eyes, scar through one brow, small smirk, black coat with high collar, silver buttons, two white lines, blue armband, BOTH HANDS ALWAYS IN HIS POCKETS, lit WHITE cigarette in the mouth with visible smoke, slow heavy walk. He never speaks, never runs, never fights with his hands, never looks surprised. He is an original character: nothing from Marvel (no horns, green/gold, daggers, sceptre).
- NO Blender render (2 h, blurry). Render = three.js, true 1080x1920, 30 fps, ~20 min for 37 s: `loki_model.js` (geometry exported from blender_viktor/viktor.blend by blender_viktor/export3.py), `loki.js` (rig, walk(t,k), smoke(t,vz,amt), eyes, EMB), `street.js` (night street set: STREET.lamps(fn,t), STREET.follow(z,aura,t,sh), POSTC composer).
- New story: copy `loki_01/` to `loki_NN/`, edit mk.py (lines + Fusha Arabic + key words), voice, timeline, SHOTS/shot(), props; build a NEW set or lighting when the story needs it (reuse loki.js unchanged).
- VOICE (fixed): `python3 /home/claude/tools/tts.py lines.json voice am_onyx` then the ffmpeg line: asetrate=24000*0.86,aresample=24000,atempo=1.1,bass=g=5:f=110,acompressor=threshold=-20dB:ratio=3:makeup=3 (deep, gravelly, mysterious). 8–11 short sentences, 30–45 s.
- MUSIC: loki_01/audio.py = our ORIGINAL dark beat (84 bpm, A minor, 808 + choir + piano, drop on the turning-point line). Keep the same theme every episode (signature sound), move DROP to the story's turning point. Never use the music from the user's reference video (copyright).
- STRUCTURE: hook in 2 s (a strange rule/fact about him) → tension (people/obstacle) → he does almost nothing → the world reacts → name slam LOKI → one-line lesson on quiet power → "AURA / Follow @stronger_u_ar". Complete standalone story, never "part".
- SHOTS: 10–11 shots, always moving; at least one face close-up seen from HIS RIGHT (camera x negative) so the whole cigarette + smoke show; low wide hero shot at the drop; a back shot.
- Render: `python3 ../render.py <dir> stills t1,t2…` first and LOOK; then two parallel `rchunk.py <dir> 30 a b`.
- IG caption: English hook + Fusha + hashtags #aura #edit #mindset #هيبة.

## Story queue (use top first, delete when used)
1. "The empty chair": in the city's most dangerous café one chair is always empty; a newcomer sits in it, everyone stops breathing; footsteps; Loki stands behind him, says nothing; the man wipes the chair clean and leaves — Loki pushes it back in and drinks standing. "Respect isn't taken. It's left empty for you."
2. "The rain": everyone runs from the rain; around him the drops bend away; a kid without an umbrella walks behind him and stays dry the whole way home. "True aura isn't what scares people. It's who feels safe behind you."
3. "The dog nobody could touch": a chained beast that bites everyone; he stops, looks; it sits down. He breaks nothing, just opens the gate; it walks behind him. "Even fear recognises calm."
4. "Eleven seconds": the elevator with ten loud bosses; doors open, he steps in; eleven silent seconds; at his floor all ten get out to let him pass. "Loud men count followers. Quiet men count seconds."
5. "The bet": a rich man offers a million to whoever makes Loki take his hands out of his pockets; punches stop short, money rains, alarms ring — nothing. Then an old woman stumbles, and he kneels, hands still in his pockets, so she can lean on his shoulder. "They tried force. She only needed help."
6. "The mirror": a hall of mirrors where everyone sees their biggest fear; in his mirror there is nobody. "He made peace with him long ago."
7. "The clock tower": the clock stops whenever he passes; the clockmaker waits 30 years to ask why; the answer: he's the only one not in a hurry. "Time waits for those who don't chase it."

## Done
- loki_01 "The street where the lights go out" (37 s, cover 31000): lamps die one by one, people lower their heads, three men block him, he just keeps walking, they move; the lamps come back after he has gone. "Real power never raises its voice."
