import json
# (tts text, speed, [(caption en, fusha ar, red word idx)])
S=[
("Pick your job. Only one reaches the top.",.95,[("Pick your job.","اخترْ وظيفتَك.",[2]),("Only one reaches the top.","واحدٌ فقط يصلُ إلى القمّة.",[1,4])]),
("Comment your job before the end.",.98,[("Comment your job before the end.","اكتبْ وظيفتَك قبلَ النهاية.",[0,2])]),
("Twelve jobs. One mountain. No shortcuts.",.92,[("Twelve jobs.","اثنتا عشرةَ وظيفة.",[0]),("One mountain. No shortcuts.","جبلٌ واحد… بلا طرقٍ مختصرة.",[1,3])]),
("First gate: lazy. The chef sits down. The driver takes a nap.",.93,[("First gate: lazy.","البوّابةُ الأولى: الكسل.",[2]),("The chef sits down.","الطاهي يجلس.",[1]),("The driver takes a nap.","والسائقُ يأخذُ قيلولة.",[4])]),
("Second gate: fear. The artist looks down… and freezes. The nurse turns back.",.93,[("Second gate: fear.","البوّابةُ الثانية: الخوف.",[2]),("The artist looks down… and freezes.","الرسّامُ ينظرُ إلى الأسفل… ويتجمّد.",[5]),("The nurse turns back.","والممرّضةُ تعود.",[2,3])]),
("Third gate: excuses. The engineer blames the road. The teacher says: it's too late.",.93,[("Third gate: excuses.","البوّابةُ الثالثة: الأعذار.",[2]),("The engineer blames the road.","المهندسُ يلومُ الطريق.",[2]),("The teacher says: it's too late.","والمعلّمُ يقول: فاتَ الأوان.",[4,5])]),
("Three A.M. The phone lights up. The programmer scrolls… and the student scrolls with him.",.93,[("3 AM.","الثالثةُ فجرًا.",[0,1]),("The phone lights up.","الهاتفُ يضيء.",[1]),("The programmer scrolls…","المبرمجُ يتصفّح…",[2]),("and the student scrolls with him.","والطالبُ يتصفّحُ معه.",[3])]),
("Last gate: start Monday. The doctor and the soldier agree. Monday.",.93,[("Last gate: start Monday.","البوّابةُ الأخيرة: سأبدأُ يومَ الاثنين.",[2,3]),("The doctor and the soldier agree.","الطبيبُ والجنديُّ يتّفقان.",[5]),("Monday.","الاثنين.",[0])]),
("Then the storm. The builder builds a shelter… and never leaves it.",.92,[("Then the storm.","ثمّ العاصفة.",[2]),("The builder builds a shelter…","البنّاءُ يبني ملجأً…",[4]),("and never leaves it.","ولا يغادرُه أبدًا.",[1,2])]),
("One left. The farmer. Nobody bet on him.",.88,[("One left.","بقيَ واحد.",[0]),("The farmer.","المزارع.",[1]),("Nobody bet on him.","لم يراهنْ عليه أحد.",[0])]),
("He wasn't faster. He wasn't smarter. He just kept walking.",.9,[("He wasn't faster.","لم يكنْ أسرع.",[2]),("He wasn't smarter.","ولم يكنْ أذكى.",[2]),("He just kept walking.","كان فقط… يواصلُ المشي.",[2,3])]),
("It was never the job.",.84,[("It was never the job.","لم تكنِ الوظيفة.",[2,4])]),
("It was who didn't stop.",.82,[("It was who didn't stop.","بل مَن لم يتوقّف.",[3,4])]),
("So, what's your job? Comment it below.",.95,[("So, what's your job?","إذن… ما وظيفتُك؟",[3]),("Comment it below.","اكتبْها في التعليقات.",[0])]),
]
json.dump(S,open('script.json','w'),ensure_ascii=False,indent=0)
json.dump([[a,b] for a,b,_ in S],open('lines.json','w'),ensure_ascii=False,indent=0)
