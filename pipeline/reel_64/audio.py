import sys; sys.path.insert(0,'/home/claude/toolsC')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); T=tl['total']; M=Mix(T); K=json.load(open('kt.json'))
rs=np.random.RandomState(64)
def bp_(lo,hi,x):
    b,a=ss.butter(2,[lo/(SR/2),hi/(SR/2)],'band'); return ss.lfilter(b,a,x)
def slam():
    n=int(.9*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); nz=ss.lfilter(b,a,rs.randn(n))
    return nz*np.exp(-tt*14)*1.4+np.sin(2*np.pi*58*tt)*np.exp(-tt*9)*1.1+np.sin(2*np.pi*140*tt)*np.exp(-tt*30)*.5
def bell(L=1.6,fr=1180):  # boxing ring bell
    n=int(L*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*fr*tt)+.6*np.sin(2*np.pi*fr*2.4*tt)*np.exp(-tt*4)+.3*np.sin(2*np.pi*fr*3.9*tt)*np.exp(-tt*6))*np.exp(-tt*2.5)*np.minimum(1,tt/.002)
def alarm(L=1.2):
    n=int(L*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*2300*tt)+.5*np.sin(2*np.pi*3100*tt))*(np.sin(2*np.pi*18*tt)>0)*env(.005,.05,L)*.3
def squish(L=.6):
    n=int(L*SR); tt=np.arange(n)/SR; fr=220*np.exp(-tt*3)+60; return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*5)*.8+bp_(200,1200,rs.randn(n))*np.exp(-tt*8)*.5
def pop(fr=900):
    n=int(.15*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt*(1+tt*4))*np.exp(-tt*30)
def down():
    n=int(.9*SR); tt=np.arange(n)/SR; fr=700*np.exp(-tt*2.2); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-tt*3)*.6
def flop():
    n=int(.5*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,400/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*10)*2
def snore(L=1.6):
    n=int(L*SR); tt=np.arange(n)/SR; return bp_(80,500,rs.randn(n))*np.clip(np.sin(2*np.pi*tt/L),0,1)**2*.6
def rumble(L=.8):
    n=int(L*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,250/(SR/2)); return ss.lfilter(b,a,rs.randn(n))*np.exp(-tt*4)*2
def snap():
    n=int(.2*SR); tt=np.arange(n)/SR; return bp_(1500,7000,rs.randn(n))*np.exp(-tt*30)*1.4
print(score(M,6401,'dark',.8,0,K['BEDP']+1.5))
print(score(M,6409,'epic',.95,K['FRZ']+1.0,K['BACK']-K['FRZ']+.5))
print(score(M,6417,'tender',.85,K['BACK']+.2,T-K['BACK']-.2))
# cold open
M.add(punch(),0,.5); M.add(boom(50),0,.4); M.add(squish(),.05,.3); M.add(whoosh(.6),K['VS']-.4,.2); M.add(slam(),K['VS']-.1,.45); M.add(bell(),K['VS']-.05,.12)
M.add(ding(1320),K['COMM1']-.15,.07)
for i in range(8): M.add(pop(700+i*50),K['Q1']+.5+i*.07,.12)
M.add(alarm(1.4),K['BELL1']-.15,.25); M.add(bell(),K['BELL1']-.1,.18); M.add(snore(1.4),K['BELL1']-1.5,.18)
M.add(rumble(1.4),K['Q1']+3.6,.0)
M.add(rumble(1.2),K['LAZ']-1.4,.4); M.add(slam(),K['UNDEF']-.05,.35); M.add(boom(46),K['UNDEF'],.25)
M.add(squish(.8),K['HUGS']-.1,.25)
M.add(pop(1400),K['SNZ1'],.25); M.add(flop(),K['KD1'],.45); M.add(slam(),K['KD1']-.05,.35); M.add(down(),K['KD1'],.15); M.add(snore(1.2),K['KD1']+.4,.15)
M.add(alarm(1.2),K['BELL2']-.1,.25); M.add(bell(),K['BELL2']-.1,.15); M.add(whoosh(.5),K['BELL2']+.2,.25)
M.add(whoosh(.3),K['SWING']-.2,.3); M.add(punch(),K['SWING']+.05,.45); M.add(squish(.7),K['SWING']+.1,.45); M.add(squish(.5),K['SWAL'],.3)
M.add(pop(1400),K['SNZ2'],.25); M.add(flop(),K['DOWN2'],.45); M.add(slam(),K['DOWN2']-.05,.35); M.add(down(),K['DOWN2'],.15)
M.add(alarm(.8),K['T620']-.1,.2); M.add(rumble(2.5),K['BEDP'],.35); M.add(heart(),K['BEDP']+.4,.3); M.add(heart(),K['BEDP']+1.2,.3)
M.add(whoosh(1.0),K['FRZ']-.2,.15); M.add(heart(),K['FRZ']+.6,.25); M.add(heart(),K['CANT'],.25); M.add(riser(2.0),K['ONEM']-.8,.12)
M.add(slam(),K['FEET']-.05,.3); M.add(boom(40),K['FLOOR'],.6); M.add(punch(),K['FLOOR'],.5); M.add(rumble(1.0),K['FLOOR'],.5)
for j,c in enumerate(K['CNT']): M.add(slam(),c-.03,.22+.04*j); M.add(snap(),c,.3)
M.add(riser(2.4),K['CNT'][0]-.1,.18)
M.add(punch(),K['UP'],.7); M.add(boom(36),K['UP'],.7); M.add(shatter(),K['UP']+.05,.35); M.add(bell(2.0,1180),K['UP']+.35,.18); M.add(bell(2.0,1180),K['UP']+.75,.14)
M.add(whoosh(.4),K['BACK']-.25,.2); M.add(snore(1.6),K['BACK']+.8,.08)
M.add(slam(),K['EVERY']-.05,.25); M.add(slam(),K['R1']-.05,.35); M.add(bell(),K['R1'],.12)
for i in range(8): M.add(pop(800+i*40),K['Q2']+.2+i*.07,.1)
M.add(ding(1320),K['COMM2']-.1,.06); M.add(ding(1568),K['END']+.05,.05)
pk=np.max(np.abs(M.m)); C=.62*pk; M.m=np.tanh(M.m/C)*C
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
