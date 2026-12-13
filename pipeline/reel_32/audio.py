import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word): s=L[i]; return ST[i]+VO[i]*max(0,s.lower().find(word.lower()))/len(s)
def clap(): n=int(.08*SR); return np.random.randn(n)*np.exp(-np.arange(n)/SR*60)*.5
def thud(): n=int(.35*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(70-30*tt)*tt)*np.exp(-tt*14)*.9+np.random.randn(n)*np.exp(-tt*40)*.2
def tape(ln): n=int(ln*SR); tt=np.arange(n)/SR; f=300+900*((tt*3)%1); x=np.sin(2*np.pi*np.cumsum(f)/SR)*.15+np.random.randn(n)*.05; return x*np.minimum(1,tt/.1)*np.minimum(1,(ln-tt)/.2)
def J(t0,dur,mode,amt=1.0):
    M.add(whoosh(.5),t0+dur*.36,.18*amt)
    if mode=='fail': M.add(punch(),t0+dur*.76,.3*amt); M.add(thud(),t0+dur*.9,.35*amt)
    else: M.add(boom(70),t0+dur*.76,.3*amt); M.add(punch(),t0+dur*.76,.15*amt)
print(score(M, 3201, 'epic', .85, 0, ST[2]))
print(score(M, 3211, 'dark', .8, ST[2]+VO[2], ST[7]-ST[2]-VO[2]))
print(score(M, 3221, 'epic', .95, ST[7], ST[9]-ST[7]))
print(score(M, 3231, 'tender', .95, ST[9], T-ST[9]))
J(.15,2.5,'clean')
for j in range(16): M.add(clap(),ST[1]+.2+j*.11+np.random.rand()*.05,.13)
M.add(tape(VO[2]+.3),ST[2],.35); M.add(riser(1.0),ST[3]-1.0,.06)
J(ST[3]+.05,2.0,'fail',1.1)
M.add(rain(ST[6]-ST[4]),ST[4],.25)
for c in np.arange(0,VO[4]+.4,2.0): J(ST[4]+c,2.0,'fail',.8)
for c in np.arange(0,VO[5]+.6,1.35): J(ST[5]+c,1.35,'fail',.6)
for x in np.arange(ST[5],ST[6]-.3,.3): M.add(tick(),x,.05)
J(ST[6]+.05,2.2,'clean',.8); M.add(heart(),ST[6]+2.0,.3); M.add(heart(),ST[6]+2.6,.3)
M.add(riser(1.4),ST[7]+.05+2.0*.76-1.4,.1); J(ST[7]+.05,2.0,'clean',1.3); M.add(ding(1400),ST[7]+.05+2.0*.78,.15)
J(ST[8]+.2,2.3,'clean',.8)
for j in range(14): M.add(clap(),w(8,'easy')-.2+j*.12+np.random.rand()*.05,.11)
M.add(boom(45),ST[9]+.3,.2); M.add(ding(900),ST[9]+.6,.1)
M.add(boom(50),w(10,'paying'),.3); M.add(punch(),w(10,'Start'),.15)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
