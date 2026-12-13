import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
def D(i): return (ST[i+1] if i+1<len(ST) else T)-ST[i]
def W(i,frac): return ST[i]+.1+VO[i]*frac
def sparkle(): n=int(.9*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*(4+j)) for j,f in enumerate([1760,2217,2637,3520]))*.18
def swoosh(ln=.9): n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[500/(SR/2),3500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/ln)**2*.5
def mystic(): n=int(1.6*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*tt+np.sin(2*np.pi*5*tt)*.6)*np.exp(-tt*1.6) for f in [523,659,784,1046])*.12
def gasp(): n=int(.35*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[700/(SR/2),3000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.sin(np.pi*tt/.35)*.5
def fizzle(): n=int(.5*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(900-1400*tt)*tt)*np.exp(-tt*6)*.3
def quack(): n=int(.22*SR); tt=np.arange(n)/SR; x=np.sign(np.sin(2*np.pi*(520-300*tt)*tt))*np.exp(-tt*10); b,a=ss.butter(2,[600/(SR/2),2400/(SR/2)],'band'); return ss.lfilter(b,a,x)*.35
def crickets(ln): n=int(ln*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*28*tt)>.6)*(np.sin(2*np.pi*.9*tt)>0)*.04
print(score(M, 4212, 'tender', .85, 0, ST[6]))
print(score(M, 4227, 'dark', .8, ST[6], ST[9]-ST[6]))
print(score(M, 4241, 'epic', .85, ST[9], ST[11]-ST[9]))
print(score(M, 4259, 'tender', .95, ST[11], T-ST[11]))
M.add(whoosh(1.0),ST[0]+.6,.25); M.add(sparkle(),ST[0]+1.5,.2)
M.add(whoosh(.6),ST[1],.25); M.add(swoosh(.6),W(1,.18),.3); M.add(sparkle(),W(1,.33),.3); M.add(fizzle(),W(1,.85),.35); M.add(boom(50),W(1,.92),.15)
M.add(mystic(),W(2,.5),.4)
M.add(mystic(),W(3,.45),.3); M.add(gasp(),W(3,.93),.45); M.add(punch(),W(3,.93),.12)
M.add(ding(1800),W(4,.58),.15); M.add(heart(),W(4,.8),.2)
for j in range(3): M.add(punch(),ST[5]+.6+j*.9,.08)
M.add(boom(45),ST[6]+.5,.3); M.add(crickets(D(6)+D(7)+D(8)+D(9)+D(10)),ST[6],.5)
M.add(heart(),ST[7]+.3,.35); M.add(heart(),ST[7]+1.3,.35)
M.add(riser(1.6),ST[8]+.4,.08); M.add(ding(1300),W(8,.82),.2)
M.add(sparkle(),W(9,.3),.25); M.add(quack(),W(9,.95),.35)
for fr in [.62,.72,.82]: M.add(ding(1000+fr*800),W(10,fr),.18)
M.add(whoosh(.8),W(10,.92),.3)
for j in range(5): M.add(quack(),ST[11]+2.5+j*.9,.22)
for j in range(4): M.add(sparkle(),ST[11]+1.0+j*1.6,.15)
M.add(sparkle(),ST[12]+5.5,.25)
M.add(ding(1600),ST[13]+3,.1)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
