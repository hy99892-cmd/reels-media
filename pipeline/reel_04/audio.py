import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
M.add(rain(ST[8]),0,.5)
# Part 1 melancholy (Am F C G)
prog=[[57,60,64],[53,57,60],[48,55,60],[55,59,62]]
for i in range(3): M.add(pad(prog[i%4],3.6),i*3.3,.2)
for j,m in enumerate([76,72,74,71,72,69,71,67]): M.add(piano(m),0.4+j*1.2,.12)
M.add(tick()*2,ST[0]+1.05,.3); M.add(ding(2200)*.4,ST[0]+1.5,.2)
# shadow rises: low drone + riser
n=int((ST[8]-ST[2])*SR); tt=np.arange(n)/SR; drone=(np.sin(2*np.pi*f(33)*tt)+.5*np.sin(2*np.pi*f(40)*tt*1.003))*env(1.5,1.0,ST[8]-ST[2]); M.add(drone,ST[2],.35)
M.add(riser(1.6),ST[2],.3); M.add(boom(60),ST[2]+1.4,.5)
M.add(boom(100),ST[3]+.35,.9)
M.add(whisper_s(1.6),ST[4]+.1,.6)
for x in np.arange(ST[3],ST[8],0.85): M.add(heart(),x,.28)
for i in range(4): M.add(pad([45,48,52],3.0),ST[5]+i*2.8,.2)
M.add(whoosh(1.2),ST[5]+.4,.2)
M.add(knock()*1.2,ST[6]+.55,.5); M.add(punch(),ST[6]+1.5,.35); M.add(shatter()*.4,ST[6]+1.5,.25)
M.add(riser(3.0),ST[7],.25); M.add(boom(50),ST[7]+2.9,.5)
M.add(boom(110),ST[8],.8)
for i in range(4): M.add(pad([38,45,50],3.2),ST[8]+i*3.0,.22)
for x in np.arange(ST[9],ST[11],0.25): M.add(tick(),x,.08)
# Part 2 light returns
prog2=[[48,55,60,64],[53,57,60,65]]
for i in range(2): M.add(pad(prog2[i],2.6,bright=1),ST[11]+i*1.5,.22)
for j,m in enumerate([72,76,79,76]): M.add(piano(m),ST[11]+.2+j*.7,.14)
M.add(riser(1.0),ST[12],.35)
hit=ST[12]+1.0; M.add(punch(),hit,.8); M.add(shatter(),hit,.6); M.add(boom(110),hit,.8)
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(3): M.add(pad(prog3[i],2.6,bright=1),hit+.1+i*2.2,.3)
for j,m in enumerate([72,76,79,84,79,81,84]): M.add(piano(m),hit+.2+j*.75,.17)
M.add(ding(1320),hit+.3,.2)
finalize(M,'.',T-1.2)
