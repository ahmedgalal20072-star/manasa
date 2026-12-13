# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
IT=lambda t:"<div style='margin:6px 0 6px 20px'>- "+t+"</div>"

k=(T('خريطة درس: أوجه الاتفاق والاختلاف بين الأضحية والعقيقة')
 +S('المحور: أوجه الاتفاق والاختلاف بين الأضحية والعقيقة')
 +S('الفرع الأول: أوجه الاتفاق')
 +IT('١- الإطعام')
 +IT('٢- الأكل منها')
 +IT('٣- قدر المأكول منها')
 +IT('٤- التصدق')
 +IT('٥- الإهداء')
 +IT('٦- تعيينها إذا عينت')
 +IT('٧- امتناع بيعها كالأضحية المسنونة')
 +S('الفرع الثاني: أوجه الاختلاف')
 +IT('١- يسن طبخها كسائر الولائم')
 +IT('٢- ويسن أن تُطْبَخ بحلو تفاؤلًا بحلاوة أخلاق المولود'))

l={"id":"l108","title":"خريطة درس: أوجه الاتفاق والاختلاف بين الأضحية والعقيقة","pages":"١٦٠",
 "summary":"خريطة الكتاب في أوجه الاتفاق السبعة وأوجه الاختلاف بين الأضحية والعقيقة، معروضة في صورة قوائم نصية.",
 "sections":[{"h":"خريطة ص١٦٠","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٦٠ خريطة مطبوعة في الكتاب، عُرضت قوائم نصية كما هي."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
