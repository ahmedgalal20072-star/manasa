# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
IT=lambda t:"<div style='margin:6px 0 6px 20px'>- "+t+"</div>"

k=(T('خريطة درس: الدليل على الأيمان')
 +S('المحور: الدليل على الأيمان')
 +S('الفرع الأول: من الكتاب')
 +IT('﴿لَا يُؤَاخِذُكُمُ اللَّهُ بِاللَّغْوِ فِي أَيْمَانِكُمْ﴾')
 +S('الفرع الثاني: من السنة')
 +IT('كقوله ﷺ «والله لأغزون قريشًا» ثلاث مرات')
 +S('الفرع الثالث: الإجماع')
 +IT('حيث انعقد الإجماع على صحة الأيمان.'))

l={"id":"l118","title":"خريطة درس: الدليل على الأيمان","pages":"١٧٠",
 "summary":"خريطة الكتاب في أدلة الأيمان من الكتاب والسنة والإجماع، معروضة في صورة قوائم نصية.",
 "sections":[{"h":"خريطة ص١٧٠","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٧٠ خريطة مطبوعة في الكتاب، عُرضت قوائم نصية كما هي."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
