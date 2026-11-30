# Published / scheduled
- reel_01 — "Nobody is coming to save you" (abandonment, rebuilt alone, don't open the door) — 2026-11-30 02:42 Baghdad
- reel_02 — "Knock again" (Colonel Sanders: broke at 65, $105 check, doors said no, ~150 countries; you're just scared to knock) — 2026-11-30 13:00 Baghdad
- reel_03 — "There is no wormhole" (dreams of a wormhole to a better self; better you is behind the wall of excuses; one hard day at a time) — 2026-11-30 18:00 Baghdad
- reel_04 — "Break the shadow" (ego: couldn't say sorry, lost friend/job/love, ego keeps you small, break it) — 2026-11-30 22:00 Baghdad

# Ideas queue
## Planned for 2026-12-01 (use these first, in this order: 13:00, 18:00, 22:00) — imaginative, female narrator
- Future you (13:00): a time machine throws you 10 years ahead; two doors, two future versions of you: one who quit (tired, empty room, phone) and one who didn't (strong, bright city). The strong one grabs your collar: "Go back. Start today." End: "Ten years from now, someone is either thanking you... or blaming you. It's you."
- The dragon of fear (18:00): a huge dragon guards the mountain where your dream is (glowing star). Every step back makes it bigger; when you walk toward it, it shrinks until it's a tiny lizard. End: "Fear feeds on distance. Walk toward it."
- The pit of hands (22:00): you climb out of a deep pit; shadow hands (people who mock your change — gym, study, quitting habits) pull you down, like crabs in a bucket. You climb anyway; at the top, sunrise. End: "If they pull you down, you were climbing. Keep climbing."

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
