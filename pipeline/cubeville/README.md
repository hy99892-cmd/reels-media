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
