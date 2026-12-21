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
rng=np.random.default_rng(20)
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
def squeak(f0=3600, ln=.22):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f0*(1+.5*np.sin(np.pi*tt/ln))*(1-.25*tt/ln); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*tt/ln)**1.2*.5
def screech(ln=.9):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=2600-900*tt/ln+200*np.sin(2*np.pi*30*tt); x=np.sin(2*np.pi*np.cumsum(fr)/SR)+.3*np.sign(np.sin(2*np.pi*np.cumsum(fr*1.5)/SR)); return ss.lfilter(*ss.butter(2,[1200/(SR/2),6000/(SR/2)],'band'),x)*np.minimum(1,tt/.05)*np.exp(-tt*2.5)*.35
def pop2(): n=int(.09*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(900*np.exp(-tt*40)+300)*tt)*np.exp(-tt*45)*.6
def clunk(p=1.0):  # clay brick landing: low thud + short ceramic click
    n=int(.32*SR); tt=np.arange(n)/SR; x=np.sin(2*np.pi*(150*p*np.exp(-tt*22)+85*p)*tt)*np.exp(-tt*17)*1.1
    x+=sum(np.sin(2*np.pi*f0*p*tt)*np.exp(-tt*d)*g for f0,d,g in [(820,55,.4),(1370,70,.3),(2150,90,.2)]); b,a=ss.butter(2,[500/(SR/2),4000/(SR/2)],'band'); x+=ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-tt*70)*.9; return x*.8
def poofS():
    n=int(.55*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[250/(SR/2),3800/(SR/2)],'band'); x=ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-tt*9)*np.minimum(1,tt/.008); x[:int(.12*SR)]+=np.sin(2*np.pi*(700*np.exp(-tt[:int(.12*SR)]*25)+120)*tt[:int(.12*SR)])*np.exp(-tt[:int(.12*SR)]*30)*.8; return x*.9
def bong():  # big tower bell: inharmonic partials, long tail
    n=int(4.0*SR); tt=np.arange(n)/SR; f0=196; x=sum(np.sin(2*np.pi*f0*r*tt*(1+.0004*j))*np.exp(-tt*d)*g for j,(r,d,g) in enumerate([(.5,.7,.6),(1,1.0,1),(1.19,1.4,.7),(1.5,1.8,.45),(2.0,2.0,.6),(2.67,3,.35),(3.01,3.6,.3),(4.1,6,.2)])); x[:int(.05*SR)]+=rng.standard_normal(int(.05*SR))*np.linspace(.6,0,int(.05*SR)); return x*.38
