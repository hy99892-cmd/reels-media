"""Soundtrack for a kids short: music per scene + SFX cues + cartoon gibberish voices.
usage: python3 audio.py story.json out.wav
No real speech: characters 'talk' in a cute babble (pitch/timbre per character); the story is told by captions."""
import json, sys, hashlib, wave
import numpy as np
from scipy.signal import butter, lfilter

SR = 44100
story = json.load(open(sys.argv[1])); OUT = sys.argv[2]
DUR = story["scenes"][-1]["end"]; N = int(SR * DUR)
mus = np.zeros(N); sfx = np.zeros(N); vox = np.zeros(N)
rng = np.random.default_rng(int(hashlib.md5(json.dumps(story).encode()).hexdigest()[:8], 16))

def env(n, a=0.005, d=0.3):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def put(buf, start, w, vol=1.0):
    s = int(start * SR); e = min(N, s + len(w))
    if 0 <= s < N: buf[s:e] += w[:e - s] * vol
def tone(f, dur, kind="sine", d=0.3):
    n = int(dur * SR); t = np.arange(n) / SR
    if kind == "sine": w = np.sin(2*np.pi*f*t)
    elif kind == "tri": w = 2/np.pi*np.arcsin(np.sin(2*np.pi*f*t))
    elif kind == "pluck": w = np.sin(2*np.pi*f*t) + 0.4*np.sin(4*np.pi*f*t) + 0.15*np.sin(6*np.pi*f*t)
    elif kind == "bell": w = np.sin(2*np.pi*f*t) + 0.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*4)
    elif kind == "square": w = np.sign(np.sin(2*np.pi*f*t)) * 0.5
    return w * env(n, 0.005, d)
def sweep(f0, f1, dur, d=1.0, kind="sine"):
    n = int(dur * SR); f = np.geomspace(max(f0, 1), max(f1, 1), n); ph = 2*np.pi*np.cumsum(f)/SR
    w = np.sin(ph) if kind == "sine" else np.sign(np.sin(ph))*0.5
    return w * env(n, 0.01, d)
def noise(dur, d=0.2, lo=None, hi=None):
    n = int(dur*SR); w = rng.standard_normal(n)
    if lo or hi:
        b, a = butter(2, [x / (SR/2) for x in ((lo or 40), (hi or 15000))], btype="band"); w = lfilter(b, a, w) * 3
    return w * env(n, 0.004, d)
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)
def kick(): return sweep(140, 45, 0.25, 0.12) * 1.2

