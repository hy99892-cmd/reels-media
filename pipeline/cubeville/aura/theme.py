# LOKI signature theme + shared sound helpers. Use theme3 + finalize3 (bottom of the file).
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
def theme(*a,**k): raise SystemExit('old theme removed (inaudible on phones): use MU=theme3(T,DROP,end) + finalize3(MU[:M.N],M,".",T-1.4,DROP), see loki_02/audio.py')
finalize2=theme

# ===== v3 (user 2027-01-01: "no music" — the old theme was almost only <80 Hz sub bass, inaudible on phone speakers) =====
# RULE: the melody must live in 250-4000 Hz. finalize3 levels the music by what a PHONE plays (high-pass 250 Hz), and prints the check.
def _hp(x,f=250): return ss.sosfiltfilt(ss.butter(3,f/(SR/2),'high',output='sos'),x)
def _hz(m): return 440*2**((m-69)/12)
def _saw(f,ln,det=.006,cut=2600,vib=0):
    n=int(ln*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for d in(-det,0,det):
        ph=np.cumsum(f*(1+d)*(1+vib*np.sin(2*np.pi*5.2*t)*np.clip(t/.25,0,1)))/SR
        for h in range(1,13):
            if f*h<9000: y+=np.sin(2*np.pi*h*(ph+d*37))/h
    return ss.sosfilt(ss.butter(2,cut/(SR/2),output='sos'),y)*.3
def lead(m,ln):  # brassy dark synth, the hook
    n=int(ln*SR); t=np.arange(n)/SR; return np.tanh(1.6*_saw(_hz(m),ln,vib=.006))*np.minimum(1,t/.02)*np.minimum(1,(ln-t)/.09)*(.65+.35*np.exp(-t*3))
def pluck(m,ln=.5): # short string-like pluck for the ostinato
    n=int(ln*SR); t=np.arange(n)/SR; return _saw(_hz(m),ln,.004,3200)*np.exp(-t*9)*np.minimum(1,t/.004)
def bell(m,ln=1.8):
    n=int(ln*SR); t=np.arange(n)/SR; f=_hz(m); return (np.sin(2*np.pi*f*t+2.2*np.exp(-t*5)*np.sin(2*np.pi*3.01*f*t))+.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*4))*np.exp(-t*2.6)*np.minimum(1,t/.003)*.5
def bass3(m,ln,gl=0): # 808 with strong overtones so small speakers show it
    x=e808(m,ln,gl); return x*.55+_hp(np.tanh(x*9)*.5,110)*.55
def kick3():
    n=int(.35*SR); t=np.arange(n)/SR; return np.tanh(2.5*np.sin(2*np.pi*np.cumsum(48+150*np.exp(-t*32))/SR))*np.exp(-t*10)+rng.standard_normal(n)*np.exp(-t*220)*.35
def theme3(T,DROP,end):
    """returns the music alone. quiet but melodic intro, full hook from DROP to `end`, soft piano/bell outro."""
    N={k:Mix(T) for k in('pad','ost','bell','lead','bass','drum')}; t0=DROP-np.ceil(DROP/bar)*bar; n=int((T-t0)/bar)+1
    roots=[45,41,48,40]; chords=[(57,60,64),(53,57,60),(55,60,64),(52,56,59)]              # Am F C E
    hook=[[(0,76,1),(1.5,77,.5),(2,76,1),(3,72,.5),(3.5,71,.5)],[(0,72,1.4),(1.5,69,.5),(2,72,1),(3,77,1)],[(0,76,1),(1.5,79,.5),(2,76,1),(3,74,.5),(3.5,72,.5)],[(0,71,1.9),(2,68,1),(3,71,1)]]
    for b in range(n):
        tb=t0+b*bar; c=chords[b%4]; r=roots[b%4]; big=DROP-.1<=tb<end; out=tb>=end
        add=lambda k,x,t,g: N[k].add(x,t,g) if 0<=t<T-1 else None
        tp=max(tb,0); ln=tb+bar-tp+.4
        if ln>.8 and tp<T-1:
            for m in c: add('pad',nt('string_ensemble_1',m,ln,.5,.35),tp,.5); add('pad',nt('string_ensemble_1',m+12,ln,.4,.35),tp,.35)
            if big or tb>DROP-4*bar:
                for m in c: add('pad',nt('choir_aahs',m+12,ln,.5,.35),tp,.7 if big else .35)
        for i in range(16 if big else 8):                                                      # ostinato
            tt=tb+i*(bar/(16 if big else 8)); m=(c[0],c[2],c[1]+12,c[2],c[0]+12,c[2],c[1]+12,c[1])[i%8]
            if not out: add('ost',pluck(m+(12 if big else 0)),tt,(.9 if i%4==0 else .55)*(1 if big else .8))
        for p,m,d in hook[b%4]:
            tt=tb+p*bt
            if big: add('lead',lead(m-12,d*bt*.95),tt,.8); add('lead',lead(m,d*bt*.95),tt,.35); add('bell',bell(m),tt,.35)
            else: add('bell',bell(m),tt,.6); add('bell',nt('acoustic_grand_piano',m,1.6,.9),tt,.9); add('bell',nt('acoustic_grand_piano',m-12,1.6,.7),tt,.6)
        if big:
            for p,g in((0,0),(1.5,0),(2.5,-5 if b%2 else 7)): add('bass',bass3(r-12,bt*1.3,g),tb+p*bt,.8); add('drum',kick3(),tb+p*bt,.8)
            add('drum',clap(),tb+2*bt,.9)
            for q in range(16): add('drum',hh(70 if q%4 else 35),tb+q*bt/4,.5 if q%2==0 else .3)
        elif not out: add('bass',bass3(r-12,bt*2.6),tb,.5); add('drum',kick3(),tb,.5); add('drum',kick3(),tb+2.5*bt,.35)
    w=dict(pad=.5,ost=.5,bell=.8,lead=1.,bass=.55,drum=.6); m=np.zeros(N['pad'].N)
    for k,M in N.items():
        x=C.reverb(M.m.astype(np.float32),.22) if k in('bell','lead','pad') else M.m
        a=np.abs(_hp(x))>1e-3; m+=x[:len(m)]/(np.sqrt(np.mean(_hp(x)[a]**2))+1e-9)*w[k]
    return m
