import numpy as np, soundfile as sf, scipy.signal as ss
SR=44100; T=33.0; N=int(SR*T); t=np.arange(N)/SR
mix=np.zeros(N); 
def f(n): return 440*2**((n-69)/12)
def env(a,d,length):
    n=int(length*SR); e=np.ones(n); A=int(a*SR); D=int(d*SR)
    e[:A]=np.linspace(0,1,A); e[-D:]*=np.linspace(1,0,D); return e
def add(sig,start,gain=1.0):
    i=int(start*SR); j=min(N,i+len(sig)); mix[i:j]+=sig[:j-i]*gain
def pad(notes,start,length,bright=0.0):
    n=int(length*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for m in notes:
        for det in (-0.08,0.08):
            fr=f(m)*2**(det/12); s+=np.sin(2*np.pi*fr*tt)+0.35*np.sin(2*np.pi*2*fr*tt)+bright*0.25*np.sin(2*np.pi*3*fr*tt)
    s*=env(1.2,1.4,length)*(1+0.15*np.sin(2*np.pi*0.25*tt)); return s/len(notes)/2
def piano(m,start,gain=.5,length=2.5):
    n=int(length*SR); tt=np.arange(n)/SR; fr=f(m)
    s=sum(np.sin(2*np.pi*fr*k*tt)*np.exp(-tt*(2.2+k))/k**1.3 for k in range(1,6))
    s*=np.minimum(1,tt/0.005); add(s,start,gain)
def boom(start,gain=1.0,fr0=90):
    n=int(1.8*SR); tt=np.arange(n)/SR; fr=fr0*np.exp(-tt*2)+35
    s=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*2.5)
    nz=np.random.randn(n)*np.exp(-tt*25)*0.3; add(s+nz,start,gain)
def heart(start,gain=.35):
    for o in (0,0.22):
        n=int(.35*SR); tt=np.arange(n)/SR; add(np.sin(2*np.pi*52*tt)*np.exp(-tt*14),start+o,gain*(1 if o==0 else .7))
def blip(start,gain=.25):
    n=int(.18*SR); tt=np.arange(n)/SR; add(np.sign(np.sin(2*np.pi*180*tt))*np.exp(-tt*25)*.5,start,gain)
def riser(start,length,gain=.35):
    n=int(length*SR); tt=np.arange(n)/SR; nz=np.random.randn(n)
    b,a=ss.butter(2,[300/(SR/2),3000/(SR/2)],'band'); nz=ss.lfilter(b,a,nz)
    add(nz*(tt/length)**2.5,start,gain)
# sad section: Am F C G  (0-21)
prog=[[57,60,64],[53,57,60],[48,55,60],[55,59,62]]
for i in range(6): pad(prog[i%4],i*3.5,4.2) if False else add(pad(prog[i%4],i*3.5,4.2),i*3.5,.22)
mel=[(0.4,76),(1.6,72),(3.5,77),(5.0,76),(7.0,72),(8.6,71),(10.5,69),(12.2,67),(14.0,69),(15.8,72),(17.6,71),(19.0,69)]
for st,m in mel: piano(m,st,.16)
for k in np.arange(12.0,21.0,1.05): heart(k,.3)
for i in range(4): blip(12.5+i*.5,.12)
riser(19.4,1.8,.25)
# rise section: C G Am F brighter (21.2-33)
prog2=[[48,55,60,64],[55,59,62,67],[57,60,64,69],[53,57,60,65]]
for i in range(4): add(pad(prog2[i],21.2+i*3.0,3.6,bright=1),21.2+i*3.0,.26)
mel2=[(21.3,72),(22.0,76),(22.8,79),(24.2,84),(25.4,79),(26.9,76),(28.6,74),(29.5,72)]
for st,m in mel2: piano(m,st,.17)
boom(0.2,.6); boom(7.7,.7); boom(21.2,.55,70); boom(28.6,.5); boom(30.35,1.0,120)
fade=np.ones(N); fs=int(32.2*SR); fade[fs:]=np.linspace(1,0,N-fs); mix*=fade
mix=ss.lfilter(*ss.butter(2,9000/(SR/2)),mix)
# voice
vo=np.zeros(N); starts=[0.2,3.4,7.6,12.0,15.6,18.8,21.2,25.4,28.6,30.85]
for i,s in enumerate(starts):
    v,sr=sf.read(f"voice/l{i:02d}.wav"); 
    if sr!=SR: v=ss.resample_poly(v,SR,sr)
    i0=int((s+0.1)*SR); j=min(N,i0+len(v)); vo[i0:j]+=v[:j-i0]
vo=vo/np.max(np.abs(vo))*0.9
# duck music under voice
envv=np.convolve(np.abs(vo),np.ones(int(.08*SR))/int(.08*SR),'same'); duck=1-0.45*np.clip(envv/0.08,0,1)
duck=np.convolve(duck,np.ones(int(.1*SR))/int(.1*SR),'same')
music=mix/np.max(np.abs(mix))*0.55*duck
out=vo+music; out=out/np.max(np.abs(out))*0.95
sf.write("mix.wav",np.stack([out,out],1),SR); print("ok", round(np.sqrt(np.mean(out**2)),3))
