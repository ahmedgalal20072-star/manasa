# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
IT=lambda t:"<div style='margin:7px 0'>■ "+t+"</div>"

k=(T('خريطة ذهنية: ألفاظ القذف')
 +IT('صريح.')
 +IT('كناية.')
 +IT('تعريض.'))

l57={"id":"l57","title":"خريطة: ألفاظ القذف","pages":"١٠٨",
 "summary":"خريطة ذهنية لألفاظ القذف الثلاثة: صريح، وكناية، وتعريض.",
 "sections":[{"h":"خريطة ألفاظ القذف — ص١٠٨","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٠٨ خريطة ذهنية مطبوعة، حُوِّلت إلى قائمة نصية كما هي في الكتاب."}

have={l['id'] for l in d['lessons']}
if l57['id'] not in have: d['lessons'].append(l57)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
