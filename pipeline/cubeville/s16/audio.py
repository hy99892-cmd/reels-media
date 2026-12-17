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
# ---------------- music ----------------
print(score(M, 1621, 'epic', .8, 0, ST[13]+.4))
print(score(M, 1637, 'tender', .9, ST[13]-.1, T-ST[13]+.1))
tW=wt(14,'so the'); drums(M, tW, T-tW-3.5, 118, .45)
# ---------------- sfx ----------------
for j in range(28): M.add(wtick(), .3+j*(.12+j*.004), .5)            # the spinning wheel
M.add(riser(1.4), wt(0,'BEFORE')-.9, .3); M.add(boom(70), ST[1]-.12, .35)
for i in range(1,14): M.add(whoosh(.45), ST[i]-.25, .35); M.add(ding(1320+i*40), ST[i]+.05, .1)
# Jan
M.add(sneeze(), wt(1,'SNEEZE.')-.08, .9); M.add(shatter()*.3, wt(1,'SNEEZE.'), .3); M.add(crackle(1.0), wt(1,'SNEEZE.')+.05, .5); M.add(ding(2640), wt(1,'SNEEZE.')+.1, .12)
# Feb
tG=wt(2,'SUPER')-.1; M.add(whoosh(1.4), tG, .6); M.add(punch(), tG+1.55, .8); M.add(boom(90), tG+1.55, .35)
for j in range(4): M.add(ding(2200+j*300), tG+1.9+j*.25, .05)
# Mar
tS=wt(3,'STOP'); M.add(slide(False,.6), tS-.1, .35); M.add(tick(), tS, .5); M.add(whoosh(.6), wt(3,'YOURSELF.')-.9, .15); M.add(coo(), wt(3,'YOURSELF.')+.1, .4)
# Apr
M.add(honk(), wt(4,'They')-.1, .6); M.add(honk(), wt(4,'They')+.3, .4); M.add(coo(), wt(4,'COMPLAIN.')-.3, .5)
# May
for j in range(12): M.add(sparkle()*.5, ST[5]+.2+j*.33, .12)
M.add(sneeze(), wt(5,'ACHOO!')-.15, 1.0); M.add(shimmer(1.0), wt(5,'ACHOO!'), .4)
# Jun
M.add(whoosh(2.0), ST[6]+.2, .15); M.add(ding(990), ST[6]+.9, .1)
# Jul
M.add(crackle(3.6), ST[7]+.1, .35); M.add(ding(1760), wt(7,'TOAST…'), .15); M.add(punch(), wt(7,'TERRIBLE')+.3, .5); M.add(crackle(.6)*2, wt(7,'TERRIBLE')+.3, .6)
# Aug
for j in range(6): M.add(knock()*.5, ST[8]+.2+j*.42, .25)
M.add(slide(True,.4), wt(8,'SHOES.')+.2, .3)
# Sep
M.add(shimmer(1.6), wt(9,'TOUCH')-.1, .6)
for j in range(9): M.add(whoosh(.2), wt(9,'HOMEWORK')+j*.07, .08)
M.add(ding(1760), wt(9,'ONE'), .2); M.add(ding(2217), wt(9,'ONE')+.08, .15)
# Oct
M.add(shimmer(1.0), wt(10,'SUMMON')-.2, .4)
tP=wt(10,'PUMPKINS…')-.4
for j in range(70): M.add(plop(), tP+.55+(j/70)*2.4+rng.random()*.1, .25+rng.random()*.2)
M.add(thump(), tP+2.75+.64, .8)
# Nov
M.add(sparkle(), wt(11,'SUPER'), .3); M.add(boom(110), wt(11,'JARS.')-.2, .5); M.add(punch(), wt(11,'JARS.')-.2, .6); M.add(knock(), wt(11,'JARS.')+.05, .5)
# Dec
M.add(whisper_s(2.5), ST[12]+.2, .25); M.add(shimmer(1.4), ST[12]+.1, .35); M.add(ding(1980), wt(12,'INSIDE'), .1)
# Me: the wheel spins and stops on FEB 29
tN=wt(13,'TWENTY-NINTH.')
for j in range(22): tt0=ST[13]+(1-(1-j/22)**.42)*(tN-ST[13]); M.add(wtick(), tt0, .5)
M.add(ding(1320), tN+.05, .3); M.add(ding(1760), tN+.15, .2); M.add(shimmer(1.2), tN, .4)
M.add(ding(990), wt(14,'TWELVE,'), .15); M.add(slide(False,.5), wt(14,'THIRD')+.1, .2)
M.add(cheer(T-tW-1.0), tW, .55); applause(tW+.2, T-tW-3.0, 14, .35); fanfare(tW+.1, .5)
M.add(crackle(.5), tW+.7, .4); M.add(ding(2640), ST[15]+.3, .15)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
