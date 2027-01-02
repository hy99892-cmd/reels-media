import json
vo=[1.11, 3.58, 5.59, 2.77, 2.9, 1.58, 4.1, 4.12, 2.28, 2.54, 2.84, 2.05, 2.6, 2.73]
gap=[.55,.55,.12,.5,.55,.35,.4,.4,.6,.45,.8,.3,.8]
sc=json.load(open('script.json'))
st=[0.45]
for i in range(len(vo)-1): st.append(round(st[-1]+vo[i]+gap[i],2))
cap=[[st[i],round(st[i]+vo[i]+.25,2),*sc[i]] for i in range(len(vo))]
total=round(st[-1]+vo[-1]+.45+2.8,2)
tl={"cap":cap,"vo":vo,"starts":st,"total":total}
json.dump(tl,open('timeline.json','w'),ensure_ascii=False)
open('tl.js','w').write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
print(st,total)
