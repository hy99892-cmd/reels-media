import sys; sys.path.insert(0,'/home/claude/toolsB')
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
def babble(ln,voices=6,g=1.0):  # crowd chatter: syllable-modulated formant noise + pitched hums
    n=int(ln*SR); tt=np.arange(n)/SR; out=np.zeros(n)
    for v in range(voices):
        f0=110+rng.random()*180; rate=5+rng.random()*4; ph=rng.random()*6
        am=np.clip(np.sin(2*np.pi*rate*tt+ph)+np.sin(2*np.pi*rate*.37*tt+ph*2)*.6,0,None)**1.5
        fr=f0*(1+.15*np.sin(2*np.pi*rate*.5*tt+ph)); x=sum(np.sin(2*np.pi*np.cumsum(fr)/SR*k)/k for k in range(1,7))
        x=ss.lfilter(*ss.butter(2,[350/(SR/2),2200/(SR/2)],'band'),x); out+=x*am
    return out/np.max(np.abs(out))*np.minimum(1,tt/.15)*np.minimum(1,(ln-tt)/.3)*.5*g
# ================= s22 "The line between two colours" =================
def whistle(ln=.7):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=2900+260*np.sign(np.sin(2*np.pi*28*tt)); x=np.sin(2*np.pi*np.cumsum(fr)/SR)+ss.lfilter(*ss.butter(2,[2500/(SR/2),4000/(SR/2)],'band'),rng.standard_normal(n))*.3
    return x*np.minimum(1,tt/.02)*np.minimum(1,(ln-tt)/.08)*.4
def grow(ln=1.5):  # rising sparkly rustle for grass
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1500/(SR/2),7000/(SR/2)],'band'); x=ss.lfilter(b,a,rng.standard_normal(n))*(.4+.6*np.abs(np.sin(2*np.pi*9*tt)))
    return x*np.minimum(1,tt/(ln*.6))*np.minimum(1,(ln-tt)/.3)*.35
# ================= s23 "The Gardener class" =================
def magic(ln=1.4):  # dark rising shimmer for a shadow standing up
    return hum_up(ln, 70, 280)*.8+shimmer(ln)[:int(ln*SR)]*.6
def swordring():
    n=int(1.4*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f0*tt)*np.exp(-tt*d) for f0,d in [(1760,2),(2637,3),(3520,4),(5274,6)])*.3
def fireS(ln=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),3000/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.minimum(1,tt/.05)*np.exp(-tt*1.5)*.8+crackle(ln)[:n]*.5
def hiss(ln=1.6):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[3000/(SR/2),9000/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.minimum(1,tt/.05)*np.exp(-tt*1.2)*.7
def rumble(ln=2.5):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[30/(SR/2),220/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.minimum(1,tt/.15)*np.minimum(1,(ln-tt)/.5)*3.0
def creakBig(ln=1.4): return creak(ln)*2.0+roll(ln)*.6
# ================= s24 "Speed One" =================
def zoom(ln=.5):  # fast whoosh with a doppler pitch drop
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[600/(SR/2),6000/(SR/2)],'band'); x=ss.lfilter(b,a,rng.standard_normal(n)); fr=1200*np.exp(-tt*3); x+=np.sin(2*np.pi*np.cumsum(fr)/SR)*.3
    return x*np.sin(np.pi*tt/ln)**2*.8
def confpop():
    n=int(.6*SR); tt=np.arange(n)/SR; x=np.sin(2*np.pi*(160*np.exp(-tt*30)+60)*tt)*np.exp(-tt*12)*1.2; b,a=ss.butter(2,[800/(SR/2),7000/(SR/2)],'band'); x+=ss.lfilter(b,a,rng.standard_normal(n))*np.exp(-tt*8)*.6; return x
def snore(ln=1.6):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[90/(SR/2),700/(SR/2)],'band'); x=ss.lfilter(b,a,rng.standard_normal(n)); return x*np.clip(np.sin(2*np.pi*tt/ln),0,1)**2*1.4
def thud(): n=int(.35*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(110*np.exp(-tt*16)+55)*tt)*np.exp(-tt*12)
# ================= s25 "The Squeaky Flute" =================
def fluteN(m, ln=.35, g=1.0, vib=1.0):  # breathy flute note
    n=int((ln+.12)*SR); tt=np.arange(n)/SR; fr=f(m)*(1+.006*vib*np.sin(2*np.pi*5.5*tt)); ph=np.cumsum(fr)/SR
    x=np.sin(2*np.pi*ph)+.18*np.sin(4*np.pi*ph)+.06*np.sin(6*np.pi*ph); br=ss.lfilter(*ss.butter(2,[f(m)*.8/(SR/2),min(.99,f(m)*3/(SR/2))],'band'),rng.standard_normal(n))*.25
    e=np.minimum(1,tt/.04)*np.minimum(1,np.maximum(0,(ln+.1-tt))/.1); return (x+br)*e*.35*g
