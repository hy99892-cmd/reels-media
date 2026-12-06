import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def roar(ln=1.6,f0=90):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),900/(SR/2)],'band'); nz=ss.lfilter(b,a,np.random.randn(n))
    tone=np.sin(2*np.pi*np.cumsum(f0+30*np.sin(tt*25))/SR); return (nz*.8+tone*.5)*np.minimum(1,tt*6)*np.exp(-tt*1.2)
def hiss(ln=1.2): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[3000/(SR/2),9000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/ln)*.8
def splash(): n=int(1.2*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),4000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*4)*1.5
def thunder(): n=int(2.5*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,200/(SR/2)); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*1.5)*6
print(score(M, 2700, 'epic', .9, 0, ST[8]))
print(score(M, 2711, 'tender', .9, ST[8], ST[10]-ST[8]))
print(score(M, 2733, 'epic', .9, ST[10], T-ST[10]))
M.add(boom(50),ST[0]+4.6,.5); M.add(riser(1.2),ST[1]+.3,.25); M.add(boom(60),ST[1]+3.6,.4); M.add(whoosh(.5),ST[1]+3.6,.3)
M.add(thunder(),ST[2]+2.4,.5); M.add(roar(1.2,130),ST[2]+5.2,.35)
for h in (0,.9,1.8,2.7): M.add(punch(),ST[3]+1.6+h,.5); M.add(boom(70),ST[3]+1.6+h,.35)
M.add(ding(900),ST[4]+3.6,.25); M.add(roar(2.0,70),ST[5]+3.8,.6); M.add(whoosh(1.0),ST[6]+.2,.3); M.add(whoosh(.8),ST[6]+1.2,.3); M.add(punch(),ST[6]+2.2,.5); M.add(boom(40),ST[6]+3.6,.8)
M.add(roar(1.5,60),ST[7]+.5,.5)
for x in np.arange(ST[7]+.3,ST[7]+2.6,.28): M.add(boom(45),x,.18)
M.add(boom(35),ST[7]+4.6,.9); M.add(shatter(),ST[7]+4.6,.3)
for x in np.arange(ST[8],ST[10],.9): M.add(heart(),x,.12)
M.add(whoosh(.6),ST[11],.2); M.add(thunder(),ST[12]+.4,.45); M.add(thunder(),ST[12]+1.9,.4); M.add(ding(1300),ST[12]+2.8,.25)
M.add(splash(),ST[14]+.1,.4); M.add(ding(1500),ST[14]+2.5,.3); M.add(hiss(1.6),ST[15]+1.2,.35); M.add(boom(80),ST[15]+4.2,.3)
M.add(riser(2),ST[16]+3.4,.2); M.add(boom(90),ST[17]+3.6,.3)
finalize(M,'.',T-1.2)
