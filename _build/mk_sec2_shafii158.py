# -*- coding: utf-8 -*-
import json
P='subjects/sec2-shafii.json'
d=json.load(open(P,encoding='utf-8'))
A=lambda t:"<span style='color:#c2185b'>"+t+"</span>"
H=lambda t:"<div style='font-weight:bold;margin-top:12px'>"+t+"</div>"
li=lambda t:"<div style='line-height:2;margin-top:4px'>■ "+t+"</div>"
o=lambda t:"<div style='line-height:2;margin-right:18px'>- "+t+"</div>"
para=lambda t:"<div style='line-height:2;margin-top:8px'>"+t+"</div>"
sub=lambda t:"<div style='text-align:center;color:#c2185b;font-weight:bold;margin:12px 0 8px'>"+t+"</div>"
cen=lambda :"<div style='text-align:center;color:#c2185b;margin:16px 0'>✻ ✻ ✻</div>"
band=para(A(".............................................................................."))
body=(sub("رابعًا: شروط الحَكَمين:")
 +para("ويشترط في الحكمين أربعة شروط:")
 +o("١- إسلامٌ.")
 +o("٢- وعدالةٌ.")
 +o("٣- واهتداءٌ إلى المقصود من بعثهما له.")
 +o("٤- ويسنّ كونهما ذكرين.")
 +para("فإن اختلف رأيهما بعث القاضي غيرَهما اثنين حتّى يجتمعا على شيءٍ، فإن لم يرض الزّوجان بعث الحكمين، ولم يتّفقا على شيءٍ، أدّب القاضي الظّالم منهما، واستوفى للمظلوم حقّه.")
 +cen())
l={"id":"l192","title":"شروطُ الحَكَمين وحكمُ اختلافِ رأيهما","pages":"٢٣١",
 "sections":[{"h":"شروط الحكمين","raw":True,"p":band+body}],
 "summary":"شروط الحكمين الأربعة: الإسلام والعدالة والاهتداء إلى المقصود، وسنّ كونهما ذكرين، وحكم اختلاف رأيهما، وتأديب القاضي الظالم واستيفاء حق المظلوم.",
 "notes":"ترويسة ص٢٣١ سطرٌ منقوطٌ فارغ [للمراجعة].",
 "questions":[]}
d['lessons'].append(l)
json.dump(d,open(P,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print('lessons',len(d['lessons']))
