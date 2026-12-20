import json
S=[
("One.","واحد.",["One."],"One.",.85),
("How many days is your streak? Comment the number.","كم يومًا هي سلسلتُك؟ اكتب الرقمَ في التعليقات.",["number."],None,.95),
("Every day he showed up, he forged one link.","كلَّ يومٍ كان يحضر، ويصنع حلقةً واحدة.",["link."],None,.93),
("Day one. Day ten. Day twenty-nine.","اليوم الأوّل. العاشر. التاسع والعشرون.",["twenty-nine."],None,.9),
("The chain lifted him higher than he ever dreamed.","رفعته السلسلةُ أعلى ممّا حلم يومًا.",["higher"],None,.93),
("Day thirty, he said: just one day off.","في اليوم الثلاثين قال: يومٌ واحدٌ فقط للراحة.",["off."],None,.9),
("One missing link. And the whole chain dropped.","حلقةٌ واحدةٌ ناقصة… فسقطت السلسلةُ كلُّها.",["dropped."],None,.9),
("But the fall was not the problem.","لكنّ السقوط لم يكن المشكلة.",["problem."],None,.88),
("Scientists in London found that missing one day did not ruin a habit.","وجد علماءُ في لندن أنّ تفويتَ يومٍ واحدٍ لا يُفسد العادة.",["one"],None,.93),
("So the next morning, he forged link thirty-one.","ففي الصباح التالي، صنع الحلقةَ الحاديةَ والثلاثين.",["thirty-one."],None,.92),
("The chain locked. And he rose higher.","انغلقت السلسلة… وارتفع أعلى.",["higher."],None,.9),
("Missing once is an accident. Missing twice is a choice.","أن تفوّت مرّةً فذلك حادث. أن تفوّت مرّتين فذلك اختيار.",["choice."],None,.88),
("Never miss twice.","لا تفوّت مرّتين أبدًا.",["twice."],None,.82),
("How many days is your streak? Comment the number.","كم يومًا هي سلسلتُك؟ اكتب الرقمَ في التعليقات.",["number."],None,.92),
]
json.dump([[a,b,c] for a,b,c,_,_ in S],open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[d or a,e] for a,b,c,d,e in S],open('lines.json','w'),ensure_ascii=False,indent=0)
