import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
# key times come from anim.html (window.KT -> kt.json) so picture and sound share one source
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
K=json.load(open('kt.json'))
rs=np.random.RandomState(47)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def step():  # heavy calm footstep on stone + a soft bell tone (the tile lighting up)
    n=int(1.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,400/(SR/2)); th=ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*35)*2.2
    return th+np.sin(2*np.pi*70*tt)*np.exp(-tt*12)*.9+(np.sin(2*np.pi*880*tt)+.3*np.sin(2*np.pi*1760*tt))*np.exp(-tt*4)*.12
def fstep():
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*40)*2
def tear(length=.45):  # paper rip: crackly band-limited noise bursts
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[900/(SR/2),6000/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))
    cr=(rs.rand(n)<.02).astype(float); cr=np.convolve(cr,np.ones(60)/6,'same')
    return nz*(.35+cr)*env(.01,min(.15,length*.4),length)*1.6
def flutter(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1200/(SR/2),5000/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*(.5+.5*np.abs(np.sin(tt*37)*np.sin(tt*23)))*env(min(.3,length*.3),min(1.2,length*.6),length)*1.2
def shimmer(length=1.2, base=1200):
    n=int(length*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for k in range(7): fr=base*(1+k*.37)*(1+.01*rs.randn()); s+=np.sin(2*np.pi*fr*tt+rs.rand()*6)*np.exp(-tt*(2+k))*(1+.5*np.sin(tt*(9+k)))
    return s*env(.05,.6,length)*.25
def glass():
    return shatter()
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def rumble(length):
    n=int(length*SR); b,a=ss.butter(2,120/(SR/2)); tt=np.arange(n)/SR
    return ss.lfilter(b,a,rs.randn(n))*env(.15,.8,length)*3*(1+.4*np.sin(tt*23))
def thunder():
    L=2.4; n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[40/(SR/2),900/(SR/2)],'band'); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*1.3)*(1+.5*np.sin(tt*17))*1.4
def zap(length=.7):
    n=int(length*SR); tt=np.arange(n)/SR; fr=900*np.exp(-tt*4)+120; return (ss.sawtooth(2*np.pi*np.cumsum(fr)/SR)*.5+rs.randn(n)*.2)*env(.01,.4,length)
def blip(fr=1500):
    n=int(.09*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt)*np.exp(-tt*30)

