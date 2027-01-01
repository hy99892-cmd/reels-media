# AURA series — LOKI (user 2026-12-31: one of the 3 daily reels, EVERY day = a new complete aura story about him)

## !! MUSIC + PICTURE RULE (user approved 2027-01-01: "جيدة جداً، تناسب اللقطة الحماسية مع الموسيقى الحماسية… كل ريلزات لوكي خلي هالتناسب موجود")
- Music = theme4 + finalize3 in EVERY Loki reel (same signature sound).
- The music's DROP must land on the exact frame where the big aura moment starts (giant shadow, lightning, LOKI title). Use ONE number DROP for both audio.py and anim.html (loki_02: 36.4 s).
- Before the DROP: muffled music + calm/mysterious shots, and ~2-3 s of no speech as tension. From the DROP: at least 4-5 s with NO speech, music at full power, cuts / camera hits / lightning on the beat (one beat = 60/86.4 = 0.694 s, one bar = 2.778 s from DROP).
- `end` of the theme = when the calm closing line starts; picture calms down at the same moment.
- Never exciting shots on quiet music, or the loud part under quiet shots. Check before publishing: list the shot times next to DROP and end.
Name: LOKI (was Viktor Kane). ONE fixed character — never change: slicked-back long black hair, half-lidded blue eyes, scar through one brow, small smirk, black coat with high collar, silver buttons, two white lines, blue armband, BOTH HANDS ALWAYS IN HIS POCKETS, lit WHITE cigarette in the mouth with visible smoke, slow heavy walk. He never speaks, never runs, never fights with his hands, never looks surprised. He is an original character: nothing from Marvel (no horns, green/gold, daggers, sceptre).
- NO Blender render (2 h, blurry). Render = three.js, true 1080x1920, 30 fps, ~20 min for 37 s: `loki_model.js` (geometry exported from blender_viktor/viktor.blend by blender_viktor/export3.py), `loki.js` (rig, walk(t,k), smoke(t,vz,amt), eyes, EMB), `street.js` (night street set: STREET.lamps(fn,t), STREET.follow(z,aura,t,sh), POSTC composer).
- New story: copy `loki_02/` (NEWEST TEMPLATE, uses the FX kit) to `loki_NN/`, edit mk.py (lines + Fusha Arabic + key words), timeline gaps, SHOTS/shot, props; build a NEW set or lighting when the story needs it (reuse loki.js unchanged).
- !! USER FEEDBACK 2026-12-31 (applies to every new Loki reel):
  1. SILENT SHOWCASE SHOTS: at least TWO wordless aura sequences per reel (one ~4–5 s early, one ~8–9 s at the turning point) with `FX.grade(1)` cinema bars, slow motion (FX.warp) and fast professional cutting: face close-up, top-down, boots, eyes, low hero orbit. Give timeline.py a big gap after those lines (e.g. `1:4.6,7:8.6`).
  2. AURA EFFECTS from `../fx.js`: FX.giant (huge shadow with burning eyes behind him), FX.shock, FX.cracks (glowing steps), FX.debris (floating stones), FX.bolts + FX.sky (lightning), FX.eyeFlare, FX.zoom, FX.shake, FX.rain (bends around him / freezes), FX.warp. Use 4–6 per reel, all at full power only at the turning point; vary which ones lead, and add a new one when the story asks for it.
  3. SOUND: `bash ../voice.sh` (speaker ~15% softer) and `from theme import *` → MU=theme4(T,DROP,end) + finalize3(MU[:M.N],M,'.',T-1.4,DROP), M holds EFFECTS ONLY (music louder whenever nobody speaks). !! USER 2027-01-01 "ماكو موسيقى": the first theme was only sub-bass and could not be heard on a phone. The melody must live in 250-4000 Hz; finalize3 prints a PHONE check: music alone in gaps must be within ~6 dB of speech.
  4. CIGARETTE hangs from the corner of the mouth, tilted to the side and slightly down like a gang boss (already in loki.js), never pointing straight at the camera.
- MUSIC: `theme.py` = our ORIGINAL dark theme (theme4 (user 2027-01-01 wants the slowed aura-phonk style: cowbell lead, 808, choir; OUR OWN melody, never copy or slightly alter a released song). Older option theme3 = piano/bell melody, plucked ostinato, strings + choir, then synth hook + 808 + drums from the DROP). Same theme every reel (signature sound), DROP = the story's turning point. Never use the music from the user's reference video (copyright).
- STRUCTURE: hook in 2 s (a strange rule/fact about him) → tension (people/obstacle) → he does almost nothing → the world reacts → name slam LOKI → one-line lesson on quiet power → "AURA / Follow @stronger_u_ar". Complete standalone story, never "part".
- SHOTS: 10–11 shots, always moving; at least one face close-up seen from HIS RIGHT (camera x negative) so the whole cigarette + smoke show; low wide hero shot at the drop; a back shot.
- Render: `python3 ../render.py <dir> stills t1,t2…` first and LOOK; then two parallel `rchunk.py <dir> 30 a b`.
- IG caption: English hook + Fusha + hashtags #aura #edit #mindset #هيبة.

## Story queue (use top first, delete when used)
1. "The empty chair": in the city's most dangerous café one chair is always empty; a newcomer sits in it, everyone stops breathing; footsteps; Loki stands behind him, says nothing; the man wipes the chair clean and leaves — Loki pushes it back in and drinks standing. "Respect isn't taken. It's left empty for you."
3. "The dog nobody could touch": a chained beast that bites everyone; he stops, looks; it sits down. He breaks nothing, just opens the gate; it walks behind him. "Even fear recognises calm."
4. "Eleven seconds": the elevator with ten loud bosses; doors open, he steps in; eleven silent seconds; at his floor all ten get out to let him pass. "Loud men count followers. Quiet men count seconds."
5. "The bet": a rich man offers a million to whoever makes Loki take his hands out of his pockets; punches stop short, money rains, alarms ring — nothing. Then an old woman stumbles, and he kneels, hands still in his pockets, so she can lean on his shoulder. "They tried force. She only needed help."
6. "The mirror": a hall of mirrors where everyone sees their biggest fear; in his mirror there is nobody. "He made peace with him long ago."
7. "The clock tower": the clock stops whenever he passes; the clockmaker waits 30 years to ask why; the answer: he's the only one not in a hurry. "Time waits for those who don't chase it."

8. [FROM THE USER'S DM REEL theauraghost "Two Brothers", 2027-01-01] "The younger brother": a loud young man in a flashy jacket terrorises the street to be seen; his punch freezes one centimetre from Loki's face, Loki doesn't blink, the young man's neon dies; twist: he is Loki's little brother — that night he sits alone in the rain and Loki stands beside him, rain bending around both. "The loud one wants to be seen. The quiet one wants you safe."

## Done
- loki_01 "The street where the lights go out" (37 s, cover 31000): lamps die one by one, people lower their heads, three men block him, he just keeps walking, they move; the lamps come back after he has gone. "Real power never raises its voice."
- loki_02 "The rain that never touches him" (49 s): everyone runs from the rain, it bends around him; a boy with no umbrella; Loki only slows down and the boy walks behind him, dry. "The real ones make you feel safe."
