import sys, json, soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("/home/claude/tools/kokoro-v1.0.onnx", "/home/claude/tools/voices-v1.0.bin")
lines = json.load(open(sys.argv[1])); out = sys.argv[2]; voice = sys.argv[3]; res = []
for i,(text,speed) in enumerate(lines):
    s, sr = k.create(text, voice=voice, speed=speed, lang="en-us")
    p = f"{out}/l{i:02d}.wav"; sf.write(p, s, sr); res.append(round(len(s)/sr,2))
print(res)
