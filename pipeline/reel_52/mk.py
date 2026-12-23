import json
# (spoken text, speed, [(English chunk, Arabic, red word idx list), ...])  chunks must cover the line's words in order
S=[
("Same grade. Two homes.",.95,[("Same grade. Two homes.","الدرجةُ نفسُها… وبيتان.",[3])]),
("Which home did you grow up in? Comment left, or right.",.97,[("Which home did you grow up in?","في أيِّ بيتٍ كبرتَ أنت؟",[1]),("Comment left, or right.","اكتبْ: يسار… أو يمين.",[1,3])]),
("Two boys bring home the same paper. Sixty-two, out of a hundred.",.93,[("Two boys bring home the same paper.","ولدانِ يعودانِ إلى البيتِ بالورقةِ نفسِها.",[6]),("Sixty-two, out of a hundred.","اثنانِ وستّونَ من مئة.",[0])]),
("In the left home, his father sees the number… and explodes.",.92,[("In the left home,","في البيتِ الأيسر،",[2]),("his father sees the number… and explodes.","يرى الأبُ الرقمَ… فينفجر.",[6])]),
("In the right home, his father puts the paper down… and sits next to him.",.9,[("In the right home,","وفي البيتِ الأيمن،",[2]),("his father puts the paper down…","يضعُ الأبُ الورقةَ جانبًا…",[]),("and sits next to him.","ويجلسُ بجانبِه.",[1])]),
("Both boys learned something that night.",.9,[("Both boys learned something that night.","تعلّمَ الولدانِ شيئًا تلك الليلة.",[2])]),
("One learned: hide your mistakes.",.9,[("One learned: hide your mistakes.","الأوّلُ تعلّم: أخفِ أخطاءَك.",[2])]),
("The other learned: bring them to Dad.",.9,[("The other learned: bring them to Dad.","والثاني تعلّم: احمِلْها إلى أبيك.",[3])]),
("Ten years later.",.85,[("Ten years later.","بعدَ عشرِ سنوات.",[0,1])]),
("Same rain. Same rejection letter.",.9,[("Same rain. Same rejection letter.","المطرُ نفسُه… ورسالةُ الرفضِ نفسُها.",[4])]),
("Both men take out their phones. Dad, is on the screen.",.92,[("Both men take out their phones.","كلاهما يُخرجُ هاتفَه.",[5]),("Dad, is on the screen.","وعلى الشاشة: أبي.",[0])]),
("One puts the phone back in his pocket.",.9,[("One puts the phone back in his pocket.","الأوّلُ يُعيدُ الهاتفَ إلى جيبِه.",[3])]),
("The other calls. And hears: let's look at it together.",.9,[("The other calls.","والثاني يتّصل…",[2]),("And hears: let's look at it together.","فيسمعُ: لِنَنظرْ فيها معًا.",[6])]),
("The grade was forgotten. The voice wasn't.",.86,[("The grade was forgotten.","نُسيَتِ الدرجة…",[3]),("The voice wasn't.","لكنَّ الصوتَ لم يُنسَ.",[1,2])]),
("So, which home did you grow up in? Left, or right?",.95,[("So, which home did you grow up in?","فأيُّ بيتٍ كبرتَ فيه؟",[2]),("Left, or right?","يسار… أم يمين؟",[0,2])]),
]
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[a,b] for a,b,_ in S],open('lines.json','w'),ensure_ascii=False,indent=0)
