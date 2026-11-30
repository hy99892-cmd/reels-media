import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def roar(length=1.4):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[60/(SR/2),900/(SR/2)],'band'); nz=ss.lfilter(b,a,np.random.randn(n))
    fm=np.sin(2*np.pi*(70+30*np.sin(2*np.pi*3*tt))*tt); return (nz*.8+fm*.6)*np.sin(np.pi*tt/length)**.7
def fire(length):
    n=int(length*SR); b,a=ss.butter(2,[200/(SR/2),3000/(SR/2)],'band'); nz=ss.lfilter(b,a,np.random.randn(n)); crack=(np.random.rand(n)>.9995)*np.random.randn(n)*3
    return (nz*.4+crack)*env(.6,.8,length)
# dark mystery start
for i in range(3): M.add(pad([45,52,57],3.0),i*2.6,.22)
M.add(roar(1.0)*.6,ST[0]+1.0,.3); M.add(boom(70),ST[1],.4); M.add(ding(1320)*.5,ST[1]+.6,.12)
# grows: each step a boom + roar, rising tension
prog=[[45,52,57],[46,53,58],[47,54,59],[48,55,60]]
for i in range(4): M.add(pad(prog[i],3.0),ST[2]+i*2.75,.22)
for j,sidx in enumerate([2,3,4,5]): M.add(boom(60+j*10),ST[sidx]+1.0,.45+j*.08); M.add(roar(1.0+j*.2),ST[sidx]+1.05,.25+j*.07)
for x in np.arange(ST[2],ST[6],0.8): M.add(heart(),x,.25)
M.add(riser(1.6),ST[6]-1.6,.3)
# sky of fire
M.add(roar(2.0),ST[6],.6); M.add(fire(3.0),ST[6],.5); M.add(boom(90),ST[6],.8)
# the secret: hush
M.add(whisper_s(1.6),ST[7]+.1,.5); M.add(ding(990)*.6,ST[7]+.3,.15)
for i in range(2): M.add(pad([57,60,64],2.8),ST[7]+i*1.4,.16)
# walk toward it: steps + rising brightness
for x in np.arange(ST[8],ST[11],0.5): M.add(knock()*.5,x,.12)
prog2=[[45,52,57],[48,55,60,64],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(5): M.add(pad(prog2[i],2.6,bright=i/4),ST[8]+i*2.0,.2+i*.02)
for j,m in enumerate([64,67,69,72,74,76,79]): M.add(piano(m),ST[9]+j*.55,.12)
M.add(ding(2200)*.4,ST[10]+.5,.15)
# final: triumphant
M.add(boom(110),ST[11],.7)
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(4): M.add(pad(prog3[i],2.4,bright=1),ST[11]+i*1.7,.3)
for j,m in enumerate([72,76,79,84,79,81,84,88]): M.add(piano(m),ST[11]+.2+j*.6,.16)
finalize(M,'.',T-1.2)
