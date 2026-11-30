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
Use Kokoro voice `af_heart` (unless LOG.md Notes says the user picked another: af_bella / af_nicole). Speed ~0.88–0.95.
Tone stays the same: firm, experienced, fed up with the viewer, pushes and toughens them. No more am_michael.

## Content rule (user 2026-11-30): never boring
Prefer imaginative / fantasy stories (time travel, space, dragons, other worlds, giant symbolic creatures, dreams) — they pull more attention.
Every reel needs a strong visual hook in the first 2 seconds and a twist. Real stories only when they are surprising.
