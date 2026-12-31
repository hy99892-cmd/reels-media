import json
S=[
("365.","ثلاثمئةٍ وخمسةٌ وستّون.",["365."],"Three hundred sixty-five.",.88),
("Before you write your goals, comment ONE word for your 2027.","قبل أن تكتب أهدافك، اكتب كلمةً واحدةً لعام 2027 في التعليقات.",["ONE"],"Before you write your goals, comment one word for your twenty twenty-seven.",.95),
("Two rooms. One calendar each. 365 pages.","غرفتان، في كلٍّ منهما تقويم: ثلاثمئةٍ وخمسٌ وستّون صفحة.",["365"],"Two rooms. One calendar each. Three hundred sixty-five pages.",.93),
("Every day, one page tears off.","كلَّ يومٍ تُنزَع صفحةٌ واحدة.",["page"],None,.9),
("He fed his pages to the phone.","الأوّل أطعمَ صفحاتِه للهاتف.",["phone."],None,.9),
("He fed his pages to one small seed.","والثاني أطعمَ صفحاتِه لبذرةٍ صغيرة.",["seed."],None,.9),
("Day 100. Nothing looked different.","اليوم المئة… لم يظهر أيُّ فرق.",["different."],"Day one hundred. Nothing looked different.",.9),
("Day 200. The phone got brighter. He got dimmer.","اليوم المئتان: ازداد الهاتفُ سطوعًا… وازداد هو انطفاءً.",["dimmer."],"Day two hundred. The phone got brighter. He got dimmer.",.9),
("Day 300. The seed broke through the roof.","اليوم الثلاثمئة: اخترقت البذرةُ السقف.",["roof."],"Day three hundred. The seed broke through the roof.",.9),
("Midnight. December 31st.","منتصف الليل… الحادي والثلاثون من ديسمبر.",["Midnight."],"Midnight. December thirty-first.",.85),
("Same year. Same pages. Two different stories.","السنةُ نفسها، والصفحاتُ نفسها… وقصّتان مختلفتان.",["stories."],None,.88),
("2027 has 365 pages.","لعام 2027 ثلاثمئةٌ وخمسٌ وستّون صفحة.",["365"],"Twenty twenty-seven has three hundred sixty-five pages.",.9),
("What will yours say?","فماذا ستقول صفحاتُك؟",["yours"],None,.82),
("Comment ONE word for your 2027.","اكتب كلمةً واحدةً لعامك 2027 في التعليقات.",["ONE"],"Comment one word for your twenty twenty-seven.",.9),
]
json.dump([[a,b,c] for a,b,c,_,_ in S],open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[d or a,e] for a,b,c,d,e in S],open('lines.json','w'),ensure_ascii=False,indent=0)
