# timeline from measured voice durations + pauses; captions = short chunks with exact word times (wt)
import json, soundfile as sf
N=15; vo=[round(sf.info(f'voice/l{i:02d}.wav').duration,2) for i in range(N)]
gap=[.12,.35,.2,.3,.3,.45,.55,1.5,.45,.3,.35,.95,.5,.35]
st=[.15]
for i in range(N-1): st.append(round(st[-1]+vo[i]+gap[i],2))
total=round(st[-1]+vo[-1]+.4+2.5,2)
# (line, English, Arabic, red word index, [(n words, start, end) ...])
C=[
(0,"Shortcut VS Hard Work.","الطريقُ المختصرُ ضدَّ العملِ الجادّ.",[2,3],[(1,0,.54),(1,.76,1.0),(2,1.1,1.6)]),
(1,"Which floor are you on?","في أيِّ طابقٍ أنت؟",[1],[(5,0,1.02)]),
(1,"Comment the number.","اكتبِ الرقمَ في التعليقات.",[2],[(3,1.34,2.12)]),
(2,"Shortcut takes the elevator.","الطريقُ المختصرُ يركبُ المصعد.",[3],[(4,0,1.38)]),
(2,"Floor 10. 20. 30.","عشرة… عشرون… ثلاثون.",[3],[(2,1.8,2.42),(1,2.74,3.18),(1,3.4,3.74)]),
(3,"And everyone cheers.","والجميعُ يهتفُ له.",[2],[(3,0,1.0)]),
(4,"Hard Work takes the stairs.","العملُ الجادُّ يصعدُ الدَّرَج.",[4],[(5,0,1.52)]),
(4,"One step. One fall. One more step.","خطوة… ثمّ سقطة… ثمّ خطوةٌ أخرى.",[3],[(2,1.86,2.38),(2,2.86,3.4),(3,3.45,4.24)]),
(5,"Floor 3. Floor 4.","الطابقُ الثالث… الطابقُ الرابع.",[3],[(2,0,.72),(2,1.1,1.65)]),
(5,"They laugh. He keeps climbing.","يضحكونَ منه… وهو يواصلُ الصعود.",[4],[(2,1.7,2.18),(3,2.32,3.16)]),
(6,"Then the elevator stops. Last floor.","يتوقّفُ المصعد… الطابقُ الأخير.",[4],[(4,0,1.38),(2,1.7,2.52)]),
(7,"There is no button for 51.","لا زرَّ للطابقِ الحادي والخمسين.",[2],[(6,0,1.66)]),
(8,"But the footsteps never stopped.","لكنَّ وقعَ الخطواتِ لم يتوقّفْ قطّ.",[3],[(5,0,1.5)]),
(9,"Hard Work walks right past floor 50.","ويتجاوزُ العملُ الجادُّ الطابقَ الخمسين.",[4],[(7,0,2.22)]),
(10,"Because every step he takes builds the next one.","لأنَّ كلَّ خطوةٍ يخطوها تبني الخطوةَ التي تليها.",[5],[(9,0,2.56)]),
(11,"60. 80. 100.","ستّون… ثمانون… مئة.",[2],[(1,0,.56),(1,.84,1.2),(1,1.36,1.98)]),
(12,"So Shortcut goes back down.","فينزلُ الطريقُ المختصرُ إلى الأسفل…",[4],[(5,0,1.72)]),
(12,"And starts at stair one.","ويبدأُ من الدرجةِ الأولى.",[4],[(5,2.14,3.26)]),
(13,"Shortcuts have a last floor.","للطرقِ المختصرةِ طابقٌ أخير…",[3],[(5,0,1.54)]),
(13,"Stairs don't.","أمّا الدَّرَجُ فلا نهايةَ له.",[1],[(2,1.9,2.72)]),
(14,"Which floor are you on?","في أيِّ طابقٍ أنت؟",[1],[(5,0,1.08)]),
(14,"Comment the number.","اكتبِ الرقمَ في التعليقات.",[2],[(3,1.44,2.26)]),
]
import re
cap=[];wt=[]
for li,en,ar,red,segs in C:
    ws=en.split(' '); t=[];k=0; b=st[li]+.1
    for n,s,e in segs:
        L=[len(re.sub(r"[^A-Za-z0-9']",'',w))+1.5 for w in ws[k:k+n]]; a=0
        for q in L: t.append(round(b+s+a/sum(L)*(e-s),3)); a+=q
        k+=n
    assert k==len(ws),en
    end=round(b+segs[-1][2]+(.02 if li==7 else .3),2); cap.append([round(t[0]-.08,3),end,en,ar,red]); wt.append(t+[round(b+segs[-1][2],3)])
tl=dict(cap=cap,vo=vo,starts=st,total=total,wt=wt)
json.dump(tl,open('timeline.json','w'),ensure_ascii=False); open('tl.js','w').write('const TL='+json.dumps(tl,ensure_ascii=False)+';'); print(st,total)
