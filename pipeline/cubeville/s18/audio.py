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
rng=np.random.default_rng(18)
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
def sneeze():
    n=int(.5*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[600/(SR/2),6000/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n))
    e=np.where(tt<.18,np.sin(np.pi*tt/.36)**2*.3,np.exp(-(tt-.18)*9)); return x*e*1.1
def crackle(ln=.8):
    n=int(ln*SR); s=np.zeros(n)
    for j in range(40):
        st=int(rng.random()*(n-800)); m=int(.01*SR); s[st:st+m]+=np.random.randn(m)*np.exp(-np.arange(m)/60)*(.3+rng.random())
    return ss.lfilter(*ss.butter(2,1500/(SR/2),'high'),s)*.6
def coo():
    n=int(.5*SR); tt=np.arange(n)/SR; fr=420+60*np.sin(2*np.pi*3*tt); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*tt/.5)**2*.4
def plop(): n=int(.25*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(180*np.exp(-tt*14)+70)*tt)*np.exp(-tt*16)
def wtick(): n=int(.04*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*2400*tt)*np.exp(-tt*120)
def hum(ln, f0=70, g=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; x=np.sin(2*np.pi*f0*tt)+.6*np.sin(2*np.pi*f0*1.505*tt)+.3*np.sin(2*np.pi*f0*2.01*tt+np.sin(2*np.pi*.7*tt))
    return x*np.minimum(1,tt/.4)*np.minimum(1,(ln-tt)/.4)*.35*g
def hum_up(ln, f0=60, f1=240):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f0*(f1/f0)**(tt/ln); ph=np.cumsum(fr)/SR; x=np.sin(2*np.pi*ph)+.5*np.sin(2*np.pi*ph*1.5)+.3*np.sin(2*np.pi*ph*2.02)
    return x*np.minimum(1,tt/.3)*np.minimum(1,(ln-tt)/.15)*.35
def bzz(ln=.12):
    n=int(ln*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*(120+rng.random()*300)*tt))*.25*np.exp(-tt*8)
def splash():
    n=int(1.0*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),6000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*4)*np.minimum(1,tt/.01)*.9
def splat():
    n=int(.4*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[150/(SR/2),1500/(SR/2)],'band'); return (ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*12)+np.sin(2*np.pi*(120*np.exp(-tt*8)+50)*tt)*np.exp(-tt*10))*.8
def boing():
    n=int(.6*SR); tt=np.arange(n)/SR; fr=180+120*np.sin(2*np.pi*9*tt)*np.exp(-tt*4)+tt*200; return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*5)*.5
def roll(ln):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),400/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(.6+.4*np.sin(2*np.pi*11*tt))*np.minimum(1,tt/.1)*np.minimum(1,(ln-tt)/.2)*.8
def bell():
    n=int(1.0*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*fr*tt)*np.exp(-tt*dd) for fr,dd in [(2400,4),(3700,6),(5100,9)])*.3*(np.sin(2*np.pi*22*tt)>-.2)
def wah():
    n=int(1.1*SR); tt=np.arange(n)/SR; out=np.zeros(n)
    for j,(m0,t0) in enumerate([(62,0),(61,.28),(60,.56)]):
        s0=int(t0*SR); ln=.25 if j<2 else .5; m=int(ln*SR); t2=np.arange(m)/SR; fr=f(m0)*(1-(.06*t2/ln if j==2 else 0)); ph=np.cumsum(fr)/SR
        x=sum(np.sin(2*np.pi*ph*k)/k for k in range(1,7))*np.minimum(1,t2/.02)*np.minimum(1,(ln-t2)/.05); e=min(n,s0+m); out[s0:e]+=x[:e-s0]*.25
    return ss.lfilter(*ss.butter(2,1800/(SR/2)),out)
def crowdLaugh(t0,ln,g=.5):
    for j in range(10): M.add(laughS(ln*(.7+rng.random()*.3),110+rng.random()*160),t0+rng.random()*.35,g*(.4+rng.random()*.6))
def peep(n=1, f0=2600):
    out=np.zeros(int((.16*n+.1)*SR))
    for j in range(n):
        m=int(.13*SR); tt=np.arange(m)/SR; fr=f0*(1+.35*np.sin(np.pi*tt/.13))*(1+.04*j); x=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*tt/.13)**1.5*.5; s0=int(j*.16*SR); out[s0:s0+m]+=x
    return out
