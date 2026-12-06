# compose.py — sample-based cinematic score for the 2D reels (real piano/strings/cello/choir/horns/timpani, FluidR3_GM samples).
# usage: python3 compose.py <seconds> <seed> <out.wav> [mood]   mood: epic (default) | tender | dark
# Every seed gives a different key, tempo, progression, piano pattern and arrangement, so reels never share one loop.
import sys, os, subprocess, numpy as np, random
SR = 44100; SF = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sf')
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
_cache = {}
def load(inst, note):
    k = (inst, note)
    if k not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{SF}/{inst}/{note}.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout
        _cache[k] = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    return _cache[k]
def midi_of(n): return 12 * (int(n[-1]) + 1) + NAMES[n[0]]
AVAIL = {}
def avail(inst):
    if inst not in AVAIL: AVAIL[inst] = sorted((midi_of(f[:-4]), f[:-4]) for f in os.listdir(f'{SF}/{inst}') if f.endswith('.mp3'))
    return AVAIL[inst]
def note(inst, m, dur, vel=.8, attack=.005):
    base, name = min(avail(inst), key=lambda a: abs(a[0] - m)); x = load(inst, name); r = 2 ** ((m - base) / 12)
    idx = np.arange(0, len(x) - 1, r); y = np.interp(idx, np.arange(len(x)), x)
    n = min(len(y), int((dur + .6) * SR)); y = y[:n].copy()
    a = max(1, int(attack * SR)); y[:a] *= np.linspace(0, 1, a)
    rel = min(n, int(.6 * SR)); y[-rel:] *= np.linspace(1, 0, rel) ** 1.5
    return y * vel
class Track:
    def __init__(s, sec): s.b = np.zeros(int((sec + 4) * SR), np.float32)
    def add(s, y, t, pan=0.0):
        i = int(t * SR); j = min(len(s.b), i + len(y)); s.b[i:j] += y[:j - i]
def reverb(x, amt=.25):
    out = x.copy()
    for d, g in [(.029, .5), (.037, .45), (.041, .42), (.053, .38), (.067, .33), (.079, .3), (.097, .26), (.113, .22)]:
        k = int(d * SR); y = np.zeros_like(x)
        for rep in range(1, 14):
            o = k * rep * 3
            if o >= len(x): break
            y[o:] += x[:-o] * (g ** rep)
        out += y * amt / 3
    return out
PROGS = {  # scale degrees (minor key, 0 = tonic), triads built from the natural minor scale
    'epic': [[0, 5, 2, 6], [0, 3, 5, 4], [5, 6, 0, 0], [0, 6, 5, 6], [5, 3, 0, 4], [0, 2, 6, 3], [3, 5, 6, 0]],
    'tender': [[5, 3, 0, 4], [0, 5, 3, 6], [3, 0, 4, 5], [5, 6, 2, 0]],
    'dark': [[0, 0, 5, 4], [0, 1, 0, 6], [0, 5, 1, 4]]}
