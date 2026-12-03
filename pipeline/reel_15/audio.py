import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def oud(m,ln=.5):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f(m); return (np.sin(2*np.pi*fr*tt)+.5*np.sin(4*np.pi*fr*tt)+.3*np.sin(6*np.pi*fr*tt)+.15*np.sin(8*np.pi*fr*tt))*np.exp(-tt*6)
def dum(): n=int(.3*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(90-40*tt)*tt)*np.exp(-tt*12)
def tek(): n=int(.08*SR); tt=np.arange(n)/SR; return np.random.randn(n)*np.exp(-tt*60)*.5
def pop(): n=int(.12*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(700+900*tt)*tt)*np.exp(-tt*30)
def bray():
    n=int(1.1*SR); tt=np.arange(n)/SR; fr=np.where((tt*3.6)%1<.5,620,300)*(1+.05*np.sin(tt*40)); return np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*.25*np.minimum(1,(1.1-tt)*4)
def powerdown():
    n=int(1.6*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(800*np.exp(-tt*2.2))/SR)*np.exp(-tt*1.2)*.6
HJ=[62,63,66,67,69,70,72,74]  # D hijaz
def groove(t0,t1,gain=1.0):
    b=60/108; x=t0; j=0
    while x<t1:
        s=j%8
        if s in (0,3,6): M.add(dum(),x,.5*gain)
        else: M.add(tek(),x,.25*gain)
        if j%2==0: M.add(oud(HJ[[0,2,3,4,3,2,1,0][(j//2)%8]]-12 if j%4 else HJ[[0,2,3,4,3,2,1,0][(j//2)%8]]),x,.14*gain)
        x+=b/2; j+=1
# hook + city
M.add(boom(60),ST[0]+.3,.5); M.add(ding(1700),ST[0]+.6,.2); groove(ST[0]+.4,ST[6],1.0)
for i in range(6): M.add(pad([[50,57,62],[48,55,60],[50,57,62],[46,53,58],[48,55,60],[50,57,62]][i],4.4,bright=.5),i*4.2,.12)
# 1 bar!
M.add(ding(2200),ST[1]+4.2,.35); M.add(ding(2600),ST[1]+4.35,.3)
# posted + likes counter
M.add(whoosh(.6),ST[2]+1.6,.3); M.add(pop(),ST[2]+2.2,.4)
for x in np.arange(ST[2]+2.2,ST[3],.18): M.add(pop(),x,.12)
# gardens hearts
for x in np.arange(ST[3]+.2,ST[4]-.2,.22): M.add(pop(),x,.1)
M.add(sparkle() if 'sparkle' in dir() else ding(2400),ST[3]+.6,.2)
# typing + send
for x in np.arange(ST[4]+.2,ST[4]+3.1,.09): M.add(tick(),x,.1)
M.add(whoosh(.5),ST[4]+3.2,.3); M.add(ding(1900),ST[4]+3.25,.25)
# donkey days
for j in range(3): M.add(tick(),ST[5]+j*1.1,.3)
M.add(bray(),ST[5]+2.7,.4)
# battery dies: music cuts
M.add(powerdown(),ST[6]+.6,.6); M.add(boom(40),ST[6]+2.7,.6)
# stars: silence then shimmer and a warm ending
for j,m in enumerate([74,78,81,86,81,78]): M.add(piano(m,2.5),ST[7]+.8+j*.6,.12)
for i in range(3): M.add(pad([[50,57,62,66],[47,54,59,62],[50,57,62,66]][i],3.2,bright=.7),ST[7]+.5+i*2.8,.18)
M.add(taiko(),ST[8]+1.4,.6); groove(ST[8]+1.4,T-1.0,.8)
finalize(M,'.',T-1.2)
