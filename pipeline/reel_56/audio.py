import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T); K=json.load(open('kt.json'))
rs=np.random.RandomState(56)
def bp_(lo,hi,x):
    b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,x)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def step():
    n=int(.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,500/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*45)*1.5
def chime(fr):
    n=int(2.0*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.4*np.sin(2*np.pi*fr*2.76*tt)*np.exp(-tt*3))*np.exp(-tt*2.2)*np.minimum(1,tt/.004)
def pop(fr=900):
    n=int(.15*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt*(1+tt*4))*np.exp(-tt*30)
def buzz(L=.35):
    n=int(L*SR); tt=np.arange(n)/SR; return ss.sawtooth(2*np.pi*150*tt)*(np.sin(2*np.pi*22*tt)>0)*env(.01,.05,L)*.35
def thunder(L=3.0):
    n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,180/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n)); return nz*np.exp(-tt*1.3)*(1+.6*np.sin(2*np.pi*3*tt))*3
def crack():
    n=int(.25*SR); tt=np.arange(n)/SR; return bp_(1500,8000,rs.randn(n))*np.exp(-tt*25)*1.5
def hammer():
    n=int(.18*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*900*tt)*.6+bp_(1000,5000,rs.randn(n)))*np.exp(-tt*40)
def down():  # elimination: falling tone
    n=int(.5*SR); tt=np.arange(n)/SR; fr=600*np.exp(-tt*3); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*5)*.6
print(score(M,5601,'dark',.8,0,K['STORM']+.3))
print(score(M,5607,'epic',.9,K['STORM']-.1,K['SUMMIT']-K['STORM']+.6))
print(score(M,5613,'tender',.85,K['SUMMIT']+.2,T-K['SUMMIT']-.2))
M.add(slam(),0,.4); M.add(boom(50),0,.35); M.add(slam(),K['ONLY']-.2,.3); M.add(ding(1320),K['COMM1']-.15,.07)
for i in range(12): M.add(pop(700+i*40),K['COMM1']+i*.09,.12)
M.add(slam(),K['TWELVE']-.1,.3)
# footsteps while walking (soft)
t=K['TW']+.1
while t<K['SUMMIT']:
    M.add(step(),t,.18 if t<K['ONEL'] else .3); t+=.3 if t<K['ONEL'] else .34
for g_ in ['G1','G2','G3','G4','G5']:
    M.add(slam(),K[g_]-.15,.45); M.add(boom(46),K[g_]-.15,.35); M.add(whoosh(.4),K[g_]-.5,.2)
for e in ['CHEF','DRIVER','LOOKS','NURSE','BLAME','LATE','PROG','STUD','DOC','SOLD','BUILD']:
    M.add(down(),K[e],.25); M.add(tick(),K[e]+.05,.2)
for q in range(4): M.add(buzz(.25),K['PHONEW']-.1+q*.35,.2)
M.add(heart(),K['LOOKS']+.3,.4); M.add(heart(),K['LOOKS']+1.0,.4); M.add(whoosh(.6),K['LOOKS']+1.9,.25)
M.add(slam(),K['MONW']-.1,.3)
# storm
M.add(rain(K['SUMMIT']-K['STORM']+1.0),K['STORM']-.3,.6)
for a in ['STORM','KEPT']:
    M.add(crack(),K[a]-.32 if a=='KEPT' else K[a]-.05,.6); M.add(thunder(),K[a]-.3 if a=='KEPT' else K[a],.5)
M.add(crack(),K['FAST']-.1,.4); M.add(thunder(2.2),K['FAST'],.35)
for q in range(8): M.add(hammer(),K['BUILD']+.05+q*.285,.25)
M.add(slam(),K['ONEL']-.1,.35); M.add(boom(42),K['ONEL']-.1,.35); M.add(whoosh(.35),K['ONEL']-.25,.2)
M.add(riser(1.4),K['KEPT']-1.6,.15); M.add(slam(),K['KEPT']-.2,.4); M.add(punch(),K['KEPT']-.3,.4)
# summit: seed + tree
M.add(boom(60),K['SUMMIT']+1.4,.25)
for q,fr in enumerate([523,659,784,1046,1318]): M.add(chime(fr),K['SUMMIT']+1.5+q*.22,.06)
M.add(slam(),K['NEVERJ']-.2,.3); M.add(slam(),K['STOPW']-.45,.35); M.add(boom(44),K['STOPW']-.45,.3)
for i in range(12): M.add(pop(800+i*30),K['WHAT2']-.2+i*.06,.1)
M.add(ding(1320),K['COMM2']-.1,.06); M.add(ding(1568),K['END']+.05,.05)
pk=np.max(np.abs(M.m)); C=.62*pk; M.m=np.tanh(M.m/C)*C
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
