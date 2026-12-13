# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
SUB=lambda t:"<div style='margin:7px 0 7px 24px'>- "+t+"</div>"
AY=lambda t:"<span class='ayah'>"+t+"</span>"

k=(T('خريطة كتاب الجهاد')
 +S('أولًا: حكم الجهاد')
 +P('حكم الجهاد:')
 +SUB('في عهد النبي ﷺ: فرض كفاية.')
 +SUB('بعد وفاة النبي ﷺ فللكفار حالان:')
 +SUB('الحال الأول: أن يكونوا ببلادهم، ففرض كفاية.')
 +SUB('الحال الثاني: من حال المعتدين أن يدخلوا بلدة لنا مثلًا فيلزم أهلها الدفع بالممكن منهم، فالجهاد حينئذ فرض عين.')
 +S('ثانيًا: دليل مشروعية الجهاد')
 +P('دليل مشروعية الجهاد:')
 +SUB('من الكتاب: '+AY('﴿كُتِبَ عَلَيْكُمُ الْقِتَالُ﴾')+'.')
 +SUB('من السنة: خبر الصحيحين: «أُمرت أن أقاتل الناس حتى يقولوا: لا إله إلا الله».')
 +SUB('الإجماع: حيث انعقد الإجماع على صحة الجهاد.'))

l={"id":"l80","title":"خريطة كتاب الجهاد: حكمه ودليل مشروعيته","pages":"١٣١",
 "summary":"خريطة ذهنية مطبوعة تجمع حكم الجهاد في عهد النبي ﷺ وبعده بحالي الكفار، وأدلة مشروعية الجهاد من الكتاب والسنة والإجماع.",
 "sections":[{"h":"خريطة كتاب الجهاد — ص١٣١","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٣١ خريطة ذهنية مطبوعة، فجُعلت درسًا ورُسمت نصًّا بقوائم كما في الكتاب."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
