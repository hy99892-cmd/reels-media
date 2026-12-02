# builds qubara_01.json from the script + TTS durations (city/out/qubara_01/voice)
import json, soundfile as sf, os
H=os.path.dirname(os.path.abspath(__file__))
S=json.load(open(f'{H}/qubara_01_script.json'))
starts=[0.4,5.4,7.4,10.6,13.6,16.5,21.3,25.4,30.0,32.6,37.0,39.9,44.6,50.5]
lines=[]
for i,(en,sp,ar,key,who) in enumerate(S):
    w,sr=sf.read(f'{H}/../out/qubara_01/voice/l{i:02d}.wav'); d=round(len(w)/sr,2)
    L={"i":i,"t":starts[i],"dur":d,"text":ar,"key":key,"en":en,"who":who}
    if i==6: L["whoFrom"]=2.0
    lines.append(L)
A=lambda t,pos,rot=0,action='idle',face='smile',**k: dict(t=t,pos=pos,rot=rot,action=action,face=face,**k)
actors={
 "adam":{"shirt":0x3a86ff,"cap":0xe63946,"hair":0x4a2c17,"kid":True,"blush":True,"size":0.8},
 "mayor":{"shirt":0x6c3483,"pants":0x2c1a3a,"tie":0xffd43b,"tophat":True,"mustache":True,"medal":True,"hair":0x9e9e9e,"size":1.12},
 "husband":{"shirt":0x2ecc71,"hair":0x1b1b1b},
 "wife":{"shirt":0xff7f50,"hairStyle":"long","hair":0x5a3214,"blush":True,"pants":0x34495e},
 "c1":{"shirt":0xf1c40f,"hair":0x2b1a0e},"c2":{"shirt":0x1abc9c,"hair":0xb5651d,"pants":0x5d4037},
 "c3":{"shirt":0xe84393,"hairStyle":"long","hair":0x111111,"blush":True},"c4":{"shirt":0x95a5a6,"hair":0xdddddd,"pants":0x37474f}}
crowd_pos={"husband":[-1.7,3.0],"wife":[0,2.6],"c1":[1.7,3.0],"c2":[-0.9,4.7],"c3":[0.9,4.7],"c4":[0,6.2]}
scenes=[]
def sc(start,end,camera,actors={},effects=[],houses=None,light='day',music='mystery'):
    d=dict(start=start,end=end,camera=camera,actors=actors,effects=effects,light=light,music=music)
    if houses: d['houses']=houses
    scenes.append(d)
# S0 establishing
sc(0,5.2,[dict(t=0,pos=[0,34,34],look=[0,0,-10]),dict(t=5.2,pos=[-2,7,15],look=[-4,3,-6])],
   {"c1":[A(0,[-12,0.3],90,'walk'),A(5.2,[-3,0.3],90,'walk')],"c2":[A(0,[9,1.2],-90,'walk'),A(5.2,[1,1.2],-90,'walk')]},
   [dict(t=2.6,type='blocks',house='h2',to=0.34,dur=1.3),dict(t=2.6,type='blocks',house='h5',to=0.34,dur=1.3)])
# S1 the white lie
sc(5.2,7.4,[dict(t=0,pos=[-7,2.8,3.6],look=[-7,2.6,-4]),dict(t=1.15,pos=[-7,2.8,3.4],look=[-7,2.6,-4]),dict(t=2.2,pos=[-7,5,5.5],look=[-7,5,-7])],
   {"husband":[A(0,[-7.7,-3.2],25,'idle','happy'),A(1.1,[-7.7,-3.2],25,'idle','shock')],"wife":[A(0,[-6.3,-3.2],-25,'idle','smile',turnHead=-10)]},
   [dict(t=1.05,type='blocks',house='h3',to=0.345,dur=1.0)])
# S2 street of holes
sc(7.4,10.6,[dict(t=0,pos=[-22,3.8,6.5],look=[-22,3.2,-7]),dict(t=3.2,pos=[10,3.8,6.5],look=[10,3.2,-7])],
   {"c3":[A(0,[-16,0.2],90,'walk'),A(3.2,[-8,0.2],90,'walk')],"c4":[A(0,[5,1.2],-90,'walk'),A(3.2,[1,1.2],-90,'walk')]})