def finalize3(mu,S,d,fade_at,drop,voice=.94,gap=.80,under=.40,sfx=.45):
    """mu=music, S=Mix with effects only. gap/under/sfx = loudness versus the voice AS HEARD ON A PHONE."""
    N=len(mu); q=np.arange(N); tl=json.load(open(f"{d}/timeline.json")); vo=np.zeros(N); e=np.zeros(N)
    for i,s in enumerate(tl['starts']):
        v,sr=sf.read(f"{d}/voice/l{i:02d}.wav"); v=ss.resample_poly(v,SR,sr) if sr!=SR else v; i0=int((s+.1)*SR); j=min(N,i0+len(v)); vo[i0:j]+=v[:j-i0]
        e[int(max(0,s-.05)*SR):int((s+tl['vo'][i]+.15)*SR)]=1
    vo=vo/np.max(np.abs(vo))*.9*voice; sp=e>.5; ref=np.sqrt(np.mean(_hp(vo)[sp]**2))
    def smooth(x,w): w=int(w*SR); c=np.cumsum(np.concatenate([[0],x])); return (c[np.minimum(N,q+w//2)]-c[np.maximum(0,q-w//2)])/w
    env=np.clip(smooth(e,.35),0,1); rm=np.sqrt(smooth(_hp(mu)**2,1.6))+1e-6; md=np.median(rm); mu=mu/np.maximum(rm,md*.15)*(np.clip(rm/md,.8,1.25))*ref
    fx=S.m[:N]; fr=np.sqrt(smooth(_hp(fx)**2,.3)); fx=fx/np.percentile(fr,97)*ref*sfx
    fade=np.ones(N); f0=int(fade_at*SR); fade[f0:]=np.linspace(1,0,N-f0)
    music=mu*(gap+(under-gap)*env)*fade; out=vo+music+fx*(1-.4*env)*fade
    out*=.16/np.sqrt(np.mean(out**2)); pk=np.abs(out); g=np.arange(0,N,256); lim=np.maximum(1,np.maximum.reduceat(pk,g)/.93); lim=np.maximum(lim,np.maximum(np.roll(lim,1),np.roll(lim,-1)))
    out=np.clip(out/np.interp(q,g,np.convolve(lim,np.ones(5)/5,'same')),-.97,.97); sf.write(f"{d}/mix.wav",np.stack([out,out],1),SR); sf.write("/tmp/music_only.wav",music,SR)
    ph=_hp(out); R=lambda a:round(float(20*np.log10(np.sqrt(np.mean(a**2))+1e-9)),1); body=q<f0
    print('PHONE dB: speech',R(ph[sp]),'| no-speech',R(ph[(env<.05)&body]),'| music alone in gaps',R(_hp(music)[(env<.05)&body]),'under speech',R(_hp(music)[sp]),'| full rms',R(out),'(music in gaps must be within ~6 dB of speech)')
