import json
vo=[0.66, 2.97, 3.01, 2.56, 1.39, 2.13, 2.22, 3.35, 3.11, 2.28, 1.28, 2.18, 2.75, 2.92]
gap=[.3,.45,.35,.6,.2,.35,1.35,.12,.35,.45,.75,1.1,.45]
sc=json.load(open('script.json'))
st=[0.42]
for i in range(len(vo)-1): st.append(round(st[-1]+vo[i]+gap[i],2))
cap=[[st[i],round(st[i]+vo[i]+.25,2),*sc[i]] for i in range(len(vo))]
total=round(st[-1]+vo[-1]+.45+2.8,2)
tl={"cap":cap,"vo":vo,"starts":st,"total":total}
json.dump(tl,open('timeline.json','w'),ensure_ascii=False)
open('tl.js','w').write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
print(st,total)