def flaps(ln, rate=7):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[150/(SR/2),1200/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); return x*np.clip(np.sin(2*np.pi*rate*tt),0,1)**3*np.minimum(1,tt/.1)*np.minimum(1,(ln-tt)/.2)*.8
def roar(ln=1.2, lo=200, hi=3000):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); return x*(.7+.3*np.sin(2*np.pi*13*tt))*np.minimum(1,tt/.08)*np.minimum(1,(ln-tt)/.35)*.9
def icecrack():
    n=int(.8*SR); tt=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f0*tt)*np.exp(-tt*d) for f0,d in [(2900,9),(4100,12),(5300,16),(1900,7)])*.3; return s+crackle(.8)[:n]*.6
def thunder():
    n=int(1.6*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[40/(SR/2),900/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); return x*np.exp(-tt*2.2)*(1+np.random.rand(n)*.3)*1.2+crackle(.4)[:n] if False else x*np.exp(-tt*2.2)*1.2
def zap():
    n=int(.35*SR); tt=np.arange(n)/SR; return np.sign(np.sin(2*np.pi*(900+700*np.random.rand(n))*tt))*.25*np.exp(-tt*9)
def wind(ln, g=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[250/(SR/2),1400/(SR/2)],'band'); x=ss.lfilter(b,a,np.random.randn(n)); return x*(.55+.45*np.sin(2*np.pi*.23*tt)*np.sin(2*np.pi*.11*tt+1))*np.minimum(1,tt/.8)*np.minimum(1,(ln-tt)/.8)*.5*g
def puff():
    n=int(.35*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),2500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*10)*.5
def crack(): n=int(.12*SR); tt=np.arange(n)/SR; return ss.lfilter(*ss.butter(2,1200/(SR/2),'high'),np.random.randn(n))*np.exp(-tt*40)*.9
# ---------------- music ----------------
print(score(M, 1811, 'epic', .75, 0, ST[8]-.1))
print(score(M, 1823, 'dark', .7, ST[8]-.1, ST[11]-ST[8]+.1))
print(score(M, 1831, 'epic', .9, ST[11], ST[13]-ST[11]))
print(score(M, 1847, 'tender', .9, ST[13], T-ST[13]))
drums(M, ST[11]+.6, ST[13]-ST[11]-.9, 124, .45)
drums(M, ST[6], ST[7]-ST[6]-.2, 118, .3)
# ---------------- sfx ----------------
for i in range(1,len(ST)): M.add(whoosh(.45), ST[i]-.25, .2)
# hook: dragons + hatch
M.add(cheer(4.0,.7), .2, .3); M.add(flaps(4.0,7), .3, .35); M.add(roar(1.6), .5, .45); M.add(zap(), 1.4, .3); M.add(zap(), 2.6, .3); M.add(roar(1.2,300,4000)*.5, 2.0, .3)
tA=wt(0,'Mine')-.15
for j in range(4): M.add(crack(), tA+.05+j*.1, .45)
M.add(punch(), tA+.45, .4); M.add(plop(), tA+.5, .5); M.add(peep(2), tA+.9, .45); M.add(boing(), tA+.55, .25)
M.add(gasp(), tA+.6, .3)
# comment card
M.add(slide(True,.4), ST[1]+.05, .3); M.add(ding(1760), ST[1]+.3, .2); M.add(peep(3,2800), ST[1]+1.2, .35); M.add(flaps(3.0,7)*.6, ST[1], .2)
# three dragons hatch
for j,w in enumerate(['FIRE','ICE','LIGHTNING']):
    tn=wt(2,w)-.35
    for q in range(3): M.add(crack(), tn-.3+q*.1, .35)
    M.add(punch(), tn, .35); M.add(cheer(1.4,.7), tn+.1, .3); M.add(flaps(1.2,8), tn+.2, .3)
    if j==0: M.add(roar(1.2), tn+.5, .55)
    if j==1: M.add(icecrack(), tn+.45, .5); M.add(roar(1.0,1500,8000)*.6, tn+.5, .4)
    if j==2: M.add(thunder(), tn+.45, .6); M.add(zap(), tn+.5, .4); M.add(zap(), tn+.8, .35)
