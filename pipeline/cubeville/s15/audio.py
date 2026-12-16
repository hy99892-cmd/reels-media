import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, re, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; CAP=tl['cap']; M=Mix(T)
def D(i): return (ST[i+1] if i+1<len(ST) else T)-ST[i]
cln=lambda s: re.sub(r"[^A-Za-z0-9']","",s).lower()
def wt(i,w,nth=0):  # same word timing as captions1 / shots.part wt()
    c=[q for q in CAP if q[0]==ST[i]][0]; words=c[2].split(' '); lens=[len(cln(x))+1.5 for x in words]; tot=sum(lens); vd=VO[i]*.94; ws=[cln(x) for x in w.split(' ')]; acc=0
    for j in range(len(words)):
        if all(j+n<len(words) and cln(words[j+n])==x for n,x in enumerate(ws)):
            if nth<=0: return ST[i]+0.1+acc/tot*vd
            nth-=1
        acc+=lens[j]
    return ST[i]
rng=np.random.default_rng(15)
def sparkle(): n=int(.9*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(4+j)) for j,f in enumerate([1760,2217,2637,3520]))*.18
def shimmer(ln=1.4):
    n=int(ln*SR); tt=np.arange(n)/SR; s=np.zeros(n)
    for j in range(14):
        st=int(j/14*ln*.8*SR); m=int(.5*SR); t2=np.arange(m)/SR; fr=1200*2**(j/7); e=min(n,st+m); s[st:e]+=np.sin(2*np.pi*fr*t2[:e-st])*np.exp(-t2[:e-st]*7)*.2
    return s
def coin():
    n=int(.25*SR); tt=np.arange(n)/SR; fr=3000+rng.random()*2500; return (np.sin(2*np.pi*fr*tt)+.6*np.sin(2*np.pi*fr*1.47*tt))*np.exp(-tt*22)*.5
def coins(t0,ln,rate=30,g=.5):
    for j in range(int(ln*rate)): M.add(coin(),t0+rng.random()*ln,g*(.5+rng.random()*.5))
def snip():
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,3500/(SR/2),'high'); x=ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*60); x[int(.05*SR):]+=ss.lfilter(b,a,np.random.randn(n-int(.05*SR)))*np.exp(-tt[:n-int(.05*SR)]*80)*.8; return x
def clapS():
    n=int(.08*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[900/(SR/2),5000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*55)
def applause(t0,ln,people=12,g=.4):
    for p in range(people):
        tt=t0+rng.random()*.2; per=.18+rng.random()*.1
        while tt<t0+ln: M.add(clapS(),tt,g*(.4+rng.random()*.6)); tt+=per*(.9+rng.random()*.2)
def cheer(ln,bright=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[400/(SR/2),3200/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n))
    mod=.6+.4*np.sin(2*np.pi*.7*tt)*np.sin(2*np.pi*1.9*tt+1); s=np.zeros(n)
    for v in range(8):  # "yay" voices
        f0=220+rng.random()*260; ph=rng.random()*6; am=np.clip(np.sin(2*np.pi*(.6+rng.random()*.6)*tt+ph),0,1)**2; s+=np.sin(2*np.pi*np.cumsum(f0*(1+.08*np.sin(2*np.pi*5*tt+v)))/SR)*am*.05
    s=ss.lfilter(*ss.butter(2,[300/(SR/2),2500/(SR/2)],'band'),s)
    return (x*mod*.5+s*bright)*np.minimum(1,tt/.25)*np.minimum(1,(ln-tt)/.4)
def fanfare(t0,g=.5,tr=0):
    seq=[(60,.16),(60,.16),(64,.16),(67,.5),(64,.16),(67,.9)]; tt0=t0
    for m,d in seq:
        n=int((d+.15)*SR); tt=np.arange(n)/SR; fr=f(m+tr+12)*(1+.004*np.sin(2*np.pi*6*tt)); ph=np.cumsum(fr)/SR
        x=sum(np.sin(2*np.pi*ph*k)/k**.9 for k in range(1,9))*np.minimum(1,tt/.03)*np.exp(-np.maximum(0,tt-d)*14)
        x=ss.lfilter(*ss.butter(2,2600/(SR/2)),x); M.add(x*.12,tt0,g); M.add(x*.06,tt0+.012,g); tt0+=d
def slide(up=True,ln=.6):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=(500+1200*(tt/ln)) if up else (1700-1200*(tt/ln)); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*tt/ln)*.5
def honk():
    n=int(.28*SR); tt=np.arange(n)/SR; fr=380+40*np.sin(2*np.pi*9*tt); ph=np.cumsum(fr)/SR; x=np.sign(np.sin(2*np.pi*ph))*.5+np.sin(4*np.pi*ph)*.3
    x=ss.lfilter(*ss.butter(2,[600/(SR/2),2400/(SR/2)],'band'),x); return x*np.minimum(1,tt/.02)*np.exp(-tt*5)*1.4
