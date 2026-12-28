import json
# (tts text, speed, [(caption en, fusha ar, red word idx)])
S=[
("Find your month. Did you survive?",.95,[("Find your month.","ابحثْ عن شهرِك.",[2]),("Did you survive?","هل نجوت؟",[2])]),
("Comment your month before the end.",.98,[("Comment your month before the end.","اكتبْ شهرَك قبلَ النهاية.",[0,2])]),
("Twelve months. One ice floe. One frozen night.",.92,[("Twelve months.","اثنا عشرَ شهرًا.",[0]),("One ice floe. One frozen night.","قطعةُ جليدٍ واحدة… وليلةٌ متجمّدة.",[4])]),
("Round one: I'm too tired. June lies down. October lies down too.",.93,[("Round one: I'm too tired.","الجولةُ الأولى: أنا متعبٌ جدًّا.",[3,4]),("June lies down.","يونيو يستلقي.",[0]),("October lies down too.","وأكتوبر يستلقي أيضًا.",[0])]),
("Round two: one more episode. January presses play. August presses it again.",.93,[("Round two: one more episode.","الجولةُ الثانية: حلقةٌ واحدةٌ أخرى.",[3,4]),("January presses play.","يناير يضغطُ تشغيل.",[0]),("August presses it again.","وأغسطس يضغطُ مرّةً أخرى.",[0,3])]),
("Round three: what if I fail? May freezes. November can't move.",.93,[("Round three: what if I fail?","الجولةُ الثالثة: ماذا لو فشلت؟",[5]),("May freezes.","مايو يتجمّد.",[0,1]),("November can't move.","ونوفمبر لا يستطيعُ الحركة.",[0])]),
("Round four: everyone else quit. March sits down. September waves goodbye.",.93,[("Round four: everyone else quit.","الجولةُ الرابعة: الجميعُ استسلموا.",[4]),("March sits down.","مارس يجلس.",[0]),("September waves goodbye.","وسبتمبر يلوّحُ مودّعًا.",[0])]),
("Round five: not today. April hits snooze. December hits it twice.",.93,[("Round five: not today.","الجولةُ الخامسة: ليس اليوم.",[2,3]),("April hits snooze.","أبريل يؤجّلُ المنبّه.",[0]),("December hits it twice.","وديسمبر يؤجّلُه مرّتين.",[0,3])]),
("Two left. February, the shortest month. Nobody bet on him.",.9,[("Two left.","بقيَ اثنان.",[0]),("February, the shortest month.","فبراير… أقصرُ الشهور.",[0,2]),("Nobody bet on him.","لم يراهنْ عليه أحد.",[0])]),
("Then the ice breaks. July slips.",.9,[("Then the ice breaks.","ثمّ ينكسرُ الجليد.",[3]),("July slips.","يوليو ينزلق.",[0,1])]),
("February is one step from the shore. He turns back.",.88,[("February is one step from the shore.","فبراير على بُعدِ خطوةٍ من الشاطئ.",[6]),("He turns back.","فيعودُ أدراجَه.",[1,2])]),
("And pulls July up.",.88,[("And pulls July up.","ويرفعُ يوليو من الماء.",[1,3])]),
("The shortest month went the farthest.",.84,[("The shortest month went the farthest.","أقصرُ الشهور… ذهبَ أبعدَ من الجميع.",[1,5])]),
("And he didn't go alone.",.84,[("And he didn't go alone.","ولم يذهبْ وحدَه.",[4])]),
("So, what's your month? Comment it below.",.95,[("So, what's your month?","إذن… ما شهرُك؟",[3]),("Comment it below.","اكتبْه في التعليقات.",[0])]),
]
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[a,b] for a,b,_ in S],open('lines.json','w'),ensure_ascii=False,indent=0)
