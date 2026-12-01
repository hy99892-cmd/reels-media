import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def scratch(length):
    n=int(length*SR); b,a=ss.butter(2,[800/(SR/2),5000/(SR/2)],'band'); nz=ss.lfilter(b,a,np.random.randn(n)); return nz*(np.random.rand(n)>.6)*env(.05,.1,length)*.5
def growl(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),500/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*(0.6+0.4*np.sin(2*np.pi*14*tt))*env(.3,.4,length)
def blade():
    n=int(.6*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*(3000-2000*tt)*tt)*.4+np.random.randn(n)*.3)*np.exp(-tt*6)
# 3am: clock tick + low sub
for x in np.arange(0.3,ST[1],0.5): M.add(tick(),x,.2)
sub(M,0,ST[4],33,.2)
# thoughts: each adds a scratch + a note in a dark ostinato, accelerating
for j,s in enumerate([1,2,3]): M.add(scratch(1.2),ST[s]+.2,.25); M.add(boom(70+j*10),ST[s],.3)
ostinato(M,ST[1],ST[4]-ST[1],[45,48,52,48],bpm=100,gain=.08,bright=.3)
for x in np.arange(ST[1],ST[4],0.6): M.add(heart(),x,.2)
# tangle: build with drums
ostinato(M,ST[4],ST[5]-ST[4],[45,48,52,53],bpm=130,gain=.1,bright=.5); drums(M,ST[4],ST[5]-ST[4],bpm=130,level=.7,intensity=2)
M.add(riser(1.4),ST[5]-.6,.3)
# monster: growl + taiko + heavy
M.add(taiko(),ST[5]+.9,.8); M.add(growl(2.5),ST[5]+.9,.35); M.add(boom(50),ST[5]+.9,.7)
ostinato(M,ST[6],ST[8]-ST[6],[45,52,48,53],bpm=130,gain=.11,bright=.6); drums(M,ST[6],ST[8]-ST[6],bpm=130,level=.85,intensity=3)
for s in [6,7]: M.add(taiko(),ST[s],.6)
M.add(growl(3.0),ST[7],.25)
# listen to me: sudden silence + ding
M.add(ding(1320),ST[8],.25); M.add(whisper_s(1.0),ST[8]+.2,.3)
# cut: blades + epic major build
M.add(riser(1.2),ST[9],.3); M.add(blade(),ST[9]+1.2,.6); M.add(boom(110),ST[9]+1.2,.7)
for j in range(3): M.add(blade(),ST[10]+.4+j*.9,.5); M.add(taiko(),ST[10]+.4+j*.9,.5)
ostinato(M,ST[9]+1.2,ST[11]-ST[9]-1.2,[57,60,64,60],bpm=140,gain=.1,bright=.8); drums(M,ST[9]+1.2,ST[11]-ST[9]-1.2,bpm=140,level=.9,intensity=3)
# yours: triumphant
M.add(boom(120),ST[11],.8); M.add(taiko(),ST[11],.7)
prog=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(4): M.add(pad(prog[i],2.0,bright=1),ST[11]+i*1.5,.3)
ostinato(M,ST[11],T-ST[11]-1,[60,64,67,72],bpm=140,gain=.09,bright=1); drums(M,ST[11]+.4,T-ST[11]-1.6,bpm=140,level=.7,intensity=2)
for j,m in enumerate([72,76,79,84,79,84]): M.add(piano(m),ST[11]+.2+j*.55,.15)
finalize(M,'.',T-1.2)
