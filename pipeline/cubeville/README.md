# Cubeville — daily blocky 3D STANDALONE stories (user request 2026-12-02)
Third daily reel (21:00; Thu/Fri the 21:00 one): colorful blocky 3D (voxel / "cube people" look — ORIGINAL characters, never Minecraft/Roblox branding or characters).
Every video is set in the same strange city, CUBEVILLE: secrets hundreds of years old, curses, a hero breaking a curse in a strange way, discoveries.
!! USER RULE (2026-12-03, said twice): every Cubeville video is ONE COMPLETE STANDALONE STORY — NOT an episode of a series. No 'part 1/2', no 'episode N', no 'to be continued', no cliffhanger leading to the next video, no story that needs an earlier video to understand. Each day a brand-new story with its own beginning, middle and end. Kai (blue shirt, brown hair) may appear as the hero, but every story must make full sense on its own. Files are still numbered cubeville_NN only for storage. 60–120 s, real suspense (a villain or danger, a chase or race against time, a twist, a clear resolution and a one-line moral). End screen: 'Follow for more stories from Cubeville.'
Clear story, hook in 2 s, female narrator af_bella, English word-by-word captions + Fusha Arabic (lib.js captions), epic adventure music.

## Engine
- world.js (three.js, needs three.min.js): buildCity() (plaza, clock tower with drawClock(h,m,glow), fountain, colorful houses, lamps, trees),
  setTime('day'|'sunset'|'night'), blocky({shirt,pants,skin,hair,hat}) characters with face textures & setMood(neutral|happy|sad|wow|scared|angry|determined|blank),
  pose(ch, walk|run|idle|climb|dig|reach|hold|point|cheer|lookup, t), place(ch,x,z,rotY,y) (rotY 0 = facing +z / the camera),
  clockRoom() interior at x=200 (gears, cube-shaped hole), glowCube(), makeDebris()/debrisAt(), camAt(pos,look,fov), render3d().
- anim.html: canvas #g3 (WebGL, hidden) + #c (2D). render(t): set scene by sceneIdx(t), render3d(), drawImage(C3) onto #c, then captions(t) / custom CTA.
- Copy ep01 as template: new script.json -> tts (af_bella) -> pipeline/timeline.py -> edit anim.html scenes -> pipeline/render.py <dir> stills (check sheet!) -> full -> audio.py -> mux.
- render.py already launches Chrome with swiftshader WebGL flags. ~8 min for a 50 s episode.
- Pitfalls: k can be negative right before a scene (sceneIdx switches 0.15 s early) — clamp k before using it as an index. Characters face +z at rotY 0; keep the camera in front of faces.
  Big walls need repeated textures (see clockRoom rep()). Use bright lighting; dark scenes look muddy.

## Episodes
- ep01 "The stolen heart of time" (99 s): clock stuck at 11:59 for 300 years, time loop; Kai finds a drawing in the library; the Mayor (crown, beard, cape) stole the clock's glowing heart to stay king forever; rooftop chase; Kai throws the cube into the clock; midnight, sunrise; the Mayor ages 300 years at once. Moral: time is a gift, whoever steals it pays it back. — waiting for user approval (reserved 2026-12-03 21:00).

## Engine additions (ep01 v2)
setTime('dawn'), scene fog per mode, library() set at x=-200 (shelves, candles, open book with drawing), rooftops() row at z=80 + roofY(x)/runnerY(x) for chases with jumps, makeDrops()/dropsAt() water splash, fireflies(t,a),
blocky({beard, crown, cape}), ch.hairNow/beardNow + ch.key=null to recolor hair (aging), poses: shrug talk throw jump fall stoop read. Keep a glowing cube's light low (cube.pl.intensity ~8) and its sprite small in close-ups or faces wash out. Full render of 99 s ≈ 20 min — run it in the background (nohup) and poll.

