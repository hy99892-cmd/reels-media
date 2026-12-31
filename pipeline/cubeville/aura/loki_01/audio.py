# original dark AURA beat (no samples from anyone): 84 bpm half-time 808 + low choir/strings + piano motif, lamps, footsteps, voice
import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *; import compose as C, json, numpy as np, scipy.signal as ss
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T); rng=np.random.default_rng(4)
bpm=84; bt=60/bpm; bar=4*bt; DROP=ST[6]-.05; t0=DROP-np.ceil(DROP/bar)*bar
def e808(m,ln,gl=0):
    n=int(ln*SR); t=np.arange(n)/SR; fr=440*2**((m-69)/12)*(1+1.6*np.exp(-t*38)); 
    if gl: fr*=2**(gl/12*np.clip((t-ln*.5)/(ln*.3),0,1))
    x=np.sin(2*np.pi*np.cumsum(fr)/SR); return np.tanh(x*2.4)*np.exp(-t*1.5)*np.minimum(1,(ln-t)/.06)*.6
def clap():
    n=int(.35*SR); t=np.arange(n)/SR; b,a=ss.butter(2,[900/(SR/2),7000/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*(np.exp(-t*20)+.6*np.exp(-np.abs(t-.012)*400))*.5
def hh(d=60):
    n=int(.09*SR); t=np.arange(n)/SR; b,a=ss.butter(2,8000/(SR/2),'high'); return ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-t*d)*.25
def nt(i,m,d,v,a=.01): return C.note(i,m,d,v,a)
prog=[33,33,29,28]; mot=[69,72,76,75,72,69,68,64]   # A minor, dark
n=int((T-t0)/bar)+1
for b in range(n):
    tb=t0+b*bar; r=prog[b%4]; big=tb>=DROP-.1; end=tb>=ST[9]+1.6
    for m,v in((r+24,.34),(r+31,.26),(r+36,.2)):
        if tb>=0: M.add(nt('string_ensemble_1',m,bar+.4,v,.5),tb,.55 if big else .38); 
        if big and not end: M.add(nt('choir_aahs',m+12,bar+.4,v,.4),tb,.55)
    for i in range(8):
        tt=tb+i*bt/2
        if tt<.2 or tt>T-1.5: continue
        if i in(0,1,3,4,6) : M.add(nt('acoustic_grand_piano',mot[(i+b*3)%8]+(0 if big else -12),1.2,.5),tt,.34)
        if big and not end:
            for q in range(2 if i not in(3,7) else 3): M.add(hh(),tt+q*bt/(4 if i not in(3,7) else 6),.35)
    if tb>=0:
        if big and not end:
            M.add(e808(r,bt*1.4),tb,.85); M.add(e808(r,bt*.9),tb+1.5*bt,.6); M.add(e808(r,bt*1.3,-5 if b%2 else 7),tb+2.5*bt,.7); M.add(clap(),tb+2*bt,.55)
        elif not end: M.add(e808(r,bt*2.5),tb,.42)
def zap(g):  # lamp dying: buzz + thunk
    n=int(.4*SR); t=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*100*t))*(rng.random(n)>.4)*(t<.16)*.2; b,a=ss.butter(2,3000/(SR/2)); return (ss.lfilter(b,a,x)+np.sin(2*np.pi*70*t)*np.exp(-t*18)*.7)*g
for j in range(10): M.add(zap(.35+.06*j),1.5+j*.36+.3,.55); M.add(zap(.3),ST[9]+.9+j*.22,.35)
def step():
    n=int(.3*SR); t=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-t*24)*.9+np.sin(2*np.pi*62*t)*np.exp(-t*22)*.7
k=.51
while k<T-1.2:
    if k>5: M.add(step(),k,.5 if ST[2]-.2<k<ST[3] or ST[5]<k<ST[6] else .3)
    k+=1.02
M.add(riser(2.2),DROP-2.2,.45); M.add(boom(),DROP,.9); M.add(boom(),ST[8]+.75,.9); M.add(whoosh(.8),ST[7]-.2,.4); M.add(boom(),ST[4],.5)
finalize(M,'.',T-1.4,music=.5,duckamt=.55)
