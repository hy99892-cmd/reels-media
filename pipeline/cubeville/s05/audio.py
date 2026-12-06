import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; T=tl['total']; M=Mix(T)
def pluck(m,ln=.3):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=f(m); return (np.sin(2*np.pi*fr*tt)+.4*np.sin(4*np.pi*fr*tt))*np.exp(-tt*10)
def ring(ln=.45):
    n=int(ln*SR); tt=np.arange(n)/SR; return (np.sign(np.sin(2*np.pi*22*tt))*.5+.5)*(np.sin(2*np.pi*1100*tt)+np.sin(2*np.pi*1350*tt))*.3
def chime(m): n=int(2.5*SR); tt=np.arange(n)/SR; fr=f(m); return (np.sin(2*np.pi*fr*tt)+.5*np.sin(2*np.pi*fr*2.76*tt)+.25*np.sin(2*np.pi*fr*5.4*tt))*np.exp(-tt*1.6)*.5
def creak(ln=1.2):
    n=int(ln*SR); tt=np.arange(n)/SR; fr=90+60*np.sin(tt*7)+30*np.sin(tt*23); return np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))*.2*np.exp(-tt*1.2)
def roll(ln=1.8):
    n=int(ln*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,300/(SR/2)); return ss.lfilter(b,a,np.random.RandomState(5).randn(n))*(1+.5*np.sin(tt*30))*2
# sneaky night theme: pizzicato minor walk (bars 0..ST[11])
b=60/104; pat=[57,60,64,60,62,65,64,60,57,60,64,67,65,64,62,59]; x=.3; j=0
while x<ST[11]:
    if not (ST[7]-.2<x<ST[7]+1.6): M.add(pluck(pat[j%16]),x,.13);
    if j%2==0: M.add(pluck(pat[j%16]-24,.5),x,.09)
    x+=b/2; j+=1
for i in range(int(ST[11]/3)+1): M.add(pad([[45,52,57,60],[41,48,53,57],[43,50,55,59],[40,47,52,56]][i%4],3.2,bright=.3),i*3,.12)
for x in np.arange(ST[1],ST[7],1.0): M.add(tick(),x,.06)
# rules: a little ding per rule card
for r in range(2,7): M.add(ding(900+r*80),ST[r]+.05,.2); M.add(whoosh(.4),ST[r],.12)
for x in np.arange(ST[4],ST[4]+1.8,1.0): M.add(ring(),x,.35)
# midnight: clock chimes, knight waves
for j in range(3): M.add(chime(57-j*5),ST[7]+j*.5,.35)
M.add(boom(60),ST[7]+1.5,.5); M.add(whoosh(.6),ST[7]+1.5,.25); M.add(shatter(),ST[7]+2.8,.15); M.add(boom(90),ST[7]+2.8,.4)
# phone twice + whisper
for x in (ST[8]+.0, ST[8]+.8): M.add(ring(),x,.45)
M.add(whisper_s(1.2),ST[8]+2.0,.5); M.add(pad([38,45,50],2.5),ST[8]+1.7,.25)
# nights closer: heartbeat + thud per night
for n in range(3): M.add(boom(70),ST[9]+n*1.25,.5); M.add(roll(.6),ST[9]+n*1.25,.25)
for x in np.arange(ST[9],ST[11],.75): M.add(heart(),x,.3)
# 3am door
M.add(creak(1.6),ST[11]+.2,.5); M.add(riser(2.4),ST[11]+.4,.2)
# pushing statue, gotcha
M.add(roll(2.2),ST[12],.5); M.add(taiko(),ST[12]+2.2,.9); M.add(boom(110),ST[12]+2.2,.7); M.add(ding(1600),ST[12]+3.0,.3)
# warm resolution
for i in range(4): M.add(pad([[57,61,64,69],[54,57,61,66],[50,54,57,62],[52,56,59,64]][i],2.8,bright=.7),ST[13]+i*2.6,.17)
for j,m in enumerate([69,73,76,78,76,73,69,71,73,76,81,80]): M.add(piano(m),ST[13]+.4+j*.55,.12)
M.add(chime(69),ST[14],.3); M.add(chime(76),ST[14]+.4,.25)
# daytime bouncy finale
pat2=[69,73,76,73,74,78,76,73,71,74,78,74,73,71,73,81]; x=ST[14]+.3; j=0
while x<T-1.5:
    M.add(pluck(pat2[j%16]),x,.15)
    if j%2==0: M.add(pluck(pat2[j%16]-24,.45),x,.1)
    x+=b/2; j+=1
drums(M,ST[14]+.3,T-ST[14]-1.8,bpm=104,level=.5,intensity=1)
M.add(whoosh(.5),ST[15]+.7,.25); M.add(ding(1800),ST[15]+.9,.2)
finalize(M,'.',T-1.2)