## v2 LOOK — USER RULES (2026-12-03, after seeing ep01): this is the standard from now on
- ep01's plain cubes looked "primitive and dull". Characters must look like polished online-game avatars (rounded limbs, cylinder head with a real cartoon face, sculpted hair, clothes prints, shoes, accessories) — use avatar.js. Never go back to blocky() cubes for people.
- The MAIN CHARACTER IS DIFFERENT IN EVERY STORY: new name, new hair style + colour, new outfit, new accessory (avatar.js options: hairStyle spiky|spikyShort|swoop|bob|ponytail|afro|bald, hat cap|flatcap|beanie|tophat|helmet, headphones, backpack, glasses, freckles, mustache, shirtKind hoodie|shirt|cardigan|tee|dress|suit).
- Brighter, more vivid, more movement: world2.js look() + post() (grade, bloom, grain), rim light, moving camera on every shot (orb()/cam() with sway), squash on landings, particles, flashes.
- Story tone: a mix of FUNNY + MYSTERIOUS + heart-warming, with a twist ending. The user welcomes stories inspired by famous film/series genres (epic quest with a ring of power, a simulated world, robots rising, time travel, heists, monsters…) — retell the TROPE as an ORIGINAL Cubeville story: never use the real titles, character names, logos or copied plot beats.
- One complete standalone story per video, max 2 minutes (aim 75–100 s).
## v2 engine
- avatar.js: avatar(opts) → {g, legL, legR, armL, armR, headG, torsoG, setMood(m)}; moods neutral happy grin smirk wow scared shout angry determined wink sleep blink sad lookL lookR; pose2(ch, act, t, amt) adds press wave flail lunge lie sit holdUp lookDown tilt thumb + body bob; blinkMood(). rbox()/rboxGeo() rounded boxes, smat(), cvTex().
- world2.js: look('day'|'dawn'|'sunset'|'night'|'neon'), sunAt(x,z) (move shadows to a set), pl(i,…) pool of 5 point lights (lightsOff() each frame), attic() at x=-200, tunnel() at x=-400 (time tunnel, upd(t)), futureCity() at x=400 (neon towers, signs, hover cars, holo clock, upd(t)), robot({scale}) (visor(mode,t): eyes|happy|blink|scan, chest doors, cavPos()), toaster({old,twin}), post(C3,{filter,bloom,grain}), snapshot(w,h,setup) render-to-texture (photos/screens).
- Framing: 9:16 is narrow — head-and-shoulders needs orbit distance ~6.5–7 at fov 36, two-shots ~9–10. Aim the target ~0.4 above the eyes so faces sit below the caption block (CAPY 430). Keep cameras out of big models (the robot). Hair offsets are relative to the head centre.
- s02 "The toaster that pressed back" (88 s) is the v2 template: copy s02/, write script.json, tts, timeline, rewrite render(t).
## Stories
- s02 "The toaster that pressed back" (88 s): Milo (spiky orange hair, green hoodie, headphones) presses a DO NOT PRESS toaster in grandpa's attic → Cubeville 70 years ago → meets Leo, his 12-year-old grandpa, who presses his own new toaster → neon future, a giant robot says "You two are late", twin toaster, press together → home; grandpa winks "I told you not to press it". Moral: some rules exist because someone already broke them.
- s03 "The Glitch" (75 s, simulated-world genre, original names): pizza boy Zane sees the same bird twice, the bakery turns into green code, Nova (black coat) offers a glowing cube, he wakes in a machine hall of sleepers in glass cubes, trains (rooftop leaps, stops falling blocks), the Cleaner robot fires, he freezes the shots, sees the world as code and deletes the Cleaner; next morning same bird, but he's awake. User feedback on s02: story was boring; wants short stories with only the main events, better graphics, and NO characters clipping into each other.
- v3 engine adds: envLight() PMREM reflections (scene.environment), contact-shadow blob under avatars, coat shirtKind, code texture codeUpd()/codeMat + swapMat(group,on) (turn any object into green code), bird(), machineHall() (instanced pods), pixelBurst()/burstAt(), robot visor 'eye'/'eyeR'. Render is slower (~35 min for 75 s).

## RESEARCH 2026-12-03 evening (user sent craftee_films "My Power Is Zero" 998K likes, blockt4les "CHOCOLATE AND GOLD"; I browsed #robloxstory) — APPLY TO EVERY CUBEVILLE STORY
- VOICE (user rule): Cubeville narration = young energetic MALE narrator like craftee_films (measured pitch ~140 Hz). Use `bash ../male_voice.sh` (am_michael + pitch up). The female af_bella stays for the 2D motivational/imaginative reels only.
- STORY PATTERN of the viral ones (0.8–3M likes): title + first line "In this town, <strange rule>…" told in FIRST PERSON ("I"). Examples seen: everyone gets three wishes; superpower = first word you say; everyone has a power number, mine is zero; looking at the moon after midnight is forbidden; everyone is partying except me (burger stand on New Year's, 3M); when someone dies they get one more visit; everyone wakes at 100%, I wake at 1%; the ice-cream truck only comes at midnight. Structure: rule → why I'm different → funny everyday moments → mystery/turn → emotional or twist ending ("wait for the end"). 75–130 s.
- LOOK: classic smiling blocky faces are fine, but ENVIRONMENTS are rich (mall, burger stand, school, golden chocolate town), warm saturated cinematic light, shallow depth-of-field (blurred background), many background extras, props everywhere; camera close/low/over-shoulder, a NEW SHOT EVERY 2–3 s; on-screen notes/signs as story beats.
- CAPTIONS in those videos: ONE big word at a time, centre-lower, bold white with thick black outline, key words in yellow/blue. (Our rule still needs the Fusha Arabic line — keep it under the word.)
- The user's "show me first" rule: show him a still/preview of a new caption style before switching all videos to it.
