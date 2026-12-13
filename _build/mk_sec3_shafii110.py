# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
MATN=lambda t:"<div style='text-align:center;color:#1565c0;font-weight:bold;line-height:2;margin:10px 0'>"+t+"</div>"
END="<div style='text-align:center;font-weight:bold;margin:14px 0'>✻✻✻</div>"

k=(MATN('ومَن حَلَفَ على فِعْلِ غيرِهِ فإنْ كانَ إثباتًا فَإنَّهُ يحلِفُ على البتِّ والقَطْعِ وإنْ كانَ نَفيًا حَلَفَ على نَفْيِ العِلْمِ.')
 +P('(ومن حلف على فعل غيره) فيه تفصيل: (فإن كان) فعله (إثباتًا حلف) حينئذ (على البت والقطع)؛ لسهولة الاطلاع عليه، (وإن كان) فعله (نفيًا) مطلقًا (حلف) حينئذ (على نفي العلم) أي: إنه لا يعلم، فيقول: والله ما علمت أنه فعل كذا؛ لأن النفي المطلق يعسر الوقوف عليه ولا يتعين فيه ذلك، فلو حلف على البت، اعتد به كما قاله القاضي أبو الطيب وغيره؛ لأنه قد يعلم ذلك، أما النفي المحصور فكالإثبات في إمكان الإحاطة به فيحلف فيه على البت.')
 +END)

l={"id":"l145","title":"الحلف على فعل الغير: البت ونفي العلم","pages":"١٩٧",
 "summary":"تفصيل الحلف على فعل الغير: الحلف على البت في الإثبات، وعلى نفي العلم في النفي المطلق، وحكم النفي المحصور.",
 "sections":[{"h":"فصل في الدعوى والبينات — ص١٩٧","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٩٧ من الكتاب، وبها تم فصل الدعوى والبينات."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