def squeakF(ln=.5):  # the one squeaky note: sharp, wobbly, overblown
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f(96)*(1+.03*np.sin(2*np.pi*11*tt))*(1+.04*np.minimum(1,tt/.08)); ph=np.cumsum(fr)/SR
    x=np.sin(2*np.pi*ph)+.4*np.sign(np.sin(2*np.pi*ph))*.3+ss.lfilter(*ss.butter(2,[2000/(SR/2),9000/(SR/2)],'band'),rng.standard_normal(n))*.35
    return x*np.minimum(1,tt/.02)*np.minimum(1,(ln-tt)/.08)*.45
TUNE=[(79,.25),(81,.25),(83,.25),(79,.25),(86,.5),(83,.25),(81,.25),(79,.25),(76,.25),(79,.5),(74,.5)]
def tune(t0,ln,g=.5,tr=0):
    tt=t0
    while tt<t0+ln:
        for m,d in TUNE:
            if tt>=t0+ln: break
            M.add(fluteN(m+tr,d*.9),tt,g); tt+=d
def rsq(): return squeak(3000+rng.random()*2500,.12+rng.random()*.1)
def ratsq(t0,ln,rate=6,g=.25):
    for j in range(int(ln*rate)): M.add(rsq(),t0+rng.random()*ln,g*(.4+rng.random()*.6))
def scurry(ln,g=1.0):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[1500/(SR/2),7000/(SR/2)],'band'); x=ss.lfilter(b,a,rng.standard_normal(n))*(.5+.5*np.abs(np.sin(2*np.pi*23*tt)))
    return x*np.minimum(1,tt/.4)*np.minimum(1,(ln-tt)/.5)*.4*g
def munch(t0,ln,g=.4):
    for j in range(int(ln*9)): tj=t0+j/9+rng.random()*.03; gj=g*(.5+rng.random()*.5); M.add(crack()*.5,tj,gj); M.add(pop2()*.5,tj,gj)
def shh(ln=.9):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[2500/(SR/2),8000/(SR/2)],'band'); return ss.lfilter(b,a,rng.standard_normal(n))*np.minimum(1,tt/.05)*np.minimum(1,(ln-tt)/.2)*.8
def kettleW(ln):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=2400+300*np.minimum(1,tt/.6)+40*np.sin(2*np.pi*6*tt); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(1,tt/.3)*np.minimum(1,(ln-tt)/.08)*.25
def tapS(t0,ln,rate=2.48,g=.35):
    tt=t0
    while tt<t0+ln: M.add(thud()*.6,tt,g); M.add(wtick()*.5,tt,g); tt+=1/rate

S=lambda i: ST[i]
W=lambda i,w,n=0: wt(i,w,n)
def strain(ln=1.4):  # effort grunt
    n=int(ln*SR); tt=np.arange(n)/SR; fr=140+30*np.sin(2*np.pi*7*tt); ph=np.cumsum(fr)/SR; x=sum(np.sin(2*np.pi*ph*k)/k for k in range(1,9)); x=ss.lfilter(*ss.butter(2,[300/(SR/2),1800/(SR/2)],'band'),x)
    return x*np.minimum(1,tt/.15)*np.minimum(1,(ln-tt)/.2)*.5
def rip(ln=.6):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[800/(SR/2),6000/(SR/2)],'band'); x=ss.lfilter(b,a,rng.standard_normal(n))*(.5+.5*(np.sin(2*np.pi*60*tt)>0)); return x*np.minimum(1,tt/.02)*np.exp(-tt*4)*1.2
def snapR(): n=int(.25*SR); tt=np.arange(n)/SR; x=ss.lfilter(*ss.butter(2,900/(SR/2),'high'),rng.standard_normal(n))*np.exp(-tt*30); return x*1.2+np.sin(2*np.pi*(300*np.exp(-tt*20)+90)*tt)*np.exp(-tt*18)*.6
def schwing(ln=1.6):  # sword sliding out: rising metallic scrape + ring
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[2500/(SR/2),9000/(SR/2)],'band'); x=ss.lfilter(b,a,rng.standard_normal(n))*np.minimum(1,tt/.1)*np.exp(-tt*2.2)*.5
    fr=1800+2200*np.minimum(1,tt/.5); x+=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*2)*.15; return x
