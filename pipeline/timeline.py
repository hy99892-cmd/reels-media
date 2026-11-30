import json,sys,soundfile as sf
d=sys.argv[1]; extra={int(k):float(v) for k,v in (x.split(':') for x in sys.argv[2].split(','))}
S=json.load(open(f'{d}/script.json')); vo=[]
for i in range(len(S)):
    a,sr=sf.read(f'{d}/voice/l{i:02d}.wav'); vo.append(round(len(a)/sr,2))
st=[];t=0.3;cap=[]
for i,(_,_,en,ar,red) in enumerate(S):
    st.append(round(t,2))
    if en: cap.append([round(t,2),round(t+vo[i]+0.35,2),en,ar,red])
    t+=vo[i]+0.45+extra.get(i,0)
total=round(st[-1]+vo[-1]+1.6,2)
json.dump({'cap':cap,'vo':vo,'starts':st,'total':total},open(f'{d}/timeline.json','w'),ensure_ascii=False)
print(st,total)