# S3 mayor's door
sc(10.6,13.6,[dict(t=0,pos=[10,2.4,-10.6],look=[10,1.8,-17.5],fov=55),dict(t=1.6,pos=[10,2.4,-11.2],look=[10,2.2,-17.5],fov=55),dict(t=3,pos=[10,2.0,-11.5],look=[10,9,-19],fov=60)])
# S4 Adam's complete house
sc(13.6,21.3,[dict(t=0,pos=[0,6,11],look=[0,3.5,-7]),dict(t=3,pos=[0,4.5,7],look=[0,3,-6]),dict(t=7.7,pos=[0,2.7,2.4],look=[0,2.0,-3.5])],
   {"adam":[A(0,[0,-5.6],0,'idle','smile'),A(3.0,[0,-5.6],0,'walk','happy'),A(4.6,[0,-3.0],0,'walk','happy'),A(4.7,[0,-3.0],0,'wave','happy')],
    "c1":[A(0,[-3,-1.6],30,'idle','shock',turnHead=10)],"c2":[A(0,[3.4,-1.4],-30,'idle','shock')]},
   [dict(t=0.2,type='spot',at=[0,-7],power=140),dict(t=0.2,type='doorglow',house='adam')],music='wonder')
# S5 the mayor knocks
sc(21.3,25.4,[dict(t=0,pos=[-1.5,3.4,5.5],look=[0.6,2.3,-3.6]),dict(t=4.1,pos=[-1.2,3.0,3.6],look=[0.5,2.3,-3.6])],
   {"mayor":[A(0,[5,-2.2],-90,'walk','smile'),A(1.2,[0.9,-3.3],-160,'walk','smile'),A(1.25,[0.9,-3.3],-160,'knock','smile'),A(2.0,[1.2,-3.0],-110,'idle','smile'),A(2.3,[1.2,-3.0],-110,'point','happy')],
    "adam":[A(0,[0,-6.2],0,'idle','smile'),A(1.9,[0,-6.2],0,'walk','smile'),A(2.4,[-0.3,-3.9],30,'idle','think')]},
   [],music='mystery')
# S6 the street goes silent
sc(25.4,30.0,[dict(t=0,pos=[0,3.6,-4.2],look=[0,2.0,4],fov=56),dict(t=4.6,pos=[0,3.0,-3.0],look=[0,2.2,4],fov=52)],
   {k:[A(0,v,180,'idle','scared'),A(2.6,v,180,'shiver','scared'),A(3.0,v,180,'nod','scared')] for k,v in crowd_pos.items()},
   [],music='suspense')
# S7 "No."
sc(30.0,32.6,[dict(t=0,pos=[0.6,2.25,-1.1],look=[-0.3,2.0,-3.9],fov=42),dict(t=2.6,pos=[0.4,2.2,-1.6],look=[-0.3,2.0,-3.9],fov=40)],
   {"adam":[A(0,[-0.3,-3.9],25,'idle','neutral'),A(1.2,[-0.3,-3.9],25,'arms_crossed','neutral')],"mayor":[A(0,[1.2,-3.0],-110,'idle','shock')]},
   [dict(t=0.15,type='flash',amount=0.35),dict(t=0.15,type='shake',amount=0.15)],music='suspense')
# S8 a block comes back
crowd8={k:[A(0,v,180,'idle','shock'),A(0.8,v,180,'lookup','shock')] for k,v in crowd_pos.items()}
crowd8.update({"adam":[A(0,[-0.3,-3.9],25,'idle','neutral'),A(1.5,[-0.3,-3.9],160,'lookup','shock')],"mayor":[A(0,[1.2,-3.0],-110,'idle','shock'),A(1.2,[1.2,-3.0],170,'lookup','shock'),A(5.5,[1.2,-3.0],170,'lookup','happy')]})
sc(32.6,39.9,[dict(t=0,pos=[0,2.4,-3.9],look=[0,2.6,4],fov=58),dict(t=2.39,pos=[0,2.2,-3.4],look=[0,3.0,4],fov=56),
   dict(t=2.4,pos=[10.6,2.0,-10.8],look=[10.6,2.8,-17.5],fov=55),dict(t=4.6,pos=[10.6,2.0,-11.3],look=[10.6,1.8,-17.5],fov=55),dict(t=7.3,pos=[10.6,2.6,-12.2],look=[10.6,1.8,-17.5],fov=55)],
   crowd8,[dict(t=2.8,type='blocks',house='mayor',to='keep1',dur=1.8),dict(t=4.0,type='flash',amount=0.4),dict(t=4.0,type='shake',amount=0.2)],music='epic')
