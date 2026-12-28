import sys; sys.path.insert(0,'/home/claude/toolsC')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T); K=json.load(open('kt.json'))
rs=np.random.RandomState(62)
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
print(score(M,6201,'dark',.8,0,K['STORMT']+.3))
print(score(M,6207,'epic',.9,K['STORMT']-.1,K['PULL']-K['STORMT']+1.0))
print(score(M,6213,'tender',.85,K['PULL']+.6,T-K['PULL']-.6))
def splashS(L=.9):
    n=int(L*SR); tt=np.arange(n)/SR; return bp_(400,6000,rs.randn(n))*np.exp(-tt*5)*(1-np.exp(-tt*60))*1.2+np.sin(2*np.pi*90*tt)*np.exp(-tt*10)*.6
def icecrack():
    n=int(.5*SR); tt=np.arange(n)/SR; x=np.zeros(n)
    for q in range(7):
        a=int(rs.rand()*.35*SR); m=int(.03*SR); x[a:a+m]+=bp_(2000,9000,rs.randn(m))*np.exp(-np.arange(m)/SR*90)
    return x*2+np.sin(2*np.pi*70*tt)*np.exp(-tt*8)*.5
def zz(L=1.2):
    n=int(L*SR); tt=np.arange(n)/SR; return bp_(200,900,rs.randn(n))*(.5+.5*np.sin(2*np.pi*1.2*tt))*env(.2,.3,L)*.3
M.add(slam(),0,.4); M.add(boom(50),0,.35); M.add(slam(),K['DID']-.2,.3); M.add(ding(1320),K['COMM1']-.15,.07)
for i in range(12): M.add(pop(700+i*40),K['COMM1']+i*.09,.12)
M.add(slam(),K['TWELVE']-.1,.3); M.add(wind(T),0,.22)
for r in ['R1','R2','R3','R4','R5']:
    M.add(slam(),K[r]-.15,.4); M.add(boom(46),K[r]-.15,.3); M.add(whoosh(.4),K[r]-.5,.18); M.add(slam(),K[r]+.8,.25)
for d in K['DROPS']:
    M.add(icecrack(),d-.45,.35); M.add(splashS(),d+.25,.4); M.add(down(),d+.05,.18)
M.add(zz(),K['JUNT']+.6,.2); M.add(zz(),K['OCTT']+.6,.2)
M.add(ding(1568),K['JANT']+.3,.05); M.add(ding(1568),K['AUGT']+.3,.05)
M.add(mutter(2.4),K['R3']+.2,.35); M.add(mutter(2.0),K['NOVT']-.5,.3)
M.add(ringb(1.2),K['R5']+.3,.18); M.add(ringb(.6),K['DECT']-.3,.15); M.add(punch(),K['APRT']+.2,.2); M.add(punch(),K['TWICE'],.2)
M.add(whoosh(.35),K['TWO']-.25,.2); M.add(slam(),K['TWO']-.1,.35); M.add(chime(784),K['SHORTW'],.05)
M.add(wind(K['PULL']-K['STORMT']+1.5),K['STORMT']-.4,.7)
M.add(crack(),K['STORMT']-.05,.6); M.add(thunder(),K['STORMT'],.5)
M.add(crack(),K['BREAK']-.08,.8); M.add(thunder(),K['BREAK'],.55); M.add(icecrack(),K['BREAK']-.2,.6); M.add(rumble(1.2),K['BREAK'],.45)
M.add(splashS(1.2),K['SLIP']+.2,.6)
M.add(crack(),K['TURNS']-.1,.5); M.add(thunder(2.2),K['TURNS'],.3); M.add(riser(1.0),K['TURN'],.15); M.add(whoosh(.5),K['RB0'],.35)
M.add(boom(44),K['PULL']+.6,.35); M.add(splashS(.8),K['PULL']+.3,.35)
for q,fr in enumerate([523,659,784,1046,1318]): M.add(chime(fr),K['CROWN']+.5+q*.18,.06)
M.add(slam(),K['SHORT2']-.4,.3); M.add(slam(),K['ALONE']-1.2,.35); M.add(boom(44),K['ALONE']-1.2,.25)
for i in range(12): M.add(pop(800+i*30),K['WHAT2']-.2+i*.05,.1)
M.add(ding(1320),K['COMM2']-.1,.06); M.add(ding(1568),K['END']+.05,.05)
pk=np.max(np.abs(M.m)); C=.62*pk; M.m=np.tanh(M.m/C)*C
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
