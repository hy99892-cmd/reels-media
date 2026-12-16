# Reel pipeline for @stronger_u_ar (Claude-run)

Style: black background, glowing white stick figures, bold English words appearing word-by-word
synced to the narrator (key words in red #ff3b2f), Arabic (Iraqi dialect) translation under it in Cairo font,
synthesized music + SFX, ending with a follow call-to-action. Length 35–90 s. 1080x1920, 30 fps.

## Setup in a fresh session
    pip install --break-system-packages -q kokoro-onnx soundfile
    mkdir -p /home/claude/tools && cd /home/claude/tools
    curl -sL -o kokoro-v1.0.onnx https://huggingface.co/fastrtc/kokoro-onnx/resolve/main/kokoro-v1.0.onnx
    curl -sL -o voices-v1.0.bin  https://huggingface.co/fastrtc/kokoro-onnx/resolve/main/voices-v1.0.bin
    cp <repo>/pipeline/tts.py /home/claude/tools/
Chrome: /usr/bin/google-chrome; Python playwright; ffmpeg.

## Per reel (copy pipeline/reel_01 as a template into /home/claude/reelNN)
1. lines.json: [[text, speed], ...] -> `python3 /home/claude/tools/tts.py lines.json voice am_michael` (prints durations)
2. anim.html: CAP = [start,end,english,arabic,redWords]; VO = voice durations; scenes in render(t). Fonts in fonts/.
   render.py has hard-coded paths (/home/claude/reel01) and the 33 s length — edit both.
3. `python3 render.py stills` -> check frames; `python3 render.py full` -> silent.mp4
4. audio.py: voice start times = caption starts (+0.1 s); music/SFX; -> mix.wav
5. ffmpeg -i silent.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -af loudnorm=I=-14:TP=-1.5 -shortest -movflags +faststart reel_NN.mp4
6. Copy to videos/, commit, push; media URL:
   https://raw.githubusercontent.com/hy99892-cmd/reels-media/main/videos/reel_NN.mp4
7. Metricool createScheduledPost blogId 7617711, instagram REEL, isAiGenerated true, timezone Asia/Baghdad.

## Content log
See LOG.md (what was published, when, and the ideas queue). Never repeat a story.

## Visual quality bar (user feedback 2026-11-30: loved reel_02, wants richer drawings)
Each new reel must look a step better than the last one. Keep the black/glow style, but add more:
- Richer stick figures: facial expression hints (eyes/mouth lines), hands, simple props (phone, bag, cup), clothing hints.
- Real environments, not empty floor: city skyline silhouette, room with window and lamp, rain, night sky, road with lights, mountains.
- Camera motion: slow push-in/zoom on key lines, gentle shake on hits, parallax between background and foreground layers.
- Transitions between scenes: light flashes, wipes, shatter/glitch on dramatic beats.
- Particles and light: sparks, rain, floating dust, light beams, glow pulses synced to the music hits.
- Try one new visual idea per reel and note it in LOG.md under "# Notes" so the next reel builds on it.

## Narrator voice (user change 2026-11-30): FEMALE voice now
Use Kokoro voice `af_bella` (the user picked it on 2026-11-30). Speed ~0.88–0.95.
Tone stays the same: firm, experienced, fed up with the viewer, pushes and toughens them. No more am_michael.

## Content rule (user 2026-11-30): never boring
Prefer imaginative / fantasy stories (time travel, space, dragons, other worlds, giant symbolic creatures, dreams) — they pull more attention.
Every reel needs a strong visual hook in the first 2 seconds and a twist. Real stories only when they are surprising.

## Content rule update (user 2026-11-30, afternoon): wider, weirder, more addictive
Stories don't have to be motivational. Invent original sci-fi / space / strange / mysterious stories that make people stop scrolling:
e.g. a signal from a dead star, a man who wakes up 1000 years later, a planet where time runs backwards, a city that forgets every night,
a door in the ocean floor, a message from your future self, the last human on a spaceship, a mirror that shows what you could have been.
Structure: hook in 2 s (a strange claim or image) -> mystery builds -> twist -> a short line at the end that links it to the viewer's life
(a lesson, a question, or a chill) so the account still feels like one voice. Mix roughly: 1 strange/sci-fi story, 1 imaginative motivational, 1 free choice per day.
Visuals: invent new worlds each time (alien skies, ships, ruins, deep ocean, glitching reality) — never repeat a scene layout.

## Never waste a design (user 2026-11-30)
Every finished reel must get published. If one is replaced/bumped, move it to the next free 13:00/18:00/22:00 slot (a later day is fine) instead of dropping it. Check LOG.md for bumped reels first and give them the earliest free slot before making new ones.

## Music (user 2026-11-30): music decides retention
Use epic, energetic, cinematic music that BUILDS (pulsing low drums/heartbeat -> rising strings/synth -> big hit at the climax), like popular 'pureobsession.animated'-style edits.
Synthesize it richer: layered drums (kick on every beat in the build), sub bass, staccato string-like ostinato, risers into every big line, and a big drop at the twist. Keep voice clear (ducking).
Trending Instagram songs can't be added: audioConfiguration needs the IG account linked to a Facebook Page (not done yet).

## Language & caption rules (user 2026-12-01) — OVERRIDE older rules
- Captions (Instagram description) from now on: Modern Standard Arabic (فصحى), NOT Iraqi. NO questions to the audience
  ("who would you find…", "have you lived…" — forbidden). Format: English hook line + emoji, then 1–3 Fusha sentences that simply
  describe the video's story, then the English follow CTA, then 3–5 hashtags (Fusha/English, e.g. #استمر not Iraqi words).
- Video subtitles: Fusha Arabic translations (not Iraqi) for every new reel, effective NOW (user corrected 2026-12-01). The end-screen follow line in lib.js is Fusha too: 'تابِع إن كنتَ بحاجةٍ لسماع هذا.' Use lib.js from pipeline/reel_09 or newer.

## Posting times (user 2026-12-01) — OVERRIDE older slots
- Saturday–Wednesday: 3 reels at 11:00, 15:00, 21:00 (Asia/Baghdad).
- Thursday & Friday: 4 reels at 11:00, 14:30, 18:00, 21:00.

## Drawing quality (user 2026-12-01): no primitive scribbles
Lines must look professional: smooth curves (quadratic smoothing through many points), layered glow passes (wide faint + thin bright), additive blending, organized flow (contours/orbits), never random jagged scribbles. See thoughtLines v2 in pipeline/reel_09/lib3.js.

## Posting times v2 (user 2026-12-03) — OVERRIDES all older slots
- EVERY day exactly 3 reels (Thu/Fri no longer 4).
- Sat–Wed: 10:00 Cubeville standalone story (NOT an episode/series — see pipeline/cubeville/README.md) (peak-views hour, user's request), 15:00 motivational, 21:00 imaginative/sci-fi.
- Thu & Fri: 10:00 Cubeville, 14:30 motivational, 18:00 imaginative.
- Build Cubeville first each morning (morning task now starts 06:11).

## Posting times v3 (user 2026-12-03 23:36) — OVERRIDES v2
- Cubeville (Roblox-style) ALWAYS at 12:00 noon, every day.
- Sat–Wed: 12:00 Cubeville, 15:00 motivational, 21:00 imaginative. Thu & Fri: 12:00 Cubeville, 14:30 motivational, 18:00 imaginative.

## Posting times v4 (user 2026-12-03 23:38, corrected his v3 message) — OVERRIDES v2/v3
- 11:00 every day = MOTIVATIONAL (back to 11, not 12).
- Afternoon slot = CUBEVILLE: Sat–Wed 15:00, Thu & Fri 14:30.
- Evening = IMAGINATIVE: Sat–Wed 21:00, Thu & Fri 18:00.

## 2D v5 LOOK + MOTION — APPROVED BY THE USER 2026-12-06 (overrides older 2D drawing/music rules)
Template: `pipeline/demo2d` (anim.html + audio.py) with the shared `pipeline/lib4.js` (load after lib.js: `<script src="../lib4.js">` from a reel folder inside pipeline/, or copy it in).
- CHARACTERS: keep the classic simple glowing LINE stickman — the user rejected "real" shaded characters with clothes. Use `fig3(x, GY5, s, pose, {mood, face, blink, tear, look, hair:'tuft'|'spike'|'bun'|'long', accent:'#ff3b2f' (one red scarf line), wind, t, reflect:true})`. Big on screen (s 2.1–2.4, camera z 1.2–1.5); side characters grey (`color:'#8a8ea0'`). Never `fig2` (shaded version, rejected).
- MOTION (user: "very realistic, energetic/superhuman/fantasy when needed"): `gait(phase, k)` IK walk (k=0) → sprint (k=1) — ramp k for acceleration and integrate the phase; `idle2(t)` weight-shift idle; `track([[t,pose],…], k)` keyframes with K.crouch/launch/tuck/heroLand/rise/power/levitate/victory/windup/strike/fly; anticipation before every big move (crouch/rise); `superJump(k,x0,x1,h)`, `crater()`, `aura()`, `charge()`, `afterimages()`, `tremble()` for superhuman/fantasy beats. Contact shadow off while airborne.
- SCENES: `skyMix(a,b,k)` colour journeys (night/dusk/dawn/gold/room), `city5` parallax with lit windows, `hills5`, `ground5` glossy floor, `lamp5`+`beam` volumetric light, `fgBlur` foreground depth, `bokeh5`, `stars5`, `moon`, `sun5`.
- MOTION GRAPHICS: `slam5` word slams (overshoot + RGB split + underline), `strip5` slanted strips, `counter5`, `bubble5`-style speech bubbles, `shards`, `shock`, `speedLines`; camera `cam5(t,{z,x,y,roll,drift})` + `impact(t,at,amt)` shake; transitions `zoomBlur`, `whip`, `iris`; finish every frame with `film(t,{vig,grain,leak,warm,bloom})` before captions.
- MUSIC: real-instrument score `score(M, seed, mood)` (pipeline/compose.py + pipeline/sf samples; copy compose.py, sfx.py and sf/ into /home/claude/tools) — a NEW seed every reel; and `finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)` — the user said the music was far too loud: keep it quiet under the voice. Do not use the old synth ostinato/pad beds.


## ONE-IDEA FORMAT (user 2026-12-16 — from what_opia reels he loved: 23K–170K likes; "amazing idea, drawings and sound")
- ONE idea per reel, 30–45 s, said in very few words. Title metaphor in 1–3 words (e.g. "HALF", "ONE", "99°").
- 0–2 s hook = a striking close-up metaphor shot (a drop, a domino, a bubble, a match flame) drawn big and cinematic in our style, with the key word slamming in.
- Then our glowing line stickmen on near-black, minimal scenes. Big bold kinetic text: white words + ONE glowing RED keyword per line (slam5 / strip5). Few words on screen at a time.
- Optional: one real, fact-checked number/study as the turning point (name the source in the caption).
- End on a short punch line + a one-word call to comment ("What are you skipping today? 👇").
- Calm-but-powerful music, same quiet level rules as v5.

## INTERACTIVE FORMAT (user 2026-12-16 — from neggeclips "your birth month = your anime character", 15K likes, comments full of months)
- Ask for a ONE-WORD comment in the first 2 s AND again at the end: a month, a number, a letter (A/B/C/D), a colour. Make the viewer pick BEFORE the reveal.
- Show a clear list/cards (months, doors, letters) so everyone finds "theirs".
- Always one complete video — never "part 1/2" (user rule for our account).
- Put the question in the caption too, and pin nothing that links out.

## COVER IMAGE (user 2026-12-16)
Every reel's cover (thumbnailOffset) is a hand-picked frame: headline fully readable, no half word, character clear, no blur/flash. Pick from a contact sheet of 6–10 candidates; same offset on Instagram, YouTube and TikTok.
