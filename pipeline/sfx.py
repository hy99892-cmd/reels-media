import numpy as np, soundfile as sf, scipy.signal as ss, json
SR=44100
class Mix:
    def __init__(s,T): s.T=T; s.N=int(SR*T); s.m=np.zeros(s.N)
    def add(s,sig,start,gain=1.0):
        i=int(start*SR)
        if i>=s.N or i<0: return
        j=min(s.N,i+len(sig)); s.m[i:j]+=sig[:j-i]*gain
def f(n): return 440*2**((n-69)/12)
def env(a,d,length):
    n=int(length*SR); e=np.ones(n); A=max(1,int(a*SR)); D=max(1,int(d*SR))
    e[:A]=np.linspace(0,1,A); e[-D:]*=np.linspace(1,0,D); return e
def pad(notes,length,bright=0.0):
    n=int(length*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for m in notes:
        for det in (-0.08,0.08):
            fr=f(m)*2**(det/12); s+=np.sin(2*np.pi*fr*tt)+0.35*np.sin(2*np.pi*2*fr*tt)+bright*0.25*np.sin(2*np.pi*3*fr*tt)
    s*=env(1.0,1.2,length)*(1+0.15*np.sin(2*np.pi*0.25*tt)); return s/len(notes)/2
def piano(m,length=2.5):
    n=int(length*SR); tt=np.arange(n)/SR; fr=f(m)
    s=sum(np.sin(2*np.pi*fr*k*tt)*np.exp(-tt*(2.2+k))/k**1.3 for k in range(1,6)); return s*np.minimum(1,tt/0.005)
def boom(fr0=90):
    n=int(1.8*SR); tt=np.arange(n)/SR; fr=fr0*np.exp(-tt*2)+35
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*2.5)+np.random.randn(n)*np.exp(-tt*25)*0.3
def heart():
    n=int(.6*SR); tt=np.arange(n)/SR; s=np.sin(2*np.pi*52*tt)*np.exp(-tt*14); s2=np.zeros(n); k=int(.22*SR); s2[k:]=s[:n-k]*.7; return s+s2
def riser(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),3000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(tt/length)**2.5
def knock():
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,600/(SR/2)); nz=ss.lfilter(b,a,np.random.randn(n)); return (np.sin(2*np.pi*140*tt)+nz*.6)*np.exp(-tt*45)
def tick():
    n=int(.03*SR); tt=np.arange(n)/SR; return np.random.randn(n)*np.exp(-tt*300)
def ding(fr=1320):
    n=int(1.5*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.5*np.sin(2*np.pi*fr*1.5*tt))*np.exp(-tt*3)
def whoosh(length=.8):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[400/(SR/2),2500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/length)**2
def shatter():
    n=int(1.4*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,2500/(SR/2),'high'); nz=ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*4)
    s=nz.copy()
    for i in range(25):
        st=int(np.random.rand()*.9*SR); fr=2000+np.random.rand()*5000; m=int(.25*SR); t2=np.arange(m)/SR
        s[st:st+m]+=np.sin(2*np.pi*fr*t2)*np.exp(-t2*20)*.5
    return s
def alarm():
    n=int(.9*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*1000*tt))*(np.sin(2*np.pi*8*tt)>0)*.3*np.exp(-tt*1.5)
def punch():
    n=int(.35*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,900/(SR/2)); nz=ss.lfilter(b,a,np.random.randn(n))
    return (np.sin(2*np.pi*(80*np.exp(-tt*8)+45)*tt)*1.0+nz*.8)*np.exp(-tt*16)
def rain(length):
    n=int(length*SR); b,a=ss.butter(2,[800/(SR/2),6000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*.25*env(1.0,1.0,length)
def whisper_s(length=1.2):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1500/(SR/2),5000/(SR/2)],'band'); nz=ss.lfilter(b,a,np.random.randn(n))
    return nz*(0.5+0.5*np.sin(2*np.pi*5*tt))**2*np.sin(np.pi*tt/length)
def finalize(M,d,fade_at):
    N=M.N; mix=M.m
    fade=np.ones(N); fs=int(fade_at*SR); fade[fs:]=np.linspace(1,0,N-fs); mix*=fade
    mix=ss.lfilter(*ss.butter(2,9000/(SR/2)),mix)
    tl=json.load(open(f"{d}/timeline.json")); vo=np.zeros(N)
    for i,s in enumerate(tl['starts']):
        v,sr=sf.read(f"{d}/voice/l{i:02d}.wav")
        if sr!=SR: v=ss.resample_poly(v,SR,sr)
        i0=int((s+0.1)*SR); j=min(N,i0+len(v)); vo[i0:j]+=v[:j-i0]
    vo=vo/np.max(np.abs(vo))*0.9
    envv=np.convolve(np.abs(vo),np.ones(int(.08*SR))/int(.08*SR),'same'); duck=1-0.45*np.clip(envv/0.08,0,1)
    duck=np.convolve(duck,np.ones(int(.1*SR))/int(.1*SR),'same')
    music=mix/np.max(np.abs(mix))*0.55*duck
    out=vo+music; out=out/np.max(np.abs(out))*0.95
    sf.write(f"{d}/mix.wav",np.stack([out,out],1),SR); print("ok", round(float(np.sqrt(np.mean(out**2))),3))
