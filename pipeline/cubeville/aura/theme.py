# LOKI signature theme + shared sound helpers. theme(M, T, DROP, end): intro until DROP (turning point), full beat until `end`, then outro.
import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *; import compose as C, json, numpy as np, scipy.signal as ss, soundfile as sf
rng=np.random.default_rng(4)
bpm=84; bt=60/bpm; bar=4*bt
def e808(m,ln,gl=0):
    n=int(ln*SR); t=np.arange(n)/SR; fr=440*2**((m-69)/12)*(1+1.6*np.exp(-t*38)); 
    if gl: fr*=2**(gl/12*np.clip((t-ln*.5)/(ln*.3),0,1))
    x=np.sin(2*np.pi*np.cumsum(fr)/SR); return np.tanh(x*2.4)*np.exp(-t*1.5)*np.minimum(1,(ln-t)/.06)*.6
def clap():
    n=int(.35*SR); t=np.arange(n)/SR; b,a=ss.butter(2,[900/(SR/2),7000/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*(np.exp(-t*20)+.6*np.exp(-np.abs(t-.012)*400))*.5
def hh(d=60):
    n=int(.09*SR); t=np.arange(n)/SR; b,a=ss.butter(2,8000/(SR/2),'high'); return ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-t*d)*.25
def nt(i,m,d,v,a=.01): return C.note(i,m,d,v,a)
def step():
    n=int(.3*SR); t=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-t*24)*.9+np.sin(2*np.pi*62*t)*np.exp(-t*22)*.7
def theme(M,T,DROP,end):
    END=end; t0=DROP-np.ceil(DROP/bar)*bar
    prog=[33,33,29,28]; mot=[69,72,76,75,72,69,68,64]   # A minor, dark
    n=int((T-t0)/bar)+1
    for b in range(n):
        tb=t0+b*bar; r=prog[b%4]; big=tb>=DROP-.1; end=tb>=END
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
    M.add(riser(2.2),DROP-2.2,.45); M.add(boom(),DROP,.9)
def finalize2(M,d,fade_at,base=.5,silent_gain=1.2,voice=.94):
    """music = base*1.2 in silence, ducked to the old level (base*.45) under speech; voice ~15% softer than loki_01 (.166 → .14 rms)."""
    N=M.N; fade=np.ones(N); fs=int(fade_at*SR); fade[fs:]=np.linspace(1,0,N-fs); mix=ss.lfilter(*ss.butter(2,9000/(SR/2)),M.m*fade)
    tl=json.load(open(f"{d}/timeline.json")); vo=np.zeros(N)
    for i,s in enumerate(tl['starts']):
        v,sr=sf.read(f"{d}/voice/l{i:02d}.wav"); v=ss.resample_poly(v,SR,sr) if sr!=SR else v; i0=int((s+.1)*SR); j=min(N,i0+len(v)); vo[i0:j]+=v[:j-i0]
    vo=vo/np.max(np.abs(vo))*.9*voice; e=np.zeros(N)
    for s,l in zip(tl['starts'],tl['vo']): e[int(max(0,s-.05)*SR):int((s+l+.15)*SR)]=1
    k=int(.35*SR); c=np.cumsum(np.concatenate([[0],e])); q=np.arange(N); e=(c[np.minimum(N,q+k//2)]-c[np.maximum(0,q-k//2)])/k
    # leveler: music sits at a fixed loudness (loki_01 silent gaps were .058 rms → x1.2 = .070), ducked under speech
    w=int(1.2*SR); p=np.cumsum(np.concatenate([[0],mix**2])); rm=np.sqrt((p[np.minimum(N,q+w//2)]-p[np.maximum(0,q-w//2)])/w)+1e-6; ref=np.median(rm[int(2*SR):int(-3*SR)]); lv=np.clip((ref/rm)**.6,.5,2.2)
    mu=mix*lv/ref*(.058*silent_gain); hi=1.0; lo=.5; out=vo+mu*(hi+(lo-hi)*np.clip(e,0,1)); pk=np.abs(out); lim=np.maximum(1,np.maximum.reduceat(pk,np.arange(0,N,512))/.95); out=np.clip(out/np.interp(q,np.arange(0,N,512),np.convolve(lim,np.ones(5)/5,'same')),-.97,.97)
    sf.write(f"{d}/mix.wav",np.stack([out,out],1),SR); a=e>.9; print('rms speech',round(float(np.sqrt(np.mean(out[a]**2))),3),'silence',round(float(np.sqrt(np.mean(out[~a]**2))),3))
