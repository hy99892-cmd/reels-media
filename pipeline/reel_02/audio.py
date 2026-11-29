import numpy as np, soundfile as sf, scipy.signal as ss
SR=44100; T=54.63; N=int(SR*T); t=np.arange(N)/SR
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

ST=[0.3, 3.33, 6.68, 11.52, 15.51, 19.37, 23.27, 27.43, 33.94, 37.12, 40.17, 43.71, 47.44, 51.54]
def knock(st,g=.55):
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,600/(SR/2)); nz=ss.lfilter(b,a,np.random.randn(n))
    add((np.sin(2*np.pi*140*tt)+nz*.6)*np.exp(-tt*45),st,g)
def tick(st,g=.12):
    n=int(.03*SR); tt=np.arange(n)/SR; add(np.random.randn(n)*np.exp(-tt*300),st,g)
def ding(st,g=.25):
    n=int(1.5*SR); tt=np.arange(n)/SR; add((np.sin(2*np.pi*1320*tt)+.5*np.sin(2*np.pi*1980*tt))*np.exp(-tt*3),st,g)
def whoosh(st,length=.8,g=.3):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[400/(SR/2),2500/(SR/2)],'band'); nz=ss.lfilter(b,a,np.random.randn(n))
    add(nz*np.sin(np.pi*tt/length)**2,st,g)
# Part 1 sad/reflective (0-27.4): Am F C G
prog=[[57,60,64],[53,57,60],[48,55,60],[55,59,62]]
for i in range(8): add(pad(prog[i%4],i*3.5,4.2),i*3.5,.2)
for j,m in enumerate([76,72,74,71,72,69,71,67,69,72,71,69,67,69,71,72]): piano(m,0.4+j*1.7,.14)
for j in range(3): whoosh(ST[1]+0.3+j*0.6,.7,.22)
ding(ST[2]+1.4,.2)
for x in np.arange(ST[3],ST[4],0.5): tick(x)
for j in range(3): blip(ST[5]+0.9+j*.55,.12); knock(ST[5]+0.6+j*.55,.35)
for j in range(3): knock(ST[6]+1.9+j*.28,.5)
riser(ST[7]-1.6,1.6,.25)
# Part 2 triumph (27.4-33.9)
prog2=[[48,55,60,64],[55,59,62,67]]
for i in range(2): add(pad(prog2[i],ST[7]+i*3.2,3.8,bright=1),ST[7]+i*3.2,.26)
for st,m in [(ST[7],72),(ST[7]+.6,76),(ST[7]+1.2,79),(ST[7]+2.4,84),(ST[7]+3.6,79),(ST[7]+4.8,76)]: piano(m,st,.17)
boom(ST[7],.55,70)
# Part 3 confrontation (33.9-47.4): tense low pulse
for i in range(4): add(pad([45,52,57],ST[8]+i*3.4,3.8),ST[8]+i*3.4,.22)
for x in np.arange(ST[8],ST[12],0.75): heart(x,.28)
for x in np.arange(ST[9],ST[10],0.25): tick(x,.1)
boom(ST[8],.5)
riser(ST[12]-1.8,1.8,.3)
# Part 4 knock again (47.4-end)
for j in range(3): knock(ST[12]+0.2+j*.3,.6)
boom(ST[12]+1.3,.9,110); whoosh(ST[12]+1.2,1.0,.3)
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67]]
for i in range(3): add(pad(prog3[i],ST[12]+1.3+i*2.2,2.8,bright=1),ST[12]+1.3+i*2.2,.3)
for st,m in [(ST[12]+1.3,72),(ST[12]+1.9,76),(ST[12]+2.5,79),(ST[12]+3.4,84),(ST[12]+4.5,81),(ST[12]+5.5,84)]: piano(m,st,.18)
fade=np.ones(N); fs=int(53.6*SR); fade[fs:]=np.linspace(1,0,N-fs); mix*=fade
mix=ss.lfilter(*ss.butter(2,9000/(SR/2)),mix)
# voice
vo=np.zeros(N); starts=ST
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
