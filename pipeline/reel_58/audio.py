import sys; sys.path.insert(0,'/home/claude/tools58')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T); K=json.load(open('kt.json'))
rs=np.random.RandomState(58)
def bp_(lo,hi,x):
    b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,x)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def pop(fr=900):
    n=int(.15*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt*(1+tt*4))*np.exp(-tt*30)
def buzz(L=.35):
    n=int(L*SR); tt=np.arange(n)/SR; return ss.sawtooth(2*np.pi*150*tt)*(np.sin(2*np.pi*22*tt)>0)*env(.01,.05,L)*.35
def ringb(L=1.0):
    n=int(L*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*2400*tt)+.5*np.sin(2*np.pi*3100*tt))*(np.sin(2*np.pi*16*tt)>0)*env(.005,.05,L)*.25
def thunder(L=3.0):
    n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,180/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n)); return nz*np.exp(-tt*1.3)*(1+.6*np.sin(2*np.pi*3*tt))*3
def crack():
    n=int(.25*SR); tt=np.arange(n)/SR; return bp_(1500,8000,rs.randn(n))*np.exp(-tt*25)*1.5
def rumble(L=.8):
    n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,250/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*4)*2
def down():
    n=int(.9*SR); tt=np.arange(n)/SR; fr=700*np.exp(-tt*2.2); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*3)*.6
def mutter(L=1.6):
    n=int(L*SR); tt=np.arange(n)/SR; return bp_(300,1800,rs.randn(n))*(.5+.5*np.sin(2*np.pi*5*tt+rs.rand()*6))*env(.1,.3,L)*.5
def wind(L):
    n=int(L*SR); tt=np.arange(n)/SR; return bp_(200,1400,rs.randn(n))*(.6+.4*np.sin(2*np.pi*.4*tt))*env(.5,.8,L)*.6
print(score(M,5801,'dark',.8,0,K['STORM']+.3))
print(score(M,5807,'epic',.9,K['STORM']-.1,K['CLEAR']-K['STORM']+.6))
print(score(M,5813,'tender',.85,K['CLEAR']+.2,T-K['CLEAR']-.2))
M.add(slam(),0,.4); M.add(boom(50),0,.35); M.add(slam(),K['DID']-.2,.3); M.add(ding(1320),K['COMM1']-.15,.07)
for i in range(12): M.add(pop(700+i*40),K['COMM1']+i*.09,.12)
M.add(slam(),K['TWELVE']-.1,.3); M.add(rain(T),0,.18)
for r in ['R1','R2','R3','R4','R5']:
    M.add(slam(),K[r]-.15,.4); M.add(boom(46),K[r]-.15,.3); M.add(whoosh(.4),K[r]-.5,.18); M.add(slam(),K[r]+.8,.25)
for d in K['DROPS']:
    M.add(crack(),d-.45,.35); M.add(rumble(),d,.4); M.add(down(),d+.05,.22)
for q in range(4): M.add(buzz(.25),K['JANT']-.4+q*.35,.18)
for q in range(4): M.add(buzz(.25),K['MAYT']-.3+q*.35,.15)
M.add(ringb(1.4),K['R2']+.2,.18); M.add(ringb(.6),K['APRT']-.3,.15); M.add(punch(),K['APRT']+.2,.2); M.add(punch(),K['TWICE'],.2)
M.add(ding(1568),K['MART']+.1,.06); M.add(slam(),K['MONW']-.1,.3)
M.add(mutter(2.4),K['R4']+.2,.35); M.add(mutter(2.0),K['JUNT']-.5,.3); M.add(whoosh(.8),K['BLOW']-.25,.45)
M.add(boom(70),K['AUGT']+.1,.15); M.add(boom(70),K['OCTT']+.1,.15)
M.add(whoosh(.35),K['TWO']-.25,.2); M.add(slam(),K['TWO']-.1,.35)
M.add(wind(K['CLEAR']-K['STORM']+1.2),K['STORM']-.4,.6); M.add(rain(K['CLEAR']-K['STORM']+.8),K['STORM']-.3,.5)
M.add(crack(),K['STORM']-.05,.6); M.add(thunder(),K['STORM'],.5); M.add(crack(),K['JULT']+.4,.5); M.add(thunder(2.2),K['JULT']+.45,.35); M.add(whoosh(1.0),K['STOPS']+.1,.4)
M.add(riser(1.6),K['BOLT']-1.7,.15); M.add(crack(),K['BOLT'],.8); M.add(thunder(),K['BOLT'],.6); M.add(punch(),K['BOLT'],.45); M.add(boom(40),K['BOLT'],.45)
for q,fr in enumerate([523,659,784,1046,1318]): M.add(chime(fr),K['CROWN']+.5+q*.18,.06)
M.add(slam(),K['STRONG']-.3,.3); M.add(slam(),K['EXC']-.3,.35); M.add(boom(44),K['EXC']-.3,.3)
for i in range(12): M.add(pop(800+i*30),K['WHAT2']-.2+i*.05,.1)
M.add(ding(1320),K['COMM2']-.1,.06); M.add(ding(1568),K['END']+.05,.05)
pk=np.max(np.abs(M.m)); C=.62*pk; M.m=np.tanh(M.m/C)*C
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
