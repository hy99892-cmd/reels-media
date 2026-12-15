import sys; sys.path.insert(0,'/home/claude/tools')
from sfx import *
import json, numpy as np
tl=json.load(open('timeline.json')); ST=tl['starts']; VO=tl['vo']; T=tl['total']; M=Mix(T)
L=[x[0] for x in json.load(open('lines.json'))]
def w(i,word,nth=0):
    s=L[i].lower(); p=-1
    for _ in range(nth+1): p=s.find(word.lower(),p+1)
    return ST[i]+.1+VO[i]*.92*max(0,p)/len(s)
# key times (same as anim.html)
IMP=w(0,'crushed')+.02; VOICES=w(1,'voices'); WHO=w(1,'who')-.1; FAIL=ST[2]+.05; LANE=w(2,'stay')-.05
Y1,Y5,Y10=w(3,'one'),w(3,'five'),w(3,'ten'); ENOUGH=ST[7]+.1; RED0=w(8,'red')-.05
RISE0=ST[8]+VO[8]+.25; DEST=w(9,'destroyed')+.02; SILENT=w(10,'silent'); ANGRY=w(12,'angry')
HB=[]; x=ST[5]+.35; iv=.95
while x<ST[7]-.25: HB.append(x); x+=iv; iv=max(.36,iv*.9)
x=RED0
while x<DEST: HB.append(x); x+=.3
print(score(M, 5153, 'dark', .9, 0, RED0))
print(score(M, 5159, 'epic', 1.0, RED0, T-RED0))
# hook: falling rock
M.add(whoosh(1.0),0,.18); M.add(riser(.9),0.05,.06)
M.add(boom(55),IMP,.32); M.add(punch(),IMP,.25)
# voices
M.add(whisper_s(1.5),VOICES-.2,.08)
for tt in [WHO,FAIL,LANE]: M.add(knock(),tt,.12); M.add(boom(90),tt+.05,.1)
M.add(whisper_s(1.2),FAIL-.1,.06); M.add(whisper_s(1.2),LANE-.1,.06)
# years
x=ST[3]+.3
while x<ST[4]-.3: M.add(tick(),x,.05); x+=.42
for y in [Y1,Y5,Y10]: M.add(boom(110),y,.1); M.add(ding(700),y,.05)
# heartbeat
for i,b in enumerate(HB): M.add(heart(),b,.25 if b<RED0 else .32)
M.add(whisper_s(.8),ENOUGH,.1)
# red mode
M.add(boom(40),RED0,.3); M.add(riser(DEST-RISE0+.5),RISE0-.5,.1)
x=RISE0
while x<DEST: M.add(knock(),x,.05); x+=.22
M.add(shatter(),DEST,.3); M.add(boom(35),DEST,.4); M.add(punch(),DEST,.3); M.add(whoosh(.9),DEST+.05,.15)
M.add(whoosh(.5),ST[11]-.05,.08); M.add(punch(),ANGRY,.15); M.add(boom(60),ANGRY,.12)
finalize(M,'.',T-1.2,music=0.2,duckamt=0.6)
