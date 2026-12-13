# -*- coding: utf-8 -*-
import json
PATH='subjects/sec3-shafii.json'
d=json.load(open(PATH,encoding='utf-8'))
P=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
MATN=lambda t:"<div style='text-align:center;color:#1565c0;font-weight:bold;line-height:2;margin:10px 0'>"+t+"</div>"
END="<div style='text-align:center;font-weight:bold;margin:14px 0'>✻✻✻</div>"

k=(MATN('ولا يُقْبَلُ كتابُ قاضٍ إلى قاضٍ آخَرَ في الأحكامِ إلَّا بعدَ شهادةِ شاهدَيْنِ يشهدانِ بما فيه.')
 +P('(ولا يقبل) القاضي (كتاب قاض) كتب له به (إلى قاضٍ آخر)، ولو غير معين أي: لا يعمل به (في) ما أنهاه فيه من (الأحكام) كأن حكم فيه لحاضرٍ على غائب بدين (إلا بعد شهادة شاهدين) عدلي الشهادة (يشهدان) عند من وصل إليه من القضاة (بما فيه) أي الكتاب من الحكم.')
 +END)

l={"id":"l139","title":"كتاب القاضي إلى القاضي وحكم العمل به","pages":"١٩١",
 "summary":"لا يُقبل كتاب قاض إلى قاض آخر في الأحكام إلا بعد شهادة شاهدين يشهدان بما فيه، وبه تم كتاب الأقضية والشهادات.",
 "sections":[{"h":"كتاب الأقضية والشهادات — ص١٩١","raw":True,"p":k}],
 "questions":[],
 "notes":"ص١٩١ من الكتاب، وهي آخر كتاب الأقضية والشهادات، وتنتهي بعلامة ✻✻✻."}

have={x['id'] for x in d['lessons']}
if l['id'] not in have: d['lessons'].append(l)
d['lessons']=sorted(d['lessons'],key=lambda x:int(x['id'][1:]))
json.dump(d,open(PATH,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
