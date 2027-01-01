import json
S=[
("Leave it in 2026.","اتركه في 2026.",["Leave"],"Leave it in twenty twenty-six.",.88),
("Before midnight, comment ONE word you're leaving behind.","قبل منتصف الليل، اكتب في التعليقات كلمةً واحدةً ستتركها خلفك.",["ONE"],"Before midnight, comment one word you're leaving behind.",.93),
("Midnight. A bridge. Two of you.","منتصف الليل… جسر… ونسختان منك.",["Two"],None,.85),
("2026-you is tired. He carries everything.","أنتَ في 2026 متعب… تحمل كلَّ شيء.",["everything."],"The twenty twenty-six you is tired. He carries everything.",.9),
("Regrets. 3 AM scrolling. “Tomorrow.” What they said.","الندم. التصفّح في الثالثة فجرًا. «غدًا». وما قالوه عنك.",["Regrets."],"Regrets. Three A M scrolling. Tomorrow. What they said.",.85),
("He holds out the bag: “Take it. It's yours now.”","يمدّ إليك الحقيبة: «خذها، صارت لك الآن.»",["yours"],"He holds out the bag. Take it. It's yours now.",.9),
("2027-you opens it… and takes only ONE stone.","أنتَ في 2027 تفتحها… ولا تأخذ إلا حجرًا واحدًا.",["ONE"],"The twenty twenty-seven you opens it, and takes only one stone.",.9),
("The lesson.","الدرس.",["lesson."],None,.8),
("Then he hands the bag back.","ثم يعيد الحقيبة إليه.",["back."],None,.9),
("3. 2. 1.","ثلاثة… اثنان… واحد.",["1."],"Three. Two. One.",.78),
("And the old you finally lets it go.","فيُفلتها أنتَ القديمُ أخيرًا.",["go."],None,.86),
("Carry the lesson. Leave the weight.","احمل الدرس… واترك الثقل.",["weight."],None,.8),
("One word you're leaving in 2026? Comment it.","ما الكلمة التي ستتركها في 2026؟ اكتبها في التعليقات.",["Comment"],"One word you're leaving in twenty twenty-six. Comment it.",.9),
]
json.dump([[a,b,c] for a,b,c,_,_ in S],open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[d or a,e] for a,b,c,d,e in S],open('lines.json','w'),ensure_ascii=False,indent=0)