MINOR = [0, 2, 3, 5, 7, 8, 10]
def chord(root, deg):  # midi notes of a triad on scale degree
    return [root + MINOR[(deg + i) % 7] + 12 * ((deg + i) // 7) for i in (0, 2, 4)]
def compose(sec, seed, mood='epic'):
    rnd = random.Random(seed); bpm = rnd.choice([72, 76, 80, 84, 88, 92]); beat = 60 / bpm; bar = beat * 4
    root = 45 + rnd.randrange(0, 9)  # A2..F3
    prog = rnd.choice(PROGS[mood]); prog2 = rnd.choice(PROGS[mood]); pat = rnd.choice(['arp_up', 'arp_wave', 'broken', 'pulse8', 'waltz'])
    T = {k: Track(sec) for k in ['piano', 'pad', 'cello', 'bass', 'choir', 'horn', 'timp', 'cel', 'pizz']}
    nb = int(sec / bar) + 1
    # sections: intro (piano alone) → build (cello ostinato + pad) → peak (choir, horns, timpani) → outro
    i1 = max(2, int(nb * .22)); i2 = max(i1 + 2, int(nb * .55)); i3 = max(i2 + 2, nb - 2)
    for b in range(nb):
        t0 = b * bar; sec_ = 0 if b < i1 else 1 if b < i2 else 2 if b < i3 else 3
        deg = (prog if (b // 4) % 2 == 0 or sec_ < 2 else prog2)[b % 4]; ch = chord(root, deg); top = [n + 12 for n in ch]
        pv = [.55, .5, .42, .4][sec_]
        # piano pattern
        if pat == 'arp_up': seq = [ch[0], ch[1], ch[2], top[0], ch[0] + 12, top[1], top[2], top[1]]
        elif pat == 'arp_wave': seq = [ch[0], ch[2], top[0], top[1], top[2], top[1], top[0], ch[2]]
        elif pat == 'broken': seq = [ch[0], top[0], ch[2], top[1], ch[1] + 12, top[0], ch[2], top[2]]
        elif pat == 'pulse8': seq = [top[0], top[1], top[2], top[1]] * 2
        else: seq = [ch[0], top[0], top[1], ch[0] + 7, top[0], top[2], top[1], top[0]]
        step = bar / 8
        for i, m in enumerate(seq):
            if sec_ == 3 and i > 3: break
            T['piano'].add(note('acoustic_grand_piano', m + 12, step * 2, pv * (1.0 if i % 4 == 0 else .7) * rnd.uniform(.85, 1.05)), t0 + i * step + rnd.uniform(0, .012))
        if sec_ == 0 and b % 2 == 0: T['cel'].add(note('celesta', top[2] + 12, bar, .18), t0 + bar * .5)
        if sec_ >= 1 and sec_ < 3:
            for half in (0, 1):  # sustained strings pad, re-bowed each half bar for length
                for m in ch: T['pad'].add(note('string_ensemble_1', m + 12, bar / 2 + .5, .28 if sec_ == 1 else .36, attack=.25), t0 + half * bar / 2)
            # cello ostinato in 8ths
            for i in range(8): T['cello'].add(note('cello', ch[0] + (12 if i % 4 == 2 else 0), step * 1.6, .5 if i % 2 == 0 else .36), t0 + i * step)
            T['bass'].add(note('contrabass', ch[0] - 12, bar, .55, attack=.03), t0)
        if sec_ == 1 and b % 2 == 1:
            for i in (0, 3, 6): T['pizz'].add(note('pizzicato_strings', top[i // 3 % 3], step, .35), t0 + i * step)
        if sec_ == 2:
            for m in top: T['choir'].add(note('choir_aahs', m, bar + .3, .3, attack=.35), t0)
            T['horn'].add(note('french_horn', ch[0] + 12, bar * .5, .45, attack=.08), t0); T['horn'].add(note('french_horn', ch[2], bar * .5, .4, attack=.08), t0 + bar / 2)
            for i, v in [(0, .9), (3, .5), (4, .7), (6, .45), (7, .55)]: T['timp'].add(note('timpani', root - 12 + (7 if i == 4 else 0), step * 2, v), t0 + i * step)
        if sec_ == 3:
            for m in ch: T['pad'].add(note('string_ensemble_1', m + 12, bar, .22, attack=.5), t0)
        if b == i2 - 1:  # timpani roll into the peak
            for k in range(16): T['timp'].add(note('timpani', root - 12, .2, .15 + .5 * k / 16), t0 + bar / 2 + k * bar / 32)
    mixw = {'piano': 1.0, 'pad': .8, 'cello': .65, 'bass': .7, 'choir': .7, 'horn': .6, 'timp': .7, 'cel': .8, 'pizz': .7}
    L = np.zeros_like(T['piano'].b); Rr = np.zeros_like(L)
    pans = {'piano': -.15, 'pad': .2, 'cello': -.35, 'bass': 0, 'choir': .3, 'horn': -.25, 'timp': 0, 'cel': .4, 'pizz': .35}
    for k, tr in T.items():
        p = pans[k]; L += tr.b * mixw[k] * (1 - p) / 2 * 2; Rr += tr.b * mixw[k] * (1 + p) / 2 * 2
    L, Rr = reverb(L, .35), reverb(Rr, .35)
    n = int(sec * SR); st = np.stack([L[:n], Rr[:n]], 1)
    f = int(2.5 * SR); st[-f:] *= np.linspace(1, 0, f)[:, None]; st[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))[:, None]
    st = np.tanh(st / (np.abs(st).max() + 1e-9) * 1.4) * .7
    return st, dict(bpm=bpm, root=root, prog=prog, pattern=pat)
if __name__ == '__main__':
    sec, seed, out = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; mood = sys.argv[4] if len(sys.argv) > 4 else 'epic'
    st, info = compose(sec, seed, mood); import scipy.io.wavfile as w; w.write(out, SR, (st * 32767).astype(np.int16)); print(info)