# ---------------- MUSIC THEMES ----------------
def theme(name, a, b):
    t = a + 0.05; i = 0
    if name in ("happy", "silly", "finale"):
        bpm = {"happy": 124, "silly": 140, "finale": 132}[name]; st = 60/bpm/2
        mel = {"happy": [72,76,79,76,74,72,74,76,79,81,79,76,74,76,72,0],
               "silly": [72,0,79,72,0,79,77,76,74,0,71,74,79,0,67,0],
               "finale": [72,74,76,79,76,79,81,84,79,76,74,76,72,74,72,0]}[name]
        bass = [48,48,55,55,53,53,55,55]
        while t < b - 0.2:
            m = mel[i % 16]
            if m: put(mus, t, tone(NOTE(m), 0.35, "square" if name == "silly" else "pluck", 0.16), 0.10 if name == "silly" else 0.15)
            if i % 2 == 0: put(mus, t, tone(NOTE(bass[(i//2) % 8]), 0.5, "tri", 0.3), 0.22); put(mus, t, kick(), 0.22)
            else: put(mus, t, noise(0.05, 0.03, 4000, 12000), 0.05)
            t += st; i += 1
    elif name == "mystery":
        mb = [69,72,76,72,69,71,74,71,68,71,76,71,69,72,76,79]
        put(mus, a, tone(NOTE(45), b - a, "sine", (b - a) * 1.5), 0.16)
        while t < b - 0.2: put(mus, t, tone(NOTE(mb[i % 16] + 12), 0.6, "bell", 0.5), 0.09); t += 0.42; i += 1
    elif name == "suspense":
        put(mus, a, tone(NOTE(52), b - a, "sine", (b - a)), 0.1)
        while t < b - 0.2: put(mus, t, tone(NOTE(40), 0.35, "tri", 0.25), 0.25); t += 0.43
    elif name == "dreamy":
        ch = [[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,67]]
        while t < b - 0.2:
            m = ch[(i // 8) % 4][i % 4] + 12
            put(mus, t, tone(NOTE(m), 1.0, "bell", 0.8), 0.08); t += 0.3; i += 1
        put(mus, a, tone(NOTE(48), b - a, "sine", b - a), 0.12)
    elif name == "sad":
        mel = [64,62,60,59,57,59,60,0]
        while t < b - 0.2:
            if mel[i % 8]: put(mus, t, tone(NOTE(mel[i % 8]), 0.9, "sine", 0.6), 0.12)
            t += 0.55; i += 1
for sc in story["scenes"]:
    theme(sc.get("music", "happy"), sc["start"], sc["end"])

# ---------------- SFX LIBRARY ----------------
def sfx_named(name):
    if name == "sting": return [(sweep(900, 300, 0.5, 0.4, "sq"), 0.25), (tone(NOTE(48), 0.8, "tri", 0.6), 0.5)]
    if name == "boing": return [(sweep(180, 900, 0.35, 0.3), 0.4)]
    if name == "pop": return [(sweep(500, 1400, 0.08, 0.05), 0.4)]
    if name == "whoosh": return [(noise(0.6, 0.35, 300, 3000), 0.5)]
    if name == "steps": return [(noise(0.05, 0.02, 200, 2000), 0.3) for _ in range(1)]
    if name == "ding": return [(tone(NOTE(88), 0.8, "bell", 0.6), 0.25)]
    if name == "chime": return [(tone(NOTE(m), 0.6, "bell", 0.5), 0.18) for m in (72, 76, 79, 84, 88)]
    if name == "sparkle": return [(tone(NOTE(90 + k), 0.2, "bell", 0.15), 0.08) for k in range(8)]
    if name == "tick": return [(tone(2000, 0.04, "sine", 0.02), 0.25)]
    if name == "heartbeat": return [(tone(55, 0.15, "sine", 0.08), 0.6)]
    if name == "stomp": return [(sweep(160, 60, 0.22, 0.1), 0.5)]
    if name == "slide": return [(sweep(300, 1200, 0.6, 0.6), 0.25)]
    if name == "slide_down": return [(sweep(1200, 250, 0.7, 0.7), 0.25)]
    if name == "splash": return [(noise(0.8, 0.3, 500, 8000), 0.4)]
    if name == "crash": return [(noise(1.0, 0.4, 100, 6000), 0.6), (sweep(200, 50, 0.4, 0.2), 0.5)]
    if name == "honk": return [(tone(233, 0.35, "square", 0.3), 0.3), (tone(277, 0.35, "square", 0.3), 0.2)]
    if name == "drumroll": return [(noise(0.03, 0.02, 100, 3000), 0.35)]
    if name == "sad_trombone": return [(sweep(f, f * 0.94, 0.45 if k < 3 else 1.0, 0.5, "sq"), 0.2) for k, f in enumerate([311, 294, 277, 262])]
    if name == "magic": return [(sweep(400, 2400, 0.8, 0.6), 0.15)] + [(tone(NOTE(84 + k*2), 0.3, "bell", 0.3), 0.1) for k in range(5)]
    if name == "creak": return [(sweep(300, 180, 0.9, 0.6, "sq"), 0.08)]
    if name == "bell": return [(tone(NOTE(81), 1.2, "bell", 0.9), 0.3)]
    if name == "rumble": return [(noise(1.2, 0.6, 30, 200), 0.8)]
    if name == "zap": return [(sweep(2000, 200, 0.25, 0.2, "sq"), 0.2)]
    if name == "snore": return [(noise(0.8, 0.5, 80, 600) * np.sin(np.linspace(0, np.pi, int(0.8*SR))), 0.4)]
    if name == "gulp": return [(sweep(500, 150, 0.15, 0.1), 0.5)]
    if name == "burp": return [(sweep(120, 90, 0.5, 0.4, "sq") * (1 + 0.5*np.sin(np.arange(int(0.5*SR))/SR*2*np.pi*30)), 0.3)]
    if name == "laugh": return [(sweep(700, 500, 0.12, 0.1), 0.25)]
    if name == "rocket": return [(noise(2.0, 1.2, 60, 1500), 0.7)]
    return []
REPEAT = {"steps": (0.22, 8), "drumroll": (0.04, 40), "tick": (0.45, 1), "heartbeat": (0.5, 1), "laugh": (0.16, 5), "sparkle": (0.12, 1), "chime": (0.09, 1), "sad_trombone": (0.45, 1)}
for cue in story.get("sfx", []):
    name = cue["name"]; parts = sfx_named(name); vol = cue.get("vol", 1.0)
    step, count = REPEAT.get(name, (0, 1)); count = cue.get("count", count)
    if name in ("sparkle", "chime", "sad_trombone"):
        for k, (w, v) in enumerate(parts): put(sfx, cue["t"] + k * step, w, v * vol)
        continue
    for r in range(count):
        for w, v in parts:
            put(sfx, cue["t"] + r * step, w, v * vol)

# ---------------- CARTOON GIBBERISH VOICES ----------------
VOICE = {  # base pitch Hz, timbre, syllable length
    "cat": (520, "saw", 0.11), "puppy": (400, "saw", 0.12), "elephant": (165, "saw", 0.15), "bunny": (640, "saw", 0.10),
    "frog": (240, "square", 0.13), "chick": (820, "saw", 0.09), "fridge": (290, "square", 0.13), "shadow": (135, "whisper", 0.15),
}
FORMANTS = [(800, 1200), (500, 1900), (300, 2300), (500, 900), (350, 800)]  # a e i o u
def bp(x, lo, hi):
    b, a = butter(2, [lo / (SR/2), min(hi, SR/2 - 100) / (SR/2)], btype="band"); return lfilter(b, a, x)
def syllable(f0, dur, timbre, vowel, glide):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 + glide * t / dur) * (1 + 0.02 * np.sin(2*np.pi*6*t))
    ph = 2*np.pi*np.cumsum(f)/SR
    if timbre == "whisper": src = rng.standard_normal(n) * 0.6 + 0.4 * np.sin(ph)
    elif timbre == "square": src = np.sign(np.sin(ph)) * 0.6 + 0.3 * np.sin(2*ph)
    else: src = sum(np.sin(k * ph) / k for k in range(1, 9))
    F1, F2 = FORMANTS[vowel]; k = f0 / 300
    y = bp(src, F1 * k * 0.7, F1 * k * 1.3) + 0.7 * bp(src, F2 * k * 0.8, F2 * k * 1.2) + 0.15 * src
    e = np.minimum(1, t / 0.012) * np.minimum(1, (dur - t) / 0.03).clip(0, 1)
    return y * e
for L in story["lines"]:
    who = L["who"]
    if who == "narrator":
        put(sfx, L["t"] - 0.05, tone(NOTE(84), 0.4, "bell", 0.3), 0.06)   # soft storybook ding
        continue
    a = story["actors"].get(who, {}); typ = a.get("type", "cat")
    base, timbre, sl = VOICE.get(typ, (400, "saw", 0.12)); base = a.get("voice_pitch", base)
    mood = L.get("mood", "normal")
    if mood == "excited": base *= 1.15; sl *= 0.85
    if mood == "sad": base *= 0.85; sl *= 1.25
    if mood == "angry": base *= 0.9; sl *= 0.8
    if mood == "whisper": timbre = "whisper"
    dur = L.get("dur") or round(max(1.3, len(L["text"].split()) * 0.5), 2)
    t = L["t"]; end = t + dur; i = 0; text = L["text"]
    while t < end - 0.05:
        d = sl * rng.uniform(0.75, 1.3); last = t + d >= end - 0.05
        glide = 0.35 if (last and ("?" in text or "!" in text)) else (-0.25 if mood == "sad" else rng.uniform(-0.15, 0.15))
        w = syllable(base * rng.uniform(0.85, 1.25), d, timbre, int(rng.integers(0, 5)), glide)
        put(vox, t, w / (np.abs(w).max() + 1e-6), 0.55 if mood != "angry" else 0.7)
        t += d + rng.uniform(0.015, 0.05) + (0.12 if rng.random() < 0.12 else 0); i += 1

# ---------------- MIX ----------------
venv = np.convolve(np.abs(vox), np.ones(4410) / 4410, mode="same")
duck = 1 - 0.55 * np.clip(venv * 10, 0, 1)
mix = mus * duck * 0.9 + sfx * 0.85 + vox * 0.9
fade = int(1.0 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
mix = np.tanh(mix * 1.1) / np.tanh(1.1) * 0.92
with wave.open(OUT, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
print("audio ok", round(DUR, 2), "s")