print(score(M, 29011, 'epic', .6, 0, ST[3]))
print(score(M, 29023, 'tender', .7, ST[3], ST[5]-ST[3]))
print(score(M, 29039, 'tender', .65, ST[5], ST[8]-ST[5]))
print(score(M, 29047, 'dark', .85, ST[8], ST[12]-ST[8]))
print(score(M, 29057, 'epic', .95, ST[12], ST[14]-ST[12]))
print(score(M, 29069, 'tender', .85, ST[14], T-ST[14]))
for i in range(1,len(ST)): M.add(whoosh(.4), ST[i]-.25, .14)
M.add(babble(ST[3],8), 0, .12)
M.add(fireS(1.6), ST[0]+.3, .5); M.add(whoosh(.6), ST[0]+.3, .4); M.add(cheer(2.0), ST[0]+.5, .3)
M.add(shimmer(1.6), W(0,'KEEP')-.1, .35); M.add(boom(60), W(0,'WRAPPED.')-.05, .45)
for w in ['MANY','COMMENT','NUMBER!']: M.add(pop2(), W(1,w)-.03, .35)
M.add(snip(), W(2,'SNAP.')-.05, .8); M.add(fireS(1.2), W(2,'SNAP.'), .6); M.add(whoosh(.5), W(2,'SNAP.'), .45); M.add(cheer(2.0), W(2,'NEVER'), .3); M.add(fireS(1.5), W(2,'NEVER'), .3)
M.add(shimmer(1.8), W(3,'GLOWS')-.1, .4); M.add(sparkle(), W(3,'GLOWS'), .3)
M.add(shimmer(2.2), ST[4]+.2, .25); M.add(boom(50), W(4,'NECESSARY.')-.05, .35)
M.add(punch(), W(5,'PUSHED'), .5); M.add(splash(), W(5,'PUSHED')+.5, .8); crowdLaugh(W(5,'PUSHED')+.7, 2.0, .4)
M.add(fireS(.8), W(6,'TOASTED')-.15, .6); M.add(hiss(1.0), W(6,'TOASTED')+.3, .25); crowdLaugh(W(6,'THANK')+.3, 1.4, .3)
crowdLaugh(ST[7]+.1, 2.6, .45)
for j in range(14): M.add(tick(), W(7,'STAYED')+j*((W(7,'NINETY')-W(7,'STAYED')+.9)/14), .3)
M.add(ding(), W(7,'NINETY')+.6, .35)
M.add(wind(ST[14]-ST[8], .8), ST[8], .4); M.add(rainS(ST[14]-ST[8]), ST[8], .5); M.add(thunder(), W(8,'STORM')-.05, .9); M.add(waterS(2.0,.5), W(8,'RIVER'), .4); M.add(creakBig(1.2), W(8,'CRACKED.')-.1, .7); M.add(crack(), W(8,'CRACKED.'), .8)
feet(ST[9], W(9,'FIRE')-ST[9], 7, .16); M.add(fireS(.8), W(9,'FIRE')-.1, .35); M.add(hiss(1.4), W(9,'FIZZLED')-.05, .55)
M.add(waterS(ST[14]-ST[10], .7), ST[10], .5); M.add(rumble(1.5), W(10,'FELL')-.1, .6); M.add(splash(), W(10,'FELL')+.8, .8); M.add(gasp(), W(10,'HANGING')-.2, .4)
M.add(heart(), ST[11]+.3, .4); M.add(heart(), ST[11]+1.1, .4); M.add(heart(), W(11,'LOOKED'), .35); M.add(riser(1.4), W(11,'THIS')-.4, .35)
M.add(rip(), W(12,'PULLED')+.1, .5); M.add(magic(1.6), W(12,'PULLED'), .4); M.add(boom(45), W(12,'LIGHT')-.05, .9); M.add(shimmer(2.5), W(12,'LIGHT'), .5); M.add(thunder(), W(12,'SPLIT')-.05, .5)
M.add(whoosh(.8), ST[13]+.05, .6); M.add(thud(), W(13,'HAND.')-.1, .6); M.add(strain(1.0), W(13,'PULLED')-.1, .45); M.add(boom(70), W(13,'PULLED'), .45); M.add(sparkle(), W(13,'OUT.'), .4)
M.add(cricket(), ST[14]+.3, .2); M.add(rainS(2.0), ST[14], .15); feet(W(14,'WALKED'), D(14)-(W(14,'WALKED')-ST[14]), 2.6, .12)
M.add(knock(), ST[15]+.4, .5); M.add(knock(), ST[15]+.65, .5); M.add(sparkle(), W(15,'GAVE')+.2, .35)
M.add(babble(D(16),8), ST[16], .1); feet(ST[16], D(16), 3.2, .1); M.add(sparkle(), W(16,'KNOWING')-.05, .4)
M.add(cheer(3.0), ST[17]+.2, .3); M.add(confpop(), ST[17]+.2, .4)
for j in range(4): M.add(pop2(), ST[17]+.8+j*.25, .25)
_p=np.percentile(np.abs(M.m),99.7); M.m=_p*np.tanh(M.m/_p)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
