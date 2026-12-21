import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
# key times come from anim.html (window.KT -> kt.json) so picture and sound share one source
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
K=json.load(open('kt.json'))
rs=np.random.RandomState(49)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def thumpS(p=1.0):  # deep lub-dub
    n=int(.8*SR); tt=np.arange(n)/SR; fr=48*p+60*np.exp(-tt*30); a=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*11); b=np.zeros(n); k=int(.23*SR); b[k:]=a[:n-k]*.65; return a+b
def clang(f0=520,L=1.6):  # struck metal, inharmonic partials
    n=int(L*SR); tt=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f0*r*tt+rs.rand()*6)*np.exp(-tt*(2.2+r*1.1))/(1+i*.35) for i,r in enumerate([1,1.51,2.33,2.87,3.94,5.2,6.7]))
    b,a=ss.butter(2,3000/(SR/2),'high'); return s*.5+ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*45)*1.2
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def tinkle(L=2.0,d=34):  # falling glass
    n=int((L+.5)*SR); s=np.zeros(n)
    for i in range(d):
        st=int(L*rs.rand()**1.6*SR); m=int(.4*SR); t2=np.arange(m)/SR; s[st:st+m]+=np.sin(2*np.pi*(2400+rs.rand()*4800)*t2)*np.exp(-t2*16)*(.3+rs.rand()*.7)
    return s*.5
def fire(L,a=.15,d=.5):  # low roar + crackle
    n=int(L*SR); b,c=ss.butter(2,[90/(SR/2),1100/(SR/2)],'band'); nz=ss.lfilter(b,c,rs.randn(n)); lf=np.interp(np.arange(n),np.linspace(0,n,int(L*14)+2),.6+.6*rs.rand(int(L*14)+2)); cr=(rs.rand(n)<.0006)*rs.rand(n); cr=np.convolve(cr,np.exp(-np.arange(500)/60)*np.sign(rs.randn(500)),'same')
    return (nz*lf*2.2+cr*1.2)*env(a,d,L)
def creak(L=.9):
    n=int(L*SR); tt=np.arange(n)/SR; fr=170+110*np.sin(tt*5)+30*np.sin(tt*31); s=ss.sawtooth(2*np.pi*np.cumsum(fr)/SR); b,a=ss.butter(2,[500/(SR/2),2600/(SR/2)],'band'); return ss.lfilter(b,a,s*(rs.rand(n)*.5+.5))*env(.05,.3,L)*1.3
def click():
    n=int(.2*SR); tt=np.arange(n)/SR; return (rs.randn(n)*np.exp(-tt*160)+np.sin(2*np.pi*1900*tt)*np.exp(-tt*50)*.6)
def rumble(L):
    n=int(L*SR); b,a=ss.butter(2,120/(SR/2)); tt=np.arange(n)/SR; return ss.lfilter(b,a,rs.randn(n))*env(.15,.6,L)*3*(1+.4*np.sin(tt*23))
def sizzle(L=1.4):
    n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,4000/(SR/2),'high'); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*2.4)*np.minimum(1,tt/.02)
def stone():
    n=int(.7*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[80/(SR/2),900/(SR/2)],'band'); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*9)*3
def fstep():
    n=int(.12*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*40)*2