print(score(M, 5701, 'dark', .9, 0, K['RUNW']+.2))
print(score(M, 5707, 'epic', 1.0, K['RUNW']-.3, T-K['RUNW']+.3))
# ---- hook ----
M.add(slam(),.1,.45); M.add(boom(45),.12,.5); M.add(shimmer(1.5,900),.1,.25); M.add(flutter(1.6),.15,.12)
M.add(step(),K['STEP0W'],.6); M.add(whoosh(.6),K['STEP0W']+.05,.2); M.add(slam(),K['STEP0W']-.05,.3)
M.add(whoosh(.5),K['WHICHW']-.15,.1); M.add(slam(),K['COMMW']-.12,.3); M.add(chime(784),K['COMMW'],.05); M.add(chime(988),K['COMMW']+.35,.05)
for b in K['BOLTS']: M.add(thunder(),b,.22)
# ---- sorcerer / man who walks ----
M.add(shimmer(1.6,700),K['SORCW']-.5,.3); M.add(whoosh(.5),K['ACTW']-.2,.15)
for w in K['WALK']: M.add(fstep(),w,.2)
M.add(slam(),K['WALKSW']-.3,.22)
# ---- strike + clones + shields ----
M.add(zap(.8),K['STRIKEW'],.3); M.add(boom(60),K['STRIKEW']+.2,.3); M.add(slam(),K['STRIKEW'],.2)
M.add(riser(1.0),K['CLONEW']-1.0,.08); M.add(boom(40),K['CLONEW'],.45); M.add(shimmer(1.8,500),K['CLONEW'],.35)
for a,_ in K['CLONES']: M.add(blip(1400+rs.rand()*800),a,.06)
for q in range(14): M.add(tick(),K['CLONEW']+q*.075,.05)
for a,_ in K['SHIELDS'][:3]: M.add(whoosh(.35),a-.1,.15); M.add(slam(),a,.18); M.add(flutter(.5),a,.12)
# ---- steps, shatters, tears ----
for s in K['STEPS']: M.add(step(),s,.55)
for _,sh in K['CLONES']: M.add(glass(),sh,.14 if sh>K['STEP8'] else .22)
for a,tr in K['SHIELDS']: M.add(tear(.5),tr,.5); M.add(flutter(.9),tr+.05,.15)
for a,_ in K['SHIELDS'][3:]: M.add(whoosh(.25),a,.1)
M.add(slam(),K['STEP1']-.05,.3); M.add(slam(),K['HOLLW']-.05,.25); M.add(whisper_s(1.2),K['HOLLW'],.05)
M.add(slam(),K['MADEW']-.1,.25)
# ---- fortress ----
M.add(rumble(2.6),K['FORTW'],.55); M.add(boom(35),K['FORTW']+.2,.6); M.add(slam(),K['FORTW']+.2,.35)
M.add(whoosh(.8),K['KB0'],.25); M.add(tear(.8),K['KB0']+.05,.15)
M.add(flutter(2.5),K['FORTW']+.3,.2); M.add(riser(1.4),K['TENKW']-.4,.08)
for q in range(10): M.add(tick(),K['TENKW']+q*.1,.06)
M.add(slam(),K['TENKW'],.3); M.add(boom(50),K['MOUNTW'],.35); M.add(shimmer(1.5,600),K['MOUNTW'],.2)
# ---- not a single one ----
M.add(flutter(2.6),ST[6],.25)
M.add(slam(),K['SINGLEW']-.2,.25); M.add(heart(),K['CROUCH']-.3,.3); M.add(heart(),K['CROUCH']+.3,.3)
# ---- run / jump / gate ----
for r in K['RUNSTEPS']: M.add(fstep(),r,.35)
M.add(riser(K['GATEW']-K['RUNW']),K['RUNW'],.12); M.add(whoosh(.6),K['RUNW'],.2)
M.add(boom(70),K['JUMPW']-.05,.4); M.add(whoosh(1.0),K['JUMPW'],.3); M.add(whoosh(.7),K['THRUW']+.1,.35)
M.add(punch(),K['GATEW'],.7); M.add(boom(28),K['GATEW'],.8); M.add(glass(),K['GATEW']+.02,.3); M.add(thunder(),K['GATEW']+.02,.3); M.add(slam(),K['GATEW']+.1,.35)
M.add(rumble(3.5),K['COL0'],.5); M.add(tear(1.2),K['COL0'],.4); M.add(flutter(5.0),K['COL0']+.1,.45)
M.add(boom(40),K['GATEW']+.9,.35)
M.add(slam(),K['PAPERW']-.1,.3)
# ---- behind the magic ----
for q in range(4): M.add(heart(),ST[9]+.4+q*.8,.3)
M.add(whisper_s(1.4),K['SCAREDW'],.05)
for q in range(6): M.add(blip(990 if q%2 else 1320),K['READYW']+q*.33,.05)
M.add(slam(),K['READYW']-.1,.2)
# ---- one move ----
M.add(slam(),K['PLANS2']+.3,.2); M.add(riser(1.2),K['MOVEW']-1.2,.1)
M.add(step(),K['MOVEW'],.7); M.add(boom(40),K['MOVEW'],.45); M.add(slam(),K['MOVEW'],.35)
for q,fr in enumerate([523,659,784,1046]): M.add(chime(fr),K['MOVEW']+.15+q*.12,.05)
# ---- end ----
M.add(whoosh(.5),K['WHICH2']-.2,.12); M.add(slam(),K['WHICH2']-.05,.3); M.add(chime(784),K['WHICH2'],.05)
M.add(step(),K['COMM2'],.35); M.add(glass(),K['COMM2']-.1,.12); M.add(chime(988),K['COMM2']+.3,.05); M.add(ding(1320),K['END']+.05,.04)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
