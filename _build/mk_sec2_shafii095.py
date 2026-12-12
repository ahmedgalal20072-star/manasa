# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
H=lambda t:"<div style='font-weight:bold;margin:12px 0 6px'>%s</div>"%t
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
cen=lambda t:"<div style='text-align:center;margin:18px 0'>%s</div>"%t
s=(H("ثامنًا: شروط التملك بالشفعة:")
 +para("وشرطٌ في تملُّكٍ بها: ١- رؤية شفيع الشِّقْص. ٢- وعلمه بالثّمن كالمشتري، وليس للمشتري منعه من رؤيته.")
 +para("وشرطٌ فيه أيضًا: ٣- لفظٌ يُشعر بالتّملّك، كتملّكت أو أخذت بالشّفعة مع قبض مشترٍ الثّمن، أو مع رضاه بكون الثّمن في ذمّة الشّفيع، أو مع حكمٍ له بالشّفعة إذا حضر مجلسه وأثبت حقّه فيها وطلبه.")
 +cen("✻ ✻ ✻"))
l={"id":"l114","title":"شروط التملك بالشفعة","pages":"١٤١",
 "sections":[{"h":"شروط التملك بالشفعة","raw":True,"p":s}],
 "summary":"شروط تملّك الشّفيع بالشّفعة: رؤية الشّقص، والعلم بالثّمن، ولفظٌ يُشعر بالتّملّك.",
 "notes":"","questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