# my egg
tO=wt(3,'and out')-.1
for q in range(8): M.add(crack(), ST[3]+.4+q*.13+rng.random()*.05, .3)
M.add(hum_up(1.0,80,200), ST[3]+.3, .3); M.add(plop(), tO+.2, .6); M.add(peep(1), tO+.45, .45)
M.add(peep(1,3100), wt(3,'TINY'), .35); M.add(roll(.8)*.5, wt(3,'FLUFFY'), .3); M.add(sparkle(), wt(3,'FLUFFY'), .25)
tCo=wt(3,'COMB')-.1; M.add(boing(), tCo+.1, .35); M.add(thump(), tCo+.95, .5); M.add(peep(1,1900), tCo+1.0, .35)
# laugh
crowdLaugh(ST[4]-.05, 2.0, .55)
# Nugget
M.add(sparkle(), ST[5]+.3, .3); M.add(peep(2,2900), ST[5]+.8, .35); M.add(shimmer(1.2), wt(5,'and I'), .3); M.add(peep(1,3300), wt(5,'and I')+.4, .3)
# montage
feet(ST[6], wt(6,'She PECKED')-ST[6]-.1, 3.5, .15); M.add(peep(2,3000), ST[6]+.4, .3)
tP=wt(6,'She PECKED')-.1
for q in range(6): M.add(drumtap(), tP+.15+q*.145, .3)
M.add(snip(), tP+.85, .4); M.add(honk(), tP+1.05, .25); crowdLaugh(tP+1.2, 1.2, .25)
tR=wt(6,'She came')-.1; M.add(fanfare(tR-.05,.35) if False else np.zeros(1), tR, 0); fanfare(tR, .35); M.add(flaps(1.8,10), tR, .4); M.add(roar(1.6,150,1500), tR+.1, .4); M.add(cheer(2.0,1.0), tR, .35)
for q in range(9): M.add(peep(1,3200), tR+.3+q*.2, .12)
tS=wt(6,'and SAT')-.2; M.add(peep(3,2500), tS+.3, .3); M.add(plop(), tS+1.0, .5); crowdLaugh(tS+1.1, 1.4, .3)
# peep
M.add(roar(2.8), ST[7]+.1, .4); tPe=wt(7,'PEEP.')-.05; M.add(hum_up(1.3,200,500)*.5, tPe-1.3, .2); M.add(peep(1,2700), tPe+.05, .6); M.add(puff(), tPe+.1, .4); M.add(wah(), tPe+.6, .35)
# great frost
M.add(wind(ST[11]-ST[8], 1.0), ST[8], .45); tOut=wt(8,'OUT.')-.1; M.add(crackle(2.0)*.6, ST[8], .25); M.add(puff(), tOut, .6); M.add(hum(2.0,55), tOut, .4); M.add(gasp(), tOut+.2, .4)
for j in range(3): M.add(sneeze(), wt(9,'SNEEZES.')-.25+j*.3, .5)
for j in range(5): M.add(cricket(), ST[10]+.2+j*.6, .12)
tN=wt(10,'Then NUGGET')-.1; M.add(flaps(.6,10), tN+.15, .3); M.add(plop(), tN+.75, .4); M.add(peep(3,2000), tN+1.1, .25)
# burst
tB=wt(11,'BURST')-.1; M.add(hum_up(tB-ST[11]+.3,80,300), ST[11], .45); M.add(riser(1.2), tB-1.0, .35); M.add(boom(60), tB+.05, .9); M.add(roar(2.0,150,2500), tB+.05, .7); M.add(shimmer(1.6), tB+.1, .5); M.add(gasp(), tB+.4, .5)
# phoenix
M.add(flaps(4.0,5), ST[12], .4); M.add(roar(4.0,200,3000)*.6, ST[12], .35); tL=wt(12,'She LIT')-.15; M.add(whoosh(.8), tL+.05, .5); M.add(boom(50), tL+.35, 1.0); M.add(roar(1.8), tL+.35, .7); M.add(shimmer(1.5), tL+.4, .4)
tW=wt(12,'WARM')-.2; M.add(riser(2.0)*.6, tW, .3); M.add(whoosh(2.5), tW+.2, .4); M.add(cheer(ST[13]-tW, 1.0), tW+1.0, .45); applause(tW+1.5, ST[13]-tW-1.5, 14, .25); M.add(sparkle(), tW+.5, .3)
# keeper / ending
M.add(sparkle(), wt(13,'PHOENIX'), .2); M.add(peep(1,3000), wt(13,'PHOENIX')+.8, .2); M.add(shimmer(1.2), wt(14,'WAITING'), .25); M.add(peep(2,3100), wt(14,'LOVE')+.2, .25)
# CTA
M.add(slide(True,.4), ST[15]+.1, .3); M.add(ding(1320), ST[15]+.4, .2); M.add(cheer(T-ST[15],.6), ST[15], .2); M.add(flaps(T-ST[15],7)*.5, ST[15], .2); M.add(peep(2,3000), ST[15]+1.0, .3)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
