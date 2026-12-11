import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
def D(i): return (ST[i+1] if i+1<len(ST) else T)-ST[i]
def sparkle(): n=int(.9*SR); tt=np.arange(n)/SR; x=sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(4+j)) for j,f in enumerate([1760,2217,2637,3520]))*.18; return x
def blow(): n=int(.6*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[400/(SR/2),2500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/.6)*.5
def clank(): n=int(.5*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*1180*tt)+.6*np.sin(2*np.pi*2730*tt)+.4*np.sin(2*np.pi*4100*tt))*np.exp(-tt*9)*.4
def splash(): n=int(.5*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),3000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*8)*.7
def shutter(): n=int(.08*SR); return np.random.randn(n)*np.exp(-np.arange(n)/SR*60)*.5
print(score(M, 3010, 'tender', .85, 0, ST[5]))
print(score(M, 3020, 'dark', .8, ST[5], ST[9]-ST[5]))
print(score(M, 3030, 'tender', .95, ST[9], T-ST[9]))
M.add(blow(),ST[1]+.9,.3); M.add(sparkle(),ST[1]+2.0,.35); M.add(boom(70),ST[1]+2.0,.25)
L=D(2); M.add(sparkle(),ST[2]+.5,.3); M.add(sparkle(),ST[2]+L*.34+1.0,.3); M.add(clank(),ST[2]+L*.67+.85,.35); M.add(punch(),ST[2]+L*.67+.85,.2)
for j in range(5): M.add(shutter(),ST[3]+.3+j*.75,.25)
M.add(clank(),ST[4]+1.25,.4)
M.add(whoosh(.5),ST[5]+.4,.15)
M.add(sparkle(),ST[6]+1.0,.4); M.add(boom(50),ST[6]+1.0,.4); M.add(heart(),ST[6]+1.6,.3)
for t0 in [2.0,2.8,3.6,4.5]: M.add(whoosh(.4),ST[8]+t0,.15); M.add(splash(),ST[8]+t0+.7,.3)
M.add(splash(),ST[9]+3.0,.35); M.add(sparkle(),ST[10]+.4,.4); M.add(sparkle(),ST[11]+2.6,.3); M.add(ding(1600),ST[11]+2.6,.12)
M.add(riser(2.5),ST[12]-.5,.08)
finalize(M,'.',T-1.2)
