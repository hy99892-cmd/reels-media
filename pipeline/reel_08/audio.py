import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def beep(fr=1800,length=.12):
    n=int(length*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*fr*tt)*np.exp(-tt*20)
def signal(length):
    n=int(length*SR); tt=np.arange(n)/SR; car=np.sin(2*np.pi*740*tt+3*np.sin(2*np.pi*5*tt)); gate=(np.sin(2*np.pi*2.2*tt)>.3).astype(float)
    return car*gate*.3*env(.3,.3,length)
def static(length):
    n=int(length*SR); b,a=ss.butter(2,[1000/(SR/2),8000/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*.4*env(.05,.05,length)
def drone(length,notes=(33,40)):
    n=int(length*SR); tt=np.arange(n)/SR; return sum(np.sin(2*np.pi*f(m)*tt*(1+.002*j)) for j,m in enumerate(notes))*env(1,1,length)/len(notes)
# space ambience
M.add(drone(ST[7],(33,40,45)),0,.3)
M.add(signal(6.0),ST[0]+.4,.25)
for j in range(5): M.add(beep(1800 if j%2 else 2400),ST[0]+.3+j*1.1,.12)
# star collapse
M.add(riser(.8),ST[1],.25); M.add(boom(60),ST[1]+.8,.6); M.add(signal(2.0),ST[1]+1.4,.2)
# lab: arpeggio + beeps
for j in range(16): M.add(piano([57,60,64,67][j%4]),ST[2]+j*.3,.07)
for j in range(10): M.add(beep(2000+j*80,.06),ST[2]+j*.45,.06)
M.add(static(.25),ST[3]+.5,.3); M.add(static(.25),ST[3]+1.5,.3)
# one sentence: glitch
M.add(static(1.2),ST[4]+.4,.35); M.add(boom(90),ST[4]+1.4,.4)
# alien world: haunting pad
prog=[[57,60,64,69],[53,57,60,65],[55,59,62,67],[52,55,59,64]]
for i in range(4): M.add(pad(prog[i],2.6),ST[5]+i*2.2,.22)
for j,m in enumerate([76,74,72,71,69,67,69,64]): M.add(piano(m),ST[5]+.2+j*.9,.12)
M.add(riser(1.6),ST[6],.25); M.add(boom(50),ST[6]+1.6,.9); M.add(shatter()*.3,ST[6]+1.6,.2)
# scary part
M.add(whisper_s(1.4),ST[7],.5)
for x in np.arange(ST[7],ST[11],0.8): M.add(heart(),x,.24)
# light reaches us: beautiful but eerie
prog2=[[48,55,60,64],[45,52,57,60],[41,48,53,57]]
for i in range(3): M.add(pad(prog2[i],2.6,bright=.6),ST[8]+i*2.0,.22)
M.add(ding(1980)*.4,ST[9]+.5,.15)
# people like that
for i in range(3): M.add(pad([45,48,52],2.6),ST[10]+i*1.8,.2)
M.add(static(.6),ST[11],.3); M.add(alarm()*.4,ST[11]+.4,.08)
# live now
M.add(riser(1.0),ST[12]-1.0,.3); M.add(boom(110),ST[12],.8)
prog3=[[48,55,60,64,67],[53,57,60,65],[55,59,62,67],[48,55,60,64,67]]
for i in range(4): M.add(pad(prog3[i],2.0,bright=1),ST[12]+i*1.4,.3)
for j,m in enumerate([72,76,79,84,79,81,84]): M.add(piano(m),ST[12]+.2+j*.5,.16)
finalize(M,'.',T-1.2)