def cricket():
    n=int(.5*SR); tt=np.arange(n)/SR; am=(np.sin(2*np.pi*28*tt)>0)*(tt<.36); return np.sin(2*np.pi*4300*tt)*am*np.exp(-tt*2)*.25
def scratch():
    n=int(.45*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),3000/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); fr=np.abs(np.sin(2*np.pi*3.2*tt)); return x*fr*np.exp(-tt*3)*1.2
def gasp():
    n=int(.7*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[700/(SR/2),4000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*np.minimum(1,tt/.5))**2*np.exp(-np.maximum(0,tt-.4)*12)*.7
def laughS(ln=1.6,f0=150):
    n=int(ln*SR); tt=np.arange(n)/SR; am=np.clip(np.sin(2*np.pi*5.5*tt),0,1)**1.5*np.minimum(1,(ln-tt)/.4); fr=f0*(1+.12*np.sin(2*np.pi*5.5*tt))*(1-.15*tt/ln); ph=np.cumsum(fr)/SR
    x=sum(np.sin(2*np.pi*ph*k)/k for k in range(1,12)); x=ss.lfilter(*ss.butter(2,[500/(SR/2),1600/(SR/2)],'band'),x)+ss.lfilter(*ss.butter(2,[2000/(SR/2),5000/(SR/2)],'band'),np.random.randn(n))*.3
    return x*am*.6
def thump(): n=int(.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(90*np.exp(-tt*10)+60)*tt)*np.exp(-tt*14)
def clank(): n=int(.9*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f0*tt)*np.exp(-tt*d) for f0,d in [(880,5),(1310,7),(2230,9),(3100,12)])*.35
def drumtap(): n=int(.12*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*(320*np.exp(-tt*25)+180)*tt)*.6+np.random.randn(n)*.5)*np.exp(-tt*35)
def feet(t0,ln,rate=7,g=.25):
    tt=t0
    while tt<t0+ln: M.add(thump()*.5+tick()[:1]*0 if False else thump()*.5,tt,g); tt+=1/rate
def creak(ln):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),900/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n))*.25; s=x.copy()
    for k in range(int(ln*2.4)): st=int(k/2.4*SR); m=int(.18*SR); t2=np.arange(m)/SR; e=min(n,st+m); s[st:e]+=np.sin(2*np.pi*(500+300*t2[:e-st]*5)*t2[:e-st])*np.exp(-t2[:e-st]*12)*.25
    return s*np.minimum(1,tt/.3)*np.minimum(1,(ln-tt)/.3)
