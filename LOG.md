# Published / scheduled
- reel_01 — "Nobody is coming to save you" (abandonment, rebuilt alone, don't open the door) — 2026-11-30 02:42 Baghdad
- reel_02 — "Knock again" (Colonel Sanders: broke at 65, $105 check, doors said no, ~150 countries; you're just scared to knock) — 2026-11-30 13:00 Baghdad
- reel_03 — "There is no wormhole" (dreams of a wormhole to a better self; better you is behind the wall of excuses; one hard day at a time) — 2026-11-30 18:00 Baghdad
- reel_04 — "Break the shadow" (ego: couldn't say sorry, lost friend/job/love, ego keeps you small, break it) — 2026-11-30 22:00 Baghdad

- reel_05 — "Future you" (time machine, two doors: the you who quit / didn't; grabs your collar: start today) — 2026-12-01 13:00 Baghdad (made in advance, af_bella)
- reel_06 — "The dragon of fear" (grows when you step back, shrinks to a lizard when you walk toward it) — 2026-12-01 18:00 Baghdad (made in advance, af_bella)
- reel_07 — "The pit" (climbing out, shadow hands = people mocking your change, crabs in a bucket; keep climbing) — moved to 2026-12-02 13:00 Baghdad (made in advance, af_bella)
- reel_08 — "Signal from a dead star" (sci-fi: 2091 signal from a star dead 3,000 years, one sentence of regret; their light still shines though they're gone; live now) — 2026-12-01 22:00 Baghdad (af_bella)

# Ideas queue
## Backlog
- Chinese bamboo: years of roots underground then grows fast ("You're not failing. You're growing roots.") — make it fantasy (a seed on a dead planet).
- Edison's 1914 factory fire at 67 ("a clean start") — fact-check first.

# Notes
- pipeline/reel_02 is the better template: scenes are driven by caption index (ST starts built from voice durations in timeline.json), Arabic auto-shrinks to fit, SFX helpers (knock, tick, ding, whoosh).
- reel_03/04 new shared tooling: pipeline/render.py <dir> stills|full (reads timeline.json, writes tl.js), pipeline/timeline.py <dir> "idx:extraGap,..." (voice durations -> starts), pipeline/sfx.py (music/SFX helpers + finalize mix: alarm, punch, shatter, rain, whisper, etc.). Copy pipeline/reel_04 as template (lib.js has the shared drawing code).
- reel_03 new visuals: figures with faces (eyes/mouth moods), hands, collar/belt; bedroom with moon window + lamp; animated wormhole; camera push-ins/shake (cam()); global 1.15 scene scale so visuals fill more of the frame; glass-shard shatter; brick wall of excuses falling; gold "better you" color.
- reel_04 new visuals: smoky shadow monster with red rim + red eyes, rain + city skyline, speech bubble that cracks, breaking heart/briefcase icons, cage bars, punch -> shatter + dawn glow. CAPY can be moved per scene when big visuals reach the caption area.
- Next idea to try: real parallax layers (foreground/background moving at different speeds) and a light-wipe transition.
- 2026-11-30: user picked the female voice af_bella (not af_heart). Use af_bella for every reel.
- reel_05/06/07 new: lib2.js (parallax city/mountain layers paraCity()/mountains(), lightWipe() transition, portal(), streaks(), bigDoor(), couch/phoneGlow/web, sun(), calendar()); dragon + lizard (reel_06), pit walls with parallax rock + shadow hands + crab bucket (reel_07). Keep big visuals below y≈900 (screen) so captions stay clean; labels go under the floor (BY+100).
- reel_08 new: RGB glitch() (getImageData band shifts), nebula(), starGlow(), signal waves(), lab screens with live waveforms, alien city silhouettes.
- RULE (user 2026-11-30): never waste a finished reel. If a reel is replaced or bumped, reschedule it to the next free slot — every design gets published.
