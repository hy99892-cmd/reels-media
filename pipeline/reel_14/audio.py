import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def clank():
    n=int(.5*SR); tt=np.arange(n)/SR; return (np.sin(2*np.pi*620*tt)+.6*np.sin(2*np.pi*1340*tt)+.3*np.sin(2*np.pi*2210*tt))*np.exp(-tt*9)*.6
def thunder(ln=2.5):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); return ss.lfilter(b,a,np.random.randn(n))*5*np.exp(-tt*1.4)
# hook: low drone + slam
M.add(pad([33,40,45],3.4),0,.25); M.add(boom(50),ST[0]+.35,.7); M.add(taiko(),ST[0]+1.6,.5)
# dawn strikes (period 1.15 in scene 1, .42 in scene 2) synced to the visuals
for x in np.arange(ST[1],ST[2],1.15): M.add(clank(),x+.01,.45); M.add(punch(),x,.35)
for x in np.arange(ST[2],ST[3],.42): M.add(clank(),x+.01,.28); M.add(punch(),x,.2)
ostinato(M,ST[1],ST[3]-ST[1],[45,48,52,48],bpm=104,gain=.06,bright=.4)
for i in range(3): M.add(pad([[45,52,57],[41,48,53],[43,50,55]][i],3.2,bright=.4),ST[1]+i*2.8,.18)
M.add(boom(60),ST[2]+3.25,.5)
# mocking red
for x in np.arange(ST[3],ST[4],1.1): M.add(clank(),x+.01,.3)
for i in range(2): M.add(pad([[44,51,56],[43,50,55]][i],2.2),ST[3]+i*2,.2)
# storm
M.add(rain(ST[5]-ST[4]),ST[4],.35); M.add(thunder(),ST[4]+1.25,.6); M.add(thunder(),ST[4]+2.6,.5)
for x in np.arange(ST[4],ST[5],.9): M.add(clank(),x+.01,.3)
drums(M,ST[4],ST[5]-ST[4],bpm=120,level=.6,intensity=2)
# 99, 100 slams then nothing
M.add(taiko(),ST[5]+.02,.8); M.add(boom(70),ST[5]+.02,.5); M.add(taiko(),ST[5]+.92,.9); M.add(boom(55),ST[5]+.92,.7)
# black: heartbeat, wind-up riser, 101 slam
for x in np.arange(ST[6],ST[7]-.3,.8): M.add(heart(),x,.35)
M.add(riser(2.4),ST[6]+.1,.4); M.add(taiko(),ST[6]+2.2,.9)
# SPLIT: huge impact, then epic gold
M.add(boom(120),ST[7]+.02,1.0); M.add(shatter(),ST[7]+.05,.8); M.add(clank(),ST[7],.6); M.add(whoosh(1.2),ST[7]+.1,.4)
drums(M,ST[7]+.4,T-ST[7]-2.2,bpm=128,level=1.0,intensity=3); ostinato(M,ST[7]+.4,T-ST[7]-2.2,[57,64,69,64,60,67,72,67],bpm=128,gain=.1,bright=.9); sub(M,ST[7]+.4,T-ST[7]-2.2,33,.22)
for i in range(5): M.add(pad([[57,64,69,72],[53,60,65,69],[55,62,67,71],[52,59,64,67],[57,64,69,73]][i],2.3,bright=.9),ST[7]+.4+i*2.1,.2)
M.add(taiko(),ST[9],.7)
for j,m in enumerate([69,72,76,81]): M.add(piano(m),T-3.4+j*.4,.15)
finalize(M,'.',T-1.2)
