import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
# portal: riser + whoosh + boom
M.add(riser(2.6),ST[0]+.6,.35); M.add(whoosh(1.4),ST[0]+1.6,.35); M.add(boom(120),ST[1]-.25,.8)
for j in range(10): M.add(tick(),ST[0]+1.4+j*.18,.25)
# mystery: two doors
for i in range(2): M.add(pad([50,57,62],3.0),ST[1]+i*1.5,.18)
M.add(ding(990)*.5,ST[1]+1.0,.12); M.add(ding(1320)*.5,ST[1]+1.3,.12)
# door one: grey, slow, clock ticks
prog=[[57,60,64],[53,57,60],[52,55,59]]
for i in range(4): M.add(pad(prog[i%3],3.4),ST[2]+i*2.9,.2)
for x in np.arange(ST[2],ST[5],1.0): M.add(tick(),x,.18)
for j in range(10): M.add(whoosh(.25),ST[4]+j*.16,.06)
# door two: bright
M.add(whoosh(1.0),ST[5]-.4,.3); M.add(boom(80),ST[5],.4)
prog2=[[48,55,60,64],[55,59,62,67],[57,60,64,69]]
for i in range(3): M.add(pad(prog2[i],2.8,bright=1),ST[5]+i*1.6,.24)
for j,m in enumerate([72,76,79,84,79]): M.add(piano(m),ST[5]+.2+j*.55,.15)
# collar grab
for x in np.arange(ST[7],ST[7]+1.6,0.45): M.add(knock()*.6,x,.25)
M.add(punch(),ST[7]+1.8,.6); M.add(boom(100),ST[8],.7)
for x in np.arange(ST[8],ST[10],0.75): M.add(heart(),x,.25)
for i in range(3): M.add(pad([45,52,57],2.6),ST[9]+i*1.8,.18)
M.add(ding(1320),ST[9]+.6,.12); M.add(alarm()*.5,ST[9]+2.2,.12)
M.add(riser(2.0),ST[10]+.2,.25)
# today: triumphant
M.add(boom(110),ST[11],.8)
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(4): M.add(pad(prog3[i],2.4,bright=1),ST[11]+i*1.7,.3)
for j,m in enumerate([72,76,79,84,79,81,84,88]): M.add(piano(m),ST[11]+.2+j*.6,.16)
finalize(M,'.',T-1.2)
