import json
# (tts text, speed, [(caption en, fusha ar, red word idx)])
S=[
("Find your month. Did you survive?",.95,[("Find your month.","ابحثْ عن شهرِك.",[2]),("Did you survive?","هل نجوت؟",[2])]),
("Comment your month before the end.",.98,[("Comment your month before the end.","اكتبْ شهرَك قبلَ النهاية.",[0,2])]),
("Twelve months. One platform. One storm.",.92,[("Twelve months.","اثنا عشرَ شهرًا.",[0]),("One platform. One storm.","منصّةٌ واحدة… وعاصفةٌ واحدة.",[3])]),
("Round one: the phone at three A.M. January grabs it. May grabs it too.",.93,[("Round one: the phone at 3 AM.","الجولةُ الأولى: الهاتفُ في الثالثةِ فجرًا.",[3,5,6]),("January grabs it.","يناير يمسكُه.",[0]),("May grabs it too.","ومايو يمسكُه أيضًا.",[0])]),
("Round two: five more minutes. December hits snooze. April hits it twice.",.93,[("Round two: five more minutes.","الجولةُ الثانية: خمسُ دقائقَ أخرى.",[2,3,4]),("December hits snooze.","ديسمبر يؤجّلُ المنبّه.",[0]),("April hits it twice.","وأبريل يؤجّلُه مرّتين.",[0,3])]),
("Round three: start Monday. March and November agree. Monday.",.93,[("Round three: start Monday.","الجولةُ الثالثة: سأبدأُ يومَ الاثنين.",[2,3]),("March and November agree.","مارس ونوفمبر يتّفقان.",[0,2]),("Monday.","الاثنين.",[0])]),
("Round four: what will they say? June freezes. February listens… and the words blow him away.",.93,[("Round four: what will they say?","الجولةُ الرابعة: ماذا سيقولُ الناس؟",[2,3,4,5]),("June freezes.","يونيو يتجمّد.",[0,1]),("February listens…","فبراير يُصغي…",[0]),("and the words blow him away.","فتطيرُ به الكلمات.",[2,4])]),
("Round five: I'll do it later. August lies down. October joins him.",.93,[("Round five: I'll do it later.","الجولةُ الخامسة: سأفعلُها لاحقًا.",[2,5]),("August lies down.","أغسطس يستلقي.",[0]),("October joins him.","وأكتوبر ينضمُّ إليه.",[0])]),
("Two left. Then the real storm. July says: I'll start when it stops.",.92,[("Two left.","بقيَ اثنان.",[0]),("Then the real storm.","ثمّ العاصفةُ الحقيقيّة.",[3]),("July says: I'll start when it stops.","يوليو يقول: سأبدأُ عندما تهدأ.",[0,5])]),
("September doesn't wait. He just holds on.",.88,[("September doesn't wait.","سبتمبر لا ينتظر.",[0,2]),("He just holds on.","إنّه فقط… يتمسّك.",[2,3])]),
("The storm wasn't strong.",.84,[("The storm wasn't strong.","لم تكنِ العاصفةُ قويّة.",[1,3])]),
("The excuses were.",.82,[("The excuses were.","بل الأعذار.",[1])]),
("So, what's your month? Comment it below.",.95,[("So, what's your month?","إذن… ما شهرُك؟",[3]),("Comment it below.","اكتبْه في التعليقات.",[0])]),
]
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[a,b] for a,b,_ in S],open('lines.json','w'),ensure_ascii=False,indent=0)
