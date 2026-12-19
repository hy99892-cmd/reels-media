import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
# key times are exported from anim.html (window.KT -> kt.json) so picture and sound share one source
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
K=json.load(open('kt.json'))
rs=np.random.RandomState(43)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def rumble(length):
    n=int(length*SR); b,a=ss.butter(2,120/(SR/2)); tt=np.arange(n)/SR
    return ss.lfilter(b,a,rs.randn(n))*env(.15,.8,length)*3*(1+.4*np.sin(tt*23))
def thunder():
    L=2.4; n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[40/(SR/2),900/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))
    crack=np.zeros(n); m=int(.25*SR); b2,a2=ss.butter(2,2500/(SR/2),'high'); crack[:m]=ss.lfilter(b2,a2,rs.randn(m))*np.exp(-np.arange(m)/SR*18)
    return nz*np.exp(-tt*1.3)*(1+.5*np.sin(tt*17))*1.6+crack*.8
def clack(pitch=1.0):
    n=int(.18*SR); tt=np.arange(n)/SR; f0=900*pitch
    s=(np.sin(2*np.pi*f0*tt)+.6*np.sin(2*np.pi*f0*2.31*tt)+.4*np.sin(2*np.pi*f0*.53*tt))*np.exp(-tt*38)
    b,a=ss.butter(2,1800/(SR/2)); return s+ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*60)*.8
def scrape(length=.35):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[250/(SR/2),1400/(SR/2)],'band')
    return ss.lfilter(b,a,rs.randn(n))*(.6+.4*np.abs(np.sin(tt*70)))*env(.03,.08,length)*1.4
def step():
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*40)*2
def pop(f0=700):
    n=int(.12*SR); tt=np.arange(n)/SR; fr=f0*(1+2*np.exp(-tt*60)); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*30)
def laugh(f0=200, length=1.0, seed=0):
    n=int(length*SR); out=np.zeros(n); r=np.random.RandomState(seed); k=0; t0=0.02
    while t0<length-.15:
        m=int(.13*SR); tt=np.arange(m)/SR; fr=f0*(1.15-.25*tt/.13)*(1+.03*r.randn())
        src=ss.sawtooth(2*np.pi*np.cumsum(fr*np.ones(m))/SR)+.4*r.randn(m)
        v=np.zeros(m)
        for fc,bw,gn in ((750,200,1),(1200,250,.6),(2600,400,.25)):
            b,a=ss.butter(2,[(fc-bw)/(SR/2),(fc+bw)/(SR/2)],'band'); v+=ss.lfilter(b,a,src)*gn
        v*=np.sin(np.pi*np.arange(m)/m)**.6; i=int(t0*SR); out[i:i+m]+=v[:n-i]; t0+=.17+.03*r.rand(); k+=1
    return out*1.8
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def wind(length):
    n=int(length*SR); b,a=ss.butter(2,[200/(SR/2),1200/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n)); tt=np.arange(n)/SR
    return nz*(.5+.5*np.sin(tt*1.3+1)*np.sin(tt*.7))*env(.6,.8,length)*1.4
def choir(notes,length):
    n=int(length*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for m in notes:
        for det in (-.1,0,.1):
            fr=f(m)*2**(det/12); s+=ss.sawtooth(2*np.pi*fr*tt+rs.rand()*6)*.3
    b,a=ss.butter(2,[400/(SR/2),2400/(SR/2)],'band'); return ss.lfilter(b,a,s)*env(.25,1.2,length)/len(notes)

def crowdn(length, seed=0, roar=0):
    n=int(length*SR); r=np.random.RandomState(seed); tt=np.arange(n)/SR
    b,a=ss.butter(2,[300/(SR/2),2600/(SR/2)],'band'); nz=ss.lfilter(b,a,r.randn(n))
    mod=np.ones(n)
    for k in range(6): mod+=.25*np.sin(tt*(1.3+k*.9)+r.rand()*6)
    out=nz*mod*env(.4 if not roar else .15,.8,length)
    # a few "hey!" voice-ish bursts
    for q in range(int(length*3)):
        t0=r.rand()*max(.1,length-.3); v=laugh(180+r.rand()*120,.22,seed*100+q); i0=int(t0*SR); j=min(n,i0+len(v)); out[i0:j]+=v[:j-i0]*.5
    return out*(1.6 if roar else 1)
def flame(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),900/(SR/2)],'band')
    return ss.lfilter(b,a,rs.randn(n))*env(.6,.6,length)*(1+.5*np.sin(tt*31))*2.2
def breath(length=.5):
    n=int(length*SR); b,a=ss.butter(2,[500/(SR/2),2500/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))*np.sin(np.pi*np.arange(n)/n)**2*.8

