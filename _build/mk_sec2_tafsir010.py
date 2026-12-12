# -*- coding: utf-8 -*-
import json
P='subjects/sec2-tafsir.json'
d=json.load(open(P,encoding='utf-8'))

sec={"h":"الخريطة الذهنية لسورة تبارك","raw":True,
 "p":"<div style='text-align:center'><b>الخريطة الذهنية لسورة تبارك:</b></div>"
  +"<div style='text-align:center;margin:10px 0'><b>سورة الملك</b></div>"
  +"<ul style='line-height:2'>"
  +"<li>١-٥ قدرة الله وملكه</li>"
  +"<li>أصناف الناس:"
  +"<ul><li>١١ كفروا بربهم</li><li>١٢ يخشون ربهم</li></ul></li>"
  +"<li>١٣-١٩ قدرة الله تعالى في الخلق</li>"
  +"<li>٢٠-٢٤ توبيخ للكافرين</li>"
  +"<li>٢٥-٣٠ الوعد</li>"
  +"</ul>"
  +"<div style='font-size:85%;color:#555'>كما وردت في خريطة الكتاب المطبوعة (ص٢٣).</div>"}

for x in d['lessons']:
    if x['id']=='l11':
        x['sections']=[s for s in x['sections'] if s.get('h')!='الخريطة الذهنية لسورة تبارك']
        x['sections'].append(sec)
        x['pages']='٢١-٢٣'
        x['notes']+=" ص٢٣: الخريطة الذهنية لسورة تبارك (رسم صفحة كامل)، فأُضيفت قسمًا في نهاية هذا الدرس كما هي في المطبوع: خمسة فروع (١-٥ قدرة الله وملكه، أصناف الناس: ١١ كفروا بربهم و١٢ يخشون ربهم، ١٣-١٩ قدرة الله تعالى في الخلق، ٢٠-٢٤ توبيخ للكافرين، ٢٥-٣٠ الوعد)."
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1)
print('ok')
