# Published / scheduled
- reel_01 — "Nobody is coming to save you" (abandonment, rebuilt alone, don't open the door) — 2026-11-30 02:42 Baghdad
- reel_02 — "Knock again" (Colonel Sanders: broke at 65, $105 check, doors said no, ~150 countries; you're just scared to knock) — 2026-11-30 13:00 Baghdad
- reel_03 — "There is no wormhole" (dreams of a wormhole to a better self; better you is behind the wall of excuses; one hard day at a time) — 2026-11-30 18:00 Baghdad
- reel_04 — "Break the shadow" (ego: couldn't say sorry, lost friend/job/love, ego keeps you small, break it) — 2026-11-30 22:00 Baghdad

# Ideas queue
## Planned for 2026-12-01 (use these first, in this order: 13:00, 18:00, 22:00)
- Chinese bamboo (13:00): seed planted, watered for years, nothing shows; underground roots grow; then it shoots up fast. Viewer: 'everyone sees you as failing'. End: "You're not failing. You're growing roots." (state the bamboo facts loosely/verify: Moso bamboo grows very fast once it emerges)
- Crab bucket (18:00): crabs in a bucket pull down any crab that tries to climb out = people who mock you when you start changing (gym, studying, quitting bad habits). End: "If they pull you down, you were climbing. Keep climbing."
- Edison's fire (22:00): Dec 1914, aged 67, his West Orange factory burned; per his son's account he said it burned up their mistakes so they could start fresh, and he rebuilt. Fact-check details before using. End: "Your fire isn't the end. It's a clean start."

# Notes
- pipeline/reel_02 is the better template: scenes are driven by caption index (ST starts built from voice durations in timeline.json), Arabic auto-shrinks to fit, SFX helpers (knock, tick, ding, whoosh).
- reel_03/04 new shared tooling: pipeline/render.py <dir> stills|full (reads timeline.json, writes tl.js), pipeline/timeline.py <dir> "idx:extraGap,..." (voice durations -> starts), pipeline/sfx.py (music/SFX helpers + finalize mix: alarm, punch, shatter, rain, whisper, etc.). Copy pipeline/reel_04 as template (lib.js has the shared drawing code).
- reel_03 new visuals: figures with faces (eyes/mouth moods), hands, collar/belt; bedroom with moon window + lamp; animated wormhole; camera push-ins/shake (cam()); global 1.15 scene scale so visuals fill more of the frame; glass-shard shatter; brick wall of excuses falling; gold "better you" color.
- reel_04 new visuals: smoky shadow monster with red rim + red eyes, rain + city skyline, speech bubble that cracks, breaking heart/briefcase icons, cage bars, punch -> shatter + dawn glow. CAPY can be moved per scene when big visuals reach the caption area.
- Next idea to try: real parallax layers (foreground/background moving at different speeds) and a light-wipe transition.
