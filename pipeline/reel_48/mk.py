import json
S=[
("Shortcut VS Hard Work.","الطريقُ المختصر… ضدَّ العملِ الجادّ.",["Hard","Work."],"Shortcut, versus Hard Work.",1.0),
("Which floor are you on? Comment the number.","في أيِّ طابقٍ أنت؟ اكتبْ الرقمَ في التعليقات.",["floor"],None,1.0),
("Shortcut takes the elevator. Floor 10. 20. 30.","الطريقُ المختصرُ يركبُ المصعد. الطابقُ العاشر… العشرون… الثلاثون.",["elevator."],"Shortcut takes the elevator. Floor ten. Twenty. Thirty.",1.0),
("And everyone cheers.","والجميعُ يهتفُ له.",["cheers."],None,.96),
("Hard Work takes the stairs. One step. One fall. One more step.","العملُ الجادُّ يصعدُ الدَّرَج. خطوة. ثمّ سقطة. ثمّ خطوةٌ أخرى.",["stairs."],None,.95),
("Floor 3. Floor 4. They laugh. He keeps climbing.","الطابقُ الثالث… الرابع. يضحكون منه، وهو يواصلُ الصعود.",["climbing."],"Floor three. Floor four. They laugh. He keeps climbing.",.95),
("Then the elevator stops. Last floor.","ثمّ يتوقّفُ المصعد. إنّه الطابقُ الأخير.",["Last","floor."],None,.9),
("There is no button for 51.","لا يوجدُ زرٌّ للطابقِ الحادي والخمسين.",["51."],"There is no button for fifty-one.",.93),
("But the footsteps never stopped.","لكنَّ وقعَ الخطواتِ لم يتوقّفْ قطّ.",["footsteps"],None,.88),
("Hard Work walks right past floor 50.","ويمرُّ العملُ الجادُّ بالطابقِ الخمسين… ولا يتوقّف.",["past"],"Hard Work walks right past floor fifty.",.93),
("Because every step he takes builds the next one.","لأنَّ كلَّ خطوةٍ يخطوها تبني الخطوةَ التي تليها.",["builds"],None,.92),
("60. 80. 100.","ستّون… ثمانون… مئة.",["100."],"Sixty. Eighty. One hundred!",.9),
("So Shortcut goes back down. And starts at stair one.","فينزلُ الطريقُ المختصرُ إلى الأسفل… ويبدأُ من الدرجةِ الأولى.",["one."],None,.9),
("Shortcuts have a last floor. Stairs don't.","للطرقِ المختصرةِ طابقٌ أخير… أمّا الدَّرَجُ فلا نهايةَ له.",["Stairs","don't."],None,.88),
("Which floor are you on? Comment the number.","في أيِّ طابقٍ أنت؟ اكتبْ الرقمَ في التعليقات.",["number."],None,.93),
]
json.dump([[a,b,c] for a,b,c,_,_ in S],open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[d or a,e] for a,b,c,d,e in S],open('lines.json','w'),ensure_ascii=False,indent=0)