S9=ST[9]; B=K['BEATW']
print(score(M, 4903, 'dark', .9, 0, S9+.1))
# "But listen": the music stops; only a thin low drone until the price
M.add(rumble(3.2),S9,.12)
print(score(M, 4909, 'tender', .8, ST[11]-.1, B-ST[11]-.25))
print(score(M, 4919, 'epic', 1.05, B+.35, T-B-.35))
# ---- hook ----
for q,b in enumerate([.02,.64,1.26]): M.add(thumpS(1.1),b,1.0); M.add(boom(50),b,.35)
M.add(whoosh(1.4),.0,.25); M.add(slam(),.32,.3); M.add(riser(.9),.65,.2)
for q in range(4): M.add(click(),.92+q*.14,.25)
M.add(clang(700,.5),1.5,.12)
N=K['NUMW']
for n in N: M.add(whoosh(.35),n-.2,.3); M.add(slam(),n,.35)
M.add(tinkle(.7,14),N[0],.35); M.add(chime(1568),N[0],.1); M.add(stone(),N[1]+.04,.7); M.add(boom(45),N[1]+.04,.5); M.add(fire(.95,.02,.3),N[2],.6); M.add(whoosh(.6),N[2],.35); M.add(clang(430,1.0),N[3]+.04,.3); M.add(click(),N[3]+.2,.4)
for q in range(4): M.add(whoosh(.25),ST[2]-.1+q*.07,.2); M.add(ding([784,880,988,1175][q]),ST[2]+.05+q*.07,.05)
q=0
while K['COMMW']-.1+q*.3<ST[3]-.1: M.add(tick(),K['COMMW']-.1+q*.3,.25); M.add(chime([784,880,988,1175][q%4]),K['COMMW']-.1+q*.3,.05); q+=1
# ---- shadow + dagger ----
M.add(rumble(1.6),ST[3]-.1,.6); M.add(boom(35),K['SHADW'],.7); M.add(whisper_s(1.5),K['SHADW'],.12); M.add(slam(),K['SHADW'],.3)
M.add(whoosh(.5),K['DAGW']-.25,.35); M.add(clang(880,1.6),K['DAGW'],.25)
for q in range(4): M.add(click(),K['LIESW']-.24+q*.1,.35)
M.add(slam(),K['LIESW'],.5); M.add(boom(40),K['LIESW'],.6)
for q in range(4): M.add(whoosh(.3),K['COMESW']+.1+q*.13,.3); M.add(clang(900+q*110,.4),K['COMESW']+.3+q*.13,.1)
M.add(slam(),K['FOURW']-.1,.3); M.add(riser(.9),ST[4]-1.0,.25); M.add(whoosh(.5),ST[4]-.4,.4)
# ---- glass / gold ----
M.add(whoosh(.5),K['HIT']-.42,.5); M.add(shatter(),K['HIT'],.75); M.add(shatter(),K['HIT']+.05,.4); M.add(boom(55),K['HIT'],.7); M.add(tinkle(2.2,46),K['HIT']+.2,.32); M.add(slam(),K['FEELW']-.05,.25)
M.add(tinkle(1.1,26)[::-1],ST[5]-.1,.3); M.add(riser(1.0),K['GOLDW']-.35,.12)
for q,fr in enumerate([523,659,784,1046,1318]): M.add(chime(fr),K['GOLDW']+.1+q*.13,.1)
M.add(boom(60),K['GOLDW']+.7,.4); M.add(chime(1046),K['GOLDW']+.7,.14); M.add(chime(1568),K['SHINEW']+.3,.1)
# ---- stone ----
M.add(whoosh(.5),K['SNAPW']-.42,.5); M.add(clang(620,1.0),K['SNAPW'],.55); M.add(stone(),K['SNAPW'],.9); M.add(slam(),K['SNAPW'],.5); M.add(clang(1100,.7),K['SNAPW']+.75,.12); M.add(clang(1300,.5),K['SNAPW']+.95,.08)
for q in range(3): M.add(stone(),K['NOTHW']-.12+q*.06,.8)
M.add(boom(40),K['NOTHW'],.4)
for q in range(4): M.add(fstep(),K['HUGW']-1.05+q*.24,.3)
M.add(stone(),K['HUGW']-.1,.5); M.add(knock(),K['HUGW']-.1,.5)
# ---- fire ----
M.add(fire(ST[8]-ST[7]+.1,.1,.5),ST[7]-.1,.34); M.add(whoosh(.5),K['MELT0']-.3,.35); M.add(sizzle(2.0),K['MELT0']+.05,.22); 
for q in range(6): M.add(sizzle(.4),K['MELT0']+.75+q*.2,.12)
for q in range(4): M.add(fstep(),K['HELPIN']+.1+q*.2,.22)
M.add(fire(1.3,.02,.9),K['BURNW']-.05,.9); M.add(whoosh(.7),K['BURNW']-.1,.55); M.add(sizzle(1.4),K['BURNW']+.05,.3); M.add(slam(),K['BURNW'],.3)
# ---- caged ----
M.add(creak(.6),ST[8]+.1,.12)
for q,b in enumerate(K['BNC']): M.add(whoosh(.25),b-.2,.3); M.add(clang([520,600,480,660,560][q],1.3),b,.5 if q==0 else .32); M.add(knock(),b,.4)
M.add(slam(),K['NEVW'],.3)
# silence: three soft pulses that are not his, then nothing
for q in range(2): M.add(heart(),K['LISW']+.45+q*.8,.28)
M.add(slam(),K['PRICEW']+.02,.35); M.add(rumble(1.8),K['PRICEW']-.2,.4)
for q in range(4): M.add(knock(),K['PRICEW']+q*.2,.3)
# ---- lock + door ----
M.add(whoosh(.5),ST[12]-.25,.3); M.add(clang(980,.9),ST[12]+.1,.12); M.add(slam(),K['INSW']-.05,.25)
for q in range(4): M.add(fstep(),ST[12]+1.3+q*.3,.3)
M.add(click(),K['OPENW']-.12,.6); M.add(clang(820,.8),K['OPENW'],.3); M.add(creak(.9),K['OPENW']+.1,.35); M.add(clang(500,.6),K['OPENW']+.55,.15); M.add(riser(1.1),K['OPENW']+.1,.18)
for q,fr in enumerate([392,523,659]): M.add(chime(fr),K['OPENW']+.2+q*.12,.1)
# ---- one beat ----
M.add(thumpS(.95),B,1.5); M.add(boom(30),B,1.2); M.add(slam(),B,.6); M.add(clang(380,1.4),B+.02,.2); M.add(tinkle(1.2,18),B+.05,.12)
M.add(whoosh(1.6),K['WAVE0']-.1,.6); M.add(riser(.6),B+.05,.2); M.add(rumble(1.8),K['WAVE0'],.5); M.add(whisper_s(1.4)[::-1],K['WAVE0']+.4,.2)
for q,fr in enumerate([523,659,784,1046,1318,1568]): M.add(chime(fr),K['WAVE0']+.35+q*.14,.1)
q=1
while B+q*K['PER']<K['END']: M.add(thumpS(1.0),B+q*K['PER'],.62 if q<7 else .45); q+=1
M.add(slam(),K['COLW']+.25,.35); M.add(chime(1046),K['COLW']+.25,.1)
M.add(whoosh(.4),ST[16]-.25,.25); M.add(slam(),K['BRKW'],.22); M.add(slam(),K['NBEATW']-.08,.4); M.add(creak(.4),ST[16]+.3,.08)
# ---- end ----
M.add(whoosh(.4),ST[17]-.25,.25); M.add(slam(),K['WHICHW']+.02,.3)
for q in range(4): M.add(chime([784,880,988,1175][q]),K['NUM2']+q*.35,.09); M.add(click(),K['NUM2']+q*.35,.2)
M.add(slam(),K['NUM2']+.02,.3); M.add(ding(1320),K['END']+.05,.05)
# the one big heartbeat is far louder than the rest: soft-limit so it does not push the music and SFX down
p=np.percentile(np.abs(M.m),98.5); M.m=np.tanh(M.m/p)*p; print('knee',p)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
