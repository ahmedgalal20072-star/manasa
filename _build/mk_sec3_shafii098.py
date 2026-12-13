# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
S=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>"+t+"</div>"
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
MATN=lambda t:"<div style='text-align:center;color:#1565c0;font-weight:bold;line-height:2;margin:10px 0'>"+t+"</div>"

k=(MATN('ولا يَقْعُدُ للقضاءِ في المسجدِ، ويُسَوِّي بينَ الخَصْمَيْنِ في ثلاثَةِ أشياءَ: في المَجْلِسِ .....................')
 +S('ثامنًا: القضاء في المسجد:')
 +P('(ولا يقعد للقضاء في المسجد) أي يكره له اتخاذه مجلسًا للحكم صونًا له عن ارتفاع الأصوات واللغظ الواقعين بمجالس القضاء عادة.')
 +P('ولو اتفقت قضية أو قضايا وقت حضوره فيه لصلاة أو غيرها فلا بأس بفصلها، وعلى ذلك يحمل ما جاء عنه ﷺ وعن خلفائه في القضاء في المسجد.')
 +P('وكذا إذا احتاج لجلوس فيه؛ لعذر من مطر ونحوه، فإن جلس فيه مع الكراهة أو دونها منع الخصوم من الخوض فيه بالمخاصمة والمشاتمة ونحوهما، بل يقعدون خارجَه، وينصب من يدخل عليه خصمين، وإقامة الحدود فيه أشد كراهة كما نص عليه.')
 +S('تاسعًا: الأمور التي يجب على القاضي فعلها:'))

l={"id":"l133","title":"حكم القضاء في المسجد","pages":"١٨٥",
 "summary":"كراهة اتخاذ المسجد مجلسًا للحكم وعلة ذلك، وجواز فصل ما يتفق من قضايا وقت حضوره، ومنع الخصوم من المخاصمة فيه، وكراهة إقامة الحدود فيه.",
 "sections":[{"h":"كتاب الأقضية والشهادات — ص١٨٥","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٨٥ من الكتاب، وبعده «تاسعًا: الأمور التي يجب على القاضي فعلها» في الدرس التالي."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