# ---------------- music ----------------
tBUT=wt(9,'BUT')
print(score(M, 1517, 'tender', .75, 0, ST[7]+.6))
print(score(M, 1531, 'epic', .9, ST[7]-.1, tBUT-ST[7]+.2)); drums(M, ST[7], tBUT-ST[7]-.1, 116, .55)
print(score(M, 1549, 'tender', .7, ST[12]-.2, ST[13]-ST[12]+.6))
tRun=wt(13,'They')-.15
print(score(M, 1563, 'epic', .9, ST[13], ST[14]-ST[13]+.4)); drums(M, tRun, ST[14]-tRun, 140, .7)
print(score(M, 1579, 'tender', .95, ST[14], T-ST[14]))
# ---------------- sfx ----------------
M.add(cheer(ST[1]-.1,.3),0,.12)                                     # town murmur in the hook
M.add(sparkle(),1.0,.25)
M.add(creak(3.6),ST[1]+.1,.6); M.add(whoosh(.7),ST[1]+3.3,.2)
M.add(sparkle(),wt(1,'SMOOTH'),.4); M.add(ding(1760),wt(1,'PURPLE'),.08)
M.add(shimmer(1.6),wt(2,'MAGICAL,')-.3,.6); M.add(ding(1980),wt(2,'SMART'),.12)
M.add(sparkle(),ST[3]+.3,.4)                                         # the mirror
coins(wt(3,'He paid')+.1,2.4,40,.5); M.add(ding(1320),wt(3,'GOLD.'),.15); M.add(thump(),wt(3,'MOUNTAIN'),.5)
for j in range(10): M.add(knock(),ST[4]+.2+j*.32,.5)                 # loom clacks
for j in range(3): M.add(ding(1500+j*200),ST[4]+.12+j*.75,.05)      # DAY 1/2/3 stamps
for n in range(2): M.add(snip(),wt(4,'SNIP',n),1.0)
M.add(whisper_s(1.0),wt(5,'SQUINTED.')-.2,.25); applause(wt(5,'MAGNIFICENT!'),D(5)-(wt(5,'MAGNIFICENT!')-ST[5])+.2,10,.45); M.add(ding(1760),wt(5,'COLOURS'),.08)
M.add(slide(False,.5),wt(6,'NOBODY')+.2,.2); M.add(slide(False,.4),wt(6,'And')+.5,.15)
fanfare(ST[7]+.05,.7); M.add(cheer(tBUT-ST[7]),ST[7],.55); M.add(boom(80),ST[7],.25)
for j in range(14): t0=wt(8,'and the')+j*.35+rng.random()*.2; M.add(tick(),t0,.6); M.add(whoosh(.15),t0,.1)  # camera flashes
M.add(whoosh(.5),ST[9]+.3,.25); M.add(thump(),ST[9]+1.1,.8)
M.add(scratch(),tBUT-.15,.7)
for j in range(5): M.add(cricket(),ST[10]+.2+j*.75,.5)
M.add(whoosh(1.6),wt(10,'pigeon')+.3,.08)
M.add(gasp(),ST[11]+.05,.9); M.add(cheer(.8,.0)*np.linspace(1,0,int(.8*SR)),ST[11]+.05,.15); M.add(slide(True,.9),wt(11,'RED.')-.3,.25)
M.add(laughS(2.2,150),wt(12,'LAUGHED')-.1,.7); M.add(laughS(1.2,175),wt(12,'LAUGHED')+2.0,.45)
M.add(clank(),wt(12,'CROWN')+1.58,.5); M.add(clank(),wt(12,'CROWN')+1.85,.2); M.add(whoosh(.6),wt(12,'CROWN')-.25,.25)
M.add(cheer(T-wt(12,'HONEST!')),wt(12,'HONEST!'),.45); fanfare(wt(12,'HONEST!')+.1,.4,2)
coins(ST[13]+.1,tRun-ST[13],35,.45)
feet(tRun,ST[14]-tRun,7.5,.3)
for j in range(9): M.add(honk(),tRun+.3+j*.5+rng.random()*.2,.5)
M.add(slide(True,.5),wt(13,'FASTER.')+.3,.3); M.add(slide(True,.5),wt(13,'FASTER.')+1.0,.25)
M.add(shimmer(1.4),wt(14,'CAPE…')-.6,.6)
for j in range(6): M.add(whoosh(.3),wt(14,'and painted')+.1+j*.45,.12)
M.add(shimmer(1.2),ST[15]+.4,.6); M.add(ding(1320),ST[15]+1.1,.15); M.add(ding(1980),ST[15]+1.15,.08)
for j in range(int((T-ST[16])*4)): M.add(drumtap(),ST[16]+.1+j*.25,.35 if j%4==0 else .2)   # my toy drum
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
