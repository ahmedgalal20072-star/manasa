# -*- coding: utf-8 -*-
import json
P='subjects/sec2-aqeedah.json'
d=json.load(open(P))
l=[x for x in d['lessons'] if x['id']=='l20'][0]
s=l['sections']
i=[k for k,x in enumerate(s) if x['h']=='الهوامش'][0]
new=[
 {"h":"الشكل التوضيحي: أنواع الخوارق (ص١٠٩)","raw":True,
  "p":"<b>أنواع الخوارق:</b> المعجزة ـ الكرامة ـ المعونة ـ الاستدراج ـ الإهانة ـ الإرهاص."},
 {"h":"الشكل التوضيحي: آراء العلماء في الكرامة (ص١٠٩)","raw":True,
  "p":"<b>أهل السنة:</b> الكرامة ممكنة عقلًا وواقعة شرعًا.<br><b>المعتزلة:</b> الكرامة مستحيلة."},
]
s[i:i]=new
l['pages']='١٠٢-١٠٩'
l['notes']=l['notes'].replace('الدرس «١١ ـ المعجزة» ص١٠٢-١٠٨ كاملًا (ينتهي بـ ✻✻✻ في ص١٠٨).','الدرس «١١ ـ المعجزة» ص١٠٢-١٠٨ كاملًا (ينتهي بـ ✻✻✻ في ص١٠٨)، وصفحة الأشكال ص١٠٩ أُدرجت نصًّا في آخر الدرس.')
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('l20 sections',len(s),l['pages'])
