# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))

T=lambda t:"<div style='text-align:center;font-weight:bold;font-size:1.25em;margin:10px 0'>"+t+"</div>"
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
IT=lambda t:"<div style='margin:7px 0'>■ "+t+"</div>"
AY=lambda t:"<span class='ayah'>"+t+"</span>"
STAR="<div style='text-align:center;margin:10px 0'>✻ ✻ ✻</div>"

k=(T('خريطة ذهنية: الزاني وضابط ما فيه التعزير')
 +S('الزاني باعتبار الحد في حقه ضربان إجمالًا:')
 +IT('محصن.')
 +IT('غير محصن.')
 +STAR
 +S('دليل ضابط ما فيه التعزير:')
 +S('من الكتاب:')
 +P(AY('﴿وَالَّلائِي تَخَافُونَ نُشُوزَهُنَّ فَعِظُوهُنَّ وَاهْجُرُوهُنَّ فِي الْمَضَاجِعِ وَاضْرِبُوهُنَّ فَإِنْ أَطَعْنَكُمْ فَلَا تَبْغُوا عَلَيْهِنَّ سَبِيلًا إِنَّ اللَّهَ كَانَ عَلِيًّا كَبِيرًا﴾'))
 +S('من السنة:')
 +P('روى البيهقي أن عليًّا ـ رضي الله تعالى عنه ـ سُئل عمن قال لرجل: يا فاسق يا خبيث، فقال: "يُعَزَّر".')
 +S('الإجماع:')
 +P('حيث انعقد الإجماع على صحة التعزير.'))

l51={"id":"l51","title":"خريطة: تقسيم الزاني وضابط ما فيه التعزير","pages":"١٠٢",
 "summary":"خريطة ذهنية لتقسيم الزاني باعتبار الحد إلى محصن وغير محصن، ولدليل ضابط ما فيه التعزير من الكتاب والسنة والإجماع.",
 "sections":[{"h":"خريطة الزاني وضابط التعزير — ص١٠٢","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٠٢ خريطتان ذهنيتان مطبوعتان، حُوِّلتا إلى قوائم نصية كما هي في الكتاب."}

have={l['id'] for l in d['lessons']}
if l51['id'] not in have: d['lessons'].append(l51)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']),'questions',sum(len(l.get('questions') or []) for l in d['lessons']))