# S9 it rains blocks
party={k:[A(0,v,0,'cheer' if i%2 else 'dance','happy')] for i,(k,v) in enumerate(crowd_pos.items())}
party.update({"adam":[A(0,[-0.4,-1.4],0,'jump','happy'),A(0.6,[-0.4,-1.4],0,'cheer','happy')],"mayor":[A(0,[1.6,-1.9],-10,'dance','happy')]})
sc(39.9,44.6,[dict(t=0,pos=[0,7,17],look=[0,5,-8]),dict(t=4.7,pos=[0,5,12],look=[0,4,-8])],party,
   [dict(t=0.3,type='blocks',house='*',to=0.03,dur=3.8),dict(t=0.3,type='blocks',house='mayor',to=0.5,dur=4.0),dict(t=0,type='rain',dur=4.7)],
   houses={'*':0.34,'mayor':'keep1'},light='night',music='wonder')
# S10 morning, rebuilt
sc(44.6,50.5,[dict(t=0,pos=[0,7,18],look=[0,4,-10]),dict(t=5.9,pos=[0,15,26],look=[0,6,-14])],
   {"adam":[A(0,[-0.5,-1.2],0,'wave','happy')],"mayor":[A(0,[1.5,-1.6],-15,'idle','happy')],"wife":[A(0,[-4,1],20,'idle','happy')],"husband":[A(0,[-5.2,1.2],30,'idle','smile')],
    "c1":[A(0,[-12,0.3],90,'walk','smile'),A(5.9,[-5,0.3],90,'walk','smile')],"c3":[A(0,[4,2],-20,'wave','happy')]},
   houses={'*':0.03,'mayor':0.5},light='day',music='wonder')
# S11 one is missing
sc(50.5,57.6,[dict(t=0,pos=[0,3.6,8],look=[0,3.0,-6]),dict(t=4.79,pos=[-0.8,2.6,3.6],look=[-0.9,1.9,-5]),dict(t=4.8,pos=[1.5,2.3,1.6],look=[1.3,2.0,-1.4],fov=45),dict(t=7.1,pos=[1.4,2.2,1.2],look=[1.3,2.0,-1.4],fov=43)],
   {"adam":[A(0,[1.3,-1.4],200,'idle','smile'),A(4.0,[1.3,-1.4],200,'step_back','shock'),A(4.8,[1.3,-1.4],0,'idle','shock')]},
   [dict(t=3.5,type='blocks',house='adam',to='miss1',dur=0.8),dict(t=5.7,type='title',text='الحلقة 2<br>قريبًا...',size=88,top=330,dur=1.9),dict(t=6.6,type='fadeout',dur=0.5)],
   houses={'*':0.03,'mayor':0.5},light='night',music='suspense')
sfx=[dict(t=0.2,name='wind'),dict(t=2.75,name='block'),dict(t=6.3,name='block'),dict(t=6.35,name='pop'),dict(t=10.7,name='wind'),dict(t=13.9,name='chime'),
     dict(t=22.55,name='knock'),dict(t=25.5,name='heartbeat',count=8),dict(t=30.1,name='boom'),dict(t=35.4,name='whoosh'),dict(t=36.6,name='block'),dict(t=36.65,name='boom'),dict(t=36.8,name='chime'),
     dict(t=40.1,name='magic'),dict(t=40.3,name='block',count=34),dict(t=54.0,name='block'),dict(t=54.1,name='sting'),dict(t=54.6,name='heartbeat',count=5)]
story=dict(title="Qubara ep.1 — every lie costs a block",tag="قُبارة • <b>الحلقة 1</b>",actors=actors,scenes=scenes,lines=lines,sfx=sfx)
json.dump(story,open(f'{H}/qubara_01.json','w'),ensure_ascii=False,indent=1)
print('ok',len(scenes))