print(score(M, 5521, 'dark', .9, 0, K['IGN']-.2))
print(score(M, 5527, 'epic', 1.0, K['IGN']-.3, T-K['IGN']+.3))
# ---- hook ----
M.add(slam(),.1,.45); M.add(boom(45),.12,.5); M.add(riser(1.2),.2,.05); M.add(flame(3.0),.1,.08)
M.add(whoosh(.5),K['WHICHW']-.15,.1)
M.add(slam(),K['COMMW']-.12,.3); M.add(chime(784),K['COMMW'],.05); M.add(chime(988),K['COMMW']+.35,.05)
M.add(crowdn(ST[2]-.4,1),.3,.10)
# ---- intro ----
for q,fr in enumerate([1046,1318,1568]): M.add(chime(fr),K['SHINW']-.3+q*.08,.05)
M.add(crowdn(1.5,2),K['SHINW']-.3,.18)
M.add(whoosh(.5),K['OBSW']-.2,.15); M.add(slam(),K['STUBW']-.1,.3); M.add(boom(50),K['STUBW']-.1,.2)
# ---- dash + combo ----
M.add(whoosh(1.0),K['DASH0'],.3); M.add(riser(1.0),K['DASH0'],.06)
q=K['DASH0']
while q<K['H1']-.2: M.add(step(),q,.15); q+=.11
for e in K['EV']:
    t0=e['t']; mont=e.get('mont') is not None
    g0=.32 if mont else .55
    M.add(whoosh(.25),t0-.18,.08 if mont else .15)
    M.add(punch(),t0,g0); M.add(boom(70 if mont else 55),t0,g0*.6)
    if e['fx']=='heavy': M.add(boom(80),t0+.36,.45); M.add(scrape(.4),t0+.36,.2); M.add(step(),e['up']+e['gd']*.8,.25)
    if e['fx']=='slide': M.add(scrape(.6),t0+.05,.3); M.add(boom(38),t0,.5); M.add(shatter(),t0+.02,.12)
    if e['kind']=='fly': M.add(whoosh(.8),t0-.75,.25)
    if e['fx']=='brace': M.add(scrape(.5),t0+.05,.3)
M.add(crowdn(3.4,3),K['H1']-.2,.22); M.add(crowdn(2.4,4),K['LOVEW']-.6,.3); M.add(crowdn(3.0,5),ST[4],.16)
# ---- montage ----
M.add(rain(ST[6]+2.6-K['RAINW']),K['RAINW']-.2,.45); M.add(wind(ST[6]+2.6-K['RAINW']),K['RAINW'],.18)
for b in K['BOLTS']: M.add(thunder(),b,.3)
M.add(riser(K['MEND']-ST[5]),ST[5],.05); M.add(riser(ST[6]-K['STANDW']-.6),K['STANDW']+.6,.07)
M.add(slam(),K['STANDW']-.05,.25)
# ---- 99 / slowing ----
M.add(slam(),K['H99']-.05,.2); M.add(ding(1320),K['H99'],.05)
for q in range(5): M.add(breath(.45),K['SLOWW']-.3+q*.62,.18)
M.add(slam(),K['SLOWW']-.1,.22)
for q in range(4): M.add(heart(),ST[7]+.2+q*.75,.35)
M.add(slam(),K['NEVERW']-.05,.25); M.add(whisper_s(1.2),K['TAKEW'],.05)
# ---- hit 100 ----
M.add(riser(1.0),K['H100']-1.0,.1); M.add(boom(32),K['H100'],.6); M.add(slam(),K['H100'],.5); M.add(shatter(),K['H100'],.15); M.add(ding(1760),K['H100']+.05,.06)
M.add(heart(),K['STILLW']-.6,.3); M.add(slam(),K['STILLW']-.05,.3)
# ---- ignite / step / strike ----
M.add(flame(3.4),K['IGN']-.1,.45); M.add(boom(45),K['IGN']+.3,.45); M.add(slam(),K['IGN']+.3,.3); M.add(rumble(2.2),K['IGN'],.35)
M.add(boom(60),K['STEPW']+.35,.45); M.add(step(),K['STEPW']+.35,.4)
M.add(riser(.9),K['STRIKE']-.9,.12); M.add(whoosh(.6),K['STRIKE']-.4,.3)
M.add(punch(),K['STRIKE'],.7); M.add(boom(30),K['STRIKE'],.7); M.add(shatter(),K['STRIKE']+.05,.25); M.add(thunder(),K['STRIKE']+.02,.25); M.add(slam(),K['STRIKE']+.25,.3)
M.add(scrape(.6),K['STRIKE']+.05,.3)
# ---- hand / silence / roar ----
M.add(boom(90),K['KNEEW']-.2,.25)
M.add(chime(659),K['HANDW']-.3,.05); M.add(chime(784),K['HANDW']-.1,.05); M.add(slam(),K['HANDW']-.3,.2)
M.add(heart(),K['SILW']+.1,.3); M.add(heart(),K['SILW']+.8,.3)
M.add(riser(.8),K['ROARW']-.8,.1); M.add(crowdn(5.5,7,roar=1),K['ROARW']-.1,.5); M.add(boom(40),K['ROARW'],.45); M.add(slam(),K['ROARW']-.1,.3)
M.add(choir([60,64,67,72],3.5),K['ROARW'],.10)
for q,fr in enumerate([523,659,784,1046]): M.add(chime(fr),K['ROARW']+.2+q*.12,.05)
# ---- point + end ----
M.add(whoosh(.5),ST[12]-.2,.12); M.add(slam(),K['TFIRST']-.05,.25); M.add(slam(),K['STILL2']-.05,.3); M.add(boom(48),K['STILL2'],.2)
M.add(crowdn(3.0,8),ST[12],.12)
M.add(slam(),K['WHICH2']-.1,.3); M.add(chime(784),K['WHICH2'],.05); M.add(chime(988),K['WHICH2']+.3,.05)
M.add(ding(1320),K['COMM2'],.05); M.add(chime(1046),K['END']+.05,.04)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
