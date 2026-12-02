# Cubeville — daily blocky 3D series (user request 2026-12-02)
Third daily reel (21:00; Thu/Fri the 21:00 one): colorful blocky 3D (voxel / "cube people" look — ORIGINAL characters, never Minecraft/Roblox branding or characters).
Every episode is set in the same strange city, CUBEVILLE: secrets hundreds of years old, curses, a hero breaking a curse in a strange way, discoveries.
Recurring hero: KAI (blue shirt, brown hair) — the only one who remembers. End each episode with a hook to the next ("Follow for part N").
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
- ep01 "The clock that stopped" (Cubeville, clock stuck at 11:59 for 300 years, time loop, Kai finds the clock's heart — a glowing cube — under the fountain; midnight strikes; the cube whispers a name) — made 2026-12-02, waiting for user approval.