def rainS(ln,g=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1200/(SR/2),7500/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.minimum(1,tt/.3)*np.minimum(1,(ln-tt)/.4)*.35*g
def waterS(ln,g=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[90/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*(.65+.35*np.sin(2*np.pi*.8*tt)*np.sin(2*np.pi*.31*tt+1))*np.minimum(1,tt/.25)*np.minimum(1,(ln-tt)/.4)*1.1*g
def lie(at,g=1.0,p=1.0): M.add(poofS(),at,.55*g); M.add(clunk(p),at+.15,.95*g)
def bubpop(at,g=.5): M.add(pop2(),at,g); M.add(clunk(1.5)*.4,at+.02,g*.5)
# ---------------- music ----------------
print(score(M, 20011, 'epic', .7, 0, ST[4]-.1))
print(score(M, 20023, 'tender', .8, ST[4]-.1, ST[9]-ST[4]+.1))
print(score(M, 20047, 'dark', .8, ST[9], ST[11]-ST[9]))
print(score(M, 20063, 'epic', .95, ST[11], ST[13]-ST[11]))
print(score(M, 20071, 'dark', .75, ST[13], ST[15]-ST[13]))
print(score(M, 20089, 'epic', .95, ST[15], ST[18]-ST[15]))
print(score(M, 20101, 'tender', .95, ST[18], T-ST[18]))
drums(M, ST[12], 2.6, 144, .4); drums(M, ST[15], ST[17]-ST[15]+2.6, 128, .35)
# ---------------- sfx (times mirror shots_b.part) ----------------
for i in range(1,len(ST)): M.add(whoosh(.4), ST[i]-.25, .16)
W=lambda i,w,n=0: wt(i,w,n)
# hook
M.add(slide(True,.25), .02, .25); lie(.52,1.1); t2=W(0,'BRICK')-.06; M.add(whoosh(.4),1.2,.25); lie(t2,1.25,.9); lie(t2+.3,.9,1.05); lie(t2+.6,.9,1.15); M.add(boom(70), t2+.15, .5)
# how many?
M.add(ding(1760), ST[1]+.1, .2)
for j in range(10): M.add(clunk(.9+j*.07), ST[1]+j*.27+.16, .5)
# three liars
p1=W(2,'POOF!')-.08; c1=W(2,'I already')-.1; p2=W(2,'POOF!',1)-.08; c2=W(2,'The FISH')-.1; p3=W(2,'POOF, POOF,')-.1
M.add(bzz(.5), ST[2]+.2, .12); M.add(bzz(.4), ST[2]+.8, .1); lie(p1); M.add(whoosh(.3), c1-.1, .25); M.add(scratch()*.5, c1+.2, .2); lie(p2,1,1.05); M.add(whoosh(.3), c2-.1, .25); M.add(slide(True,.4), c2+.3, .3)
for j in range(3): lie(p3+j*.3,.85,1+j*.1)
# mayor
M.add(slide(True,1.2), ST[3]+.4, .22); M.add(creak(1.6), ST[3]+.5, .25); fanfare(W(3,'decoration')-.3, .28, -2); M.add(sparkle(), W(3,'decoration'), .3)
# empty back
feet(ST[4]+.1, 1.3, 3.2, .1); M.add(shimmer(.9), W(4,'EMPTY.')-.1, .25); M.add(boing(), W(4,"CAN'T"), .2)
# hide and seek / cards / soup
tY=W(5,'YES,')-.1; tN=W(5,'I have')-.1; tS=W(5,'SALTY!')-.12; M.add(boing(), tY, .45); M.add(pop2(), tY+.02, .4); M.add(whoosh(.3), W(5,'CARDS?')-.2, .25); M.add(snip(), tN, .3); M.add(wah(), tN+.25, .22); M.add(whoosh(.3), W(5,"Grandma's")-.2, .25); M.add(splat(), tS, .4); M.add(gasp(), tS+.25, .35)
# feather
feet(ST[6]+.1, 1.9, 3.4, .12); crowdLaugh(ST[6]+.4, 1.4, .22); tF=W(6,'FEATHER.')-.05; M.add(puff(), tF-.1, .25); M.add(knock()*.6, tF, .35); M.add(wind(1.8), W(6,'They called')-.2, .3)
# one tiny lie
tH=W(7,'Do')-.1; M.add(shimmer(1.2), ST[7]+.1, .3); M.add(slide(True,.4), tH, .25); M.add(sparkle(), tH+.2, .25); M.add(hum_up(ST[8]-tH-.95,70,200), tH+.95, .35)
for j in range(4): M.add(heart()*.8, tH+1.0+j*.36, .4)
M.add(poofS(), ST[8]+.15, .4); M.add(wah(), ST[8]+.45, .35)
# storm bed
sA=ST[9]-.1; sB=ST[17]+2.9; M.add(rainS(sB-sA+.6), sA, .42); M.add(wind(sB-sA), sA, .3)
def th(at,g=.6): M.add(crack(), at, g*.7); M.add(thunder(), at+.03, g)
tb=W(9,'DAM')-.05; th(ST[9]+.1); th(ST[9]+1.0,.45); M.add(creak(1.2), ST[9]+.3, .4); M.add(crackle(1.0), ST[9]+.5, .5); th(tb,.7); M.add(boom(45), tb, 1.0); M.add(roar(2.2,60,1200), tb+.02, .7)
for j in range(12): M.add(clunk(.45+rng.random()*.3), tb+.1+j*.11, .4)
M.add(waterS(ST[17]+2.9-tb), tb+.2, .55); M.add(splash(), tb+.9, .5)
# tower bell / too heavy
tB=W(10,'But')-.15; D10=D(10); t2b=ST[10]+(tB-ST[10])+(ST[10]+D10-tB)*.5; L=t2b-tB; M.add(roar(1.2,80,1500), ST[10], .5); M.add(splash(), ST[10]+.4, .5); th(ST[10]+.35,.4); th(ST[10]+1.45,.5); M.add(bong()*.25, ST[10]+1.15, .4)
for a in (tB,t2b):
    tf=a+L*.42; M.add(creak(.5), a, .4); M.add(crack(), tf, .9); M.add(crack(), tf+.04, .6); M.add(slide(False,.4), tf+.05, .3); M.add(splash(), tf+.62, .75); M.add(clunk(.7), tf+.62, .5); th(a+.1,.35)
# only me
tM=W(11,'ME.')-.3; feet(ST[11]+.1, tM-ST[11], 3.6, .14); th(ST[11]+.15,.45); M.add(riser(tM-ST[11]), ST[11], .25); th(tM,.7); M.add(boom(60), tM, .6)
# climb / slip / jump / bong
tS=W(12,'SLIPPED!')-.1; tJ=W(12,'JUMPED!')-.15; tG=tJ+.42; tL=tG+.62; tT=tL+.36; tBo=tT+.4
for j in range(int((tS-ST[12])*9)): M.add(knock()*.5, ST[12]+j/9, .35)
M.add(crack(), tS, .9); M.add(gasp(), tS+.05, .5); M.add(slide(False,.3), tS+.02, .25); th(tS,.4); M.add(whoosh(.5), tJ-.05, .6); M.add(clank(), tG, .35); M.add(creak(.6), tG, .4); M.add(whoosh(.7), tG+.05, .5); th(tG+.1,.4); M.add(whoosh(.5), tL, .6); M.add(thump(), tT-.02, .6); M.add(riser(.9), tT-.5, .35)
M.add(bong(), tBo, 1.0); M.add(boom(50), tBo, .7); M.add(bong(), ST[13]-.05, .5); M.add(bong(), ST[14]-.1, .22)
tA=W(13,'But')-.12
for j in range(8): M.add(tick(), ST[13]+.1+j*.1, .2)
M.add(splash(), tA+.1, .35); M.add(gasp(), tA+.1, .4); th(tA+.9,.4); M.add(splash(), W(13,'NOBODY'), .35); M.add(clunk(.8), W(13,'NOBODY')+.4, .3)
tT2=W(14,'TELL')-.08; th(tT2,.5); M.add(boom(60), tT2, .5); M.add(whoosh(.9), tT2, .35)
# confessions: pops
cA=ST[15]; cB=W(15,'I NEVER')-.1; cC=W(15,'The fish')-.1
for a,b,n in ((cA,cB,9),(cB,cC,9),(cC,ST[16],8)):
    L=b-a; tp=a+L*.42
    for j in range(n): bubpop(tp+j/n*L*.42, .55); M.add(whoosh(.25), tp+j/n*L*.42, .12)
    M.add(cheer(.7,.6), tp+L*.35, .22)
# mayor
tN=W(16,'I NEVER')-.1; tX=W(16,'DAM!')+.35; M.add(creak(1.0), tN, .3); M.add(riser(tX-tN), tN, .3)
for j in range(10): M.add(clunk(1.2)*.5, tN+.2+j*(tX-tN-.2)/10, .15+.02*j)
M.add(boom(42), tX, 1.0); M.add(poofS(), tX, .8); th(tX,.5)
for j in range(26): M.add(clunk(.6+rng.random()*.7), tX+.03+rng.random()*.9, .45)
# wall building + water stops
tW=W(17,'and the')-.1
for j in range(60): M.add(clunk(.7+rng.random()*.8), ST[17]+.25+j/60*(tW-ST[17]-.2), .3+rng.random()*.2)
M.add(riser(tW-ST[17]), ST[17], .25); M.add(boom(45), tW+.05, .9); M.add(splash(), tW+.03, .9); M.add(splash(), tW+.3, .5); M.add(cheer(2.2,1.0), tW+.7, .45)
# morning
M.add(sparkle(), ST[18]+.05, .3); M.add(cheer(2.2,.8), ST[18]+.1, .3)
for j in range(5): M.add(peep(2,3000+rng.random()*900), ST[18]+.2+j*1.9, .12)
for j in range(4): M.add(crackle(.12)*.6, ST[18]+.25+j*.12, .35)
tWs=W(18,'WAS')-.3; M.add(ding(1500), tWs, .2); M.add(laughS(1.1,190), tWs+.6, .22)
crowdLaugh(ST[19]+.2, 1.6, .15); M.add(cheer(1.4,.7), ST[19]+1.4, .3); tY2=W(19,'YES,')-.12; M.add(boing(), tY2, .45); M.add(pop2(), tY2+.02, .4); crowdLaugh(tY2+.4, 1.7, .32)
M.add(shimmer(1.8), ST[20]+.1, .3); M.add(sparkle(), W(20,'LIGHT'), .35)
M.add(slide(True,.4), ST[21]+.05, .28); M.add(ding(1320), ST[21]+.35, .2)
for j in range(5): M.add(clunk(1+j*.08), ST[21]+.4+j*.27, .22)
M.add(cheer(2.0,.6), T-3.2, .18)
_p=np.percentile(np.abs(M.m),99.7); M.m=_p*np.tanh(M.m/_p)  # soft limit: the bell/boom peaks no longer push the brick clunks down
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
if len(sys.argv)>1: sf.write('fx.wav',M.m/np.max(np.abs(M.m))*.2,SR)
