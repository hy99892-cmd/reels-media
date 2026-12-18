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
rng=np.random.default_rng(17)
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
# ---------------- music ----------------
print(score(M, 1709, 'epic', .75, 0, ST[7]-.1))
print(score(M, 1733, 'dark', .7, ST[7]-.1, ST[9]-ST[7]))
print(score(M, 1747, 'epic', .85, ST[9], ST[11]-ST[9]))
print(score(M, 1759, 'tender', .9, ST[11], T-ST[11]))
drums(M, wt(9,'FASTER…'), ST[11]-.3-wt(9,'FASTER…'), 124, .5)
drums(M, wt(13,'FOUR'), ST[14]-wt(13,'FOUR'), 112, .35)
# ---------------- sfx ----------------
for i in range(1,len(ST)): M.add(whoosh(.45), ST[i]-.25, .22)
# hook
M.add(hum(4.0,70), .2, .5); M.add(cheer(2.0,.6), .3, .25); M.add(ding(1320), ST[0]+.6, .2)
tA=wt(0,'Mine'); M.add(riser(1.6), tA-.6, .35); M.add(hum_up(2.6,80,300), tA, .5); M.add(boom(70), tA+.05, .4); M.add(gasp(), tA+.2, .5)
for j in range(30): M.add(wtick(), tA+j*.08, .35)
for j in range(4): M.add(bzz(), tA+.25+j*.07, .25)
# guess card
M.add(slide(True,.4), ST[1]+.05, .3); M.add(ding(1760), ST[1]+.3, .2)
# rule + three kids
M.add(cheer(1.5,.5), ST[2]+.2, .2); tR=wt(2,'touch'); M.add(hum_up(.8,90,180), tR+.2, .35); M.add(shimmer(1.0), tR+.5, .3); tN=wt(2,'NUMBER'); M.add(ding(1320), tN, .3); M.add(ding(1760), tN+.1, .2); applause(tN+.1, 1.5, 10, .25)
for w in ['NINE','EIGHT','SEVEN']:
    tn=wt(3,w)-.1; M.add(hum_up(.5,90,200), tn-.5, .25); M.add(ding(1320), tn, .3); M.add(ding(1980), tn+.1, .2); M.add(cheer(1.4,.7), tn+.1, .35); applause(tn+.15, 1.2, 9, .22)
# Tobi intro + trip
M.add(plop(), ST[4]+.5, .5); tC=wt(4,'CLUMSIEST')-.25; M.add(slide(True,.3), wt(4,'TOBI…'), .25); M.add(thump(), tC+.4, .9); M.add(boing(), tC+.42, .45)
# four falls
bq=(ST[6]-ST[5])/4; f2=bq; f3=2*bq; f4=3*bq; tc=(7.5+1)/7.0
M.add(bell(), ST[5]+.05, .25); M.add(punch(), ST[5]+tc-.5, .7); M.add(clank(), ST[5]+tc-.48, .4); M.add(thump(), ST[5]+tc, .8)
M.add(splash(), ST[5]+f2+.85, .8); M.add(boing(), ST[5]+f2+.5, .3)
M.add(thump(), ST[5]+f3+.85, .7); M.add(splat(), ST[5]+f3+1.0, .9); M.add(gasp(), ST[5]+f3+1.1, .35)
M.add(roll(1.0), ST[5]+f4, .5); M.add(thump(), ST[5]+f4+.85, .8); M.add(roll(.9)*.6, ST[5]+f4+.55, .4)
# got back up
M.add(whoosh(.5), ST[6]+.4, .3); M.add(sparkle(), ST[6]+1.1, .3); tS=ST[7]-.85-.45; M.add(hum(1.0,90), tS, .4); M.add(ding(990), tS+.35, .15)
# my turn -> zero
feet(ST[7], wt(7,'TOUCHED')-ST[7]-.2, 3.2, .18); tT=wt(7,'TOUCHED'); M.add(hum_up(.8,60,150), tT, .4)
tF=wt(7,'FLICKERED…'); 
for j in range(9): M.add(bzz(.1), tF+j*.17+rng.random()*.05, .35)
tZ=wt(7,'ZERO.'); M.add(ding(440), tZ, .25); M.add(wah(), tZ+.25, .6)
# laugh
crowdLaugh(ST[8]-.05, 2.0, .55)
# awakening
sF=wt(9,'FASTER…'); sH=wt(9,'HUNDRED…'); sT=wt(9,'THOUSAND…'); s4=wt(9,'FOUR'); tStop=wt(10,'SEVENTEEN.')+.35
M.add(hum_up(tStop-ST[9],50,320), ST[9], .55); M.add(gasp(), ST[9]+.3, .4)
tt=ST[9]+.3; per=.16
while tt<tStop: M.add(wtick(), tt, .4); tt+=per; per=max(.035, per*.965)
M.add(riser(2.0), sT-1.9, .4); M.add(boom(60), sT, .7); M.add(whoosh(1.4), sT, .5); M.add(rain(tStop-sT)*.3, sT, .5)
for x in [sH, sT, s4]: M.add(ding(1320), x, .3)
M.add(boom(45), tStop, 1.0); M.add(shatter(), tStop, .5); M.add(punch(), tStop, .6); M.add(shimmer(1.6), tStop+.05, .5); M.add(gasp(), tStop+.5, .6); M.add(gasp(), wt(10,'NOBODY')-.2, .5)
# silence + keeper
for j in range(4): M.add(cricket(), ST[11]+.1+j*.55, .35)
tK=wt(11,'Then'); feet(tK+.2, 1.2, 2.2, .14); M.add(shimmer(1.4), wt(11,'read')+.1, .35); M.add(hum(3.0,110), wt(11,'read'), .25)
# moral
M.add(sparkle(), wt(12,'It counts'), .25); M.add(shimmer(1.2), wt(12,'BACK'), .3)
# montage
for w,dt in [('Every BIKE',.6),('Every FOUNTAIN',.45),('Every CAKE',.55)]:
    x=wt(13,w); M.add(whoosh(.4), x-.15, .3); M.add(ding(1760), x+dt, .3); M.add(ding(2217), x+dt+.08, .2)
c4=wt(13,'FOUR')-.2; cU=wt(13,'UP.')-.3
tt=c4
while tt<cU: M.add(wtick(), tt, .3); tt+=.05
M.add(boom(80), cU, .5); M.add(cheer(ST[14]-cU+.4), cU, .5); applause(cU+.1, ST[14]-cU, 14, .3); M.add(shimmer(1.2), cU, .35)
# kid falls, nobody laughs, they wait
M.add(thump(), ST[14]+1.1+.3, .7); tW=wt(14,'We'); M.add(cheer(ST[15]-tW-.2,.8), tW+.7, .45); applause(tW+.8, ST[15]-tW-.8, 12, .3)
# I still fall
M.add(bell(), ST[15]+.2, .3); M.add(thump(), ST[15]+1.2+.45, .8); M.add(boing(), ST[15]+1.7, .3); M.add(ding(1760), wt(15,'UP.')-.2, .35); M.add(ding(2217), wt(15,'UP.')-.12, .25)
# CTA
M.add(slide(True,.4), ST[16]+.1, .3); M.add(ding(1320), ST[16]+.4, .2); M.add(cheer(T-ST[16],.5), ST[16], .2)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
