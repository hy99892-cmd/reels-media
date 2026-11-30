# Kids 3D Shorts — fixed template (قناة الأطفال)

YouTube Shorts for kids 3–8, Arabic captions, **3D toy-style** characters rendered with three.js in headless Chromium.
The engine is FIXED. **Each new video = one story JSON only** (`stories/kids_NN.json`). Do not rewrite the engine per video
(that is what keeps every video cheap). Only add to the engine (a new prop / set / action) when a story truly needs it, and note it in LOG.md.

## Run
```bash
cd kids
ln -sf "$(npm root -g)/playwright" node_modules/playwright 2>/dev/null || npm i playwright@1.56.1 --no-save   # playwright must be requireable
pip install --break-system-packages -q scipy numpy   # usually present
node engine/render.js stories/kids_NN.json frames 2,8,15,22,30   # stills + ONE contact sheet frames/kids_NN_sheet.jpg (look at the sheet only)
node engine/render.js stories/kids_NN.json video                 # -> out/kids_NN.mp4 (≈10 min for 35 s, no tokens needed while it runs)
cp out/kids_NN.mp4 ../videos/kids_NN.mp4
```
Chromium needs: `--use-gl=angle --use-angle=swiftshader` (already in render.js). Output 1080x1920, 30 fps, h264 + aac.

## Story JSON format
```jsonc
{
  "title": "YouTube title (Arabic, emoji)", "genre": "silly|funny|mystery|weird|whatif|shocking",
  "actors": { "<id>": {"type": "cat", "name": "القطة", "color": "#hex"(opt), "size": 1(opt), "voice_pitch": 520(opt)} },
  "scenes": [ { "start": 0, "end": 6, "set": "garden_day", "music": "happy",
      "actors": { "<id>": [ {"t":0,"pos":[x,z],"rot":deg,"y":0,"scale":1,"action":"idle","face":"smile","look":[x,y],"eyes":1,"noShadow":false} ] },
      "camera": [ {"t":0,"pos":[x,y,z],"look":[x,y,z],"roll":deg,"fov":50} ],
      "effects": [ {"t":3.4,"type":"flash"} ] } ],
  "lines": [ {"t": 0.4, "who": "narrator"|"<actor id>", "text": "…", "mood": "normal|excited|sad|angry|whisper"} ],
  "sfx":   [ {"t": 9.4, "name": "crash", "vol": 1, "count": 1} ]
}
```
- Times: scene `start/end` and `lines/sfx` are **global seconds**; actor keys, camera keys and effects are **seconds inside the scene**.
- Keys interpolate (eased) `pos`, `rot`, `y`, `scale`; `action`/`face`/`look` come from the latest key. An actor only appears in scenes that list it.
- Line duration is automatic: max(1.3, words × 0.5) s. Captions show word by word; non-narrator lines get a babble voice.
- Layout: ground is y=0; characters are ~3 units tall; good medium shot = camera `[0,3,9]` looking `[0,1.7,0]`. Close-up ≈ z 6. Keep 2 characters within x ∈ [-2.5, 2.5] at z≈0–1.
- Captions sit at y≈1320–1600 px (lower third) and titles at the top — keep faces in the middle band.

### Library
- **Characters** (`type`): `cat` (orange chubby cat), `puppy` (detective puppy: hat + magnifier; `"hat":false`, `"magnifier":false`), `elephant` (`"cap":true` delivery cap), `bunny`, `frog`, `chick`, `fridge` (fridge with a face), `shadow` (dark cat silhouette with white eyes).
- **Props** (no face): `watermelon`, `cake`, `pizza`, `balloon`, `ball`, `box`, `rocket` (animated flame), `star`, `flower`.
- **Sets**: `room` (living room: door at x≈4 z≈-6.7, window, sofa, rug), `kitchen`, `garden_day`, `garden_night` (moon, fireflies, big tree at z=-5), `moon` (craters, Earth in the sky, stars).
- **Actions**: `idle walk run hop tiptoe jump shiver dance spin fall float sleep lookdown nod shake_head stomp flat wobble launch grow shrink` (+ `to` for grow/shrink), and for the shadow: `lie standup liedown`.
- **Faces**: `smile happy shock scared sad angry sleep sneaky love think` (brows, mouth, ears and eye size follow the face; mouth flaps automatically while the actor talks).
- **Effects**: `flash`, `shake` (amount, dur), `title` (text with `<br>`, size, color, top, dur), `hearts`/`sparkles` (at: actor id), `door` (room/kitchen door opens with purple glow), `spot` (at:[x,z], power, dur), `dim` (to).
- **Music** per scene: `happy silly finale mystery suspense dreamy sad`.
- **SFX names**: `sting boing pop whoosh steps ding chime sparkle tick heartbeat stomp slide slide_down splash crash honk drumroll sad_trombone magic creak bell rumble zap snore gulp burp laugh rocket` (`count` repeats steps/drumroll/tick/heartbeat).

## Content rules (from the user)
- Stories, NOT lessons: random / funny / shocking / weird / silly / mystery / "what if". Out-of-the-box idea every time, no repeats (check LOG.md).
- One clear chain of cause → effect; the twist surprises but connects to the setup. Hook in the first 2 s.
- Every video has a genre-matching **grab moment** (real comic gag with sound + visual for funny; spotlight/tick-tock/heartbeat + cute reveal for mystery; surreal "WOW" for weird).
- Kid-safe: nothing scary, violent, gross, mean or dangerous to imitate.
- Voices: **no real speech** — cute cartoon babble per character (user's choice "أ"); captions in simple Arabic (light Iraqi flavour) carry the story.
- Reuse the channel's recurring characters (cat, detective puppy, baby elephant, fridge, bunny, chick, frog, shadow) so kids recognise them.
- Length 25–40 s. End with a question to the viewer ("اكتبولنا بالتعليقات!").

## Publishing (YouTube Shorts via Metricool)
- Commit `videos/kids_NN.mp4` + `kids/stories/kids_NN.json`, push, then Metricool `createScheduledPost`: blogId 7617711, providers youtube,
  media `https://raw.githubusercontent.com/hy99892-cmd/reels-media/main/videos/kids_NN.mp4`,
  youtubeData {title (≤70 chars, ends " #shorts"), type "short", privacy "public", madeForKids true, category "FILM_ANIMATION", isAiGeneratedContent false, tags 8–12}.
- Text: 2–3 catchy Arabic lines + "قصص كرتون 3D قصيرة ومضحكة للأطفال، كل يوم قصتين جديدة! اشتركوا حتى ما تفوتكم 🔔" + 8–10 hashtags incl. #shorts #قصص_أطفال #كرتون.
- Slots: **16:00 and 19:30 Asia/Baghdad** every day (after school + evening family time; also good for Gulf viewers).
