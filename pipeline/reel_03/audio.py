import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
# Part 1 dreamy night (Dm Bb F C) 0 -> ST[3]
prog=[[50,57,62,65],[46,53,58,62],[53,57,60,65],[48,55,60,64]]
for i in range(3): M.add(pad(prog[i%4],3.4),i*3.2,.2)
for j,m in enumerate([74,77,81,79,77,74,72,74]): M.add(piano(m),0.4+j*1.1,.1)
M.add(whoosh(1.2),ST[1]-.4,.35); M.add(ding(1760),ST[1]+.3,.12); M.add(riser(1.0),ST[2]-.1,.3)
M.add(boom(70),ST[2]+.85,.4); M.add(ding(1320),ST[2]+.9,.2)
# Part 2 golden (C G Am F) ST[2] -> ST[5]
prog2=[[48,55,60,64],[43,55,59,62],[45,52,57,60],[41,53,57,60]]
for i in range(4): M.add(pad(prog2[i],2.9,bright=1),ST[2]+.85+i*2.7,.24)
for j,m in enumerate([72,76,79,76,74,79,81,79,77,76]): M.add(piano(m),ST[2]+.9+j*.8,.13)
M.add(alarm(),ST[3]+.05,.25)
for j in range(5): M.add(punch(),ST[3]+1.0+j*.45+.04,.5)
M.add(whoosh(.6),ST[3]+2.0,.2)
for j in range(4): M.add(knock()*.3,ST[4]+.3+j*.55,.3)
# Part 3 back to the bed (dark) ST[5] -> ST[7]
for i in range(2): M.add(pad([45,52,57],3.4),ST[5]+i*3.2,.22)
for x in np.arange(ST[6],ST[7],0.5): M.add(tick(),x,.12)
M.add(riser(1.4),ST[7]-1.4,.3)
# Part 4 confrontation
M.add(boom(110),ST[7],.9)
for x in np.arange(ST[7],ST[12],0.8): M.add(heart(),x,.3)
for i in range(5): M.add(pad([38,45,50],3.2),ST[7]+i*3.0,.2)
M.add(shatter(),ST[8]+.75,.55); M.add(boom(80),ST[8]+.75,.6)
M.add(whoosh(.7),ST[10]-.1,.3); M.add(boom(60),ST[10]+.4,.4)
k=0.02
while k<2.9: M.add(punch(),ST[11]+k,.55); k+=0.571
M.add(riser(1.5),ST[12]-1.5,.3)
# Part 5 triumph
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(4): M.add(pad(prog3[i],2.6,bright=1),ST[12]+.2+i*2.2,.3)
for j,m in enumerate([72,76,79,84,79,81,84,88]): M.add(piano(m),ST[12]+.3+j*.75,.17)
M.add(boom(110),ST[12]+2.0,.6); M.add(ding(1320),ST[12]+2.0,.2)
finalize(M,'.',T-1.2)
