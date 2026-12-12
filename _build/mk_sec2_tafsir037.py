# -*- coding: utf-8 -*-
import json
P='subjects/sec2-tafsir.json'
d=json.load(open(P,encoding='utf-8'))
box=lambda t:"<div style='border:1px solid #cfd8cf;border-radius:10px;padding:10px 14px;margin:8px 0'>%s</div>"%t
new=[{"h":"الخريطة الذهنية لسورة الحاقة","raw":True,"p":
  box("<div style='text-align:center'><b>٦٩ - سورة الحاقة (١-٥٢)</b></div>"
      "<div style='text-align:center;margin-top:6px'>تذكرة بيوم القيامة زاد للداعي يستخدمه لترقيق القلوب وإيقاظها من الغفلة.</div>")
 +box("<b>تذكير بيوم القيامة ثم تذكير بهلاك المكذبين.</b> (١-١٢)")
 +box("<b>أهوال يوم القيامة.</b> (١٣-١٨)")
 +box("<b>انقسام الناس يوم القيامة إلى فريقين، وبيان حال كل فريق.</b> (١٩-٣٧)")
 +box("<b>القسم على صدق القرآن.</b> (٣٨-٥٢)")}]
for L in d['lessons']:
    if L['id']=='l32':
        L['sections'].extend(new)
        L['pages']='٦١-٦٢'
        L['notes']=L['notes']+' (٣) ص٦٢ صفحة الخريطة الذهنية لسورة الحاقة (رسم)، أُدرجت قسمًا داخل هذا الدرس كما في سورة القلم.'
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok',len(d['lessons']))
