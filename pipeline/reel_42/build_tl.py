import json
vo=[2.15, 5.16, 3.26, 2.35, 2.18, 2.24, 2.47, 2.71, 2.92, 3.58, 1.26]
gap=[.35,.35,.45,.3,.3,.45,1.5,.4,.55,.3]
sc=json.load(open('script.json'))
st=[0.3]
for i in range(len(vo)-1): st.append(round(st[-1]+vo[i]+gap[i],2))
cap=[[st[i],round(st[i]+vo[i]+.25,2),*sc[i]] for i in range(len(vo))]
total=round(st[-1]+vo[-1]+.5+3.2,2)
tl={"cap":cap,"vo":vo,"starts":st,"total":total}
json.dump(tl,open('timeline.json','w'),ensure_ascii=False)
open('tl.js','w').write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
print(st,total)
