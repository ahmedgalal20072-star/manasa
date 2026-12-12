# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
s=(H("ثاني عشر: واجبات الوقوف بعرفة:-")
 +para("واجبات الوقوف بعرفة: حضوره بجزءٍ من أرضها، بشرط: كونه مُحرمًا، أهلًا للعبادة، لا مغمًّى عليه جميع وقت الوقوف، ولا بأس بالنّوم.")
 +para("ووقت الوقوف: من وقت زوال الشّمس يوم عرفة إلى فجر يوم النّحر، ولو وقفوا اليوم العاشر غلطًا ولم يقلّوا على خلاف العادة أجزأهم وقوفهم، فإن قلّوا على خلاف العادة وجب القضاء."))
l={"id":"l25","title":"واجبات الوقوف بعرفة","pages":"٤٤",
 "sections":[{"h":"واجبات الوقوف بعرفة","raw":True,"p":s}],
 "summary":"واجبات الوقوف بعرفة: حضوره بجزء من أرضها محرمًا أهلًا للعبادة غير مغمى عليه جميع الوقت، ووقته من زوال شمس يوم عرفة إلى فجر يوم النحر.",
 "notes":"ص٤٤: الصفحة بلا هوامش مطبوعة.",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
