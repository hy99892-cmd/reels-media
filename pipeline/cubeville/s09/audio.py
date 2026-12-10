import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
def pop(): n=int(.12*SR); tt=np.arange(n)/SR; f0=700+900*tt/.12; return np.sin(2*np.pi*np.cumsum(f0)/SR)*np.exp(-tt*30)*.6
def coo(): n=int(.5*SR); tt=np.arange(n)/SR; return np.sin(2*np.pi*(420+40*np.sin(tt*18))*tt)*np.exp(-tt*5)*np.sin(np.pi*tt/.5)*.4
def bark(): n=int(.22*SR); tt=np.arange(n)/SR; b,a=ss.butter(2,[300/(SR/2),1400/(SR/2)],'band'); return ss.lfilter(b,a,np.random.randn(n))*np.exp(-tt*14)*1.2
print(score(M, 2909, 'tender', .85, 0, ST[7]))
print(score(M, 2919, 'dark', .75, ST[7], ST[9]-ST[7]))
print(score(M, 2929, 'tender', .95, ST[9], T-ST[9]))
for j in range(6): M.add(pop(),.65+j*.12,.25)
M.add(pop(),ST[1]+1.9,.3); M.add(ding(1500),ST[1]+1.95,.2)
L=ST[3]-ST[2]; M.add(pop(),ST[2]+.1,.2); M.add(pop(),ST[2]+L*.34,.2); M.add(bark(),ST[2]+L*.67+.2,.35); M.add(bark(),ST[2]+L*.67+.5,.3)
M.add(ding(1200),ST[3]+.3,.15)
M.add(coo(),ST[5]+(ST[6]-ST[5])*.5+.3,.3)
M.add(punch(),ST[6]+1.3,.3)
M.add(rain(T-ST[7]),ST[7],.14)
M.add(heart(),ST[8]+.6,.3); M.add(heart(),ST[8]+1.4,.3)
M.add(knock(),ST[9]-.2,.1); M.add(ding(1600),ST[9]+2.7,.15)
M.add(riser(2.5),ST[11]-.5,.1); M.add(ding(1800),ST[11]+3.0,.15)
finalize(M,'.',T-1.2)
