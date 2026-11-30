import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def drip():
    n=int(.4*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(900+800*np.exp(-tt*30))*tt)*np.exp(-tt*18)
def grab_s():
    n=int(.5*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[100/(SR/2),1200/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*8)
def murmur(length):
    n=int(length*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[200/(SR/2),900/(SR/2)],'band'); nz=ss.lfilter(b,a,np.random.randn(n))
    return nz*(0.5+0.5*np.sin(2*np.pi*3.3*tt)*np.sin(2*np.pi*.7*tt))*env(.4,.4,length)
# cave: drips + low drone
for x in [0.6,1.9,3.4,5.1,6.2]: M.add(drip(),x,.18)
n=int(ST[2]*SR); tt=np.arange(n)/SR; M.add((np.sin(2*np.pi*f(33)*tt)+.4*np.sin(2*np.pi*f(40)*tt))*env(1,1,ST[2]),0,.3)
M.add(murmur(4.0),ST[1],.15)
# sees light: shimmering pad
M.add(ding(1980)*.5,ST[2]+.2,.15); M.add(riser(1.4),ST[2]-1.0,.18)
prog=[[57,60,64],[53,57,60],[48,55,60]]
for i in range(3): M.add(pad(prog[i],2.8,bright=.5),ST[2]+i*2.2,.2)
for j,m in enumerate([69,72,76,72,74,77]): M.add(piano(m),ST[2]+.2+j*.55,.12)
M.add(alarm()*.5,ST[3]+.05,.15)
for x in np.arange(ST[2],ST[4],0.55): M.add(knock()*.4,x,.08)
# hands: hit
M.add(boom(80),ST[4]+.6,.8); M.add(grab_s(),ST[4]+.6,.5); M.add(shatter()*.3,ST[4]+.6,.15)
for x in np.arange(ST[4],ST[11],0.8): M.add(heart(),x,.27)
for i in range(6): M.add(pad([45,48,52],3.0),ST[4]+i*2.6,.22)
M.add(whisper_s(1.4),ST[5],.5); M.add(whisper_s(1.2),ST[6],.5); M.add(murmur(3.0),ST[5],.25)
for j in range(4): M.add(knock()*.5,ST[7]+.4+j*.5,.18)
M.add(riser(1.2),ST[10]-.9,.3); M.add(boom(110),ST[10],.6)
# break free
M.add(punch(),ST[11]+.6,.7); M.add(boom(100),ST[11]+.6,.6)
prog2=[[48,55,60,64],[53,57,60,65],[55,59,62,67]]
for i in range(3): M.add(pad(prog2[i],2.4,bright=1),ST[11]+.6+i*1.4,.26)
M.add(riser(1.2),ST[12]-1.0,.3); M.add(boom(110),ST[12]+.2,.8); M.add(whoosh(1.0),ST[12]-.3,.3)
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(4): M.add(pad(prog3[i],2.2,bright=1),ST[12]+i*1.5,.3)
for j,m in enumerate([72,76,79,84,79,81,84]): M.add(piano(m),ST[12]+.2+j*.55,.17)
finalize(M,'.',T-1.2)
